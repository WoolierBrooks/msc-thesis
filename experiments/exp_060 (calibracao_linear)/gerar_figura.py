"""Figura do exp_060 para o orientador (figuras/linear_direta.{pdf,png}), a partir de resultados/medias.csv.

Mesmo formato da figura-resumo do exp_058: para cada quantificador-base, a variação do AE de cada
dataset (média das 30 repetições) em relação ao quantificador sem calibração, com a isotônica por
classe + soma, a regressão linear direta (A·p̂ + b, renormalizada) e o Firat ao pé da letra
(p̂ ≈ X·p, invertido no simplex). ▼/▲ marcam diferença significativa contra o sem calibração
(Wilcoxon pareado, Holm entre os 10 quantificadores, alfa = 0,05), no sentido de quem ganha na
maioria dos datasets.
"""
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

import analisar_linear as AL

A = AL.A
HERE = os.path.dirname(os.path.abspath(__file__))
SERIES = [("iso_soma", "isotônica por classe + soma", "#257de0"),
          ("lin_conj", "linear direta A·p̂ + b (proposta)", "#00b894"),
          ("firat", "Firat ao pé da letra (p̂ ≈ X·p, invertido)", "#f47230")]
MARCAS = [0.25, 0.5, 0.75, 1, 1.5, 2]
plt.rcParams.update({"font.size": 9.5, "axes.spines.top": False, "axes.spines.right": False})


def main():
    d = AL.carregar()
    tams = sorted(d["batch"].unique())
    fig, eixos = plt.subplots(len(tams), 1, figsize=(10.5, 7.2), sharex=True)
    bases = A.BASES
    larg = 0.8 / len(SERIES)
    for ax, tam in zip(eixos, tams):
        W = A.por_dataset(d[d["batch"] == tam])
        for j, (v, rot, c) in enumerate(SERIES):
            pos = np.arange(len(bases)) + (j - (len(SERIES) - 1) / 2) * larg
            dados = [np.log2(W.xs(b, level="base")[v] / W.xs(b, level="base")["bruto"]).values for b in bases]
            bp = ax.boxplot(dados, positions=pos, widths=larg * .85, patch_artist=True,
                            medianprops=dict(color="#16202a", linewidth=1.2),
                            flierprops=dict(marker="o", markersize=2.3, markeredgewidth=0,
                                            markerfacecolor=c, alpha=.6),
                            whiskerprops=dict(color=c, linewidth=.9), capprops=dict(color=c, linewidth=.9))
            for caixa in bp["boxes"]:
                caixa.set(facecolor=c, edgecolor=c, alpha=.85)
            T = A.testes(W, v, "bruto").set_index("base")
            for p, b in zip(pos, bases):
                if T.loc[b, "p_holm"] < A.ALFA:
                    ax.text(p, np.log2(2.25), "▼" if T.loc[b, "ganha"] > T.loc[b, "perde"] else "▲",
                            ha="center", va="center", fontsize=9, color=c)
            ax.plot([], [], "s", color=c, label=rot, markersize=8)
        ax.axhline(0, color="#56636f", linewidth=1.1)
        ax.axhspan(np.log2(0.15), 0, color="#257de0", alpha=.04, zorder=0)
        ax.set_ylim(np.log2(0.15), np.log2(2.6))
        ax.set_yticks(np.log2(MARCAS), [("0%" if r == 1 else f"{(r - 1) * 100:+.0f}%") for r in MARCAS])
        ax.set_ylabel("variação do erro\nem relação ao sem calibração")
        ax.set_title(f"Batches de {int(tam)} instâncias", loc="left", fontsize=10.5, fontweight="bold")
        ax.grid(axis="y", color="#e9eef2", linewidth=.8)
    eixos[-1].set_xticks(range(len(bases)), bases)
    n = d["dataset"].nunique()
    fig.suptitle("Regressão direta A·p̂ + b: tão boa quanto a isotônica, bem melhor que o Firat ao pé da letra",
                 x=.01, ha="left", fontsize=12.5, fontweight="bold")
    fig.text(.01, .94, "Variação do erro de cada dataset em relação ao quantificador sem calibração; abaixo de 0% "
             "(faixa azul), a calibração erra menos.\n"
             f"Cada caixa: {n} datasets (média de 30 repetições). ▼ / ▲ = erra menos / mais que o sem calibração "
             "na maioria dos datasets,\ncom diferença significativa (Wilcoxon pareado, correção de Holm, α = 0,05); "
             "sem marca = diferença não significativa.",
             ha="left", va="top", fontsize=9, color="#56636f", linespacing=1.5)
    eixos[0].legend(ncol=3, frameon=False, loc="lower left", bbox_to_anchor=(0, 1.08), fontsize=9)
    fig.tight_layout(rect=(0, 0, 1, .86))
    os.makedirs(os.path.join(HERE, "figuras"), exist_ok=True)
    for ext in ("pdf", "png"):
        fig.savefig(os.path.join(HERE, "figuras", f"linear_direta.{ext}"), dpi=200)
    print("figuras/linear_direta.{pdf,png}")


if __name__ == "__main__":
    main()
