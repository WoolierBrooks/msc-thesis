"""Gera a página de resultados do exp_058 (pagina/calibracao_multiclasse.html).

Lê resultados/medias.csv (+ resultados_kdey/medias.csv), conferencia_fm.md e, quando existe, os
resultados do exp_059 (isotônica L1), calcula médias e
testes com as funções de analisar.py e injeta os números em pagina/modelo.html. Nada é digitado à
mão: para atualizar a página, rode de novo `python gerar_pagina.py`.
"""
import datetime as dt
import json
import os
import re

import numpy as np
import pandas as pd

import analisar as A

HERE = os.path.dirname(os.path.abspath(__file__))
VARIANTES = ["bruto", "iso_soma", "iso_proj", "firat", "iso_firat"]
COMPARACOES = [("iso_soma", "bruto"), ("iso_proj", "bruto"), ("firat", "bruto"),
               ("iso_firat", "bruto"), ("firat", "iso_soma"), ("iso_firat", "iso_soma"),
               ("iso_proj", "iso_soma")]


def esperados():
    """Datasets do protocolo que carregam (o CSV do spectrometer não está no disco)."""
    import rodar
    nomes = []
    for ds, src, meta in rodar.P.ALL_ENTRIES:
        if src == "local" and not os.path.exists(meta[0]):
            continue
        nomes.append(ds)
    return nomes


def nome_curto(ds):
    m = re.match(r"dataset_(\d+)_amazon-commerce-reviews(_seed_(\d))?", ds)
    if m:
        return f"amazon-{m.group(1)}" + (f" (semente {m.group(3)})" if m.group(3) else "")
    return ds.replace(".csv", "").lstrip("!").replace("dataset_372_", "")


def tabela_fm():
    linhas = open(os.path.join(HERE, "conferencia_fm.md"), encoding="utf-8").read().splitlines()
    rows = [l for l in linhas if l.startswith("| ") and not l.startswith("| dataset")]
    out = []
    for r in rows:
        c = [x.strip() for x in r.strip("|").split("|")]
        out.append(dict(dataset=c[0], C=int(c[1]), ml=float(c[2]), quali=float(c[3]),
                        corrigido=float(c[7]), firat=float(c[8])))
    return out


V_L1 = ["bruto", "iso_soma", "iso_l1_soma", "iso_firat", "iso_l1_firat"]
COMP_L1 = [("iso_l1_soma", "iso_soma"), ("iso_l1_firat", "iso_firat"), ("iso_l1_soma", "bruto")]


def linhas_teste(T):
    return [dict(base=r.base, a=float(r.ae_a), b=float(r.ae_b), delta=float(r.delta),
                 ganha=int(r.ganha), perde=int(r.perde), n=int(r.n), p=float(r.p_holm),
                 sig=bool(r.p_holm < A.ALFA)) for r in T.itertuples()]


def main():
    d = A.carregar(os.path.join(HERE, "resultados"))
    todos = esperados()
    n_rep = d.groupby("dataset")["repetition"].nunique()
    completos = sorted(n_rep[n_rep == n_rep.max()].index)
    d = d[d["dataset"].isin(completos)]
    C = d.groupby("dataset")["n_classes"].first().to_dict()
    out = dict(gerado=dt.datetime.now().astimezone().isoformat(timespec="minutes"),
               n_datasets=len(completos), n_esperados=len(todos), n_rep=int(n_rep.max()),
               faltando=[nome_curto(x) for x in todos if x not in completos],
               bases=A.BASES, variantes=VARIANTES, medias={}, testes={}, por_dataset={},
               fm=tabela_fm(), classes=[int(min(C.values())), int(max(C.values()))])
    for tam, g in d.groupby("batch"):
        W = A.por_dataset(g)
        t = str(int(tam))
        out["medias"][t] = {b: {v: float(W.xs(b, level="base")[v].mean()) for v in VARIANTES}
                            for b in A.BASES}
        out["testes"][t] = {f"{a}|{b}": linhas_teste(A.testes(W, a, b)) for a, b in COMPARACOES}
        out["por_dataset"][t] = [[nome_curto(ds), int(C[ds]), base] +
                                 [round(float(W.loc[(ds, base), v]), 6) for v in VARIANTES]
                                 for ds, base in W.index]
    # exp_059 (isotônica L1), quando os resultados existem
    arq_l1 = os.path.join(os.path.dirname(HERE), "exp_059 (isotonica_l1)", "resultados", "medias.csv")
    if os.path.exists(arq_l1):
        d1 = pd.read_csv(arq_l1)
        out["l1"] = dict(variantes=V_L1, n_datasets=int(d1["dataset"].nunique()), testes={},
                         por_dataset={})
        for tam, g in d1.groupby("batch"):
            W = A.por_dataset(g)
            t = str(int(tam))
            out["l1"]["testes"][t] = {f"{a}|{b}": linhas_teste(A.testes(W, a, b)) for a, b in COMP_L1}
            out["l1"]["por_dataset"][t] = [[nome_curto(ds), base] +
                                           [round(float(W.loc[(ds, base), v]), 6) for v in V_L1]
                                           for ds, base in W.index]
    modelo = open(os.path.join(HERE, "pagina", "modelo.html"), encoding="utf-8").read()
    html = modelo.replace("/*DADOS*/null", json.dumps(out, ensure_ascii=False, separators=(",", ":")))
    with open(os.path.join(HERE, "pagina", "calibracao_multiclasse.html"), "w", encoding="utf-8") as f:
        f.write(html)
    print(f"página gerada: {out['n_datasets']} de {out['n_esperados']} datasets; "
          f"faltando: {out['faltando']}; {len(html) / 1024:.0f} KB")


if __name__ == "__main__":
    main()
