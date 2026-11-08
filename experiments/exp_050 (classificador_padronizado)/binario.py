"""
Experimento 50 (qualificação) — binário.

Rerun do regime "oráculo" do exp_046 (30 datasets binários UCI do QuaPy,
30 repetições, 1000 batches de calibração e 1008 batches de teste APP de 500
instâncias, grade de 21 prevalências) SEM HistNetQ/DeepSets e com UM ÚNICO
classificador base para todos os modelos, escolhido por --clf:

  --clf rf   RandomForestClassifier(n_estimators=300, random_state=semente da rep)
  --clf lr   LogisticRegression(max_iter=1000, random_state=semente da rep)
             (sem class_weight="balanced", que o exp_046 usava nas baselines:
             o balanceamento distorce as posteriores usadas por PCC/EMQ)

No exp_046 as baselines usavam LogisticRegression(balanced) e o SMQ/NoSyn
usavam RandomForest. Aqui todos usam o mesmo classificador:
  - CC, PCC, EMQ: classificador ajustado no treino completo;
  - ACC, PACC, DyS, KDEyML: val_split=k (k = min(5, menor classe)), ou seja,
    cross_val_predict para estimar o ajuste + refit no treino completo;
  - SMQ/NoSyn: scores de teste do classificador ajustado no treino completo,
    scores de calibração OOF com cross_val_predict(cv=k).
Com random_state fixo, RF e LR são determinísticas, então o classificador
final é o mesmo modelo ajustado em todos os métodos; uma checagem por tarefa
compara as predições e registra no log se alguma diferir.

Métodos: CC, PCC, ACC, PACC, EMQ, DyS, KDEyML (QuaPy),
         smq_base, smq_iso, smq_rf, smq_et, smq_gbr,
         nosyn_rf, nosyn_et, nosyn_gbr.
SMQ/NoSyn seguem o exp_046 (llp_vs_quantification.py / run_nosyn.py):
MoSS base = RandomForestRegressor nas curvas sintéticas binárias
(moss_binario_lite.pkl); smq_* = regressor sobre [pred do MoSS | 8
metafeatures], nosyn_* = regressor só nas metafeatures, ambos com
StandardScaler; smq_iso = isotônica sobre a saída do MoSS.

Saída: results_binario_<clf>.csv, uma linha por (dataset, repetição, modelo,
batch) com AE em "erro" e as prevalências da classe 1 (real e prevista).

Uso
---
    python binario.py --clf rf --workers 16
    python binario.py --clf lr --datasets iris.1 --reps 1 --output teste.csv
Tem resume por (dataset, repetição).
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
           "NUMEXPR_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[_v] = "1"

import argparse
import functools
import pickle
import sys
import time
import traceback
import warnings
from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, wait

import numpy as np
import pandas as pd
import quapy as qp
from quapy.method.aggregative import CC, PCC, ACC, PACC, EMQ, DyS, KDEyML
from scipy.stats import kurtosis, skew
from sklearn.ensemble import (ExtraTreesRegressor, GradientBoostingRegressor,
                              RandomForestClassifier, RandomForestRegressor)
from sklearn.isotonic import IsotonicRegression
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_predict, train_test_split
from sklearn.multioutput import MultiOutputRegressor
from sklearn.preprocessing import StandardScaler

print = functools.partial(print, flush=True)
warnings.filterwarnings("ignore")

# ============================================================
# CONFIG (igual ao exp_046)
# ============================================================

SEED = 42
HERE = os.path.dirname(os.path.abspath(__file__))
N_REPETITIONS = 30
N_CALIB_BATCHES = 1000
N_TEST_BATCHES = 1000                # -> 1008 com a grade de 21 pontos
BATCH_SIZE = 500
N_TREES = 300
N_JOBS = 1                           # paralelismo é entre tarefas
CALIB_SEED_OFFSET = 1_000_000        # rng próprio dos batches de calibração

MOSS_BINARY_PKL = "/var/new_homes/julio/mestrado/mestrado-dyssyn/datasets/moss/lite/moss_binario_lite.pkl"
MOSS_CACHE = os.path.join(HERE, "moss_cache", "moss_base_2.pkl")

UCI_BINARY_DATASETS = [
    "balance.1", "balance.3", "breast-cancer", "cmc.1", "cmc.2", "cmc.3",
    "ctg.1", "ctg.2", "ctg.3", "german", "haberman", "ionosphere",
    "iris.1", "iris.2", "iris.3", "mammographic", "pageblocks.5",
    "semeion", "sonar", "spambase", "spectf", "tictactoe", "transfusion",
    "wdbc", "wine.1", "wine.2", "wine.3", "wine-q-red", "wine-q-white",
    "yeast",
]

BASELINES = {"CC": CC, "PCC": PCC, "ACC": ACC, "PACC": PACC,
             "EMQ": EMQ, "DyS": DyS, "KDEyML": KDEyML}
NEEDS_VAL_SPLIT = {"ACC", "PACC", "DyS", "KDEyML"}

# ============================================================
# CLASSIFICADOR BASE (único)
# ============================================================


def make_clf(seed, kind):
    if kind == "rf":
        return RandomForestClassifier(n_estimators=N_TREES, n_jobs=N_JOBS, random_state=seed)
    if kind == "lr":
        return LogisticRegression(max_iter=1000, random_state=seed)
    raise ValueError(kind)


def n_folds(ytr):
    return int(max(2, min(5, np.bincount(ytr).min())))


def fit_baseline(name, Xtr, ytr, seed, kind):
    cls = BASELINES[name]
    if name in NEEDS_VAL_SPLIT:
        model = cls(classifier=make_clf(seed, kind), val_split=n_folds(ytr))
    else:
        model = cls(classifier=make_clf(seed, kind))
    return model.fit(Xtr, ytr)

# ============================================================
# BATCHES APP (idêntico ao exp_046)
# ============================================================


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

# ============================================================
# SMQ / NoSyn (exp_046)
# ============================================================


def baseline_features(scores_matrix, n_classes=2):
    feats = []
    for c in range(scores_matrix.shape[1]):
        s = scores_matrix[:, c]
        feats.extend([np.mean(s), np.var(s), skew(s), kurtosis(s)])
    total = 4 * n_classes
    if len(feats) < total:
        feats.extend([0] * (total - len(feats)))
    return np.nan_to_num(np.array(feats[:total]), nan=0.0, posinf=0.0, neginf=0.0)


def safe_rows(P):
    P = np.nan_to_num(np.atleast_2d(np.asarray(P, dtype=float))[:, :2], nan=0.0, posinf=0.0, neginf=0.0)
    P = np.clip(P, 0, 1)
    s = P.sum(axis=1, keepdims=True)
    return np.where(s > 0, P / np.where(s > 0, s, 1), 0.5)


REGRESSORS = {
    "rf": lambda seed: RandomForestRegressor(n_estimators=N_TREES, n_jobs=N_JOBS,
                                             random_state=seed, min_samples_leaf=2),
    "et": lambda seed: ExtraTreesRegressor(n_estimators=N_TREES, n_jobs=N_JOBS,
                                           random_state=seed, min_samples_leaf=2),
    "gbr": lambda seed: MultiOutputRegressor(
        GradientBoostingRegressor(n_estimators=200, random_state=seed), n_jobs=N_JOBS),
}


def load_moss():
    """MoSS base binário (exp_046): treinado uma vez e guardado em moss_cache/."""
    if os.path.exists(MOSS_CACHE):
        with open(MOSS_CACHE, "rb") as f:
            return pickle.load(f)
    with open(MOSS_BINARY_PKL, "rb") as f:
        synthetic = pickle.load(f)
    X_m, y_m = [], []
    for (alpha_prev, _), curves in synthetic.items():
        for scores_matrix in curves:
            X_m.append(baseline_features(scores_matrix, 2))
            y_m.append(list(alpha_prev))
    model = RandomForestRegressor(n_estimators=N_TREES, n_jobs=-1, random_state=SEED,
                                  min_samples_leaf=2).fit(np.array(X_m), np.array(y_m))
    model.n_jobs = 1
    os.makedirs(os.path.dirname(MOSS_CACHE), exist_ok=True)
    tmp = MOSS_CACHE + f".tmp{os.getpid()}"
    with open(tmp, "wb") as f:
        pickle.dump(model, f, protocol=pickle.HIGHEST_PROTOCOL)
    os.replace(tmp, MOSS_CACHE)
    return model


def features_for_batches(scores, batches_idx):
    return np.array([baseline_features(scores[i], 2) for i in batches_idx])

# ============================================================
# UMA TAREFA = (dataset, repetição)
# ============================================================

_MOSS = None
_DATA = {}


def get_data(ds):
    if ds not in _DATA:
        d = qp.datasets.fetch_UCIBinaryDataset(ds, verbose=False)
        train, test = d.train_test
        X = np.vstack([train.instances, test.instances])
        y = np.concatenate([train.labels, test.labels]).astype(int)
        _DATA.clear()
        _DATA[ds] = (X, y)
    return _DATA[ds]


def run_task(ds, rep, kind):
    global _MOSS
    t0 = time.perf_counter()
    if _MOSS is None:
        _MOSS = load_moss()
    moss = _MOSS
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

    preds = {}

    # ---------------- baselines QuaPy ----------------
    trained = {}
    for name in BASELINES:
        try:
            model = fit_baseline(name, Xtr, ytr, rep_seed, kind)
            trained[name] = model
            preds[name] = safe_rows([model.quantify(Xte[i]) for i in test_idx])
        except Exception as e:
            log.append(f"❌ {name}: {e!r}")

    # ---------------- classificador do SMQ/NoSyn ----------------
    clf = make_clf(rep_seed, kind).fit(Xtr, ytr)
    S_te = clf.predict_proba(Xte)
    for name, model in trained.items():
        if not np.array_equal(model.classifier.predict_proba(Xte), S_te):
            log.append(f"⚠️ classificador de {name} difere do classificador do SMQ")

    k = n_folds(ytr)
    oof = cross_val_predict(make_clf(rep_seed, kind), Xtr, ytr, cv=k,
                            method="predict_proba", n_jobs=N_JOBS)

    rng_cal = np.random.default_rng(rep_seed + CALIB_SEED_OFFSET)
    cal = list(artificial_prevalence_batches(Xtr, ytr, 2, N_CALIB_BATCHES, BATCH_SIZE, rng_cal))
    F_cal = features_for_batches(oof, [i for i, _ in cal])
    R_cal = np.array([p for _, p in cal])
    base_cal = safe_rows(moss.predict(F_cal))

    F_te = features_for_batches(S_te, test_idx)
    base_te = safe_rows(moss.predict(F_te))
    preds["smq_base"] = base_te

    iso = [IsotonicRegression(y_min=0.0, y_max=1.0, increasing="auto", out_of_bounds="clip")
           .fit(base_cal[:, c], R_cal[:, c]) for c in range(2)]
    preds["smq_iso"] = safe_rows(np.column_stack([iso[c].predict(base_te[:, c]) for c in range(2)]))

    X_smq = np.hstack([base_cal, F_cal])
    sc_smq = StandardScaler().fit(X_smq)
    Xs_te = sc_smq.transform(np.hstack([base_te, F_te]))
    sc_ns = StandardScaler().fit(F_cal)
    Xn_te = sc_ns.transform(F_te)
    for n, factory in REGRESSORS.items():
        m = factory(rep_seed).fit(sc_smq.transform(X_smq), R_cal)
        preds[f"smq_{n}"] = safe_rows(m.predict(Xs_te))
        m = factory(rep_seed).fit(sc_ns.transform(F_cal), R_cal)
        preds[f"nosyn_{n}"] = safe_rows(m.predict(Xn_te))

    names = list(preds)
    nb = len(test_idx)
    df = pd.DataFrame({
        "dataset": ds,
        "repetition": rep + 1,
        "modelo": np.repeat(names, nb),
        "n_classes_original": 2,
        "batch": np.tile(np.arange(nb), len(names)),
        "prev_real": np.tile(P_real[:, 1], len(names)),
        "prev_pred": np.concatenate([preds[n][:, 1] for n in names]),
        "erro": np.concatenate([np.abs(preds[n] - P_real).mean(axis=1) for n in names]),
    })
    return ds, rep, df, log, time.perf_counter() - t0

# ============================================================
# AGENDADOR
# ============================================================


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--clf", choices=["rf", "lr"], required=True)
    ap.add_argument("--workers", type=int, default=os.cpu_count() or 1)
    ap.add_argument("--datasets", nargs="*", default=None)
    ap.add_argument("--reps", type=int, default=None)
    ap.add_argument("--output", default=None)
    args = ap.parse_args()
    out_csv = args.output or os.path.join(HERE, f"results_binario_{args.clf}.csv")
    t_start = time.perf_counter()

    datasets = [d for d in UCI_BINARY_DATASETS if not args.datasets or d in args.datasets]
    n_reps = args.reps or N_REPETITIONS
    for ds in datasets:                       # baixa/cacheia antes de abrir o pool
        qp.datasets.fetch_UCIBinaryDataset(ds, verbose=False)
    load_moss()

    done = set()
    if os.path.exists(out_csv):
        d = pd.read_csv(out_csv, usecols=["dataset", "repetition"])
        done = set(zip(d["dataset"], d["repetition"]))
    pend = [(ds, r) for ds in datasets for r in range(n_reps) if (ds, r + 1) not in done]
    print(f"Tarefas pendentes: {len(pend)} (já feitas: {len(done)}) | workers: {args.workers} | "
          f"clf: {args.clf} | saída: {out_csv}")

    header = not os.path.exists(out_csv)
    n_done, n_fail, total = 0, 0, len(pend)
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        futs = {pool.submit(run_task, ds, r, args.clf): (ds, r) for ds, r in pend}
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
                print(f"✅ [{n_done}/{total}] {ds} rep {r + 1} ({df['modelo'].nunique()} modelos, "
                      f"{dt:.0f} s) | decorrido {(time.perf_counter() - t_start) / 3600:.2f} h")
    print(f"\n🏁 Concluído em {(time.perf_counter() - t_start) / 3600:.2f} h; falhas: {n_fail}")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        print(traceback.format_exc())
        sys.exit(1)
