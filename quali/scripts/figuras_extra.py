"""Figuras e tabelas complementares (texto principal e apêndices).

Comparação principal: a configuração escolhida (config "Principal" em numeros.tex) contra
as referências. Ablação: as nove configurações do modelo entre si.

  figuras/rank_por_classes_todos.pdf  rank médio por número mínimo de classes: (a) ablação; (b) principal
  figuras/boxplot_ranks.pdf           ranks por dataset, comparação principal
  figuras/boxplot_ablacao.pdf         ranks por dataset entre as nove configurações
  figuras/dificuldade.pdf             razão de AE MRQ/EMQ em função do AE do PCC no dataset
  tabelas/porbase_<cenario>.tex       AE médio por dataset e método (apêndice)
  tabelas/wilcoxon_<cenario>.tex      cada configuração contra a melhor referência (apêndice)
  tabelas/wilcoxon_principal_<c>.tex  configuração principal contra cada referência (apêndice)
  tabelas/discussao.tex               primeiro parágrafo da discussão (gerado)
  tabelas/numeros_extra.tex           macros citadas no texto

Uso: python figuras_extra.py   (depois de agregar.py e analise.py)
"""
import json
import os
import re

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker
import numpy as np
import pandas as pd
from scipy.stats import spearmanr, wilcoxon

import analise as A
import config as C

AZUL = A.AZUL
AZUIS = {"RF": "#6b8cc7", "ET": "#1f3b73", "GBR": "#2e7d6e"}
virgula = matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:g}".replace(".", ","))
DUPLICADAS = ["digits.csv", "letter.csv", "fashion-mnist_train.csv", "fashion-mnist_test.csv"]


def eh_mrq(m):
    return m.startswith(C.NOME_MODELO + "-")


def resumo(nome):
    return json.load(open(os.path.join(C.DADOS, f"resumo_{nome}.json")))


def dados(nome):
    tab, _ = A.carregar(nome)
    Mfull = A.por_dataset(tab)
    r = resumo(nome)
    refs = [m for m in Mfull.columns if not eh_mrq(m)]
    Mp = Mfull[refs + [r["principal"], r["pior"]]]            # comparação principal (melhor e pior configuração)
    Mp9 = Mfull[refs + [r["principal"]]]                      # só a configuração principal (análises de apoio)
    Ma = Mfull[[m for m in Mfull.columns if eh_mrq(m)]]        # ablação
    return Mfull, Mp, Mp9, Ma, r

# ------------------------------------------------------------------
# rank médio por número mínimo de classes
# ------------------------------------------------------------------


def curvas(R, info, cols):
    ks = sorted(info.unique())
    T = pd.DataFrame({k: R.loc[info[info >= k].index, cols].mean() for k in ks}).T
    n = pd.Series({k: int((info >= k).sum()) for k in ks})
    return T, n


def eixo_classes(ax, ks, n, rotulo_y=True, inverter=True):
    x = np.arange(len(ks))
    ax.set_xticks(x)
    ax.set_xticklabels([f"$\\geq${k}" for k in ks], fontsize=8.5)
    ax.set_xlabel("Número mínimo de classes $k$ dos datasets considerados")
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
    top.set_xlabel("Número de datasets", fontsize=8.5)
    return x


def junta(nomes, art="o"):
    itens = [f"{art} {m}".strip() for m in nomes]
    return itens[0] if len(itens) == 1 else ", ".join(itens[:-1]) + " e " + itens[-1]


def duplicadas(indice):
    """Datasets quase duplicados do multiclasse (versões de digits, letter, fashion-mnist e Amazon)."""
    return [d for d in indice if d in DUPLICADAS or re.match(r"dataset_4447[89]|dataset_4448[0-2]", d)]


def coef(x):
    """Coeficiente em modo matemático, para o sinal de menos sair como menos e não como hífen."""
    return f"\\ensuremath{{{A.num(x, 2)}}}"


def frase_spearman(rho, p):
    return f"{coef(rho)} ($p={A.pval(p)}$)"


def figura_por_classes(Mp, Ma, principal, ref, info, macros):
    """Número de classes (apêndice): curvas acumuladas de rank e testes de associação.

    No texto principal fica só a correlação de Spearman entre o número de classes e a razão de AE do
    principal para a melhor referência; as curvas por k mínimo ficam no apêndice, com a nota sobre a
    troca de composição do conjunto entre pontos vizinhos."""
    info = info.reindex(Mp.index)
    Rp, Ra = Mp.rank(axis=1), Ma.rank(axis=1)
    refs = [m for m in Mp.columns if m != principal]
    Ta, n = curvas(Ra, info, list(Ma.columns))
    Tb, _ = curvas(Rp, info, list(Mp.columns))
    ks = list(Tb.index)
    kmin, kmax = ks[0], ks[-1]
    x = np.arange(len(ks))
    # --- teste de associação (texto principal)
    razao = Mp[principal] / Mp[ref]
    dup = duplicadas(Mp.index)
    a, b = spearmanr(info, razao), spearmanr(info.drop(dup), razao.drop(dup))
    sa, sb = a.pvalue < C.ALFA, b.pvalue < C.ALFA
    base = (f"A correlação de Spearman entre o número de classes do \\dataset{{}} e a razão entre o AE do "
            f"{principal} e o do {ref} é {frase_spearman(a.statistic, a.pvalue)}, e "
            f"{frase_spearman(b.statistic, b.pvalue)} sem os \\datasets{{}} quase duplicados")
    if not sa and not sb:
        macros["McFraseClassesNulo"] = base + ", de modo que o número de classes não explica o desempenho relativo do modelo"
    elif sa and sb and np.sign(a.statistic) == np.sign(b.statistic):
        macros["McFraseClassesNulo"] = base + (f"; a vantagem do {principal} sobre o {ref} "
                                               f"{'diminui' if a.statistic > 0 else 'aumenta'} com o número de classes")
    else:
        macros["McFraseClassesNulo"] = base + "; a associação depende da presença dos \\datasets{} quase duplicados"
    # --- curvas por regressor na ablação (apêndice)
    for suf in C.REGRESSORES.values():
        cols = [c for c in Ma.columns if c.endswith(f"({suf})")]
        macros[f"McAblFam{suf.capitalize()}Kmin"] = A.num(Ta.loc[kmin, cols].mean(), 2)
        macros[f"McAblFam{suf.capitalize()}Kmax"] = A.num(Ta.loc[kmax, cols].mean(), 2)
    macros["McKmax"] = str(kmax)
    # --- nota de composição: as duas maiores melhoras das configurações com ET entre pontos vizinhos
    et_cols = [c for c in Ma.columns if c.endswith("(ET)")]
    fam = Ta[et_cols].mean(axis=1)
    quedas = np.diff(fam.values)
    idx = sorted(int(i) for i in np.argsort(quedas)[:2] if quedas[i] < 0)
    et = f"{C.NOME_MODELO}-{C.VAR_EM} (ET)"
    rk_et = pd.concat([Mp[refs], Ma[[et]]], axis=1).rank(axis=1)[et]
    ordinal = ["primeira", "segunda", "terceira", "quarta", "quinta", "sexta", "sétima", "oitava", "nona"]
    pos = lambda v: ordinal[int(v) - 1] if float(v).is_integer() else f"{A.num(v, 1)}ª"
    trechos = []
    for i in idx:
        k_i, k_j = ks[i], ks[i + 1]
        saem = list(info[(info >= k_i) & (info < k_j)].index)
        nomes = []
        for d in saem:
            nb = re.sub(r"-(test|train)$", "", C.nome_base(d).split(" ")[0])
            if nb not in nomes:
                nomes.append(nb)
        trechos.append(
            f"de $k\\ge{k_i}$ para $k\\ge{k_j}$ saem os {len(saem)} \\datasets{{}} com {k_i} classes "
            f"({junta(nomes, '')}), nos quais o rank médio dessas configurações na ablação é "
            f"{A.num(Ra.loc[saem, et_cols].mean(axis=1).mean(), 2)} e o {et} fica entre a {pos(rk_et[saem].min())} "
            f"e a {pos(rk_et[saem].max())} posição contra as referências")
    rho_et = spearmanr(info, Ma[et] / Mp[ref])
    nota = ("As curvas são acumuladas: cada ponto à direita exclui \\datasets{}, e a diferença entre pontos "
            "vizinhos reflete também a troca de composição do conjunto. As maiores melhoras das configurações com "
            "ET em (a) vêm dessa troca: " + "; ".join(trechos) + ". A correlação de Spearman entre o número de "
            f"classes e a razão entre o AE do {et} e o do {ref} é {frase_spearman(rho_et.statistic, rho_et.pvalue)}.")
    # referências que passam o principal em (b), nos valores de k em que isso acontece
    vencem = {m: [k for k in ks if Tb.loc[k, m] < Tb.loc[k, principal]] for m in refs}
    vencem = {m: v for m, v in vencem.items() if v}
    if vencem:
        fmt = lambda v: " e ".join(f"$k\\ge{k}$" for k in v)
        k0 = min(min(v) for v in vencem.values())
        n_k0 = int((info >= k0).sum())
        n_am = sum("amazon" in d for d in info[info >= k0].index)
        itens = [f"o {m}, em {fmt(v)}" for m, v in sorted(vencem.items(), key=lambda z: min(z[1]))]
        nota += (f" Em (b), têm rank médio menor que o do {principal} " +
                 (itens[0] if len(itens) == 1 else ", ".join(itens[:-1]) + ", e " + itens[-1]) +
                 f"; com $k\\ge{k0}$ restam {n_k0} \\datasets{{}}" +
                 (f", {n_am} deles derivados das avaliações da Amazon." if n_am else "."))
    macros["McNotaComposicao"] = nota
    # --- figura (apêndice): (a) ablação; (b) comparação principal com todas as referências
    fig, axs = plt.subplots(1, 2, figsize=(9.5, 4.6))
    est = {C.VAR_MOM: ":", C.VAR_SEN: "--", C.VAR_EM: "-"}
    for c in Ma.columns:
        v = c.split("-")[1].split(" ")[0]
        suf = c.split("(")[1].rstrip(")")
        axs[0].plot(x, Ta[c], ls=est[v], marker="o", ms=2.5, lw=1.2, color=AZUIS[suf], label=c)
    for j, c in enumerate(Mp.columns):
        prop = c == principal
        axs[1].plot(x, Tb[c], marker="os^Dv<>p"[j % 8], ms=3, lw=1.8 if prop else 1.0,
                    color=AZUL if prop else A.CORES.get(c, "0.4"), label=c)
    for ax in axs:
        eixo_classes(ax, ks, n, rotulo_y=True)
        ax.legend(fontsize=6.5, frameon=False, ncol=3, loc="upper center", bbox_to_anchor=(0.5, -0.2))
    axs[0].set_title(f"(a) Ablação: as nove configurações do {C.NOME_MODELO}", fontsize=9, pad=24)
    axs[1].set_title(f"(b) {principal} e referências", fontsize=9, pad=24)
    fig.tight_layout()
    fig.savefig(os.path.join(C.FIGURAS, "rank_por_classes_todos.pdf"))
    plt.close(fig)

# ------------------------------------------------------------------
# boxplots dos ranks por dataset
# ------------------------------------------------------------------


def boxplots(Ms, arq, destaque=()):
    fig, axs = plt.subplots(1, 2, figsize=(6.3, 3.15 if destaque else 2.85))
    for ax, (nome, M) in zip(axs, Ms.items()):
        R = M.rank(axis=1)
        # ordem pelo rank médio (a estatística da Tabela 1 e do diagrama CD); a mediana desempata
        ordem = R.agg(["mean", "median"]).T.sort_values(["mean", "median"]).index
        bp = ax.boxplot([R[m].values for m in ordem][::-1], vert=False, widths=0.6, patch_artist=True,
                        medianprops=dict(color="k", lw=1), flierprops=dict(ms=2, mec="0.4"),
                        whiskerprops=dict(lw=0.7), capprops=dict(lw=0.7), boxprops=dict(lw=0.7),
                        showmeans=True, meanprops=dict(marker="D", ms=3.2, mfc="#c0392b", mec="#c0392b"))
        for patch, m in zip(bp["boxes"], list(ordem)[::-1]):
            d = m in destaque
            patch.set_facecolor("#c9d5ea" if d else "white")
            patch.set_edgecolor(AZUL if d else "0.3")
        ax.set_yticks(range(1, len(ordem) + 1))
        ax.set_yticklabels(list(ordem)[::-1], fontsize=7.5)
        ax.set_xlabel("Rank no dataset (1 = melhor)")
        ax.set_title(f"({'a' if nome == 'binario' else 'b'}) {C.CENARIOS[nome]['titulo'].capitalize()}",
                     fontsize=9)
        ax.grid(axis="x", alpha=0.3, lw=0.4)
    fig.tight_layout()
    fig.savefig(os.path.join(C.FIGURAS, arq))
    plt.close(fig)

# ------------------------------------------------------------------
# dificuldade do dataset (ablação: RF, ET e GBR com a estimativa do EM)
# ------------------------------------------------------------------


def frase_mediana(M, principal, ref, P, macros):
    """Explica quando mediana e média dos ranks ordenam o principal e a melhor referência de modo diferente."""
    R = M.rank(axis=1)
    rp, rr = R[principal], R[ref]
    macros[f"{P}FraseMediana"] = ""
    if not (rp.mean() < rr.mean() and rp.median() > rr.median()):
        return
    ordinal = ["primeira", "segunda", "terceira", "quarta", "quinta", "sexta", "sétima", "oitava", "nona"]
    pos = lambda v: ordinal[int(v) - 1] if float(v).is_integer() else f"{A.num(v, 1)}ª"
    k = M.shape[1]
    corte = k - 3                                  # as quatro últimas posições
    macros[f"{P}FraseMediana"] = (
        f"O {ref} foi o primeiro colocado em {int((rr == 1).sum())} \\datasets{{}}, e o {principal}, em "
        f"{int((rp == 1).sum())}; em compensação, a pior posição do {principal} foi a {pos(rp.max())}, e o {ref} "
        f"ficou entre as quatro últimas em {int((rr >= corte).sum())}. Por isso, o {ref} tem a menor mediana de "
        f"rank, e o {principal}, o menor rank médio.")


def figura_dificuldade(Mfulls, macros):
    fig, axs = plt.subplots(1, 2, figsize=(6.3, 2.8), sharey=True)
    for ax, (nome, M) in zip(axs, Mfulls.items()):
        dific = M["PCC"]
        for suf, mk in (("RF", "^"), ("ET", "o"), ("GBR", "s")):
            col = f"{C.NOME_MODELO}-{C.VAR_EM} ({suf})"
            razao = M[col] / M["EMQ"]
            ax.scatter(dific, razao, s=12, marker=mk, color=AZUIS[suf], label=col, alpha=0.85, edgecolors="none")
            rho = spearmanr(dific, razao)
            chave = f"{'Bin' if nome == 'binario' else 'Mc'}RhoDif{suf.capitalize()}"
            macros[chave], macros[chave + "P"] = coef(rho.statistic), A.pval(rho.pvalue)
        ax.axhline(1, color="0.3", lw=0.8, ls="--")
        ax.set_xscale("log")
        ax.set_yscale("log")
        ax.set_xlabel("AE médio do PCC no dataset")
        ax.set_title(f"({'a' if nome == 'binario' else 'b'}) {C.CENARIOS[nome]['titulo'].capitalize()}", fontsize=9)
        ax.grid(alpha=0.3, lw=0.4, which="both")
        ax.xaxis.set_major_formatter(virgula)
        ax.yaxis.set_major_formatter(virgula)
        ax.yaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
    axs[0].set_ylabel(f"AE do {C.NOME_MODELO} / AE do EMQ")
    axs[1].legend(fontsize=7, frameon=False, loc="upper right")
    fig.tight_layout()
    fig.savefig(os.path.join(C.FIGURAS, "dificuldade.pdf"))
    plt.close(fig)
    M = Mfulls["multiclasse"]
    r_et = (M[f"{C.NOME_MODELO}-{C.VAR_EM} (ET)"] / M["EMQ"]).sort_values(ascending=False)
    nomes = []
    for d in r_et.index[:4]:
        nb = C.nome_base(d).split(" ")[0]
        if nb not in nomes:
            nomes.append(nb)
    macros.update({"McPiorEtBases": " e ".join(nomes[:2]), "McPiorEtRazao": A.num(r_et.iloc[0], 1),
                   "McPiorEtAEEMQ": A.num(M.loc[r_et.index[0], "EMQ"], 4)})

# ------------------------------------------------------------------
# sensibilidade: multiclasse sem os datasets quase duplicados
# ------------------------------------------------------------------


def sensibilidade_duplicatas(Mp, principal, macros):
    fora = duplicadas(Mp.index)
    M2 = Mp.drop(index=fora)
    rm, _, st = A.friedman(M2)
    refs = [m for m in M2.columns if m != principal]
    mb = rm[refs].idxmin()
    W = A.wilcoxon_holm(M2, principal, refs).set_index("referencia")
    macros.update({"McDedupN": str(len(M2)), "McDedupFora": str(len(fora)),
                   "McDedupPrincipalRank": A.num(rm[principal], 2),
                   "McDedupMelhorBase": mb, "McDedupMelhorBaseRank": A.num(rm[mb], 2),
                   "McDedupPHolm": A.pval(W.loc[mb, "p_holm"]),
                   "McDedupSig": "sim" if (W.loc[mb, "p_holm"] < C.ALFA and W.loc[mb, "mediana"] < 0) else "nao",
                   "McDedupCD": A.num(st["CD"], 2)})
    ph, med = W.loc[mb, "p_holm"], W.loc[mb, "mediana"]
    macros["McDedupFraseWilcoxon"] = (
        (f"o {principal} teve AE significativamente {'menor' if med < 0 else 'maior'} que o do {mb} pelo teste "
         f"de Wilcoxon" if ph < C.ALFA else
         f"o teste de Wilcoxon não indica diferença significativa entre o {principal} e o {mb}")
        + f" ($p$ ajustado = {A.pval(ph)})")

# ------------------------------------------------------------------
# tabelas dos apêndices
# ------------------------------------------------------------------


def ordem_metodos(cols):
    base = [b for b in ["CC", "PCC", "ACC", "PACC", "EMQ", "EMQ-BCTS", "DyS", "KDEy-ML", "FM", "PWK"] if b in cols]
    props = [f"{C.NOME_MODELO}-{v} ({r})" for v in C.VARIANTES.values() for r in C.REGRESSORES.values()]
    return base + [p for p in props if p in cols]


def tabela_por_base(nome, M):
    cols = ordem_metodos(list(M.columns))
    linhas = M.copy()
    linhas.index = [C.nome_base(d) for d in linhas.index]
    linhas = linhas.sort_index(key=lambda s: s.str.lower())
    with open(os.path.join(C.TABELAS, f"porbase_{nome}.tex"), "w") as f:
        f.write("% gerado por scripts/figuras_extra.py — não editar à mão\n")
        f.write("\\begin{tabular}{l" + "r" * len(cols) + "}\n\\toprule\n")
        f.write("\\textit{Dataset} & " + " & ".join(f"\\rotatebox{{90}}{{{c}}}" for c in cols) + " \\\\\n\\midrule\n")
        for ds, row in linhas.iterrows():
            melhor = row[cols].min()
            cel = [(f"\\cellcolor{{gray!30}}" if v == melhor else "") + A.num(100 * v, 2) for v in row[cols]]
            f.write(f"{ds} & " + " & ".join(cel) + " \\\\\n")
        f.write("\\midrule\n")
        f.write("AE médio & " + " & ".join(A.num(100 * M[c].mean(), 2) for c in cols) + " \\\\\n")
        f.write("\\bottomrule\n\\end{tabular}\n")


def tabela_wilcoxon(nome, Ma, Mfull, ref):
    linhas = []
    for m in Ma.columns:
        dif = Mfull[m] - Mfull[ref]
        w = wilcoxon(Mfull[m], Mfull[ref])
        linhas.append(dict(m=m, v=int((dif < 0).sum()), d=int((dif > 0).sum()), p=float(w.pvalue)))
    W = pd.DataFrame(linhas)
    W["ph"] = A.holm(W["p"])
    rA = Ma.rank(axis=1).mean()
    W = W.assign(r=W.m.map(rA)).sort_values("r")
    with open(os.path.join(C.TABELAS, f"wilcoxon_{nome}.tex"), "w") as f:
        f.write("% gerado por scripts/figuras_extra.py — não editar à mão\n")
        f.write("\\begin{tabular}{lccccc}\n\\toprule\n")
        f.write("Configuração & Rank na ablação & Vitórias & Derrotas & $p$ & $p$ (Holm) \\\\\n\\midrule\n")
        for _, w in W.iterrows():
            f.write(f"{w.m} & {A.num(w.r, 2)} & {w.v} & {w.d} & {A.pval(w.p)} & {A.pval(w.ph)}"
                    f"{'*' if w.ph < C.ALFA else ''} \\\\\n")
        f.write("\\bottomrule\n\\end{tabular}\n")


def tabela_wilcoxon_principal(nome, r):
    W = pd.DataFrame(r["wilcoxon_principal"]).sort_values("p")
    with open(os.path.join(C.TABELAS, f"wilcoxon_principal_{nome}.tex"), "w") as f:
        f.write("% gerado por scripts/figuras_extra.py — não editar à mão\n")
        f.write("\\begin{tabular}{lcccc}\n\\toprule\n")
        f.write("Referência & Vitórias & Derrotas & $p$ & $p$ (Holm) \\\\\n\\midrule\n")
        for _, w in W.iterrows():
            f.write(f"{w.referencia} & {w.vitorias} & {w.derrotas} & {A.pval(w.p)} & {A.pval(w.p_holm)}"
                    f"{'*' if w.p_holm < C.ALFA else ''} \\\\\n")
        f.write("\\bottomrule\n\\end{tabular}\n")

# ------------------------------------------------------------------
# discussão (primeiro parágrafo, gerado pelos testes)
# ------------------------------------------------------------------


def escrever_discussao(macros):
    """Discussão (4.5): interpretação. Conclusão parcial (Seção 5): confronto da hipótese com os testes."""
    def cen(nome):
        r = resumo(nome)
        W = pd.DataFrame(r["wilcoxon_principal"]).set_index("referencia")
        w = W.loc[r["melhor_baseline"]]
        sig = bool(w.p_holm < C.ALFA and w.mediana < 0)
        rm = r["rank_medio"]
        nem = abs(rm[r["principal"]] - rm[r["melhor_baseline"]]) >= r["CD"]
        longe = (rm[r["pior"]] - rm[r["principal"]]) >= r["CD"]
        return sig, r["melhor_baseline"], nem, r["principal"], r["pior"], longe
    sb, rb, nb, p, pior, lb = cen("binario")
    sm, rmc, nm, _, _, lm = cen("multiclasse")
    dd = macros.get("McDedupSig") == "sim"
    # --- conclusão parcial (Seção 5)
    c = [("No binário, o {p} teve AE significativamente menor que o do {rb}, a melhor referência" if sb else
          "No binário, o {p} não teve AE significativamente diferente do da melhor referência, o {rb}").format(p=p, rb=rb)]
    if sm:
        c.append(f"no multiclasse, teve AE significativamente menor que o do {rmc} pelo teste de Wilcoxon" +
                 ("" if nm else ", embora o teste de Nemenyi não separe os dois") +
                 (f", e o resultado se manteve sem os {macros['McDedupFora']} \\datasets{{}} quase duplicados" if dd else
                  f", mas o resultado não se manteve sem os {macros['McDedupFora']} \\datasets{{}} quase duplicados"))
    else:
        c.append(f"no multiclasse, também não teve AE significativamente diferente do do {rmc}")
    frase = c[0] + "; " + c[1] + "."
    if not sb and sm and dd:
        frase += " Os resultados sustentam a hipótese, portanto, no cenário multiclasse, mas não no binário."
    elif not sb and sm:
        frase += (" Os resultados não sustentam a hipótese no binário e a sustentam só em parte no multiclasse, em "
                  "que dependem de \\datasets{} derivados de uma mesma fonte.")
    elif not sb and not sm:
        frase += " Os resultados não sustentam a hipótese em nenhum dos dois cenários."
    elif sb and sm:
        frase += " Os resultados sustentam a hipótese nos dois cenários."
    else:
        frase += " Os resultados sustentam a hipótese no binário, mas não no multiclasse."
    frase += (f" Como a configuração {p} foi escolhida com os mesmos \\batches{{}} de teste, essas conclusões ainda "
              "precisam ser confirmadas.")
    macros["ConclusaoParcial"] = frase
    # --- discussão (4.5)
    f = ["A estimativa do EM foi a metacaracterística mais usada pelo regressor nos conjuntos que a contêm "
         "(Seção~\\ref{sec:features}), o que é coerente com o bom desempenho do EM sob mudança na probabilidade a "
         "priori \\cite{tasche2017,alexandari2020}. Nessas configurações, o \\NomeModelo{} usa a saída de um "
         "quantificador como entrada de um segundo modelo, como no \\textit{stacking} \\cite{wolpert1992} e no RQ "
         "\\cite{moreo2023}, mas acrescenta descritores da distribuição dos escores do \\batch."]
    if lb and lm:
        f.append(f"A distância entre a {p} e a {pior} supera a diferença crítica nos dois cenários (Figura~"
                 "\\ref{fig:cd}): a escolha do conjunto de metacaracterísticas e do regressor pesa no resultado, e "
                 "escolher a configuração apenas com os dados de treinamento é um dos próximos passos.")
    with open(os.path.join(C.TABELAS, "discussao.tex"), "w") as fh:
        fh.write("% gerado por scripts/figuras_extra.py — não editar à mão\n")
        fh.write(" ".join(f) + "\n")


def main():
    macros = {}
    Mf, Mp, Mp9, Ma, R = {}, {}, {}, {}, {}
    for nome in ("binario", "multiclasse"):
        Mf[nome], Mp[nome], Mp9[nome], Ma[nome], R[nome] = dados(nome)
    principal, pior = R["binario"]["principal"], R["binario"]["pior"]
    info = pd.read_csv(os.path.join(C.DADOS, "info_multiclasse.csv")).set_index("dataset")["n_classes"]
    figura_por_classes(Mp9["multiclasse"], Ma["multiclasse"], principal, R["multiclasse"]["melhor_baseline"], info,
                       macros)
    boxplots(Mp, "boxplot_ranks.pdf", (principal, pior))
    boxplots(Ma, "boxplot_ablacao.pdf")
    figura_dificuldade(Mf, macros)
    sensibilidade_duplicatas(Mp9["multiclasse"], principal, macros)
    for nome in ("binario", "multiclasse"):
        tabela_por_base(nome, Mf[nome])
        tabela_wilcoxon(nome, Ma[nome], Mf[nome], R[nome]["melhor_baseline"])
        tabela_wilcoxon_principal(nome, R[nome])
        frase_mediana(Mp[nome], principal, R[nome]["melhor_baseline"], "Bin" if nome == "binario" else "Mc", macros)
        macros[("Bin" if nome == "binario" else "Mc") + "WilcoxonRef"] = R[nome]["melhor_baseline"]
    escrever_discussao(macros)
    with open(os.path.join(C.TABELAS, "numeros_extra.tex"), "w") as f:
        f.write("% gerado por scripts/figuras_extra.py — não editar à mão\n")
        for k, v in macros.items():
            f.write(f"\\newcommand{{\\{k}}}{{{v}}}\n")
    print(macros)


if __name__ == "__main__":
    main()
