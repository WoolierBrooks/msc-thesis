"""
Script complementar: DyS e EMQ em regime LLP, usando os scores do LLP_EPRM,
PAREADOS com results_llp_vs_quantification.csv (mesmos splits, mesmas bags,
mesmos 1008 batches de teste).

Métodos (grupo "llp")
---------------------
- LLP_EPRM_EMQ: EM de Saerens et al. (o EMQ do QuaPy, mesmo EPSILON e
  MAX_ITER) sobre as posteriores P(y=1|x) do LLP_EPRM treinado em TODAS as bags.
  A prevalência de treino que o EM precisa vem das bags:
  sum_b n_b * pi_b / sum_b n_b. Nenhum rótulo individual é usado.

- LLP_EPRM_DyS: o DyS do QuaPy (histogramas de densidade com 8 bins em [0, 1],
  distância de Hellinger, busca ternária com tol=1e-5), só que os histogramas
  POR CLASSE do treino, que o DyS supervisionado tira dos rótulos, aqui são
  estimados das bags por desmistura. O histograma dos scores da bag b é
  pi_b * H+ + (1 - pi_b) * H-, então H+ e H- saem por mínimos quadrados não
  negativos, ponderados por n_b, bin a bin (a mesma ideia do MeanMap, aplicada
  aos histogramas em vez das médias). Os scores das bags são out-of-fold POR BAG
  (5 folds de bags, EPRM treinado nas outras), como no SMQ_LLP e como o
  val_split=5 do DyS do oráculo. No teste, o scorer é o EPRM treinado em todas
  as bags (o mesmo do LLP_EPRM_CC/PCC e do EMQ).
  Com r = 1 as bags são rotuladas e H+/H- são exatamente os histogramas por
  classe (sanity check); no regime "iid" com r grande as proporções quase não
  variam entre bags e a desmistura fica mal condicionada, a mesma limitação do
  MeanMap.

Pareamento
----------
Mesmo esquema do run_sota_nn.py: no run original o rng de cada repetição só foi
consumido pelos batches de teste e depois pelas bags de cada (regime, r), nessa
ordem. Este script consome o rng na mesma ordem e usa rngs SEPARADOS para os
folds do DyS. Por repetição, confere:
  (a) n_bags, bag_prop_std e bag_purity_mean de cada configuração contra o CSV;
  (b) o AE médio do CC do oráculo contra o CSV (dados, split e batches de teste);
  (c) o AE médio do LLP_EPRM_PCC recalculado contra o CSV (mesmo classificador
      EPRM). A coluna eprm_drift guarda |AE recalculado - AE do CSV|.
pareado=True quando (a), (b) e (c) passam.

Uso
---
    python run_llp_dys_emq.py                      # tudo, 1 worker por núcleo
    python run_llp_dys_emq.py --workers 16
    python run_llp_dys_emq.py --datasets iris.1 --reps 1   # teste rápido

Saída: results_llp_dys_emq.csv, com as colunas do CSV base + pareado e
eprm_drift. Tem resume.
"""

import os

# cada worker roda single-thread; o paralelismo é entre repetições
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
           "NUMEXPR_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[_v] = "1"

import argparse
import contextlib
import gc
import importlib.util
import io
import math
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed

import numpy as np
import pandas as pd
from scipy.optimize import nnls

HERE = os.path.dirname(os.path.abspath(__file__))
MAIN_SCRIPT_FILE = "llp_vs_quantification.py"
BASE_CSV = "results_llp_vs_quantification.csv"
OUT_CSV = "results_llp_dys_emq.csv"

TOL_BAGS = 1e-9
TOL_CC = 1e-3
TOL_EPRM = 1e-3
DYS_SEED_OFFSET = 777_000   # rng próprio dos folds do DyS (não toca no rng das bags)
DYS_FOLDS = 5
DYS_BINS = 8
DYS_TOL = 1e-5

E = None


def _instalar_compat_read_csv():
    """pandas 3 removeu delim_whitespace, que o QuaPy usa no german."""
    from pandas.io.parsers import read_csv as read_csv_original

    def read_csv_compat(*args, **kwargs):
        if kwargs.pop("delim_whitespace", False):
            kwargs["sep"] = r"\s+"
        return read_csv_original(*args, **kwargs)

    pd.read_csv = read_csv_compat


def carregar_script_principal():
    caminho = os.path.join(HERE, MAIN_SCRIPT_FILE)
    nome = os.path.splitext(os.path.basename(caminho))[0]
    spec = importlib.util.spec_from_file_location(nome, caminho)
    modulo = importlib.util.module_from_spec(spec)
    sys.modules[nome] = modulo
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(modulo)
    return modulo


# ============================================================
# EMQ e DyS vetorizados sobre os batches de teste
# ============================================================

def emq_batches(P, tr_p1):
    """EMQ.EM do QuaPy aplicado a cada batch. P: (n_batches, n_inst) com
    P(y=1|x). Mesmos passos, EPSILON e MAX_ITER; cada batch para na própria
    iteração de convergência."""
    eps, max_iter = E.EMQ.EPSILON, E.EMQ.MAX_ITER
    Ptr = np.array([1 - tr_p1, tr_p1], dtype=float)
    if np.prod(Ptr) == 0:
        Ptr += eps
        Ptr /= Ptr.sum()
    Px = np.stack([1 - P, P], axis=-1)                      # (B, n, 2)
    qs = np.tile(Ptr, (len(P), 1))                           # (B, 2)
    qs_prev = None
    active = np.ones(len(P), dtype=bool)
    s = 0
    while active.any() and s < max_iter:
        a = np.where(active)[0]
        ps = (qs[a] / Ptr)[:, None, :] * Px[a]
        ps /= ps.sum(axis=2, keepdims=True)
        new = ps.mean(axis=1)
        if qs_prev is not None and s > 10:
            conv = np.abs(new - qs_prev[a]).mean(axis=1) < eps
        else:
            conv = np.zeros(len(a), dtype=bool)
        qs[a] = new
        if qs_prev is None:
            qs_prev = qs.copy()
        else:
            qs_prev[a] = new
        active[a[conv]] = False
        s += 1
    return qs


def density_hist(P):
    """np.histogram(..., bins=8, range=(0, 1), density=True) por linha."""
    P = np.atleast_2d(P)
    b = np.clip((P * DYS_BINS).astype(int), 0, DYS_BINS - 1)   # último bin fechado em 1
    H = np.zeros((len(P), DYS_BINS))
    np.add.at(H, (np.repeat(np.arange(len(P)), P.shape[1]), b.ravel()), 1.0)
    return H * DYS_BINS / P.shape[1]


def dys_batches(P, Hpos, Hneg):
    """DyS.aggregate do QuaPy (Hellinger + busca ternária) para cada batch."""
    Ht = np.sqrt(density_hist(P))                            # (B, k)

    def dist(prev):
        mix = prev[:, None] * Hpos + (1 - prev[:, None]) * Hneg
        return np.sqrt(((np.sqrt(mix) - Ht) ** 2).sum(axis=1))

    left, right = np.zeros(len(P)), np.ones(len(P))
    while abs(right[0] - left[0]) >= DYS_TOL:                # mesmo nº de passos p/ todos
        lt = left + (right - left) / 3
        rt = right - (right - left) / 3
        go_right = dist(lt) > dist(rt)
        left = np.where(go_right, lt, left)
        right = np.where(go_right, right, rt)
    return (left + right) / 2


def unmix_histograms(H_bags, props, sizes):
    """H_b ≈ pi_b * H+ + (1 - pi_b) * H-, NNLS ponderado por n_b, bin a bin.
    Devolve densidades (soma = n_bins, como density=True)."""
    w = np.sqrt(sizes.astype(float))
    A = np.column_stack([props, 1 - props]) * w[:, None]
    Hpos, Hneg = np.zeros(DYS_BINS), np.zeros(DYS_BINS)
    for k in range(DYS_BINS):
        (Hpos[k], Hneg[k]), _ = nnls(A, H_bags[:, k] * w)
    for H in (Hpos, Hneg):
        s = H.sum()
        H[:] = H * DYS_BINS / s if s > 0 else 1.0
    return Hpos, Hneg


def fit_dys_llp(bags, rng):
    """Scores out-of-fold por bag (como no fit_smq_llp) -> histogramas por bag
    -> desmistura em H+ e H-."""
    oof = np.zeros(bags.n_instances)
    n_folds = min(DYS_FOLDS, bags.n_bags)
    folds = np.array_split(rng.permutation(bags.n_bags), n_folds)
    for k in range(n_folds):
        tr = np.concatenate([folds[j] for j in range(n_folds) if j != k])
        m = E.LLP_EPRM().fit(bags.subset(tr))
        for b in folds[k]:
            oof[bags.bag_slice(b)] = m.predict_proba(bags.bags_X[b])[:, 1]
    H_bags = np.vstack([density_hist(oof[bags.bag_slice(b)][None, :])[0]
                        for b in range(bags.n_bags)])
    return unmix_histograms(H_bags, bags.props, bags.sizes)


# ============================================================
# UMA REPETIÇÃO
# ============================================================

def summarize_preds(p1_hat, P_real, n_train):
    """AE e RAE por batch, idênticos a E.ae / E.rae, depois resumidos."""
    p1_hat = np.clip(np.nan_to_num(p1_hat, nan=0.5), 0, 1)
    P_hat = np.column_stack([1 - p1_hat, p1_hat])
    ae = np.abs(P_hat - P_real).mean(axis=1)
    eps = 1.0 / (2 * n_train)
    ph = (P_hat + eps) / (P_hat.sum(axis=1, keepdims=True) + 2 * eps)
    pt = (P_real + eps) / (P_real.sum(axis=1, keepdims=True) + 2 * eps)
    rae = (np.abs(ph - pt) / pt).mean(axis=1)
    return E.summarize_method_results(ae, rae)


_DATA = {}


def _load_dataset(ds):
    if ds not in _DATA:
        d = E.qp.datasets.fetch_UCIBinaryDataset(ds, verbose=False)
        tr, te = d.train_test
        _DATA.clear()
        _DATA[ds] = (np.vstack([tr.instances, te.instances]),
                     np.concatenate([tr.labels, te.labels]).astype(int))
    return _DATA[ds]


def run_rep(ds, rep, base_cfg, cc_ref, eprm_ref):
    """base_cfg: {(regime, r): (n_bags, std, purity)}; cc_ref: AE do CC do
    oráculo; eprm_ref: {(regime, r): AE do LLP_EPRM_PCC}, tudo do CSV base."""
    t0 = time.perf_counter()
    X_all, y_all = _load_dataset(ds)
    rep_seed = E.SEED + rep
    Xtr, Xte, ytr, yte = E.train_test_split(
        X_all, y_all, test_size=0.3, random_state=rep_seed, stratify=y_all)
    sc = E.StandardScaler().fit(Xtr)
    Xtr, Xte = sc.transform(Xtr), sc.transform(Xte)

    rng = np.random.default_rng(rep_seed)   # mesmo fluxo do run original
    test = list(E.artificial_prevalence_batches(Xte, yte, 2, E.N_TEST_BATCHES, E.BATCH_SIZE, rng))
    S_te = np.stack([i for i, _ in test])   # (1008, 500)
    P_real = np.array([p for _, p in test])

    cc_pred = E.make_lr().fit(Xtr, ytr).predict(Xte).astype(float)
    p1 = cc_pred[S_te].mean(axis=1)
    cc_ae = float(np.abs(np.column_stack([1 - p1, p1]) - P_real).mean(axis=1).mean())
    cc_ok = cc_ref is not None and abs(cc_ae - cc_ref) <= TOL_CC

    rows, n_bad = [], 0
    cfg_id = 0
    for regime in E.BAG_REGIMES:
        for r in E.BAG_SIZES:
            cfg_id += 1
            n_bags = max(E.MIN_TRAIN_BAGS, math.ceil(len(ytr) / r))
            bag_idx, props = E.make_llp_bags(ytr, r, n_bags, regime, rng)
            bags = E.LLPBags([Xtr[i] for i in bag_idx], props)
            # a partir daqui ytr não é usado
            cfg = dict(regime=regime, bag_size=r, n_bags=n_bags,
                       bag_prop_std=float(props.std()),
                       bag_purity_mean=float(np.maximum(props, 1 - props).mean()))
            ref = base_cfg.get((regime, r))
            bag_ok = (ref is not None and ref[0] == n_bags
                      and abs(ref[1] - cfg["bag_prop_std"]) <= TOL_BAGS
                      and abs(ref[2] - cfg["bag_purity_mean"]) <= TOL_BAGS)

            scorer = E.LLP_EPRM().fit(bags)
            prob = scorer.predict_proba(Xte)[:, 1]
            P_te = prob[S_te]
            n_tr = bags.n_instances
            inst = E.instance_errors(yte, scorer.predict(Xte))

            eprm_ae = summarize_preds(P_te.mean(axis=1), P_real, n_tr)["ae_mean"]
            e_ref = eprm_ref.get((regime, r))
            drift = np.inf if e_ref is None else abs(eprm_ae - e_ref)
            pareado = bool(cc_ok and bag_ok and drift <= TOL_EPRM)
            n_bad += not pareado

            def emit(name, p1_hat):
                rows.append(dict(dataset=ds, grupo="llp", metodo=name, **cfg,
                                 **summarize_preds(p1_hat, P_real, n_tr), **inst,
                                 repeticao=rep + 1, pareado=pareado, eprm_drift=drift))

            try:
                emit("LLP_EPRM_EMQ", emq_batches(P_te, bags.global_prevalence())[:, 1])
            except Exception as e:
                print(f"   ⚠️  {ds} rep {rep + 1} EMQ ({regime}, r={r}) falhou: {e!r}", flush=True)
            try:
                g = np.random.default_rng(rep_seed + DYS_SEED_OFFSET + 1000 * cfg_id)
                Hpos, Hneg = fit_dys_llp(bags, g)
                emit("LLP_EPRM_DyS", dys_batches(P_te, Hpos, Hneg))
            except Exception as e:
                print(f"   ⚠️  {ds} rep {rep + 1} DyS ({regime}, r={r}) falhou: {e!r}", flush=True)

    gc.collect()
    return ds, rep, rows, n_bad, time.perf_counter() - t0


def _init_worker():
    global E
    _instalar_compat_read_csv()
    E = carregar_script_principal()
    E.N_JOBS = 1


def main():
    global E
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=os.cpu_count() or 1)
    ap.add_argument("--datasets", nargs="*", default=None)
    ap.add_argument("--reps", type=int, default=None, help="só as N primeiras repetições")
    args = ap.parse_args()

    os.chdir(HERE)
    _init_worker()

    base = pd.read_csv(BASE_CSV)
    llp = base[base["grupo"] == "llp"]
    base_cfg = {}
    for (d, rp, rg, r), (nb, sd, pu) in (llp.groupby(["dataset", "repeticao", "regime", "bag_size"])
                                         [["n_bags", "bag_prop_std", "bag_purity_mean"]]
                                         .first().iterrows()):
        base_cfg.setdefault((d, int(rp)), {})[(rg, int(r))] = (int(nb), float(sd), float(pu))
    eprm = llp[llp["metodo"] == "LLP_EPRM_PCC"]
    eprm_ref = {}
    for d, rp, rg, r, a in zip(eprm["dataset"], eprm["repeticao"], eprm["regime"],
                               eprm["bag_size"], eprm["ae_mean"]):
        eprm_ref.setdefault((d, int(rp)), {})[(rg, int(r))] = float(a)
    cc = base[(base["grupo"] == "oraculo") & (base["metodo"] == "CC")]
    base_cc = {(d, int(rp)): float(a) for d, rp, a in zip(cc["dataset"], cc["repeticao"], cc["ae_mean"])}
    columns = list(base.columns) + ["pareado", "eprm_drift"]
    todo = set(zip(base["dataset"], base["repeticao"].astype(int)))
    del base, llp, cc, eprm

    done = set()
    if os.path.exists(OUT_CSV):
        o = pd.read_csv(OUT_CSV, usecols=["dataset", "repeticao"])
        done = set(zip(o["dataset"], o["repeticao"].astype(int)))

    datasets = [d for d in E.get_active_dataset_list() if not args.datasets or d in args.datasets]
    pend = [(d, rp) for d, rp in todo - done
            if d in datasets and (args.reps is None or rp <= args.reps)]

    # baixa/carrega os datasets antes do pool e ordena do maior para o menor
    sizes = {}
    for d in {d for d, _ in pend}:
        X, _ = _load_dataset(d)
        sizes[d] = X.shape[0] * X.shape[1]
    pend.sort(key=lambda k: (-sizes[k[0]], k[0], k[1]))

    print(f"Pares pendentes: {len(pend)} (já feitos: {len(done)}) | workers: {args.workers}")
    print(f"Saída: {os.path.join(HERE, OUT_CSV)}", flush=True)

    t_start, n_done, n_bad_tot = time.perf_counter(), 0, 0
    with ProcessPoolExecutor(max_workers=args.workers, initializer=_init_worker) as pool:
        futs = {pool.submit(run_rep, d, rp - 1, base_cfg.get((d, rp), {}),
                            base_cc.get((d, rp)), eprm_ref.get((d, rp), {})): (d, rp)
                for d, rp in pend}
        for fut in as_completed(futs):
            d, rp = futs[fut]
            try:
                ds, rep, rows, n_bad, dt = fut.result()
            except Exception as e:
                print(f"❌ {d} rep {rp}: {e!r}", flush=True)
                continue
            df = pd.DataFrame(rows).reindex(columns=columns)
            df.to_csv(OUT_CSV, mode="a", header=not os.path.exists(OUT_CSV), index=False)
            n_done += 1
            n_bad_tot += n_bad > 0
            el = time.perf_counter() - t_start
            print(f"✅ [{n_done}/{len(pend)}] {ds} rep {rep + 1} ({len(rows)} linhas, "
                  f"pareado={n_bad == 0}, drift EPRM {df['eprm_drift'].max():.1e}, {dt:.0f}s) "
                  f"| decorrido {el / 60:.1f} min, faltam ~{(len(pend) - n_done) * el / n_done / 60:.1f} min",
                  flush=True)

    print(f"\n🏁 Concluído em {(time.perf_counter() - t_start) / 60:.1f} min; "
          f"repetições não pareadas: {n_bad_tot}")


if __name__ == "__main__":
    main()
