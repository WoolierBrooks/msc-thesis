"""Junta as partes do exp_056 (MRQ com calibração independente) e mostra o que falta.

  binário:     results_mrq_binario.csv (só servidor)
  multiclasse: results_mrq_multiclasse.csv (servidor) + results_mrq_multiclasse_local.csv (local)

Uma (dataset, repetição) entra só se estiver completa (9 configurações x todos os lotes) e vem
de uma única fonte, com prioridade para o servidor. Saídas: results_mrq_binario_final.csv e
results_mrq_multiclasse_final.csv. Uso: python juntar_056.py
"""
import os

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
KEY = ["dataset", "repetition", "modelo", "variante", "batch"]
N_MOD = 9


def ler(arq, n_lotes):
    caminho = os.path.join(HERE, arq)
    if not os.path.exists(caminho):                      # pasta subida da máquina local
        alt = os.path.join(os.path.dirname(HERE), "exp056_local", arq)
        caminho = alt if os.path.exists(alt) else caminho
    if not os.path.exists(caminho):
        print(f"  {arq}: ausente")
        return None
    partes = [ch.dropna(subset=["erro"]) for ch in pd.read_csv(caminho, chunksize=5_000_000, on_bad_lines="skip")]
    d = pd.concat(partes)
    d["repetition"] = d["repetition"].astype(int)
    d = d.drop_duplicates(KEY)
    g = d.groupby(["dataset", "repetition"])
    ok = g.size()[(g.size() == N_MOD * n_lotes) & ((d.modelo + "|" + d.variante).groupby([d.dataset, d.repetition]).nunique() == N_MOD)]
    print(f"  {arq}: {g.ngroups} (dataset, rep) lidos, {len(ok)} completos")
    return d.set_index(["dataset", "repetition"]).loc[ok.index].reset_index()


def juntar(fontes, n_lotes, saida, n_datasets):
    tem, final = set(), []
    for arq in fontes:
        d = ler(arq, n_lotes)
        if d is None:
            continue
        pares = set(zip(d.dataset, d.repetition)) - tem
        if pares:
            idx = pd.MultiIndex.from_tuples(sorted(pares), names=["dataset", "repetition"])
            final.append(d.set_index(["dataset", "repetition"]).loc[idx].reset_index())
            tem |= pares
    if not final:
        return
    d = pd.concat(final)
    reps = d.groupby("dataset").repetition.nunique()
    falta = 30 * n_datasets - len(tem)
    print(f"  -> {len(tem)} tarefas completas; faltam {falta}; datasets com < 30 reps: "
          f"{dict(reps[reps < 30]) if (reps < 30).any() else 'nenhum'}")
    d.to_csv(os.path.join(HERE, saida), index=False)
    print(f"  salvo {saida}")


print("binário:")
juntar(["results_mrq_binario.csv"], 1008, "results_mrq_binario_final.csv", 30)
print("multiclasse:")
juntar(["results_mrq_multiclasse.csv", "results_mrq_multiclasse_local.csv",
        "results_mrq_multiclasse_extra.csv"], 1000,
       "results_mrq_multiclasse_final.csv", 40)
