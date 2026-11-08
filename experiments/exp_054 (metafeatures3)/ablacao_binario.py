"""
Experimento 54 — terceira rodada de metafeatures para o SMQ/NoSyn, binário.

Protocolo IDÊNTICO ao do exp_050/052/053 binário, para os resultados serem
diretamente comparáveis:

  30 datasets binários UCI do QuaPy, N repetições, split 70/30 estratificado
  com semente 42+rep, StandardScaler, UM classificador base para todos os
  modelos (--clf rf|lr), scores OOF por cross_val_predict, 1000 batches APP de
  calibração e 1008 de teste (grade de 21 prevalências, 500 instâncias),
  mesmos rng (teste: rep_seed; calibração: rep_seed + 1_000_000).

Diferença para os anteriores: as variantes de metafeatures do metafeats.py —
as referências do exp_052/053 mais a família EMQ (emq1/emq2/emq3) e os cinco
grupos novos (lik, sens, strat, mmd, pair).

Este script é AUTOCONTIDO: não importa nada dos outros experimentos e acha as
curvas do MoSS por caminho relativo ao repositório (ou pelas variáveis de
ambiente descritas no moss54.py). Basta ter o repositório e as dependências.

Dependências: numpy, pandas, scipy, scikit-learn, quapy (para os datasets).
    pip install numpy pandas scipy scikit-learn quapy==0.2.2
    git lfs pull        # traz datasets/moss/lite/moss_binario_lite.pkl

Uso
---
    python moss54.py --classes 2                    # 1x, antes de tudo
    python ablacao_binario.py --clf lr --workers 8
    python ablacao_binario.py --clf rf --workers 8 --reps 15
    python ablacao_binario.py --clf lr --datasets iris.1 --reps 1 --workers 1 \
        --output teste.csv                          # teste rápido

Tem resume por (dataset, repetição): se cair, é só rodar de novo.
Saída: results_mf3_binario_<clf>.csv — uma linha por (dataset, repetição,
modelo, variante, batch) com o AE do batch na coluna "erro".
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
                              RandomForestClassifier, RandomForestRegressor)
from sklearn.isotonic import IsotonicRegression
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_predict, train_test_split
from sklearn.multioutput import MultiOutputRegressor
from sklearn.preprocessing import StandardScaler

import metafeats as M
import moss54

print = functools.partial(print, flush=True)
warnings.filterwarnings("ignore")

HERE = os.path.dirname(os.path.abspath(__file__))

# ============================================================
# CONFIG (igual ao exp_050/052/053)
# ============================================================

SEED = 42
N_REPETITIONS = 30
N_CALIB_BATCHES = 1000
N_TEST_BATCHES = 1000             # -> 1008 com a grade de 21 pontos
BATCH_SIZE = 500
N_TREES = 300
N_JOBS = 1                        # o paralelismo é entre tarefas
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

REGRESSORS = {
    "rf": lambda seed: RandomForestRegressor(n_estimators=N_TREES, n_jobs=N_JOBS,
                                             random_state=seed, min_samples_leaf=2),
    "et": lambda seed: ExtraTreesRegressor(n_estimators=N_TREES, n_jobs=N_JOBS,
                                           random_state=seed, min_samples_leaf=2),
    "gbr": lambda seed: MultiOutputRegressor(
        GradientBoostingRegressor(n_estimators=200, random_state=seed), n_jobs=N_JOBS),
}

# ============================================================
# CLASSIFICADOR BASE ÚNICO
# ============================================================


def make_clf(seed, kind):
    if kind == "rf":
        return RandomForestClassifier(n_estimators=N_TREES, n_jobs=N_JOBS,
                                      random_state=seed)
    if kind == "lr":
        return LogisticRegression(max_iter=1000, random_state=seed)
    raise ValueError(kind)


def n_folds(ytr):
    return int(max(2, min(5, np.bincount(ytr).min())))

# ============================================================
# BATCHES APP (idêntico ao exp_050/052/053)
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


def safe_rows(P):
    P = np.nan_to_num(np.atleast_2d(np.asarray(P, dtype=float))[:, :C_BIN],
                      nan=0.0, posinf=0.0, neginf=0.0)
    P = np.clip(P, 0, 1)
    s = P.sum(axis=1, keepdims=True)
    return np.where(s > 0, P / np.where(s > 0, s, 1), 0.5)

# ============================================================
# DADOS
# ============================================================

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

# ============================================================
# UMA TAREFA = (dataset, repetição)
# ============================================================


def run_task(ds, rep, kind):
    t0 = time.perf_counter()
    rep_seed = SEED + rep
    np.random.seed(rep_seed)
    X_all, y_all = get_data(ds)
    Xtr, Xte, ytr, yte = train_test_split(X_all, y_all, test_size=0.3,
                                          random_state=rep_seed, stratify=y_all)
    sc = StandardScaler().fit(Xtr)
    Xtr, Xte = sc.transform(Xtr), sc.transform(Xte)
    log = []

    # --- batches (mesmos rng do exp_050/052/053) ---
    rng = np.random.default_rng(rep_seed)
    test = list(artificial_prevalence_batches(Xte, yte, 2, N_TEST_BATCHES,
                                              BATCH_SIZE, rng))
    test_idx = [i for i, _ in test]
    P_real = np.array([p for _, p in test])

    rng_cal = np.random.default_rng(rep_seed + CALIB_SEED_OFFSET)
    cal = list(artificial_prevalence_batches(Xtr, ytr, 2, N_CALIB_BATCHES,
                                             BATCH_SIZE, rng_cal))
    cal_idx = [i for i, _ in cal]
    R_cal = np.array([p for _, p in cal])

    # --- classificador base único ---
    clf = make_clf(rep_seed, kind).fit(Xtr, ytr)
    S_te = clf.predict_proba(Xte)
    k = n_folds(ytr)
    oof = cross_val_predict(make_clf(rep_seed, kind), Xtr, ytr, cv=k,
                            method="predict_proba", n_jobs=N_JOBS)

    # --- matrizes por grupo (uma vez cada); os relativos usam oof + ytr ---
    mats = {"cal": {}, "te": {}}
    for g in M.GRUPOS:
        mats["cal"][g] = M.matriz_grupo(oof, cal_idx, C_BIN, g, ref=oof, ref_y=ytr)
        mats["te"][g] = M.matriz_grupo(S_te, test_idx, C_BIN, g, ref=oof, ref_y=ytr)

    preds = {}
    for v in M.VARIANTES:
        Fc = M.montar(mats["cal"], v)
        Ft = M.montar(mats["te"], v)
        assinatura = M.assinatura_intrinseca(v)

        base_cal = base_te = None
        if assinatura is not None:
            m_base = moss54.carregar(C_BIN, assinatura)
            if m_base is None:
                log.append(f"⚠️ sem MoSS para {assinatura}")
            else:
                Ic = M.montar(mats["cal"], v, parte="intrinsecas")
                It = M.montar(mats["te"], v, parte="intrinsecas")
                base_cal = safe_rows(m_base.predict(Ic))
                base_te = safe_rows(m_base.predict(It))
                preds[f"smq_base__{v}"] = base_te
                iso = [IsotonicRegression(y_min=0.0, y_max=1.0, increasing="auto",
                                          out_of_bounds="clip")
                       .fit(base_cal[:, c], R_cal[:, c]) for c in range(C_BIN)]
                preds[f"smq_iso__{v}"] = safe_rows(
                    np.column_stack([iso[c].predict(base_te[:, c])
                                     for c in range(C_BIN)]))

        sc_ns = StandardScaler().fit(Fc)
        Xn_cal, Xn_te = sc_ns.transform(Fc), sc_ns.transform(Ft)
        if base_cal is not None:
            X_smq = np.hstack([base_cal, Fc])
            sc_smq = StandardScaler().fit(X_smq)
            Xs_cal = sc_smq.transform(X_smq)
            Xs_te = sc_smq.transform(np.hstack([base_te, Ft]))
        for n, factory in REGRESSORS.items():
            if base_cal is not None:
                preds[f"smq_{n}__{v}"] = safe_rows(
                    factory(rep_seed).fit(Xs_cal, R_cal).predict(Xs_te))
            preds[f"nosyn_{n}__{v}"] = safe_rows(
                factory(rep_seed).fit(Xn_cal, R_cal).predict(Xn_te))

    names = list(preds)
    nb = len(test_idx)
    df = pd.DataFrame({
        "dataset": ds,
        "repetition": rep + 1,
        "modelo": np.repeat([n.split("__")[0] for n in names], nb),
        "variante": np.repeat([n.split("__")[1] for n in names], nb),
        "n_classes_original": C_BIN,
        "batch": np.tile(np.arange(nb), len(names)),
        "prev_real": np.tile(P_real[:, 1], len(names)),
        "prev_pred": np.concatenate([preds[n][:, 1] for n in names]),
        "erro": np.concatenate([np.abs(preds[n] - P_real).mean(axis=1)
                                for n in names]),
    })
    return ds, rep, df, log, time.perf_counter() - t0

# ============================================================
# AGENDADOR
# ============================================================


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--clf", choices=["rf", "lr"], required=True,
                    help="classificador base de TODOS os modelos")
    ap.add_argument("--workers", type=int, default=os.cpu_count() or 1)
    ap.add_argument("--datasets", nargs="*", default=None)
    ap.add_argument("--reps", type=int, default=None,
                    help=f"nº de repetições (padrão {N_REPETITIONS})")
    ap.add_argument("--output", default=None)
    args = ap.parse_args()
    out_csv = args.output or os.path.join(HERE, f"results_mf3_binario_{args.clf}.csv")
    t_start = time.perf_counter()

    datasets = [d for d in UCI_BINARY_DATASETS
                if not args.datasets or d in args.datasets]
    n_reps = args.reps or N_REPETITIONS

    import quapy as qp
    for ds in datasets:                    # baixa/cacheia antes de abrir o pool
        qp.datasets.fetch_UCIBinaryDataset(ds, verbose=False)
    for a in moss54.ASSINATURAS:           # MoSS pronto antes do pool
        if moss54.treinar(C_BIN, a) is None:
            print(f"⚠️  sem curvas sintéticas para o MoSS '{a}'. "
                  f"Rode `git lfs pull` ou defina MOSS_BINARIO_PKL. "
                  f"As variantes com parte intrínseca ficarão sem smq_*.")

    done = set()
    if os.path.exists(out_csv):
        d = pd.read_csv(out_csv, usecols=["dataset", "repetition"])
        done = set(zip(d["dataset"], d["repetition"]))
    pend = [(ds, r) for ds in datasets for r in range(n_reps)
            if (ds, r + 1) not in done]
    print(f"Tarefas pendentes: {len(pend)} (já feitas: {len(done)}) | "
          f"workers: {args.workers} | clf: {args.clf} | "
          f"variantes: {len(M.VARIANTES)} | saída: {out_csv}")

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
                print(f"✅ [{n_done}/{total}] {ds} rep {r + 1} "
                      f"({df.groupby(['modelo', 'variante']).ngroups} modelos, "
                      f"{dt:.0f} s) | decorrido "
                      f"{(time.perf_counter() - t_start) / 3600:.2f} h")
    print(f"\n🏁 Concluído em {(time.perf_counter() - t_start) / 3600:.2f} h; "
          f"falhas: {n_fail}")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        print(traceback.format_exc())
        sys.exit(1)
