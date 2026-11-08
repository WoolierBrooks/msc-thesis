"""
Experimento 48 — o exp_043 (multiclasse completo) de novo, com os 41 datasets
da lista do exp_043, 30 repetições cada, e mais cinco calibradores do exp_046:

  smq_et, smq_gbr          regressor sobre [prevalência do MoSS base,
                           metafeatures dos scores do batch], com StandardScaler
  nosyn_rf, nosyn_et,      o mesmo regressor só com as metafeatures (sem o
  nosyn_gbr                MoSS sintético; ablação do exp_047)

Tudo o resto é o protocolo do exp_043: split 70/30 estratificado com semente
42 + rep, StandardScaler, os mesmos 13 quantificadores (QuaPy e MLQuantify,
RandomForest com 300 árvores e random_state = semente da repetição), scores
OOF com cross_val_predict(cv=5), MoSS base por número de classes
(moss_d500_lite_<C>.pkl), 1000 batches de calibração e 1000 batches de teste
UPP de 500 instâncias com random_state = semente da repetição, e as quatro
versões do MoSS (BASE, ISO_CALIBRATED, RF_CALIBRATED, HYBRID). A saída tem o
mesmo formato do results.csv do exp_043: uma linha por (dataset, repetição,
modelo, batch) com o AE do batch na coluna "erro".

Os calibradores novos seguem o run_smq_complementar.py / run_nosyn.py do
exp_046: features de calibração = as metafeatures dos 1000 batches de
calibração (OOF), com NaN/inf trocados por 0; smq_* recebe
[pred do MoSS base normalizada | metafeatures]; o StandardScaler é ajustado na
calibração; RF/ET com 300 árvores e min_samples_leaf=2, GBR = 200 árvores por
classe (MultiOutputRegressor), todos com random_state = semente da repetição.

------------------------------------------------------------------------
Por que é muito mais rápido que o exp_043 com os MESMOS números
------------------------------------------------------------------------
1. Paralelismo por (dataset, repetição): cada tarefa roda single-thread num
   processo próprio, todos os núcleos ocupados. Os datasets grandes entram
   primeiro e um orçamento de memória limita quantos rodam ao mesmo tempo.
2. CachedRF: os 12 quantificadores treinam RandomForests IDÊNTICAS (mesmos
   dados, mesmos hiperparâmetros, mesmo random_state), e os 5 folds do
   cross-validation interno do AC/PAC/FM/KDEy e do cross_val_predict do OOF
   também se repetem. O CachedRF guarda cada fit pelo hash de (X, y,
   parâmetros) e, num fit repetido, reaproveita as árvores já treinadas. Uma
   RandomForest com random_state fixo é determinística, então o modelo
   reaproveitado é exatamente o que o fit produziria.
3. Memo de predição por linha: a predição da RF (e do kNN do PWK) para uma
   linha não depende das outras linhas do batch. Cada linha do teste é
   predita uma vez por modelo e reaproveitada nos 1000 batches e em todos os
   quantificadores que usam o mesmo modelo. Os quantificadores do QuaPy e do
   MLQuantify continuam chamando fit/predict normalmente.
4. MoSS base treinado uma vez por número de classes (cache em disco).
5. MoSS e calibradores aplicados nos 1000 batches de uma vez (a predição de
   cada linha é independente, o resultado é o mesmo do loop por batch).
Com n_jobs=1 a soma das árvores sai na mesma ordem em qualquer batch, então
os números são bit a bit os que o loop original daria nesta máquina. A pasta
verificacao/ compara repetições inteiras com o results.csv do exp_043.

Diferenças em relação ao exp_043
--------------------------------
- MAX_TRAIN_SAMPLES (50000) agora é aplicado ao poker_hand (~700 mil
  instâncias de treino), como o comentário do exp_043 descrevia (lá a constante
  existia mas não era usada, e o poker_hand nunca terminou): subamostragem
  estratificada com a semente da repetição. O Walking.csv (~104 mil de treino)
  rodou inteiro no exp_043 e continua inteiro aqui, para ficar comparável.
- dataset_313_spectrometer.csv não está mais em datasets_multiclass/ (no
  exp_043 rodou 1 repetição e não existe MoSS de 35 classes); é pulado.
- O EMQ_BCTS_QUAPY separa 20% de validação com train_test_split SEM
  random_state (código do QuaPy), ou seja, pelo estado global do numpy. No
  exp_043 esse estado vinha de tudo o que rodou antes na sequência, então o
  EMQ_BCTS_QUAPY e os quatro MoSS (que usam o classificador dele) não eram
  reproduzíveis. Aqui o estado global é semeado com a semente da repetição no
  início de cada tarefa. Os outros modelos reproduzem o exp_043 (verificacao/).

Uso
---
    python exp.py                         # tudo, 1 worker por núcleo
    python exp.py --workers 24 --mem-gb 90
    python exp.py --datasets cmc hcv --reps 1      # teste rápido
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
import pickle
import resource
import sys
import time
import traceback
import warnings
from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, wait
from concurrent.futures.process import BrokenProcessPool

import numpy as np
import pandas as pd
import psutil
import quapy as qp
from scipy.stats import kurtosis, skew

from sklearn.ensemble import (ExtraTreesRegressor, GradientBoostingRegressor,
                              RandomForestClassifier, RandomForestRegressor)
from sklearn.isotonic import IsotonicRegression
from sklearn.model_selection import cross_val_predict, train_test_split
from sklearn.multioutput import MultiOutputRegressor
from sklearn.preprocessing import StandardScaler

from quapy.method.aggregative import EMQ as EMQ_QUAPY
from mlquantify.likelihood import EMQ as EMQ_MLQ
from mlquantify.model_selection import UPP
from mlquantify.utils import get_prev_from_labels
from mlquantify.adjust_counting import CC, PCC, AC, PAC, FM
from mlquantify.neighbors import PWK, KDEyML, KDEyHD, KDEyCS

print = functools.partial(print, flush=True)
warnings.filterwarnings("ignore")

# ============================================================
# CONFIG (igual ao exp_043, exceto onde indicado)
# ============================================================

SEED = 42
HERE = os.path.dirname(os.path.abspath(__file__))
MOSS_DIR = "/var/new_homes/julio/mestrado/mestrado-dyssyn/datasets/moss/multiclass"
LOCAL_DATASETS_DIR = "/var/new_homes/julio/mestrado/mestrado-dyssyn/experiments/datasets_multiclass"
MOSS_CACHE_DIR = os.path.join(HERE, "moss_cache")
OUTPUT_CSV = os.path.join(HERE, "results.csv")

N_REPETITIONS = 30
UPP_REPEATS = 1
N_PREV_CALIB = 1000
N_PREV_TEST = 1000
BATCH_SIZE = 500
N_JOBS = 1                      # paralelismo é entre tarefas
MAX_TRAIN_SAMPLES = 50000
CAP_DATASETS = {"poker_hand"}   # só onde o exp_043 nunca terminou (ver docstring)
HYBRID_REAL_WEIGHT = 5
N_TREES = 300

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

# ============================================================
# CACHE DE FIT E MEMO DE PREDIÇÃO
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
    """Predição linha a linha com memo: só as linhas inéditas vão ao modelo."""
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


class CachedRF(RandomForestClassifier):
    """RandomForestClassifier com cache de fit (hash de X, y, sample_weight e
    parâmetros) e memo de predict_proba por linha. Fits repetidos reaproveitam
    as árvores; clones (cross-validation) também caem no cache."""

    def fit(self, X, y, sample_weight=None):
        key = (_digest(X), _digest(np.asarray(y)),
               None if sample_weight is None else _digest(sample_weight),
               repr(sorted(self.get_params().items())))
        hit = _FIT_CACHE.get(key)
        if hit is None:
            super().fit(X, y, sample_weight)
            self._row_memo = {}
            # guarda uma cópia do estado, não o objeto: o MLQuantify reajusta o
            # MESMO objeto em cada fold e depois no treino completo, e o fit
            # reatribui os atributos (não muta), então a cópia rasa fica intacta
            _FIT_CACHE[key] = dict(self.__dict__)
        else:
            self.__dict__.update(hit)            # mesmas árvores e mesmo memo
        return self

    def predict_proba(self, X):
        memo = self.__dict__.get("_row_memo")
        if memo is None:
            return super().predict_proba(X)
        return _memo_predict(memo, X, super().predict_proba)


def make_rf(rep_seed):
    return CachedRF(n_estimators=N_TREES, n_jobs=N_JOBS, random_state=rep_seed)


def memoize_estimator(est, methods=("predict", "predict_proba")):
    """Memo por linha nos métodos de predição de um estimador já ajustado."""
    for m in methods:
        f = getattr(est, m, None)
        if f is None:
            continue
        memo = {}
        setattr(est, m, lambda X, _f=f, _memo=memo: _memo_predict(_memo, X, _f))
    return est

# ============================================================
# FEATURES E PREVALÊNCIAS (exp_043)
# ============================================================


def baseline_features(scores_matrix, target_n_classes):
    feats = []
    for c in range(scores_matrix.shape[1]):
        s = scores_matrix[:, c]
        feats.extend([np.mean(s), np.var(s), skew(s), kurtosis(s)])
    total_expected = 4 * target_n_classes
    if len(feats) < total_expected:
        feats.extend([0] * (total_expected - len(feats)))
    return np.array(feats[:total_expected])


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
    """safe_prevalence_vector linha a linha."""
    return np.array([safe_prevalence_vector(p, n_classes) for p in np.atleast_2d(P)])

# ============================================================
# MoSS (exp_043) e calibradores novos (exp_046)
# ============================================================


def moss_entry(n_classes):
    """MoSS base para n_classes: RandomForestRegressor nas curvas sintéticas,
    treinado uma vez e guardado em moss_cache/. None se não houver pkl."""
    path = os.path.join(MOSS_CACHE_DIR, f"moss_base_{n_classes}.pkl")
    if os.path.exists(path):
        with open(path, "rb") as f:
            return pickle.load(f)
    src = os.path.join(MOSS_DIR, f"moss_d500_lite_{n_classes}.pkl")
    if not os.path.exists(src):
        return None
    with open(src, "rb") as f:
        synthetic_distributions = pickle.load(f)
    X_m, y_m = [], []
    for (alpha_prev, _), curves in synthetic_distributions.items():
        for scores_matrix in curves:
            X_m.append(baseline_features(scores_matrix, n_classes))
            y_m.append(list(alpha_prev))
    X_m, y_m = np.array(X_m), np.array(y_m)
    model = RandomForestRegressor(n_estimators=N_TREES, n_jobs=-1, random_state=SEED,
                                  min_samples_leaf=2).fit(X_m, y_m)
    model.n_jobs = 1
    entry = {"model": model, "X_m": X_m, "y_m": y_m}
    os.makedirs(MOSS_CACHE_DIR, exist_ok=True)
    tmp = path + f".tmp{os.getpid()}"
    with open(tmp, "wb") as f:
        pickle.dump(entry, f, protocol=pickle.HIGHEST_PROTOCOL)
    os.replace(tmp, path)
    return entry


REGRESSOR_FACTORIES_SMQ = {
    "rf": lambda seed: RandomForestRegressor(n_estimators=N_TREES, n_jobs=N_JOBS,
                                             random_state=seed, min_samples_leaf=2),
    "et": lambda seed: ExtraTreesRegressor(n_estimators=N_TREES, n_jobs=N_JOBS,
                                           random_state=seed, min_samples_leaf=2),
    "gbr": lambda seed: MultiOutputRegressor(
        GradientBoostingRegressor(n_estimators=200, random_state=seed), n_jobs=N_JOBS),
}
SMQ_NEW = ("et", "gbr")
NOSYN_NEW = ("rf", "et", "gbr")


def train_isotonic_calibrator(pred_train, real_train, n_classes):
    calibrators = []
    for c in range(n_classes):
        iso = IsotonicRegression(y_min=0.0, y_max=1.0, increasing='auto', out_of_bounds='clip')
        iso.fit(pred_train[:, c], real_train[:, c])
        calibrators.append(iso)
    return calibrators


def train_rf_calibrator(pred_train, real_train, feat_train):
    rf_cal = RandomForestRegressor(n_estimators=N_TREES, n_jobs=N_JOBS,
                                   random_state=42, min_samples_leaf=2)
    rf_cal.fit(np.hstack([pred_train, feat_train]), real_train)
    return rf_cal


def train_hybrid_calibrator(X_m, y_m, feat_calib, real_calib, rep_seed):
    if X_m is None or len(X_m) == 0:
        return None
    X_final = np.vstack([X_m, feat_calib])
    y_final = np.vstack([y_m, real_calib])
    weights = np.concatenate([np.ones(len(X_m)), np.ones(len(feat_calib)) * HYBRID_REAL_WEIGHT])
    hybrid = RandomForestRegressor(n_estimators=N_TREES, n_jobs=N_JOBS,
                                   random_state=rep_seed, min_samples_leaf=2)
    hybrid.fit(X_final, y_final, sample_weight=weights)
    return hybrid

# ============================================================
# DATASETS (exp_043)
# ============================================================


def load_full_dataset(ds_name, source, meta):
    try:
        if source == "quapy":
            dataset = qp.datasets.fetch_UCIMulticlassDataset(ds_name, min_test_split=0.5, verbose=False)
            train, test = dataset.train_test
            X_all = np.vstack([train.instances, test.instances])
            y_all = pd.factorize(np.concatenate([train.labels, test.labels]))[0]
        else:
            filepath, target_col = meta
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

# ============================================================
# UMA TAREFA = (dataset, repetição)
# ============================================================


def build_quantifiers(rep_seed):
    rf = lambda: make_rf(rep_seed)
    return {
        "EMQ_QUAPY": EMQ_QUAPY(rf(), calib=None, exact_train_prev=True),
        "EMQ_BCTS_QUAPY": EMQ_QUAPY(rf(), calib="bcts", val_split=0.2, exact_train_prev=True,
                                    on_calib_error="backup"),
        "EMQ_MLQ": EMQ_MLQ(learner=rf(), calib_function=None, on_calib_error="backup"),
        "EMQ_BCTS_MLQ": EMQ_MLQ(learner=rf(), calib_function="bcts", on_calib_error="backup"),
        "CC": CC(learner=rf()),
        "PCC": PCC(learner=rf()),
        "AC": AC(learner=rf()),
        "PAC": PAC(learner=rf()),
        "FM": FM(learner=rf()),
        "KDEyML": KDEyML(learner=rf(), bandwidth=0.1),
        "KDEyHD": KDEyHD(learner=rf(), montecarlo_trials=500, random_state=rep_seed),
        "KDEyCS": KDEyCS(learner=rf(), bandwidth=0.1),
        "PWK": PWK(n_neighbors=10),
    }


def run_task(ds_name, source, meta, rep):
    t0 = time.perf_counter()
    _FIT_CACHE.clear()
    rep_seed = SEED + rep
    # o split 80/20 do EMQ_BCTS_QUAPY (val_split=0.2) usa o estado global do
    # numpy; semeá-lo por tarefa deixa cada repetição reproduzível
    np.random.seed(rep_seed)
    X_all, y_all = get_data(ds_name, source, meta)
    Xtr, Xte, ytr, yte = train_test_split(X_all, y_all, test_size=0.3,
                                          random_state=rep_seed, stratify=y_all)
    if ds_name in CAP_DATASETS and len(ytr) > MAX_TRAIN_SAMPLES:
        Xtr, _, ytr, _ = train_test_split(Xtr, ytr, train_size=MAX_TRAIN_SAMPLES,
                                          random_state=rep_seed, stratify=ytr)
    n_classes_real = len(np.unique(ytr))
    yte = np.array([y if y < n_classes_real else 0 for y in yte])
    scaler = StandardScaler()
    Xtr = scaler.fit_transform(Xtr)
    Xte = scaler.transform(Xte)
    C = n_classes_real
    log = []

    # ---------------- quantificadores ----------------
    trained = {}
    for q_name, q in build_quantifiers(rep_seed).items():
        try:
            q.fit(Xtr, ytr)
            if q_name == "PWK":
                memoize_estimator(q.cc.learner)
            trained[q_name] = q
        except Exception as e:
            log.append(f"❌ Erro em {q_name}: {e!r}")

    if "EMQ_BCTS_QUAPY" in trained:
        clf = trained["EMQ_BCTS_QUAPY"].classifier
    else:
        clf = make_rf(rep_seed).fit(Xtr, ytr)

    oof_scores = cross_val_predict(make_rf(rep_seed), Xtr, ytr, cv=5,
                                   method="predict_proba", n_jobs=N_JOBS)
    _FIT_CACHE.clear()          # folds de CV não são mais necessários

    # ---------------- MoSS + calibradores ----------------
    entry = moss_entry(C)
    have_moss = entry is not None
    if have_moss:
        moss = entry["model"]
        cal_feats, cal_real = [], []
        for idx in UPP(batch_size=BATCH_SIZE, n_prevalences=N_PREV_CALIB, repeats=UPP_REPEATS,
                       random_state=rep_seed).split(Xtr, ytr):
            cal_feats.append(baseline_features(oof_scores[idx], C))
            cal_real.append(safe_prevalence_vector(
                get_prev_from_labels(ytr[idx], classes=np.arange(C)), C))
        feat_calib, real_calib = np.array(cal_feats), np.array(cal_real)
        pred_calib = safe_rows(moss.predict(feat_calib)[:, :C], C)

        iso_cal = train_isotonic_calibrator(pred_calib, real_calib, C)
        rf_cal = train_rf_calibrator(pred_calib, real_calib, feat_calib)
        hybrid = train_hybrid_calibrator(entry["X_m"], entry["y_m"], feat_calib, real_calib, rep_seed)

        F_cal = np.nan_to_num(feat_calib, nan=0.0, posinf=0.0, neginf=0.0)
        X_smq = np.nan_to_num(np.hstack([pred_calib, F_cal]), nan=0.0, posinf=0.0, neginf=0.0)
        sc_smq = StandardScaler().fit(X_smq)
        smq_models = {n: REGRESSOR_FACTORIES_SMQ[n](rep_seed).fit(sc_smq.transform(X_smq), real_calib)
                      for n in SMQ_NEW}
        sc_ns = StandardScaler().fit(F_cal)
        ns_models = {n: REGRESSOR_FACTORIES_SMQ[n](rep_seed).fit(sc_ns.transform(F_cal), real_calib)
                     for n in NOSYN_NEW}
        del entry
    else:
        log.append(f"⚠️ moss_d500_lite_{C}.pkl não encontrado")

    # ---------------- teste ----------------
    test_idx = list(UPP(batch_size=BATCH_SIZE, n_prevalences=N_PREV_TEST, repeats=UPP_REPEATS,
                        random_state=rep_seed).split(Xte, yte))
    P_real = np.array([safe_prevalence_vector(get_prev_from_labels(yte[i], classes=np.arange(C)), C)
                       for i in test_idx])

    moss_preds = {}
    if have_moss:
        S_te = clf.predict_proba(Xte)
        F_te = np.array([baseline_features(S_te[i], C) for i in test_idx])
        base = safe_rows(moss.predict(F_te)[:, :C], C)
        moss_preds[f"MoSS_BASE_{C}"] = base
        moss_preds[f"MoSS_ISO_CALIBRATED_{C}"] = safe_rows(
            np.column_stack([iso_cal[c].predict(base[:, c]) for c in range(C)]), C)
        moss_preds[f"MoSS_RF_CALIBRATED_{C}"] = safe_rows(
            rf_cal.predict(np.hstack([base, F_te]))[:, :C], C)
        if hybrid is not None:
            moss_preds[f"MoSS_HYBRID_{C}"] = safe_rows(hybrid.predict(F_te)[:, :C], C)
        F_te0 = np.nan_to_num(F_te, nan=0.0, posinf=0.0, neginf=0.0)
        Xs = sc_smq.transform(np.hstack([base, F_te0]))
        for n, m in smq_models.items():
            moss_preds[f"smq_{n}"] = safe_rows(m.predict(Xs), C)
        Xs = sc_ns.transform(F_te0)
        for n, m in ns_models.items():
            moss_preds[f"nosyn_{n}"] = safe_rows(m.predict(Xs), C)

    erros = {}
    for q_name, q in trained.items():
        try:
            erros[q_name] = np.array([
                np.mean(np.abs(safe_prevalence_vector(q.predict(Xte[i]), C) - p))
                for i, p in zip(test_idx, P_real)])
        except Exception as e:
            log.append(f"❌ Erro em {q_name}: {e!r}")
    for name, P in moss_preds.items():
        erros[name] = np.abs(P - P_real).mean(axis=1)

    # mesma ordem de linhas do exp_043: batch -> modelo
    names = list(erros)
    E = np.column_stack([erros[n] for n in names])
    df = pd.DataFrame({
        "dataset": ds_name,
        "repetition": rep + 1,
        "modelo": np.tile(names, len(test_idx)),
        "n_classes_original": C,
        "erro": E.ravel(),
    })
    _FIT_CACHE.clear()
    gc.collect()
    # pico de memória do processo (um processo por tarefa: é o pico da tarefa)
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 2**20
    return ds_name, rep, df, log, time.perf_counter() - t0, peak

# ============================================================
# AGENDADOR
# ============================================================


def estimate_gb(ds, n, d, C):
    """Pico aproximado de memória de uma tarefa: ~3 RFs de 300 árvores vivas
    (o modelo completo, o do split 80/20 do EMQ_BCTS_QUAPY e um fold de CV;
    nós ≈ 0.85·n_treino por árvore, 64 + 8·C bytes por nó) + cópias dos dados."""
    n_tr = min(0.7 * n, MAX_TRAIN_SAMPLES) if ds in CAP_DATASETS else 0.7 * n
    rf = N_TREES * 0.85 * n_tr * (64 + 8 * C) / 2**30
    return 3 * rf + 6 * n * d * 8 / 2**30 + 1.0


def _init_worker():
    warnings.filterwarnings("ignore")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=os.cpu_count() or 1)
    ap.add_argument("--mem-gb", type=float, default=100.0, help="orçamento de memória das tarefas")
    ap.add_argument("--min-free-gb", type=float, default=15.0,
                    help="só submete se a RAM livre real menos a estimativa da tarefa ficar acima disto")
    ap.add_argument("--datasets", nargs="*", default=None)
    ap.add_argument("--reps", type=int, default=None, help="só as N primeiras repetições")
    ap.add_argument("--output", default=OUTPUT_CSV)
    args = ap.parse_args()
    out_csv = args.output
    t_start = time.perf_counter()

    entries = [e for e in ALL_ENTRIES if not args.datasets or e[0] in args.datasets]
    n_reps = args.reps or N_REPETITIONS

    done = set()
    if os.path.exists(out_csv):
        for c in pd.read_csv(out_csv, usecols=["dataset", "repetition"], chunksize=5_000_000):
            done |= set(zip(c["dataset"], c["repetition"]))

    # carrega cada dataset uma vez: tamanho, nº de classes e MoSS em cache
    info = {}
    for ds_name, source, meta in entries:
        X, y = load_full_dataset(ds_name, source, meta)
        if X is None:
            print(f"⚠️  {ds_name}: não carregou, pulando")
            continue
        n, d = X.shape
        C = len(np.unique(y))
        info[ds_name] = (source, meta, n, d, C)
        print(f"   📐 {ds_name}: {n} amostras, {d} atributos, {C} classes")
        del X, y
    for C in sorted({v[4] for v in info.values()}):
        t = time.perf_counter()
        ok = moss_entry(C) is not None
        print(f"   🧠 MoSS base {C} classes: {'ok' if ok else 'sem pkl'} ({time.perf_counter() - t:.0f}s)")
    gc.collect()

    pend = [(ds, rep) for ds in info for rep in range(n_reps) if (ds, rep + 1) not in done]
    cost = {ds: info[ds][2] * info[ds][3] * info[ds][4] for ds in info}
    pend.sort(key=lambda t: (-cost[t[0]], t[0], t[1]))      # maiores primeiro
    mem = {ds: estimate_gb(ds, info[ds][2], info[ds][3], info[ds][4]) for ds in info}
    for ds in sorted(mem, key=mem.get, reverse=True)[:6]:
        print(f"   💾 {ds}: ~{mem[ds]:.1f} GB por tarefa (estimativa)")
    print(f"\nTarefas pendentes: {len(pend)} (já feitas: {len(done)}) | workers: {args.workers} | "
          f"orçamento: {args.mem_gb:.0f} GB | saída: {out_csv}")

    header = not os.path.exists(out_csv)
    budget_file = os.path.join(HERE, "mem_gb.txt")
    n_done, n_fail, n_pools = 0, 0, 0
    peaks = {}
    while pend:
        n_pools += 1
        running, broken = {}, False
        # um processo novo por tarefa: o processo devolve ao sistema a memória da
        # tarefa ao terminar (um worker reaproveitado guarda o pico da maior tarefa
        # que já rodou, e o orçamento --mem-gb deixa de valer)
        with ProcessPoolExecutor(max_workers=args.workers, initializer=_init_worker,
                                 max_tasks_per_child=1) as pool:
            while (pend and not broken) or running:
                # orçamento ajustável sem reiniciar: escreva o valor em mem_gb.txt
                try:
                    with open(budget_file) as f:
                        args.mem_gb = float(f.read().strip())
                except (OSError, ValueError):
                    pass
                used = sum(mem[ds] for ds, _ in running.values())
                i = 0
                while not broken and i < len(pend) and len(running) < args.workers:
                    ds, rep = pend[i]
                    free = psutil.virtual_memory().available / 2**30
                    if running and (used + mem[ds] > args.mem_gb or free - mem[ds] < args.min_free_gb):
                        i += 1          # tenta uma tarefa menor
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
                finished, _ = wait(list(running), timeout=60, return_when=FIRST_COMPLETED)
                for fut in finished:
                    ds, rep = running.pop(fut)
                    try:
                        _, _, df, log, dt, peak = fut.result()
                    except BrokenProcessPool:
                        # um worker morreu (ex.: OOM killer): a tarefa volta pra fila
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
                    # estimativa passa a ser o maior pico observado no dataset + 15%
                    peaks[ds] = max(peaks.get(ds, 0.0), peak)
                    mem[ds] = 1.15 * peaks[ds]
                    for line in log:
                        print(f"   {ds} rep {rep + 1}: {line}")
                    el = time.perf_counter() - t_start
                    print(f"✅ [{n_done}/{n_done + len(pend) + len(running)}] {ds} rep {rep + 1} "
                          f"({df['modelo'].nunique()} modelos, {dt / 60:.1f} min, pico {peak:.1f} GB) | "
                          f"decorrido {el / 3600:.2f} h | RAM livre "
                          f"{psutil.virtual_memory().available / 2**30:.0f} GB")
        if broken:
            args.mem_gb *= 0.8
            with open(budget_file, "w") as f:
                f.write(f"{args.mem_gb:.0f}\n")
            pend.sort(key=lambda t: (-cost[t[0]], t[0], t[1]))
            print(f"⚠️  pool recriado (#{n_pools + 1}); orçamento reduzido para {args.mem_gb:.0f} GB")
            time.sleep(30)

    print(f"\n🏁 Concluído em {(time.perf_counter() - t_start) / 3600:.2f} h; falhas: {n_fail}")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        print(traceback.format_exc())
        sys.exit(1)
