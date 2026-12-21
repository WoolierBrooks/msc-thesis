"""Análise do exp_062: grava resultados/relatorio.md e resultados/por_quantificador.md.

Funciona com resultados parciais (o acompanhar.sh roda esta análise a cada 30 min durante o
experimento): usa as tarefas já gravadas e diz quantas são.

Mesmos testes dos exp_058 a 061 (funções de exp_058/analisar.py): MAE de cada dataset (média dos
batches e das repetições disponíveis), Wilcoxon pareado bilateral por dataset, Holm entre os 10
quantificadores-base de cada comparação (no empilhamento, entre as comparações da tabela), α = 0,05.

Uso: python analisar.py
"""
import glob
import importlib.util
import json
import os

import numpy as np
import pandas as pd
from scipy.stats import wilcoxon

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location(
    "analisar058", os.path.join(os.path.dirname(HERE), "exp_058 (calibracao_multiclasse)", "analisar.py"))
A = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(A)

NOMES = {"bruto": "bruto (raw)", "iso_l1_soma": "isotônica por classe + soma",
         "lin_conj": "linear A·p̂ + b, ligação livre", "lin_classe": "linear, uma reta por classe",
         "lin_odir": "linear, ligação penalizada", "iso_lin_odir": "isotônica → ligação penalizada",
         "dir_diag": "log-linear sem ligação", "dir_odir": "log-linear, ligação penalizada",
         "nw": "núcleo nas estimativas", "hgb_own": "boosting, só a própria classe",
         "hgb": "boosting, todas as classes", "media_ovr": "média das 10 isotônicas",
         "sel_val": "isotônica do quantificador escolhido na validação",
         "stack_own": "empilhamento, só a própria classe", "stack_lin": "empilhamento, todas as classes"}
LIGAM = ["lin_conj", "lin_odir", "iso_lin_odir", "dir_odir", "nw", "hgb"]
CONTROLES = [("lin_odir", "lin_classe"), ("lin_conj", "lin_classe"), ("dir_odir", "dir_diag"),
             ("hgb", "hgb_own"), ("iso_lin_odir", "iso_l1_soma")]
ORDEM = ["bruto", "iso_l1_soma", "lin_classe", "lin_conj", "lin_odir", "iso_lin_odir", "dir_diag",
         "dir_odir", "nw", "hgb_own", "hgb"]
EMP = ["sel_val", "media_ovr", "stack_own", "stack_lin"]


def f(x, n=1):
    return f"{x:+.{n}%}".replace(".", ",")


def carregar():
    d = pd.read_csv(os.path.join(HERE, "resultados", "medias.csv"))
    return d[d["base"] != "todos"], d[d["base"] == "todos"]


def destaque(W, a, b):
    t = A.testes(W, a, b)
    sig = t["p_holm"] < A.ALFA
    ganha = int((sig & (t["ganha"] > t["perde"])).sum())
    perde = int((sig & (t["ganha"] < t["perde"])).sum())
    lista = ", ".join(f"{r.base} {f(r.delta)}" + ("*" if s else "") for r, s in zip(t.itertuples(), sig))
    return ganha, perde, int((~sig).sum()), lista


def hiperparametros():
    """Quanto de ligação a validação cruzada escolheu: frações por variante, base e tamanho."""
    linhas = []
    for a in glob.glob(os.path.join(HERE, "resultados", "tarefas", "*.npz")):
        z = np.load(a)
        nomes = list(z["hiper_nomes"])
        for s, t in enumerate(z["tamanhos"]):
            for i, b in enumerate(z["bases"]):
                linhas.append(dict(batch=int(t), base=str(b),
                                   **{n: float(z["hiper"][s, i, j]) for j, n in enumerate(nomes)}))
    return pd.DataFrame(linhas)


def emp_tabela(dE, dB):
    """Empilhamento: as 4 variantes por tarefa e a isotônica de cada quantificador, por dataset."""
    out = []
    for tam in sorted(dE["batch"].unique()):
        e = dE[dE["batch"] == tam].groupby(["dataset", "variante"])["ae"].mean().unstack()
        o = dB[(dB["batch"] == tam) & (dB["variante"] == "iso_l1_soma")].groupby(
            ["dataset", "base"])["ae"].mean().unstack()
        W = e.join(o.add_prefix("iso_"), how="inner")
        comps = [("stack_lin", "sel_val"), ("stack_own", "sel_val"), ("media_ovr", "sel_val"),
                 ("stack_lin", "stack_own"), ("stack_lin", "media_ovr")]
        ps, linhas = [], []
        for a, b in comps:
            dd = W[a] - W[b]
            ps.append(wilcoxon(W[a], W[b]).pvalue if (dd != 0).any() else 1.0)
            linhas.append((a, b, W[a].mean(), W[b].mean(), W[a].mean() / W[b].mean() - 1,
                           int((dd < 0).sum()), int((dd > 0).sum())))
        holm = A.holm(ps)
        out += [f"### Batches de {tam} ({len(W)} datasets)", "",
                "| comparação | MAE médio da 1ª | MAE médio da 2ª | variação | ganha/perde | p (Holm) |",
                "|---|---|---|---|---|---|"]
        for (a, b, ma, mb, dl, g, p_), ph in zip(linhas, holm):
            neg = "**" if ph < A.ALFA else ""
            out.append(f"| {NOMES[a]} × {NOMES[b]} | {ma:.4f} | {mb:.4f} | {neg}{f(dl)}{neg} | {g}/{p_} | {ph:.1e} |")
        med = W.mean().sort_values()
        out += ["", "MAE médio entre os datasets (menor primeiro): "
                + "; ".join(f"{NOMES.get(k, k.replace('iso_', 'isotônica do '))} {v:.4f}" for k, v in med.items()), ""]
    return out


def por_quantificador(dB):
    out = ["# exp_062: avaliação por quantificador-base", "",
           "MAE médio e mediano entre os datasets; testes de Wilcoxon pareados por dataset contra o "
           "bruto e contra a isotônica por classe + soma (Holm entre os 10 quantificadores de cada "
           "comparação, α = 0,05). Em cada célula: variação do MAE médio (ganha/perde; p ajustado); "
           "em negrito, as significativas e o menor MAE de cada quantificador.", ""]
    for tam, g in dB.groupby("batch"):
        W = A.por_dataset(g)
        T = {(v, r): A.testes(W, v, r).set_index("base") for v in ORDEM for r in ("bruto", "iso_l1_soma") if v != r}
        out += [f"## Batches de {tam}", ""]
        for base in A.BASES:
            Wb = W.xs(base, level="base")
            med, mdn = Wb[ORDEM].mean(), Wb[ORDEM].median()
            out += [f"### {base}", "", "| variante | MAE médio | MAE mediano | × bruto | × isotônica + soma |",
                    "|---|---|---|---|---|"]
            for v in ORDEM:
                cel = []
                for r in ("bruto", "iso_l1_soma"):
                    if v == r:
                        cel.append("—")
                        continue
                    x = T[(v, r)].loc[base]
                    txt = (f"{x['delta']:+.1%} ({x['ganha']}/{x['perde']}; p = {x['p_holm']:.1e})").replace(".", ",")
                    cel.append(f"**{txt}**" if x["p_holm"] < A.ALFA else txt)
                m = f"{med[v]:.4f}".replace(".", ",")
                n = f"{mdn[v]:.4f}".replace(".", ",")
                out.append(f"| {NOMES[v]} | {'**' + m + '**' if med[v] == med.min() else m} | "
                           f"{'**' + n + '**' if mdn[v] == mdn.min() else n} | {cel[0]} | {cel[1]} |")
            out.append("")
    return out


def main():
    dB, dE = carregar()
    tarefas = dB.groupby(["dataset", "repetition"]).ngroups
    n_rep = dB.groupby("dataset")["repetition"].nunique()
    metas = [json.loads(str(np.load(a)["meta"])) for a in glob.glob(os.path.join(HERE, "resultados", "tarefas", "*.npz"))]
    dif = {v: max(m["dif_max_origem"][v] for m in metas) for v in metas[0]["dif_max_origem"]}
    tempo = pd.DataFrame([m["tempo"] for m in metas]).sum() / 3600
    out = ["# exp_062: correção que liga as classes, regularizada e não linear — relatório", "",
           f"Tarefas concluídas: {tarefas} de 1200 ({dB['dataset'].nunique()} datasets; de {n_rep.min()} a "
           f"{n_rep.max()} repetições por dataset). Unidade dos testes: o dataset. Wilcoxon pareado "
           "bilateral, Holm entre os 10 quantificadores de cada comparação, α = 0,05. '*' = diferença "
           "significativa; ganha/perde contam quantificadores com diferença significativa a favor/contra.", "",
           "Conferência contra o exp_059/060 (diferença máxima por batch): "
           + ", ".join(f"{v} {x:.1e}" for v, x in dif.items())
           + ". Tempo de CPU por família (horas): "
           + ", ".join(f"{k} {v:.1f}" for k, v in tempo.items()) + ".", "",
           "## 1. Cada correção que liga as classes contra a isotônica por classe + soma", ""]
    for v in LIGAM:
        out.append(f"- **{NOMES[v]}** ({v})")
        for tam, g in dB.groupby("batch"):
            ga, pe, em, lista = destaque(A.por_dataset(g), v, "iso_l1_soma")
            out.append(f"  - batch {tam}: melhor em {ga}, pior em {pe}, sem diferença em {em}; {lista}")
    out += ["", "## 2. Efeito da ligação dentro de cada família (com ligação × sem ligação)", ""]
    for a, b in CONTROLES:
        out.append(f"- **{NOMES[a]} × {NOMES[b]}**")
        for tam, g in dB.groupby("batch"):
            ga, pe, em, lista = destaque(A.por_dataset(g), a, b)
            out.append(f"  - batch {tam}: melhor em {ga}, pior em {pe}, sem diferença em {em}; {lista}")
    out += ["", "## 3. Contra o bruto (quantos dos 10 quantificadores cada variante melhora / piora)", "",
            "| variante | batch 100 | batch 500 |", "|---|---|---|"]
    for v in ORDEM[1:]:
        cel = []
        for tam, g in dB.groupby("batch"):
            ga, pe, em, _ = destaque(A.por_dataset(g), v, "bruto")
            cel.append(f"{ga} / {pe} / {em}")
        out.append(f"| {NOMES[v]} | {cel[0]} | {cel[1] if len(cel) > 1 else '—'} |")
    H = hiperparametros()
    out += ["", "## 4. Quanto de ligação a validação cruzada escolheu", "",
            "Fração das escolhas (tarefa × quantificador) com penalidade infinita (sem ligação), zero "
            "(ligação livre) ou intermediária, na ligação penalizada linear.", "",
            "| variante | batch | sem ligação | intermediária | livre |", "|---|---|---|---|---|"]
    for v in ("lin_odir", "iso_lin_odir"):
        for tam, g in H.groupby("batch"):
            x = g[v]
            out.append(f"| {NOMES[v]} | {tam} | {np.isinf(x).mean():.0%} | "
                       f"{((x > 0) & np.isfinite(x)).mean():.0%} | {(x == 0).mean():.0%} |")
    out += ["", "Log-linear com ligação (dir_odir): fração de cada penalidade escolhida (maior = menos ligação).", ""]
    for tam, g in H.groupby("batch"):
        out.append(f"- batch {tam}: " + ", ".join(f"{k:g}: {v:.0%}" for k, v in g["dir_odir"].value_counts(normalize=True).sort_index().items()))
    out += ["", "## 4b. Robustez: Holm entre todas as variantes que ligam as classes", "",
            f"Foram testadas {len(LIGAM)} variantes que ligam as classes. Aqui, o p de cada comparação "
            "com a isotônica por classe + soma é ajustado por Holm entre todas as "
            f"{len(LIGAM)} × 10 comparações de cada tamanho de batch (mais rigoroso que o Holm só entre "
            "os 10 quantificadores das seções anteriores). Também: em quantos datasets a variante erra "
            "menos/mais e a variação do MAE mediano.", ""]
    for tam, g in dB.groupby("batch"):
        W = A.por_dataset(g)
        bruto = []
        for v in LIGAM:
            for base in A.BASES:
                x = W.xs(base, level="base")[[v, "iso_l1_soma"]].dropna()
                dd = x[v] - x["iso_l1_soma"]
                p = wilcoxon(x[v], x["iso_l1_soma"]).pvalue if (dd != 0).any() else 1.0
                bruto.append((v, base, p, int((dd < 0).sum()), int((dd > 0).sum()),
                              x[v].median() / x["iso_l1_soma"].median() - 1))
        ph = A.holm([r[2] for r in bruto])
        out.append(f"- batch {tam}:")
        for v in LIGAM:
            sel = [(r, p) for r, p in zip(bruto, ph) if r[0] == v]
            mel = [f"{r[1]} ({r[3]}/{r[4]}; mediana {f(r[5])})" for r, p in sel if p < A.ALFA and r[3] > r[4]]
            pio = [f"{r[1]} ({r[3]}/{r[4]})" for r, p in sel if p < A.ALFA and r[3] < r[4]]
            out.append(f"  - {NOMES[v]}: melhor em {len(mel)}" + (f" ({'; '.join(mel)})" if mel else "")
                       + f"; pior em {len(pio)}" + (f" ({'; '.join(pio)})" if pio else ""))
    out += ["", "## 5. Ligando também os quantificadores (uma predição por tarefa)", "",
            "sel_val: a isotônica + soma do quantificador com menor erro na validação cruzada (escolha "
            "sem olhar o teste). Holm entre as 5 comparações de cada tabela.", ""]
    out += emp_tabela(dE, dB)
    with open(os.path.join(HERE, "resultados", "relatorio.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")
    with open(os.path.join(HERE, "resultados", "por_quantificador.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(por_quantificador(dB)) + "\n")
    print(f"relatório gravado ({tarefas} tarefas)")


if __name__ == "__main__":
    main()
