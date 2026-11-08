"""
Experimento 52 — busca de metafeatures para o SMQ/NoSyn, parte binária.

Mesmo protocolo do exp_050/exp_051 binário (30 datasets binários UCI do QuaPy,
30 repetições, 1000 batches de calibração e 1008 de teste APP de 500
instâncias, um único classificador base escolhido por --clf, mesmos rng), sem
baselines, com os modelos SMQ/NoSyn repetidos em cada variante de metafeatures
do metafeats.py:

    momentos          as 4 por classe de hoje (baseline)
    quantis           11 quantis + histograma de 10 bins por classe
    decisao           fração de argmax (CC), confiança, entropia, margem
    drift             KS, Wasserstein, dif. de média e log-razão de dp contra
                      os scores OOF do treino  (sem MoSS: só nosyn_*)
    mom_qua           momentos + quantis
    mom_qua_dec       momentos + quantis + decisao
    completo          momentos + quantis + decisao + drift
    completo_pymfe    completo + o grupo statistical do pymfe (exp_051)

O MoSS base é retreinado por conjunto de grupos INTRÍNSECOS (moss52.py); o
grupo drift só entra no calibrador, porque as curvas sintéticas não têm
scores de treino de referência.

Modelos por variante: smq_base, smq_iso, smq_{rf,et,gbr}, nosyn_{rf,et,gbr}
(na variante drift, só os nosyn_*), nomeados <modelo>__<variante>.

Uso
---
    python ablacao_binario.py --clf rf --workers 10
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

import metafeats as M
# exp_052.2 binário: só a variante que usa o pymfe é re-rodada (as outras 7 são
# idênticas às do exp_052 com as mesmas sementes; o boxplot junta via --base)
M.VARIANTES = {"completo_pymfe": M.VARIANTES["completo_pymfe"]}
import moss52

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


E = _load_exp050()
C_BIN = 2
GRUPOS = ("momentos", "quantis", "decisao", "pymfe", "drift")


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

    # --- batches idênticos aos do exp_050/exp_051 ---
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

    # --- classificador base único ---
    clf = E.make_clf(rep_seed, kind).fit(Xtr, ytr)
    S_te = clf.predict_proba(Xte)
    k = E.n_folds(ytr)
    oof = cross_val_predict(E.make_clf(rep_seed, kind), Xtr, ytr, cv=k,
                            method="predict_proba", n_jobs=E.N_JOBS)

    # --- matrizes de features por grupo (uma vez cada) ---
    # referência do drift: os scores OOF do treino inteiro
    mats = {"cal": {}, "te": {}}
    for g in GRUPOS:
        mats["cal"][g] = M.matriz_grupo(oof, cal_idx, C_BIN, g, ref=oof)
        mats["te"][g] = M.matriz_grupo(S_te, test_idx, C_BIN, g, ref=oof)

    preds = {}
    for v in M.VARIANTES:
        Fc = M.montar(mats["cal"], v)
        Ft = M.montar(mats["te"], v)
        assinatura = M.assinatura_intrinseca(v)

        base_cal = base_te = None
        if assinatura is not None:
            m_base = moss52.carregar(C_BIN, assinatura)
            if m_base is None:
                log.append(f"⚠️ sem MoSS para {assinatura}")
            else:
                Ic = M.montar(mats["cal"], v, parte="intrinsecas")
                It = M.montar(mats["te"], v, parte="intrinsecas")
                base_cal = E.safe_rows(m_base.predict(Ic))
                base_te = E.safe_rows(m_base.predict(It))
                preds[f"smq_base__{v}"] = base_te
                iso = [IsotonicRegression(y_min=0.0, y_max=1.0, increasing="auto",
                                          out_of_bounds="clip").fit(base_cal[:, c], R_cal[:, c])
                       for c in range(C_BIN)]
                preds[f"smq_iso__{v}"] = E.safe_rows(
                    np.column_stack([iso[c].predict(base_te[:, c]) for c in range(C_BIN)]))

        sc_ns = StandardScaler().fit(Fc)
        Xn_cal, Xn_te = sc_ns.transform(Fc), sc_ns.transform(Ft)
        if base_cal is not None:
            X_smq = np.hstack([base_cal, Fc])
            sc_smq = StandardScaler().fit(X_smq)
            Xs_cal = sc_smq.transform(X_smq)
            Xs_te = sc_smq.transform(np.hstack([base_te, Ft]))
        for n, factory in E.REGRESSORS.items():
            if base_cal is not None:
                preds[f"smq_{n}__{v}"] = E.safe_rows(
                    factory(rep_seed).fit(Xs_cal, R_cal).predict(Xs_te))
            preds[f"nosyn_{n}__{v}"] = E.safe_rows(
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
        "erro": np.concatenate([np.abs(preds[n] - P_real).mean(axis=1) for n in names]),
    })
    return ds, rep, df, log, time.perf_counter() - t0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--clf", choices=["rf", "lr"], required=True)
    ap.add_argument("--workers", type=int, default=os.cpu_count() or 1)
    ap.add_argument("--datasets", nargs="*", default=None)
    ap.add_argument("--reps", type=int, default=None)
    ap.add_argument("--output", default=None)
    args = ap.parse_args()
    out_csv = args.output or os.path.join(HERE, f"results_metafeats_binario_{args.clf}.csv")
    t_start = time.perf_counter()

    datasets = [d for d in E.UCI_BINARY_DATASETS if not args.datasets or d in args.datasets]
    n_reps = args.reps or E.N_REPETITIONS
    for ds in datasets:
        E.qp.datasets.fetch_UCIBinaryDataset(ds, verbose=False)
    for a in moss52.ASSINATURAS:
        moss52.treinar(C_BIN, a)

    done = set()
    if os.path.exists(out_csv):
        d = pd.read_csv(out_csv, usecols=["dataset", "repetition"])
        done = set(zip(d["dataset"], d["repetition"]))
    pend = [(ds, r) for ds in datasets for r in range(n_reps) if (ds, r + 1) not in done]
    print(f"Tarefas pendentes: {len(pend)} (já feitas: {len(done)}) | workers: {args.workers} | "
          f"clf: {args.clf} | variantes: {len(M.VARIANTES)} | saída: {out_csv}")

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
                      f"({df.groupby(['modelo', 'variante']).ngroups} modelos, {dt:.0f} s) | "
                      f"decorrido {(time.perf_counter() - t_start) / 3600:.2f} h")
    print(f"\n🏁 Concluído em {(time.perf_counter() - t_start) / 3600:.2f} h; falhas: {n_fail}")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        print(traceback.format_exc())
        sys.exit(1)
