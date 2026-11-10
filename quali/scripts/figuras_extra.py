"""Figuras e tabelas complementares do exp_055 (texto principal e material suplementar).

  figuras/rank_por_classes.pdf        rank médio por número mínimo de classes (multiclasse)
  figuras/rank_por_classes_todos.pdf  idem, com os 17 métodos (suplementar)
  figuras/boxplot_ranks.pdf           boxplots dos ranks por base, binário e multiclasse
  figuras/dificuldade.pdf             razão de AE MRQ/EMQ em função do AE do EMQ na base
  tabelas/porbase_<cenario>.tex       AE médio por base e método (suplementar)
  tabelas/wilcoxon_<cenario>.tex      Wilcoxon-Holm de cada configuração (suplementar)
  tabelas/numeros_extra.tex           macros citadas no texto

Uso: python figuras_extra.py   (depois de agregar.py e analise.py)
"""
import json
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker
import numpy as np
import pandas as pd
from scipy.stats import spearmanr

import analise as A
import config as C

AZUL = "#1f3b73"
AZUIS = {"RF": "#6b8cc7", "ET": "#1f3b73", "GBR": "#2e7d6e"}
virgula = matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:g}".replace(".", ","))


def eh_mrq(m):
    return m.startswith(C.NOME_MODELO + "-")


def dados(nome):
    tab, _ = A.carregar(nome)
    M = A.por_dataset(tab)
    return M, M.rank(axis=1)

# ------------------------------------------------------------------
# rank médio por número mínimo de classes
# ------------------------------------------------------------------


def familias(R):
    """Rank médio das três configurações do MRQ de cada regressor."""
    out = {}
    for suf in C.REGRESSORES.values():
        cols = [m for m in R.columns if eh_mrq(m) and m.endswith(f"({suf})")]
        out[f"{C.NOME_MODELO} ({suf})"] = R[cols].mean(axis=1)
    return pd.DataFrame(out)


def curvas_por_classes(R, info, cols):
    ks = sorted(info.unique())
    T = pd.DataFrame({k: R.loc[info[info >= k].index, cols].mean() for k in ks}).T
    n = pd.Series({k: int((info >= k).sum()) for k in ks})
    return T, n


def eixo_classes(ax, ks, n, rotulo_y=True, inverter=True):
    x = np.arange(len(ks))
    ax.set_xticks(x)
    ax.set_xticklabels([f"$\\geq${k}" for k in ks], fontsize=8.5)
    ax.set_xlabel("Número mínimo de classes $k$ das bases consideradas")
    if rotulo_y:
        ax.set_ylabel("Rank médio (1 = melhor)")
    if inverter:
        ax.invert_yaxis()
    ax.grid(alpha=0.3, lw=0.4)
    ax.yaxis.set_major_formatter(virgula)
    top = ax.twiny()
    top.set_xlim(ax.get_xlim())
    top.set_xticks(x)
    top.set_xticklabels([str(v) for v in n.values], fontsize=8)
    top.set_xlabel("Número de bases", fontsize=8.5)
    return x


def figura_por_classes(R, info, macros):
    F = familias(R)
    base_rank = R[[m for m in R.columns if not eh_mrq(m)]].mean().sort_values()
    top_base = list(base_rank.index[:4])
    RR = pd.concat([F, R[top_base]], axis=1)
    T, n = curvas_por_classes(RR, info, list(RR.columns))
    ks = list(T.index)
    fig, ax = plt.subplots(figsize=(6.3, 2.65))
    x = np.arange(len(ks))
    marcas = ["o", "s", "^", "D", "v", "P", "X"]
    for i, c in enumerate(T.columns):
        if c.startswith(C.NOME_MODELO):
            suf = c.split("(")[1].rstrip(")")
            ax.plot(x, T[c], marker=marcas[i % 7], ms=3.5, lw=1.6, color=AZUIS[suf], label=c)
        else:
            ax.plot(x, T[c], marker=marcas[i % 7], ms=3, lw=1, ls="--", color="0.45", label=c,
                    alpha=0.9, markerfacecolor="white")
    eixo_classes(ax, ks, n)
    ax.legend(ncol=4, fontsize=8, frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.22))
    fig.tight_layout()
    fig.savefig(os.path.join(C.FIGURAS, "rank_por_classes.pdf"))
    plt.close(fig)

    kmax, k3 = ks[-1], ks[0]
    amazon = [d for d in info[info >= kmax].index if "amazon" in d]
    macros.update({"McKmax": str(kmax), "McNKmax": str(int(n[kmax])), "McNAmazonKmax": str(len(amazon)),
                   "McKcorte": str(ks[min(range(len(ks)), key=lambda i: abs(n.iloc[i] - 15))])})
    for c in F.columns:
        suf = c.split("(")[1].rstrip(")").capitalize()
        macros[f"McFam{suf}Kmin"] = A.num(T.loc[k3, c], 2)
        macros[f"McFam{suf}Kmax"] = A.num(T.loc[kmax, c], 2)
    melhora = T.loc[kmax, F.columns].sub(T.loc[k3, F.columns])        # negativo = melhora
    base_piora = T.loc[kmax, top_base[0]] > T.loc[k3, top_base[0]]
    melhoram = [c for c in F.columns if melhora[c] < 0]
    pioram = [c for c in F.columns if melhora[c] > 0]
    frase = ""
    if melhoram:
        frase += ("as configurações com " + " e ".join(c.split("(")[1].rstrip(")") for c in melhoram)
                  + " melhoram de posição à medida que $k$ aumenta")
    if pioram:
        frase += ("; as com " if frase else "as configurações com ") + " e ".join(
            c.split("(")[1].rstrip(")") for c in pioram) + " pioram"
    frase += (f", e o {top_base[0]} perde posições" if base_piora else f", e o {top_base[0]} ganha posições")
    macros["McFraseClasses"] = frase
    for i, b in enumerate(top_base[:2]):
        tag = ["MelhorBase", "SegundaBase"][i]
        macros[f"Mc{tag}Nome"] = b
        macros[f"Mc{tag}Kmin"] = A.num(T.loc[k3, b], 2)
        macros[f"Mc{tag}Kmax"] = A.num(T.loc[kmax, b], 2)

    # versão com os 17 métodos (suplementar)
    T2, n2 = curvas_por_classes(R, info, list(R.columns))
    fig, axs = plt.subplots(1, 2, figsize=(9.5, 4.6), sharey=True)
    est = {"MOM": ":", "SEN": "--", "EMQ": "-"}
    for c in [m for m in T2.columns if eh_mrq(m)]:
        v = c.split("-")[1].split(" ")[0]
        suf = c.split("(")[1].rstrip(")")
        axs[0].plot(x, T2[c], ls=est[v], marker="o", ms=2.5, lw=1.2, color=AZUIS[suf], label=c)
    for i, c in enumerate([m for m in T2.columns if not eh_mrq(m)]):
        axs[1].plot(x, T2[c], marker=marcas[i % 7], ms=3, lw=1, color=plt.cm.tab10(i), label=c)
    for j, ax in enumerate(axs):
        eixo_classes(ax, ks, n2, rotulo_y=(j == 0), inverter=(j == 0))   # eixo y compartilhado
        ax.legend(fontsize=6.5, frameon=False, ncol=3, loc="upper center", bbox_to_anchor=(0.5, -0.2))
    axs[0].set_title(f"(a) Configurações do {C.NOME_MODELO}", fontsize=9, pad=24)
    axs[1].set_title("(b) Quantificadores de referência", fontsize=9, pad=24)
    fig.tight_layout()
    fig.savefig(os.path.join(C.FIGURAS, "rank_por_classes_todos.pdf"))
    plt.close(fig)

# ------------------------------------------------------------------
# boxplots dos ranks por base
# ------------------------------------------------------------------


def figura_boxplots(Rs):
    fig, axs = plt.subplots(1, 2, figsize=(6.3, 4.0))
    for ax, (nome, R) in zip(axs, Rs.items()):
        ordem = R.median().sort_values(kind="stable")
        ordem = R[ordem.index].agg(["median", "mean"]).T.sort_values(["median", "mean"]).index
        dados_bp = [R[m].values for m in ordem][::-1]
        bp = ax.boxplot(dados_bp, vert=False, widths=0.6, patch_artist=True,
                        medianprops=dict(color="k", lw=1), flierprops=dict(ms=2, mec="0.4"),
                        whiskerprops=dict(lw=0.7), capprops=dict(lw=0.7), boxprops=dict(lw=0.7))
        for patch, m in zip(bp["boxes"], list(ordem)[::-1]):
            patch.set_facecolor("#c9d5ea" if eh_mrq(m) else "white")
            patch.set_edgecolor(AZUL if eh_mrq(m) else "0.3")
        ax.set_yticks(range(1, len(ordem) + 1))
        ax.set_yticklabels(list(ordem)[::-1], fontsize=7)
        ax.set_xlabel("Rank na base (1 = melhor)")
        ax.set_title(f"({'a' if nome == 'binario' else 'b'}) {C.CENARIOS[nome]['titulo'].capitalize()}",
                     fontsize=9)
        ax.grid(axis="x", alpha=0.3, lw=0.4)
    fig.tight_layout()
    fig.savefig(os.path.join(C.FIGURAS, "boxplot_ranks.pdf"))
    plt.close(fig)

# ------------------------------------------------------------------
# dificuldade da base x razão de AE
# ------------------------------------------------------------------


def figura_dificuldade(Ms, macros):
    fig, axs = plt.subplots(1, 2, figsize=(6.3, 2.8), sharey=True)
    for ax, (nome, M) in zip(axs, Ms.items()):
        ref = M["EMQ"]
        dific = M["PCC"]                     # dificuldade medida por outro método (sem viés de denominador)
        for suf, mk in (("RF", "^"), ("ET", "o"), ("GBR", "s")):
            col = f"{C.NOME_MODELO}-EMQ ({suf})"
            razao = M[col] / ref
            ax.scatter(dific, razao, s=12, marker=mk, color=AZUIS[suf], label=col, alpha=0.85,
                       edgecolors="none")
            rho = spearmanr(dific, razao).statistic
            P = "Bin" if nome == "binario" else "Mc"
            macros[f"{P}RhoDif{suf.capitalize()}"] = A.num(rho, 2)
        if nome == "multiclasse":
            r_et = (M[f"{C.NOME_MODELO}-EMQ (ET)"] / ref).sort_values(ascending=False)
            top = [d for d in r_et.index[:4]]
            nomes = []
            for d in top:
                nb = C.nome_base(d).split(" ")[0]
                if nb not in nomes:
                    nomes.append(nb)
            macros["McPiorEtBases"] = " e ".join(nomes[:2])
            macros["McPiorEtRazao"] = A.num(r_et.iloc[0], 1)
            macros["McPiorEtAEEMQ"] = A.num(ref[r_et.index[0]], 4)
            macros["McNEtPior"] = str(int((r_et > 1).sum()))
        ax.axhline(1, color="0.3", lw=0.8, ls="--")
        ax.set_xscale("log")
        ax.set_yscale("log")
        ax.set_xlabel("AE médio do PCC na base")
        ax.set_title(f"({'a' if nome == 'binario' else 'b'}) {C.CENARIOS[nome]['titulo'].capitalize()}",
                     fontsize=9)
        ax.grid(alpha=0.3, lw=0.4, which="both")
        ax.xaxis.set_major_formatter(virgula)
        ax.yaxis.set_major_formatter(virgula)
        ax.yaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
    axs[0].set_ylabel(f"AE do {C.NOME_MODELO} / AE do EMQ")
    axs[1].legend(fontsize=7, frameon=False, loc="upper right")
    fig.tight_layout()
    fig.savefig(os.path.join(C.FIGURAS, "dificuldade.pdf"))
    plt.close(fig)

# ------------------------------------------------------------------
# tabelas do material suplementar
# ------------------------------------------------------------------


def ordem_metodos(cols):
    base = [b for b in ["CC", "PCC", "ACC", "PACC", "EMQ", "EMQ-BCTS", "DyS", "KDEy-ML", "FM", "PWK"]
            if b in cols]
    props = [f"{C.NOME_MODELO}-{v} ({r})" for v in C.VARIANTES.values() for r in C.REGRESSORES.values()]
    return base + [p for p in props if p in cols]


def tabela_por_base(nome, M, R, info=None):
    cols = ordem_metodos(list(M.columns))
    linhas = M.copy()
    linhas.index = [C.nome_base(d) for d in linhas.index]
    linhas = linhas.sort_index(key=lambda s: s.str.lower())
    with open(os.path.join(C.TABELAS, f"porbase_{nome}.tex"), "w") as f:
        f.write("% gerado por scripts/figuras_extra.py — não editar à mão\n")
        f.write("\\begin{tabular}{l" + "r" * len(cols) + "}\n\\toprule\n")
        f.write("Base & " + " & ".join(f"\\rotatebox{{90}}{{{c}}}" for c in cols) + " \\\\\n\\midrule\n")
        for ds, row in linhas.iterrows():
            melhor = row[cols].min()
            cel = [(f"\\cellcolor{{gray!30}}" if v == melhor else "") + A.num(100 * v, 2) for v in row[cols]]
            f.write(f"{ds} & " + " & ".join(cel) + " \\\\\n")
        f.write("\\midrule\n")
        f.write("AE médio & " + " & ".join(A.num(100 * M[c].mean(), 2) for c in cols) + " \\\\\n")
        f.write("Rank médio & " + " & ".join(A.num(R[c].mean(), 2) for c in cols) + " \\\\\n")
        f.write("\\bottomrule\n\\end{tabular}\n")


def tabela_wilcoxon(nome):
    r = json.load(open(os.path.join(C.DADOS, f"resumo_{nome}.json")))
    W = sorted(r["wilcoxon_vs_melhor_baseline"], key=lambda w: r["rank_medio"][w["metodo"]])
    with open(os.path.join(C.TABELAS, f"wilcoxon_{nome}.tex"), "w") as f:
        f.write("% gerado por scripts/figuras_extra.py — não editar à mão\n")
        f.write("\\begin{tabular}{lccccc}\n\\toprule\n")
        f.write("Configuração & Rank médio & Vitórias & Derrotas & $p$ & $p$ (Holm) \\\\\n\\midrule\n")
        for w in W:
            marca = "*" if w["p_holm"] < C.ALFA else ""
            f.write(f"{w['metodo']} & {A.num(r['rank_medio'][w['metodo']], 2)} & {w['vitorias']} & "
                    f"{w['derrotas']} & {A.pval(w['p'])} & {A.pval(w['p_holm'])}{marca} \\\\\n")
        f.write("\\bottomrule\n\\end{tabular}\n")
    return r["melhor_baseline"]


# ------------------------------------------------------------------
# sensibilidade: multiclasse sem as bases quase duplicadas
# ------------------------------------------------------------------

DUPLICADAS = ["digits.csv", "letter.csv", "fashion-mnist_train.csv", "fashion-mnist_test.csv"]


def sensibilidade_duplicatas(M, macros):
    import re
    from scipy.stats import wilcoxon
    fora = [d for d in M.index if d in DUPLICADAS or re.match(r"dataset_4447[89]|dataset_4448[0-2]", d)]
    M2 = M.drop(index=fora)
    rm, _, st = A.friedman(M2)
    props = [m for m in M2.columns if eh_mrq(m)]
    refs = [m for m in M2.columns if not eh_mrq(m)]
    mb = rm[refs].idxmin()
    linhas = []
    for m in props:
        w = wilcoxon(M2[m], M2[mb])
        linhas.append((m, w.pvalue, float(np.median(M2[m] - M2[mb]))))
    ph = A.holm([x[1] for x in linhas])
    sig_melhor = sum(1 for (m, p, d), q in zip(linhas, ph) if q < C.ALFA and d < 0)
    alvo = f"{C.NOME_MODELO}-EMQ (GBR)"
    q_alvo = [q for (m, _, _), q in zip(linhas, ph) if m == alvo][0]
    macros.update({"McDedupN": str(len(M2)), "McDedupFora": str(len(fora)),
                   "McDedupMelhorProp": rm[props].idxmin(), "McDedupMelhorPropRank": A.num(rm[props].min(), 2),
                   "McDedupMelhorBase": mb, "McDedupMelhorBaseRank": A.num(rm[mb], 2),
                   "McDedupNSigMelhor": str(sig_melhor), "McDedupGbrPHolm": A.pval(q_alvo),
                   "McDedupCD": A.num(st["CD"], 2)})


def escrever_discussao(macros):
    """Primeiro parágrafo da discussão, gerado a partir dos testes dos dois cenários."""
    def cen(nome):
        r = json.load(open(os.path.join(C.DADOS, f"resumo_{nome}.json")))
        sig = [w["metodo"] for w in r["wilcoxon_vs_melhor_baseline"]
               if w["p_holm"] < C.ALFA and w["vitorias"] > w["derrotas"]]
        rm = r["rank_medio"]
        nemenyi_sep = abs(rm[r["melhor_proposto"]] - rm[r["melhor_baseline"]]) >= r["CD"]
        return sig, r["melhor_baseline"], nemenyi_sep
    sb, rb, nb = cen("binario")
    sm, rmc, nm = cen("multiclasse")
    N = C.NOME_MODELO
    f = []
    f.append(f"No binário, com a calibração corrigida, " + (
        f"nenhuma configuração do {N} teve AE significativamente menor que o do {rb}, e o modelo empata "
        f"com a melhor referência." if not sb else
        f"{len(sb)} configurações do {N} tiveram AE significativamente menor que o do {rb}."))
    dedup_sig = int(macros.get("McDedupNSigMelhor", "0"))
    if sm:
        f.append(f"No multiclasse, {len(sm)} configurações ({' e '.join(sm)}) tiveram AE significativamente "
                 f"menor que o do {rmc} pelo teste de Wilcoxon" +
                 ("" if nm else ", mas o teste de Nemenyi não separa a melhor delas da melhor referência") +
                 ("" if dedup_sig else
                  f"; sem as {macros['McDedupFora']} bases quase duplicadas, a diferença deixa de ser "
                  f"significativa ($p$ ajustado de {macros['McDedupGbrPHolm']})") + ".")
    else:
        f.append(f"No multiclasse, nenhuma configuração foi significativamente melhor que o {rmc}.")
    if not sb and sm and not dedup_sig:
        f.append("A hipótese não se confirma no binário e tem apoio apenas parcial no multiclasse, "
                 "que depende de bases derivadas de uma mesma fonte.")
    elif not sb and sm:
        f.append("A hipótese se sustenta, portanto, no cenário multiclasse e não no binário.")
    elif not sb and not sm:
        f.append("A hipótese não se confirma em nenhum dos dois cenários.")
    elif sb and sm:
        f.append("A hipótese se sustenta nos dois cenários.")
    else:
        f.append("A hipótese se sustenta no binário e não no multiclasse.")
    f.append("Como a melhor configuração de cada cenário foi escolhida nos mesmos lotes de teste, essas "
             "conclusões devem ser confirmadas com uma configuração fixada antes da análise. As "
             "configurações com a estimativa do EM e o regressor GBR foram as melhores, o que é coerente "
             "com o bom desempenho do EM sob mudança na probabilidade a priori "
             "\\cite{tasche2017,alexandari2020}: o regressor parte de uma estimativa competitiva e aprende "
             "a corrigi-la, como a QuaNet faz com estimativas de métodos de contagem \\cite{esuli2018}.")
    with open(os.path.join(C.TABELAS, "discussao.tex"), "w") as fh:
        fh.write("% gerado por scripts/figuras_extra.py — não editar à mão\n")
        fh.write(" ".join(f) + "\n")


def main():
    macros = {}
    Ms, Rs = {}, {}
    for nome in ("binario", "multiclasse"):
        Ms[nome], Rs[nome] = dados(nome)
    info = pd.read_csv(os.path.join(C.DADOS, "info_multiclasse.csv")).set_index("dataset")["n_classes"]
    figura_por_classes(Rs["multiclasse"], info, macros)
    figura_boxplots(Rs)
    figura_dificuldade(Ms, macros)
    sensibilidade_duplicatas(Ms["multiclasse"], macros)
    for nome in ("binario", "multiclasse"):
        tabela_por_base(nome, Ms[nome], Rs[nome])
        macros[("Bin" if nome == "binario" else "Mc") + "WilcoxonRef"] = tabela_wilcoxon(nome)
    escrever_discussao(macros)
    with open(os.path.join(C.TABELAS, "numeros_extra.tex"), "w") as f:
        f.write("% gerado por scripts/figuras_extra.py — não editar à mão\n")
        for k, v in macros.items():
            f.write(f"\\newcommand{{\\{k}}}{{{v}}}\n")
    print(macros)


if __name__ == "__main__":
    main()
