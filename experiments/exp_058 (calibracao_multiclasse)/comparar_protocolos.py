"""Compara os pilotos com protocolos diferentes, nos datasets que todos rodaram (repetição 1).

  resultados        n_val = 3, batches de 500 (protocolo padrão, pareado com a quali)
  piloto_nval10     n_val = 10, batches de 500
  piloto_batch100   n_val = 3, batches de 100 na validação e no teste (como no artigo do QCal)

Os batches de teste de 100 não são os mesmos dos de 500: compara-se a variação relativa do AE de
cada variante em relação ao quantificador bruto, dentro de cada protocolo. Grava
comparacao_protocolos.md.
"""
import os

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
PROT = {"n_val=3, batch 500": "resultados", "n_val=10, batch 500": "piloto_nval10",
        "n_val=3, batch 100": "piloto_batch100"}
VAR = ["iso_soma", "iso_proj", "firat", "iso_firat"]

tabs = {p: pd.read_csv(os.path.join(HERE, d, "medias.csv")) for p, d in PROT.items()
        if os.path.exists(os.path.join(HERE, d, "medias.csv"))}
comuns = set.intersection(*(set(t["dataset"]) for t in tabs.values()))
out = ["# exp_058: comparação de protocolos nos pilotos", "",
       f"Repetição 1, {len(comuns)} datasets em comum: {', '.join(sorted(comuns))}. Sem valor "
       "estatístico. Célula: variação do AE médio em relação ao quantificador bruto "
       "(negativo = a calibração reduz o erro) e, entre parênteses, em quantos datasets a variante "
       "erra menos que o bruto.", ""]
for p, t in tabs.items():
    t = t[t["dataset"].isin(comuns)]
    w = t.pivot_table(index=["dataset", "base"], columns="variante", values="ae")
    med = w.groupby("base").mean()
    linhas = ["| base | AE bruto | " + " | ".join(VAR) + " |", "|---|---|" + "---|" * len(VAR)]
    for b, r in med.iterrows():
        g = w.xs(b, level="base")
        cel = [f"{(r[v] / r['bruto'] - 1):+.0%} ({int((g[v] < g['bruto']).sum())})" for v in VAR]
        linhas.append(f"| {b} | {r['bruto']:.4f} | " + " | ".join(cel) + " |")
    out += [f"## {p}", ""] + linhas + [""]
txt = "\n".join(out)
with open(os.path.join(HERE, "comparacao_protocolos.md"), "w", encoding="utf-8") as f:
    f.write(txt + "\n")
print(txt)
