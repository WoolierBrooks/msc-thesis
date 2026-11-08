"""
Boxplots de rank por faixa de número de classes, como no note.ipynb do exp_043:
para cada min_classes em 3..50, usa os datasets com min_classes <= C <= 50,
tira a média do erro (AE) por (dataset, modelo) sobre repetições e batches,
ranqueia por dataset (1 = menor erro) e desenha os ranks por modelo, ordenados
pela mediana.

Mesmas escolhas do exp_043: as variantes do MoSS são unificadas (sem o sufixo
do número de classes), EMQ_QUAPY e EMQ_BCTS_QUAPY saem e EMQ_MLQ /
EMQ_BCTS_MLQ viram EMQ / EMQ_BCTS. Novos no exp_048: smq_et, smq_gbr e
nosyn_rf, nosyn_et, nosyn_gbr.

Saída: boxplots_por_classe/rank_boxplot_<min>_a_50.png
"""
import os
import shutil

import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import pandas as pd
import seaborn as sns

# ============================================================
# CONFIG
# ============================================================
CSV_PATH = "results.csv"
COLUNA_CLASSES = "n_classes_original"
OS_DIR = "boxplots_por_classe"

shutil.rmtree(OS_DIR, ignore_errors=True)
os.makedirs(OS_DIR, exist_ok=True)

# ============================================================
# PUBLICATION STYLE (igual ao exp_043)
# ============================================================
plt.rcParams.update({
    "font.family":        "serif",
    "font.serif":         ["Times New Roman", "Times", "DejaVu Serif"],
    "font.size":          10,
    "axes.labelsize":     10,
    "xtick.labelsize":    9,
    "ytick.labelsize":    9,
    "axes.linewidth":     0.4,
    "xtick.major.size":   0.0,
    "ytick.major.size":   0.0,
    "xtick.minor.size":   0.0,
    "ytick.minor.size":   0.0,
    "axes.grid":          True,
    "axes.grid.axis":     "y",
    "grid.linewidth":     0.4,
    "grid.alpha":         0.5,
    "grid.color":         "#aaaaaa",
    "figure.dpi":         300,
    "savefig.dpi":        300,
    "savefig.bbox":       "tight",
    "savefig.pad_inches": 0.05,
})

# ============================================================
# LOAD (1,2 GB: lê em blocos e já agrega por dataset x modelo)
# ============================================================
partes = []
for c in pd.read_csv(CSV_PATH, usecols=["dataset", "modelo", COLUNA_CLASSES, "erro"],
                     chunksize=5_000_000):
    partes.append(c.groupby(["dataset", COLUNA_CLASSES, "modelo"])["erro"].agg(["sum", "count"]))
soma = pd.concat(partes).groupby(level=[0, 1, 2]).sum()
media = (soma["sum"] / soma["count"]).rename("erro").reset_index()

media["modelo"] = media["modelo"].replace(
    {
        r"MoSS_BASE_\d+":           "MoSS_BASE",
        r"MoSS_ISO_CALIBRATED_\d+": "MoSS_ISO",
        r"MoSS_HYBRID_\d+":         "MoSS_HYBRID",
        r"MoSS_RF_CALIBRATED_\d+":  "MoSS_RF",
    },
    regex=True,
)
media = media[~media["modelo"].isin(["EMQ_BCTS_QUAPY", "EMQ_QUAPY"])]
media["modelo"] = media["modelo"].replace({"EMQ_BCTS_MLQ": "EMQ_BCTS", "EMQ_MLQ": "EMQ"})

label_map = {
    "MoSS_BASE":   r"$\mathrm{SMQ}$",
    "MoSS_ISO":    r"$\mathrm{SMQ}_\mathrm{ISO}$",
    "MoSS_HYBRID": r"$\mathrm{SMQ}_\mathrm{HYB}$",
    "MoSS_RF":     r"$\mathrm{SMQ}_\mathrm{RF}$",
    "smq_et":      r"$\mathrm{SMQ}_\mathrm{ET}$",
    "smq_gbr":     r"$\mathrm{SMQ}_\mathrm{GBR}$",
    "nosyn_rf":    r"$\mathrm{NoSyn}_\mathrm{RF}$",
    "nosyn_et":    r"$\mathrm{NoSyn}_\mathrm{ET}$",
    "nosyn_gbr":   r"$\mathrm{NoSyn}_\mathrm{GBR}$",
    "EMQ_BCTS":    r"$\mathrm{EMQ}_\mathrm{BCTS}$",
    "EMQ":         r"$\mathrm{EMQ}$",
    "KDEyML":      r"$\mathrm{KDEy}_\mathrm{ML}$",
    "KDEyCS":      r"$\mathrm{KDEy}_\mathrm{CS}$",
    "KDEyHD":      r"$\mathrm{KDEy}_\mathrm{HD}$",
}

# ============================================================
# LOOP
# ============================================================
max_classes_real = int(min(media[COLUNA_CLASSES].max(), 50))
resumo = []

for min_classes in range(3, max_classes_real + 1):
    dataset_mean = media[(media[COLUNA_CLASSES] >= min_classes)
                         & (media[COLUNA_CLASSES] <= 50)].copy()
    if dataset_mean.empty:
        print(f"Sem dados para o intervalo {min_classes} a 50. Parando o loop.")
        break

    dataset_mean["rank_dataset"] = dataset_mean.groupby("dataset")["erro"].rank(method="average")
    ordem_rank = (dataset_mean.groupby("modelo")["rank_dataset"]
                  .median().sort_values().index.tolist())
    n_models = len(ordem_rank)
    n_datasets = dataset_mean["dataset"].nunique()
    display_labels = [label_map.get(m, m) for m in ordem_rank]
    palette = sns.color_palette("Spectral", n_colors=n_models)

    fig, ax = plt.subplots(figsize=(7.2, 3))
    sns.boxplot(
        data=dataset_mean,
        x="modelo", y="rank_dataset",
        hue="modelo", order=ordem_rank, hue_order=ordem_rank,
        palette=palette, dodge=False, legend=False,
        width=0.55, linewidth=0.8,
        flierprops=dict(marker="o", markerfacecolor="none", markeredgecolor="#555555",
                        markeredgewidth=0.6, markersize=3.5),
        medianprops=dict(color="black", linewidth=1.4),
        whiskerprops=dict(linewidth=0.8),
        capprops=dict(linewidth=0.8),
        boxprops=dict(linewidth=0.8),
        ax=ax,
    )
    ax.set_xlabel("Methods", labelpad=6)
    ax.set_ylabel("Median Rank", labelpad=6)
    ax.set_ylim(0, n_models + 1)
    ax.yaxis.set_major_locator(ticker.MultipleLocator(2))
    ax.yaxis.set_minor_locator(ticker.NullLocator())
    for spine in ax.spines.values():
        spine.set_linewidth(0.4)
        spine.set_color("#aaaaaa")
    ax.tick_params(which="both", length=0)
    ax.set_xticks(range(n_models))
    ax.set_xticklabels(display_labels, rotation=40, ha="right", rotation_mode="anchor")
    plt.tight_layout()

    nome_arquivo = f"rank_boxplot_{min_classes}_a_50"
    plt.savefig(f"{OS_DIR}/{nome_arquivo}.png", dpi=300)
    plt.close(fig)

    med = dataset_mean.groupby("modelo")["rank_dataset"].median()
    resumo.append(dict(min_classes=min_classes, n_datasets=n_datasets,
                       top3=", ".join(f"{m} ({med[m]:.1f})" for m in ordem_rank[:3])))
    print(f"Salvo: {OS_DIR}/{nome_arquivo}.png ({n_datasets} datasets) | top 3: {resumo[-1]['top3']}")

pd.DataFrame(resumo).to_csv(os.path.join(OS_DIR, "resumo_top3.csv"), index=False)
print("\nProcesso concluído! Verifique a pasta 'boxplots_por_classe'.")
