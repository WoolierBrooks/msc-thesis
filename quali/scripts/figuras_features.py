"""Gráficos e macros da análise das metacaracterísticas por prevalência (binário).

Lê quali/dados/features_binario.csv.gz e features_importancia.csv
(gerados por features_prevalencia.py) e produz:
  figuras/features_prevalencia.pdf   metacaracterísticas x prevalência em três bases
  figuras/features_eta2.pdf          quanto da variação de cada metacaracterística a
                                     prevalência explica (eta², 30 bases)
  figuras/features_importancia.pdf   importância das metacaracterísticas no regressor RF
  tabelas/numeros_features.tex       macros citadas no texto

No binário, as metacaracterísticas da classe 0 são funções determinísticas das da
classe 1 (por exemplo, média_s0 = 1 - média_s1); por isso só as da classe 1 (positiva)
são mostradas, e as importâncias de cada par espelhado são somadas.
"""
import os
import re

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker
import numpy as np
import pandas as pd

import analise as A
import config as C

AZUL = "#1f3b73"
COR = {C.VAR_MOM: "#9aa9c7", C.VAR_EM: "#1f3b73", C.VAR_SEN: "#2e7d6e"}
# rótulos antigos gravados em dados/features_importancia.csv -> rótulos atuais
ANTIGO = {"MOM": C.VAR_MOM, "EMQ": C.VAR_EM, "SEN": C.VAR_SEN}
virgula = matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:g}".replace(".", ","))

ROTULOS = {
    "media_s1": "média dos escores", "var_s1": "variância dos escores",
    "assim_s1": "assimetria dos escores", "curt_s1": "curtose dos escores",
    "em_p1": "estimativa do EM", "em_desloc": "deslocamento em relação ao treino",
    "em_iter": "iterações até convergir",
    "sen_d-20_p1": "variação com prior $-20\\%$", "sen_d-10_p1": "variação com prior $-10\\%$",
    "sen_d+10_p1": "variação com prior $+10\\%$", "sen_d+20_p1": "variação com prior $+20\\%$",
    "sen_metade1_p1": "variação na 1ª metade", "sen_metade2_p1": "variação na 2ª metade",
    "sen_base_p1": "estimativa do EM", "sen_desvio_medio": "desvio médio sob perturbação",
    "sen_desvio_max": "desvio máximo sob perturbação", "sen_dif_metades": "diferença entre metades",
}
CONJUNTO = {f: (C.VAR_MOM if f.endswith("_s1") else C.VAR_EM if f.startswith("em_") else C.VAR_SEN) for f in ROTULOS}
EXEMPLOS = [("spambase", "fácil"), ("wine-q-white", "intermediária"), ("haberman", "difícil")]
PAINEIS = ["media_s1", "var_s1", "em_p1", "sen_dif_metades"]


def eta2(x, g):
    """Razão de correlação: fração da variância de x explicada pelos grupos g."""
    tot = np.var(x)
    if tot <= 0:
        return 0.0
    medias = pd.Series(x).groupby(g).transform("mean").values
    return float(np.var(medias) / tot)


def figura_prevalencia(F, emq_ae):
    fig, axs = plt.subplots(len(PAINEIS), len(EXEMPLOS), figsize=(6.3, 6.6), sharex=True)
    for j, (ds, nivel) in enumerate(EXEMPLOS):
        for conj, cor, est in (("calibracao", AZUL, "-"), ("teste", "0.45", "--")):
            d = F[(F.dataset == ds) & (F.conjunto == conj)]
            g = d.groupby("prev_grade")
            for i, f in enumerate(PAINEIS):
                ax = axs[i, j]
                med = g[f].median()
                ax.plot(med.index, med.values, ls=est, color=cor, lw=1.1,
                        label="batches de treinamento (escores out-of-fold)" if conj == "calibracao"
                        else "batches de teste")
                if conj == "calibracao":
                    ax.fill_between(med.index, g[f].quantile(0.1).values, g[f].quantile(0.9).values,
                                    color=cor, alpha=0.18, lw=0)
                if f == "em_p1" and conj == "calibracao":
                    ax.plot([0, 1], [0, 1], color="0.6", lw=0.6, ls=":")
        axs[0, j].set_title(f"{ds} ({nivel};\nAE do EMQ = {A.num(emq_ae[ds], 3)})", fontsize=8)
        axs[-1, j].set_xlabel("Prevalência real", fontsize=8)
    for i, f in enumerate(PAINEIS):
        axs[i, 0].set_ylabel(f"{ROTULOS[f]}\n(conjunto {CONJUNTO[f]})", fontsize=8)
    for ax in axs.ravel():
        ax.tick_params(labelsize=7)
        ax.grid(alpha=0.3, lw=0.4)
        ax.xaxis.set_major_formatter(virgula)
        ax.yaxis.set_major_formatter(virgula)
    h, l = axs[0, 0].get_legend_handles_labels()
    fig.legend(h, l, loc="lower center", ncol=2, fontsize=7.5, frameon=False, bbox_to_anchor=(0.5, 0.0))
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.savefig(os.path.join(C.FIGURAS, "features_prevalencia.pdf"))
    plt.close(fig)


def nulas(F):
    """Metacaracterísticas identicamente nulas (|valor| < 1e-10 em todos os lotes)."""
    cols = [c for c in F.columns if c not in ("dataset", "conjunto", "lote", "prev", "prev_grade")]
    mx = F[cols].abs().max()
    return list(mx[mx < 1e-10].index), float(mx[mx < 1e-10].max()) if (mx < 1e-10).any() else 0.0


def figura_eta2(F, macros, excluir):
    cal = F[F.conjunto == "calibracao"]
    linhas = []
    for ds, d in cal.groupby("dataset"):
        for f in [x for x in ROTULOS if x not in excluir]:
            linhas.append({"dataset": ds, "feature": f, "eta2": eta2(d[f].values, d["prev_grade"].values)})
    E = pd.DataFrame(linhas)
    E.to_csv(os.path.join(C.DADOS, "features_eta2.csv"), index=False)
    ordem = E.groupby("feature")["eta2"].median().sort_values().index
    fig, ax = plt.subplots(figsize=(6.3, 3.9))
    dados = [E.loc[E.feature == f, "eta2"].values for f in ordem]
    bp = ax.boxplot(dados, vert=False, widths=0.6, patch_artist=True,
                    medianprops=dict(color="k", lw=1), flierprops=dict(ms=2, mec="0.4"),
                    whiskerprops=dict(lw=0.7), capprops=dict(lw=0.7), boxprops=dict(lw=0.7))
    for patch, f in zip(bp["boxes"], ordem):
        patch.set_facecolor(COR[CONJUNTO[f]])
        patch.set_alpha(0.75)
    ax.set_yticks(range(1, len(ordem) + 1))
    ax.set_yticklabels([f"{ROTULOS[f]} ({CONJUNTO[f]})" for f in ordem], fontsize=7)
    ax.set_xlabel("$\\eta^2$: fração da variância explicada pela prevalência (30 datasets binários)")
    ax.set_xlim(0, 1.02)
    ax.grid(axis="x", alpha=0.3, lw=0.4)
    ax.xaxis.set_major_formatter(virgula)
    fig.tight_layout()
    fig.savefig(os.path.join(C.FIGURAS, "features_eta2.pdf"))
    plt.close(fig)
    med = E.groupby("feature")["eta2"].median()
    for f, tag in (("em_p1", "Em"), ("media_s1", "Media"), ("var_s1", "Var"), ("assim_s1", "Assim"),
                   ("curt_s1", "Curt"), ("sen_dif_metades", "SenMetades"), ("em_iter", "Iter")):
        if f in med:
            macros[f"EtaMed{tag}"] = A.num(med[f], 2)
    q = E[E.feature == "em_p1"]["eta2"]
    macros["EtaMinEm"] = A.num(q.min(), 2)
    macros["EtaMinMedia"] = A.num(E[E.feature == "media_s1"]["eta2"].min(), 2)
    return E


def figura_importancia(I, macros, excluir):
    def par(f):                                   # soma pares espelhados (classe 0 e classe 1)
        return re.sub(r"_(s|p)0$", r"_\g<1>1", f)
    I = I[~I["feature"].map(par).isin(excluir)].copy()
    I["feature"] = I["feature"].map(par)
    I = I.groupby(["dataset", "variante", "feature"], as_index=False)["importancia"].sum()
    fig, axs = plt.subplots(1, 3, figsize=(6.3, 2.9), gridspec_kw=dict(width_ratios=[4, 3, 4]))
    I["variante"] = I["variante"].map(lambda v: ANTIGO.get(v, v))
    for ax, v in zip(axs, [C.VAR_MOM, C.VAR_EM, C.VAR_SEN]):
        d = I[I.variante == v].groupby("feature")["importancia"]
        med = d.median().sort_values(ascending=False)   # mediana entre as bases, barras = IQR
        q1, q3 = d.quantile(0.25)[med.index], d.quantile(0.75)[med.index]
        x = np.arange(len(med))
        ax.bar(x, med.values, color=COR[v], alpha=0.85, width=0.7)
        ax.errorbar(x, med.values, yerr=[med.values - q1.values, q3.values - med.values], fmt="none",
                    ecolor="0.25", lw=0.7, capsize=1.5)
        ax.set_xticks(x)
        ax.set_xticklabels([ROTULOS.get(f, f) for f in med.index], rotation=60, ha="right", fontsize=6.5)
        ax.set_title(v, fontsize=9)
        ax.set_ylim(0, 1)
        ax.grid(axis="y", alpha=0.3, lw=0.4)
        ax.yaxis.set_major_formatter(virgula)
        macros[f"Imp{C.MACRO_VARIANTE[v]}Top"] = ROTULOS.get(med.index[0], med.index[0])
        macros[f"Imp{C.MACRO_VARIANTE[v]}TopVal"] = A.num(med.iloc[0], 2)
    axs[0].set_ylabel("Importância no RF (mediana)")
    fig.tight_layout()
    fig.savefig(os.path.join(C.FIGURAS, "features_importancia.pdf"))
    plt.close(fig)


def figura_desajuste(F, M, macros):
    """Desajuste entre lotes de calibração (out-of-fold) e de teste: diferença média, ao longo
    da grade de prevalências, entre as medianas da estimativa do EM nos dois conjuntos."""
    import json
    from scipy.stats import spearmanr
    melhor = json.load(open(os.path.join(C.DADOS, "resumo_binario.json")))["principal"]
    med = F.groupby(["dataset", "conjunto", "prev_grade"])["em_p1"].median().unstack("conjunto")
    desaj = (med["teste"] - med["calibracao"]).abs().groupby("dataset").mean()
    razao = (M[melhor] / M["EMQ"])[desaj.index]
    fig, ax = plt.subplots(figsize=(4.2, 2.8))
    ax.scatter(desaj, razao, s=14, color=AZUL)
    for ds in desaj.index:
        if desaj[ds] > 0.12 or razao[ds] < 0.1:
            ax.annotate(ds, (desaj[ds], razao[ds]), fontsize=6.5, xytext=(3, 2), textcoords="offset points")
    ax.axhline(1, color="0.3", lw=0.8, ls="--")
    ax.set_yscale("log")
    ax.set_xlabel("Desajuste treinamento/teste da estimativa do EM")
    ax.set_ylabel(f"AE do {melhor} / AE do EMQ", fontsize=8)
    ax.grid(alpha=0.3, lw=0.4, which="both")
    ax.xaxis.set_major_formatter(virgula)
    ax.yaxis.set_major_formatter(virgula)
    ax.yaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
    fig.tight_layout()
    fig.savefig(os.path.join(C.FIGURAS, "features_desajuste.pdf"))
    plt.close(fig)
    macros["DesajMelhor"] = melhor
    r1, r2 = spearmanr(desaj, razao), spearmanr(desaj, M.loc[desaj.index, "EMQ"])
    coef = lambda x: f"\\ensuremath{{{A.num(x, 2)}}}"            # sinal de menos em modo matemático
    macros["DesajRhoRazao"], macros["DesajRhoRazaoP"] = coef(r1.statistic), A.pval(r1.pvalue)
    macros["DesajRhoEMQ"], macros["DesajRhoEMQP"] = coef(r2.statistic), A.pval(r2.pvalue)


def main():
    F = pd.read_csv(os.path.join(C.DADOS, "features_binario.csv.gz"))
    I = pd.read_csv(os.path.join(C.DADOS, "features_importancia.csv"))
    tab, _ = A.carregar("binario")
    M = A.por_dataset(tab)
    emq_ae = M["EMQ"]
    macros = {}
    excluir, maxabs = nulas(F)
    excluir_par = sorted({re.sub(r"_(s|p)0$", r"_\g<1>1", f) for f in excluir})
    macros["NFeatNulas"] = str(len(excluir))
    macros["FeatNulasMax"] = "\\ensuremath{" + f"{maxabs:.0e}".replace("e-", "\\times 10^{-").replace("e+", "\\times 10^{") + "}}"
    figura_prevalencia(F, emq_ae)
    figura_eta2(F, macros, excluir_par)
    figura_importancia(I, macros, excluir_par)
    figura_desajuste(F, M, macros)
    with open(os.path.join(C.TABELAS, "numeros_features.tex"), "w") as f:
        f.write("% gerado por scripts/figuras_features.py — não editar à mão\n")
        for k, v in macros.items():
            f.write(f"\\newcommand{{\\{k}}}{{{v}}}\n")
    print(macros)


if __name__ == "__main__":
    main()
