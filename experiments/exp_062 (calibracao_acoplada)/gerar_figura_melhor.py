"""Figura do melhor resultado do exp_062 contra a isotônica (figuras/melhor_vs_isotonica.{pdf,png}).

O "melhor" é escolhido pelos próprios resultados: entre as correções que ligam as classes, a que
tem mais quantificadores com erro significativamente menor que a isotônica por classe + soma,
menos os com erro maior, somando os dois tamanhos de batch (Wilcoxon pareado, Holm entre os 10
quantificadores). Com os resultados de 21/12/2026, é a linear com ligação penalizada (lin_odir).

Mesmo formato da figuras/ligacao.png, só com as duas séries: variação do MAE de cada dataset em
relação ao quantificador sem calibração. ▼/▲: o melhor contra a isotônica. O número sob a marca
é a variação do MAE médio do melhor em relação à isotônica (em negrito, as significativas). O
subtítulo traz também a contagem com o Holm mais rigoroso, entre todas as comparações das
variantes que ligam as classes (seção 4b do relatório).
"""
import os
import textwrap

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import wilcoxon

import analisar as AN

A = AN.A
HERE = os.path.dirname(os.path.abspath(__file__))
ISO = "iso_l1_soma"
CORES = {ISO: "#257de0", "melhor": "#00b894"}
MARCAS = [0.25, 0.5, 0.75, 1, 1.5, 2]
TITULO = {"lin_odir": "Linear com ligação penalizada", "lin_conj": "Linear com ligação livre",
          "iso_lin_odir": "Isotônica e depois ligação penalizada", "dir_odir": "Log-linear com ligação penalizada",
          "nw": "Núcleo nas estimativas", "hgb": "Boosting com todas as classes"}
plt.rcParams.update({"font.size": 9.5, "axes.spines.top": False, "axes.spines.right": False})


def contagem(W, v):
    t = A.testes(W, v, ISO)
    sig = t["p_holm"] < A.ALFA
    return int((sig & (t["ganha"] > t["perde"])).sum()), int((sig & (t["ganha"] < t["perde"])).sum())


def holm_geral(W, v):
    """Ganhos significativos de v com Holm entre todas as variantes que ligam as classes × 10."""
    linhas = []
    for u in AN.LIGAM:
        for b in A.BASES:
            x = W.xs(b, level="base")[[u, ISO]].dropna()
            d = x[u] - x[ISO]
            linhas.append((u, (wilcoxon(x[u], x[ISO]).pvalue if (d != 0).any() else 1.0),
                           int((d < 0).sum()), int((d > 0).sum())))
    ph = A.holm([r[1] for r in linhas])
    return sum(1 for r, p in zip(linhas, ph) if r[0] == v and p < A.ALFA and r[2] > r[3])


def main():
    dB, _ = AN.carregar()
    tams = sorted(dB["batch"].unique())
    Ws = {t: A.por_dataset(dB[dB["batch"] == t]) for t in tams}
    saldo = {v: sum(np.subtract(*contagem(Ws[t], v)) for t in tams) for v in AN.LIGAM}
    melhor = max(AN.LIGAM, key=lambda v: saldo[v])
    print(f"melhor contra a isotônica: {melhor} (saldo {saldo[melhor]}); todos: {saldo}")
    series = [(ISO, AN.NOMES[ISO], CORES[ISO]), (melhor, AN.NOMES[melhor], CORES["melhor"])]
    ganhos = {t: contagem(Ws[t], melhor) for t in tams}
    rigor = {t: holm_geral(Ws[t], melhor) for t in tams}

    fig, eixos = plt.subplots(len(tams), 1, figsize=(11, 7.6), sharex=True, squeeze=False)
    eixos = eixos[:, 0]
    bases = A.BASES
    larg = 0.36
    for ax, tam in zip(eixos, tams):
        W = Ws[tam]
        for j, (v, rot, c) in enumerate(series):
            pos = np.arange(len(bases)) + (j - 0.5) * larg
            dados = [np.log2(W.xs(b, level="base")[v] / W.xs(b, level="base")["bruto"]).values for b in bases]
            bp = ax.boxplot(dados, positions=pos, widths=larg * .82, patch_artist=True,
                            medianprops=dict(color="#16202a", linewidth=1.2),
                            flierprops=dict(marker="o", markersize=2.5, markeredgewidth=0, markerfacecolor=c, alpha=.6),
                            whiskerprops=dict(color=c, linewidth=.9), capprops=dict(color=c, linewidth=.9))
            for caixa in bp["boxes"]:
                caixa.set(facecolor=c, edgecolor=c, alpha=.85)
            ax.plot([], [], "s", color=c, label=rot, markersize=8)
        T = A.testes(W, melhor, ISO).set_index("base")
        for i, b in enumerate(bases):
            sig = T.loc[b, "p_holm"] < A.ALFA
            if sig:
                ax.text(i, np.log2(2.3), "▼" if T.loc[b, "ganha"] > T.loc[b, "perde"] else "▲",
                        ha="center", va="center", fontsize=10, color=CORES["melhor"])
            ax.text(i, np.log2(1.72), f"{T.loc[b, 'delta']:+.1%}".replace(".", ",").replace("-", "−"),
                    ha="center", va="center", fontsize=8.5, color="#16202a",
                    fontweight="bold" if sig else "normal")
        ax.axhline(0, color="#56636f", linewidth=1.1)
        ax.axhspan(np.log2(0.15), 0, color="#257de0", alpha=.04, zorder=0)
        ax.set_ylim(np.log2(0.15), np.log2(2.6))
        ax.set_yticks(np.log2(MARCAS), [("0%" if r == 1 else f"{(r - 1) * 100:+.0f}%") for r in MARCAS])
        ax.set_ylabel("variação do erro\nem relação ao sem calibração")
        g, p = ganhos[tam]
        ax.set_title(f"Batches de {int(tam)} instâncias: menor erro em {g} de 10 quantificadores, maior em {p}",
                     loc="left", fontsize=10.5, fontweight="bold")
        ax.grid(axis="y", color="#e9eef2", linewidth=.8)
    eixos[-1].set_xticks(range(len(bases)), bases)
    n = dB["dataset"].nunique()
    titulo = f"{TITULO[melhor]} × isotônica por classe + soma"
    fig.suptitle(titulo, x=.01, ha="left", fontsize=12.5, fontweight="bold")
    sub = ("Variação do erro de cada dataset em relação ao quantificador sem calibração; abaixo de 0% (faixa azul), a "
           f"calibração erra menos. Cada caixa: {n} datasets (média das repetições). ▼ / ▲ = a ligação penalizada erra "
           "menos / mais que a isotônica na maioria dos datasets, com diferença significativa (Wilcoxon pareado, Holm entre "
           "os 10 quantificadores, α = 0,05). Número: variação do MAE médio da ligação penalizada em relação à isotônica "
           "(em negrito, as significativas). Com o Holm mais rigoroso, entre as comparações das 6 variantes que ligam as "
           "classes, o menor erro continua significativo em "
           + " e em ".join(f"{rigor[t]} quantificadores com batch {int(t)}" for t in tams) + ".")
    fig.text(.01, .945, textwrap.fill(sub, 150), ha="left", va="top", fontsize=9, color="#56636f", linespacing=1.5)
    eixos[0].legend(ncol=2, frameon=False, loc="lower left", bbox_to_anchor=(0, 1.1), fontsize=9.5)
    fig.tight_layout(rect=(0, 0, 1, .865))
    os.makedirs(os.path.join(HERE, "figuras"), exist_ok=True)
    for ext in ("pdf", "png"):
        fig.savefig(os.path.join(HERE, "figuras", f"melhor_vs_isotonica.{ext}"), dpi=200)
    print("figuras/melhor_vs_isotonica.{pdf,png}")


if __name__ == "__main__":
    main()
