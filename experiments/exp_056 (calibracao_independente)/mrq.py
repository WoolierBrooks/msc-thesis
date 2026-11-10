"""exp_056 — MRQ com lotes de calibração independentes dos lotes de teste.

Problema encontrado no exp_055 (revisão da qualificação, 10/11/2026):
  - binário: os lotes de calibração do MRQ usavam a MESMA grade de 21
    prevalências dos lotes de teste (APP); o regressor aprende a "encaixar"
    a predição nos 21 valores e acerta a prevalência exata com frequência;
  - multiclasse: os dois UPP (calibração e teste) usavam random_state =
    semente da repetição, de modo que os 1000 vetores de prevalência da
    calibração eram IGUAIS aos 1000 do teste.

Aqui, só a geração dos lotes de calibração muda:
  - binário: prevalência de cada lote sorteada uniformemente em [0, 1]
    (contínua), 1008 lotes de 500 exemplos, rng = semente + 1_000_000;
  - multiclasse: UPP com random_state = semente + 1_000_000.
Todo o resto (divisão, classificador, escores out-of-fold, lotes de TESTE,
metacaracterísticas, regressores) usa as funções do exp_055, importadas sem
alteração. Só as 9 configurações do MRQ rodam: as referências não usam os
lotes de calibração e continuam as do exp_055, com os mesmos lotes de teste.

Uso
---
    python mrq.py --cenario binario --reps 1 --workers 24          # piloto
    python mrq.py --cenario multiclasse --datasets mhr cmc --reps 1
Tem resume por (dataset, repetição).
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
           "NUMEXPR_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[_v] = "1"

import argparse
import sys
import time
import traceback
from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, wait

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
EXP055 = os.path.join(os.path.dirname(HERE), "exp_055 (quali_final)")
sys.path.insert(0, EXP055)
OFFSET = 1_000_000


def lotes_uniformes(y, n_lotes, tam, rng):
    """Lotes binários com prevalência da classe 1 sorteada em U(0, 1)."""
    idx_c = [np.where(y == c)[0] for c in (0, 1)]
    for _ in range(n_lotes):
        n1 = int(round(rng.uniform() * tam))
        partes = []
        if tam - n1:
            partes.append(rng.choice(idx_c[0], tam - n1, replace=True))
        if n1:
            partes.append(rng.choice(idx_c[1], n1, replace=True))
        idx = np.concatenate(partes)
        rng.shuffle(idx)
        yield idx, np.array([tam - n1, n1]) / tam


def tarefa_binario(ds, rep):
    import binario as B
    import metafeats as M
    from sklearn.model_selection import cross_val_predict, train_test_split
    from sklearn.preprocessing import StandardScaler
    t0 = time.perf_counter()
    rep_seed = B.SEED + rep
    np.random.seed(rep_seed)
    X, y = B.get_data(ds)
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.3, random_state=rep_seed, stratify=y)
    sc = StandardScaler().fit(Xtr)
    Xtr, Xte = sc.transform(Xtr), sc.transform(Xte)
    rng = np.random.default_rng(rep_seed)                       # lotes de teste = exp_055
    teste = list(B.artificial_prevalence_batches(Xte, yte, 2, B.N_TEST_BATCHES, B.BATCH_SIZE, rng))
    test_idx = [i for i, _ in teste]
    P_real = np.array([p for _, p in teste])
    rng_cal = np.random.default_rng(rep_seed + OFFSET)           # calibração independente
    cal = list(lotes_uniformes(ytr, len(teste), B.BATCH_SIZE, rng_cal))
    cal_idx = [i for i, _ in cal]
    R_cal = np.array([p for _, p in cal])
    clf = B.make_clf(rep_seed).fit(Xtr, ytr)
    S_te = clf.predict_proba(Xte)
    oof = cross_val_predict(B.make_clf(rep_seed), Xtr, ytr, cv=B.n_folds(ytr), method="predict_proba")
    mats = {"cal": {}, "te": {}}
    for g in B.GRUPOS:
        mats["cal"][g] = M.matriz_grupo(oof, cal_idx, 2, g, ref=oof, ref_y=ytr)
        mats["te"][g] = M.matriz_grupo(S_te, test_idx, 2, g, ref=oof, ref_y=ytr)
    preds = {}
    for v in B.VARIANTES:
        Fc = np.nan_to_num(M.montar(mats["cal"], v), nan=0.0, posinf=1e6, neginf=-1e6)
        Ft = np.nan_to_num(M.montar(mats["te"], v), nan=0.0, posinf=1e6, neginf=-1e6)
        s = StandardScaler().fit(Fc)
        for n, fab in B.REGRESSORS.items():
            preds[(f"nosyn_{n}", v)] = B.safe_rows(fab(rep_seed).fit(s.transform(Fc), R_cal).predict(s.transform(Ft)))
    keys = list(preds)
    nb = len(test_idx)
    df = pd.DataFrame({
        "dataset": ds, "repetition": rep + 1,
        "modelo": np.repeat([k[0] for k in keys], nb), "variante": np.repeat([k[1] for k in keys], nb),
        "n_classes_original": 2, "batch": np.tile(np.arange(nb), len(keys)),
        "prev_real": np.tile(P_real[:, 1], len(keys)),
        "prev_pred": np.concatenate([preds[k][:, 1] for k in keys]),
        "erro": np.concatenate([np.abs(preds[k] - P_real).mean(axis=1) for k in keys])})
    return ds, rep, df, time.perf_counter() - t0


def tarefa_multiclasse(ds, rep):
    import multiclasse as MC
    import metafeats as M
    from mlquantify.model_selection import UPP
    from mlquantify.utils import get_prev_from_labels
    from sklearn.model_selection import cross_val_predict, train_test_split
    from sklearn.preprocessing import StandardScaler
    t0 = time.perf_counter()
    MC._FIT_CACHE.clear()
    entrada = {e[0]: e for e in MC.ALL_ENTRIES}[ds]
    rep_seed = MC.SEED + rep
    np.random.seed(rep_seed)
    X, y = MC.get_data(*entrada)
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.3, random_state=rep_seed, stratify=y)
    if ds in MC.CAP_DATASETS and len(ytr) > MC.MAX_TRAIN_SAMPLES:
        Xtr, _, ytr, _ = train_test_split(Xtr, ytr, train_size=MC.MAX_TRAIN_SAMPLES,
                                          random_state=rep_seed, stratify=ytr)
    C = len(np.unique(ytr))
    yte = np.array([v if v < C else 0 for v in yte])
    sc = StandardScaler()
    Xtr, Xte = sc.fit_transform(Xtr), sc.transform(Xte)
    clf = MC.make_clf(rep_seed).fit(Xtr, ytr)
    oof = cross_val_predict(MC.make_clf(rep_seed), Xtr, ytr, cv=5, method="predict_proba", n_jobs=1)
    cal_idx = list(UPP(batch_size=MC.BATCH_SIZE, n_prevalences=MC.N_PREV_CALIB, repeats=MC.UPP_REPEATS,
                       random_state=rep_seed + OFFSET).split(Xtr, ytr))       # independente
    R_cal = np.array([MC.safe_prevalence_vector(get_prev_from_labels(ytr[i], classes=np.arange(C)), C)
                      for i in cal_idx])
    test_idx = list(UPP(batch_size=MC.BATCH_SIZE, n_prevalences=MC.N_PREV_TEST, repeats=MC.UPP_REPEATS,
                        random_state=rep_seed).split(Xte, yte))                 # = exp_055
    P_real = np.array([MC.safe_prevalence_vector(get_prev_from_labels(yte[i], classes=np.arange(C)), C)
                       for i in test_idx])
    S_te = clf.predict_proba(Xte)
    mats = {"cal": {}, "te": {}}
    for g in MC.GRUPOS:
        mats["cal"][g] = M.matriz_grupo(oof, cal_idx, C, g, ref=oof, ref_y=ytr)
        mats["te"][g] = M.matriz_grupo(S_te, test_idx, C, g, ref=oof, ref_y=ytr)
    erros = {}
    for v in MC.VARIANTES:
        Fc = np.clip(np.nan_to_num(M.montar(mats["cal"], v), nan=0.0, posinf=1e6, neginf=-1e6), -1e6, 1e6)
        Ft = np.clip(np.nan_to_num(M.montar(mats["te"], v), nan=0.0, posinf=1e6, neginf=-1e6), -1e6, 1e6)
        s = StandardScaler().fit(Fc)
        for n, fab in MC.REGRESSORS.items():
            P = MC.safe_rows(fab(rep_seed).fit(s.transform(Fc), R_cal).predict(s.transform(Ft)), C)
            erros[(f"nosyn_{n}", v)] = np.abs(P - P_real).mean(axis=1)
    keys = list(erros)
    nb = len(test_idx)
    df = pd.DataFrame({
        "dataset": ds, "repetition": rep + 1,
        "modelo": np.repeat([k[0] for k in keys], nb), "variante": np.repeat([k[1] for k in keys], nb),
        "n_classes_original": C, "batch": np.tile(np.arange(nb), len(keys)),
        "erro": np.concatenate([erros[k] for k in keys])})
    MC._FIT_CACHE.clear()
    return ds, rep, df, time.perf_counter() - t0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cenario", choices=["binario", "multiclasse"], required=True)
    ap.add_argument("--datasets", nargs="*", default=None)
    ap.add_argument("--reps", type=int, default=30)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--output", default=None)
    a = ap.parse_args()
    if a.cenario == "binario":
        import binario as B
        nomes, fun = B.UCI_BINARY_DATASETS, tarefa_binario
    else:
        import multiclasse as MC
        nomes, fun = [e[0] for e in MC.ALL_ENTRIES], tarefa_multiclasse
    nomes = [d for d in nomes if not a.datasets or d in a.datasets]
    out = a.output or os.path.join(HERE, f"results_mrq_{a.cenario}.csv")
    feitos = set()
    if os.path.exists(out):
        d = pd.read_csv(out, usecols=["dataset", "repetition"])
        feitos = set(zip(d.dataset, d.repetition))
    pend = [(ds, r) for r in range(a.reps) for ds in nomes if (ds, r + 1) not in feitos]
    print(f"{a.cenario}: {len(pend)} tarefas pendentes | workers {a.workers} | saída {out}", flush=True)
    header = not os.path.exists(out)
    t_ini = time.perf_counter()
    with ProcessPoolExecutor(a.workers) as pool:
        futs = {pool.submit(fun, ds, r): (ds, r) for ds, r in pend}
        n = 0
        while futs:
            prontos, _ = wait(list(futs), return_when=FIRST_COMPLETED)
            for f in prontos:
                ds, r = futs.pop(f)
                try:
                    _, _, df, dt = f.result()
                except Exception:
                    print(f"falhou {ds} rep {r + 1}:\n{traceback.format_exc()}", flush=True)
                    continue
                df.to_csv(out, mode="a", header=header, index=False)
                header = False
                n += 1
                print(f"[{n}/{len(pend)}] {ds} rep {r + 1} ({dt:.0f} s) | decorrido "
                      f"{(time.perf_counter() - t_ini) / 60:.1f} min", flush=True)


if __name__ == "__main__":
    main()
