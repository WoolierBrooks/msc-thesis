"""Figuras da apresentação da qualificação, no estilo dos slides (Archivo Narrow, paleta do IBERAMIA).

Todos os números vêm dos mesmos arquivos e funções da quali (quali/dados, quali/scripts);
nada é digitado à mão. As figuras saem em PNG com o dobro do tamanho em que aparecem no slide.

Uso: python figuras.py      (gera figuras/*.png e figuras/derivados.json)
"""
import glob
import json
import os
import subprocess
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker
import numpy as np
import pandas as pd
from matplotlib import font_manager as fm

AQUI = os.path.dirname(os.path.abspath(__file__))
QUALI = os.path.dirname(AQUI)
sys.path.insert(0, os.path.join(QUALI, "scripts"))
import analise as A            # noqa: E402  (funções de carga e agregação da quali)
import config as C             # noqa: E402
import figuras_extra as FE     # noqa: E402
import figuras_features as FF  # noqa: E402

FIG = os.path.join(AQUI, "figuras")

# paleta extraída dos slides do IBERAMIA
VINHO, VERDE, AZUL, ARDOSIA = "#B34057", "#357A70", "#3F6A9E", "#59606B"
TINTA, TEXTO, APAGADO, LINHA = "#1E2430", "#363C48", "#5F6672", "#E4E7EB"
AZUL_CLARO, VINHO_CLARO, CREME, OCRE = "#7C9CC4", "#F7E9EC", "#FBF3E4", "#C99A4B"

# 1 px de slide = 1/100 de polegada na figura; a figura é salva a 200 dpi (2x)
PT = 0.72


def px(n):
    return n * PT


def num(x, nd=2):
    return f"{x:.{nd}f}".replace(".", ",")


virgula = matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:g}".replace(".", ",").replace("-", "−"))


def estilo():
    for f in glob.glob(os.path.join(AQUI, "fontes", "*.ttf")):
        fm.fontManager.addfont(f)
    plt.rcParams.update({
        "font.family": "Archivo Narrow", "font.size": px(24), "text.color": TINTA,
        "axes.labelcolor": TEXTO, "axes.edgecolor": "#9AA0A8", "axes.linewidth": 1.0,
        "xtick.color": TEXTO, "ytick.color": TEXTO, "xtick.labelsize": px(22), "ytick.labelsize": px(22),
        "axes.labelsize": px(24), "axes.titlesize": px(26), "axes.titleweight": "bold",
        "axes.spines.top": False, "axes.spines.right": False, "mathtext.fontset": "stix",
        "figure.dpi": 100, "savefig.dpi": 200, "axes.titlecolor": TINTA,
    })


def salvar(fig, nome, tight=False):
    path = os.path.join(FIG, nome)
    if tight:
        fig.savefig(path, transparent=True, bbox_inches="tight", pad_inches=0.04)
    else:
        fig.savefig(path, transparent=True)
    plt.close(fig)
    return path


# ------------------------------------------------------------------
# capa: escores de três batches com prevalências diferentes (simulados)
# ------------------------------------------------------------------
def figura_capa():
    rng = np.random.default_rng(7)
    n, bins = 500, np.linspace(0, 1, 26)
    fig, axs = plt.subplots(3, 1, figsize=(6.4, 6.0), sharex=True)
    for ax, p in zip(axs, (0.2, 0.5, 0.8)):
        npos = int(round(n * p))
        pos, neg = rng.beta(5, 2, npos), rng.beta(2, 5, n - npos)
        ax.hist([neg, pos], bins=bins, stacked=True, color=[AZUL_CLARO, VINHO], edgecolor="white", linewidth=0.8)
        ax.set_yticks([])
        ax.spines["left"].set_visible(False)
        ax.set_title(f"batch com {int(p * 100)}% de positivos", loc="left", fontsize=px(24), pad=4)
    axs[-1].set_xlabel("escore da classe positiva", fontsize=px(24))
    axs[-1].set_xticks([0, 0.25, 0.5, 0.75, 1])
    axs[-1].xaxis.set_major_formatter(virgula)
    fig.tight_layout(h_pad=0.8)
    return salvar(fig, "capa_escores.png")


# ------------------------------------------------------------------
# diagrama de diferença crítica, desenhado no estilo dos slides
# ------------------------------------------------------------------
def figura_cd(r, nome, w=1000, h=470):
    ranks, cd, grupos = r["rank_medio"], r["CD"], r["grupos_nemenyi"]
    principal, pior = r["principal"], r["pior"]
    itens = sorted(ranks.items(), key=lambda kv: kv[1])
    k = len(itens)
    fig = plt.figure(figsize=(w / 100, h / 100))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, w)
    ax.set_ylim(h, 0)
    ax.axis("off")
    x0, x1 = 300, w - 300
    X = lambda rk: x0 + (rk - 1) / (k - 1) * (x1 - x0)
    yax = 118
    ax.plot([x0, x1], [yax, yax], color=TINTA, lw=1.8, solid_capstyle="butt")
    for t in range(1, k + 1):
        ax.plot([X(t), X(t)], [yax, yax - 12], color=TINTA, lw=1.4)
        ax.text(X(t), yax - 18, str(t), ha="center", va="bottom", fontsize=px(24), color=TEXTO)
    ycd = 34
    ax.plot([X(1), X(1 + cd)], [ycd, ycd], color=TINTA, lw=3, solid_capstyle="butt")
    for xx in (X(1), X(1 + cd)):
        ax.plot([xx, xx], [ycd - 9, ycd + 9], color=TINTA, lw=2)
    ax.text(X(1 + cd) + 14, ycd, f"CD = {num(cd)}", ha="left", va="center", fontsize=px(24), color=TINTA)
    # cliques do teste de Nemenyi (grupos não distinguíveis), logo abaixo do eixo
    for j, g in enumerate(grupos):
        rs = [ranks[m] for m in g]
        yy = yax + 20 + 11 * j
        ax.plot([X(min(rs)) - 6, X(max(rs)) + 6], [yy, yy], color=TINTA, lw=4.5, solid_capstyle="round")
    metade = (k + 1) // 2
    esq, dir_ = itens[:metade], list(reversed(itens[metade:]))
    y0 = yax + 20 + 11 * len(grupos) + 44
    passo = 56
    for lado, lista in (("esq", esq), ("dir", dir_)):
        for i, (m, rk) in enumerate(lista):
            y = y0 + i * passo
            cor = VINHO if m in (principal, pior) else TINTA
            peso = "bold" if m == principal else "normal"
            xr = X(rk)
            xl = x0 - 26 if lado == "esq" else x1 + 26
            ax.plot([xr, xr, xl], [yax, y, y], color=cor if cor == VINHO else "#7B818B", lw=1.3)
            rotulo = f"{m} ({num(rk)})" if lado == "esq" else f"({num(rk)}) {m}"
            ax.text(xl - 10 if lado == "esq" else xl + 10, y, rotulo, ha="right" if lado == "esq" else "left",
                    va="center", fontsize=px(26), color=cor, fontweight=peso)
    return salvar(fig, nome)


# ------------------------------------------------------------------
# ranks por dataset (comparação principal)
# ------------------------------------------------------------------
def figura_boxplot(Mp, principal, pior):
    fig, axs = plt.subplots(1, 2, figsize=(16.64, 5.5))
    derivados = {}
    for ax, (nome, M) in zip(axs, Mp.items()):
        R = M.rank(axis=1)
        ordem = R.agg(["mean", "median"]).T.sort_values(["mean", "median"]).index
        dados = [R[m].values for m in ordem][::-1]
        bp = ax.boxplot(dados, vert=False, widths=0.62, patch_artist=True,
                        medianprops=dict(color=TINTA, lw=2), flierprops=dict(ms=4, mec=APAGADO),
                        whiskerprops=dict(lw=1.2, color=ARDOSIA), capprops=dict(lw=1.2, color=ARDOSIA),
                        boxprops=dict(lw=1.2), showmeans=True,
                        meanprops=dict(marker="D", ms=7, mfc=VINHO, mec=VINHO))
        for patch, m in zip(bp["boxes"], list(ordem)[::-1]):
            d = m in (principal, pior)
            patch.set_facecolor(VINHO_CLARO if d else "#FFFFFF")
            patch.set_edgecolor(VINHO if d else ARDOSIA)
        ax.set_yticks(range(1, len(ordem) + 1))
        ax.set_yticklabels(list(ordem)[::-1], fontsize=px(22))
        for lab in ax.get_yticklabels():
            if lab.get_text() in (principal, pior):
                lab.set_color(VINHO)
                if lab.get_text() == principal:
                    lab.set_fontweight("bold")
        ax.set_xlabel("Rank no dataset (1 = melhor)")
        ax.set_xlim(0.5, len(ordem) + 0.5)
        ax.set_xticks(range(1, len(ordem) + 1))
        ax.set_title(f"{C.CENARIOS[nome]['titulo'].capitalize()} ({len(M)} datasets)", loc="left")
        ax.grid(axis="x", color=LINHA, lw=1)
        ax.set_axisbelow(True)
        rp = R[principal]
        derivados[nome] = {"pior_posicao_principal": float(rp.max()),
                           "vezes_primeiro_principal": int((rp == 1).sum()),
                           "vezes_primeiro_emq": int((R["EMQ"] == 1).sum())}
    fig.tight_layout(w_pad=3)
    salvar(fig, "boxplot_ranks.png")
    return derivados


# ------------------------------------------------------------------
# diferença pareada por prevalência (binário)
# ------------------------------------------------------------------
def figura_prevalencia(principal, ref):
    d = A.dados_prevalencia("binario", [principal, ref])
    g = d.groupby(["metodo", "dataset", "prev"])[["sum", "count"]].sum()
    ae = (g["sum"] / g["count"]).unstack(0)
    dif = (ae[principal] - ae[ref]).unstack("prev")
    niveis = list(dif.columns)
    dados = [dif[p].dropna().values for p in niveis]
    venc = [float((x < 0).mean()) for x in dados]
    fig, ax = plt.subplots(figsize=(11.6, 5.6))
    ax.axhline(0, color=TINTA, lw=1.4, zorder=1)
    bp = ax.boxplot(dados, positions=range(len(niveis)), widths=0.62, patch_artist=True, showmeans=True,
                    medianprops=dict(color=TINTA, lw=1.8),
                    meanprops=dict(marker="D", ms=5, mfc="white", mec=TINTA, mew=1),
                    flierprops=dict(ms=3.5, mec=AZUL), whiskerprops=dict(lw=1.1, color=AZUL),
                    capprops=dict(lw=1.1, color=AZUL), boxprops=dict(lw=1.1, color=AZUL))
    for b in bp["boxes"]:
        b.set_facecolor("#C9D6E8")
    for i, v in enumerate(venc):
        ax.text(i, 1.012, f"{100 * v:.0f}", transform=ax.get_xaxis_transform(), ha="center", va="bottom",
                fontsize=px(21), color=TEXTO)
    ax.text(-0.6, 1.10, "% de datasets em que o MRQ-EM1 (GBR) teve AE menor", transform=ax.get_xaxis_transform(),
            ha="left", va="bottom", fontsize=px(22), color=APAGADO)
    ax.set_xticks(range(len(niveis)))
    ax.set_xticklabels([f"{p:g}".replace(".", ",") if i % 2 == 0 else "" for i, p in enumerate(niveis)])
    ax.yaxis.set_major_formatter(virgula)
    ax.set_xlabel("Prevalência real da classe positiva")
    ax.set_ylabel(f"AE do {principal} − AE do {ref}")
    ax.grid(axis="y", color=LINHA, lw=1)
    ax.set_axisbelow(True)
    fig.tight_layout()
    salvar(fig, "prevalencia_pareada.png")
    return {"venc_min": min(venc), "venc_max": max(venc)}


# ------------------------------------------------------------------
# metacaracterísticas em função da prevalência (três datasets binários)
# ------------------------------------------------------------------
def figura_features():
    F = pd.read_csv(os.path.join(C.DADOS, "features_binario.csv.gz"))
    tab, _ = A.carregar("binario")
    emq_ae = A.por_dataset(tab)["EMQ"]
    paineis = ["media_s1", "var_s1", "em_p1"]
    rot = {"media_s1": "média", "var_s1": "variância", "em_p1": "estimativa do EM"}
    fig, axs = plt.subplots(len(paineis), len(FF.EXEMPLOS), figsize=(11.8, 6.3), sharex=True)
    for j, (ds, nivel) in enumerate(FF.EXEMPLOS):
        for conj, cor, est in (("calibracao", VERDE, "-"), ("teste", ARDOSIA, "--")):
            d = F[(F.dataset == ds) & (F.conjunto == conj)]
            g = d.groupby("prev_grade")
            for i, f in enumerate(paineis):
                ax = axs[i, j]
                med = g[f].median()
                ax.plot(med.index, med.values, ls=est, color=cor, lw=2.2,
                        label="batches de treinamento" if conj == "calibracao" else "batches de teste")
                if conj == "calibracao":
                    ax.fill_between(med.index, g[f].quantile(0.1).values, g[f].quantile(0.9).values,
                                    color=cor, alpha=0.18, lw=0)
                if f == "em_p1" and conj == "calibracao":
                    ax.plot([0, 1], [0, 1], color="#A0A6AE", lw=1, ls=":")
        axs[0, j].set_title(f"{ds} ({nivel})", loc="left", fontsize=px(24))
        axs[-1, j].set_xlabel("Prevalência real", fontsize=px(22))
    for i, f in enumerate(paineis):
        axs[i, 0].set_ylabel(rot[f], fontsize=px(22))
    for ax in axs.ravel():
        ax.tick_params(labelsize=px(20))
        ax.grid(color=LINHA, lw=0.8)
        ax.set_axisbelow(True)
        ax.xaxis.set_major_formatter(virgula)
        ax.yaxis.set_major_formatter(virgula)
        ax.yaxis.set_major_locator(matplotlib.ticker.MaxNLocator(3))
    h, l = axs[0, 0].get_legend_handles_labels()
    fig.legend(h, l, loc="lower center", ncol=2, fontsize=px(22), frameon=False, bbox_to_anchor=(0.5, 0.0))
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    salvar(fig, "features_prevalencia.png")
    return {"ae_emq": {ds: float(emq_ae[ds]) for ds, _ in FF.EXEMPLOS}}


# ------------------------------------------------------------------
# equações (mathtext, fonte STIX), recortadas ao conteúdo
# ------------------------------------------------------------------
def equacao(nome, tex, tamanho=40, cor=TINTA):
    fig = plt.figure(figsize=(0.1, 0.1))
    fig.text(0, 0, tex, fontsize=px(tamanho), color=cor)
    return salvar(fig, nome, tight=True)


def figuras_equacoes():
    tpr, fpr, p = 0.9, 0.1, 0.05
    pcc = tpr * p + fpr * (1 - p)
    v = lambda x: f"{x:g}".replace(".", "{,}")
    equacao("eq_cc.png", r"$\hat{p}_{\mathrm{CC}} = \mathrm{TPR}\cdot p + \mathrm{FPR}\cdot(1-p) = "
            rf"{v(tpr)}\cdot {v(p)} + {v(fpr)}\cdot {v(1 - p)} = {v(round(pcc, 4))}$", 36)
    equacao("eq_shift.png", r"$P_{\mathrm{te}}(y) \neq P_{\mathrm{tr}}(y), \qquad "
            r"P_{\mathrm{te}}(\mathbf{x} \mid y) = P_{\mathrm{tr}}(\mathbf{x} \mid y)$", 36)
    equacao("eq_simplex.png", r"$\hat{\mathbf{p}}(S) = (\hat{p}_1, \ldots, \hat{p}_c), \qquad "
            r"\hat{p}_j \geq 0, \qquad \sum_{j=1}^{c} \hat{p}_j = 1$", 34)
    equacao("eq_ae.png", r"$\mathrm{AE} = \frac{1}{c}\sum_{j=1}^{c} \left|\hat{p}_j - p_j\right|$", 38)
    equacao("eq_em.png", r"$s_j^{(t)}(\mathbf{x}) = \frac{(\hat{p}_j^{(t)}/\pi_j)\; s_j(\mathbf{x})}"
            r"{\sum_{k=1}^{c} (\hat{p}_k^{(t)}/\pi_k)\; s_k(\mathbf{x})}, \qquad "
            r"\hat{p}_j^{(t+1)} = \frac{1}{n}\sum_{\mathbf{x} \in S} s_j^{(t)}(\mathbf{x}), \qquad "
            r"\hat{p}_j^{(0)} = \pi_j$", 36)
    equacao("eq_norm.png", r"$\hat{p}_j(S) = \frac{\min\{1,\ \max\{0,\ f_j(\phi(S))\}\}}"
            r"{\sum_{k=1}^{c} \min\{1,\ \max\{0,\ f_k(\phi(S))\}\}}$", 34)
    equacao("eq_ccpcc.png", r"$\hat{p}_j^{\,\mathrm{CC}} = \frac{1}{n}\sum_{\mathbf{x} \in S} "
            r"\mathbf{1}[h(\mathbf{x}) = j], \qquad \hat{p}_j^{\,\mathrm{PCC}} = \frac{1}{n}"
            r"\sum_{\mathbf{x} \in S} s_j(\mathbf{x})$", 36)
    equacao("eq_acc.png", r"$\hat{p}^{\,\mathrm{ACC}} = \frac{\hat{p}^{\,\mathrm{CC}} - \mathrm{fpr}}"
            r"{\mathrm{tpr} - \mathrm{fpr}}$", 38)
    return {"cc_exemplo": {"tpr": tpr, "fpr": fpr, "p": p, "pcc": pcc}}


# ------------------------------------------------------------------
# figuras do texto da quali reaproveitadas no apêndice (PDF -> PNG)
# ------------------------------------------------------------------
def figuras_texto():
    for nome in ("rank_por_classes_todos", "dificuldade", "features_desajuste"):
        pdf = os.path.join(C.FIGURAS, f"{nome}.pdf")
        subprocess.run(["pdftoppm", "-r", "220", "-png", "-singlefile", pdf, os.path.join(FIG, f"texto_{nome}")],
                       check=True)


def main():
    os.makedirs(FIG, exist_ok=True)
    estilo()
    der = {}
    figura_capa()
    Mp = {}
    resumos = {}
    for nome in ("binario", "multiclasse"):
        _, Mp[nome], _, _, r = FE.dados(nome)
        resumos[nome] = r
        figura_cd(r, f"cd_{nome}.png")
        # conferência: os ranks recalculados batem com os do resumo da quali
        R = Mp[nome].rank(axis=1).mean()
        for m, v in r["rank_medio"].items():
            assert abs(R[m] - v) < 1e-9, (nome, m, R[m], v)
    principal, pior = resumos["binario"]["principal"], resumos["binario"]["pior"]
    der["ranks"] = figura_boxplot(Mp, principal, pior)
    der["prevalencia"] = figura_prevalencia(principal, resumos["binario"]["melhor_baseline"])
    der["features"] = figura_features()
    der.update(figuras_equacoes())
    figuras_texto()
    with open(os.path.join(FIG, "derivados.json"), "w") as f:
        json.dump(der, f, ensure_ascii=False, indent=1)
    print(json.dumps(der, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
