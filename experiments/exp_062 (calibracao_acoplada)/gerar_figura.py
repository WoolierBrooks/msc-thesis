"""Figura do exp_062 (figuras/ligacao.{pdf,png}), a partir de resultados/medias.csv (aceita parciais).

Mesmo formato da figura-resumo do exp_058: para cada quantificador-base, a variação do MAE de cada
dataset em relação ao quantificador sem calibração (o bruto), com a isotônica por classe + soma
(a melhor calibração até o exp_061) como uma das séries, ao lado das correções que ligam as
classes. Abaixo de 0%: a calibração erra menos que o bruto. ▼/▲ comparam cada correção que liga
as classes com a ISOTÔNICA (Wilcoxon pareado, Holm entre os 10 quantificadores, α = 0,05), no
sentido de quem ganha na maioria dos datasets; a série da isotônica não tem marca.
"""
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

import analisar as AN

A = AN.A
HERE = os.path.dirname(os.path.abspath(__file__))
REF_RAZAO = "bruto"          # o 0% da figura
REF_TESTE = "iso_l1_soma"    # contra quem valem os ▼/▲
SERIES = [("iso_l1_soma", "isotônica por classe + soma", "#257de0"),
          ("lin_conj", "linear A·p̂ + b, ligação livre (exp_060)", "#f47230"),
          ("lin_odir", "linear, ligação penalizada", "#00b894"),
          ("dir_odir", "log-linear, ligação penalizada", "#f2a600"),
          ("nw", "núcleo nas estimativas", "#ee7fac"),
          ("hgb", "boosting com todas as classes", "#008a17")]
MARCAS = [0.25, 0.5, 0.75, 1, 1.5, 2]
plt.rcParams.update({"font.size": 9.5, "axes.spines.top": False, "axes.spines.right": False})


def main():
    dB, _ = AN.carregar()
    tams = sorted(dB["batch"].unique())
    fig, eixos = plt.subplots(len(tams), 1, figsize=(12, 7.8), sharex=True, squeeze=False)
    eixos = eixos[:, 0]
    bases = A.BASES
    larg = 0.86 / len(SERIES)
    for ax, tam in zip(eixos, tams):
        W = A.por_dataset(dB[dB["batch"] == tam])
        for j, (v, rot, c) in enumerate(SERIES):
            pos = np.arange(len(bases)) + (j - (len(SERIES) - 1) / 2) * larg
            dados = [np.log2(W.xs(b, level="base")[v] / W.xs(b, level="base")[REF_RAZAO]).values for b in bases]
            bp = ax.boxplot(dados, positions=pos, widths=larg * .85, patch_artist=True,
                            medianprops=dict(color="#16202a", linewidth=1.2),
                            flierprops=dict(marker="o", markersize=2.3, markeredgewidth=0, markerfacecolor=c, alpha=.6),
                            whiskerprops=dict(color=c, linewidth=.9), capprops=dict(color=c, linewidth=.9))
            for caixa in bp["boxes"]:
                caixa.set(facecolor=c, edgecolor=c, alpha=.85)
            if v != REF_TESTE:
                T = A.testes(W, v, REF_TESTE).set_index("base")
                for p, b in zip(pos, bases):
                    if T.loc[b, "p_holm"] < A.ALFA:
                        ax.text(p, np.log2(2.25), "▼" if T.loc[b, "ganha"] > T.loc[b, "perde"] else "▲",
                                ha="center", va="center", fontsize=8.5, color=c)
            ax.plot([], [], "s", color=c, label=rot, markersize=8)
        ax.axhline(0, color="#56636f", linewidth=1.1)
        ax.axhspan(np.log2(0.15), 0, color="#257de0", alpha=.04, zorder=0)
        ax.set_ylim(np.log2(0.15), np.log2(2.6))
        ax.set_yticks(np.log2(MARCAS), [("0%" if r == 1 else f"{(r - 1) * 100:+.0f}%") for r in MARCAS])
        ax.set_ylabel("variação do erro\nem relação ao sem calibração")
        ax.set_title(f"Batches de {int(tam)} instâncias", loc="left", fontsize=10.5, fontweight="bold")
        ax.grid(axis="y", color="#e9eef2", linewidth=.8)
    eixos[-1].set_xticks(range(len(bases)), bases)
    n = dB["dataset"].nunique()
    n_t = dB.groupby(["dataset", "repetition"]).ngroups
    parcial = "" if n_t >= 1200 else f"; {n_t} de 1200 tarefas concluídas"
    fig.suptitle("Correções que ligam as classes e a isotônica por classe, em relação ao quantificador sem calibração",
                 x=.01, ha="left", fontsize=12.5, fontweight="bold")
    fig.text(.01, .945, "Variação do erro de cada dataset em relação ao quantificador sem calibração; abaixo de 0% "
             f"(faixa azul), a calibração erra menos. Cada caixa: {n} datasets (média das repetições{parcial}).\n"
             "▼ / ▲ = erra menos / mais que a isotônica por classe + soma na maioria dos datasets, com diferença "
             "significativa (Wilcoxon pareado, Holm entre os 10 quantificadores, α = 0,05);\nsem marca = diferença "
             "não significativa. A série da isotônica não tem marca.",
             ha="left", va="top", fontsize=9, color="#56636f", linespacing=1.5)
    eixos[0].legend(ncol=3, frameon=False, loc="lower left", bbox_to_anchor=(0, 1.07), fontsize=9)
    fig.tight_layout(rect=(0, 0, 1, .885))
    os.makedirs(os.path.join(HERE, "figuras"), exist_ok=True)
    for ext in ("pdf", "png"):
        fig.savefig(os.path.join(HERE, "figuras", f"ligacao.{ext}"), dpi=200)
    print("figuras/ligacao.{pdf,png}")


if __name__ == "__main__":
    main()
