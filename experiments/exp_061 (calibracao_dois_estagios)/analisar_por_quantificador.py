"""Avaliação por quantificador-base no exp_061, a pedido do orientador: grava
resultados/por_quantificador.md e resultados/por_quantificador.csv.

Para cada tamanho de batch, quantificador-base e variante, incluindo o bruto (a predição do
quantificador-base, sem calibração):
  - média e mediana, entre os 40 datasets, do MAE de cada dataset. O MAE de um batch é o erro
    absoluto médio entre as classes; o de um dataset é a média nos 1000 batches de teste de cada
    repetição e depois nas 30 repetições;
  - teste de Wilcoxon pareado por dataset (40 pares), bilateral, contra o bruto e contra a
    isotônica L1 + soma, com correção de Holm entre os 10 quantificadores de cada comparação
    (como em relatorio.md), α = 0,05.

Uso: python analisar_por_quantificador.py
"""
import os

import pandas as pd

import analisar as AN

A = AN.A
HERE = os.path.dirname(os.path.abspath(__file__))
ORDEM = ["bruto", "iso_soma", "iso_l1_soma", "firat", "firat_iso", "lin_conj", "lin_iso",
         "lin_simplex", "lin_simplex_iso"]
REFS = ("bruto", "iso_l1_soma")


def f(x, n=4):
    return f"{x:.{n}f}".replace(".", ",")


def teste(T, base):
    """Texto de uma célula de teste: variação do MAE médio, ganha/perde e p de Holm."""
    r = T.loc[base]
    sig = r["p_holm"] < A.ALFA
    txt = (f"{r['delta']:+.1%}" + f" ({r['ganha']}/{r['perde']}; p = {r['p_holm']:.1e})").replace(".", ",")
    return f"**{txt}**" if sig else txt


def main():
    d = AN.carregar()
    n_ds = d["dataset"].nunique()
    linhas, out = [], [
        "# exp_061: avaliação por quantificador-base", "",
        f"{n_ds} datasets, 30 repetições, 1000 batches de teste por repetição. MAE de um dataset: erro "
        "absoluto médio entre as classes, em média nos batches de teste e nas repetições. MAE médio e "
        f"mediano: média e mediana desse valor entre os {n_ds} datasets (em negrito, o menor de cada "
        "quantificador). Testes: Wilcoxon pareado por dataset, bilateral, contra o bruto (a predição "
        "do quantificador-base) e contra a isotônica L1 + soma, com Holm entre os 10 quantificadores "
        "de cada comparação, α = 0,05. Em cada célula: variação do MAE médio, datasets em que a "
        "variante erra menos/mais, p ajustado; em negrito, as diferenças significativas.", ""]
    for tam, g in d.groupby("batch"):
        W = A.por_dataset(g)
        T = {(v, r): A.testes(W, v, r).set_index("base") for v in ORDEM for r in REFS if v != r}
        out += [f"## Batches de {tam}", ""]
        for base in A.BASES:
            Wb = W.xs(base, level="base")
            med, mdn = Wb[ORDEM].mean(), Wb[ORDEM].median()
            out += [f"### {base}", "",
                    "| variante | MAE médio | MAE mediano | × bruto | × isotônica L1 + soma |",
                    "|---|---|---|---|---|"]
            for v in ORDEM:
                c = [("—" if v == r else teste(T[(v, r)], base)) for r in REFS]
                m = f"**{f(med[v])}**" if med[v] == med.min() else f(med[v])
                n = f"**{f(mdn[v])}**" if mdn[v] == mdn.min() else f(mdn[v])
                nome = "bruto (raw, sem calibração)" if v == "bruto" else AN.NOMES[v]
                out.append(f"| {nome} | {m} | {n} | {c[0]} | {c[1]} |")
                linhas.append(dict(batch=tam, base=base, variante=v, mae_medio=med[v], mae_mediano=mdn[v],
                                   **{f"{k}_{r}": (T[(v, r)].loc[base, k] if v != r else None)
                                      for r in REFS for k in ("delta", "ganha", "perde", "p_holm")}))
            out.append("")
    with open(os.path.join(HERE, "resultados", "por_quantificador.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(out))
    pd.DataFrame(linhas).to_csv(os.path.join(HERE, "resultados", "por_quantificador.csv"), index=False)
    print("resultados/por_quantificador.{md,csv}")


if __name__ == "__main__":
    main()
