"""Análise do exp_060 (calibração linear direta): grava resultados/relatorio.md.

Mesma medida e mesmos testes do exp_058 (funções de exp_058/analisar.py): AE médio por dataset
(média das repetições), Wilcoxon pareado bilateral por dataset, Holm entre os 10 quantificadores-base
de cada comparação, alfa = 0,05.

Uso: python analisar_linear.py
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
    ("lin_conj", "bruto", "Linear direta (A·p̂ + b) contra o quantificador sem calibração"),
    ("lin_conj", "iso_soma", "Linear direta (A·p̂ + b) contra isotônica por classe + soma"),
    ("lin_conj", "firat", "Linear direta (A·p̂ + b) contra o Firat ao pé da letra (p̂ ≈ X·p, invertido)"),
    ("lin_conj", "lin_classe", "A cheia contra A diagonal (uma reta por classe): efeito de ligar as classes"),
    ("iso_lin_conj", "iso_soma", "Isotônica e depois A·z + b, contra isotônica + soma"),
    ("iso_soma", "bruto", "Referência: isotônica + soma contra o sem calibração (recalculada aqui)"),
]


def carregar():
    return pd.read_csv(os.path.join(HERE, "resultados", "medias.csv"))


def main():
    d = carregar()
    n_rep = d.groupby(["dataset", "batch"])["repetition"].nunique()
    out = ["# exp_060: calibração linear direta (A·p̂ + b) — relatório", "",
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
