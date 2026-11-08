"""
MoSS base por (nº de classes, assinatura de grupos intrínsecos) — exp_053.

Mesmas curvas sintéticas do exp_046/exp_048 e o mesmo RandomForestRegressor
(300 árvores, random_state=42), só muda o extrator de features. A assinatura é
a lista de grupos INTRÍNSECOS da variante (ver metafeats.py): o grupo drift é
relativo aos scores OOF do treino, que não existem nas curvas sintéticas, e
por isso nunca entra no MoSS.

    python moss53.py --classes 2
    python moss53.py --todas --workers 6
"""
import argparse
import os
import pickle
import time
import warnings

import numpy as np
from sklearn.ensemble import RandomForestRegressor

import metafeats as M

warnings.filterwarnings("ignore")

SEED = 42
N_TREES = 300
HERE = os.path.dirname(os.path.abspath(__file__))
CACHE_DIR = os.path.join(HERE, "moss_cache")
MOSS_BINARY_PKL = "/var/new_homes/julio/mestrado/mestrado-dyssyn/datasets/moss/lite/moss_binario_lite.pkl"
MOSS_MULTI_DIR = "/var/new_homes/julio/mestrado/mestrado-dyssyn/datasets/moss/multiclass"

ASSINATURAS = sorted({a for v in M.VARIANTES
                      if (a := M.assinatura_intrinseca(v)) is not None})


def _curvas_pkl(C):
    return (MOSS_BINARY_PKL if C == 2
            else os.path.join(MOSS_MULTI_DIR, f"moss_d500_lite_{C}.pkl"))


def _path(C, assinatura):
    return os.path.join(CACHE_DIR, f"moss_{assinatura}_{C}.pkl")


def treinar(C, assinatura, n_jobs=-1):
    path = _path(C, assinatura)
    if os.path.exists(path):
        with open(path, "rb") as f:
            return pickle.load(f)
    alt = os.path.join(os.path.dirname(HERE), "exp_052 (metafeatures)", "moss_cache",
                       f"moss_{assinatura}_{C}.pkl")
    if os.path.exists(alt):
        with open(alt, "rb") as f:
            return pickle.load(f)
    src = _curvas_pkl(C)
    if not os.path.exists(src):
        return None
    with open(src, "rb") as f:
        sinteticas = pickle.load(f)
    grupos = assinatura.split("+")
    X, y = [], []
    for (alpha_prev, _), curvas in sinteticas.items():
        for scores in curvas:
            X.append(np.concatenate([M.extrair_grupo(scores, C, g) for g in grupos]))
            y.append(list(alpha_prev))
    model = RandomForestRegressor(n_estimators=N_TREES, n_jobs=n_jobs,
                                  random_state=SEED, min_samples_leaf=2)
    model.fit(np.array(X), np.array(y))
    model.n_jobs = 1
    os.makedirs(CACHE_DIR, exist_ok=True)
    tmp = path + f".tmp{os.getpid()}"
    with open(tmp, "wb") as f:
        pickle.dump(model, f, protocol=pickle.HIGHEST_PROTOCOL)
    os.replace(tmp, path)
    return model


CACHE_52 = os.path.join(os.path.dirname(HERE), "exp_052 (metafeatures)", "moss_cache")


def carregar(C, assinatura):
    path = _path(C, assinatura)
    if not os.path.exists(path):
        # os grupos momentos/quantis/decisao são idênticos aos do exp_052:
        # o MoSS dessas assinaturas já está treinado lá (mesma semente)
        alt = os.path.join(CACHE_52, f"moss_{assinatura}_{C}.pkl")
        if os.path.exists(alt):
            with open(alt, "rb") as f:
                return pickle.load(f)
        return treinar(C, assinatura, n_jobs=1)
    with open(path, "rb") as f:
        return pickle.load(f)


def _job(a):
    C, s = a
    t = time.time()
    ok = treinar(C, s, n_jobs=4) is not None
    return C, s, ok, time.time() - t


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--classes", nargs="*", type=int, default=None)
    ap.add_argument("--todas", action="store_true")
    ap.add_argument("--workers", type=int, default=4)
    args = ap.parse_args()
    cs = list(args.classes or [])
    if args.todas:
        for f in os.listdir(MOSS_MULTI_DIR):
            if f.startswith("moss_d500_lite_") and f.endswith(".pkl"):
                cs.append(int(f[len("moss_d500_lite_"):-len(".pkl")]))
    cs = sorted(set(cs))
    jobs = [(C, s) for C in cs for s in ASSINATURAS if not os.path.exists(_path(C, s))]
    print(f"MoSS a treinar: {len(jobs)} | assinaturas: {ASSINATURAS}", flush=True)
    if not jobs:
        return
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        for C, s, ok, dt in pool.map(_job, jobs):
            print(f"   {'✅' if ok else '⚠️'} C={C} {s} ({dt / 60:.1f} min)", flush=True)


if __name__ == "__main__":
    main()
