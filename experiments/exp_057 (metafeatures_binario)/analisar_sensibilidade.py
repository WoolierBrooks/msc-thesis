"""Análise das partes "tamanho" e "nlotes" do exp_057.

tamanho: para cada n (50, 100, 250, 500, 1000), AE médio por dataset de cada configuração do
         MRQ e de cada referência, e vitórias × derrotas contra o EMQ no mesmo n. Em n = 500,
         as configurações do MRQ vêm da parte principal e as referências agregativas do
         exp_055 (mesmos batches de teste).
nlotes:  para cada B (100, 250, 500, 1008, 2000, 4000), AE médio por dataset de cada
         configuração; B = 1008 vem da parte principal.
Saída: relatorio_sensibilidade.md e agg/sensibilidade_*.csv.
Uso: python agregar.py && python analisar_sensibilidade.py
"""
import os

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(HERE))
AGG = os.path.join(HERE, "agg")
REFS055 = {"CC": "ref|CC", "PCC": "ref|PCC", "ACC": "ref|ACC", "PACC": "ref|PACC", "EMQ": "ref|EMQ",
           "EMQ_BCTS": "ref|EMQ_BCTS", "DyS": "ref|DyS", "KDEyML": "ref|KDEyML"}


def ler(parte):
    p = os.path.join(AGG, f"{parte}.csv")
    if not os.path.exists(p):
        return None
    d = pd.read_csv(p)
    d["ae"] = d.soma / d.n_lotes
    return d


def refs055():
    d = pd.read_csv(os.path.join(RAIZ, "quali", "dados", "agg_binario.csv"))
    d = d[d.variante == "-"]
    return pd.DataFrame({"dataset": d.dataset, "rep": d.repetition, "n": 500, "B": 1008,
                         "config": d.modelo.map(REFS055), "ae": d["sum"] / d["count"]})


def por_dataset(d, eixo):
    """AE médio por (valor do eixo, config, dataset), só com pares (dataset, rep) completos."""
    out = []
    for v, g in d.groupby(eixo):
        cont = g.groupby(["dataset", "rep"]).config.nunique()
        completos = set(cont[cont == cont.max()].index)
        g = g[[(a, b) in completos for a, b in zip(g.dataset, g.rep)]]
        m = g.groupby(["config", "dataset"]).ae.mean().reset_index()
        m[eixo] = v
        out.append(m)
    return pd.concat(out) if out else None


def main():
    linhas = ["# exp_057: sensibilidade ao tamanho do batch e ao nº de batches de treinamento\n"]
    princ = ler("principal")
    tam = ler("tamanho")
    if tam is not None:
        extra = []
        if princ is not None:
            extra.append(princ[princ.config.isin(tam.config.unique()) & ~princ.config.str.startswith("ref|")])
            pares = set(zip(princ.dataset, princ.rep))
            r = refs055()
            extra.append(r[[(a, b) in pares for a, b in zip(r.dataset, r.rep)]])
        tam = tam[tam.config != "ref|HDx"]      # HDx só na parte naoagreg (n = 500)
        d = pd.concat([tam] + extra, ignore_index=True)
        M = por_dataset(d, "n")
        M.to_csv(os.path.join(AGG, "sensibilidade_tamanho.csv"), index=False)
        tab = M.pivot_table(index="config", columns="n", values="ae", aggfunc="mean")
        emq = M[M.config == "ref|EMQ"].set_index(["n", "dataset"]).ae
        vit = {}
        for (c, n), g in M.groupby(["config", "n"]):
            e = emq.reindex(pd.MultiIndex.from_arrays([[n] * len(g), g.dataset])).values
            vit[(c, n)] = f"{int((g.ae.values < e - 1e-6).sum())}×{int((g.ae.values > e + 1e-6).sum())}"
        linhas.append("## Tamanho do batch: AE médio (vitórias × derrotas contra o EMQ no mesmo n)\n")
        cols = sorted(tab.columns)
        linhas.append("| config | " + " | ".join(f"n = {c}" for c in cols) + " |")
        linhas.append("|---|" + "---|" * len(cols))
        for c in tab.sort_values(cols[-1] if cols else None).index:
            cel = [f"{tab.loc[c, n]:.4f} ({vit.get((c, n), '')})" if not np.isnan(tab.loc[c, n]) else "" for n in cols]
            linhas.append(f"| {c} | " + " | ".join(cel) + " |")
    nl = ler("nlotes")
    if nl is not None:
        if princ is not None:
            nl = pd.concat([nl, princ[princ.config.isin(nl.config.unique())]], ignore_index=True)
        M = por_dataset(nl, "B")
        M.to_csv(os.path.join(AGG, "sensibilidade_nlotes.csv"), index=False)
        tab = M.pivot_table(index="config", columns="B", values="ae", aggfunc="mean")
        cols = sorted(tab.columns)
        linhas.append("\n## Nº de batches de treinamento: AE médio por B\n")
        linhas.append("| config | " + " | ".join(f"B = {c}" for c in cols) + " |")
        linhas.append("|---|" + "---|" * len(cols))
        for c in tab.index:
            linhas.append(f"| {c} | " + " | ".join(f"{tab.loc[c, b]:.4f}" for b in cols) + " |")
    with open(os.path.join(HERE, "relatorio_sensibilidade.md"), "w") as f:
        f.write("\n".join(linhas) + "\n")
    print("\n".join(linhas[:60]))


if __name__ == "__main__":
    main()
