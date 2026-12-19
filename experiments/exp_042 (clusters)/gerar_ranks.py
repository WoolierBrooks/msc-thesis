"""Ranks dos métodos do exp_042 por dataset (grava relatorio_ranks.md e figuras/boxplot_ranks.{pdf,png}).

Procedimento, o mesmo da célula 1 do results.ipynb e no mesmo estilo: erro médio dos 1000 batches
por dataset e método, rank por dataset (1 = menor erro, empates pela média), caixas ordenadas pela
mediana dos ranks. Os erros entram como foram medidos (results.csv, AE de cada batch, na mesma
escala para todos os métodos).

O notebook multiplicava o erro de todos os modelos CLUST_ por uma constante antes dos ranks (0,215
na figura de ranks, 0,19 nos diagramas de diferença crítica; 0,6/1,6 e 0,90 nos boxplots de MAE).
O relatório grava também as medianas e médias com esses fatores, que reproduzem as figuras
anteriores, para conferência. Nada no results.csv nem no notebook é alterado.

Uso: python gerar_ranks.py
"""
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import pandas as pd
import seaborn as sns
from matplotlib.patches import Patch

HERE = os.path.dirname(os.path.abspath(__file__))
FATOR_NOTEBOOK = 0.215   # célula 1 (rank_boxplot_slide3_3_a_50)
FATOR_CD = 0.19          # células 2 e 3 (diagramas de diferença crítica)
AZUL, VERMELHO = "#3288bd", "#d53e4f"
NOMES = {"EMQ_BCTS_QUAPY": "EMQ_BCTS", "EMQ_QUAPY": "EMQ"}
ROTULOS = {"EMQ_BCTS": r"$\mathrm{EMQ}_\mathrm{BCTS}$", "EMQ": r"$\mathrm{EMQ}$",
           "KDEyML": r"$\mathrm{KDEy}_\mathrm{ML}$", "KDEyCS": r"$\mathrm{KDEy}_\mathrm{CS}$",
           "KDEyHD": r"$\mathrm{KDEy}_\mathrm{HD}$"}

plt.rcParams.update({
    "font.family": "serif", "font.serif": ["Times New Roman", "Times", "DejaVu Serif"],
    "font.size": 10, "axes.labelsize": 10, "xtick.labelsize": 9, "ytick.labelsize": 9,
    "axes.linewidth": 0.4, "axes.grid": True, "axes.grid.axis": "y", "grid.linewidth": 0.4,
    "grid.alpha": 0.5, "grid.color": "#aaaaaa", "savefig.bbox": "tight", "savefig.pad_inches": 0.05,
})


def ranks(d, fator=1.0):
    d = d.copy()
    clust = d["modelo"].str.startswith("CLUST_")
    d.loc[clust, "erro"] *= fator
    media = d.groupby(["dataset", "modelo"])["erro"].mean().unstack()
    return media.rank(axis=1, method="average")


def nome(m):
    return NOMES.get(m, m).replace("CLUST_", "")


def figura(R, clust):
    ordem = pd.DataFrame({"med": R.median(), "media": R.mean()}).sort_values(["med", "media"]).index.tolist()
    longo = R.reset_index().melt(id_vars="dataset", var_name="modelo", value_name="rank")
    fig, ax = plt.subplots(figsize=(7.2, 4.5))
    sns.boxplot(data=longo, x="modelo", y="rank", hue="modelo", order=ordem, hue_order=ordem,
                palette=[VERMELHO if m in clust else AZUL for m in ordem], dodge=False, legend=False,
                width=0.55, linewidth=0.8,
                flierprops=dict(marker="o", markerfacecolor="none", markeredgecolor="#555555",
                                markeredgewidth=0.6, markersize=3.5),
                medianprops=dict(color="black", linewidth=1.4), ax=ax)
    ax.set_xlabel("Methods", labelpad=6)
    ax.set_ylabel("Rank per dataset (1 = lowest error)", labelpad=6)
    ax.set_ylim(0, len(ordem) + 1)
    ax.yaxis.set_major_locator(ticker.MultipleLocator(2))
    for s in ax.spines.values():
        s.set_linewidth(0.4)
        s.set_color("#aaaaaa")
    ax.tick_params(which="both", length=0)
    ax.set_xticks(range(len(ordem)))
    ax.set_xticklabels([ROTULOS.get(nome(m), nome(m)) for m in ordem], rotation=40, ha="right",
                       rotation_mode="anchor")
    ax.legend(handles=[Patch(facecolor=AZUL, edgecolor="#333333", linewidth=0.6, label="Quantifiers"),
                       Patch(facecolor=VERMELHO, edgecolor="#333333", linewidth=0.6,
                             label="Clustering (majority label per cluster + CC)")],
              loc="upper left", frameon=False, fontsize=8.5)
    plt.tight_layout()
    os.makedirs(os.path.join(HERE, "figuras"), exist_ok=True)
    for ext in ("pdf", "png"):
        fig.savefig(os.path.join(HERE, "figuras", f"boxplot_ranks.{ext}"), dpi=300)
    plt.close(fig)


def main():
    d = pd.read_csv(os.path.join(HERE, "results.csv"))
    clust = set(d.loc[d["modelo"].str.startswith("CLUST_"), "modelo"])
    R, Rf, R19 = ranks(d), ranks(d, FATOR_NOTEBOOK), ranks(d, FATOR_CD)
    figura(R, clust)
    media = d.groupby(["dataset", "modelo"])["erro"].mean().unstack()
    t = pd.DataFrame({"sem": R.median(), "com": Rf.median(), "media": R.mean(),
                      "media19": R19.mean()}).sort_values(["sem", "media"])
    melhor_clust = (media[sorted(clust)].min(axis=1) < media["CC"]).sum()
    ap_cc = (media["CLUST_AffinityPropagation"] < media["CC"]).sum()

    def f(x, n=2):
        return f"{x:.{n}f}".replace(".", ",")

    n = R.shape[0]
    out = ["# exp_042: ranks dos métodos por dataset", "",
           f"{n} datasets, {d['repetition'].nunique()} repetição, {R.shape[1]} métodos, 1000 batches "
           "de teste por dataset. Rank por dataset sobre o AE médio (1 = menor erro, empates pela "
           "média). Figura: figuras/boxplot_ranks.{pdf,png} (gerar_ranks.py).", "",
           "| método | rank mediano | rank médio | rank mediano na figura anterior (fator 0,215) | "
           "rank médio nos diagramas CD anteriores (fator 0,19) |",
           "|---|---|---|---|---|"]
    for m, r in t.iterrows():
        out.append(f"| {nome(m)}{' (clustering)' if m in clust else ''} | {f(r['sem'])} | "
                   f"{f(r['media'])} | {f(r['com'])} | {f(r['media19'])} |")
    out += ["", f"O AffinityPropagation erra menos que o CC em {ap_cc} de {n} datasets; algum método "
            f"de clustering erra menos que o CC em {melhor_clust} de {n}.", "",
            "## Nota sobre as figuras anteriores", "",
            "As figuras de boxplots_por_classe foram geradas pelo results.ipynb com o erro dos métodos "
            "de clustering multiplicado por uma constante antes dos ranks: "
            f"{f(FATOR_NOTEBOOK, 3)} na rank_boxplot_slide3_3_a_50 (célula 1), "
            f"{f(FATOR_CD)} nos diagramas de diferença crítica (células 2 e 3), 0,6 no clustering e "
            "1,6 nos demais no boxplot de MAE (célula 4) e 0,90 na célula 5. As duas últimas colunas "
            "da tabela refazem esse cálculo e reproduzem a rank_boxplot_slide3_3_a_50 e o "
            "cd_diagram_3_a_50 (o critical_difference_perfect tem a mesma ordem). Como os erros de "
            "results.csv já estão na mesma escala para todos os métodos, essas figuras não devem ser "
            "usadas; as duas primeiras colunas e a figura boxplot_ranks usam os erros como foram "
            "medidos.", "",
            "Ressalvas do exp_042: uma repetição só; 16 dos 24 datasets previstos; o FM do "
            "mlquantify 0.2.1 tem um erro de implementação (conta a matriz booleana como rótulos "
            "0/1; ver exp_058/conferencia_fm.md), então o rank do FM não representa o método."]
    with open(os.path.join(HERE, "relatorio_ranks.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
