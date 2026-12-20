"""exp_061 — calibração multiclasse em dois estágios: correção conjunta e depois isotônica por classe.

Origem: reunião de 16/12/2026 (dissertacao/reuniao_2026-12-16/resumo.md) e mensagem do orientador
de 17/12/2026. Na reunião, o orientador estranhou que a correção conjunta (o Firat sobre as
predições, que liga as classes) tenha ficado pior que a isotônica por classe com divisão pela soma,
e pediu: "coloca a isotônica depois do Firat", para corrigir o resíduo. Na mensagem, ele inverteu o
sentido da correção conjunta (p_real ≈ A·p̂ + b, feito no exp_060), "inicialmente" sem a restrição
do simplex. Perdas, como ele indicou: mínimos quadrados (L2) para a matriz e L1 para a isotônica.

Nenhum classificador é refeito: as estimativas brutas de validação (3 divisões × 1100 batches) e de
teste (1000 batches) vêm do exp_058, lidas sem alteração pela função carregar do exp_059 (que junta
o KDEyML do complemento). Mesmos 40 datasets, 30 repetições, 10 quantificadores-base, batches de
500 e de 100.

Variantes
  referências, recalculadas e conferidas batch a batch contra o exp_059 e o exp_060, que as
  recalcularam a partir das mesmas estimativas gravadas:
    bruto            estimativa do quantificador                                  (exp_058)
    iso_soma         isotônica L2 por classe + divisão pela soma                  (exp_058)
    iso_l1_soma      isotônica L1 por classe + divisão pela soma                  (exp_059)
    firat            Firat: p̂ ≈ X·p, invertido no simplex                         (exp_058)
    lin_conj         p ≈ A·p̂ + b, cortado em [0, 1] e dividido pela soma          (exp_060)
  novas:
    firat_iso        firat e depois isotônica L1 por classe + soma (o pedido da reunião)
    lin_iso          lin_conj e depois isotônica L1 por classe + soma (o pedido da reunião, com a
                     correção conjunta da mensagem de 17/12)
    lin_simplex      p ≈ M·p̂ com cada coluna de M no simplex (simplex_linear.py): a linear direta
                     com a restrição do simplex, sem renormalização
    lin_simplex_iso  lin_simplex e depois isotônica L1 por classe + soma

Dois estágios sem reaproveitar os mesmos pares: a isotônica do segundo estágio é ajustada sobre
saídas do primeiro estágio obtidas por validação cruzada entre as 3 divisões de validação (o
primeiro estágio de cada divisão é ajustado nas outras duas), como o iso_firat do exp_058 e o
iso_lin_conj do exp_060. No teste, o primeiro estágio é ajustado nas 3 divisões.

Saída: resultados/tarefas/<tarefa>.npz (erros por batch e diagnósticos) e resultados/medias.csv.
Tem resume. Uso: python rodar.py --workers 32
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
           "NUMEXPR_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[_v] = "1"

import argparse
import glob
import importlib.util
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
EXPERIMENTOS = os.path.dirname(HERE)
EXP059 = os.path.join(EXPERIMENTOS, "exp_059 (isotonica_l1)")
EXP060 = os.path.join(EXPERIMENTOS, "exp_060 (calibracao_linear)")
sys.path.insert(0, HERE)


def _modulo(nome, caminho):
    spec = importlib.util.spec_from_file_location(nome, caminho)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


R60 = _modulo("rodar060", os.path.join(EXP060, "rodar.py"))   # traz o exp_059 e o exp_058
R59 = R60.R59
EXP058 = R59.EXP058

from calibracao import _aplicar_iso, _isotonicas, _matriz, _soma   # noqa: E402  (exp_058)
from firat import ls_simplex                                       # noqa: E402  (exp_058)
import simplex_linear as SL                                        # noqa: E402

V_REF = ("bruto", "iso_soma", "iso_l1_soma", "firat", "lin_conj")
V_NOVAS = ("firat_iso", "lin_iso", "lin_simplex", "lin_simplex_iso")
VARIANTES = V_REF + V_NOVAS
ORIGEM_REF = {"bruto": "exp_060", "iso_soma": "exp_060", "firat": "exp_060",
              "iso_l1_soma": "exp_059", "lin_conj": "exp_060"}
SAIDA = os.path.join(HERE, "resultados")


def estagio1(nome, Ph_fit, P_fit, diag):
    """Ajusta a correção conjunta nos pares dados e devolve a função que a aplica."""
    if nome == "firat":
        X = _matriz(Ph_fit, P_fit)
        return lambda Ph: np.array([ls_simplex(X, p) for p in Ph])
    if nome == "lin":
        W = R60.lin_conj(Ph_fit, P_fit)
        return lambda Ph: R60.renormalizar(R60._com_intercepto(Ph) @ W)
    if nome == "lin_simplex":
        M, info = SL.ajustar(Ph_fit, P_fit)
        diag["fista_iter_max"] = max(diag["fista_iter_max"], info["iteracoes"])
        diag["fista_nao_convergiu"] += int(not info["convergiu"])
        return lambda Ph: SL.aplicar(M, Ph)
    raise ValueError(nome)


def dois_estagios(nome, Ph_val, P_val, grupo, Ph_te, diag):
    """Primeiro estágio sozinho e seguido da isotônica L1 por classe (com divisão pela soma)."""
    Z_cf = np.empty_like(Ph_val)
    for g in np.unique(grupo):
        m = grupo == g
        Z_cf[m] = estagio1(nome, Ph_val[~m], P_val[~m], diag)(Ph_val[m])
    Z_te = estagio1(nome, Ph_val, P_val, diag)(Ph_te)
    return Z_te, _soma(R59._aplicar(R59._isos_l1(Z_cf, P_val), Z_te))


def calibrar(Ph_val, P_val, grupo, Ph_te, diag):
    out = {"bruto": Ph_te,
           "iso_soma": _soma(_aplicar_iso(_isotonicas(Ph_val, P_val), Ph_te)),
           "iso_l1_soma": _soma(R59._aplicar(R59._isos_l1(Ph_val, P_val), Ph_te))}
    out["firat"], out["firat_iso"] = dois_estagios("firat", Ph_val, P_val, grupo, Ph_te, diag)
    out["lin_conj"], out["lin_iso"] = dois_estagios("lin", Ph_val, P_val, grupo, Ph_te, diag)
    out["lin_simplex"], out["lin_simplex_iso"] = dois_estagios("lin_simplex", Ph_val, P_val, grupo,
                                                               Ph_te, diag)
    return out


def referencias(arq, D):
    """Erros por batch das referências recalculadas pelo exp_059 e pelo exp_060 a partir das mesmas
    estimativas gravadas (float32): {variante: (S, B, nb)}. Contra o próprio exp_058, que calculou
    os erros antes do arredondamento para float32, a diferença não é zero (até 2e-2 na isotônica e
    5e-1 no Firat, segundo os logs do exp_059 e do exp_060)."""
    ref = {}
    for exp, vs in ((EXP060, ("bruto", "iso_soma", "firat", "lin_conj")), (EXP059, ("iso_l1_soma",))):
        z = np.load(os.path.join(exp, "resultados", "tarefas", os.path.basename(arq)))
        assert [str(b) for b in z["bases"]] == D["bases"], (exp, list(z["bases"]))
        for v in vs:
            ref[v] = z["erros"][:, :, list(z["variantes"]).index(v)]
    return ref


def nome_saida(arq):
    return os.path.join(SAIDA, "tarefas", os.path.basename(arq))


def run_task(arq):
    t0 = time.perf_counter()
    D = R59.carregar(arq)
    ref = referencias(arq, D)
    S, B, nb = len(D["tamanhos"]), len(D["bases"]), D["P_te"].shape[1]
    erros = np.empty((S, B, len(VARIANTES), nb), np.float32)
    dif = {v: 0.0 for v in V_REF}
    diag = dict(fista_iter_max=0, fista_nao_convergiu=0)
    for s in range(S):
        P_te = D["P_te"][s].astype(float)
        P_val = D["P_val"][s].astype(float)
        for b in range(B):
            cal = calibrar(D["est_val"][s, b].astype(float), P_val, D["grupo"],
                           D["est_te"][s, b].astype(float), diag)
            for j, v in enumerate(VARIANTES):
                erros[s, b, j] = np.abs(cal[v] - P_te).mean(axis=1)
            for v in V_REF:
                dif[v] = max(dif[v], float(np.abs(erros[s, b, VARIANTES.index(v)] - ref[v][s, b]).max()))
    m = D["meta"]
    os.makedirs(os.path.join(SAIDA, "tarefas"), exist_ok=True)
    saida = nome_saida(arq)
    meta = dict(dataset=m["dataset"], repetition=m["repetition"], n_classes=m["n_classes"],
                origem=os.path.basename(arq), dif_max_origem=dif, t_total=time.perf_counter() - t0,
                **diag)
    np.savez_compressed(saida + ".tmp.npz", tamanhos=np.array(D["tamanhos"]), bases=np.array(D["bases"]),
                        variantes=np.array(VARIANTES), erros=erros, meta=json.dumps(meta))
    os.replace(saida + ".tmp.npz", saida)
    linhas = pd.DataFrame([dict(dataset=m["dataset"], repetition=m["repetition"],
                                n_classes=m["n_classes"], batch=t, base=b, variante=v,
                                ae=float(erros[s, i, j].mean()))
                           for s, t in enumerate(D["tamanhos"]) for i, b in enumerate(D["bases"])
                           for j, v in enumerate(VARIANTES)])
    return linhas, meta


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=os.cpu_count() or 1)
    ap.add_argument("--limite", type=int, default=None, help="só as N primeiras tarefas (piloto)")
    args = ap.parse_args()
    tarefas = sorted(glob.glob(os.path.join(EXP058, "resultados", "tarefas", "*.npz")),
                     key=lambda a: -os.path.getsize(a))
    pend = [a for a in tarefas if not os.path.exists(nome_saida(a))][:args.limite]
    print(f"{len(tarefas)} tarefas do exp_058; {len(pend)} pendentes; {args.workers} processos", flush=True)
    os.makedirs(SAIDA, exist_ok=True)
    medias = os.path.join(SAIDA, "medias.csv")
    t_ini, feitas, falhas = time.perf_counter(), 0, 0
    pior = {v: 0.0 for v in V_REF}
    it_max, nao_conv, t_max = 0, 0, 0.0
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        rodando = {pool.submit(run_task, a): a for a in pend}
        while rodando:
            prontos, _ = wait(list(rodando), return_when=FIRST_COMPLETED)
            for fut in prontos:
                a = rodando.pop(fut)
                try:
                    linhas, meta = fut.result()
                    linhas.to_csv(medias, mode="a", header=not os.path.exists(medias), index=False)
                    feitas += 1
                    pior = {v: max(pior[v], meta["dif_max_origem"][v]) for v in V_REF}
                    it_max = max(it_max, meta["fista_iter_max"])
                    nao_conv += meta["fista_nao_convergiu"]
                    t_max = max(t_max, meta["t_total"])
                    if feitas % 50 == 0 or feitas == len(pend):
                        print(f"✅ {feitas}/{len(pend)} | decorrido {(time.perf_counter() - t_ini) / 60:.1f} min",
                              flush=True)
                except Exception:
                    falhas += 1
                    print(f"❌ {os.path.basename(a)}\n{traceback.format_exc()}", flush=True)
    print("diferença máxima por batch contra os experimentos de origem: "
          + ", ".join(f"{v} ({ORIGEM_REF[v]}) {x:.1e}" for v, x in pior.items()), flush=True)
    print(f"FISTA: no máximo {it_max} iterações; ajustes sem convergir: {nao_conv}; "
          f"tarefa mais lenta: {t_max / 60:.1f} min", flush=True)
    print(f"🏁 {feitas} tarefas em {(time.perf_counter() - t_ini) / 60:.1f} min; falhas: {falhas}", flush=True)


if __name__ == "__main__":
    main()
