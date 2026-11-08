"""
Experimento 51.2 — igual ao exp_051, mas com o pymfe SEM a medida "sparsity"
(ver feats.py). Mesmas sementes/batches: comparável 1:1 com o exp_051.

Experimento 51 — ablação de metafeatures (pymfe vs. as 4 features por classe),
parte binária.

Mesmo protocolo do exp_050 binário (30 datasets binários UCI do QuaPy, 30
repetições, 1000 batches de calibração e 1008 de teste APP de 500 instâncias,
um único classificador base escolhido por --clf), só que SEM as baselines e
com cada modelo SMQ/NoSyn repetido nas três variantes de features do
feats.py: atual (4 por classe), pymfe (grupo statistical, sem rótulos) e
ambas. O MoSS base é retreinado por variante (ver moss.py).

Modelos: {smq_base, smq_iso, smq_rf, smq_et, smq_gbr, nosyn_rf, nosyn_et,
nosyn_gbr} x {atual, pymfe, ambas} = 24, nomeados <modelo>_<variante>.

Os batches são gerados com os mesmos rng do exp_050 (rep_seed no teste,
rep_seed + 1_000_000 na calibração), então as três variantes são comparáveis
entre si E com os resultados do exp_050.

Uso
---
    python ablacao_binario.py --clf rf --workers 12
    python ablacao_binario.py --clf lr --datasets iris.1 --reps 1 --output teste.csv
Tem resume por (dataset, repetição).
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
           "NUMEXPR_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[_v] = "1"

import argparse
import functools
import importlib.util
import sys
import time
import traceback
import warnings
from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, wait

import numpy as np
import pandas as pd
from sklearn.isotonic import IsotonicRegression
from sklearn.model_selection import cross_val_predict, train_test_split
from sklearn.preprocessing import StandardScaler

import feats
import moss as moss_mod

print = functools.partial(print, flush=True)
warnings.filterwarnings("ignore")

HERE = os.path.dirname(os.path.abspath(__file__))
EXP050 = os.path.join(os.path.dirname(HERE), "exp_050 (classificador_padronizado)", "binario.py")


def _load_exp050():
    spec = importlib.util.spec_from_file_location("exp050_binario", EXP050)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["exp050_binario"] = mod
    spec.loader.exec_module(mod)
    return mod


E = _load_exp050()          # protocolo, datasets, batches e classificador do exp_050
C_BIN = 2

# ============================================================
# UMA TAREFA = (dataset, repetição)
# ============================================================


def run_task(ds, rep, kind):
    t0 = time.perf_counter()
    rep_seed = E.SEED + rep
    np.random.seed(rep_seed)
    X_all, y_all = E.get_data(ds)
    Xtr, Xte, ytr, yte = train_test_split(X_all, y_all, test_size=0.3,
                                          random_state=rep_seed, stratify=y_all)
    sc = StandardScaler().fit(Xtr)
    Xtr, Xte = sc.transform(Xtr), sc.transform(Xte)
    log = []

    # --- batches idênticos aos do exp_050 ---
    rng = np.random.default_rng(rep_seed)
    test = list(E.artificial_prevalence_batches(Xte, yte, 2, E.N_TEST_BATCHES,
                                                E.BATCH_SIZE, rng))
    test_idx = [i for i, _ in test]
    P_real = np.array([p for _, p in test])

    rng_cal = np.random.default_rng(rep_seed + E.CALIB_SEED_OFFSET)
    cal = list(E.artificial_prevalence_batches(Xtr, ytr, 2, E.N_CALIB_BATCHES,
                                               E.BATCH_SIZE, rng_cal))
    cal_idx = [i for i, _ in cal]
    R_cal = np.array([p for _, p in cal])

    # --- classificador base único (o mesmo do exp_050) ---
    clf = E.make_clf(rep_seed, kind).fit(Xtr, ytr)
    S_te = clf.predict_proba(Xte)
    k = E.n_folds(ytr)
    oof = cross_val_predict(E.make_clf(rep_seed, kind), Xtr, ytr, cv=k,
                            method="predict_proba", n_jobs=E.N_JOBS)

    # --- features: atual e pymfe uma vez; ambas = hstack ---
    F = {}
    for nome, scores, idx in (("cal", oof, cal_idx), ("te", S_te, test_idx)):
        a = feats.extrair_batches(scores, idx, C_BIN, "atual")
        p = feats.extrair_batches(scores, idx, C_BIN, "pymfe")
        F[nome] = {"atual": a, "pymfe": p, "ambas": np.hstack([a, p])}

    preds = {}
    for v in feats.VARIANTES:
        m_base = moss_mod.carregar(C_BIN, v)
        if m_base is None:
            log.append(f"⚠️ sem MoSS para {v}")
            continue
        Fc, Ft = F["cal"][v], F["te"][v]
        base_cal = E.safe_rows(m_base.predict(Fc))
        base_te = E.safe_rows(m_base.predict(Ft))
        preds[f"smq_base_{v}"] = base_te

        iso = [IsotonicRegression(y_min=0.0, y_max=1.0, increasing="auto",
                                  out_of_bounds="clip").fit(base_cal[:, c], R_cal[:, c])
               for c in range(C_BIN)]
        preds[f"smq_iso_{v}"] = E.safe_rows(
            np.column_stack([iso[c].predict(base_te[:, c]) for c in range(C_BIN)]))

        X_smq = np.hstack([base_cal, Fc])
        sc_smq = StandardScaler().fit(X_smq)
        Xs_cal, Xs_te = sc_smq.transform(X_smq), sc_smq.transform(np.hstack([base_te, Ft]))
        sc_ns = StandardScaler().fit(Fc)
        Xn_cal, Xn_te = sc_ns.transform(Fc), sc_ns.transform(Ft)
        for n, factory in E.REGRESSORS.items():
            preds[f"smq_{n}_{v}"] = E.safe_rows(
                factory(rep_seed).fit(Xs_cal, R_cal).predict(Xs_te))
            preds[f"nosyn_{n}_{v}"] = E.safe_rows(
                factory(rep_seed).fit(Xn_cal, R_cal).predict(Xn_te))

    names = list(preds)
    nb = len(test_idx)
    df = pd.DataFrame({
        "dataset": ds,
        "repetition": rep + 1,
        "modelo": np.repeat(names, nb),
        "variante": np.repeat([n.rsplit("_", 1)[1] for n in names], nb),
        "n_classes_original": C_BIN,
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
    out_csv = args.output or os.path.join(HERE, f"results_ablacao_binario_{args.clf}.csv")
    t_start = time.perf_counter()

    datasets = [d for d in E.UCI_BINARY_DATASETS if not args.datasets or d in args.datasets]
    n_reps = args.reps or E.N_REPETITIONS
    for ds in datasets:
        E.qp.datasets.fetch_UCIBinaryDataset(ds, verbose=False)
    for v in feats.VARIANTES:                 # MoSS pronto antes de abrir o pool
        moss_mod.treinar(C_BIN, v)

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
