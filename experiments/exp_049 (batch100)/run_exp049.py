"""
exp_049: o exp_046 com batches de 100 instâncias (em vez de 500).

O que roda
----------
  [oraculo]  CC, PCC, ACC, PACC, DyS, KDEyML, EMQ   (baselines QuaPy)
             smq_base, smq_iso, smq_rf, smq_et, smq_gbr
             nosyn_rf, nosyn_et, nosyn_gbr
  [smq_llp]  smq_llp_* (5) e nosyn_llp_* (3), para cada (regime, bag_size)

Ficam de fora os métodos LLP puros (EPRM, MeanMap, InvCal, AlterSVM), que são
os caros e não fazem parte deste recorte.

Diferença para o exp_046
------------------------
BATCH_SIZE = 100 em tudo: batches de teste, batches de calibração do SMQ
(oráculo) e o alvo de tamanho das uniões de bags do smq_llp (k_max =
BATCH_SIZE // r_tipico). O resto é idêntico: mesmos datasets, mesmas 30
repetições, mesmo split (SEED + rep), mesmo classificador, mesmos regressores
e mesmas sementes.

Como ele reaproveita o código do exp_046
----------------------------------------
Carrega llp_vs_quantification.py (como E) e run_smq_complementar.py (como C,
que traz as versões vetorizadas do SMQ) da pasta do exp_046, e aplica o mesmo
remendo do run_nosyn.py para que os regressores sem MoSS sintético sejam
treinados junto com os do SMQ, com as mesmas features de calibração.

Não há pareamento com CSV anterior: com batches de 100 os números são novos,
então não existem as colunas "pareado"/"smq_drift". O fluxo de números
aleatórios é o mesmo do exp_046 (rng consumido pelos batches de teste e depois
pelas bags, na mesma ordem; rng_smq separado para o SMQ), mas os batches em si
mudam porque o tamanho mudou.

Uso
---
    python run_exp049.py                  # tudo
    python run_exp049.py --workers 24
    python run_exp049.py --datasets iris.1 --reps 1    # teste rápido

Saída: results_exp049.csv (mesmas colunas do results_llp_vs_quantification.csv).
Tem resume por (dataset, repetição).
"""

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
           "NUMEXPR_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[_v] = "1"

import argparse
import contextlib
import io
import math
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
EXP046 = os.path.join(os.path.dirname(HERE), "exp_046 (llp)")
OUT_CSV = os.path.join(HERE, "results_exp049.csv")

BATCH_SIZE = 100
BASELINES = ["CC", "PCC", "ACC", "PACC", "DyS", "KDEyML", "EMQ"]

COLUMNS = ["dataset", "grupo", "metodo", "regime", "bag_size", "n_bags",
           "bag_prop_std", "bag_purity_mean", "ae_mean", "ae_std", "ae_median",
           "rae_mean", "rae_std", "rae_median", "n_batches", "inst_error",
           "inst_bal_error", "repeticao"]

C = None      # módulo run_smq_complementar (que carrega o principal como C.E)
_moss = None


def load_complementar():
    """Igual ao run_nosyn.py: o run_smq_complementar.py veio de um notebook com
    todo o código indentado, daí o dedent. Carregado a partir da pasta do
    exp_046, que é onde estão o script principal e o pkl do MoSS."""
    import textwrap
    import types
    cwd = os.getcwd()
    os.chdir(EXP046)
    try:
        path = os.path.join(EXP046, "run_smq_complementar.py")
        with open(path, encoding="utf-8") as f:
            src = textwrap.dedent(f.read())
        mod = types.ModuleType("run_smq_complementar")
        mod.__file__ = path
        sys.modules[mod.__name__] = mod
        with contextlib.redirect_stdout(io.StringIO()):
            exec(compile(src, path, "exec"), mod.__dict__)
    finally:
        os.chdir(cwd)
    mod.E.N_JOBS = 1
    mod.E.MOSS_BINARY_PKL = os.path.join(EXP046, "moss_binario_lite.pkl")
    mod.E.BATCH_SIZE = BATCH_SIZE          # <<< a mudança do exp_049
    return mod


def _install_nosyn():
    """Mesmo remendo do run_nosyn.py: fit_calibration_fast / predict_all também
    treinam e aplicam os regressores que usam SÓ as 8 metafeatures do batch."""
    fit_orig, predict_orig = C.fit_calibration_fast, C.predict_all

    def fit_calibration_fast(moss, F_cal, real, seed):
        scaler, cal, iso = fit_orig(moss, F_cal, real, seed)
        sc_ns = C.StandardScaler().fit(F_cal)
        Xs = sc_ns.transform(F_cal)
        cal["__nosyn__"] = (sc_ns, {name: factory(seed).fit(Xs, real)
                                    for name, factory in C.E.REGRESSOR_FACTORIES_SMQ.items()})
        return scaler, cal, iso

    def predict_all(moss, scaler, cal, iso, F, prefix):
        sc_ns, models = cal.pop("__nosyn__")
        out = predict_orig(moss, scaler, cal, iso, F, prefix)
        ns_prefix = prefix.replace("smq", "nosyn", 1)
        Xs = sc_ns.transform(F)
        for name, m in models.items():
            out[f"{ns_prefix}_{name}"] = C.safe_rows(m.predict(Xs))
        return out

    C.fit_calibration_fast = fit_calibration_fast
    C.predict_all = predict_all


def _init_worker():
    global C, _moss
    C = load_complementar()
    C.print = lambda *a, **k: None
    C.E.print = C.print
    _install_nosyn()
    _moss = C.E.load_moss_base_binary()


_DATA = {}


def _load_dataset(ds):
    if ds not in _DATA:
        d = C.E.qp.datasets.fetch_UCIBinaryDataset(ds, verbose=False)
        tr, te = d.train_test
        _DATA.clear()
        _DATA[ds] = (np.vstack([tr.instances, te.instances]),
                     np.concatenate([tr.labels, te.labels]).astype(int))
    return _DATA[ds]


def run_rep(ds, X_all, y_all, rep):
    """Uma repetição completa: baselines + SMQ + nosyn, todos nos MESMOS
    batches de teste. Espelha run_rep do run_smq_complementar.py (mesmo split,
    mesmo fluxo dos dois rngs) e a parte de baselines do run_one_rep."""
    E = C.E
    rep_seed = E.SEED + rep
    Xtr, Xte, ytr, yte = C.train_test_split(
        X_all, y_all, test_size=0.3, random_state=rep_seed, stratify=y_all)
    sc = C.StandardScaler().fit(Xtr)
    Xtr, Xte = sc.transform(Xtr), sc.transform(Xte)

    rng = np.random.default_rng(rep_seed)
    rng_smq = np.random.default_rng(rep_seed + C.SMQ_SEED_OFFSET)

    test = list(E.artificial_prevalence_batches(Xte, yte, 2, E.N_TEST_BATCHES,
                                                E.BATCH_SIZE, rng))
    test_idx = [i for i, _ in test]
    P_real = np.array([p for _, p in test])

    rows = []
    oracle_cfg = dict(regime="oraculo", bag_size=np.nan, n_bags=np.nan,
                      bag_prop_std=np.nan, bag_purity_mean=np.nan)

    def emit_summ(results, grupo, cfg, inst):
        for name, summ in results.items():
            rows.append(dict(dataset=ds, grupo=grupo, metodo=name, **cfg,
                             **summ, **inst, repeticao=rep + 1))

    def emit_preds(preds, grupo, cfg, inst, n_train):
        emit_summ({name: C.summarize_preds(P_hat, P_real, n_train)
                   for name, P_hat in preds.items()}, grupo, cfg, inst)

    # ---------------- [oraculo] baselines QuaPy ----------------
    lr_inst = E.instance_errors(yte, E.make_lr().fit(Xtr, ytr).predict(Xte))
    for name in BASELINES:
        try:
            model = E.fit_baseline(name, Xtr, ytr)
        except Exception as e:
            print(f"   ⚠️  {ds} rep {rep + 1}: {name} falhou: {e}", flush=True)
            continue
        res = E.evaluate_on_batches(
            test, lambda idx, m=model, n=name: {n: m.quantify(Xte[idx])}, len(ytr))
        emit_summ(res, "oraculo", oracle_cfg, lr_inst)

    # ---------------- [oraculo] SMQ + nosyn ----------------
    preds, te_scores = C.smq_oracle_fast(_moss, Xtr, ytr, Xte, rep_seed, rng_smq, test_idx)
    emit_preds(preds, "oraculo", oracle_cfg,
               E.instance_errors(yte, te_scores.argmax(axis=1)), len(ytr))

    # ---------------- [smq_llp] SMQ + nosyn sobre as bags ----------------
    for regime in E.BAG_REGIMES:
        for r in E.BAG_SIZES:
            n_bags = max(E.MIN_TRAIN_BAGS, math.ceil(len(ytr) / r))
            bag_idx, props = E.make_llp_bags(ytr, r, n_bags, regime, rng)
            cfg = dict(regime=regime, bag_size=r, n_bags=n_bags,
                       bag_prop_std=float(props.std()),
                       bag_purity_mean=float(np.maximum(props, 1 - props).mean()))
            bags = E.LLPBags([Xtr[i] for i in bag_idx], props)
            try:
                preds, te_scores = C.smq_llp_fast(_moss, bags, rep_seed, rng_smq,
                                                  Xte, test_idx)
            except Exception as e:
                print(f"   ⚠️  {ds} rep {rep + 1}: SMQ_LLP ({regime}, r={r}) "
                      f"falhou: {e}", flush=True)
                continue
            emit_preds(preds, "smq_llp", cfg,
                       E.instance_errors(yte, te_scores.argmax(axis=1)),
                       bags.n_instances)
    return rows


def run_task(ds, rep):
    t0 = time.perf_counter()
    X_all, y_all = _load_dataset(ds)
    rows = run_rep(ds, X_all, y_all, rep)
    return ds, rep, rows, time.perf_counter() - t0


def main():
    global C
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=max(1, (os.cpu_count() or 2) - 2))
    ap.add_argument("--datasets", nargs="*", default=None)
    ap.add_argument("--reps", type=int, default=None, help="só as N primeiras repetições")
    args = ap.parse_args()

    C = load_complementar()
    E = C.E

    done = set()
    if os.path.exists(OUT_CSV):
        o = pd.read_csv(OUT_CSV, usecols=["dataset", "repeticao"])
        done = set(zip(o["dataset"], o["repeticao"].astype(int)))

    datasets = [d for d in E.get_active_dataset_list()
                if not args.datasets or d in args.datasets]
    n_reps = args.reps or E.N_REPETITIONS
    pend = [(d, rp) for d in datasets for rp in range(1, n_reps + 1)
            if (d, rp) not in done]

    # baixa/carrega os datasets antes do pool e ordena do maior para o menor
    sizes = {}
    for ds in {d for d, _ in pend}:
        dd = E.qp.datasets.fetch_UCIBinaryDataset(ds, verbose=False)
        tr, te = dd.train_test
        sizes[ds] = (len(tr) + len(te)) * tr.instances.shape[1]
    pend.sort(key=lambda k: (-sizes[k[0]], k[0], k[1]))

    print(f"BATCH_SIZE = {BATCH_SIZE} | pares pendentes: {len(pend)} "
          f"(já feitos: {len(done)}) | workers: {args.workers}")
    print(f"Saída: {OUT_CSV}", flush=True)

    t_start, n_done = time.perf_counter(), 0
    with ProcessPoolExecutor(max_workers=args.workers, initializer=_init_worker) as pool:
        futs = {pool.submit(run_task, d, rp - 1): (d, rp) for d, rp in pend}
        for fut in as_completed(futs):
            d, rp = futs[fut]
            try:
                ds, rep, rows, dt = fut.result()
            except Exception as e:
                print(f"❌ {d} rep {rp}: {e!r}", flush=True)
                continue
            pd.DataFrame(rows).reindex(columns=COLUMNS).to_csv(
                OUT_CSV, mode="a", header=not os.path.exists(OUT_CSV), index=False)
            n_done += 1
            el = time.perf_counter() - t_start
            print(f"✅ [{n_done}/{len(pend)}] {ds} rep {rep + 1} ({len(rows)} linhas, "
                  f"{dt:.0f}s) | decorrido {el / 60:.1f} min, "
                  f"faltam ~{(len(pend) - n_done) * el / n_done / 60:.1f} min", flush=True)

    print(f"\n🏁 Concluído em {(time.perf_counter() - t_start) / 60:.1f} min")


if __name__ == "__main__":
    main()
