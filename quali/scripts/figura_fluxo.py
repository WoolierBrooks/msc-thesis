"""Diagrama do fluxo do modelo proposto (treinamento e aplicação).

Saída: quali/figuras/fluxo_modelo.pdf
"""
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

import config as C

plt.rcParams.update({"font.family": "STIXGeneral", "mathtext.fontset": "stix",
                     "font.size": 8, "pdf.fonttype": 42})

AZUL = "#1f3b73"


def caixa(ax, x, y, w, h, texto, destaque=False):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.06",
                                lw=0.8, ec=AZUL if destaque else "0.2",
                                fc="#e8edf6" if destaque else "white"))
    ax.text(x + w / 2, y + h / 2, texto, ha="center", va="center", linespacing=1.15)


def seta(ax, x0, y0, x1, y1):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", mutation_scale=8,
                                 lw=0.8, color="0.2", shrinkA=0, shrinkB=0))


def main():
    fig = plt.figure(figsize=(6.3, 2.3))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 6.3)
    ax.set_ylim(0, 2.3)
    ax.axis("off")
    w, h, gap = 1.06, 0.62, 0.2
    xs = [0.05 + i * (w + gap) for i in range(5)]
    y1, y2 = 1.42, 0.22
    ax.text(0.05, 2.15, "(a) Treinamento", fontsize=8.5, style="italic")
    ax.text(0.05, 0.95, "(b) Aplicação a um batch de teste", fontsize=8.5, style="italic")
    topo = ["Conjunto de\ntreinamento $D$",
            "Escores\n$\\mathit{out\\text{-}of\\text{-}fold}$\n(validação cruzada)",
            "Batches de treinamento\n$S_b$ com prevalência\nconhecida $\\mathbf{p}_b$",
            "Metacaracterísticas\n$\\phi(S_b)$",
            "Regressor\nmultissaída $f$\n(RF, ET ou GBR)"]
    baixo = ["Batch de teste $S$\n(sem rótulos)",
             "Escores do\nclassificador\ntreinado em $D$",
             "Metacaracterísticas\n$\\phi(S)$",
             "Predição\n$f(\\phi(S))$",
             "Corte e\nnormalização:\n$\\hat{\\mathbf{p}}(S)$"]
    for i, t in enumerate(topo):
        caixa(ax, xs[i], y1, w, h, t, destaque=i >= 3)
        if i:
            seta(ax, xs[i - 1] + w, y1 + h / 2, xs[i], y1 + h / 2)
    for i, t in enumerate(baixo):
        caixa(ax, xs[i], y2, w, h, t, destaque=i >= 2)
        if i:
            seta(ax, xs[i - 1] + w, y2 + h / 2, xs[i], y2 + h / 2)
    # o regressor treinado é usado na aplicação
    seta(ax, xs[4] + w / 2, y1, xs[3] + w / 2 + 0.25, y2 + h)
    xm = (xs[4] + w / 2 + xs[3] + w / 2 + 0.25) / 2
    ax.text(xm + 0.1, (y1 + y2 + h) / 2, "$f$ treinado", ha="left", va="center", fontsize=7.5)
    os.makedirs(C.FIGURAS, exist_ok=True)
    fig.savefig(os.path.join(C.FIGURAS, "fluxo_modelo.pdf"))
    plt.close(fig)


if __name__ == "__main__":
    main()
