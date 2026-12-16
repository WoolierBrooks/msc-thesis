"""Figura do exp_059 para o orientador (figuras/l1_vs_l2.{pdf,png}), a partir de resultados/medias.csv.

Dois painéis (batches de 100 e de 500). Para cada quantificador-base, a variação do AE de cada
dataset (média das 30 repetições) com a isotônica L1 em relação à isotônica L2, com divisão pela
soma e com a normalização combinada do Firat. Abaixo de 0%: a L1 erra menos. ▼/▲ marcam diferença
significativa (Wilcoxon pareado, Holm entre os 10 quantificadores, alfa = 0,05), no sentido de quem
ganha na maioria dos datasets; sem marca, diferença não significativa.
"""
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

import analisar_l1 as AL

A = AL.A
HERE = os.path.dirname(os.path.abspath(__file__))
SERIES = [("iso_l1_soma", "iso_soma", "com divisão pela soma (normalização isolada)", "#257de0"),
          ("iso_l1_firat", "iso_firat", "com a normalização combinada (Firat)", "#f47230")]
MARCAS = [0.8, 0.9, 1, 1.1, 1.25]
plt.rcParams.update({"font.size": 9.5, "axes.spines.top": False, "axes.spines.right": False})


def main():
    d = AL.carregar()
    tams = sorted(d["batch"].unique())
    fig, eixos = plt.subplots(len(tams), 1, figsize=(10, 6.6), sharex=True)
    bases = A.BASES
    lo, hi = np.log2(0.75), np.log2(1.33)
    for ax, tam in zip(eixos, tams):
        W = A.por_dataset(d[d["batch"] == tam])
        for j, (a, b, rot, c) in enumerate(SERIES):
            pos = np.arange(len(bases)) + (j - .5) * .36
            dados = [np.clip(np.log2(W.xs(x, level="base")[a] / W.xs(x, level="base")[b]).values, lo, hi)
                     for x in bases]
            bp = ax.boxplot(dados, positions=pos, widths=.3, patch_artist=True,
                            medianprops=dict(color="#16202a", linewidth=1.3),
                            flierprops=dict(marker="o", markersize=2.5, markeredgewidth=0,
                                            markerfacecolor=c, alpha=.6),
                            whiskerprops=dict(color=c, linewidth=.9), capprops=dict(color=c, linewidth=.9))
            for caixa in bp["boxes"]:
                caixa.set(facecolor=c, edgecolor=c, alpha=.85)
            T = A.testes(W, a, b).set_index("base")
            for p, x in zip(pos, bases):
                if T.loc[x, "p_holm"] < A.ALFA:
                    ax.text(p, np.log2(1.29), "▼" if T.loc[x, "ganha"] > T.loc[x, "perde"] else "▲",
                            ha="center", va="center", fontsize=10, color=c)
            ax.plot([], [], "s", color=c, label=rot, markersize=8)
        ax.axhline(0, color="#56636f", linewidth=1.1)
        ax.set_ylim(lo, hi)
        ax.set_yticks(np.log2(MARCAS), [("0%" if r == 1 else f"{(r - 1) * 100:+.0f}%") for r in MARCAS])
        ax.set_ylabel("variação do erro da L1\nem relação à L2")
        ax.set_title(f"Batches de {int(tam)} instâncias", loc="left", fontsize=10.5, fontweight="bold")
        ax.grid(axis="y", color="#e9eef2", linewidth=.8)
    eixos[-1].set_xticks(range(len(bases)), bases)
    n = d["dataset"].nunique()
    fig.suptitle("Isotônica com perda L1 ou L2: com divisão pela soma, o erro é o mesmo", x=.01,
                 ha="left", fontsize=13, fontweight="bold")
    fig.text(.01, .94, "Variação do erro de cada dataset com a isotônica L1 (mediana por trecho) em relação "
             "à L2 (média por trecho); abaixo de 0%, a L1 erra menos.\n"
             f"Cada caixa: {n} datasets (média de 30 repetições); valores além de −25% e +33% ficam na borda. "
             "▼ / ▲ = a L1 erra menos / mais na maioria dos datasets,\ncom diferença significativa "
             "(Wilcoxon pareado, correção de Holm, α = 0,05); sem marca = diferença não significativa.",
             ha="left", va="top", fontsize=9, color="#56636f", linespacing=1.5)
    eixos[0].legend(ncol=2, frameon=False, loc="lower left", bbox_to_anchor=(0, 1.08))
    fig.tight_layout(rect=(0, 0, 1, .855))
    os.makedirs(os.path.join(HERE, "figuras"), exist_ok=True)
    for ext in ("pdf", "png"):
        fig.savefig(os.path.join(HERE, "figuras", f"l1_vs_l2.{ext}"), dpi=200)
    print("figuras/l1_vs_l2.{pdf,png}")


if __name__ == "__main__":
    main()
