"""
exp_056 (MRQ com calibração independente) — cópia do multiclasse.py do exp_055 (versão local2)
com DUAS mudanças: (1) o UPP da calibração usa random_state = semente + 1_000_000 (no exp_055
era a mesma semente do teste, e os vetores de prevalência coincidiam); (2) só as 9
configurações do MRQ rodam (as referências não usam os lotes de calibração e ficam as do exp_055).

Texto original do exp_055:
Experimento 55 — experimento FINAL da qualificação, parte multiclasse.

Protocolo IDÊNTICO ao multiclasse do exp_050/052/053/054 (pareado com eles):
40 datasets (24 QuaPy + 16 CSVs locais), 30 repetições, split 70/30
estratificado com random_state = 42 + rep, StandardScaler,
LogisticRegression(max_iter=1000, random_state=semente) como classificador
base de TODOS os modelos, 5-fold OOF, 1000 batches UPP de calibração e 1000
de teste com 500 instâncias (random_state do UPP = semente da repetição).

Modelos
-------
  NoSyn: nosyn_{rf,et,gbr} x {momentos (4MF), sens, emq1}   -> 9
  Baselines (mesma configuração do exp_050 multiclasse.py):
      EMQ       = quapy EMQ(calib=None, exact_train_prev=True)   (EMQ_QUAPY no 050)
      EMQ_BCTS  = quapy EMQ(calib="bcts", val_split=5, ...)      (EMQ_BCTS_QUAPY no 050)
      CC, PCC, AC, FM, KDEyML(bandwidth=0.1), PWK(n_neighbors=10) (mlquantify)
                                                            -> 8

Saída: results_multiclasse_lr.csv — (dataset, repetition, modelo, variante,
n_classes_original, batch, erro); baselines têm variante "-".

Uso
---
    python multiclasse.py --workers 32 --mem-gb 100
    python multiclasse.py --datasets cmc --reps 1 --workers 1 --output teste.csv
Tem resume por (dataset, repetição).
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
           "NUMEXPR_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[_v] = "1"

import argparse
import functools
import gc
import hashlib
import sys
import time
import traceback
import warnings
from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, wait
from concurrent.futures.process import BrokenProcessPool

import numpy as np
import pandas as pd
import psutil
from sklearn.ensemble import (ExtraTreesRegressor, GradientBoostingRegressor,
                              RandomForestRegressor)
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_predict, train_test_split
from sklearn.multioutput import MultiOutputRegressor
from sklearn.preprocessing import StandardScaler

from mlquantify.model_selection import UPP
from mlquantify.utils import get_prev_from_labels

import metafeats as M

print = functools.partial(print, flush=True)
warnings.filterwarnings("ignore")
import logging
logging.disable(logging.WARNING)

HERE = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(HERE))

SEED = 42
N_REPETITIONS = 30
CALIB_SEED_OFFSET = 1_000_000   # exp_056: calibração independente do teste
MODO = os.environ.get("EXP056_MODO", "mrq")   # "mrq" (só o MRQ) ou "referencias" (só as referências)
SO_MRQ = MODO == "mrq"          # exp_056: pula as referências
SO_REF = MODO == "referencias"  # refaz só as referências (mesmos lotes de teste)
UPP_REPEATS = 1
N_PREV_CALIB = 1000
N_PREV_TEST = 1000
BATCH_SIZE = 500
N_JOBS = 1
MAX_TRAIN_SAMPLES = 50000
CAP_DATASETS = {"poker_hand"}
N_TREES = 300

LOCAL_DATASETS_DIR = os.environ.get(
    "MULTI_DATASETS_DIR", os.path.join(RAIZ, "experiments", "datasets_multiclass"))

QUAPY_MULTICLASS_DATASETS = [
    'dry-bean', 'wine-quality', 'academic-success', 'digits', 'letter',
    'abalone', 'obesity', 'nursery', 'yeast', 'hand_digits', 'satellite',
    'shuttle', 'cmc', 'isolet', 'waveform-v1', 'molecular', 'poker_hand',
    'connect-4', 'mhr', 'chess', 'page_block', 'phishing', 'image_seg', 'hcv',
]

LOCAL_DATASETS = [
    ("!dataset_372_internet_usage.csv", "class"),
    ("Avila.csv", "V11"),
    ("Chessgame.csv", "game"),
    ("dataset_1457_amazon-commerce-reviews.csv", "class"),
    ("dataset_313_spectrometer.csv", "class"),
    ("dataset_44478_amazon-commerce-reviews_seed_0_nrows_2000_nclasses_10_ncols_100_stratify_True.csv", "class"),
    ("dataset_44479_amazon-commerce-reviews_seed_1_nrows_2000_nclasses_10_ncols_100_stratify_True.csv", "class"),
    ("dataset_44480_amazon-commerce-reviews_seed_2_nrows_2000_nclasses_10_ncols_100_stratify_True.csv", "class"),
    ("dataset_44481_amazon-commerce-reviews_seed_3_nrows_2000_nclasses_10_ncols_100_stratify_True.csv", "class"),
    ("dataset_44482_amazon-commerce-reviews_seed_4_nrows_2000_nclasses_10_ncols_100_stratify_True.csv", "class"),
    ("digits.csv", "class"),
    ("fashion-mnist.csv", "class"),
    ("fashion-mnist_train.csv", "label"),
    ("fashion-mnist_test.csv", "label"),
    ("letter.csv", "class"),
    ("Mfeat.csv", "class"),
    ("Walking.csv", "Class"),
]

ALL_ENTRIES = ([(ds, "quapy", None) for ds in QUAPY_MULTICLASS_DATASETS] +
               [(f, "local", (os.path.join(LOCAL_DATASETS_DIR, f), col)) for f, col in LOCAL_DATASETS])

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

# ============================================================
# CACHE DE FIT E MEMO DE PREDIÇÃO (copiado do exp_050 multiclasse.py)
# ============================================================

_FIT_CACHE = {}


def _digest(a):
    a = np.ascontiguousarray(a)
    h = hashlib.blake2b(digest_size=16)
    h.update(str((a.shape, a.dtype.str)).encode())
    h.update(a.view(np.uint8).ravel() if a.size else b"")
    return h.digest()


def _row_keys(X):
    X = np.ascontiguousarray(X)
    return [hash(r.tobytes()) for r in X]


def _memo_predict(memo, X, compute):
    X = np.asarray(X)
    keys = _row_keys(X)
    miss = [i for i, k in enumerate(keys) if k not in memo]
    if miss:
        uniq = {}
        for i in miss:
            uniq.setdefault(keys[i], i)
        rows = list(uniq.values())
        P = compute(X[rows])
        for i, p in zip(rows, P):
            memo[keys[i]] = p
    return np.array([memo[k] for k in keys])


class CachedLR(LogisticRegression):
    def fit(self, X, y, sample_weight=None):
        key = (_digest(X), _digest(np.asarray(y)),
               None if sample_weight is None else _digest(sample_weight),
               repr(sorted(self.get_params().items())))
        hit = _FIT_CACHE.get(key)
        if hit is None:
            super().fit(X, y, sample_weight)
            self._row_memo = {}
            _FIT_CACHE[key] = dict(self.__dict__)
        else:
            self.__dict__.update(hit)
        return self

    def predict_proba(self, X):
        memo = self.__dict__.get("_row_memo")
        if memo is None:
            return super().predict_proba(X)
        return _memo_predict(memo, X, super().predict_proba)


def make_clf(rep_seed):
    return CachedLR(max_iter=1000, random_state=rep_seed)


def memoize_estimator(est, methods=("predict", "predict_proba")):
    for m in methods:
        f = getattr(est, m, None)
        if f is None:
            continue
        memo = {}
        setattr(est, m, lambda X, _f=f, _memo=memo: _memo_predict(_memo, X, _f))
    return est


def build_quantifiers(rep_seed):
    from quapy.method.aggregative import EMQ as EMQ_QUAPY
    from mlquantify.adjust_counting import CC, PCC, AC, FM
    from mlquantify.neighbors import PWK, KDEyML
    lr = lambda: make_clf(rep_seed)
    return {
        "EMQ": EMQ_QUAPY(lr(), calib=None, exact_train_prev=True),
        "EMQ_BCTS": EMQ_QUAPY(lr(), calib="bcts", val_split=5, exact_train_prev=True,
                              on_calib_error="backup"),
        "CC": CC(learner=lr()),
        "PCC": PCC(learner=lr()),
        "AC": AC(learner=lr()),
        "FM": FM(learner=lr()),
        "KDEyML": KDEyML(learner=lr(), bandwidth=0.1),
        "PWK": PWK(n_neighbors=10),
    }

# ============================================================
# DADOS
# ============================================================


def safe_prevalence_vector(p, n_classes):
    if isinstance(p, dict):
        vec = np.zeros(n_classes)
        for k, v in p.items():
            if k < n_classes:
                vec[int(k)] = v
        p = vec
    else:
        p = np.array(p, dtype=float)
    if len(p) < n_classes:
        padded = np.zeros(n_classes)
        padded[:len(p)] = p
        p = padded
    p = p[:n_classes]
    p = np.nan_to_num(p, nan=0.0, posinf=0.0, neginf=0.0)
    p = np.clip(p, 0, 1)
    s = p.sum()
    return np.ones(n_classes) / n_classes if s <= 0 else p / s


def safe_rows(P, n_classes):
    return np.array([safe_prevalence_vector(p, n_classes) for p in np.atleast_2d(P)])


def load_full_dataset(ds_name, source, meta):
    try:
        if source == "quapy":
            import quapy as qp
            dataset = qp.datasets.fetch_UCIMulticlassDataset(ds_name, data_home=os.environ.get("QUAPY_DATA_HOME") or None, min_test_split=0.5, verbose=False)
            train, test = dataset.train_test
            X_all = np.vstack([train.instances, test.instances])
            y_all = pd.factorize(np.concatenate([train.labels, test.labels]))[0]
        else:
            filepath, target_col = meta
            if not os.path.exists(filepath):
                return None, None
            df = pd.read_csv(filepath)
            if target_col not in df.columns:
                return None, None
            X_cols = [c for c in df.columns if c != target_col]
            df_X = df[X_cols].select_dtypes(include=[np.number]).dropna(axis=1, how="all")
            X_all = df_X.values
            y_all, _ = pd.factorize(df[target_col].values)
            classes, counts = np.unique(y_all, return_counts=True)
            mask = np.isin(y_all, classes[counts >= 2])
            X_all, y_all = X_all[mask], y_all[mask]
            y_all, _ = pd.factorize(y_all)
            if not (10 <= len(np.unique(y_all)) <= 50):
                return None, None
        return X_all, y_all
    except Exception as e:
        print(f"❌ Erro ao carregar {ds_name}: {e}")
        return None, None


_DATA = {}


def get_data(ds_name, source, meta):
    if ds_name not in _DATA:
        _DATA.clear()
        gc.collect()
        _DATA[ds_name] = load_full_dataset(ds_name, source, meta)
    return _DATA[ds_name]


def estimate_gb(n, d):
    return 1.0 + 8 * n * d * 8 / 2**30


def _peak_gb():
    try:
        import resource
        return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 2**20
    except Exception:
        mi = psutil.Process().memory_info()
        return getattr(mi, "peak_wset", mi.rss) / 2**30

# ============================================================
# UMA TAREFA = (dataset, repetição)
# ============================================================


def run_task(ds_name, source, meta, rep):
    t0 = time.perf_counter()
    _FIT_CACHE.clear()
    rep_seed = SEED + rep
    np.random.seed(rep_seed)
    X_all, y_all = get_data(ds_name, source, meta)
    Xtr, Xte, ytr, yte = train_test_split(X_all, y_all, test_size=0.3,
                                          random_state=rep_seed, stratify=y_all)
    if ds_name in CAP_DATASETS and len(ytr) > MAX_TRAIN_SAMPLES:
        Xtr, _, ytr, _ = train_test_split(Xtr, ytr, train_size=MAX_TRAIN_SAMPLES,
                                          random_state=rep_seed, stratify=ytr)
    C = len(np.unique(ytr))
    yte = np.array([y if y < C else 0 for y in yte])
    scaler = StandardScaler()
    Xtr, Xte = scaler.fit_transform(Xtr), scaler.transform(Xte)
    log = []

    # ---------------- baselines ----------------
    trained = {}
    for q_name, q in ({} if SO_MRQ else build_quantifiers(rep_seed)).items():
        try:
            q.fit(Xtr, ytr)
            if q_name == "PWK":
                try:
                    memoize_estimator(q.cc.learner)
                except Exception:
                    pass
            if q_name == "EMQ_BCTS" and getattr(q, "calibration_function", None) is None:
                log.append("⚠️ EMQ_BCTS: calibração falhou, caiu no backup")
            trained[q_name] = q
        except Exception as e:
            log.append(f"❌ {q_name} (fit): {e!r}")

    clf = make_clf(rep_seed).fit(Xtr, ytr)
    oof = cross_val_predict(make_clf(rep_seed), Xtr, ytr, cv=5,
                            method="predict_proba", n_jobs=N_JOBS)

    cal_idx = list(UPP(batch_size=BATCH_SIZE, n_prevalences=N_PREV_CALIB,
                       repeats=UPP_REPEATS, random_state=rep_seed + CALIB_SEED_OFFSET).split(Xtr, ytr))
    R_cal = np.array([safe_prevalence_vector(
        get_prev_from_labels(ytr[i], classes=np.arange(C)), C) for i in cal_idx])
    test_idx = list(UPP(batch_size=BATCH_SIZE, n_prevalences=N_PREV_TEST,
                        repeats=UPP_REPEATS, random_state=rep_seed).split(Xte, yte))
    P_real = np.array([safe_prevalence_vector(
        get_prev_from_labels(yte[i], classes=np.arange(C)), C) for i in test_idx])

    erros = {}
    t_base = time.perf_counter()
    for q_name, q in trained.items():
        try:
            erros[(q_name, "-")] = np.array([
                np.mean(np.abs(safe_prevalence_vector(q.predict(Xte[i]), C) - p))
                for i, p in zip(test_idx, P_real)])
        except Exception as e:
            log.append(f"❌ {q_name} (predict): {e!r}")
    t_base = time.perf_counter() - t_base

    # ---------------- NoSyn ----------------
    S_te = clf.predict_proba(Xte)
    t_feat = time.perf_counter()
    mats = {"cal": {}, "te": {}}
    for g in (() if SO_REF else GRUPOS):
        mats["cal"][g] = M.matriz_grupo(oof, cal_idx, C, g, ref=oof, ref_y=ytr)
        mats["te"][g] = M.matriz_grupo(S_te, test_idx, C, g, ref=oof, ref_y=ytr)
    t_feat = time.perf_counter() - t_feat
    for v in (() if SO_REF else VARIANTES):
        Fc = np.clip(np.nan_to_num(M.montar(mats["cal"], v), nan=0.0, posinf=1e6, neginf=-1e6), -1e6, 1e6)
        Ft = np.clip(np.nan_to_num(M.montar(mats["te"], v), nan=0.0, posinf=1e6, neginf=-1e6), -1e6, 1e6)
        sc = StandardScaler().fit(Fc)
        Xn_cal, Xn_te = sc.transform(Fc), sc.transform(Ft)
        for n, factory in REGRESSORS.items():
            P = safe_rows(factory(rep_seed).fit(Xn_cal, R_cal).predict(Xn_te), C)
            erros[(f"nosyn_{n}", v)] = np.abs(P - P_real).mean(axis=1)

    keys = list(erros)
    nb = len(test_idx)
    df = pd.DataFrame({
        "dataset": ds_name,
        "repetition": rep + 1,
        "modelo": np.repeat([k[0] for k in keys], nb),
        "variante": np.repeat([k[1] for k in keys], nb),
        "n_classes_original": C,
        "batch": np.tile(np.arange(nb), len(keys)),
        "erro": np.concatenate([erros[k] for k in keys]),
    })
    _FIT_CACHE.clear()
    gc.collect()
    return ds_name, rep, df, log, time.perf_counter() - t0, t_base, t_feat, _peak_gb()

# ============================================================
# AGENDADOR (orçamento de memória, como no exp_054)
# ============================================================


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=os.cpu_count() or 1)
    ap.add_argument("--mem-gb", type=float, default=100.0)
    ap.add_argument("--min-free-gb", type=float, default=4.0)
    ap.add_argument("--datasets", nargs="*", default=None)
    ap.add_argument("--reps", type=int, default=None)
    ap.add_argument("--output", default=None)
    # exp_055 local2: ordem crescente de custo (encontro com o servidor, que vai em ordem
    # decrescente) e reps de trás pra frente dentro de cada dataset; --pular = CSV com
    # (dataset, repetition) já feitos no servidor.
    ap.add_argument("--ordem", choices=["desc", "asc"], default="desc")
    ap.add_argument("--pular", default=None)
    ap.add_argument("--modo", choices=["mrq", "referencias"], default=MODO)
    args = ap.parse_args()
    os.environ["EXP056_MODO"] = args.modo            # os processos filhos (spawn) leem daqui
    globals().update(MODO=args.modo, SO_MRQ=args.modo == "mrq", SO_REF=args.modo == "referencias")
    out_csv = args.output or os.path.join(HERE, "results_mrq_multiclasse.csv")
    t_start = time.perf_counter()

    entries = [e for e in ALL_ENTRIES if not args.datasets or e[0] in args.datasets]
    n_reps = args.reps or N_REPETITIONS

    done = set()
    if os.path.exists(out_csv):
        for c in pd.read_csv(out_csv, usecols=["dataset", "repetition"], chunksize=5_000_000):
            done |= set(zip(c["dataset"], c["repetition"]))
    if args.pular and os.path.exists(args.pular):
        pj = pd.read_csv(args.pular)
        n0 = len(done)
        done |= set(zip(pj["dataset"], pj["repetition"].astype(int)))
        print(f"   --pular: {len(done) - n0} tarefas já feitas no servidor")

    info = {}
    for ds_name, source, meta in entries:
        X, y = load_full_dataset(ds_name, source, meta)
        if X is None:
            print(f"⚠️  {ds_name}: não carregou (CSV ausente?), pulando")
            continue
        n, d = X.shape
        C = len(np.unique(y))
        info[ds_name] = (source, meta, n, d, C)
        print(f"   📐 {ds_name}: {n} amostras, {d} atributos, {C} classes")
        del X, y
    gc.collect()
    print(f"   {len(info)} datasets carregados")

    pend = [(ds, rep) for ds in info for rep in range(n_reps) if (ds, rep + 1) not in done]
    # mais caros primeiro (sens/emq ~ C; baselines ~ n*d): cauda curta
    cost = {ds: info[ds][2] * (info[ds][3] + 20 * info[ds][4]) for ds in info}
    if args.ordem == "asc":
        pend.sort(key=lambda t: (cost[t[0]], t[0], -t[1]))
    else:
        pend.sort(key=lambda t: (-cost[t[0]], t[0], t[1]))
    mem = {ds: estimate_gb(info[ds][2], info[ds][3]) for ds in info}
    print(f"\nTarefas pendentes: {len(pend)} (já feitas: {len(done)}) | workers: {args.workers} | "
          f"orçamento: {args.mem_gb:.0f} GB | saída: {out_csv}")

    header = not os.path.exists(out_csv)
    n_done, n_fail, n_pools = 0, 0, 0
    peaks = {}
    while pend:
        n_pools += 1
        running, broken = {}, False
        with ProcessPoolExecutor(max_workers=args.workers, max_tasks_per_child=1) as pool:
            while (pend and not broken) or running:
                used = sum(mem[ds] for ds, _ in running.values())
                i = 0
                while not broken and i < len(pend) and len(running) < args.workers:
                    ds, rep = pend[i]
                    free = psutil.virtual_memory().available / 2**30
                    if running and (used + mem[ds] > args.mem_gb or free - mem[ds] < args.min_free_gb):
                        i += 1
                        continue
                    source, meta = info[ds][0], info[ds][1]
                    try:
                        running[pool.submit(run_task, ds, source, meta, rep)] = (ds, rep)
                    except BrokenProcessPool:
                        broken = True
                        break
                    used += mem[ds]
                    pend.pop(i)
                if not running:
                    break
                finished, _ = wait(list(running), timeout=30, return_when=FIRST_COMPLETED)
                for fut in finished:
                    ds, rep = running.pop(fut)
                    try:
                        _, _, df, log, dt, tb, tf, peak = fut.result()
                    except BrokenProcessPool:
                        broken = True
                        pend.insert(0, (ds, rep))
                        print(f"♻️  {ds} rep {rep + 1}: pool quebrado, volta pra fila")
                        continue
                    except Exception as e:
                        n_fail += 1
                        print(f"❌ {ds} rep {rep + 1}: {e!r}")
                        continue
                    df.to_csv(out_csv, mode="a", header=header, index=False)
                    header = False
                    n_done += 1
                    peaks[ds] = max(peaks.get(ds, 0.0), peak)
                    mem[ds] = 1.15 * peaks[ds]
                    for line in log:
                        print(f"   {ds} rep {rep + 1}: {line}")
                    print(f"✅ [{n_done}/{n_done + len(pend) + len(running)}] {ds} rep {rep + 1} "
                          f"(C={info[ds][4]}, {df.groupby(['modelo', 'variante']).ngroups} modelos, "
                          f"{dt / 60:.1f} min, baselines {tb / 60:.1f}, features {tf / 60:.1f}, "
                          f"pico {peak:.1f} GB) | decorrido {(time.perf_counter() - t_start) / 3600:.2f} h")
        if broken:
            args.mem_gb *= 0.8
            print(f"⚠️  pool recriado (#{n_pools + 1}); orçamento reduzido para {args.mem_gb:.0f} GB")
            time.sleep(30)

    print(f"\n🏁 Concluído em {(time.perf_counter() - t_start) / 3600:.2f} h; falhas: {n_fail}")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        print(traceback.format_exc())
        sys.exit(1)
