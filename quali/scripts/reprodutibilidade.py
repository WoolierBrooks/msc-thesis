"""Checagem de reprodutibilidade entre máquinas (cenário multiclasse).

As 23 bases mais baratas do multiclasse do exp_055 rodaram em uma máquina
Windows; as demais, no servidor Linux e em uma terceira máquina. Este script
reexecuta no Linux, com o código do exp_055 sem alterações, algumas tarefas
(base, repetição) que vieram do Windows e compara o AE de cada lote.

Saídas: quali/dados/reprodutibilidade.csv e quali/tabelas/reprodutibilidade.tex
Uso: python reprodutibilidade.py
"""
import os
import sys

import numpy as np
import pandas as pd

import config as C

TAREFAS = [("mhr", 0), ("cmc", 0)]          # (base, repetição - 1)
CHAVE = ["modelo", "variante", "batch"]


def main():
    sys.path.insert(0, C.EXP)
    import multiclasse as MC
    novas = []
    for ds, rep in TAREFAS:
        _, _, df, _, *_ = MC.run_task(ds, "quapy", None, rep)
        novas.append(df)
        print(f"reexecutado {ds} rep {rep + 1}")
    novo = pd.concat(novas)
    alvo = {(ds, rep + 1) for ds, rep in TAREFAS}
    partes = []
    for ch in pd.read_csv(C.CENARIOS["multiclasse"]["csv"], chunksize=5_000_000):
        ch = ch[[(d, r) in alvo for d, r in zip(ch["dataset"], ch["repetition"])]]
        if len(ch):
            partes.append(ch)
    antigo = pd.concat(partes)
    m = novo.merge(antigo, on=["dataset", "repetition"] + CHAVE, suffixes=("_linux", "_final"))
    m["dif"] = (m["erro_linux"] - m["erro_final"]).abs()
    m["metodo"] = [C.rotulo(a, b) for a, b in zip(m["modelo"], m["variante"])]
    res = m.groupby("metodo").agg(dif_media=("dif", "mean"), dif_max=("dif", "max"),
                                  ae_linux=("erro_linux", "mean"), ae_final=("erro_final", "mean"))
    res["dif_ae_medio"] = (res["ae_linux"] - res["ae_final"]).abs()
    res.to_csv(os.path.join(C.DADOS, "reprodutibilidade.csv"))
    print(res.to_string())
    macros(res)


def macros(res=None):
    """Iguais = diferença no AE médio da tarefa abaixo de 1e-6 (só erro de arredondamento)."""
    import analise as A
    if res is None:
        res = pd.read_csv(os.path.join(C.DADOS, "reprodutibilidade.csv"), index_col=0)
    iguais = res.index[res["dif_ae_medio"] < 1e-6]
    dif = res[res["dif_ae_medio"] >= 1e-6]
    with open(os.path.join(C.TABELAS, "reprodutibilidade.tex"), "w") as f:
        f.write("% gerado por scripts/reprodutibilidade.py — não editar à mão\n")
        f.write(f"\\newcommand{{\\ReproNIguais}}{{{len(iguais)}}}\n")
        f.write(f"\\newcommand{{\\ReproNMetodos}}{{{len(res)}}}\n")
        nomes = list(dif.index)
        lista = (", ".join(nomes[:-1]) + " e " + nomes[-1]) if len(nomes) > 1 else "".join(nomes)
        f.write(f"\\newcommand{{\\ReproMetodosDif}}{{{lista}}}\n")
        f.write(f"\\newcommand{{\\ReproDifAEMax}}{{{A.num(dif['dif_ae_medio'].max() if len(dif) else 0, 4)}}}\n")
        f.write(f"\\newcommand{{\\ReproDifLoteMax}}{{{A.num(dif['dif_max'].max() if len(dif) else 0, 3)}}}\n")
        f.write(f"\\newcommand{{\\ReproTarefas}}{{{len(TAREFAS)}}}\n")
    # tabela para o material suplementar
    with open(os.path.join(C.TABELAS, "reprodutibilidade_tab.tex"), "w") as f:
        f.write("% gerado por scripts/reprodutibilidade.py — não editar à mão\n")
        f.write("\\begin{tabular}{lcccc}\n\\toprule\n")
        f.write("Método & AE médio, servidor & AE médio, final & Diferença & Maior diferença por lote \\\\\n\\midrule\n")
        for m, r in res.sort_values("dif_ae_medio", ascending=False).iterrows():
            def sci(x):
                if x == 0:
                    return "0"
                if x >= 1e-3:
                    return A.num(x, 4)
                mant, e = f"{x:.1e}".split("e")
                return f"${mant.replace('.', '{,}')} \\times 10^{{{int(e)}}}$"
            f.write(f"{m} & {A.num(r['ae_linux'], 4)} & {A.num(r['ae_final'], 4)} & "
                    f"{sci(r['dif_ae_medio'])} & {sci(r['dif_max'])} \\\\\n")
        f.write("\\bottomrule\n\\end{tabular}\n")


if __name__ == "__main__":
    if "--so-macros" in sys.argv:
        macros()
    else:
        main()
