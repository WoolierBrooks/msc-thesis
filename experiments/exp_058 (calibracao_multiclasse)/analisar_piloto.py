"""Relatório do piloto do exp_058 (uma repetição por dataset, sem valor estatístico).

Lê piloto_b500/medias.csv e piloto_b500/tarefas/*.npz (piloto de 02/12/2026, batch 500) e grava relatorio_piloto.md com:
  1. AE médio por quantificador-base e variante de calibração, por dataset e na média;
  2. diagnóstico da validação: AE bruto nos batches de validação e nos de teste, e o tamanho do
     conjunto de onde saem os batches (validação: 30% do treino; teste: 30% do dataset).
"""
import glob
import json
import os

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
VAR = ["bruto", "iso_soma", "iso_proj", "firat", "iso_firat"]


def md(df, index=True):
    """Tabela markdown sem depender do pacote tabulate."""
    df = df.reset_index() if index else df
    fmt = lambda x: f"{x:.4f}" if isinstance(x, float) else str(x)
    linhas = ["| " + " | ".join(map(str, df.columns)) + " |", "|" + "---|" * len(df.columns)]
    linhas += ["| " + " | ".join(fmt(v) for v in r) + " |" for r in df.itertuples(index=False)]
    return "\n".join(linhas)


d = pd.read_csv(os.path.join(HERE, "piloto_b500", "medias.csv"))
d["dataset"] = d["dataset"].str.replace(r"^dataset_44478_amazon.*", "amazon_44478", regex=True)
out = ["# exp_058: relatório do piloto", "",
       f"Repetição 1, {d['dataset'].nunique()} datasets. Uma repetição não tem valor estatístico: "
       "isto confere o código e orienta as decisões de protocolo.", ""]

media = d.pivot_table(index="base", columns="variante", values="ae", aggfunc="mean")[VAR]
out += ["## AE médio entre os datasets (por quantificador-base e variante)", "",
        md(media), ""]
ganha = (d.pivot_table(index=["dataset", "base"], columns="variante", values="ae")[VAR]
         .apply(lambda r: pd.Series({v: r[v] < r["bruto"] for v in VAR[1:]}), axis=1)
         .groupby("base").sum().astype(int))
out += [f"Número de datasets (de {d['dataset'].nunique()}) em que a variante erra menos que o "
        "quantificador bruto:", "", md(ganha), ""]

for ds, g in d.groupby("dataset"):
    t = g.pivot_table(index="base", columns="variante", values="ae")[VAR]
    out += [f"### {ds} (C = {g['n_classes'].iloc[0]})", "", md(t), ""]

linhas = []
for arq in sorted(glob.glob(os.path.join(HERE, "piloto_b500", "tarefas", "*.npz"))):
    z = np.load(arq)
    m = json.loads(str(z["meta"]))
    bases = list(z["bases"])
    Pv, Pt = z["P_val"].astype(float), z["P_te"].astype(float)
    for b in ("PCC", "PACC", "EMQ", "HDy"):
        i = bases.index(b)
        linhas.append(dict(
            dataset=m["dataset"][:30], C=m["n_classes"], pool_validacao=int(round(0.3 * m["n_train"])),
            pool_teste=m["n_test"], base=b,
            ae_bruto_validacao=np.abs(z["est_val"][i] - Pv).mean(),
            ae_bruto_teste=np.abs(z["est_te"][i] - Pt).mean(),
            minutos=m["t_total"] / 60))
diag = pd.DataFrame(linhas)
out += ["## Diagnóstico: o quantificador bruto erra igual na validação e no teste?", "",
        "Batches de 500 instâncias sorteadas com reposição. Pool = número de instâncias de onde "
        "saem os batches (validação: 30% dos 70% de treino; teste: os 30% de teste).", "",
        md(diag, index=False), ""]

with open(os.path.join(HERE, "relatorio_piloto.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(out))
print("\n".join(out[:12 + len(media) + 2]))
