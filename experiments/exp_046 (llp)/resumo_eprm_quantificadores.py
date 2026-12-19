"""Resumo dos quantificadores aplicados sobre o classificador LLP_EPRM (grava resumo_eprm_quantificadores.md).

Fontes (lidas sem alteração):
  results_llp_vs_quantification.csv  LLP_EPRM_CC e LLP_EPRM_PCC (grupo llp) e o oráculo supervisionado
  results_llp_dys_emq.csv            LLP_EPRM_EMQ e LLP_EPRM_DyS (run_llp_dys_emq.py), pareados com o
                                     anterior: mesmos splits, bags e 1008 batches de teste

Cada linha dos CSVs já é a média do AE nos 1008 batches de teste de uma repetição. Aqui: média das
30 repetições por dataset e depois média entre os 30 datasets. As (dataset, repetição) que o
run_llp_dys_emq.py marcou como não pareadas saem de todos os métodos. Teste: Wilcoxon pareado por
dataset, Holm entre as 10 configurações (regime × tamanho da bag), alfa = 0,05.

Uso: python resumo_eprm_quantificadores.py
"""
import os

import numpy as np
import pandas as pd
from scipy.stats import wilcoxon

HERE = os.path.dirname(os.path.abspath(__file__))
METODOS = ["LLP_EPRM_CC", "LLP_EPRM_PCC", "LLP_EPRM_EMQ", "LLP_EPRM_DyS"]
ORACULO = ["CC", "PCC", "EMQ", "DyS"]


def holm(p):
    p = np.asarray(p, float)
    ajust, corrente = np.empty_like(p), 0.0
    for i, j in enumerate(np.argsort(p)):
        corrente = max(corrente, min(1.0, (len(p) - i) * p[j]))
        ajust[j] = corrente
    return ajust


def f(x):
    return f"{x:.4f}".replace(".", ",")


def main():
    base = pd.read_csv(os.path.join(HERE, "results_llp_vs_quantification.csv"))
    extra = pd.read_csv(os.path.join(HERE, "results_llp_dys_emq.csv"))
    fora = set(map(tuple, extra.loc[~extra["pareado"], ["dataset", "repeticao"]].drop_duplicates().values))
    d = pd.concat([base, extra.drop(columns=["pareado", "eprm_drift"])], ignore_index=True)
    d = d[[(a, b) not in fora for a, b in zip(d["dataset"], d["repeticao"])]]
    n_ds, n_rep = d["dataset"].nunique(), d["repeticao"].nunique()

    orac = (d[(d["grupo"] == "oraculo") & d["metodo"].isin(ORACULO)]
            .groupby(["metodo", "dataset"])["ae_mean"].mean().groupby("metodo").mean())
    llp = d[d["metodo"].isin(METODOS)]
    por_ds = llp.groupby(["regime", "bag_size", "metodo", "dataset"])["ae_mean"].mean()
    media = por_ds.groupby(["regime", "bag_size", "metodo"]).mean().unstack("metodo")[METODOS]

    linhas, ps = [], []
    for (reg, r), _ in media.iterrows():
        g = por_ds.loc[(reg, r)].unstack("metodo")
        dif = g["LLP_EPRM_DyS"] - g["LLP_EPRM_CC"]
        ps.append(wilcoxon(g["LLP_EPRM_DyS"], g["LLP_EPRM_CC"]).pvalue)
        linhas.append((reg, int(r), int((dif < 0).sum()), int((dif > 0).sum())))
    pa = holm(ps)

    out = ["# Quantificadores sobre o classificador LLP_EPRM (exp_046)", "",
           f"{n_ds} datasets binários (UCI, QuaPy), {n_rep} repetições, 1008 batches de teste (APP, 21 "
           "prevalências, 500 instâncias). O EPRM é treinado só com bags e suas proporções; os "
           "quantificadores usam os escores dele, e as estatísticas que cada um precisa saem só das bags: "
           "o EMQ usa como prior a média das proporções das bags (ponderada pelo tamanho), e o DyS usa "
           "histogramas por classe desmisturados das bags por NNLS, com escores out-of-fold por bag "
           "(ver run_llp_dys_emq.py). Regimes de bags: iid (r instâncias sorteadas do treino inteiro) e "
           "hier (cada bag com seu próprio prior ~ U(0,1)); r = tamanho da bag (r = 1 é o caso "
           f"supervisionado). Tarefas fora por falha na conferência de pareamento: {len(fora)}.", "",
           "## AE médio entre os datasets", "",
           "| regime | r | EPRM + CC | EPRM + PCC | EPRM + EMQ | EPRM + DyS |",
           "|---|---|---|---|---|---|"]
    for (reg, r), row in media.iterrows():
        out.append(f"| {reg} | {int(r)} | " + " | ".join(f(row[m]) for m in METODOS) + " |")
    out += ["", "Referência, oráculo supervisionado (vê o rótulo de cada instância do treino): "
            + "; ".join(f"{m} {f(orac[m])}" for m in ORACULO) + ". Atenção: o oráculo usa regressão "
            "logística com class_weight=\"balanced\" (make_lr em llp_vs_quantification.py), que treina "
            "como se as classes fossem equilibradas e desloca as probabilidades; isso prejudica o EMQ e o "
            "PCC do oráculo, que não são um limite superior justo. O EPRM não usa esse balanceamento.", "",
            "## EPRM + DyS contra EPRM + CC (o operador φ do artigo de Yu et al.)", "",
            "| regime | r | DyS ganha / perde (datasets) | p (Holm) | conclusão |", "|---|---|---|---|---|"]
    for (reg, r, g_, p_), pv in zip(linhas, pa):
        concl = ("DyS menor" if g_ > p_ else "DyS maior") + ", significativo" if pv < 0.05 else "sem diferença significativa"
        out.append(f"| {reg} | {r} | {g_} / {p_} | {pv:.1e} | {concl} |")
    with open(os.path.join(HERE, "resumo_eprm_quantificadores.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
