"""Agrega os resultados brutos do exp_055 em quali/dados/.

Saídas, por cenário (binario, multiclasse):
  agg_<cenario>.csv       (dataset, repetition, modelo, variante) -> soma e nº de AE
  agg_<cenario>_prev.csv  só binário: idem, também por prevalência real da classe 1
  info_<cenario>.csv      nº de classes de cada dataset
O CSV bruto pode estar crescendo (experimento em andamento): linhas truncadas
são descartadas aqui e tarefas incompletas são descartadas na análise.
Usa cache: só reprocessa se o tamanho ou a data do CSV bruto mudarem.

Uso: python agregar.py [binario|multiclasse ...]
"""
import json
import os
import sys

import pandas as pd

from config import CENARIOS, DADOS

CHAVES = ["dataset", "repetition", "modelo", "variante"]


def assinatura(path):
    st = os.stat(path)
    return {"tamanho": st.st_size, "mtime": st.st_mtime}


def agregar(nome, chave="csv", sufixo=""):
    cen = CENARIOS[nome]
    src = cen[chave]
    if not os.path.exists(src):
        print(f"[{nome}] sem resultados ainda ({src})")
        return
    os.makedirs(DADOS, exist_ok=True)
    out = os.path.join(DADOS, f"agg_{nome}{sufixo}.csv")
    meta = os.path.join(DADOS, f"agg_{nome}{sufixo}.json")
    sig = assinatura(src)
    if os.path.exists(out) and os.path.exists(meta):
        with open(meta) as f:
            if json.load(f) == sig:
                print(f"[{nome}] cache válido, nada a fazer")
                return

    cols = CHAVES + ["n_classes_original", "erro"] + (["prev_real"] if cen["tem_prev"] else [])
    acc, accp, ncl = None, None, {}
    leitor = pd.read_csv(src, usecols=cols, chunksize=4_000_000, on_bad_lines="skip",
                         dtype={"dataset": "category", "modelo": "category",
                                "variante": "category"})
    for ch in leitor:
        for c in ("repetition", "erro", "n_classes_original") + (("prev_real",) if cen["tem_prev"] else ()):
            ch[c] = pd.to_numeric(ch[c], errors="coerce")
        ch = ch.dropna()
        g = ch.groupby(CHAVES, observed=True)["erro"].agg(["sum", "count"])
        acc = g if acc is None else acc.add(g, fill_value=0)
        for ds, n in ch.groupby("dataset", observed=True)["n_classes_original"].first().items():
            ncl[str(ds)] = int(n)
        if cen["tem_prev"]:
            ch["prev"] = ch["prev_real"].round(2)
            gp = ch.groupby(CHAVES + ["prev"], observed=True)["erro"].agg(["sum", "count"])
            accp = gp if accp is None else accp.add(gp, fill_value=0)

    acc.reset_index().to_csv(out, index=False)
    if accp is not None:
        accp.reset_index().to_csv(os.path.join(DADOS, f"agg_{nome}{sufixo}_prev.csv"), index=False)
    if not sufixo:
        pd.Series(ncl, name="n_classes").rename_axis("dataset").reset_index().to_csv(
            os.path.join(DADOS, f"info_{nome}.csv"), index=False)
    with open(meta, "w") as f:
        json.dump(sig, f)
    print(f"[{nome}] {len(acc)} grupos agregados")


if __name__ == "__main__":
    for nome in (sys.argv[1:] or list(CENARIOS)):
        agregar(nome)
        agregar(nome, "csv_mrq", "_mrq056")
