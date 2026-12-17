"""exp_060 — calibração multiclasse por regressão linear direta, p_real ≈ A·p̂ + b
(pedido do orientador, 17/12/2026).

No exp_058, a normalização "combinada" seguia o Firat ao pé da letra: um modelo da estimativa a
partir da verdade, p̂ ≈ X·p_real, que depois é invertido no simplex. O orientador propôs o sentido
da calibração: aprender a prever a verdade a partir da estimativa, p_real ≈ A·p̂ + b, por mínimos
quadrados nos pares de validação, sem a restrição do simplex, e renormalizar no final.
Renormalização: valores cortados em [0, 1] e divididos pela soma (como o safe_prevalence_vector
da quali). Com intercepto, as predições de mínimos quadrados já somam 1 (a soma das prevalências
reais é 1 em todo par de validação), então a renormalização só age quando há valores negativos;
cada tarefa grava com que frequência isso acontece.

Nenhum classificador é refeito: as estimativas brutas de validação e de teste vêm dos arquivos
gravados pelo exp_058 (lidos sem alteração, com a função carregar do exp_059, que junta o KDEyML
do complemento).

Variantes:
  bruto         a estimativa do quantificador
  iso_soma      isotônica por classe + divisão pela soma (exp_058, recalculada)
  firat         Firat sobre as predições, p̂ ≈ X·p resolvido no simplex (exp_058, recalculada)
  lin_conj      p ≈ A·p̂ + b com A cheia (K × K): cada classe corrigida a partir das estimativas
                de todas as classes (a proposta do orientador)
  lin_classe    controle: p_c ≈ a_c·p̂_c + b_c, uma reta por classe (A diagonal), para separar o
                efeito de ligar as classes
  iso_lin_conj  isotônica por classe e depois A·z + b; A ajustada com z de validação cruzada entre
                as divisões de validação (como o iso_firat do exp_058)

Saída: resultados/tarefas/<tarefa>.npz (erros por batch) e resultados/medias.csv. Tem resume.
Uso: python rodar.py --workers 10
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
           "NUMEXPR_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[_v] = "1"

import argparse
import glob
import importlib.util
import json
import time
import traceback
import warnings
from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, wait

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")

HERE = os.path.dirname(os.path.abspath(__file__))
EXP059 = os.path.join(os.path.dirname(HERE), "exp_059 (isotonica_l1)")
_spec = importlib.util.spec_from_file_location("rodar059", os.path.join(EXP059, "rodar.py"))
R59 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(R59)          # traz carregar() e os módulos do exp_058 (Calibrador etc.)

from calibracao import Calibrador, _aplicar_iso, _isotonicas   # noqa: E402  (exp_058)

EXP058 = R59.EXP058
RCOND = 1e-6   # corte relativo dos valores singulares (precisão do float32 com folga); ver lin_conj
V_REF = ("bruto", "iso_soma", "firat")
V_NOVAS = ("lin_conj", "lin_classe", "iso_lin_conj")
VARIANTES = V_REF + V_NOVAS
SAIDA = os.path.join(HERE, "resultados")


def renormalizar(Z):
    """Corta em [0, 1] e divide pela soma (uniforme se tudo for zero)."""
    Z = np.clip(np.nan_to_num(Z), 0.0, 1.0)
    s = Z.sum(axis=1, keepdims=True)
    return np.where(s > 0, Z / np.where(s > 0, s, 1), 1.0 / Z.shape[1])


def _com_intercepto(X):
    return np.column_stack([X, np.ones(len(X))])


def lin_conj(Xv, Yv):
    """W ((K+1) × K) com Yv ≈ [Xv, 1]·W por mínimos quadrados.

    A matriz [p̂, 1] é degenerada: as estimativas somam 1, então a coluna do intercepto é a soma
    das outras, e com muitas classes há também classes quase sempre estimadas em zero. Com o corte
    padrão do lstsq, o arredondamento float32 das estimativas gravadas (~1e-7) quebra essas
    degenerações e o ajuste usa direções quase nulas, com coeficientes de até ~1e9 (95 de 1200
    tarefas, sobretudo amazon 1457, internet_usage e poker_hand, na primeira rodada de 17/12).
    Aqui a pseudo-inversa corta os valores singulares abaixo de RCOND vezes o maior, ou seja,
    trata como nulas as direções indistinguíveis de zero na precisão dos dados. É a solução de
    norma mínima do problema exato; sem esse corte, o modelo é o mesmo."""
    return np.linalg.lstsq(_com_intercepto(Xv), Yv, rcond=RCOND)[0]


def lin_classe(Xv, Yv):
    """Uma reta por classe: coeficientes (a_c, b_c) de Yv[:, c] ≈ a_c·Xv[:, c] + b_c."""
    return np.array([np.linalg.lstsq(_com_intercepto(Xv[:, [c]]), Yv[:, c], rcond=RCOND)[0]
                     for c in range(Yv.shape[1])])


def calibrar_linear(Ph_val, P_val, grupo, Ph_te):
    W = lin_conj(Ph_val, P_val)
    bruto_lin = _com_intercepto(Ph_te) @ W
    ab = lin_classe(Ph_val, P_val)
    por_classe = Ph_te * ab[:, 0] + ab[:, 1]
    Z_cf = np.empty_like(Ph_val)
    for g in np.unique(grupo):
        m = grupo == g
        Z_cf[m] = _aplicar_iso(_isotonicas(Ph_val[~m], P_val[~m]), Ph_val[m])
    Wz = lin_conj(Z_cf, P_val)
    Z_te = _aplicar_iso(_isotonicas(Ph_val, P_val), Ph_te)
    iso_lin = _com_intercepto(Z_te) @ Wz
    diag = dict(neg_lin=float(np.mean((bruto_lin < 0).any(axis=1))),
                soma_lin=float(np.abs(bruto_lin.sum(axis=1) - 1).max()))
    return {"lin_conj": renormalizar(bruto_lin), "lin_classe": renormalizar(por_classe),
            "iso_lin_conj": renormalizar(iso_lin)}, diag


def nome_saida(arq):
    return os.path.join(SAIDA, "tarefas", os.path.basename(arq))


def run_task(arq):
    t0 = time.perf_counter()
    D = R59.carregar(arq)
    S, B, nb = len(D["tamanhos"]), len(D["bases"]), D["P_te"].shape[1]
    erros = np.empty((S, B, len(VARIANTES), nb), np.float32)
    dif = {v: 0.0 for v in V_REF}
    neg = np.zeros((S, B))
    soma = 0.0
    for s in range(S):
        P_te = D["P_te"][s].astype(float)
        P_val = D["P_val"][s].astype(float)
        for b in range(B):
            Ph_val = D["est_val"][s, b].astype(float)
            Ph_te = D["est_te"][s, b].astype(float)
            cal = Calibrador(Ph_val, P_val, D["grupo"]).aplicar(Ph_te, V_REF)
            novas, diag = calibrar_linear(Ph_val, P_val, D["grupo"], Ph_te)
            cal.update(novas)
            neg[s, b] = diag["neg_lin"]
            soma = max(soma, diag["soma_lin"])
            for j, v in enumerate(VARIANTES):
                erros[s, b, j] = np.abs(cal[v] - P_te).mean(axis=1)
            for j, v in enumerate(V_REF):
                ref = D["erros_ref"][s, b, D["variantes_ref"].index(v)]
                dif[v] = max(dif[v], float(np.abs(erros[s, b, j] - ref).max()))
    m = D["meta"]
    os.makedirs(os.path.join(SAIDA, "tarefas"), exist_ok=True)
    saida = nome_saida(arq)
    np.savez_compressed(saida + ".tmp.npz", tamanhos=np.array(D["tamanhos"]),
                        bases=np.array(D["bases"]), variantes=np.array(VARIANTES), erros=erros,
                        frac_negativos_lin=neg,
                        meta=json.dumps(dict(dataset=m["dataset"], repetition=m["repetition"],
                                             n_classes=m["n_classes"], origem=os.path.basename(arq),
                                             dif_max_exp058=dif, soma_lin_max_desvio=soma,
                                             t_total=time.perf_counter() - t0)))
    os.replace(saida + ".tmp.npz", saida)
    linhas = pd.DataFrame([dict(dataset=m["dataset"], repetition=m["repetition"],
                                n_classes=m["n_classes"], batch=t, base=b, variante=v,
                                ae=float(erros[s, i, j].mean()))
                           for s, t in enumerate(D["tamanhos"]) for i, b in enumerate(D["bases"])
                           for j, v in enumerate(VARIANTES)])
    return linhas, dif, soma, time.perf_counter() - t0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=os.cpu_count() or 1)
    ap.add_argument("--limite", type=int, default=None, help="só as N primeiras tarefas (teste)")
    args = ap.parse_args()
    tarefas = sorted(glob.glob(os.path.join(EXP058, "resultados", "tarefas", "*.npz")),
                     key=lambda a: -os.path.getsize(a))
    pend = [a for a in tarefas if not os.path.exists(nome_saida(a))][:args.limite]
    print(f"{len(tarefas)} tarefas do exp_058; {len(pend)} pendentes; {args.workers} processos", flush=True)
    os.makedirs(SAIDA, exist_ok=True)
    medias = os.path.join(SAIDA, "medias.csv")
    t_ini, feitas, falhas, pior, soma_max = time.perf_counter(), 0, 0, {v: 0.0 for v in V_REF}, 0.0
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        rodando = {pool.submit(run_task, a): a for a in pend}
        while rodando:
            prontos, _ = wait(list(rodando), return_when=FIRST_COMPLETED)
            for fut in prontos:
                a = rodando.pop(fut)
                try:
                    linhas, dif, soma, tt = fut.result()
                    linhas.to_csv(medias, mode="a", header=not os.path.exists(medias), index=False)
                    feitas += 1
                    pior = {v: max(pior[v], dif[v]) for v in V_REF}
                    soma_max = max(soma_max, soma)
                    if feitas % 100 == 0 or feitas == len(pend):
                        print(f"✅ {feitas}/{len(pend)} | decorrido {(time.perf_counter() - t_ini) / 60:.1f} min",
                              flush=True)
                except Exception:
                    falhas += 1
                    print(f"❌ {os.path.basename(a)}\n{traceback.format_exc()}", flush=True)
    print("diferença máxima por batch contra o exp_058 (variantes recalculadas): "
          + ", ".join(f"{v} {x:.1e}" for v, x in pior.items()), flush=True)
    print(f"maior desvio da soma de A·p̂ + b em relação a 1, antes de renormalizar: {soma_max:.1e}", flush=True)
    print(f"🏁 {feitas} tarefas em {(time.perf_counter() - t_ini) / 60:.1f} min; falhas: {falhas}", flush=True)


if __name__ == "__main__":
    main()
