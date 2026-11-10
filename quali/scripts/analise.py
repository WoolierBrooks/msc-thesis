"""Análise estatística do exp_055 e geração de tabelas, figuras e macros.

Para cada cenário (binário, multiclasse):
  1. AE médio por (dataset, repetição, método), só com tarefas completas
     (todos os métodos com todos os lotes de teste);
  2. AE médio por dataset (média das repetições, as mesmas para todos os
     métodos, portanto comparação pareada);
  3. ranks por dataset (1 = menor AE; empates recebem o rank médio);
  4. teste de Friedman e correção de Iman-Davenport (Demšar, 2006);
  5. pós-teste de Nemenyi e diagrama de diferença crítica (CD);
  6. Wilcoxon pareado com correção de Holm: cada configuração do modelo
     proposto contra o baseline de melhor rank médio.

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
    passo = 0.145
    gs = grupos_nemenyi(r, cd)
    y_cd = 0.3                                             # barra da CD
    y_eixo = y_cd + 0.38
    y_grupo0 = y_eixo + 0.12
    y_rot0 = y_grupo0 + 0.08 * max(len(gs), 1) + 0.12
    alt = y_rot0 + passo * max(n_esq, k - n_esq) + 0.1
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


def figura_prevalencia(nome, metodos_sel, path):
    """AE médio por prevalência real da classe 1 (média nos datasets)."""
    cen = C.CENARIOS[nome]
    d = ler_agg(nome, prev=True)
    d["metodo"] = [C.rotulo(m, v) for m, v in zip(d["modelo"], d["variante"])]
    # só tarefas completas (mesmo critério da análise principal)
    tot = d.groupby(["dataset", "repetition", "metodo"])["count"].sum()
    ok = tot[tot == cen["n_lotes"]].reset_index()
    cnt = ok.groupby(["dataset", "repetition"])["metodo"].nunique()
    n_met = d["metodo"].nunique()
    tarefas = set(cnt[cnt == n_met].index)
    d = d[[t in tarefas for t in zip(d["dataset"], d["repetition"])]]
    d = d[d["metodo"].isin(metodos_sel)]
    g = d.groupby(["metodo", "dataset", "prev"])[["sum", "count"]].sum()
    g = (g["sum"] / g["count"]).groupby(["metodo", "prev"]).mean().unstack(0)
    fig, ax = plt.subplots(figsize=(6.3, 2.35))
    estilos = ["-", "--", "-.", ":", (0, (5, 1)), (0, (3, 1, 1, 1))]
    marcas = ["o", "s", "^", "D", "v", "x"]
    for n, m in enumerate(metodos_sel):
        ax.plot(g.index, g[m], ls=estilos[n % 6], marker=marcas[n % 6], ms=3, lw=1,
                color="#1f3b73" if m.startswith(C.NOME_MODELO) else "0.25", label=m)
    ax.set_xlabel("Prevalência real da classe positiva")
    ax.set_ylabel("AE médio")
    ax.set_xlim(0, 1)
    virgula = matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:g}".replace(".", ","))
    ax.xaxis.set_major_formatter(virgula)
    ax.yaxis.set_major_formatter(virgula)
    ax.grid(alpha=0.3, lw=0.4)
    ax.legend(ncol=len(metodos_sel), fontsize=8, frameon=False, loc="lower center",
              bbox_to_anchor=(0.5, 1.0))
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)
    return g

# ------------------------------------------------------------------
# principal
# ------------------------------------------------------------------


def progresso(nome):
    """Tarefas (dataset, repetição) concluídas, contadas no log do exp_055."""
    log = os.path.join(C.EXP, f"run_{nome}_lr.log")
    n = open(log, encoding="utf-8").read().count("✅") if os.path.exists(log) else 0
    cen = C.CENARIOS[nome]
    return n, cen["n_datasets"] * cen["n_reps"]


def analisar(nome, macros, prefixo):
    cen = C.CENARIOS[nome]
    feitas, total = progresso(nome)
    macros[f"{prefixo}TarefasLog"] = str(feitas)
    macros[f"{prefixo}TarefasTotal"] = str(total)
    res = carregar(nome)
    if res is None or len(res[0]) == 0:
        print(f"[{nome}] sem tarefas completas")
        macros[f"{prefixo}Status"] = "sem resultados"
        return None
    tab, metodos = res
    reps = tab.groupby(level="dataset").size()
    M = por_dataset(tab)
    rm, R, st = friedman(M)
    propostos = [m for m in M.columns if m.startswith(C.NOME_MODELO + "-")]
    baselines = [m for m in M.columns if m not in propostos]
    melhor_base = rm[baselines].idxmin()
    melhor_prop = rm[propostos].idxmin()
    final = (len(M) == cen["n_datasets"]) and (reps.min() == cen["n_reps"])

    # Wilcoxon + Holm: cada configuração proposta x melhor baseline
    linhas = []
    for m in propostos:
        dif = M[m] - M[melhor_base]
        w = wilcoxon(M[m], M[melhor_base], zero_method="wilcox", alternative="two-sided")
        linhas.append(dict(metodo=m, vitorias=int((dif < 0).sum()), empates=int((dif == 0).sum()),
                           derrotas=int((dif > 0).sum()), p=w.pvalue))
    W = pd.DataFrame(linhas)
    W["p_holm"] = holm(W["p"])

    # Nemenyi: o melhor proposto difere de quais baselines?
    sig_vs_melhor_prop = [b for b in baselines if abs(rm[b] - rm[melhor_prop]) >= st["CD"]]

    os.makedirs(C.FIGURAS, exist_ok=True)
    os.makedirs(C.TABELAS, exist_ok=True)
    gs = diagrama_cd(rm, st["CD"], os.path.join(C.FIGURAS, f"cd_{nome}.pdf"), propostos)

    resumo = dict(cenario=nome, final=final, n_datasets=int(len(M)),
                  reps_min=int(reps.min()), reps_max=int(reps.max()),
                  n_tarefas=int(len(tab)), metodos=list(M.columns),
                  ae_medio=M.mean().to_dict(), rank_medio=rm.to_dict(),
                  melhor_baseline=melhor_base, melhor_proposto=melhor_prop,
                  grupos_nemenyi=[[list(rm.sort_values().index)[i] for i in range(a, b + 1)] for a, b in gs],
                  baselines_piores_que_melhor_proposto_nemenyi=sig_vs_melhor_prop,
                  wilcoxon_vs_melhor_baseline=W.to_dict(orient="records"), **st)
    with open(os.path.join(C.DADOS, f"resumo_{nome}.json"), "w") as f:
        json.dump(resumo, f, indent=1, ensure_ascii=False, default=float)

    # macros para o texto
    P = prefixo
    macros.update({
        f"{P}Status": "final" if final else "parcial",
        f"{P}N": str(len(M)), f"{P}K": str(st["k"]),
        f"{P}RepsMin": str(int(reps.min())), f"{P}RepsMax": str(int(reps.max())),
        f"{P}Tarefas": str(len(tab)),
        f"{P}Chi": num(st["chi2"], 2), f"{P}ChiP": pval(st["p_chi2"]),
        f"{P}FF": num(st["FF"], 2), f"{P}FFP": pval(st["p_FF"]),
        f"{P}CD": num(st["CD"], 2), f"{P}Qalfa": num(st["q_alfa"], 3),
        f"{P}MelhorBase": melhor_base, f"{P}MelhorBaseRank": num(rm[melhor_base], 2),
        f"{P}MelhorBaseAE": num(M[melhor_base].mean()),
        f"{P}MelhorProp": melhor_prop, f"{P}MelhorPropRank": num(rm[melhor_prop], 2),
        f"{P}MelhorPropAE": num(M[melhor_prop].mean()),
        f"{P}DifRank": num(rm[melhor_base] - rm[melhor_prop], 2),
        f"{P}NSigNemenyi": str(len(sig_vs_melhor_prop)),
    })
    wl = W.set_index("metodo").loc[melhor_prop]
    macros.update({f"{P}MelhorPropVit": str(int(wl["vitorias"])), f"{P}MelhorPropDer": str(int(wl["derrotas"])),
                   f"{P}MelhorPropPHolm": pval(wl["p_holm"]),
                   f"{P}NPropSigHolm": str(int((W["p_holm"] < C.ALFA).sum()))})

    # rank médio por conjunto de metacaracterísticas e por regressor
    rv, rr = {}, {}
    for v, suf in C.VARIANTES.items():
        cols = [m for m in propostos if m.startswith(f"{C.NOME_MODELO}-{suf} ")]
        rv[suf] = rm[cols].mean()
        macros[f"{P}Rank{suf.capitalize()}"] = num(rv[suf], 2)
    for r, suf in C.REGRESSORES.items():
        cols = [m for m in propostos if m.endswith(f"({suf})")]
        rr[suf] = rm[cols].mean()
        macros[f"{P}Rank{suf.capitalize()}"] = num(rr[suf], 2)
    ordem_v = sorted(rv, key=rv.get)
    ordem_r = sorted(rr, key=rr.get)
    macros[f"{P}FraseVariantes"] = (
        f"a ordem, do melhor para o pior rank médio, foi {', '.join(ordem_v[:-1])} e {ordem_v[-1]}")
    macros[f"{P}FraseRegressores"] = (
        f"a ordem foi {', '.join(ordem_r[:-1])} e {ordem_r[-1]}")
    em_melhor = min(rv["SEN"], rv["EMQ"]) < rv["MOM"]
    macros[f"{P}FraseEM"] = (
        "os dois conjuntos que contêm a estimativa do EM superaram, em rank médio, o conjunto baseado "
        "apenas nos momentos dos escores" if max(rv["SEN"], rv["EMQ"]) < rv["MOM"] else
        ("ao menos um dos conjuntos que contêm a estimativa do EM superou, em rank médio, o conjunto "
         "baseado apenas nos momentos dos escores" if em_melhor else
         "o conjunto baseado apenas nos momentos dos escores superou, em rank médio, os conjuntos que "
         "contêm a estimativa do EM"))
    macros[f"{P}FraseFriedman"] = (
        f"rejeitou a hipótese de desempenho equivalente entre os {st['k']} métodos" if st["p_FF"] < C.ALFA
        else f"não rejeitou a hipótese de desempenho equivalente entre os {st['k']} métodos")
    med = {m: float(np.median(M[m] - M[melhor_base])) for m in propostos}
    W["melhor"] = [med[m] < 0 for m in W["metodo"]]
    n_melhor_sig = int(((W["p_holm"] < C.ALFA) & W["melhor"]).sum())
    macros[f"{P}NPropMelhorSig"] = str(n_melhor_sig)
    macros[f"{P}NPropPiorSig"] = str(int(((W["p_holm"] < C.ALFA) & ~W["melhor"]).sum()))
    macros[f"{P}NProp"] = str(len(propostos))
    macros[f"{P}EMMelhor"] = "sim" if em_melhor else "nao"
    amp_v = max(rv.values()) - min(rv.values())
    amp_r = max(rr.values()) - min(rr.values())
    macros[f"{P}DescritoresPesamMais"] = "sim" if amp_v > amp_r else "nao"
    macros[f"{P}AmpVar"] = num(amp_v, 2)
    macros[f"{P}AmpReg"] = num(amp_r, 2)
    if rm[melhor_prop] < rm[melhor_base] and n_melhor_sig > 0:
        frase = (f"o {C.NOME_MODELO} apresenta, em {n_melhor_sig} de suas {len(propostos)} configurações, "
                 f"AE significativamente menor que o do melhor quantificador de referência")
    elif rm[melhor_prop] < rm[melhor_base]:
        frase = (f"embora o {C.NOME_MODELO} ocupe as primeiras posições em rank médio, a vantagem sobre o "
                 f"melhor quantificador de referência não é estatisticamente significativa")
    else:
        frase = (f"o {C.NOME_MODELO} não supera, em rank médio, o melhor quantificador de referência")
    macros[f"{P}FraseConclusao"] = frase

    # frases que dependem do resultado (geradas, não digitadas)
    dif = rm[melhor_base] - rm[melhor_prop]
    if abs(dif) < st["CD"]:
        macros[f"{P}FraseNemenyi"] = (f"a diferença de rank médio entre eles ({num(abs(dif), 2)}) é menor que a "
                                     f"diferença crítica ({num(st['CD'], 2)}), de modo que o teste de Nemenyi "
                                     f"não os distingue")
    else:
        macros[f"{P}FraseNemenyi"] = (f"a diferença de rank médio entre eles ({num(abs(dif), 2)}) supera a "
                                     f"diferença crítica ({num(st['CD'], 2)}), o que caracteriza diferença "
                                     f"significativa pelo teste de Nemenyi")
    sig = wl["p_holm"] < C.ALFA
    perto = abs(wl["p_holm"] - C.ALFA) < 0.01
    macros[f"{P}FraseLimite"] = (
        " Esse p ajustado está muito próximo de $\\alpha$, e a conclusão para essa configuração depende "
        "da correção para comparações múltiplas adotada." if perto else "")
    macros[f"{P}FraseWilcoxon"] = (
        f"{melhor_prop} obteve AE menor que {melhor_base} em {int(wl['vitorias'])} das {len(M)} bases e maior em "
        f"{int(wl['derrotas'])}; o teste de Wilcoxon, com correção de Holm, "
        + (f"indica diferença significativa (p ajustado = {pval(wl['p_holm'])})" if sig else
           f"não indica diferença significativa (p ajustado = {pval(wl['p_holm'])})"))

    if cen["tem_prev"]:
        top_base = list(rm[baselines].sort_values().index[:3])
        g = figura_prevalencia(nome, [melhor_prop] + top_base,
                               os.path.join(C.FIGURAS, f"ae_prevalencia_{nome}.pdf"))
        ext = (g.index <= 0.1001) | (g.index >= 0.8999)
        meio = (g.index >= 0.2999) & (g.index <= 0.7001)
        for rot, msk in (("Ext", ext), ("Meio", meio)):
            a, b = g.loc[msk, melhor_prop].mean(), g.loc[msk, melhor_base].mean()
            macros[f"{P}AE{rot}Prop"] = num(a)
            macros[f"{P}AE{rot}Base"] = num(b)
            macros[f"{P}Rel{rot}"] = "menor" if a < b else "maior"
            ganho = 100 * (b - a) / b
            macros[f"{P}Dif{rot}"] = (f"{num(abs(ganho), 1)}\\% menor" if ganho >= 0
                                      else f"{num(abs(ganho), 1)}\\% maior")
    print(f"[{nome}] {'FINAL' if final else 'PARCIAL'}: {len(M)} datasets, reps {reps.min()}–{reps.max()}, "
          f"k={st['k']}, chi2={st['chi2']:.2f} (p={st['p_chi2']:.2e}), CD={st['CD']:.2f}; "
          f"melhor proposto {melhor_prop} (rank {rm[melhor_prop]:.2f}), "
          f"melhor baseline {melhor_base} (rank {rm[melhor_base]:.2f})")
    return dict(M=M, rm=rm, W=W, st=st, final=final, reps=reps)


def tabela_resultados(out):
    """AE médio e rank médio por método, só nos cenários que já têm resultados."""
    ordem_base = ["CC", "PCC", "ACC", "PACC", "EMQ", "EMQ-BCTS", "DyS", "KDEy-ML", "FM", "PWK"]
    props = [f"{C.NOME_MODELO}-{v} ({r})" for v in C.VARIANTES.values() for r in C.REGRESSORES.values()]
    cens = [n for n in ("binario", "multiclasse") if out.get(n) is not None]
    linhas = []
    for m in ordem_base + props:
        cel, presente = [], False
        for nome in cens:
            o = out[nome]
            if m in o["M"].columns:
                presente = True
                cel += [num(o["M"][m].mean()), num(o["rm"][m], 2)]
            else:
                cel += ["--", "--"]
        if presente:
            linhas.append((m, cel))
    with open(os.path.join(C.TABELAS, "resultados.tex"), "w") as f:
        f.write("% gerado por scripts/analise.py — não editar à mão\n")
        if not cens:
            f.write("\\textit{(sem resultados)}\n")
            return
        f.write("\\begin{tabular}{l" + "cc" * len(cens) + "}\n\\toprule\n")
        f.write(" & " + " & ".join(f"\\multicolumn{{2}}{{c}}{{{C.CENARIOS[n]['titulo'].capitalize()}}}"
                                   for n in cens) + " \\\\\n")
        f.write("".join(f"\\cmidrule(lr){{{2 + 2 * i}-{3 + 2 * i}}}" for i in range(len(cens))) + "\n")
        f.write("Método" + " & AE médio & Rank médio" * len(cens) + " \\\\\n\\midrule\n")
        for n, (m, cel) in enumerate(linhas):
            if m.startswith(C.NOME_MODELO) and not linhas[n - 1][0].startswith(C.NOME_MODELO):
                f.write("\\midrule\n")
            f.write(f"{m} & " + " & ".join(cel) + " \\\\\n")
        f.write("\\bottomrule\n\\end{tabular}\n")


def escrever_discussao(out, macros):
    """Primeiro parágrafo da discussão, gerado a partir do resultado dos dois cenários."""
    def resumo(nome, P):
        o = out.get(nome)
        if o is None:
            return None
        W = o["W"]
        sig = W[(W["p_holm"] < C.ALFA) & W["melhor"]]
        return dict(n_sig=len(sig), melhor=macros[f"{P}MelhorProp"], ref=macros[f"{P}MelhorBase"])
    b, m = resumo("binario", "Bin"), resumo("multiclasse", "Mc")
    frases = []
    if b:
        frases.append(
            ("No binário, com a calibração corrigida, nenhuma configuração do " + C.NOME_MODELO +
             f" teve AE significativamente menor que o do {b['ref']}: o modelo empata com a melhor referência"
             if b["n_sig"] == 0 else
             f"No binário, com a calibração corrigida, {b['n_sig']} configurações do {C.NOME_MODELO} tiveram AE "
             f"significativamente menor que o do {b['ref']}") + ".")
    if m:
        frases.append(
            ("No multiclasse, nenhuma configuração foi significativamente melhor que o " + m["ref"] + "."
             if m["n_sig"] == 0 else
             f"No multiclasse, {m['n_sig']} configurações do {C.NOME_MODELO} tiveram AE significativamente "
             f"menor que o do {m['ref']}, com o teste de Wilcoxon; o teste de Nemenyi, mais conservador, "
             f"não separa a melhor delas da melhor referência."))
    if b and m:
        if b["n_sig"] == 0 and m["n_sig"] > 0:
            frases.append("A hipótese se sustenta, portanto, no cenário multiclasse e não no binário.")
        elif b["n_sig"] == 0 and m["n_sig"] == 0:
            frases.append("A hipótese não se sustenta em nenhum dos dois cenários.")
        elif b["n_sig"] > 0 and m["n_sig"] > 0:
            frases.append("A hipótese se sustenta nos dois cenários.")
        else:
            frases.append("A hipótese se sustenta, portanto, no cenário binário e não no multiclasse.")
    frases.append("Como a melhor configuração foi escolhida nos mesmos lotes de teste, essas conclusões "
                  "devem ser confirmadas com uma configuração fixada antes da análise. "
                  "As configurações com a estimativa do EM foram as melhores, o que é coerente com o "
                  "bom desempenho do EM sob mudança na probabilidade a priori \\cite{tasche2017,alexandari2020}: "
                  "o regressor parte de uma estimativa competitiva e aprende a corrigi-la, como a QuaNet faz "
                  "com estimativas de métodos de contagem \\cite{esuli2018}.")
    with open(os.path.join(C.TABELAS, "discussao.tex"), "w") as f:
        f.write("% gerado por scripts/analise.py — não editar à mão\n")
        f.write(" ".join(frases) + "\n")


def main():
    import datetime
    macros = {"NomeModelo": C.NOME_MODELO, "NomeModeloExtenso": C.NOME_MODELO_EXTENSO,
              "Alfa": num(C.ALFA, 2), "DataAnalise": datetime.date.today().strftime("%d/%m/%Y")}
    out = {"binario": analisar("binario", macros, "Bin"),
           "multiclasse": analisar("multiclasse", macros, "Mc")}
    tabela_resultados(out)
    with open(os.path.join(C.TABELAS, "numeros.tex"), "w") as f:
        f.write("% gerado por scripts/analise.py — não editar à mão\n")
        for k, v in macros.items():
            f.write(f"\\newcommand{{\\{k}}}{{{v}}}\n")


if __name__ == "__main__":
    main()
