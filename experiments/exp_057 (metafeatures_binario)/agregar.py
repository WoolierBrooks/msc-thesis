"""Agrega os resultados por tarefa do exp_057 em agg/.

Saídas, por parte (principal, tamanho, nlotes):
  agg/<parte>.csv        dataset, rep, n, B, config -> soma e nº de AE dos batches de teste
  agg/<parte>_prev.csv   idem, por prevalência real da classe positiva (2 casas)
  agg/<parte>_tempos_grupos.csv   tempo de extração de cada grupo (treinamento e teste)
  agg/<parte>_tempos_configs.csv  tempo de ajuste e de predição de cada configuração
  agg/<parte>_tempos_refs.csv     tempo de ajuste e de estimativa das referências
No binário, o AE de um batch é |p̂ - p| da classe positiva (igual ao das duas classes).
Uso: python agregar.py [principal tamanho nlotes]
"""
import glob
import json
import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
AGG = os.path.join(HERE, "agg")


def agregar(parte):
    arqs = sorted(glob.glob(os.path.join(HERE, "resultados", parte, "*.npz")))
    arqs = [a for a in arqs if not a.endswith(".tmp.npz")]
    if not arqs:
        print(f"[{parte}] sem resultados")
        return
    L, LP, TG, TC, TR = [], [], [], [], []
    for a in arqs:
        z = np.load(a)
        meta = json.loads(str(z["meta"]))
        tempos = json.loads(str(z["tempos"]))
        chave = {"dataset": meta["dataset"], "rep": meta["rep"], "n": meta["n"], "B": meta["B"]}
        p = z["p_real"]
        ae = np.abs(z["pred"].astype(float) - p[None, :])
        prev = np.round(p, 2)
        niveis = np.unique(prev)
        for nome, linha in zip(z["nomes"], ae):
            L.append({**chave, "config": str(nome), "soma": float(linha.sum()), "n_lotes": len(linha)})
            for v in niveis:
                m = prev == v
                LP.append({**chave, "config": str(nome), "prev": float(v),
                           "soma": float(linha[m].sum()), "n_lotes": int(m.sum())})
        for g, t in tempos.get("grupos", {}).items():
            TG.append({**chave, "grupo": g, "cal_s": t.get("cal"), "te_s": t.get("te"),
                       "n_cal": t.get("n_cal"), "n_te": t.get("n_te")})
        for c, t in tempos.get("configs", {}).items():
            TC.append({**chave, "config": c, "fit_s": t.get("fit"), "pred_s": t.get("pred"),
                       "total_s": t.get("total"), "dim": t.get("dim")})
        for r, t in tempos.get("refs", {}).items():
            TR.append({**chave, "ref": r, **{k: v for k, v in t.items()}})
        for k, v in tempos.get("comum", {}).items():
            TG.append({**chave, "grupo": f"_{k}", "cal_s": v, "te_s": None, "n_cal": None, "n_te": None})
    os.makedirs(AGG, exist_ok=True)
    pd.DataFrame(L).to_csv(os.path.join(AGG, f"{parte}.csv"), index=False)
    pd.DataFrame(LP).to_csv(os.path.join(AGG, f"{parte}_prev.csv"), index=False)
    pd.DataFrame(TG).to_csv(os.path.join(AGG, f"{parte}_tempos_grupos.csv"), index=False)
    pd.DataFrame(TC).to_csv(os.path.join(AGG, f"{parte}_tempos_configs.csv"), index=False)
    pd.DataFrame(TR).to_csv(os.path.join(AGG, f"{parte}_tempos_refs.csv"), index=False)
    print(f"[{parte}] {len(arqs)} tarefas agregadas")


if __name__ == "__main__":
    for parte in (sys.argv[1:] or ["principal", "tamanho", "nlotes", "naoagreg"]):
        agregar(parte)
