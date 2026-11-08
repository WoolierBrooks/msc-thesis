"""
MoSS base por (nº de classes, assinatura de grupos intrínsecos) — exp_054.

O MoSS base é um RandomForestRegressor que mapeia as metafeatures de uma curva
sintética na prevalência que a gerou. Como a ablação troca o extrator, o MoSS
é retreinado por assinatura; o random_state é o mesmo dos exp_046/048/052/053
(SEED=42), então a assinatura "momentos" reproduz o MoSS daqueles
experimentos.

No exp_054 os grupos intrínsecos são só três (momentos, quantis, decisao), de
modo que há no máximo 3 assinaturas por nº de classes — bem menos que as 15
do exp_053, cujo multiclasse travou tentando treinar 270 MoSS em série dentro
do processo principal.

Caminhos (portável entre máquinas)
----------------------------------
As curvas sintéticas são procuradas, nesta ordem:
  1. variável de ambiente MOSS_BINARIO_PKL (binário) / MOSS_MULTI_DIR (multi)
  2. <raiz do repositório>/datasets/moss/lite/moss_binario_lite.pkl
     <raiz do repositório>/datasets/moss/multiclass/
O arquivo binário vem por Git LFS: rode `git lfs pull` na máquina nova.

Uso
---
    python moss54.py --classes 2            # binário (o que este exp usa)
    python moss54.py --todas --workers 6    # todos os C do multiclasse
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
RAIZ = os.path.dirname(os.path.dirname(HERE))          # .../mestrado-dyssyn
CACHE_DIR = os.path.join(HERE, "moss_cache")

MOSS_BINARIO_PKL = os.environ.get(
    "MOSS_BINARIO_PKL",
    os.path.join(RAIZ, "datasets", "moss", "lite", "moss_binario_lite.pkl"))
MOSS_MULTI_DIR = os.environ.get(
    "MOSS_MULTI_DIR", os.path.join(RAIZ, "datasets", "moss", "multiclass"))

# assinaturas efetivamente usadas pelas variantes do metafeats.py
ASSINATURAS = sorted({a for v in M.VARIANTES
                      if (a := M.assinatura_intrinseca(v)) is not None})


def _curvas_pkl(C):
    return (MOSS_BINARIO_PKL if C == 2
            else os.path.join(MOSS_MULTI_DIR, f"moss_d500_lite_{C}.pkl"))


def _path(C, assinatura):
    return os.path.join(CACHE_DIR, f"moss_{assinatura}_{C}.pkl")


def treinar(C, assinatura, n_jobs=-1):
    path = _path(C, assinatura)
    if os.path.exists(path):
        with open(path, "rb") as f:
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


def carregar(C, assinatura):
    path = _path(C, assinatura)
    if not os.path.exists(path):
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
    ap.add_argument("--classes", nargs="*", type=int, default=[2])
    ap.add_argument("--todas", action="store_true")
    ap.add_argument("--workers", type=int, default=3)
    args = ap.parse_args()
    cs = list(args.classes or [])
    if args.todas and os.path.isdir(MOSS_MULTI_DIR):
        for f in os.listdir(MOSS_MULTI_DIR):
            if f.startswith("moss_d500_lite_") and f.endswith(".pkl"):
                cs.append(int(f[len("moss_d500_lite_"):-len(".pkl")]))
    cs = sorted(set(cs))
    jobs = [(C, s) for C in cs for s in ASSINATURAS if not os.path.exists(_path(C, s))]
    print(f"MoSS a treinar: {len(jobs)} | assinaturas: {ASSINATURAS}", flush=True)
    if not jobs:
        print("tudo em cache.", flush=True)
        return
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        for C, s, ok, dt in pool.map(_job, jobs):
            print(f"   {'✅' if ok else '⚠️ sem curvas'} C={C} {s} ({dt / 60:.1f} min)",
                  flush=True)


if __name__ == "__main__":
    main()
