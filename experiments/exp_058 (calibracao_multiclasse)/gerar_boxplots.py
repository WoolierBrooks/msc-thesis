"""Boxplots do exp_058 (figuras/*.pdf e *.png), a partir de resultados/medias.csv.

Cada caixa: distribuição entre os datasets do AE médio (média dos 1000 batches de teste e das
repetições). Dois tipos, para cada tamanho de batch:
  boxplot_ae_b<T>        AE de cada quantificador-base sem calibração e com as três calibrações
                         principais (escala log, porque o AE vai de ~0,002 a ~0,3 entre datasets);
  boxplot_variacao_b<T>  variação do AE de cada calibração em relação ao quantificador sem
                         calibração, dataset a dataset (escala log2 da razão, rotulada em %).
A projeção no simplex (iso_proj) fica de fora por ser quase igual à divisão pela soma.
"""
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

import analisar as A

HERE = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(HERE, "figuras")
SERIES = [("bruto", "sem calibração", "#8b959e"), ("iso_soma", "isotônica + soma", "#257de0"),
          ("firat", "Firat (combinada)", "#f47230"), ("iso_firat", "isotônica + Firat", "#00b894")]
plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False})


def caixas(ax, dados, cores, posicoes, largura):
    bp = ax.boxplot(dados, positions=posicoes, widths=largura, patch_artist=True, showfliers=True,
                    medianprops=dict(color="#16202a", linewidth=1.2),
                    flierprops=dict(marker="o", markersize=2.5, markeredgewidth=0, alpha=.6),
                    whiskerprops=dict(linewidth=.8), capprops=dict(linewidth=.8))
    for caixa, f, c in zip(bp["boxes"], bp["fliers"], cores):
        caixa.set(facecolor=c, edgecolor=c, alpha=.85, linewidth=.8)
        f.set_markerfacecolor(c)


def main():
    os.makedirs(SAIDA, exist_ok=True)
    d = A.carregar(os.path.join(HERE, "resultados"))
    n_ds = d["dataset"].nunique()
    for tam, g in d.groupby("batch"):
        W = A.por_dataset(g)
        bases = A.BASES
        # 1. AE
        fig, ax = plt.subplots(figsize=(10, 4))
        k, larg = len(SERIES), 0.8 / len(SERIES)
        for j, (v, rot, c) in enumerate(SERIES):
            pos = np.arange(len(bases)) + (j - (k - 1) / 2) * larg
            caixas(ax, [W.xs(b, level="base")[v].values for b in bases], [c] * len(bases), pos, larg * .9)
            ax.plot([], [], "s", color=c, label=rot)
        ax.set_yscale("log")
        ax.set_xticks(range(len(bases)), bases)
        ax.set_ylabel("AE médio por dataset (escala log)")
        ax.set_title(f"Erro de cada quantificador-base, batches de {int(tam)} ({n_ds} datasets)", loc="left")
        ax.grid(axis="y", which="major", color="#e9eef2", linewidth=.8)
        ax.legend(ncol=4, frameon=False, loc="upper center", bbox_to_anchor=(.5, -.1))
        fig.tight_layout()
        for ext in ("pdf", "png"):
            fig.savefig(os.path.join(SAIDA, f"boxplot_ae_b{int(tam)}.{ext}"), dpi=200)
        plt.close(fig)
        # 2. variação em relação ao sem calibração
        fig, ax = plt.subplots(figsize=(10, 4))
        k, larg = 3, 0.8 / 3
        for j, (v, rot, c) in enumerate(SERIES[1:]):
            pos = np.arange(len(bases)) + (j - (k - 1) / 2) * larg
            dados = [np.log2(W.xs(b, level="base")[v] / W.xs(b, level="base")["bruto"]).values for b in bases]
            caixas(ax, dados, [c] * len(bases), pos, larg * .9)
            ax.plot([], [], "s", color=c, label=rot)
        ax.axhline(0, color="#56636f", linewidth=1)
        marcas = [0.25, 0.5, 0.75, 1, 1.5, 2, 3]
        ax.set_yticks(np.log2(marcas), [("0%" if r == 1 else f"{(r - 1) * 100:+.0f}%") for r in marcas])
        ax.set_xticks(range(len(bases)), bases)
        ax.set_ylabel("variação do AE em relação\nao sem calibração (escala log)")
        ax.set_title(f"Efeito da calibração dataset a dataset, batches de {int(tam)} "
                     f"(abaixo de 0%: a calibração erra menos)", loc="left")
        ax.grid(axis="y", color="#e9eef2", linewidth=.8)
        ax.legend(ncol=3, frameon=False, loc="upper center", bbox_to_anchor=(.5, -.1))
        fig.tight_layout()
        for ext in ("pdf", "png"):
            fig.savefig(os.path.join(SAIDA, f"boxplot_variacao_b{int(tam)}.{ext}"), dpi=200)
        plt.close(fig)
    print("figuras em", SAIDA, sorted(os.listdir(SAIDA)))


if __name__ == "__main__":
    main()
