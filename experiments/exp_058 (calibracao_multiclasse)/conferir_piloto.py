"""Conferências do exp_058 sobre as tarefas já gravadas em resultados/tarefas.

1. Pareamento com a quali: CC, PCC, EMQ e KDEyML daqui contra as referências do exp_055/056
   (results_ref_multiclasse_final.csv, mesmo erro por batch). Se batches, divisão e classificador
   forem os mesmos, a diferença fica na precisão do float32 (no KDEyML, na tolerância do SLSQP
   do mlquantify, que aqui é trocado por um solucionador exato). AC e FM do mlquantify também usam o
   modelo do Firat (MatrixAdjustment), mas com outra implementação; a diferença é só relatada.
2. Independência entre validação e teste: fração de vetores de prevalência de validação idênticos
   a algum vetor de teste da mesma tarefa (no exp_055, com a mesma semente, era 100%).

Uso: python conferir_piloto.py [pasta]  (padrão: resultados; grava <pasta>/conferencia.txt)
No formato com vários tamanhos de batch, confere o de 500 (o da quali).
"""
import glob
import json
import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
REF = os.path.join(os.path.dirname(HERE), "exp_056 (calibracao_independente)",
                   "results_ref_multiclasse_final.csv")
PASTA = os.path.join(HERE, sys.argv[1] if len(sys.argv) > 1 else "resultados")
CACHE = os.path.join(PASTA, "referencias_conferidas.csv")

tarefas = sorted(glob.glob(os.path.join(PASTA, "tarefas", "*.npz")))
dados = []
for arq in tarefas:
    z = np.load(arq, allow_pickle=False)
    if "tamanhos" in z.files:                 # formato novo: [tamanho, ...]; usa o de 500
        i = list(z["tamanhos"]).index(500)
        z = {"bases": z["bases"], "erros": z["erros"][i], "P_val": z["P_val"][i],
             "P_te": z["P_te"][i], "meta": z["meta"]}
    dados.append((json.loads(str(z["meta"])), z))
pares = {(m["dataset"], m["repetition"]) for m, _ in dados}

MODELOS = ["CC", "PCC", "EMQ", "AC", "FM", "KDEyML"]
if os.path.exists(CACHE) and set(MODELOS) <= set(pd.read_csv(CACHE, usecols=["modelo"])["modelo"]):
    ref = pd.read_csv(CACHE)
    faltam = pares - set(zip(ref["dataset"], ref["repetition"]))
else:
    ref, faltam = None, pares
if faltam:
    partes = []
    for c in pd.read_csv(REF, chunksize=5_000_000,
                         usecols=["dataset", "repetition", "modelo", "batch", "erro"]):
        m = pd.Series(list(zip(c["dataset"], c["repetition"]))).isin(faltam).values
        partes.append(c[m & c["modelo"].isin(MODELOS).values])
    novo = pd.concat(partes)
    ref = novo if ref is None else pd.concat([ref, novo])
    ref.to_csv(CACHE, index=False)

linhas = []
for meta, z in dados:
    ds, rep = meta["dataset"], meta["repetition"]
    bases = list(z["bases"])
    r = ref[(ref["dataset"] == ds) & (ref["repetition"] == rep)]
    for b in MODELOS:
        if b not in bases:
            continue
        e_ref = r[r["modelo"] == b].sort_values("batch")["erro"].to_numpy()
        e_aqui = z["erros"][bases.index(b), 0]
        if len(e_ref) != len(e_aqui):
            linhas.append(f"{ds} rep {rep} {b}: referência ausente ou com outro número de batches")
            continue
        d = np.abs(e_ref - e_aqui)
        linhas.append(f"{ds} rep {rep} {b:4s}: diferença máxima por batch {d.max():.2e}; "
                      f"AE médio aqui {e_aqui.mean():.5f}, na quali {e_ref.mean():.5f}")
    Pv = np.round(z["P_val"] * 500).astype(int)
    Pt = {tuple(v) for v in np.round(z["P_te"] * 500).astype(int)}
    iguais = np.mean([tuple(v) in Pt for v in Pv])
    linhas.append(f"{ds} rep {rep}: vetores de validação iguais a algum de teste: {iguais:.4%} "
                  f"({len(Pv)} de validação, {len(Pt)} de teste distintos, C = {meta['n_classes']})")

txt = "\n".join(linhas)
print(txt)
with open(os.path.join(PASTA, "conferencia.txt"), "w", encoding="utf-8") as f:
    f.write(txt + "\n")
