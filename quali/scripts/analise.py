"""Análise estatística do experimento final e geração de tabelas, figuras e macros.

Para cada cenário (binário, multiclasse):
  1. AE médio por (dataset, repetição, método), só com tarefas completas
     (todos os métodos com todos os lotes de teste);
  2. AE médio por dataset (média das repetições, as mesmas para todos os
     métodos, portanto comparação pareada);
  3. ranks por dataset (1 = menor AE; empates recebem o rank médio);
  4. teste de Friedman e correção de Iman-Davenport (Demšar, 2006);
  5. pós-teste de Nemenyi e diagrama de diferença crítica (CD);
  6. Wilcoxon pareado com correção de Holm.
A comparação principal usa UMA configuração do modelo proposto (a de melhor rank médio
entre as nove, na média dos dois cenários) contra as referências; as nove configurações
são comparadas entre si à parte (ablação), para não inflar os ranks.

Saídas: quali/tabelas/*.tex, quali/figuras/*.pdf, quali/tabelas/numeros.tex
(macros com os números citados no texto) e quali/dados/resumo_<cenario>.json.

Uso: python analise.py
"""
import json
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker
import numpy as np
import pandas as pd
from scipy.stats import chi2, f as fdist, rankdata, studentized_range, wilcoxon

import config as C

plt.rcParams.update({
    "font.family": "STIXGeneral", "mathtext.fontset": "stix", "font.size": 9,
    "pdf.fonttype": 42, "axes.linewidth": 0.6,
})

# ------------------------------------------------------------------
# formatação em português (vírgula decimal)
# ------------------------------------------------------------------


def num(x, nd=4):
    return f"{x:.{nd}f}".replace(".", ",")


def pval(p):
    """p-valor em modo texto: 0,0123 ou 1,2 × 10^{-5}."""
    if p >= 0.1:
        return num(p, 3)
    if p >= 1e-3:                       # 4 casas: 0,0496 não pode virar "0,050"
        return num(p, 4)
    m, e = f"{p:.1e}".split("e")
    return f"\\ensuremath{{{m.replace('.', '{,}')} \\times 10^{{{int(e)}}}}}"

# ------------------------------------------------------------------
# dados
# ------------------------------------------------------------------


def ler_agg(nome, prev=False):
    """Agregados com as referências do exp_055 e o MRQ da fonte escolhida em config.FONTE_MRQ."""
    suf = "_prev" if prev else ""
    path = os.path.join(C.DADOS, f"agg_{nome}{suf}.csv")
    if not os.path.exists(path):
        return None
    d = pd.read_csv(path)
    if C.FONTE_MRQ == "exp056":
        p2 = os.path.join(C.DADOS, f"agg_{nome}_mrq056{suf}.csv")
        if not os.path.exists(p2):
            return None
        d = pd.concat([d[~d["modelo"].isin(list(C.REGRESSORES))], pd.read_csv(p2)], ignore_index=True)
    return d


def carregar(nome):
    cen = C.CENARIOS[nome]
    d = ler_agg(nome)
    if d is None:
        return None
    d = d[d["count"] == cen["n_lotes"]].copy()            # lotes completos
    d["metodo"] = [C.rotulo(m, v) for m, v in zip(d["modelo"], d["variante"])]
    d["ae"] = d["sum"] / d["count"]
    tab = d.pivot_table(index=["dataset", "repetition"], columns="metodo", values="ae")
    metodos = list(tab.columns)
    tab = tab.dropna()                                       # tarefas com todos os métodos
    return tab, metodos


def por_dataset(tab):
    return tab.groupby(level="dataset").mean()


def friedman(M):
    """M: datasets x métodos (AE). Retorna ranks médios e estatísticas."""
    N, k = M.shape
    R = np.apply_along_axis(rankdata, 1, M.values)          # 1 = menor AE
    rm = R.mean(axis=0)
    chi = 12 * N / (k * (k + 1)) * (np.sum(rm ** 2) - k * (k + 1) ** 2 / 4)
    p_chi = chi2.sf(chi, k - 1)
    ff = (N - 1) * chi / (N * (k - 1) - chi)
    p_ff = fdist.sf(ff, k - 1, (k - 1) * (N - 1))
    q = studentized_range.ppf(1 - C.ALFA, k, np.inf) / np.sqrt(2)
    cd = q * np.sqrt(k * (k + 1) / (6 * N))
    return pd.Series(rm, index=M.columns), R, dict(N=N, k=k, chi2=chi, p_chi2=p_chi,
                                                   FF=ff, p_FF=p_ff, q_alfa=q, CD=cd)


def holm(p):
    p = np.asarray(p, float)
    ordem = np.argsort(p)
    m = len(p)
    adj = np.empty(m)
    acum = 0.0
    for i, j in enumerate(ordem):
        acum = max(acum, min(1.0, (m - i) * p[j]))
        adj[j] = acum
    return adj

# ------------------------------------------------------------------
# diagrama CD (Demšar, 2006)
# ------------------------------------------------------------------


def grupos_nemenyi(r, cd):
    """Grupos maximais de métodos consecutivos (por rank) sem diferença
    significativa: diferença de rank médio menor que a CD."""
    k = len(r)
    gs = []
    for i in range(k):
        j = i
        while j + 1 < k and r[j + 1] - r[i] < cd:
            j += 1
        if j > i:
            gs.append((i, j))
    return [g for g in gs if not any(h != g and h[0] <= g[0] and g[1] <= h[1] for h in gs)]


def diagrama_cd(ranks, cd, path, propostos=()):
    ranks = ranks.sort_values()
    nomes, r = list(ranks.index), ranks.values
    k = len(r)
    larg, esp = 6.3, 1.85                                  # polegadas
    escala = larg - 2 * esp
    pos = lambda x: esp + escala * (x - 1) / (k - 1)
    n_esq = (k + 1) // 2
    passo = 0.135
    gs = grupos_nemenyi(r, cd)
    y_cd = 0.22                                            # barra da CD
    y_eixo = y_cd + 0.38
    y_grupo0 = y_eixo + 0.12
    y_rot0 = y_grupo0 + 0.08 * max(len(gs), 1) + 0.12
    alt = y_rot0 + passo * max(n_esq, k - n_esq) + 0.02
    fig = plt.figure(figsize=(larg, alt))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, larg)
    ax.set_ylim(alt, 0)
    ax.axis("off")
    # eixo
    ax.plot([pos(1), pos(k)], [y_eixo, y_eixo], color="k", lw=0.7)
    for t in range(1, k + 1):
        ax.plot([pos(t), pos(t)], [y_eixo, y_eixo - 0.06], color="k", lw=0.7)
        ax.text(pos(t), y_eixo - 0.1, str(t), ha="center", va="bottom", fontsize=8)
    for t in np.arange(1.5, k, 1.0):
        ax.plot([pos(t), pos(t)], [y_eixo, y_eixo - 0.03], color="k", lw=0.5)
    # barra da CD
    ax.plot([pos(1), pos(1 + cd)], [y_cd, y_cd], color="k", lw=0.9)
    for xx in (pos(1), pos(1 + cd)):
        ax.plot([xx, xx], [y_cd - 0.04, y_cd + 0.04], color="k", lw=0.9)
    ax.text((pos(1) + pos(1 + cd)) / 2, y_cd - 0.07, f"CD = {num(cd, 2)}", ha="center", va="bottom",
            fontsize=8)
    # rótulos
    for i, (nm, rv) in enumerate(zip(nomes, r)):
        cor = "#1f3b73" if nm in propostos else "k"
        if i < n_esq:
            y = y_rot0 + passo * i
            ax.plot([pos(rv), pos(rv), esp - 0.08], [y_eixo, y, y], color=cor, lw=0.6)
            ax.text(esp - 0.12, y, f"{nm} ({num(rv, 2)})", ha="right", va="center", color=cor)
        else:
            y = y_rot0 + passo * (k - 1 - i)
            ax.plot([pos(rv), pos(rv), larg - esp + 0.08], [y_eixo, y, y], color=cor, lw=0.6)
            ax.text(larg - esp + 0.12, y, f"{nm} ({num(rv, 2)})", ha="left", va="center", color=cor)
    # grupos sem diferença significativa
    for n, (i, j) in enumerate(gs):
        y = y_grupo0 + 0.08 * n
        ax.plot([pos(r[i]) - 0.04, pos(r[j]) + 0.04], [y, y], color="k", lw=2.2,
                solid_capstyle="butt")
    fig.savefig(path)
    plt.close(fig)
    return gs

# ------------------------------------------------------------------
# figuras complementares
# ------------------------------------------------------------------

AZUL = "#1f3b73"
CORES = {"EMQ": "#d95f02", "EMQ-BCTS": "#1b9e77", "KDEy-ML": "#7570b3", "DyS": "#e7298a",
         "PWK": "#66a61e", "PACC": "#e6ab02", "ACC": "#a6761d", "CC": "#666666", "PCC": "#999999",
         "FM": "#1f78b4"}


def dados_prevalencia(nome, metodos_sel):
    """Agregados por prevalência real da classe 1, só nas tarefas (dataset, repetição) completas para todos os
    métodos, restritos aos métodos escolhidos."""
    cen = C.CENARIOS[nome]
    d = ler_agg(nome, prev=True)
    d["metodo"] = [C.rotulo(m, v) for m, v in zip(d["modelo"], d["variante"])]
    tot = d.groupby(["dataset", "repetition", "metodo"])["count"].sum()
    ok = tot[tot == cen["n_lotes"]].reset_index()
    cnt = ok.groupby(["dataset", "repetition"])["metodo"].nunique()
    n_met = d["metodo"].nunique()
    tarefas = set(cnt[cnt == n_met].index)
    d = d[[t in tarefas for t in zip(d["dataset"], d["repetition"])]]
    return d[d["metodo"].isin(metodos_sel)]


def figura_prevalencia_pareada(nome, principal, ref, path):
    """Diferença pareada AE(principal) − AE(ref) em cada dataset, por prevalência real da classe 1 (o AE de um
    dataset numa prevalência é a média dos batches de teste das repetições). Devolve, por prevalência, a fração
    de datasets em que o principal teve AE menor que a referência."""
    d = dados_prevalencia(nome, [principal, ref])
    g = d.groupby(["metodo", "dataset", "prev"])[["sum", "count"]].sum()
    ae = (g["sum"] / g["count"]).unstack(0)
    dif = (ae[principal] - ae[ref]).unstack("prev")          # linhas: datasets; colunas: prevalências
    niveis = list(dif.columns)
    dados = [dif[p].dropna().values for p in niveis]
    venc = pd.Series([float((x < 0).mean()) for x in dados], index=niveis)
    fig, ax = plt.subplots(figsize=(6.3, 3.1))
    ax.axhline(0, color="0.35", lw=0.8, zorder=1)
    bp = ax.boxplot(dados, positions=range(len(niveis)), widths=0.6, patch_artist=True, showmeans=True,
                    medianprops=dict(color="k", lw=0.9),
                    meanprops=dict(marker="D", ms=3, mfc="white", mec="k", mew=0.6),
                    flierprops=dict(ms=2, mec=AZUL), whiskerprops=dict(lw=0.6, color=AZUL),
                    capprops=dict(lw=0.6, color=AZUL), boxprops=dict(lw=0.6, color=AZUL))
    for b in bp["boxes"]:
        b.set_facecolor(AZUL)
        b.set_alpha(0.45)
    # porcentagem de datasets em que o principal teve AE menor, acima de cada caixa
    for i, v in enumerate(venc):
        ax.text(i, 1.015, f"{100 * v:.0f}", transform=ax.get_xaxis_transform(), ha="center", va="bottom",
                fontsize=7)
    ax.set_xticks(range(len(niveis)))
    ax.set_xticklabels([f"{p:g}".replace(".", ",") if i % 2 == 0 else "" for i, p in enumerate(niveis)])
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(
        lambda v, _: f"{v:g}".replace(".", ",").replace("-", "−")))
    ax.set_xlabel("Prevalência real da classe positiva")
    ax.set_ylabel(f"AE do {principal} − AE do {ref}")
    ax.grid(axis="y", alpha=0.3, lw=0.4)
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)
    return venc


def figura_prevalencia(nome, metodos_sel, path):
    """AE médio por prevalência real da classe 1 (média nos datasets)."""
    d = dados_prevalencia(nome, metodos_sel)
    g = d.groupby(["metodo", "dataset", "prev"])[["sum", "count"]].sum()
    g = (g["sum"] / g["count"]).groupby(["metodo", "prev"]).mean().unstack(0)
    fig, ax = plt.subplots(figsize=(6.3, 3.1))
    marcas = ["o", "s", "^", "D", "v", "x"]
    for n, m in enumerate(metodos_sel):
        prop = m.startswith(C.NOME_MODELO)
        ax.plot(g.index, g[m], marker=marcas[n % 6], ms=4 if prop else 3.5, lw=2.0 if prop else 1.4,
                color=AZUL if prop else CORES.get(m, "0.3"), label=m, zorder=3 if prop else 2)
    ax.set_xlabel("Prevalência real da classe positiva")
    ax.set_ylabel("AE médio")
    ax.set_xlim(0, 1)
    virgula = matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:g}".replace(".", ","))
    ax.xaxis.set_major_formatter(virgula)
    ax.yaxis.set_major_formatter(virgula)
    ax.grid(alpha=0.3, lw=0.4)
    ax.legend(ncol=len(metodos_sel), fontsize=8.5, frameon=False, loc="lower center",
              bbox_to_anchor=(0.5, 1.0))
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)
    # versão com a dispersão entre datasets (pedido do orientador): AE de cada dataset em alguns níveis
    por_ds = (d.groupby(["metodo", "dataset", "prev"])["sum"].sum() /
              d.groupby(["metodo", "dataset", "prev"])["count"].sum())
    niveis = [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]
    fig, ax = plt.subplots(figsize=(6.3, 3.0))
    larg = 0.8 / len(metodos_sel)
    for n, m in enumerate(metodos_sel):
        prop = m.startswith(C.NOME_MODELO)
        cor = AZUL if prop else CORES.get(m, "0.3")
        dados_m = [por_ds.loc[m].xs(nv, level="prev").values for nv in niveis]
        pos = [i + (n - (len(metodos_sel) - 1) / 2) * larg for i in range(len(niveis))]
        bp = ax.boxplot(dados_m, positions=pos, widths=larg * 0.85, patch_artist=True, showfliers=True,
                        medianprops=dict(color="k", lw=0.9), flierprops=dict(ms=1.8, mec=cor),
                        whiskerprops=dict(lw=0.6, color=cor), capprops=dict(lw=0.6, color=cor),
                        boxprops=dict(lw=0.6, color=cor))
        for b in bp["boxes"]:
            b.set_facecolor(cor)
            b.set_alpha(0.55 if prop else 0.4)
        ax.plot([], [], color=cor, lw=6, alpha=0.55, label=m)
    ax.set_xticks(range(len(niveis)))
    ax.set_xticklabels([f"{v:g}".replace(".", ",") for v in niveis])
    ax.set_xlabel("Prevalência real da classe positiva")
    ax.set_ylabel("AE no dataset")
    ax.set_ylim(bottom=0)
    ax.yaxis.set_major_formatter(virgula)
    ax.grid(axis="y", alpha=0.3, lw=0.4)
    ax.legend(ncol=len(metodos_sel), fontsize=8.5, frameon=False, loc="lower center", bbox_to_anchor=(0.5, 1.0))
    fig.tight_layout()
    fig.savefig(path.replace(".pdf", "_box.pdf"))
    plt.close(fig)
    return g

# ------------------------------------------------------------------
# análise principal (1 configuração x referências) e ablação (9 configurações)
# ------------------------------------------------------------------


def propostos_de(M):
    return [m for m in M.columns if m.startswith(C.NOME_MODELO + "-")]


def wilcoxon_holm(M, alvo, outros):
    linhas = []
    for b in outros:
        dif = M[alvo] - M[b]
        w = wilcoxon(M[alvo], M[b], zero_method="wilcox", alternative="two-sided")
        linhas.append(dict(referencia=b, vitorias=int((dif < 0).sum()), derrotas=int((dif > 0).sum()),
                           p=float(w.pvalue), mediana=float(np.median(dif))))
    W = pd.DataFrame(linhas)
    W["p_holm"] = holm(W["p"])
    return W


def ds_plural(n):
    return f"{n} \\datasets{{}}"


def frase_refs(menor, maior, n, principal):
    """Resumo das comparações pareadas de Wilcoxon-Holm do principal contra cada referência.
    Cada teste vale para o seu par; a frase não afirma ordenação geral entre os métodos."""
    s = f"nas {n} comparações pareadas do {principal} com cada referência, "
    if menor == n:
        s += "a diferença foi significativa a favor dele em todas"
    elif menor == 0:
        s += "nenhuma diferença foi significativa a favor dele"
    else:
        s += f"a diferença foi significativa a favor dele em {menor}"
    if maior:
        s += f" e significativa contra ele em {maior}"
    elif menor < n:
        s += ", e em nenhuma foi significativa contra ele"
    return s


def frase_cenarios(fb, fm):
    """Junta as frases dos dois cenários; se coincidirem, uma só vale para ambos."""
    return f"nos dois cenários, {fb}" if fb == fm else f"no binário, {fb}, e, no multiclasse, {fm}"


def analisar(nome, Mfull, reps, n_tarefas, principal, pior, macros, P, Mmed=None):
    cen = C.CENARIOS[nome]
    props = propostos_de(Mfull)
    refs = [m for m in Mfull.columns if m not in props]
    final = (len(Mfull) == cen["n_datasets"]) and (reps.min() == cen["n_reps"])
    # --- comparação principal: a melhor e a pior configuração (na média dos cenários) e as referências
    M = Mfull[refs + [principal, pior]]
    rm, R, st = friedman(M)
    melhor_ref = rm[refs].idxmin()
    W = wilcoxon_holm(M, principal, refs)
    wl = W.set_index("referencia").loc[melhor_ref]
    os.makedirs(C.FIGURAS, exist_ok=True)
    os.makedirs(C.TABELAS, exist_ok=True)
    gs = diagrama_cd(rm, st["CD"], os.path.join(C.FIGURAS, f"cd_{nome}.pdf"), [principal, pior])
    sig = wl["p_holm"] < C.ALFA
    dif = rm[melhor_ref] - rm[principal]
    dif_pior = rm[pior] - rm[principal]
    n_ref_acima = int((rm[refs] < rm[pior]).sum())
    macros.update({
        f"{P}PiorRank": num(rm[pior], 2), f"{P}PiorAE": num(M[pior].mean()),
        f"{P}FrasePior": (
            f"a configuração de maior rank médio, a {pior}, teve rank {num(rm[pior], 2)} e AE médio "
            f"{num(M[pior].mean())}, atrás de {n_ref_acima} das {len(refs)} referências; a distância entre o "
            f"rank dela e o da {principal} " +
            ((f"({num(dif_pior, 3)}) fica logo " + ("acima" if dif_pior >= st["CD"] else "abaixo") +
              f" da diferença crítica ({num(st['CD'], 3)})") if abs(dif_pior - st["CD"]) < 0.01 else
             (f"({num(dif_pior, 2)}) " + ("supera a diferença crítica" if dif_pior >= st["CD"]
                                          else "é menor que a diferença crítica"))) +
            ("" if abs(dif_pior - st["CD"]) >= 0.01 else
             ("" if dif_pior >= st["CD"] else ", de modo que o teste de Nemenyi não as distingue"))),
    })
    # --- robustez: mediana das 30 médias por repetição no lugar da média (pedido do orientador)
    if Mmed is not None:
        Mm = Mmed.loc[M.index, M.columns]
        rmm, _, stm = friedman(Mm)
        Wm = wilcoxon_holm(Mm, principal, refs).set_index("referencia")
        melhor_ref_m = rmm[refs].idxmin()
        sig_m = bool(Wm.loc[melhor_ref_m, "p_holm"] < C.ALFA)
        partes = []
        if melhor_ref_m != melhor_ref:
            partes.append(f"a melhor referência passa a ser o {melhor_ref_m}, com o qual a diferença " +
                          ("continua " if sig_m == sig else "passa a ser ") +
                          ("significativa" if sig_m else "não significativa") +
                          f" ($p$ ajustado = {pval(Wm.loc[melhor_ref_m, 'p_holm'])})")
            sig_old = bool(Wm.loc[melhor_ref, "p_holm"] < C.ALFA)
            if sig_old != sig:
                partes.append(f"a diferença para o {melhor_ref} passa a ser " +
                              ("significativa" if sig_old else "não significativa") +
                              f" ($p$ ajustado = {pval(Wm.loc[melhor_ref, 'p_holm'])})")
        elif sig_m != sig:
            partes.append(f"a diferença para o {melhor_ref} passa a ser " +
                          ("significativa" if sig_m else "não significativa") +
                          f" ($p$ ajustado = {pval(Wm.loc[melhor_ref, 'p_holm'])})")
        if (stm["p_FF"] < C.ALFA) != (st["p_FF"] < C.ALFA):
            partes.append("o teste de Friedman muda de conclusão")
        macros.update({
            f"{P}MedDifRankMax": num((rmm - rm).abs().max(), 2),
            f"{P}MedMesmoVeredito": "sim" if sig_m == sig else "nao",
            f"{P}MedMudancas": " e ".join(partes),
        })
    macros.update({
        f"{P}Status": "final" if final else "parcial",
        f"{P}N": str(len(M)), f"{P}K": str(st["k"]), f"{P}Tarefas": str(n_tarefas),
        f"{P}RepsMin": str(int(reps.min())), f"{P}RepsMax": str(int(reps.max())),
        f"{P}Chi": num(st["chi2"], 2), f"{P}ChiP": pval(st["p_chi2"]),
        f"{P}FF": num(st["FF"], 2), f"{P}FFP": pval(st["p_FF"]), f"{P}CD": num(st["CD"], 2),
        f"{P}MelhorBase": melhor_ref, f"{P}MelhorBaseRank": num(rm[melhor_ref], 2),
        f"{P}MelhorBaseAE": num(M[melhor_ref].mean()),
        f"{P}PrincipalRank": num(rm[principal], 2), f"{P}PrincipalAE": num(M[principal].mean()),
        f"{P}PrincipalVit": str(int(wl["vitorias"])), f"{P}PrincipalDer": str(int(wl["derrotas"])),
        f"{P}PrincipalPHolm": pval(wl["p_holm"]),
        f"{P}NRefPiores": str(int(((W.p_holm < C.ALFA) & (W.mediana < 0)).sum())),
        f"{P}NRefMelhores": str(int(((W.p_holm < C.ALFA) & (W.mediana > 0)).sum())),
        f"{P}NRef": str(len(refs)),
        f"{P}FraseRefs": frase_refs(int(((W.p_holm < C.ALFA) & (W.mediana < 0)).sum()),
                                    int(((W.p_holm < C.ALFA) & (W.mediana > 0)).sum()), len(refs), principal),
        f"{P}FraseFriedman": (f"rejeitou a hipótese de desempenho equivalente entre os {st['k']} métodos"
                              if st["p_FF"] < C.ALFA else
                              f"não rejeitou a hipótese de desempenho equivalente entre os {st['k']} métodos"),
        f"{P}FraseNemenyi": (
            f"a diferença de rank médio entre eles ({num(abs(dif), 2)}) é menor que a diferença crítica "
            f"({num(st['CD'], 2)}), de modo que o teste de Nemenyi não os distingue" if abs(dif) < st["CD"] else
            f"a diferença de rank médio entre eles ({num(abs(dif), 2)}) supera a diferença crítica "
            f"({num(st['CD'], 2)}), o que caracteriza diferença significativa pelo teste de Nemenyi"),
        f"{P}FraseWilcoxon": (
            f"o {principal} teve AE menor que o {melhor_ref} em {int(wl['vitorias'])} dos "
            f"{ds_plural(len(M))} e maior em {int(wl['derrotas'])}; o teste de Wilcoxon, com correção de Holm "
            f"para as {len(refs)} comparações, " +
            (f"indica diferença significativa ($p$ ajustado = {pval(wl['p_holm'])})" if sig else
             f"não indica diferença significativa ($p$ ajustado = {pval(wl['p_holm'])})")),
        f"{P}FraseLimite": (" Esse $p$ ajustado está muito próximo de $\\alpha$, e a conclusão depende da "
                            "correção para comparações múltiplas adotada." if abs(wl["p_holm"] - C.ALFA) < 0.01 else ""),
    })
    if cen["tem_prev"]:
        top = list(rm[refs].sort_values().index[:3])
        g = figura_prevalencia(nome, [principal] + top, os.path.join(C.FIGURAS, f"ae_prevalencia_{nome}.pdf"))
        ext = (g.index <= 0.1001) | (g.index >= 0.8999)
        meio = (g.index >= 0.2999) & (g.index <= 0.7001)
        for rot, msk in (("Ext", ext), ("Meio", meio)):
            a, b = g.loc[msk, principal].mean(), g.loc[msk, melhor_ref].mean()
            macros[f"{P}AE{rot}Prop"] = num(a)
            macros[f"{P}AE{rot}Base"] = num(b)
            ganho = 100 * (b - a) / b
            macros[f"{P}Dif{rot}"] = (f"{num(abs(ganho), 1)}\\% menor" if ganho >= 0
                                      else f"{num(abs(ganho), 1)}\\% maior")
        # diferença pareada principal x melhor referência, por prevalência (Figura 4)
        venc = figura_prevalencia_pareada(nome, principal, melhor_ref,
                                          os.path.join(C.FIGURAS, f"ae_prevalencia_{nome}_pareada.pdf"))
        prev_txt = lambda p: f"{p:g}".replace(".", "{,}")
        macros.update({
            f"{P}ParMin": f"{100 * venc.min():.0f}\\%", f"{P}ParMinP": prev_txt(venc.idxmin()),
            f"{P}ParMax": f"{100 * venc.max():.0f}\\%", f"{P}ParMaxP": prev_txt(venc.idxmax()),
            f"{P}ParAcima": str(int((venc > 0.5).sum())), f"{P}ParNiveis": str(len(venc)),
        })
    # --- ablação: as nove configurações entre si
    Aab = Mfull[props]
    rmA, _, stA = friedman(Aab)
    rv = {suf: rmA[[m for m in props if m.startswith(f"{C.NOME_MODELO}-{suf} ")]].mean() for suf in C.VARIANTES.values()}
    rr = {suf: rmA[[m for m in props if m.endswith(f"({suf})")]].mean() for suf in C.REGRESSORES.values()}
    for suf, v in {**rv, **rr}.items():
        macros[f"{P}AblRank{C.MACRO_VARIANTE.get(suf, suf.capitalize())}"] = num(v, 2)
    amp_v, amp_r = max(rv.values()) - min(rv.values()), max(rr.values()) - min(rr.values())
    macros.update({
        f"{P}AblMelhor": rmA.idxmin(), f"{P}AblMelhorRank": num(rmA.min(), 2),
        f"{P}AblChi": num(stA["chi2"], 2), f"{P}AblFFP": pval(stA["p_FF"]), f"{P}AblCD": num(stA["CD"], 2),
        f"{P}AblAmpVar": num(amp_v, 2), f"{P}AblAmpReg": num(amp_r, 2),
        f"{P}AblDescritoresPesamMais": "sim" if amp_v > amp_r else "nao",
        f"{P}AblFraseEM": (
            f"{C.VAR_EM} e {C.VAR_SEN}, que contêm a estimativa do EM, tiveram rank médio menor que o {C.VAR_MOM}" if max(rv[C.VAR_SEN], rv[C.VAR_EM]) < rv[C.VAR_MOM] else
            (f"ao menos um dos conjuntos com a estimativa do EM ({C.VAR_EM} ou {C.VAR_SEN}) teve rank médio menor que o "
             f"{C.VAR_MOM}" if min(rv[C.VAR_SEN], rv[C.VAR_EM]) < rv[C.VAR_MOM] else
             f"o {C.VAR_MOM} teve rank médio menor que os conjuntos com a estimativa do EM")),
    })
    # frases da ablação: fator que mais mudou o rank, posição da principal, indistintas pelo Nemenyi
    extenso = ["nenhuma", "uma", "duas", "três", "quatro", "cinco", "seis", "sete", "oito"]
    ordinal = ["primeira", "segunda", "terceira", "quarta", "quinta", "sexta", "sétima", "oitava", "nona"]
    melhorA = rmA.idxmin()
    indist = [m for m in props if m != melhorA and rmA[m] - rmA[melhorA] < stA["CD"]]
    pos = int((rmA < rmA[principal]).sum())
    outras = extenso[len(props) - 1]
    macros.update({
        f"{P}AblFraseFator": (
            "a escolha do conjunto de metacaracterísticas mudou mais o rank médio que a do regressor"
            if amp_v > amp_r else
            "a escolha do regressor mudou mais o rank médio que a do conjunto de metacaracterísticas"),
        f"{P}AblPrincipalRank": num(rmA[principal], 2),
        f"{P}AblFrasePrincipal": (
            f"a configuração {principal} teve o menor rank médio entre as nove ({num(rmA[principal], 2)})" if pos == 0 else
            f"a configuração de menor rank médio foi a {melhorA} ({num(rmA[melhorA], 2)}), e a {principal} "
            f"ficou na {ordinal[pos]} posição ({num(rmA[principal], 2)})"),
        f"{P}AblFraseNemenyi": (
            f"pelo teste de Nemenyi (CD = {num(stA['CD'], 2)}), a {melhorA} se distingue de todas as outras "
            f"{outras} configurações" if not indist else
            f"pelo teste de Nemenyi (CD = {num(stA['CD'], 2)}), {extenso[len(indist)]} das outras {outras} "
            f"configurações não se {'distingue' if len(indist) == 1 else 'distinguem'} da {melhorA}"),
    })
    resumo = dict(cenario=nome, final=final, n_datasets=int(len(M)), principal=principal, pior=pior,
                  melhor_baseline=melhor_ref, rank_medio=rm.to_dict(), ae_medio=M.mean().to_dict(),
                  rank_ablacao=rmA.to_dict(), ae_ablacao=Aab.mean().to_dict(),
                  wilcoxon_principal=W.to_dict(orient="records"),
                  grupos_nemenyi=[[list(rm.sort_values().index)[i] for i in range(a, b + 1)] for a, b in gs],
                  **st)
    with open(os.path.join(C.DADOS, f"resumo_{nome}.json"), "w") as f:
        json.dump(resumo, f, indent=1, ensure_ascii=False, default=float)
    print(f"[{nome}] {'FINAL' if final else 'PARCIAL'}: {len(M)} datasets, k={st['k']}, CD={st['CD']:.2f}; "
          f"{principal} rank {rm[principal]:.2f} | {melhor_ref} rank {rm[melhor_ref]:.2f} | "
          f"Wilcoxon-Holm p={wl['p_holm']:.4f} ({int(wl['vitorias'])}x{int(wl['derrotas'])})")
    return dict(M=M, rm=rm, Aab=Aab, rmA=rmA, W=W, st=st, stA=stA, final=final, Mfull=Mfull)


def escolher_principal(Ms):
    """Configuração de melhor rank médio entre as nove, na média dos dois cenários."""
    ranks = [M[propostos_de(M)].rank(axis=1).mean() for M in Ms.values()]
    return pd.concat(ranks, axis=1).mean(axis=1).idxmin()


def escolher_pior(Ms):
    """Configuração de pior rank médio entre as nove, na média dos dois cenários (mesma regra)."""
    ranks = [M[propostos_de(M)].rank(axis=1).mean() for M in Ms.values()]
    return pd.concat(ranks, axis=1).mean(axis=1).idxmax()


def tabela_resultados(out, principal, pior):
    ordem = ["CC", "PCC", "ACC", "PACC", "EMQ", "EMQ-BCTS", "DyS", "KDEy-ML", "FM", "PWK", principal, pior]
    cens = [n for n in ("binario", "multiclasse") if out.get(n) is not None]
    with open(os.path.join(C.TABELAS, "resultados.tex"), "w") as f:
        f.write("% gerado por scripts/analise.py — não editar à mão\n")
        f.write("\\begin{tabular}{l" + "cc" * len(cens) + "}\n\\toprule\n")
        f.write(" & " + " & ".join(f"\\multicolumn{{2}}{{c}}{{{C.CENARIOS[n]['titulo'].capitalize()}}}"
                                   for n in cens) + " \\\\\n")
        f.write("".join(f"\\cmidrule(lr){{{2 + 2 * i}-{3 + 2 * i}}}" for i in range(len(cens))) + "\n")
        f.write("Método" + " & AE médio & Rank médio" * len(cens) + " \\\\\n\\midrule\n")
        for m in ordem:
            cel = []
            for nome in cens:
                o = out[nome]
                cel += ([num(o["M"][m].mean()), num(o["rm"][m], 2)] if m in o["M"].columns else ["--", "--"])
            if all(c == "--" for c in cel):
                continue
            if m == principal:
                f.write("\\midrule\n")
            f.write(f"{m} & " + " & ".join(cel) + " \\\\\n")
        f.write("\\bottomrule\n\\end{tabular}\n")


def tabela_ablacao(out):
    props = [f"{C.NOME_MODELO}-{v} ({r})" for v in C.VARIANTES.values() for r in C.REGRESSORES.values()]
    cens = [n for n in ("binario", "multiclasse") if out.get(n) is not None]
    with open(os.path.join(C.TABELAS, "ablacao.tex"), "w") as f:
        f.write("% gerado por scripts/analise.py — não editar à mão\n")
        f.write("\\begin{tabular}{l" + "cc" * len(cens) + "}\n\\toprule\n")
        f.write(" & " + " & ".join(f"\\multicolumn{{2}}{{c}}{{{C.CENARIOS[n]['titulo'].capitalize()}}}"
                                   for n in cens) + " \\\\\n")
        f.write("".join(f"\\cmidrule(lr){{{2 + 2 * i}-{3 + 2 * i}}}" for i in range(len(cens))) + "\n")
        f.write("Configuração" + " & AE médio & Rank médio" * len(cens) + " \\\\\n\\midrule\n")
        for m in props:
            cel = []
            for nome in cens:
                o = out[nome]
                cel += [num(o["Aab"][m].mean()), num(o["rmA"][m], 2)]
            f.write(f"{m} & " + " & ".join(cel) + " \\\\\n")
        f.write("\\bottomrule\n\\end{tabular}\n")


def main():
    import datetime
    macros = {"NomeModelo": C.NOME_MODELO, "NomeModeloExtenso": C.NOME_MODELO_EXTENSO,
              "Alfa": num(C.ALFA, 2), "DataAnalise": datetime.date.today().strftime("%d/%m/%Y")}
    dados = {}
    for nome in ("binario", "multiclasse"):
        res = carregar(nome)
        if res is None or len(res[0]) == 0:
            print(f"[{nome}] sem tarefas completas")
            continue
        tab, _ = res
        dados[nome] = (por_dataset(tab), tab.groupby(level="dataset").size(), len(tab),
                       tab.groupby(level="dataset").median())
    principal = escolher_principal({n: v[0] for n, v in dados.items()})
    pior = escolher_pior({n: v[0] for n, v in dados.items()})
    macros["Principal"], macros["Pior"] = principal, pior
    out = {}
    for nome, P in (("binario", "Bin"), ("multiclasse", "Mc")):
        if nome in dados:
            Mfull, reps, ntar, Mmed = dados[nome]
            out[nome] = analisar(nome, Mfull, reps, ntar, principal, pior, macros, P, Mmed)
    tabela_resultados(out, principal, pior)
    if len(out) == 2:
        dmax = max(float(macros[f"{P}MedDifRankMax"].replace(",", ".")) for P in ("Bin", "Mc"))
        veredito = all(macros[f"{P}MedMesmoVeredito"] == "sim" for P in ("Bin", "Mc"))
        mud = {P: macros[f"{P}MedMudancas"] for P in ("Bin", "Mc")}
        frase = (f"Com a mediana das 30 médias por repetição no lugar da média, os ranks médios mudam no máximo "
                 f"{num(dmax, 2)}, e a conclusão sobre a diferença para a melhor referência " +
                 ("se mantém nos dois cenários" if veredito else "muda em ao menos um cenário"))
        detalhes = [f"no {'binário' if P == 'Bin' else 'multiclasse'}, {mud[P]}" for P in ("Bin", "Mc") if mud[P]]
        if detalhes:
            frase += "; " + "; ".join(detalhes)
        macros["FraseMedianaRep"] = frase
    tabela_ablacao(out)
    if len(out) == 2:
        macros["AblFraseEM"] = frase_cenarios(macros["BinAblFraseEM"], macros["McAblFraseEM"])
        fat = {P: ("conjunto" if "conjunto de metacaracterísticas mudou mais" in macros[f"{P}AblFraseFator"]
                   else "regressor") for P in ("Bin", "Mc")}
        nome_f = {"conjunto": "do conjunto de metacaracterísticas", "regressor": "do regressor"}
        macros["AblFraseFatorCenarios"] = (
            f"a escolha {nome_f[fat['Bin']]} mudou mais o rank médio nos dois cenários" if fat["Bin"] == fat["Mc"] else
            f"a escolha {nome_f[fat['Bin']]} mudou mais o rank médio no binário, e a {nome_f[fat['Mc']]}, no "
            f"multiclasse")
        rej = lambda P: ("rejeitou" if out_p[P] < C.ALFA else "não rejeitou")
        out_p = {"Bin": out["binario"]["stA"]["p_FF"], "Mc": out["multiclasse"]["stA"]["p_FF"]}
        macros["AblFraseFriedman"] = (
            f"o teste de Friedman {rej('Bin')} a hipótese de desempenho equivalente nos dois cenários"
            if rej("Bin") == rej("Mc") else
            f"o teste de Friedman {rej('Bin')} a hipótese de desempenho equivalente no binário e "
            f"{rej('Mc')} no multiclasse")
    with open(os.path.join(C.TABELAS, "numeros.tex"), "w") as f:
        f.write("% gerado por scripts/analise.py — não editar à mão\n")
        for k, v in macros.items():
            f.write(f"\\newcommand{{\\{k}}}{{{v}}}\n")


if __name__ == "__main__":
    main()
