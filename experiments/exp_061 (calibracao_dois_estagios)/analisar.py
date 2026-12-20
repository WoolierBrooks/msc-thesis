"""Análise do exp_061 (calibração em dois estágios): grava resultados/relatorio.md.

Mesma medida e mesmos testes do exp_058 (funções de exp_058/analisar.py): AE médio por dataset
(média das repetições), Wilcoxon pareado bilateral por dataset, Holm entre os 10 quantificadores-base
de cada comparação, alfa = 0,05.

Uso: python analisar.py
"""
import glob
import importlib.util
import json
import os

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location(
    "analisar058", os.path.join(os.path.dirname(HERE), "exp_058 (calibracao_multiclasse)", "analisar.py"))
A = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(A)

NOMES = {"bruto": "sem calibração", "iso_soma": "isotônica L2 + soma", "iso_l1_soma": "isotônica L1 + soma",
         "firat": "Firat ao pé da letra", "lin_conj": "linear direta A·p̂ + b",
         "firat_iso": "Firat → isotônica", "lin_iso": "linear direta → isotônica",
         "lin_simplex": "linear direta com simplex", "lin_simplex_iso": "linear com simplex → isotônica"}
NOVAS = ["firat_iso", "lin_iso", "lin_simplex", "lin_simplex_iso"]
COMPARACOES = [
    ("firat_iso", "firat", "Firat e depois isotônica, contra o Firat sozinho (o pedido da reunião de 16/12)"),
    ("firat_iso", "iso_l1_soma", "Firat e depois isotônica, contra a isotônica por classe + soma"),
    ("lin_iso", "lin_conj", "Linear direta e depois isotônica, contra a linear direta sozinha (exp_060)"),
    ("lin_iso", "iso_l1_soma", "Linear direta e depois isotônica, contra a isotônica por classe + soma"),
    ("lin_simplex", "lin_conj", "Linear direta com restrição do simplex, contra a com renormalização (exp_060)"),
    ("lin_simplex", "iso_l1_soma", "Linear direta com restrição do simplex, contra a isotônica por classe + soma"),
    ("lin_simplex_iso", "lin_simplex", "Restrição do simplex e depois isotônica, contra a restrição sozinha"),
    ("lin_simplex_iso", "iso_l1_soma", "Restrição do simplex e depois isotônica, contra a isotônica por classe + soma"),
    ("lin_conj", "iso_l1_soma", "Referência: linear direta sozinha (exp_060) contra a isotônica L1 + soma"),
    ("iso_l1_soma", "bruto", "Referência: isotônica L1 + soma contra o sem calibração"),
    ("iso_l1_soma", "iso_soma", "Referência: isotônica L1 contra L2 (exp_059, recalculado)"),
]


def carregar():
    return pd.read_csv(os.path.join(HERE, "resultados", "medias.csv"))


def contagens(W, a, b):
    """Em quantos quantificadores-base a erra menos ou mais que b com significância, e empates."""
    t = A.testes(W, a, b)
    sig = t["p_holm"] < A.ALFA
    return int((sig & (t["delta"] < 0)).sum()), int((sig & (t["delta"] > 0)).sum()), int((~sig).sum())


def diagnosticos():
    metas = [json.loads(str(np.load(a)["meta"])) for a in glob.glob(os.path.join(HERE, "resultados", "tarefas", "*.npz"))]
    dif = {v: max(m["dif_max_origem"][v] for m in metas) for v in metas[0]["dif_max_origem"]}
    return (len(metas), dif, max(m["fista_iter_max"] for m in metas),
            sum(m["fista_nao_convergiu"] for m in metas), max(m["t_total"] for m in metas))


def main():
    d = carregar()
    n_rep = d.groupby(["dataset", "batch"])["repetition"].nunique()
    n, dif, it_max, nao_conv, t_max = diagnosticos()
    out = ["# exp_061: calibração em dois estágios — relatório", "",
           f"{d['dataset'].nunique()} datasets, de {n_rep.min()} a {n_rep.max()} repetições por dataset, "
           f"{d['base'].nunique()} quantificadores-base. Unidade dos testes: o dataset (média das "
           "repetições). Wilcoxon pareado bilateral, Holm entre os quantificadores-base de cada "
           "tabela, α = 0,05. Variação: AE médio da primeira variante em relação ao da segunda; "
           "ganha/perde: em quantos datasets a primeira erra menos/mais.", "",
           f"Conferências ({n} tarefas): diferença máxima por batch das referências recalculadas "
           "contra o exp_059 e o exp_060: " + ", ".join(f"{v} {x:.1e}" for v, x in dif.items())
           + f". Restrição do simplex (FISTA): no máximo {it_max} iterações, {nao_conv} ajustes "
           f"sem convergir. Tarefa mais lenta: {t_max / 60:.1f} min.", "",
           "## Resumo: em quantos dos 10 quantificadores cada variante erra menos / mais "
           "(diferença significativa) / sem diferença significativa", "",
           "| variante | batch | × sem calibração | × isotônica L1 + soma | × o próprio primeiro estágio |",
           "|---|---|---|---|---|"]
    primeiro = {"firat_iso": "firat", "lin_iso": "lin_conj", "lin_simplex": None, "lin_simplex_iso": "lin_simplex"}
    for v in NOVAS:
        for tam, g in d.groupby("batch"):
            W = A.por_dataset(g)
            c = [contagens(W, v, r) for r in ("bruto", "iso_l1_soma")]
            p = contagens(W, v, primeiro[v]) if primeiro[v] else None
            fmt = lambda x: f"{x[0]} / {x[1]} / {x[2]}"
            out.append(f"| {NOMES[v]} | {tam} | {fmt(c[0])} | {fmt(c[1])} | {fmt(p) if p else '—'} |")
    out += ["", "## Destaques por comparação", "",
            "Para cada comparação e tamanho de batch: em quantos quantificadores a primeira variante "
            "erra menos ou mais com diferença significativa, em quantos não há diferença "
            "significativa, e a faixa da variação do AE médio (com * as significativas).", ""]
    for a, b, titulo in COMPARACOES:
        out.append(f"- **{titulo}**")
        for tam, g in d.groupby("batch"):
            t = A.testes(A.por_dataset(g), a, b)
            sig = t["p_holm"] < A.ALFA
            lista = ", ".join(f"{r.base} {r.delta:+.1%}".replace(".", ",") + ("*" if s else "")
                              for r, s in zip(t.itertuples(), sig))
            out.append(f"  - batch {tam}: menor em {int((sig & (t['delta'] < 0)).sum())}, maior em "
                       f"{int((sig & (t['delta'] > 0)).sum())}, sem diferença significativa em "
                       f"{int((~sig).sum())}; {lista}")
    out.append("")
    for tam, g in d.groupby("batch"):
        W = A.por_dataset(g)
        out += [f"## Batches de {tam}", ""]
        for a, b, titulo in COMPARACOES:
            out += [f"### {titulo} ({a} × {b})", "", A.md(A.comparar(W, a, b)), ""]
    with open(os.path.join(HERE, "resultados", "relatorio.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(out))
    print("\n".join(out[:12 + 2 * len(NOVAS) * 2]))


if __name__ == "__main__":
    main()
