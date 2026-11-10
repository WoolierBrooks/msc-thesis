"""Coincidência entre as prevalências dos lotes de calibração e de teste no exp_055,
e o efeito de corrigi-la (piloto do exp_056).

1. Binário (exp_055): a calibração do MRQ usa a mesma grade de prevalências do teste.
   Mede a fração de lotes de teste em que a predição acerta a prevalência real com erro
   absoluto menor que 0,0005, fora de p = 0 e p = 1.
2. Multiclasse (exp_055): os dois UPP usam a mesma semente. Reproduz, com o código do
   exp_055, os lotes de algumas bases e mede a fração de lotes de calibração com as mesmas
   contagens por classe do lote de teste correspondente.
3. Piloto (exp_056, repetição 1): MRQ com calibração independente contra o MRQ do exp_055
   e as referências do exp_055, nos mesmos lotes de teste.

Saídas: quali/dados/vazamento_*.csv e quali/tabelas/vazamento.tex (macros).
Uso: python vazamento.py
"""
import json
import os
import sys

import numpy as np
import pandas as pd
from scipy.stats import wilcoxon

import analise as A
import config as C

EXP056 = os.path.join(C.RAIZ, "experiments", "exp_056 (calibracao_independente)")
TOL = 0.0005


def exatos_binario():
    out = os.path.join(C.DADOS, "vazamento_binario.csv")
    if os.path.exists(out):
        return pd.read_csv(out)
    acc = {}
    for ch in pd.read_csv(C.CENARIOS["binario"]["csv"], chunksize=5_000_000,
                          usecols=["dataset", "modelo", "variante", "prev_real", "prev_pred"]):
        ch["interior"] = (ch.prev_real > 1e-4) & (ch.prev_real < 1 - 1e-4)
        ch["exato"] = (ch.prev_pred - ch.prev_real).abs() < TOL
        ch["exato_int"] = ch.exato & ch.interior
        g = ch.groupby(["dataset", "modelo", "variante"])[["exato", "exato_int", "interior"]].sum()
        g["n"] = ch.groupby(["dataset", "modelo", "variante"]).size()
        for k, r in g.iterrows():
            a = acc.setdefault(k, np.zeros(4))
            a += r[["exato", "exato_int", "interior", "n"]].values
    d = pd.DataFrame([dict(dataset=k[0], modelo=k[1], variante=k[2], exato=v[0] / v[3],
                           exato_interior=v[1] / v[2]) for k, v in acc.items()])
    d["metodo"] = [C.rotulo(m, v) for m, v in zip(d.modelo, d.variante)]
    d.to_csv(out, index=False)
    return d


def coincidencia_multiclasse(bases=("cmc", "mhr", "yeast")):
    sys.path.insert(0, C.EXP)
    import multiclasse as MC
    from mlquantify.model_selection import UPP
    from sklearn.model_selection import train_test_split
    fr = []
    for ds in bases:
        X, y = MC.get_data(ds, "quapy", None)
        s = MC.SEED
        Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.3, random_state=s, stratify=y)
        kw = dict(batch_size=MC.BATCH_SIZE, repeats=MC.UPP_REPEATS, random_state=s)
        cal = list(UPP(n_prevalences=MC.N_PREV_CALIB, **kw).split(Xtr, ytr))
        te = list(UPP(n_prevalences=MC.N_PREV_TEST, **kw).split(Xte, yte))
        c = len(np.unique(ytr))
        a = np.array([np.bincount(ytr[i], minlength=c) for i in cal])
        b = np.array([np.bincount(yte[i], minlength=c) for i in te])
        fr.append(float((a == b).all(axis=1).mean()))
    return bases, fr


def piloto(nome, macros, P):
    arq = os.path.join(EXP056, f"results_mrq_{nome}_piloto.csv")
    if not os.path.exists(arq):
        return None
    novo = pd.read_csv(arq)
    novo["metodo"] = [C.rotulo(m, v) for m, v in zip(novo.modelo, novo.variante)]
    nb = C.CENARIOS[nome]["n_lotes"]
    cont = novo.groupby(["dataset", "metodo"]).size()
    ok = cont[cont == nb].reset_index()[["dataset", "metodo"]]
    novo = novo.merge(ok, on=["dataset", "metodo"])
    N = novo.groupby(["dataset", "metodo"])["erro"].mean().unstack()
    agg = pd.read_csv(os.path.join(C.DADOS, f"agg_{nome}.csv"))
    agg = agg[(agg.repetition == 1) & (agg["count"] == nb)]
    agg["metodo"] = [C.rotulo(m, v) for m, v in zip(agg.modelo, agg.variante)]
    V = agg.assign(ae=agg["sum"] / agg["count"]).pivot_table(index="dataset", columns="metodo", values="ae")
    bases = [d for d in N.index if d in V.index and N.loc[d].notna().all()]
    N, V = N.loc[bases], V.loc[bases]
    props = list(N.columns)
    refs = [m for m in V.columns if not m.startswith(C.NOME_MODELO)]
    # ranks com as referências do exp_055 e o MRQ do exp_056 (repetição 1)
    T = pd.concat([V[refs], N[props]], axis=1)
    R = T.rank(axis=1)
    rm = R.mean()
    melhor_ref = rm[refs].idxmin()
    resumo = pd.DataFrame({"AE_exp055": V[props].mean(), "AE_exp056": N[props].mean(),
                           "rank_exp056": rm[props]})
    resumo.to_csv(os.path.join(C.DADOS, f"vazamento_piloto_{nome}.csv"))
    alvo = f"{C.NOME_MODELO}-EMQ (GBR)"                        # configuração de referência
    dif = N[alvo] - V[melhor_ref]
    w = wilcoxon(N[alvo], V[melhor_ref])
    macros.update({
        f"{P}PilNBases": str(len(bases)),
        f"{P}PilAlvoAEAntes": A.num(V[alvo].mean()), f"{P}PilAlvoAEDepois": A.num(N[alvo].mean()),
        f"{P}PilRefNome": melhor_ref, f"{P}PilRefAE": A.num(V[melhor_ref].mean()),
        f"{P}PilAlvoRank": A.num(rm[alvo], 2), f"{P}PilRefRank": A.num(rm[melhor_ref], 2),
        f"{P}PilAlvoVit": str(int((dif < 0).sum())), f"{P}PilAlvoDer": str(int((dif > 0).sum())),
        f"{P}PilAlvoP": A.pval(w.pvalue),
        f"{P}PilMelhorProp": rm[props].idxmin(), f"{P}PilMelhorPropRank": A.num(rm[props].min(), 2),
        f"{P}PilAumentoMedio": A.num(100 * (N[props].mean().mean() / V[props].mean().mean() - 1), 0),
    })
    if nome == "binario":
        novo["exato_int"] = ((novo.prev_pred - novo.prev_real).abs() < TOL) & \
                            (novo.prev_real > 1e-4) & (novo.prev_real < 1 - 1e-4)
        novo["interior"] = (novo.prev_real > 1e-4) & (novo.prev_real < 1 - 1e-4)
        g = novo.groupby(["dataset", "metodo"])[["exato_int", "interior"]].sum()
        macros[f"{P}PilExatoInt"] = A.num(100 * (g.exato_int / g.interior).unstack()[alvo].median(), 1)
    return resumo


def main():
    macros = {}
    d = exatos_binario()
    piv = d.pivot_table(index="dataset", columns="metodo", values="exato_interior")
    piv_t = d.pivot_table(index="dataset", columns="metodo", values="exato")
    melhor = json.load(open(os.path.join(C.DADOS, "resumo_binario.json")))["melhor_proposto"]
    for tag, m in (("Prop", melhor), ("Emq", "EMQ"), ("Gbr", f"{C.NOME_MODELO}-EMQ (GBR)")):
        macros[f"VazExatoInt{tag}"] = A.num(100 * piv[m].median(), 1)
    macros["VazExatoProp"] = melhor
    macros["VazNBasesMuitos"] = str(int((piv_t[melhor] > 0.25).sum()))
    macros["VazExatoMax"] = A.num(100 * piv_t[melhor].max(), 1)
    macros["VazExatoMaxBase"] = piv_t[melhor].idxmax()
    bases, fr = coincidencia_multiclasse()
    macros["VazMcBases"] = ", ".join(bases[:-1]) + " e " + bases[-1]
    macros["VazMcFrac"] = A.num(100 * min(fr), 0)
    for nome, P in (("binario", "Bin"), ("multiclasse", "Mc")):
        piloto(nome, macros, P)
    with open(os.path.join(C.TABELAS, "vazamento.tex"), "w") as f:
        f.write("% gerado por scripts/vazamento.py — não editar à mão\n")
        for k, v in macros.items():
            f.write(f"\\newcommand{{\\{k}}}{{{v}}}\n")
    print(macros)


if __name__ == "__main__":
    main()
