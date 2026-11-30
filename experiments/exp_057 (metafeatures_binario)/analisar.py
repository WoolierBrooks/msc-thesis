"""Análise do exp_057 (parte principal) pareada com o exp_056 e o exp_055.

Para cada configuração: AE médio por dataset (média dos batches de cada repetição e das
repetições disponíveis nos três experimentos), razão para o AE do MRQ-EM1 (GBR) do exp_056 e
para o do EMQ, vitórias e derrotas por dataset contra o MRQ-EM1 (GBR) e teste de Wilcoxon com
correção de Holm sobre todas as configurações do exp_057. Também o tempo de extração por batch
de cada grupo de metacaracterísticas e o de ajuste de cada configuração.

Saída: relatorio_principal.md (e a tabela em agg/comparacao_principal.csv).
Uso: python agregar.py principal && python analisar.py
"""
import os

import numpy as np
import pandas as pd
from scipy.stats import friedmanchisquare, rankdata, wilcoxon

import grupos as G

HERE = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(HERE))
DADOS_QUALI = os.path.join(RAIZ, "quali", "dados")
AGG = os.path.join(HERE, "agg")
ALVO = "056:EM1|GBR"
TOL = 1e-6        # as predições do exp_057 são guardadas em float32 (erro de até 3e-8)
VAR056 = {"momentos": "4MF", "sens": "SEN", "emq1": "EM1"}
REG056 = {"nosyn_rf": "RF", "nosyn_et": "ET", "nosyn_gbr": "GBR"}
REFS = {"CC": "CC", "PCC": "PCC", "ACC": "ACC", "PACC": "PACC", "EMQ": "EMQ",
        "EMQ_BCTS": "EMQ-BCTS", "DyS": "DyS", "KDEyML": "KDEy-ML"}


def ler_057():
    d = pd.read_csv(os.path.join(AGG, "principal.csv"))
    d = d[~d.config.str.startswith("ref|")]            # referências do piloto: conferência
    d["ae"] = d.soma / d.n_lotes
    return d[["dataset", "rep", "config", "ae"]]


def ler_quali(arquivo, rotulo, so_refs=False):
    d = pd.read_csv(os.path.join(DADOS_QUALI, arquivo))
    if so_refs:                                          # o exp_055 também tem o MRQ com vazamento
        d = d[d.variante == "-"]
    d["ae"] = d["sum"] / d["count"]
    d["config"] = [rotulo(m, v) for m, v in zip(d.modelo, d.variante)]
    d = d.rename(columns={"repetition": "rep"})
    return d[["dataset", "rep", "config", "ae"]]


def holm(p):
    p = np.asarray(p, dtype=float)
    ordem = np.argsort(p)
    ajust = np.empty_like(p)
    acum = 0.0
    for i, j in enumerate(ordem):
        acum = max(acum, min(1.0, (len(p) - i) * p[j]))
        ajust[j] = acum
    return ajust


def main():
    d57 = ler_057()
    d56 = ler_quali("agg_binario_mrq056.csv", lambda m, v: f"056:{VAR056[v]}|{REG056[m]}")
    d55 = ler_quali("agg_binario.csv", lambda m, v: REFS[m], so_refs=True)
    pares = set(zip(d57.dataset, d57.rep))
    todos = pd.concat([d57, d56, d55])
    todos = todos[[(a, b) in pares for a, b in zip(todos.dataset, todos.rep)]]
    reps = sorted(d57.rep.unique())
    M = todos.groupby(["dataset", "config"]).ae.mean().unstack()
    M = M.dropna(axis=1)                                # só configurações completas
    nds = len(M)
    alvo = M[ALVO]
    cfg57 = [c for c in M.columns if "|" in c and not c.startswith("056:")]
    linhas, ps = [], []
    for c in M.columns:
        conj, reg = (c.split("|") + [""])[:2]
        lin = {"config": c, "conjunto": conj, "regressor": reg,
               "familia": G.familia(conj) if conj in G.CONJUNTOS else ("exp_056" if c.startswith("056:") else "referencia"),
               "ae": M[c].mean(), "mediana_ae": M[c].median(),
               "razao_alvo": (M[c] / alvo).mean(), "razao_emq": (M[c] / M["EMQ"]).mean(),
               "vit": int((M[c] < alvo - TOL).sum()), "der": int((M[c] > alvo + TOL).sum())}
        if c in cfg57:
            try:
                lin["p"] = wilcoxon(M[c], alvo).pvalue
            except ValueError:
                lin["p"] = 1.0
            ps.append(c)
        linhas.append(lin)
    T = pd.DataFrame(linhas).set_index("config")
    T.loc[ps, "p_holm"] = holm(T.loc[ps, "p"].values)
    R = M.rank(axis=1)                                   # rank 1 = menor AE, entre todos
    T["rank"] = R.mean()
    T = T.sort_values("ae")
    os.makedirs(AGG, exist_ok=True)
    T.to_csv(os.path.join(AGG, "comparacao_principal.csv"))

    # custo: tempo de extração por batch (teste) e de ajuste
    tg = pd.read_csv(os.path.join(AGG, "principal_tempos_grupos.csv"))
    tg = tg[~tg.grupo.str.startswith("_")]
    tg["ms_lote_te"] = 1000 * tg.te_s / tg.n_te
    tg["s_treino"] = tg.cal_s
    custo_g = tg.groupby("grupo")[["ms_lote_te", "s_treino"]].median()
    tc = pd.read_csv(os.path.join(AGG, "principal_tempos_configs.csv")).dropna(subset=["fit_s"])
    custo_c = tc.groupby("config")[["fit_s", "pred_s", "dim"]].median()

    fmt = lambda x: f"{x:.4f}"
    out = [f"# exp_057, parte principal: {nds} datasets, repetições {reps[0]} a {reps[-1]} "
           f"({len(reps)}), pareadas com exp_056 e exp_055\n",
           f"Alvo da comparação: {ALVO} (MRQ-EM1 (GBR) do exp_056). Wilcoxon contra o alvo, "
           f"Holm sobre as {len(ps)} configurações do exp_057. Rank entre as {M.shape[1]} "
           f"configurações e referências (1 = menor AE).\n"]
    try:
        out.append(f"Friedman entre todas: p = {friedmanchisquare(*[M[c] for c in M.columns]).pvalue:.2e}\n")
    except Exception:
        pass

    def tabela(titulo, idx):
        out.append(f"\n## {titulo}\n")
        out.append("| config | família | AE médio | razão p/ alvo | razão p/ EMQ | rank | vit × der (alvo) | p Holm |")
        out.append("|---|---|---|---|---|---|---|---|")
        for c in idx:
            if c not in T.index:
                continue
            r = T.loc[c]
            ph = "" if pd.isna(r.get("p_holm")) else f"{r.p_holm:.3g}"
            out.append(f"| {c} | {r.familia} | {fmt(r.ae)} | {r.razao_alvo:.3f} | {r.razao_emq:.3f} | "
                       f"{r['rank']:.1f} | {r.vit} × {r.der} | {ph} |")

    tabela("As 25 melhores (todas as famílias)", T.index[:25])
    tabela("Pergunta da banca: atributos sem classificador e escores sem resumo",
           [f"{c}|{r}" for c in ("xmed", "x4m", "xmfe", "xmed_em", "ord") for r in ("LIN", "RF", "ET", "GBR")]
           + [ALVO, "EMQ", "PCC", "PACC"])
    for nome, conjs in (("Escada descritiva", ("med", "med_var", "4m", "4m_qua", "4m_qua_his", "desc", "pym", "desc_pym", "ord")),
                        ("Escada de quantificação", ("cc", "acc", "pacc", "em", "dys", "cla", "sen", "senc", "em2", "lik")),
                        ("Combinações", ("4m_em", "desc_em", "desc_cla", "quant", "tudo"))):
        out.append(f"\n## {nome}: AE médio por regressor (razão para o alvo entre parênteses)\n")
        out.append("| conjunto | LIN | RF | ET | GBR |")
        out.append("|---|---|---|---|---|")
        for cj in conjs:
            cel = []
            for rg in ("LIN", "RF", "ET", "GBR"):
                c = f"{cj}|{rg}"
                cel.append(f"{fmt(T.loc[c].ae)} ({T.loc[c].razao_alvo:.3f})" if c in T.index else "")
            out.append(f"| {cj} | " + " | ".join(cel) + " |")
    out.append("\n## Referências e exp_056\n")
    out.append("| método | AE médio | razão p/ alvo | rank |")
    out.append("|---|---|---|---|")
    for c in T.index:
        if T.loc[c].familia in ("referencia", "exp_056"):
            out.append(f"| {c} | {fmt(T.loc[c].ae)} | {T.loc[c].razao_alvo:.3f} | {T.loc[c]['rank']:.1f} |")
    out.append("\n## Custo: extração por grupo (mediana entre tarefas)\n")
    out.append("| grupo | ms por batch (teste) | s para os batches de treinamento |")
    out.append("|---|---|---|")
    for g, r in custo_g.sort_values("ms_lote_te").iterrows():
        out.append(f"| {g} | {r.ms_lote_te:.3f} | {r.s_treino:.2f} |")
    out.append("\n## Custo: ajuste do regressor (mediana entre tarefas, s), 10 mais lentos\n")
    out.append("| config | dim (mediana) | ajuste | predição |")
    out.append("|---|---|---|---|")
    for c, r in custo_c.sort_values("fit_s", ascending=False).head(10).iterrows():
        out.append(f"| {c} | {r.dim:.0f} | {r.fit_s:.2f} | {r.pred_s:.3f} |")
    with open(os.path.join(HERE, "relatorio_principal.md"), "w") as f:
        f.write("\n".join(out) + "\n")
    print("\n".join(out[:40]))


if __name__ == "__main__":
    main()
