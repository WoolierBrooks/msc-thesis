"""Refaz a linha ctrl056|GBR dos arquivos da parte principal gerados antes da correção de
30/11/2026, 16h50, e confere contra o exp_056.

A primeira versão do controle montava o alvo da classe negativa como 1 - n1/500, e o
exp_056 usa (500 - n1)/500. Os dois diferem no último bit, o que basta para o GBR
desempatar divisões de outro jeito (diferença de até 0,01 na predição de um batch). As
outras configurações usam só a classe positiva (n1/500, igual nos dois) e não mudam.

Uso: python corrigir_ctrl.py arquivo.npz [...]   (reescreve só a linha do controle)
"""
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np

import rodar as Rd


def refazer(path):
    import binario as B
    import metafeats as M55
    from sklearn.preprocessing import StandardScaler
    z = np.load(path)
    meta = json.loads(str(z["meta"]))
    ds, rep = meta["dataset"], meta["rep"] - 1
    D = Rd.preparar(ds, rep)
    te_idx, p_real = Rd.lotes_teste(D, Rd.N_PRINCIPAL)
    assert np.allclose(p_real, z["p_real"])
    cal_idx, R2 = Rd.lotes_treino(D, Rd.N_PRINCIPAL, len(te_idx))
    Fc = np.nan_to_num(M55.matriz_grupo(D["oof"], cal_idx, 2, "emq1", ref=D["oof"], ref_y=D["ytr"]),
                       nan=0.0, posinf=1e6, neginf=-1e6)
    Ft = np.nan_to_num(M55.matriz_grupo(D["S_te"], te_idx, 2, "emq1", ref=D["oof"], ref_y=D["ytr"]),
                       nan=0.0, posinf=1e6, neginf=-1e6)
    s = StandardScaler().fit(Fc)
    p = B.safe_rows(B.REGRESSORS["gbr"](D["rep_seed"]).fit(s.transform(Fc), R2).predict(s.transform(Ft)))
    nomes = list(z["nomes"])
    pred = z["pred"].copy()
    antes = float(np.abs(pred[nomes.index("ctrl056|GBR")] - p[:, 1]).max())
    pred[nomes.index("ctrl056|GBR")] = p[:, 1].astype(np.float32)
    tempos = json.loads(str(z["tempos"]))
    tempos["ctrl_refeito"] = "30/11/2026: alvo de duas colunas como no exp_056"
    tmp = path[:-4] + ".tmp.npz"
    np.savez(tmp, p_real=z["p_real"], pred=pred, nomes=z["nomes"], tempos=json.dumps(tempos),
             meta=z["meta"])
    os.replace(tmp, path)
    return ds, antes


if __name__ == "__main__":
    with ProcessPoolExecutor(min(16, len(sys.argv) - 1)) as pool:
        for ds, antes in pool.map(refazer, sys.argv[1:]):
            print(f"{ds}: mudança máxima do controle {antes:.2e}")
