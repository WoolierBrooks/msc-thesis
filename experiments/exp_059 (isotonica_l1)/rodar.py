"""exp_059 — QCal multiclasse com regressão isotônica de perda L1 (pedido do orientador, 16/12/2026).

O exp_058 calibrou cada classe com a isotônica do scikit-learn, que minimiza o erro QUADRÁTICO
(cada trecho recebe a média). Aqui a isotônica minimiza o erro ABSOLUTO (cada trecho recebe a
mediana; isotonica_l1.py), a mesma perda do AE usado na avaliação.

Nenhum classificador é refeito: o exp_058 gravou, para cada tarefa (dataset × repetição), as
estimativas brutas dos 10 quantificadores-base nos 3300 batches de validação e nos 1000 de teste,
com batches de 500 e de 100. Este script lê esses arquivos sem alterá-los (o KDEyML das tarefas
anteriores a 02/12 23h02 vem de resultados_kdey/) e recalcula a calibração:

  L2 (código do exp_058, recalculado): bruto, iso_soma, iso_proj, firat, iso_firat
  L1 (novo):                           iso_l1_soma, iso_l1_proj, iso_l1_firat

As variantes L2 recalculadas são comparadas, batch a batch, com os erros gravados pelo exp_058
(diferença máxima no log e em cada .npz). As estimativas foram gravadas em float32 e o exp_058
calculou os erros antes de arredondá-las, então a diferença esperada é pequena, mas não zero.

Saída: resultados/tarefas/<tarefa>.npz (erros por batch) e resultados/medias.csv (AE médio por
dataset, repetição, tamanho do batch, base e variante). Tem resume.

Uso: python rodar.py --workers 32
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
           "NUMEXPR_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[_v] = "1"

import argparse
import glob
import json
import sys
import time
import traceback
import warnings
from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, wait

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")

HERE = os.path.dirname(os.path.abspath(__file__))
EXP058 = os.path.join(os.path.dirname(HERE), "exp_058 (calibracao_multiclasse)")
sys.path.insert(0, HERE)
sys.path.insert(1, EXP058)

from calibracao import Calibrador, _matriz, _soma   # noqa: E402  (exp_058, sem alteração)
from firat import ls_simplex, proj_simplex          # noqa: E402
from isotonica_l1 import IsotonicaL1               # noqa: E402

V_L2 = ("bruto", "iso_soma", "iso_proj", "firat", "iso_firat")
V_L1 = ("iso_l1_soma", "iso_l1_proj", "iso_l1_firat")
VARIANTES = V_L2 + V_L1
SAIDA = os.path.join(HERE, "resultados")


def _isos_l1(Ph, P):
    return [IsotonicaL1().fit(Ph[:, c], P[:, c]) for c in range(P.shape[1])]


def _aplicar(regs, Ph):
    return np.column_stack([r.predict(Ph[:, c]) for c, r in enumerate(regs)])


def calibrar_l1(Ph_val, P_val, grupo, Ph_te):
    """As três normalizações do exp_058, com a isotônica L1 no lugar da L2 (a matriz do Firat
    usa z de validação cruzada entre as divisões de validação, como no exp_058)."""
    Z = _aplicar(_isos_l1(Ph_val, P_val), Ph_te)
    Z_cf = np.empty_like(Ph_val)
    for g in np.unique(grupo):
        m = grupo == g
        Z_cf[m] = _aplicar(_isos_l1(Ph_val[~m], P_val[~m]), Ph_val[m])
    X_z = _matriz(Z_cf, P_val)
    return {"iso_l1_soma": _soma(Z),
            "iso_l1_proj": np.array([proj_simplex(z) for z in Z]),
            "iso_l1_firat": np.array([ls_simplex(X_z, z) for z in Z])}


def carregar(arq):
    """Estimativas do exp_058 para uma tarefa, com o KDEyML do complemento quando falta."""
    z = np.load(arq)
    D = dict(meta=json.loads(str(z["meta"])), tamanhos=[int(t) for t in z["tamanhos"]],
             bases=[str(b) for b in z["bases"]], variantes_ref=[str(v) for v in z["variantes"]],
             est_te=z["est_te"], est_val=z["est_val"], P_te=z["P_te"], P_val=z["P_val"],
             grupo=z["grupo_val"], erros_ref=z["erros"])
    if "KDEyML" not in D["bases"]:
        k = np.load(os.path.join(EXP058, "resultados_kdey", "tarefas", os.path.basename(arq)))
        assert list(k["bases"]) == ["KDEyML"]
        for chave in ("P_te", "P_val", "grupo_val", "tamanhos"):
            assert np.array_equal(k[chave], z[chave]), chave
        D["bases"].append("KDEyML")
        for chave in ("est_te", "est_val"):
            D[chave] = np.concatenate([D[chave], k[chave]], axis=1)
        D["erros_ref"] = np.concatenate([D["erros_ref"], k["erros"]], axis=1)
    return D


def nome_saida(arq):
    return os.path.join(SAIDA, "tarefas", os.path.basename(arq))


def run_task(arq):
    t0 = time.perf_counter()
    D = carregar(arq)
    S, B, nb = len(D["tamanhos"]), len(D["bases"]), D["P_te"].shape[1]
    erros = np.empty((S, B, len(VARIANTES), nb), np.float32)
    dif = {v: 0.0 for v in V_L2}
    for s in range(S):
        P_te = D["P_te"][s].astype(float)
        P_val = D["P_val"][s].astype(float)
        for b in range(B):
            Ph_val = D["est_val"][s, b].astype(float)
            Ph_te = D["est_te"][s, b].astype(float)
            cal = Calibrador(Ph_val, P_val, D["grupo"]).aplicar(Ph_te, V_L2)
            cal.update(calibrar_l1(Ph_val, P_val, D["grupo"], Ph_te))
            for j, v in enumerate(VARIANTES):
                erros[s, b, j] = np.abs(cal[v] - P_te).mean(axis=1)
            for j, v in enumerate(V_L2):
                ref = D["erros_ref"][s, b, D["variantes_ref"].index(v)]
                dif[v] = max(dif[v], float(np.abs(erros[s, b, j] - ref).max()))
    m = D["meta"]
    os.makedirs(os.path.join(SAIDA, "tarefas"), exist_ok=True)
    saida = nome_saida(arq)
    np.savez_compressed(saida + ".tmp.npz", tamanhos=np.array(D["tamanhos"]),
                        bases=np.array(D["bases"]), variantes=np.array(VARIANTES), erros=erros,
                        meta=json.dumps(dict(dataset=m["dataset"], repetition=m["repetition"],
                                             n_classes=m["n_classes"], origem=os.path.basename(arq),
                                             dif_max_exp058=dif, t_total=time.perf_counter() - t0)))
    os.replace(saida + ".tmp.npz", saida)
    linhas = pd.DataFrame([dict(dataset=m["dataset"], repetition=m["repetition"],
                                n_classes=m["n_classes"], batch=t, base=b, variante=v,
                                ae=float(erros[s, i, j].mean()))
                           for s, t in enumerate(D["tamanhos"]) for i, b in enumerate(D["bases"])
                           for j, v in enumerate(VARIANTES)])
    return linhas, dif, time.perf_counter() - t0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=os.cpu_count() or 1)
    ap.add_argument("--limite", type=int, default=None, help="só as N primeiras tarefas (teste)")
    args = ap.parse_args()
    tarefas = sorted(glob.glob(os.path.join(EXP058, "resultados", "tarefas", "*.npz")),
                     key=lambda a: -os.path.getsize(a))          # as maiores (mais classes) primeiro
    total = len(tarefas)
    pend = [a for a in tarefas if not os.path.exists(nome_saida(a))][:args.limite]
    print(f"{total} tarefas do exp_058; {len(pend)} pendentes; {args.workers} processos", flush=True)
    os.makedirs(SAIDA, exist_ok=True)
    medias = os.path.join(SAIDA, "medias.csv")
    t_ini, feitas, falhas = time.perf_counter(), 0, 0
    pior = {v: 0.0 for v in V_L2}
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        rodando = {pool.submit(run_task, a): a for a in pend}
        while rodando:
            prontos, _ = wait(list(rodando), return_when=FIRST_COMPLETED)
            for fut in prontos:
                a = rodando.pop(fut)
                try:
                    linhas, dif, tt = fut.result()
                    linhas.to_csv(medias, mode="a", header=not os.path.exists(medias), index=False)
                    feitas += 1
                    pior = {v: max(pior[v], dif[v]) for v in V_L2}
                    if feitas % 50 == 0 or feitas == len(pend):
                        print(f"✅ {feitas}/{len(pend)} | {os.path.basename(a)} {tt:.0f} s | "
                              f"decorrido {(time.perf_counter() - t_ini) / 60:.1f} min", flush=True)
                except Exception:
                    falhas += 1
                    print(f"❌ {os.path.basename(a)}\n{traceback.format_exc()}", flush=True)
    print("diferença máxima por batch contra o exp_058 (variantes L2 recalculadas): "
          + ", ".join(f"{v} {x:.1e}" for v, x in pior.items()), flush=True)
    print(f"🏁 {feitas} tarefas em {(time.perf_counter() - t_ini) / 60:.1f} min; falhas: {falhas}",
          flush=True)


if __name__ == "__main__":
    main()
