"""Conferência da restrição do simplex nos ajustes que não convergiram (grava conferencia_convergencia.md).

Na rodada completa, 1424 dos 96 000 ajustes do FISTA (1,5%) pararam no limite de 50 000 iterações
sem chegar ao gap relativo de 1e-9, quase todos no internet_usage (K = 46). Aqui, para a primeira
repetição dos três datasets com mais casos, o ajuste final de cada quantificador e tamanho (o que
gera a predição de teste do lin_simplex) é refeito com até 2 000 000 de iterações e gap de 1e-12, e
o AE de teste é comparado com o da rodada (mesmo código, só o limite muda).

Uso: python conferir_convergencia.py --workers 32
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"

import argparse
import glob
import time
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd

import rodar as R
import simplex_linear as SL

HERE = os.path.dirname(os.path.abspath(__file__))
DATASETS = ["_dataset_372_internet_usage.csv", "Chessgame.csv", "dataset_1457_amazon-commerce-reviews.csv"]
# (nomes de arquivo das tarefas: o "!" do internet_usage vira "_", como em exp_058/rodar.py)


def um(arq, s, b):
    D = R.R59.carregar(arq)
    Ph_val, P_val = D["est_val"][s, b].astype(float), D["P_val"][s].astype(float)
    Ph_te, P_te = D["est_te"][s, b].astype(float), D["P_te"][s].astype(float)
    t0 = time.perf_counter()
    M1, i1 = SL.ajustar(Ph_val, P_val)                                  # o da rodada
    t1 = time.perf_counter() - t0
    M2, i2 = SL.ajustar(Ph_val, P_val, max_iter=2_000_000, tol=1e-12)
    e1 = np.abs(SL.aplicar(M1, Ph_te) - P_te).mean(axis=1)
    e2 = np.abs(SL.aplicar(M2, Ph_te) - P_te).mean(axis=1)
    return dict(dataset=D["meta"]["dataset"], batch=D["tamanhos"][s], base=D["bases"][b],
                convergiu=i1["convergiu"], gap_rodada=i1["gap_rel"], iter_rodada=i1["iteracoes"],
                gap_longo=i2["gap_rel"], iter_longo=i2["iteracoes"], ae_rodada=e1.mean(),
                ae_longo=e2.mean(), dif_max_batch=float(np.abs(e1 - e2).max()), t_rodada=t1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=os.cpu_count() or 1)
    args = ap.parse_args()
    arqs = [a for ds in DATASETS for a in sorted(glob.glob(os.path.join(
        R.EXP058, "resultados", "tarefas", glob.escape(ds) + "__rep01.npz")))]
    assert len(arqs) == len(DATASETS), arqs
    jobs = [(a, s, b) for a in arqs for s in range(2) for b in range(10)]
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        linhas = list(pool.map(um, *zip(*jobs)))
    d = pd.DataFrame(linhas)
    d.to_csv(os.path.join(HERE, "conferencia_convergencia.csv"), index=False)
    nc = d[~d["convergiu"]]
    out = ["# exp_061: conferência dos ajustes da restrição do simplex que não convergiram", "",
           "Repetição 1 de internet_usage (K = 46), Chessgame (K = 18) e amazon-commerce-reviews 1457 "
           "(K = 50); ajuste final de cada quantificador e tamanho de batch (60 ajustes), refeito com "
           "até 2 000 000 de iterações e gap relativo de 1e-12 (conferir_convergencia.py).", "",
           f"- Ajustes que pararam no limite da rodada (50 000 iterações) sem gap de 1e-9: {len(nc)} de {len(d)}.",
           f"- Gap relativo desses ajustes ao parar: no máximo {nc['gap_rodada'].max():.1e}." if len(nc) else "",
           f"- Ajuste longo: gap relativo final de no máximo {d['gap_longo'].max():.1e}.",
           f"- AE médio de teste do lin_simplex, rodada × ajuste longo: maior diferença {np.abs(d['ae_rodada'] - d['ae_longo']).max():.1e}; "
           f"maior diferença num batch: {d['dif_max_batch'].max():.1e}.", "",
           "| dataset | batch | base | convergiu na rodada | gap ao parar | AE rodada | AE ajuste longo | maior diferença num batch |",
           "|---|---|---|---|---|---|---|---|"]
    for r in d.itertuples():
        out.append(f"| {r.dataset[:30]} | {r.batch} | {r.base} | {'sim' if r.convergiu else 'não'} | "
                   f"{r.gap_rodada:.1e} | {r.ae_rodada:.5f} | {r.ae_longo:.5f} | {r.dif_max_batch:.1e} |")
    with open(os.path.join(HERE, "conferencia_convergencia.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(x for x in out if x != "") + "\n")
    print("\n".join(out[:9]))


if __name__ == "__main__":
    main()
