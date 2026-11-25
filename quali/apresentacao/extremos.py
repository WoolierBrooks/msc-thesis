# -*- coding: utf-8 -*-
"""Estimativas do MRQ principal e do EMQ nos batches binários com prevalência real extrema.

Responde à pergunta provável sobre o slide 20: por que, exatamente na prevalência zero, o EMQ
erra menos que o MRQ na maioria dos datasets, se nas prevalências próximas (0,05 e 0,95) é o
contrário. Lê os resultados por batch (referências do exp_055, MRQ do exp_056, os mesmos
arquivos da quali) em blocos, porque têm cerca de 1,7 GB, e grava figuras/extremos.json,
usado por conteudo.py.

Uso: python extremos.py
"""
import json
import os
import sys

import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
QUALI = os.path.dirname(AQUI)
sys.path.insert(0, os.path.join(QUALI, "scripts"))
import analise as A  # noqa: E402
import config as C  # noqa: E402

NIVEIS = (0.0, 0.05, 0.95, 1.0)
TOL = 0.001  # estimativa "praticamente na borda": abaixo de 0,001 (p = 0) ou acima de 0,999 (p = 1)


def ler(path, modelo, variante):
    partes = []
    for ch in pd.read_csv(path, usecols=["modelo", "variante", "prev_real", "prev_pred", "erro"], chunksize=4_000_000):
        ch = ch[(ch.modelo == modelo) & (ch.variante == variante)]
        ch = ch[ch.prev_real.round(2).isin(NIVEIS)]
        partes.append(ch[["prev_real", "prev_pred", "erro"]])
    d = pd.concat(partes)
    d["nivel"] = d.prev_real.round(2)
    return d


def resumo(d):
    out = {}
    for nivel, g in d.groupby("nivel"):
        borda = (g.prev_pred < TOL) if nivel == 0.0 else (g.prev_pred > 1 - TOL) if nivel == 1.0 else None
        out[f"{nivel:g}"] = {
            "n_batches": int(len(g)),
            "estimativa_media": float(g.prev_pred.mean()),
            "estimativa_mediana": float(g.prev_pred.median()),
            "frac_na_borda": None if borda is None else float(borda.mean()),
            "ae_medio": float(g.erro.mean()),
        }
    return out


def main():
    cen = C.CENARIOS["binario"]
    principal = json.load(open(os.path.join(QUALI, "dados", "resumo_binario.json")))["principal"]
    assert C.rotulo("nosyn_gbr", "emq1") == principal, principal
    assert C.rotulo("EMQ", "-") == "EMQ"
    mrq = ler(cen["csv_mrq"], "nosyn_gbr", "emq1")
    emq = ler(cen["csv"], "EMQ", "-")
    # fração de datasets em que o principal erra menos, por prevalência (a mesma conta da Figura 4 do texto)
    d = A.dados_prevalencia("binario", [principal, "EMQ"])
    g = d.groupby(["metodo", "dataset", "prev"])[["sum", "count"]].sum()
    ae = (g["sum"] / g["count"]).unstack(0)
    dif = (ae[principal] - ae["EMQ"]).unstack("prev")
    venc = {f"{p:g}": float((dif[p].dropna() < 0).mean()) for p in dif.columns}
    saida = {"principal": principal, "referencia": "EMQ", "tolerancia_borda": TOL,
             "frac_datasets_principal_melhor": venc,
             "fonte": {"MRQ": os.path.relpath(cen["csv_mrq"], QUALI), "EMQ": os.path.relpath(cen["csv"], QUALI)},
             "MRQ": resumo(mrq), "EMQ": resumo(emq)}
    path = os.path.join(AQUI, "figuras", "extremos.json")
    json.dump(saida, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for k in ("MRQ", "EMQ"):
        print(k, {n: (round(v["estimativa_mediana"], 4), v["frac_na_borda"] and round(v["frac_na_borda"], 3)) for n, v in saida[k].items()})


if __name__ == "__main__":
    main()
