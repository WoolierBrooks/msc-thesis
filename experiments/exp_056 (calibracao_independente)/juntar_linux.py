"""Monta os resultados finais do multiclasse só com tarefas executadas no servidor Linux.

  MRQ:         results_mrq_multiclasse.csv + results_mrq_multiclasse_extra.csv (servidor)
               -> results_mrq_multiclasse_final.csv
  referências: as tarefas do exp_055 que rodaram no servidor (ref_servidor_feitos.csv, linhas
               das referências de results_multiclasse_lr.csv) + results_ref_multiclasse_linux.csv
               (as demais, refeitas no servidor) -> results_ref_multiclasse_final.csv
Só entram (dataset, repetição) completos. Escreve procedencia.json com a contagem por fonte;
"todos_linux" só é verdadeiro se as 1200 tarefas dos dois lados vierem do servidor.
Uso: python juntar_linux.py
"""
import json
import os

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
EXP055 = os.path.join(os.path.dirname(HERE), "exp_055 (quali_final)")
KEY = ["dataset", "repetition", "modelo", "variante", "batch"]


def completos(caminho, n_mod, filtro=None, n_lotes=1000):
    partes = []
    for ch in pd.read_csv(caminho, chunksize=5_000_000, on_bad_lines="skip"):
        ch = ch.dropna(subset=["erro"])
        if filtro is not None:
            ch = filtro(ch)
        partes.append(ch)
    d = pd.concat(partes)
    d["repetition"] = d["repetition"].astype(int)
    d = d.drop_duplicates(KEY)
    g = d.groupby(["dataset", "repetition"])
    nmod = (d.modelo + "|" + d.variante).groupby([d.dataset, d.repetition]).nunique()
    ok = g.size()[(g.size() == n_mod * n_lotes) & (nmod == n_mod)].index
    return d.set_index(["dataset", "repetition"]).loc[ok].reset_index()


def main():
    proc = {}
    # MRQ
    a = completos(os.path.join(HERE, "results_mrq_multiclasse.csv"), 9)
    b = completos(os.path.join(HERE, "results_mrq_multiclasse_extra.csv"), 9)
    pares_a = set(zip(a.dataset, a.repetition))
    b = b[[(x, y) not in pares_a for x, y in zip(b.dataset, b.repetition)]]
    mrq = pd.concat([a, b])
    proc["mrq_tarefas_servidor"] = int(mrq.groupby(["dataset", "repetition"]).ngroups)
    mrq.to_csv(os.path.join(HERE, "results_mrq_multiclasse_final.csv"), index=False)
    # referências
    feitos = set(map(tuple, pd.read_csv(os.path.join(HERE, "ref_servidor_feitos.csv")).values.tolist()))
    so_ref = lambda ch: ch[~ch.modelo.astype(str).str.startswith("nosyn_")]
    s = completos(os.path.join(EXP055, "results_multiclasse_lr.csv"), 8, filtro=so_ref)
    s = s[[(x, int(y)) in feitos for x, y in zip(s.dataset, s.repetition)]]
    l = completos(os.path.join(HERE, "results_ref_multiclasse_linux.csv"), 8)
    pares_s = set(zip(s.dataset, s.repetition))
    l = l[[(x, y) not in pares_s for x, y in zip(l.dataset, l.repetition)]]
    ref = pd.concat([s, l])
    proc["ref_tarefas_servidor_exp055"] = len(pares_s)
    proc["ref_tarefas_refeitas_linux"] = int(l.groupby(["dataset", "repetition"]).ngroups)
    proc["ref_tarefas_total"] = int(ref.groupby(["dataset", "repetition"]).ngroups)
    ref.to_csv(os.path.join(HERE, "results_ref_multiclasse_final.csv"), index=False)
    proc["todos_linux"] = proc["mrq_tarefas_servidor"] == 1200 and proc["ref_tarefas_total"] == 1200
    with open(os.path.join(HERE, "procedencia.json"), "w") as f:
        json.dump(proc, f, indent=1)
    print(proc)


if __name__ == "__main__":
    main()
