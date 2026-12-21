"""Figura do exp_062 (figuras/ligacao.{pdf,png}), a partir de resultados/medias.csv (aceita parciais).

Para cada quantificador-base, a variação do MAE de cada dataset em relação à isotônica por classe +
soma (a melhor calibração até o exp_061), para as correções que ligam as classes. Abaixo de 0%: a
ligação erra menos que a isotônica. ▼/▲: diferença significativa contra a isotônica (Wilcoxon
pareado, Holm entre os 10 quantificadores, α = 0,05), no sentido de quem ganha na maioria.
"""
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

import analisar as AN

A = AN.A
HERE = os.path.dirname(os.path.abspath(__file__))
REF = "iso_l1_soma"
SERIES = [("lin_conj", "linear A·p̂ + b, ligação livre (exp_060)", "#9aa5b1"),
          ("lin_odir", "linear, ligação penalizada", "#257de0"),
          ("dir_odir", "log-linear, ligação penalizada", "#f47230"),
          ("nw", "núcleo nas estimativas", "#b04a8c"),
          ("hgb", "boosting com todas as classes", "#00a383")]
MARCAS = [0.5, 0.75, 1, 1.25, 1.5, 2]
plt.rcParams.update({"font.size": 9.5, "axes.spines.top": False, "axes.spines.right": False})


def main():
    dB, _ = AN.carregar()
    tams = sorted(dB["batch"].unique())
    fig, eixos = plt.subplots(len(tams), 1, figsize=(11, 7.4), sharex=True, squeeze=False)
    eixos = eixos[:, 0]
    bases = A.BASES
    larg = 0.84 / len(SERIES)
    for ax, tam in zip(eixos, tams):
        W = A.por_dataset(dB[dB["batch"] == tam])
        for j, (v, rot, c) in enumerate(SERIES):
            pos = np.arange(len(bases)) + (j - (len(SERIES) - 1) / 2) * larg
            dados = [np.log2(W.xs(b, level="base")[v] / W.xs(b, level="base")[REF]).values for b in bases]
            bp = ax.boxplot(dados, positions=pos, widths=larg * .85, patch_artist=True,
                            medianprops=dict(color="#16202a", linewidth=1.2),
                            flierprops=dict(marker="o", markersize=2.3, markeredgewidth=0, markerfacecolor=c, alpha=.6),
                            whiskerprops=dict(color=c, linewidth=.9), capprops=dict(color=c, linewidth=.9))
            for caixa in bp["boxes"]:
                caixa.set(facecolor=c, edgecolor=c, alpha=.85)
            T = A.testes(W, v, REF).set_index("base")
            for p, b in zip(pos, bases):
                if T.loc[b, "p_holm"] < A.ALFA:
                    ax.text(p, np.log2(2.2), "▼" if T.loc[b, "ganha"] > T.loc[b, "perde"] else "▲",
                            ha="center", va="center", fontsize=9, color=c)
            ax.plot([], [], "s", color=c, label=rot, markersize=8)
        ax.axhline(0, color="#56636f", linewidth=1.1)
        ax.axhspan(np.log2(0.4), 0, color="#257de0", alpha=.04, zorder=0)
        ax.set_ylim(np.log2(0.4), np.log2(2.5))
        ax.set_yticks(np.log2(MARCAS), [("0%" if r == 1 else f"{(r - 1) * 100:+.0f}%") for r in MARCAS])
        ax.set_ylabel("variação do erro em relação\nà isotônica por classe + soma")
        ax.set_title(f"Batches de {int(tam)} instâncias", loc="left", fontsize=10.5, fontweight="bold")
        ax.grid(axis="y", color="#e9eef2", linewidth=.8)
    eixos[-1].set_xticks(range(len(bases)), bases)
    n = dB["dataset"].nunique()
    n_t = dB.groupby(["dataset", "repetition"]).ngroups
    fig.suptitle("Correções que ligam as classes, em relação à isotônica por classe + soma",
                 x=.01, ha="left", fontsize=12.5, fontweight="bold")
    fig.text(.01, .945, "Abaixo de 0% (faixa azul), ligar as classes erra menos que a isotônica por classe. "
             f"Cada caixa: {n} datasets ({n_t} tarefas concluídas de 1200).\n▼ / ▲ = erra menos / mais que a "
             "isotônica na maioria dos datasets, com diferença significativa (Wilcoxon pareado, Holm, α = 0,05).",
             ha="left", va="top", fontsize=9, color="#56636f", linespacing=1.5)
    eixos[0].legend(ncol=3, frameon=False, loc="lower left", bbox_to_anchor=(0, 1.07), fontsize=9)
    fig.tight_layout(rect=(0, 0, 1, .87))
    os.makedirs(os.path.join(HERE, "figuras"), exist_ok=True)
    for ext in ("pdf", "png"):
        fig.savefig(os.path.join(HERE, "figuras", f"ligacao.{ext}"), dpi=200)
    print("figuras/ligacao.{pdf,png}")


if __name__ == "__main__":
    main()
