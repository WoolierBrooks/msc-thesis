"""Figura do exp_059 no formato da figura-resumo do exp_058 (figuras/l1_l2_vs_sem_calibracao.{pdf,png}).

A figura l1_vs_l2 mostra a L1 em relação à L2 (as duas já calibradas), por isso as caixas ficam
estreitas em torno de 0%. Esta mostra as duas em relação ao quantificador SEM calibração, como a
figura-resumo do exp_058: para cada quantificador-base, a variação do AE de cada dataset (média
das 30 repetições) com a isotônica L2 + soma e com a L1 + soma. Sem marcas de significância: a
comparação direta L1 × L2 não é significativa em nenhum caso (resultados/relatorio.md).
"""
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

import analisar_l1 as AL

A = AL.A
HERE = os.path.dirname(os.path.abspath(__file__))
SERIES = [("iso_soma", "isotônica L2 (média por trecho) + soma", "#257de0"),
          ("iso_l1_soma", "isotônica L1 (mediana por trecho) + soma", "#00b894")]
MARCAS = [0.25, 0.5, 0.75, 1, 1.5, 2]
plt.rcParams.update({"font.size": 9.5, "axes.spines.top": False, "axes.spines.right": False})


def main():
    d = AL.carregar()
    tams = sorted(d["batch"].unique())
    fig, eixos = plt.subplots(len(tams), 1, figsize=(10, 6.9), sharex=True)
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
            ax.plot([], [], "s", color=c, label=rot, markersize=8)
        ax.axhline(0, color="#56636f", linewidth=1.1)
        ax.axhspan(np.log2(0.15), 0, color="#257de0", alpha=.04, zorder=0)
        ax.set_ylim(np.log2(0.15), np.log2(2.4))
        ax.set_yticks(np.log2(MARCAS), [("0%" if r == 1 else f"{(r - 1) * 100:+.0f}%") for r in MARCAS])
        ax.set_ylabel("variação do erro\nem relação ao sem calibração")
        ax.set_title(f"Batches de {int(tam)} instâncias", loc="left", fontsize=10.5, fontweight="bold")
        ax.grid(axis="y", color="#e9eef2", linewidth=.8)
    eixos[-1].set_xticks(range(len(bases)), bases)
    n = d["dataset"].nunique()
    fig.suptitle("Isotônica L1 e L2: o mesmo ganho em relação ao sem calibração", x=.01, ha="left",
                 fontsize=13, fontweight="bold")
    fig.text(.01, .94, "Variação do erro de cada dataset em relação ao quantificador sem calibração; abaixo "
             "de 0% (faixa azul), a calibração erra menos.\n"
             f"Cada caixa: {n} datasets (média de 30 repetições). Na comparação direta, L1 × L2 não tem "
             "diferença significativa em nenhum quantificador\n(Wilcoxon pareado, correção de Holm, "
             "α = 0,05; variação do erro médio de −0,5% a +0,6%).",
             ha="left", va="top", fontsize=9, color="#56636f", linespacing=1.5)
    eixos[0].legend(ncol=2, frameon=False, loc="lower left", bbox_to_anchor=(0, 1.08))
    fig.tight_layout(rect=(0, 0, 1, .86))
    for ext in ("pdf", "png"):
        fig.savefig(os.path.join(HERE, "figuras", f"l1_l2_vs_sem_calibracao.{ext}"), dpi=200)
    print("figuras/l1_l2_vs_sem_calibracao.{pdf,png}")


if __name__ == "__main__":
    main()
