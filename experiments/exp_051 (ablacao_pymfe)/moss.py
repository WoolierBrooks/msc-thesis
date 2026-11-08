"""
MoSS base por (nº de classes, variante de features) — exp_051.

O MoSS base é um RandomForestRegressor que mapeia as metafeatures de uma curva
sintética na prevalência que a gerou. Como a ablação troca o extrator de
features, o MoSS precisa ser retreinado por variante: usar o MoSS das 4
features por classe e só trocar as features do calibrador testaria metade da
pipeline. As curvas sintéticas são as mesmas do exp_046/exp_048
(moss_binario_lite.pkl e moss_d500_lite_<C>.pkl), e o random_state é o mesmo
(SEED=42), então a variante "atual" reproduz o MoSS desses experimentos.

Cache em moss_cache/moss_<variante>_<C>.pkl. Pré-treinar com
    python moss.py --classes 2            # binário
    python moss.py --todas --workers 8    # todos os C do multiclasse
antes de abrir o pool dos experimentos (vários workers treinando o mesmo MoSS
ao mesmo tempo é desperdício puro).
"""
import argparse
import os
import pickle
import time
import warnings

import numpy as np
from sklearn.ensemble import RandomForestRegressor

import feats

warnings.filterwarnings("ignore")

SEED = 42
N_TREES = 300
HERE = os.path.dirname(os.path.abspath(__file__))
CACHE_DIR = os.path.join(HERE, "moss_cache")
MOSS_BINARY_PKL = "/var/new_homes/julio/mestrado/mestrado-dyssyn/datasets/moss/lite/moss_binario_lite.pkl"
MOSS_MULTI_DIR = "/var/new_homes/julio/mestrado/mestrado-dyssyn/datasets/moss/multiclass"


def _curvas_pkl(C):
    return (MOSS_BINARY_PKL if C == 2
            else os.path.join(MOSS_MULTI_DIR, f"moss_d500_lite_{C}.pkl"))


def _path(C, variante):
    return os.path.join(CACHE_DIR, f"moss_{variante}_{C}.pkl")


def treinar(C, variante, n_jobs=-1):
    """Treina (ou carrega do cache) o MoSS base de (C, variante)."""
    path = _path(C, variante)
    if os.path.exists(path):
        with open(path, "rb") as f:
            return pickle.load(f)
    src = _curvas_pkl(C)
    if not os.path.exists(src):
        return None
    with open(src, "rb") as f:
        sinteticas = pickle.load(f)
    X, y = [], []
    for (alpha_prev, _), curvas in sinteticas.items():
        for scores in curvas:
            X.append(feats.extrair(scores, C, variante))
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


def carregar(C, variante):
    path = _path(C, variante)
    if not os.path.exists(path):
        return treinar(C, variante, n_jobs=1)
    with open(path, "rb") as f:
        return pickle.load(f)


def _job(args):
    C, v = args
    t = time.time()
    ok = treinar(C, v, n_jobs=4) is not None
    return C, v, ok, time.time() - t


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--classes", nargs="*", type=int, default=None)
    ap.add_argument("--todas", action="store_true", help="todos os C com pkl de curvas")
    ap.add_argument("--workers", type=int, default=4)
    args = ap.parse_args()

    cs = list(args.classes or [])
    if args.todas:
        for f in os.listdir(MOSS_MULTI_DIR):
            if f.startswith("moss_d500_lite_") and f.endswith(".pkl"):
                cs.append(int(f[len("moss_d500_lite_"):-len(".pkl")]))
    cs = sorted(set(cs))
    jobs = [(C, v) for C in cs for v in feats.VARIANTES if not os.path.exists(_path(C, v))]
    print(f"MoSS a treinar: {len(jobs)} (C: {cs})", flush=True)
    if not jobs:
        return
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        for C, v, ok, dt in pool.map(_job, jobs):
            print(f"   {'✅' if ok else '⚠️ sem pkl'} C={C} {v} ({dt / 60:.1f} min)", flush=True)


if __name__ == "__main__":
    main()
