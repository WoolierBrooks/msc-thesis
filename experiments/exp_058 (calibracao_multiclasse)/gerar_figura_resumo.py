"""Figura-resumo do exp_058 para o orientador (figuras/resumo_calibracao.{pdf,png}).

Dois painéis (batches de 100 e de 500). Para cada quantificador-base, a variação do AE de cada
dataset (média das 30 repetições) em relação ao quantificador sem calibração, com a normalização
isolada (isotônica + soma) e a combinada (Firat). Abaixo de 0%: a calibração erra menos. O
▼/▲ marcam diferença significativa, no sentido de quem ganha na maioria dos datasets, contra o sem calibração (Wilcoxon pareado, Holm entre os
10 quantificadores, alfa = 0,05).
"""
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

import analisar as A

HERE = os.path.dirname(os.path.abspath(__file__))
SERIES = [("iso_soma", "Normalização isolada (isotônica + soma)", "#257de0"),
          ("firat", "Normalização combinada (Firat)", "#f47230")]
MARCAS = [0.25, 0.5, 0.75, 1, 1.5, 2]
plt.rcParams.update({"font.size": 9.5, "axes.spines.top": False, "axes.spines.right": False})


def main():
    d = A.carregar(os.path.join(HERE, "resultados"))
    tams = sorted(d["batch"].unique())
    fig, eixos = plt.subplots(len(tams), 1, figsize=(10, 7.2), sharex=True)
    bases = A.BASES
    for ax, tam in zip(eixos, tams):
        W = A.por_dataset(d[d["batch"] == tam])
        for j, (v, rot, c) in enumerate(SERIES):
            pos = np.arange(len(bases)) + (j - .5) * .36
            dados = [np.log2(W.xs(b, level="base")[v] / W.xs(b, level="base")["bruto"]).values for b in bases]
            bp = ax.boxplot(dados, positions=pos, widths=.3, patch_artist=True,
                            medianprops=dict(color="#16202a", linewidth=1.3),
                            flierprops=dict(marker="o", markersize=2.5, markeredgewidth=0,
                                            markerfacecolor=c, alpha=.6),
                            whiskerprops=dict(color=c, linewidth=.9), capprops=dict(color=c, linewidth=.9))
            for caixa in bp["boxes"]:
                caixa.set(facecolor=c, edgecolor=c, alpha=.85)
            T = A.testes(W, v, "bruto").set_index("base")
            topo = max(np.max(x) for x in dados)
            for p, b in zip(pos, bases):
                if T.loc[b, "p_holm"] < A.ALFA:
                    ax.text(p, np.log2(2.25), "▼" if T.loc[b, "ganha"] > T.loc[b, "perde"] else "▲",
                            ha="center", va="center", fontsize=10, color=c)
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
    fig.suptitle("A normalização isolada reduz o erro; a combinada do Firat não", x=.01, ha="left",
                 fontsize=13, fontweight="bold")
    fig.text(.01, .94, "Variação do erro de cada dataset em relação ao quantificador sem calibração; "
             "abaixo de 0% (faixa azul), a calibração erra menos.\n"
             f"Cada caixa: {n} datasets (média de 30 repetições). ▼ / ▲ = erra menos / mais que o sem calibração "
             "na maioria dos datasets,\ncom diferença significativa (Wilcoxon pareado, correção de Holm, α = 0,05); "
             "sem marca = diferença não significativa.",
             ha="left", va="top", fontsize=9, color="#56636f", linespacing=1.5)
    eixos[0].legend(ncol=2, frameon=False, loc="lower left", bbox_to_anchor=(0, 1.08))
    fig.tight_layout(rect=(0, 0, 1, .86))
    for ext in ("pdf", "png"):
        fig.savefig(os.path.join(HERE, "figuras", f"resumo_calibracao.{ext}"), dpi=200)
    print("figuras/resumo_calibracao.{pdf,png}")


if __name__ == "__main__":
    main()
