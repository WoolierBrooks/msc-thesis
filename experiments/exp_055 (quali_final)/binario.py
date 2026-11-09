"""
Experimento 55 — experimento FINAL da qualificação, parte binária.

Protocolo IDÊNTICO ao exp_050/052/053/054 binário (mesmas sementes, mesmos
batches, mesmo classificador base), portanto pareado com eles:

  30 datasets binários UCI do QuaPy, 30 repetições, split 70/30 estratificado
  com semente 42+rep, StandardScaler, LogisticRegression(max_iter=1000,
  random_state=semente) como classificador base de TODOS os modelos, scores
  OOF por cross_val_predict (k = min(5, menor classe)), 1000 batches APP de
  calibração e 1008 de teste (grade de 21 prevalências, 500 instâncias);
  rng do teste = rep_seed, rng da calibração = rep_seed + 1_000_000.

Modelos
-------
  NoSyn (regressor sobre metafeatures dos batches de calibração):
      nosyn_{rf,et,gbr} x variante {momentos (= as 4 metafeatures originais,
      4MF), sens, emq1}                                  -> 9 modelos
  Baselines (QuaPy, mesma configuração do exp_050):
      CC, PCC, ACC, PACC, EMQ, DyS, KDEyML              -> 7
      EMQ_BCTS: EMQ com calibração BCTS (abstention), val_split=k,
      exact_train_prev=True                             -> 1 (novo)

Saída: results_binario_lr.csv — uma linha por (dataset, repetição, modelo,
variante, batch); baselines têm variante "-". AE do batch em "erro".

Uso
---
    python binario.py --workers 32
    python binario.py --datasets iris.1 --reps 1 --workers 1 --output teste.csv
Tem resume por (dataset, repetição).
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
           "NUMEXPR_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[_v] = "1"

import argparse
import functools
import sys
import time
import traceback
import warnings
from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, wait

import numpy as np
import pandas as pd
from sklearn.ensemble import (ExtraTreesRegressor, GradientBoostingRegressor,
                              RandomForestRegressor)
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_predict, train_test_split
from sklearn.multioutput import MultiOutputRegressor
from sklearn.preprocessing import StandardScaler

import metafeats as M

print = functools.partial(print, flush=True)
warnings.filterwarnings("ignore")

HERE = os.path.dirname(os.path.abspath(__file__))

SEED = 42
N_REPETITIONS = 30
N_CALIB_BATCHES = 1000
N_TEST_BATCHES = 1000             # -> 1008 com a grade de 21 pontos
BATCH_SIZE = 500
N_TREES = 300
N_JOBS = 1
CALIB_SEED_OFFSET = 1_000_000
C_BIN = 2

UCI_BINARY_DATASETS = [
    "balance.1", "balance.3", "breast-cancer", "cmc.1", "cmc.2", "cmc.3",
    "ctg.1", "ctg.2", "ctg.3", "german", "haberman", "ionosphere",
    "iris.1", "iris.2", "iris.3", "mammographic", "pageblocks.5",
    "semeion", "sonar", "spambase", "spectf", "tictactoe", "transfusion",
    "wdbc", "wine.1", "wine.2", "wine.3", "wine-q-red", "wine-q-white",
    "yeast",
]

VARIANTES = ("momentos", "sens", "emq1")
GRUPOS = tuple(sorted({g for v in VARIANTES for g in M.VARIANTES[v]}))

REGRESSORS = {
    "rf": lambda seed: RandomForestRegressor(n_estimators=N_TREES, n_jobs=N_JOBS,
                                             random_state=seed, min_samples_leaf=2),
    "et": lambda seed: ExtraTreesRegressor(n_estimators=N_TREES, n_jobs=N_JOBS,
                                           random_state=seed, min_samples_leaf=2),
    "gbr": lambda seed: MultiOutputRegressor(
        GradientBoostingRegressor(n_estimators=200, random_state=seed), n_jobs=N_JOBS),
}

BASELINES = ("CC", "PCC", "ACC", "PACC", "EMQ", "EMQ_BCTS", "DyS", "KDEyML")
NEEDS_VAL_SPLIT = {"ACC", "PACC", "DyS", "KDEyML"}


def make_clf(seed):
    return LogisticRegression(max_iter=1000, random_state=seed)


def n_folds(ytr):
    return int(max(2, min(5, np.bincount(ytr).min())))


def fit_baseline(name, Xtr, ytr, seed):
    from quapy.method.aggregative import ACC, CC, EMQ, PACC, PCC, DyS, KDEyML
    cls = {"CC": CC, "PCC": PCC, "ACC": ACC, "PACC": PACC, "EMQ": EMQ,
           "DyS": DyS, "KDEyML": KDEyML}
    if name == "EMQ_BCTS":
        model = EMQ(classifier=make_clf(seed), val_split=n_folds(ytr), calib="bcts",
                    exact_train_prev=True, on_calib_error="backup")
    elif name in NEEDS_VAL_SPLIT:
        model = cls[name](classifier=make_clf(seed), val_split=n_folds(ytr))
    else:
        model = cls[name](classifier=make_clf(seed))
    return model.fit(Xtr, ytr)


def artificial_prevalence_batches(X, y, n_classes, n_batches, batch_size, rng,
                                  n_prevalences=21, min_prev=0.0, max_prev=1.0):
    classes = np.arange(n_classes)
    idx_by_class = [np.where(y == c)[0] for c in classes]
    grid = np.linspace(min_prev, max_prev, n_prevalences)
    repeats_per_bin = max(1, round(n_batches / n_prevalences))
    for p1 in grid:
        for _ in range(repeats_per_bin):
            p_target = np.array([1 - p1, p1])
            counts = np.floor(p_target * batch_size).astype(int)
            counts[np.argmax(counts)] += batch_size - counts.sum()
            batch_idx = []
            for c, cnt in zip(classes, counts):
                if cnt <= 0 or len(idx_by_class[c]) == 0:
                    continue
                batch_idx.append(rng.choice(idx_by_class[c], size=cnt, replace=True))
            if not batch_idx:
                continue
            batch_idx = np.concatenate(batch_idx)
            rng.shuffle(batch_idx)
            yield batch_idx, counts / counts.sum()


def safe_rows(P):
    P = np.nan_to_num(np.atleast_2d(np.asarray(P, dtype=float))[:, :C_BIN],
                      nan=0.0, posinf=0.0, neginf=0.0)
    P = np.clip(P, 0, 1)
    s = P.sum(axis=1, keepdims=True)
    return np.where(s > 0, P / np.where(s > 0, s, 1), 0.5)


_DATA = {}


def get_data(ds):
    if ds not in _DATA:
        import quapy as qp
        d = qp.datasets.fetch_UCIBinaryDataset(ds, verbose=False)
        train, test = d.train_test
        X = np.vstack([train.instances, test.instances])
        y = np.concatenate([train.labels, test.labels]).astype(int)
        _DATA.clear()
        _DATA[ds] = (X, y)
    return _DATA[ds]


def run_task(ds, rep):
    t0 = time.perf_counter()
    rep_seed = SEED + rep
    np.random.seed(rep_seed)
    X_all, y_all = get_data(ds)
    Xtr, Xte, ytr, yte = train_test_split(X_all, y_all, test_size=0.3,
                                          random_state=rep_seed, stratify=y_all)
    sc = StandardScaler().fit(Xtr)
    Xtr, Xte = sc.transform(Xtr), sc.transform(Xte)
    log = []

    rng = np.random.default_rng(rep_seed)
    test = list(artificial_prevalence_batches(Xte, yte, 2, N_TEST_BATCHES, BATCH_SIZE, rng))
    test_idx = [i for i, _ in test]
    P_real = np.array([p for _, p in test])

    rng_cal = np.random.default_rng(rep_seed + CALIB_SEED_OFFSET)
    cal = list(artificial_prevalence_batches(Xtr, ytr, 2, N_CALIB_BATCHES, BATCH_SIZE, rng_cal))
    cal_idx = [i for i, _ in cal]
    R_cal = np.array([p for _, p in cal])

    preds = {}
    # ---------------- baselines ----------------
    for name in BASELINES:
        try:
            model = fit_baseline(name, Xtr, ytr, rep_seed)
            if name == "EMQ_BCTS" and getattr(model, "calibration_function", None) is None:
                log.append("⚠️ EMQ_BCTS: calibração falhou, caiu no backup (EMQ sem calibração)")
            preds[(name, "-")] = safe_rows([model.quantify(Xte[i]) for i in test_idx])
        except Exception as e:
            log.append(f"❌ {name}: {e!r}")

    # ---------------- NoSyn ----------------
    clf = make_clf(rep_seed).fit(Xtr, ytr)
    S_te = clf.predict_proba(Xte)
    oof = cross_val_predict(make_clf(rep_seed), Xtr, ytr, cv=n_folds(ytr),
                            method="predict_proba", n_jobs=N_JOBS)
    mats = {"cal": {}, "te": {}}
    for g in GRUPOS:
        mats["cal"][g] = M.matriz_grupo(oof, cal_idx, C_BIN, g, ref=oof, ref_y=ytr)
        mats["te"][g] = M.matriz_grupo(S_te, test_idx, C_BIN, g, ref=oof, ref_y=ytr)
    for v in VARIANTES:
        Fc = np.nan_to_num(M.montar(mats["cal"], v), nan=0.0, posinf=1e6, neginf=-1e6)
        Ft = np.nan_to_num(M.montar(mats["te"], v), nan=0.0, posinf=1e6, neginf=-1e6)
        sc_ns = StandardScaler().fit(Fc)
        Xn_cal, Xn_te = sc_ns.transform(Fc), sc_ns.transform(Ft)
        for n, factory in REGRESSORS.items():
            preds[(f"nosyn_{n}", v)] = safe_rows(
                factory(rep_seed).fit(Xn_cal, R_cal).predict(Xn_te))

    keys = list(preds)
    nb = len(test_idx)
    df = pd.DataFrame({
        "dataset": ds,
        "repetition": rep + 1,
        "modelo": np.repeat([k[0] for k in keys], nb),
        "variante": np.repeat([k[1] for k in keys], nb),
        "n_classes_original": C_BIN,
        "batch": np.tile(np.arange(nb), len(keys)),
        "prev_real": np.tile(P_real[:, 1], len(keys)),
        "prev_pred": np.concatenate([preds[k][:, 1] for k in keys]),
        "erro": np.concatenate([np.abs(preds[k] - P_real).mean(axis=1) for k in keys]),
    })
    return ds, rep, df, log, time.perf_counter() - t0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=os.cpu_count() or 1)
    ap.add_argument("--datasets", nargs="*", default=None)
    ap.add_argument("--reps", type=int, default=None)
    ap.add_argument("--output", default=None)
    args = ap.parse_args()
    out_csv = args.output or os.path.join(HERE, "results_binario_lr.csv")
    t_start = time.perf_counter()

    datasets = [d for d in UCI_BINARY_DATASETS if not args.datasets or d in args.datasets]
    n_reps = args.reps or N_REPETITIONS
    import quapy as qp
    for ds in datasets:
        qp.datasets.fetch_UCIBinaryDataset(ds, verbose=False)

    done = set()
    if os.path.exists(out_csv):
        d = pd.read_csv(out_csv, usecols=["dataset", "repetition"])
        done = set(zip(d["dataset"], d["repetition"]))
    tam = {ds: get_data(ds)[0].size for ds in datasets}
    _DATA.clear()
    pend = [(ds, r) for ds in datasets for r in range(n_reps) if (ds, r + 1) not in done]
    pend.sort(key=lambda t: (-tam[t[0]], t[0], t[1]))      # maiores primeiro: cauda curta
    print(f"Tarefas pendentes: {len(pend)} (já feitas: {len(done)}) | workers: {args.workers} | "
          f"modelos: {len(BASELINES)} baselines + {len(VARIANTES) * len(REGRESSORS)} nosyn | "
          f"saída: {out_csv}")

    header = not os.path.exists(out_csv)
    n_done, n_fail, total = 0, 0, len(pend)
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        futs = {pool.submit(run_task, ds, r): (ds, r) for ds, r in pend}
        while futs:
            finished, _ = wait(list(futs), return_when=FIRST_COMPLETED)
            for fut in finished:
                ds, r = futs.pop(fut)
                try:
                    _, _, df, log, dt = fut.result()
                except Exception as e:
                    n_fail += 1
                    print(f"❌ {ds} rep {r + 1}: {e!r}")
                    continue
                df.to_csv(out_csv, mode="a", header=header, index=False)
                header = False
                n_done += 1
                for line in log:
                    print(f"   {ds} rep {r + 1}: {line}")
                print(f"✅ [{n_done}/{total}] {ds} rep {r + 1} "
                      f"({df.groupby(['modelo', 'variante']).ngroups} modelos, {dt:.0f} s) | "
                      f"decorrido {(time.perf_counter() - t_start) / 3600:.2f} h")
    print(f"\n🏁 Concluído em {(time.perf_counter() - t_start) / 3600:.2f} h; falhas: {n_fail}")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        print(traceback.format_exc())
        sys.exit(1)
