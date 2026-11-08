"""
Boxplots de ranking (AE) no mesmo estilo do exp_046/exp_047/exp_049: média do
AE nas repetições por (dataset, modelo), rank por dataset (menor AE = rank 1)
e boxplot dos ranks por modelo, ordenado pela mediana.

Serve aos CSVs do exp_050/051/052, que têm uma linha por (dataset, repetição,
modelo, batch) com o AE do batch em "erro" — e, nas ablações, uma coluna
"variante". Como esses arquivos chegam a ~20 milhões de linhas, a leitura é
feita em blocos, acumulando soma e contagem por (dataset, repetição, modelo).

    python gerar_boxplots.py --csv results_ablacao_binario_rf.csv \
        --out boxplots_binario_rf --titulo "Binary, RF base classifier"

Sem --csv, processa todos os results_*.csv da pasta que estiverem completos.
"""
import argparse
import os
import shutil

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import pandas as pd
import seaborn as sns

CHUNK = 2_000_000

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Times New Roman", "Times", "DejaVu Serif"],
    "font.size": 10,
    "axes.labelsize": 10,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "axes.linewidth": 0.4,
    "xtick.major.size": 0.0,
    "ytick.major.size": 0.0,
    "xtick.minor.size": 0.0,
    "ytick.minor.size": 0.0,
    "axes.grid": True,
    "axes.grid.axis": "y",
    "grid.linewidth": 0.4,
    "grid.alpha": 0.5,
    "grid.color": "#aaaaaa",
    "figure.dpi": 300,
    "savefig.dpi": 300,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.05,
})


def _sub(name, idx):
    return rf"$\mathrm{{{name}}}_{{\mathrm{{{idx}}}}}$"


LABEL_MAP = {
    "smq_base": r"$\mathrm{SMQ}$",
    "smq_iso": _sub("SMQ", "ISO"), "smq_rf": _sub("SMQ", "RF"),
    "smq_et": _sub("SMQ", "ET"), "smq_gbr": _sub("SMQ", "GBR"),
    "nosyn_rf": _sub("NoSyn", "RF"), "nosyn_et": _sub("NoSyn", "ET"),
    "nosyn_gbr": _sub("NoSyn", "GBR"),
    "MoSS_BASE": r"$\mathrm{SMQ}$", "MoSS_ISO_CALIBRATED": _sub("SMQ", "ISO"),
    "MoSS_RF_CALIBRATED": _sub("SMQ", "RF"), "MoSS_HYBRID": _sub("SMQ", "HYB"),
}

# nomes curtos das variantes nas ablações (exp_051 / exp_052)
VAR_MAP = {
    "atual": "4MF", "pymfe": "PyMFE", "ambas": "4MF+PyMFE",
    "momentos": "MOM", "quantis": "QUA", "decisao": "DEC", "drift": "DRI",
    "mom_qua": "MOM+QUA", "mom_qua_dec": "MOM+QUA+DEC",
    "completo": "ALL", "completo_pymfe": "ALL+PyMFE",
}


def rotulo(modelo, variante=None):
    base = LABEL_MAP.get(modelo, modelo.replace("_", " "))
    if variante is None:
        return base
    v = VAR_MAP.get(variante, variante)
    return f"{base} [{v}]"


def carregar(csv_path):
    """AE médio por (dataset, repetition, modelo[, variante]), em blocos."""
    cols = pd.read_csv(csv_path, nrows=0).columns.tolist()
    tem_var = "variante" in cols
    usecols = ["dataset", "repetition", "modelo", "erro"] + (["variante"] if tem_var else [])
    chaves = ["dataset", "repetition", "modelo"] + (["variante"] if tem_var else [])
    soma = None
    for ch in pd.read_csv(csv_path, usecols=usecols, chunksize=CHUNK):
        ch["erro"] = pd.to_numeric(ch["erro"], errors="coerce")
        ch = ch.dropna(subset=["erro"])
        g = ch.groupby(chaves, observed=True)["erro"].agg(["sum", "count"])
        soma = g if soma is None else soma.add(g, fill_value=0)
    df = (soma["sum"] / soma["count"]).rename("ae").reset_index()
    if tem_var:
        # no exp_051 o nome do modelo já traz o sufixo da variante
        # (ex. "nosyn_gbr_pymfe" com variante "pymfe"): tira a duplicata
        df["modelo"] = [m[: -(len(v) + 1)] if m.endswith("_" + v) else m
                        for m, v in zip(df["modelo"], df["variante"])]
        df["chave"] = df["modelo"] + "__" + df["variante"]
    else:
        df["chave"] = df["modelo"]
    return df, tem_var


def ranks_por_dataset(df):
    """Média nas repetições e rank por dataset. Descarta datasets incompletos."""
    media = df.groupby(["dataset", "chave"])["ae"].mean().unstack()
    faltando = int(media.isna().any(axis=1).sum())
    if faltando:
        print(f"⚠️  {faltando} datasets com modelo faltando descartados")
    media = media.dropna()
    rank = media.rank(axis=1, method="average", ascending=True)
    out = rank.stack().rename("rank_dataset").reset_index()
    out["ae"] = media.stack().values
    return out


def boxplot(df, out_dir, nome, titulo, tem_var):
    if df["chave"].nunique() < 2:
        return
    dados = ranks_por_dataset(df)
    ordem = (dados.groupby("chave")["rank_dataset"].median().sort_values().index.tolist())
    n = len(ordem)
    labels = []
    for c in ordem:
        if tem_var and "__" in c:
            m, v = c.split("__", 1)
            labels.append(rotulo(m, v))
        else:
            labels.append(rotulo(c))

    fig, ax = plt.subplots(figsize=(max(7.2, n * 0.55), 3.5 + (0.8 if n > 24 else 0)))
    sns.boxplot(
        data=dados, x="chave", y="rank_dataset",
        hue="chave", order=ordem, hue_order=ordem,
        palette=sns.color_palette("Spectral", n_colors=n), dodge=False, legend=False,
        width=0.55, linewidth=0.8,
        flierprops=dict(marker="o", markerfacecolor="none", markeredgecolor="#555555",
                        markeredgewidth=0.6, markersize=3.5),
        medianprops=dict(color="black", linewidth=1.4),
        whiskerprops=dict(linewidth=0.8), capprops=dict(linewidth=0.8),
        boxprops=dict(linewidth=0.8), ax=ax,
    )
    ax.set_title(titulo, fontsize=11, pad=10)
    ax.set_xlabel("Methods", labelpad=6)
    ax.set_ylabel("Rank (AE)", labelpad=6)
    ax.set_ylim(0, n + 1)
    ax.yaxis.set_major_locator(ticker.MultipleLocator(1 if n <= 16 else (2 if n <= 32 else 5)))
    ax.yaxis.set_minor_locator(ticker.NullLocator())
    for sp in ax.spines.values():
        sp.set_linewidth(0.4)
        sp.set_color("#aaaaaa")
    ax.tick_params(which="both", length=0)
    ax.set_xticks(range(n))
    ax.set_xticklabels(labels, rotation=40, ha="right", rotation_mode="anchor")
    plt.tight_layout()
    path = os.path.join(out_dir, f"rank_boxplot_{nome}.png")
    plt.savefig(path, dpi=300)
    plt.close(fig)
    print(f"Salvo: {path} ({dados['dataset'].nunique()} datasets, {n} modelos)")
    print(f"Ranking — {titulo}")
    for i, c in enumerate(ordem, start=1):
        s = dados[dados["chave"] == c]
        print(f"{i:3d}. {c:<30} | Median Rank = {s['rank_dataset'].median():6.2f} "
              f"| Mean Rank = {s['rank_dataset'].mean():6.2f} | Mean AE = {s['ae'].mean():.6f}")
    print()


def processar(csv_path, out_dir, titulo, base=None):
    print(f"\n===== {csv_path}")
    df, tem_var = carregar(csv_path)
    if base:
        # exp_052.2: completa com as variantes do CSV-base (exp_052) que não
        # foram re-rodadas aqui; as re-rodadas substituem as do base.
        b, _ = carregar(base)
        b = b[~b["variante"].isin(set(df["variante"]))]
        print(f"+ base {base}: variantes {sorted(b['variante'].unique())}")
        df = pd.concat([df, b], ignore_index=True)
    print(f"datasets: {df['dataset'].nunique()} | repetições: {df['repetition'].nunique()} "
          f"| modelos: {df['chave'].nunique()}")
    shutil.rmtree(out_dir, ignore_errors=True)
    os.makedirs(out_dir, exist_ok=True)

    boxplot(df, out_dir, "todos", f"{titulo} — all methods", tem_var)

    abl = df[df["modelo"].str.startswith(("smq", "nosyn", "MoSS"))]
    if abl["chave"].nunique() != df["chave"].nunique():
        boxplot(abl, out_dir, "ablacao", f"{titulo} — SMQ vs NoSyn", tem_var)

    if tem_var:
        # uma figura por família de regressor: compara as variantes entre si
        for fam in sorted(df["modelo"].unique()):
            sel = df[df["modelo"] == fam]
            boxplot(sel, out_dir, f"familia_{fam}",
                    f"{titulo} — {rotulo(fam)} across feature sets", tem_var)
        # uma figura por variante: compara os modelos dentro da variante
        for var in sorted(df["variante"].unique()):
            sel = df[df["variante"] == var]
            boxplot(sel, out_dir, f"variante_{var}",
                    f"{titulo} — feature set {VAR_MAP.get(var, var)}", tem_var)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", nargs="*", default=None)
    ap.add_argument("--out", default=None)
    ap.add_argument("--titulo", default=None)
    ap.add_argument("--base", default=None, help="CSV com as variantes não re-rodadas")
    args = ap.parse_args()
    here = os.path.dirname(os.path.abspath(__file__))
    csvs = args.csv or sorted(f for f in os.listdir(here)
                              if f.startswith("results_") and f.endswith(".csv"))
    for c in csvs:
        base = os.path.splitext(os.path.basename(c))[0].replace("results_", "")
        processar(c, args.out or f"boxplots_{base}", args.titulo or base.replace("_", " "), args.base)


if __name__ == "__main__":
    main()
