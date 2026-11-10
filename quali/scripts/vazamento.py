"""Coincidência entre as prevalências dos lotes de calibração e de teste no exp_055,
e o efeito de corrigi-la (piloto do exp_056).

1. Binário (exp_055): a calibração do MRQ usa a mesma grade de prevalências do teste.
   Mede a fração de lotes de teste em que a predição acerta a prevalência real com erro
   absoluto menor que 0,0005, fora de p = 0 e p = 1.
2. Multiclasse (exp_055): os dois UPP usam a mesma semente. Reproduz, com o código do
   exp_055, os lotes de algumas bases e mede a fração de lotes de calibração com as mesmas
   contagens por classe do lote de teste correspondente.
3. exp_056 (30 repetições): MRQ com calibração independente; AE de cada configuração antes
   (exp_055) e depois (exp_056), nos mesmos lotes de teste, e acertos exatos no binário.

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


def exatos_056():
    """Fração de acertos exatos (fora de p = 0 e 1) do MRQ do exp_056 no binário."""
    out = os.path.join(C.DADOS, "vazamento_binario_056.csv")
    if os.path.exists(out):
        return pd.read_csv(out)
    acc = {}
    for ch in pd.read_csv(C.CENARIOS["binario"]["csv_mrq"], chunksize=5_000_000,
                          usecols=["dataset", "modelo", "variante", "prev_real", "prev_pred"]):
        ch["interior"] = (ch.prev_real > 1e-4) & (ch.prev_real < 1 - 1e-4)
        ch["exato_int"] = ((ch.prev_pred - ch.prev_real).abs() < TOL) & ch.interior
        g = ch.groupby(["dataset", "modelo", "variante"])[["exato_int", "interior"]].sum()
        for k, r in g.iterrows():
            a = acc.setdefault(k, np.zeros(2))
            a += r.values
    d = pd.DataFrame([dict(dataset=k[0], modelo=k[1], variante=k[2], exato_interior=v[0] / v[1])
                      for k, v in acc.items()])
    d["metodo"] = [C.rotulo(m, v) for m, v in zip(d.modelo, d.variante)]
    d.to_csv(out, index=False)
    return d


def antes_depois(nome, macros, P):
    """AE médio de cada configuração do MRQ no exp_055 (com a coincidência) e no exp_056."""
    nb = C.CENARIOS[nome]["n_lotes"]
    def ae(arq):
        d = pd.read_csv(os.path.join(C.DADOS, arq))
        d = d[(d["count"] == nb) & d.modelo.isin(list(C.REGRESSORES))]
        d["metodo"] = [C.rotulo(m, v) for m, v in zip(d.modelo, d.variante)]
        return (d["sum"] / d["count"]).groupby([d.dataset, d.metodo]).mean().unstack()
    A55, A56 = ae(f"agg_{nome}.csv"), ae(f"agg_{nome}_mrq056.csv")
    comuns = A55.index.intersection(A56.index)
    a55, a56 = A55.loc[comuns].mean(), A56.loc[comuns].mean()
    tab = pd.DataFrame({"AE_exp055": a55, "AE_exp056": a56})
    tab["variacao_%"] = 100 * (a56 / a55 - 1)
    tab.to_csv(os.path.join(C.DADOS, f"vazamento_antes_depois_{nome}.csv"))
    alvo = f"{C.NOME_MODELO}-EMQ (GBR)"
    macros.update({f"{P}AntesAlvo": A.num(a55[alvo]), f"{P}DepoisAlvo": A.num(a56[alvo]),
                   f"{P}VarMin": A.num(tab["variacao_%"].min(), 0), f"{P}VarMax": A.num(tab["variacao_%"].max(), 0)})
    # tabela para o apêndice
    with open(os.path.join(C.TABELAS, f"antes_depois_{nome}.tex"), "w") as f:
        f.write("% gerado por scripts/vazamento.py — não editar à mão\n")
        f.write("\\begin{tabular}{lccc}\n\\toprule\n")
        f.write("Configuração & AE no exp\\_055 & AE no exp\\_056 & Variação \\\\\n\\midrule\n")
        for m, r in tab.sort_index().iterrows():
            f.write(f"{m} & {A.num(r.AE_exp055)} & {A.num(r.AE_exp056)} & {A.num(r['variacao_%'], 1)}\\% \\\\\n")
        f.write("\\bottomrule\n\\end{tabular}\n")
    return tab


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
    d56 = exatos_056()
    p56 = d56.pivot_table(index="dataset", columns="metodo", values="exato_interior")
    macros["VazExatoIntDepoisGbr"] = A.num(100 * p56[f"{C.NOME_MODELO}-EMQ (GBR)"].median(), 1)
    macros["VazExatoIntDepoisProp"] = A.num(100 * p56[melhor].median(), 1)
    for nome, P in (("binario", "Bin"), ("multiclasse", "Mc")):
        if os.path.exists(os.path.join(C.DADOS, f"agg_{nome}_mrq056.csv")):
            antes_depois(nome, macros, "Vaz" + P)
    with open(os.path.join(C.TABELAS, "vazamento.tex"), "w") as f:
        f.write("% gerado por scripts/vazamento.py — não editar à mão\n")
        for k, v in macros.items():
            f.write(f"\\newcommand{{\\{k}}}{{{v}}}\n")
    print(macros)


if __name__ == "__main__":
    main()
