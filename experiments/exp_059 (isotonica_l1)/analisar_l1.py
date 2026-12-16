"""Análise do exp_059 (isotônica L1): grava resultados/relatorio.md a partir de resultados/medias.csv.

Mesma medida e mesmos testes do exp_058 (funções importadas de exp_058/analisar.py): AE médio por
dataset (média das repetições), Wilcoxon pareado bilateral por dataset, Holm entre os 10
quantificadores-base de cada comparação, alfa = 0,05.

Comparações, para cada tamanho de batch:
  1. iso_l1_soma × iso_soma     isotônica L1 contra L2, com divisão pela soma (a pergunta)
  2. iso_l1_soma × bruto        a L1 contra o quantificador sem calibração
     iso_soma × bruto           a mesma referência com a L2, recalculada aqui
  3. iso_l1_firat × iso_firat   L1 contra L2 na normalização combinada
  4. iso_l1_firat × iso_l1_soma combinada contra isolada, com a L1
  5. iso_l1_proj × iso_l1_soma  controle: projeção contra soma, com a L1
  6. firat × iso_soma           a conclusão do exp_058, refeita com os valores recalculados aqui

Uso: python analisar_l1.py
"""
import importlib.util
import os

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location(
    "analisar058", os.path.join(os.path.dirname(HERE), "exp_058 (calibracao_multiclasse)", "analisar.py"))
A = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(A)

COMPARACOES = [
    ("iso_l1_soma", "iso_soma", "Isotônica L1 contra L2, com divisão pela soma"),
    ("iso_l1_soma", "bruto", "Isotônica L1 + soma contra o quantificador sem calibração"),
    ("iso_soma", "bruto", "Referência: isotônica L2 + soma contra o sem calibração (recalculada aqui)"),
    ("iso_l1_firat", "iso_firat", "Isotônica L1 contra L2, com a normalização combinada (Firat)"),
    ("iso_l1_firat", "iso_l1_soma", "Normalização combinada contra isolada, com a isotônica L1"),
    ("iso_l1_proj", "iso_l1_soma", "Controle: projeção no simplex contra divisão pela soma, com a L1"),
    ("firat", "iso_soma", "Conclusão do exp_058 refeita: Firat sobre as predições contra isotônica L2 + soma"),
]


def carregar():
    return pd.read_csv(os.path.join(HERE, "resultados", "medias.csv"))


def main():
    d = carregar()
    n_rep = d.groupby(["dataset", "batch"])["repetition"].nunique()
    out = ["# exp_059: isotônica L1 — relatório", "",
           f"{d['dataset'].nunique()} datasets, de {n_rep.min()} a {n_rep.max()} repetições por dataset, "
           f"{d['base'].nunique()} quantificadores-base. Unidade dos testes: o dataset (média das "
           "repetições). Wilcoxon pareado bilateral, Holm entre os quantificadores-base de cada "
           "tabela, α = 0,05. Variação: AE médio da primeira coluna em relação ao da segunda; "
           "ganha/perde: em quantos datasets a primeira erra menos/mais.", ""]
    for tam, g in d.groupby("batch"):
        W = A.por_dataset(g)
        out += [f"## Batches de {tam}", ""]
        for a, b, titulo in COMPARACOES:
            out += [f"### {titulo} ({a} × {b})", "", A.md(A.comparar(W, a, b)), ""]
    with open(os.path.join(HERE, "resultados", "relatorio.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(out))
    print("relatório gravado em resultados/relatorio.md")


if __name__ == "__main__":
    main()
