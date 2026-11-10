"""Como as metacaracterísticas do MRQ variam com a prevalência (cenário binário).

Reproduz, para a repetição 1 de cada base binária, exatamente as etapas do
exp_055 que antecedem o regressor (mesmas funções, importadas do binario.py e
do metafeats.py do exp_055): divisão 70/30, padronização, LR, escores
out-of-fold, lotes de calibração APP (1008) e lotes de teste APP (1008).
Para cada lote, guarda a prevalência real e as metacaracterísticas dos três
conjuntos (MOM, EMQ e SEN). Também ajusta, nos lotes de calibração, o regressor
RF de cada conjunto e guarda a importância (redução de impureza) de cada
metacaracterística. Nada do exp_055 é alterado.

Saídas (quali/dados/):
  features_binario.csv.gz       uma linha por (base, conjunto de lotes, lote)
  features_importancia.csv      importância média por (base, conjunto, metacaracterística)

Uso: python features_prevalencia.py [--workers N]
"""
import argparse
import os
import sys
import warnings
from concurrent.futures import ProcessPoolExecutor

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"

import numpy as np
import pandas as pd

import config as C

warnings.filterwarnings("ignore")
sys.path.insert(0, C.EXP)

# nomes legíveis das metacaracterísticas no binário (C = 2)
NOMES = {
    "momentos": [f"{m}_s{c}" for c in (0, 1) for m in ("media", "var", "assim", "curt")],
    "emq1": ["em_p0", "em_p1", "em_desloc", "em_iter"],
    "sens": ([f"sen_d{d}_p{c}" for d in ("-20", "-10", "+10", "+20") for c in (0, 1)]
             + [f"sen_metade{h}_p{c}" for h in (1, 2) for c in (0, 1)]
             + ["sen_base_p0", "sen_base_p1", "sen_desvio_medio", "sen_desvio_max", "sen_dif_metades"]),
}
ROTULO_VARIANTE = C.VARIANTES                       # momentos -> MOM etc.


def processar(ds, rep=0):
    import binario as B
    import metafeats as M
    from sklearn.model_selection import cross_val_predict, train_test_split
    from sklearn.preprocessing import StandardScaler

    rep_seed = B.SEED + rep
    np.random.seed(rep_seed)
    X, y = B.get_data(ds)
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.3, random_state=rep_seed, stratify=y)
    sc = StandardScaler().fit(Xtr)
    Xtr, Xte = sc.transform(Xtr), sc.transform(Xte)
    rng = np.random.default_rng(rep_seed)
    teste = list(B.artificial_prevalence_batches(Xte, yte, 2, B.N_TEST_BATCHES, B.BATCH_SIZE, rng))
    # lotes de calibração como no exp_056 (prevalência uniforme em [0, 1], independente do teste)
    sys.path.insert(0, C.EXP056)
    from mrq import lotes_uniformes
    rng_cal = np.random.default_rng(rep_seed + B.CALIB_SEED_OFFSET)
    cal = list(lotes_uniformes(ytr, len(teste), B.BATCH_SIZE, rng_cal))
    clf = B.make_clf(rep_seed).fit(Xtr, ytr)
    S_te = clf.predict_proba(Xte)
    oof = cross_val_predict(B.make_clf(rep_seed), Xtr, ytr, cv=B.n_folds(ytr), method="predict_proba")

    linhas, imp = [], []
    for conj, lotes, S in (("calibracao", cal, oof), ("teste", teste, S_te)):
        idx = [i for i, _ in lotes]
        prev = np.array([p[1] for _, p in lotes])
        cols = {"dataset": ds, "conjunto": conj, "lote": np.arange(len(idx)), "prev": prev,
                "prev_grade": np.round(prev * 20) / 20}          # faixa de 0,05 (agrupamento)
        mats = {}
        for g in ("momentos", "emq1", "sens"):
            mats[g] = np.nan_to_num(M.matriz_grupo(S, idx, 2, g, ref=oof, ref_y=ytr),
                                    nan=0.0, posinf=1e6, neginf=-1e6)
            for j, nome in enumerate(NOMES[g]):
                cols[nome] = mats[g][:, j]
        linhas.append(pd.DataFrame(cols))
        if conj == "calibracao":
            R = np.array([p for _, p in lotes])
            for g in ("momentos", "emq1", "sens"):
                F = StandardScaler().fit_transform(mats[g])
                rf = B.REGRESSORS["rf"](rep_seed).fit(F, R)
                for nome, v in zip(NOMES[g], rf.feature_importances_):
                    imp.append({"dataset": ds, "variante": ROTULO_VARIANTE[g], "feature": nome,
                                "importancia": v})
    return pd.concat(linhas), pd.DataFrame(imp)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=8)
    args = ap.parse_args()
    import binario as B
    out_f = os.path.join(C.DADOS, "features_binario.csv.gz")
    out_i = os.path.join(C.DADOS, "features_importancia.csv")
    with ProcessPoolExecutor(args.workers) as pool:
        res = list(pool.map(processar, B.UCI_BINARY_DATASETS))
    pd.concat([r[0] for r in res]).to_csv(out_f, index=False, float_format="%.6g")
    pd.concat([r[1] for r in res]).to_csv(out_i, index=False, float_format="%.6g")
    print(f"salvo {out_f} e {out_i}")


if __name__ == "__main__":
    main()
