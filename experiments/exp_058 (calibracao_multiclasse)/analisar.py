"""Análise do exp_058: grava relatorio.md a partir de <pasta>/medias.csv.

Uso: python analisar.py [pasta]   (padrão: resultados)

Medida: AE de cada batch, média nos 1000 batches de teste de cada repetição (medias.csv), média
das repetições: um valor por dataset, tamanho de batch, quantificador-base e variante. A unidade
dos testes é o dataset.

Na pasta padrão, junta resultados/medias.csv e resultados_kdey/medias.csv (o KDEyML das tarefas
gravadas antes de ele entrar no código; ver complementar_kdey.py).

Comparações, cada uma com Wilcoxon pareado bilateral (alfa = 0,05) e correção de Holm entre os
quantificadores-base de cada família (10, com o KDEyML), como no artigo do QCal:
  A. cada variante de calibração contra o quantificador bruto (a calibração ajuda?);
  B. normalização combinada contra isolada: firat x iso_soma e iso_firat x iso_soma (a pergunta
     da reunião de 30/11/2026);
  C. controle: iso_proj x iso_soma (projeção no simplex x divisão pela soma).
Diferença sem significância é relatada como tal.
"""
import os
import sys

import numpy as np
import pandas as pd
from scipy.stats import wilcoxon

HERE = os.path.dirname(os.path.abspath(__file__))
BASES = ["CC", "PCC", "EMQ", "AC", "PACC", "FM", "MS", "MM", "HDy", "KDEyML"]
ALFA = 0.05


def holm(p):
    p = np.asarray(p, float)
    ordem = np.argsort(p)
    ajust = np.empty_like(p)
    corrente = 0.0
    for i, j in enumerate(ordem):
        corrente = max(corrente, min(1.0, (len(p) - i) * p[j]))
        ajust[j] = corrente
    return ajust


def md(df):
    linhas = ["| " + " | ".join(map(str, df.columns)) + " |", "|" + "---|" * len(df.columns)]
    linhas += ["| " + " | ".join(map(str, r)) + " |" for r in df.itertuples(index=False)]
    return "\n".join(linhas)


def testes(W, a, b):
    """a contra b (a - b < 0: a erra menos) para cada base; W: (dataset, base) x variante.
    Devolve os números (usados também por gerar_pagina.py)."""
    linhas, ps = [], []
    for base in [x for x in BASES if x in W.index.get_level_values("base")]:
        g = W.xs(base, level="base")[[a, b]].dropna()
        d = g[a] - g[b]
        p = wilcoxon(g[a], g[b]).pvalue if (d != 0).any() else 1.0
        ps.append(p)
        linhas.append(dict(base=base, ae_a=g[a].mean(), ae_b=g[b].mean(),
                           delta=g[a].mean() / g[b].mean() - 1,
                           ganha=int((d < 0).sum()), perde=int((d > 0).sum()), n=len(g)))
    t = pd.DataFrame(linhas)
    t["p_holm"] = holm(ps)
    t["conclusao"] = [("menor" if r.delta < 0 else "maior") + " (significativo)"
                      if r.p_holm < ALFA else "sem diferença significativa" for r in t.itertuples()]
    return t


def comparar(W, a, b):
    t = testes(W, a, b)
    return pd.DataFrame({
        "base": t["base"], f"AE {a}": t["ae_a"].map("{:.4f}".format),
        f"AE {b}": t["ae_b"].map("{:.4f}".format), "variação": t["delta"].map("{:+.1%}".format),
        "ganha/perde": t["ganha"].astype(str) + "/" + t["perde"].astype(str),
        "p (Holm)": t["p_holm"].map("{:.1e}".format), "conclusão": t["conclusao"]})


def carregar(pasta):
    """medias.csv da pasta (com o complemento do KDEyML, na pasta resultados)."""
    d = pd.read_csv(os.path.join(pasta, "medias.csv"))
    extra = os.path.join(HERE, "resultados_kdey", "medias.csv")
    if os.path.basename(pasta) == "resultados" and os.path.exists(extra):
        d = pd.concat([d, pd.read_csv(extra)]).drop_duplicates(
            ["dataset", "repetition", "batch", "base", "variante"])
    if "batch" not in d.columns:              # pilotos antigos, de um só tamanho
        d["batch"] = 500
    return d


def por_dataset(g):
    """AE médio das repetições: (dataset, base) x variante."""
    return g.groupby(["dataset", "base", "variante"])["ae"].mean().unstack("variante")


def main():
    PASTA = os.path.join(HERE, sys.argv[1] if len(sys.argv) > 1 else "resultados")
    d = carregar(PASTA)
    n_rep = d.groupby(["dataset", "batch"])["repetition"].nunique()
    out = ["# exp_058: relatório", "",
           f"Pasta `{os.path.basename(PASTA)}`: {d['dataset'].nunique()} datasets, de "
           f"{n_rep.min()} a {n_rep.max()} repetições por dataset. Unidade dos testes: o dataset "
           "(média das repetições). Wilcoxon pareado bilateral, Holm entre os quantificadores-base "
           "de cada tabela. Variação: AE médio da primeira coluna em relação ao da segunda; "
           "ganha/perde: em quantos datasets a primeira erra menos/mais.", ""]
    if n_rep.min() < n_rep.max():
        out += ["**Atenção: rodada incompleta (número de repetições diferente entre datasets).**", ""]

    for tam, g in d.groupby("batch"):
        W = por_dataset(g)
        out += [f"## Batches de {tam}", ""]
        out += ["### A. Calibração contra o quantificador bruto", ""]
        for v in ("iso_soma", "iso_proj", "firat", "iso_firat"):
            out += [f"**{v} × bruto**", "", md(comparar(W, v, "bruto")), ""]
        out += ["### B. Normalização combinada contra isolada", ""]
        for v in ("firat", "iso_firat"):
            out += [f"**{v} × iso_soma**", "", md(comparar(W, v, "iso_soma")), ""]
        out += ["### C. Controle: projeção no simplex contra divisão pela soma", "",
                md(comparar(W, "iso_proj", "iso_soma")), ""]

    with open(os.path.join(PASTA, "relatorio.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(out))
    print(f"relatório gravado em {os.path.join(PASTA, 'relatorio.md')}")


if __name__ == "__main__":
    main()
