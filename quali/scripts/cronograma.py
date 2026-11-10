"""Gera a tabela do cronograma a partir de quali/cronograma.csv (editável).

Saída: quali/tabelas/cronograma.tex
"""
import os

import pandas as pd

import config as C


def main():
    d = pd.read_csv(os.path.join(C.QUALI, "cronograma.csv"), sep=";")
    meses = list(d.columns[1:])
    os.makedirs(C.TABELAS, exist_ok=True)
    with open(os.path.join(C.TABELAS, "cronograma.tex"), "w") as f:
        f.write("% gerado por scripts/cronograma.py a partir de cronograma.csv — não editar à mão\n")
        f.write("\\setlength{\\tabcolsep}{3pt}\n")
        f.write("\\begin{tabular}{p{0.33\\textwidth}" + "c" * len(meses) + "}\n\\toprule\n")
        f.write("Atividade & " + " & ".join(m.capitalize() for m in meses) + " \\\\\n\\midrule\n")
        for i, row in d.iterrows():
            marcas = ["X" if int(row[m]) else "" for m in meses]
            ativ = str(row['atividade']).replace("_", "\\_")
            f.write(f"{i + 1}. {ativ} & " + " & ".join(marcas) + " \\\\\n")
        f.write("\\bottomrule\n\\end{tabular}\n")


if __name__ == "__main__":
    main()
