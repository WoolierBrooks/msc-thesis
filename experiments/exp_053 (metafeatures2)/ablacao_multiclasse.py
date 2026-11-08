"""
Experimento 52 — busca de metafeatures para o SMQ/NoSyn, parte multiclasse.

Mesmo protocolo do exp_050/exp_051 multiclasse (40 datasets, 30 repetições,
1000 batches UPP de calibração e 1000 de teste com 500 instâncias, um único
classificador base por --clf, mesmos batches), sem baselines, com os modelos
SMQ/NoSyn repetidos em cada variante do metafeats.py (momentos, quantis,
decisao, drift, mom_qua, mom_qua_dec, completo, completo_pymfe).

O MoSS base é retreinado por conjunto de grupos INTRÍNSECOS (moss53.py, rodar
`python moss53.py --todas` antes); o grupo drift só entra no calibrador,
porque as curvas sintéticas não têm scores de treino de referência. Na
variante drift (sem parte intrínseca) só existem os nosyn_*.

Uso
---
    python ablacao_multiclasse.py --clf rf --workers 32 --mem-gb 90
Tem resume por (dataset, repetição).
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
           "NUMEXPR_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[_v] = "1"

import argparse
import functools
import gc
import importlib.util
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
from sklearn.isotonic import IsotonicRegression
from sklearn.model_selection import cross_val_predict, train_test_split
from sklearn.preprocessing import StandardScaler

import metafeats as M
import moss53

print = functools.partial(print, flush=True)
warnings.filterwarnings("ignore")

HERE = os.path.dirname(os.path.abspath(__file__))
EXP050 = os.path.join(os.path.dirname(HERE), "exp_050 (classificador_padronizado)", "multiclasse.py")
GRUPOS = ("momentos", "quantis", "decisao", "kde", "logit", "boot",
          "mix", "shape", "quant", "quant2", "dist", "ecdf", "emq2",
          "emd", "rank")


def _load_exp050():
    spec = importlib.util.spec_from_file_location("exp050_multiclasse", EXP050)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["exp050_multiclasse"] = mod
    spec.loader.exec_module(mod)
    return mod


E = _load_exp050()
SO_NOSYN = os.environ.get("SO_NOSYN") == "1"   # --so-nosyn (via env: workers são spawn): pula MoSS/SMQ (decisão de 07/11: só NoSyn no multiclasse)
REGS = [r for r in os.environ.get("REGS", "").split(",") if r]   # --regs (vazio = todos; via env: workers são spawn)
# --variantes (via env: workers são spawn): restringe as variantes E os grupos
# de features extraídos (só os usados pelas variantes escolhidas)
if os.environ.get("VARIANTES_SEL"):
    _sel = os.environ["VARIANTES_SEL"].split(",")
    M.VARIANTES = {v: M.VARIANTES[v] for v in _sel}
    GRUPOS = tuple(g for g in GRUPOS if any(g in gs for gs in M.VARIANTES.values()))

# ============================================================
# UMA TAREFA = (dataset, repetição)
# ============================================================


def run_task(ds_name, source, meta, rep, kind):
    t0 = time.perf_counter()
    E._FIT_CACHE.clear()
    rep_seed = E.SEED + rep
    np.random.seed(rep_seed)
    X_all, y_all = E.get_data(ds_name, source, meta)
    Xtr, Xte, ytr, yte = train_test_split(X_all, y_all, test_size=0.3,
                                          random_state=rep_seed, stratify=y_all)
    if ds_name in E.CAP_DATASETS and len(ytr) > E.MAX_TRAIN_SAMPLES:
        Xtr, _, ytr, _ = train_test_split(Xtr, ytr, train_size=E.MAX_TRAIN_SAMPLES,
                                          random_state=rep_seed, stratify=ytr)
    C = len(np.unique(ytr))
    yte = np.array([y if y < C else 0 for y in yte])
    scaler = StandardScaler()
    Xtr, Xte = scaler.fit_transform(Xtr), scaler.transform(Xte)
    log = []

    # --- classificador base único (o mesmo do exp_050) ---
    clf = E.make_clf(rep_seed, kind).fit(Xtr, ytr)
    oof = cross_val_predict(E.make_clf(rep_seed, kind), Xtr, ytr, cv=5,
                            method="predict_proba", n_jobs=E.N_JOBS)
    E._FIT_CACHE.clear()

    # --- batches UPP idênticos aos do exp_050 ---
    cal_idx = list(E.UPP(batch_size=E.BATCH_SIZE, n_prevalences=E.N_PREV_CALIB,
                         repeats=E.UPP_REPEATS, random_state=rep_seed).split(Xtr, ytr))
    R_cal = np.array([E.safe_prevalence_vector(
        E.get_prev_from_labels(ytr[i], classes=np.arange(C)), C) for i in cal_idx])

    test_idx = list(E.UPP(batch_size=E.BATCH_SIZE, n_prevalences=E.N_PREV_TEST,
                          repeats=E.UPP_REPEATS, random_state=rep_seed).split(Xte, yte))
    P_real = np.array([E.safe_prevalence_vector(
        E.get_prev_from_labels(yte[i], classes=np.arange(C)), C) for i in test_idx])

    S_te = clf.predict_proba(Xte)

    # --- matrizes por grupo (uma vez cada); quant usa os scores OOF + ytr ---
    mats = {"cal": {}, "te": {}}
    for g in GRUPOS:
        mats["cal"][g] = M.matriz_grupo(oof, cal_idx, C, g, ref=oof, ref_y=ytr)
        mats["te"][g] = M.matriz_grupo(S_te, test_idx, C, g, ref=oof, ref_y=ytr)

    preds = {}
    for v in M.VARIANTES:
        Fc = M.montar(mats["cal"], v)
        Ft = M.montar(mats["te"], v)
        # alguns grupos (ex. logit com scores 0/1 e C grande) geram ±inf: o
        # sklearn converte para float32 e falha. Satura em ±1e6 (finito, ordem preservada)
        Fc = np.clip(np.nan_to_num(Fc, nan=0.0, posinf=1e6, neginf=-1e6), -1e6, 1e6)
        Ft = np.clip(np.nan_to_num(Ft, nan=0.0, posinf=1e6, neginf=-1e6), -1e6, 1e6)
        assinatura = M.assinatura_intrinseca(v)

        base_cal = base_te = None
        if assinatura is not None and not SO_NOSYN:
            m_base = moss53.carregar(C, assinatura)
            if m_base is None:
                log.append(f"⚠️ sem MoSS para C={C} {assinatura}")
            else:
                Ic = M.montar(mats["cal"], v, parte="intrinsecas")
                It = M.montar(mats["te"], v, parte="intrinsecas")
                base_cal = E.safe_rows(m_base.predict(Ic)[:, :C], C)
                base_te = E.safe_rows(m_base.predict(It)[:, :C], C)
                preds[f"smq_base__{v}"] = base_te
                iso = [IsotonicRegression(y_min=0.0, y_max=1.0, increasing="auto",
                                          out_of_bounds="clip").fit(base_cal[:, c], R_cal[:, c])
                       for c in range(C)]
                preds[f"smq_iso__{v}"] = E.safe_rows(
                    np.column_stack([iso[c].predict(base_te[:, c]) for c in range(C)]), C)

        sc_ns = StandardScaler().fit(Fc)
        Xn_cal, Xn_te = sc_ns.transform(Fc), sc_ns.transform(Ft)
        if base_cal is not None:
            X_smq = np.hstack([base_cal, Fc])
            sc_smq = StandardScaler().fit(X_smq)
            Xs_cal = sc_smq.transform(X_smq)
            Xs_te = sc_smq.transform(np.hstack([base_te, Ft]))
        for n, factory in E.REGRESSOR_FACTORIES_SMQ.items():
            if REGS and n not in REGS:
                continue
            if base_cal is not None:
                preds[f"smq_{n}__{v}"] = E.safe_rows(
                    factory(rep_seed).fit(Xs_cal, R_cal).predict(Xs_te), C)
            preds[f"nosyn_{n}__{v}"] = E.safe_rows(
                factory(rep_seed).fit(Xn_cal, R_cal).predict(Xn_te), C)

    names = list(preds)
    nb = len(test_idx)
    df = pd.DataFrame({
        "dataset": ds_name,
        "repetition": rep + 1,
        "modelo": np.repeat([n.split("__")[0] for n in names], nb),
        "variante": np.repeat([n.split("__")[1] for n in names], nb),
        "n_classes_original": C,
        "batch": np.tile(np.arange(nb), len(names)),
        "erro": np.concatenate([np.abs(preds[n] - P_real).mean(axis=1) for n in names]),
    })
    E._FIT_CACHE.clear()
    gc.collect()
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 2**20
    return ds_name, rep, df, log, time.perf_counter() - t0, peak

# ============================================================
# AGENDADOR (o mesmo do exp_050, com orçamento de memória)
# ============================================================


def _init_worker():
    warnings.filterwarnings("ignore")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--clf", choices=["rf", "lr"], required=True)
    ap.add_argument("--workers", type=int, default=os.cpu_count() or 1)
    ap.add_argument("--mem-gb", type=float, default=60.0)
    ap.add_argument("--min-free-gb", type=float, default=15.0)
    ap.add_argument("--datasets", nargs="*", default=None)
    ap.add_argument("--reps", type=int, default=None)
    ap.add_argument("--output", default=None)
    ap.add_argument("--so-nosyn", action="store_true", help="só NoSyn: sem MoSS/SMQ")
    ap.add_argument("--variantes", default="", help="lista separada por vírgula (vazio = todas)")
    ap.add_argument("--por-rep", action="store_true", help="ordena as tarefas por repetição")
    ap.add_argument("--regs", default="", help="ex.: et  ou  et,rf (vazio = todos)")
    args = ap.parse_args()
    global SO_NOSYN, REGS, GRUPOS
    if args.variantes:
        os.environ["VARIANTES_SEL"] = args.variantes
        M.VARIANTES = {v: M.VARIANTES[v] for v in args.variantes.split(",")}
        GRUPOS = tuple(g for g in GRUPOS if any(g in gs for gs in M.VARIANTES.values()))
    if args.regs:
        os.environ["REGS"] = args.regs
        REGS = args.regs.split(",")
    if args.so_nosyn:
        os.environ["SO_NOSYN"] = "1"
        SO_NOSYN = True
    out_csv = args.output or os.path.join(HERE, f"results_mf2_multiclasse_{args.clf}.csv")
    t_start = time.perf_counter()

    entries = [e for e in E.ALL_ENTRIES if not args.datasets or e[0] in args.datasets]
    n_reps = args.reps or E.N_REPETITIONS

    done = set()
    if os.path.exists(out_csv):
        for c in pd.read_csv(out_csv, usecols=["dataset", "repetition"], chunksize=5_000_000):
            done |= set(zip(c["dataset"], c["repetition"]))

    info = {}
    for ds_name, source, meta in entries:
        X, y = E.load_full_dataset(ds_name, source, meta)
        if X is None:
            print(f"⚠️  {ds_name}: não carregou, pulando")
            continue
        n, d = X.shape
        C = len(np.unique(y))
        info[ds_name] = (source, meta, n, d, C)
        print(f"   📐 {ds_name}: {n} amostras, {d} atributos, {C} classes")
        del X, y
    gc.collect()

    faltando = []
    if SO_NOSYN:
        info_C = set()
    else:
        info_C = {v[4] for v in info.values()}
    for C in sorted(info_C):
        for a in moss53.ASSINATURAS:
            if moss53.carregar(C, a) is None:
                faltando.append((C, a))
    if faltando:
        print(f"⚠️  MoSS ausente para {faltando} — rode `python moss53.py --todas` antes")

    pend = [(ds, rep) for ds in info for rep in range(n_reps) if (ds, rep + 1) not in done]
    cost = {ds: info[ds][2] * info[ds][3] * info[ds][4] for ds in info}
    if args.por_rep:
        # repetição primeiro: rep 1 de todos os datasets, depois rep 2... — se o
        # tempo acabar, as reps concluídas cobrem TODOS os datasets
        pend.sort(key=lambda t: (t[1], -cost[t[0]], t[0]))
    else:
        pend.sort(key=lambda t: (-cost[t[0]], t[0], t[1]))
    mem = {ds: E.estimate_gb(ds, info[ds][2], info[ds][3], info[ds][4]) for ds in info}
    print(f"\nTarefas pendentes: {len(pend)} (já feitas: {len(done)}) | workers: {args.workers} | "
          f"orçamento: {args.mem_gb:.0f} GB | clf: {args.clf} | saída: {out_csv}")

    header = not os.path.exists(out_csv)
    budget_file = os.path.join(HERE, f"mem_gb_mf2_{args.clf}.txt")
    n_done, n_fail, n_pools = 0, 0, 0
    peaks = {}
    while pend:
        n_pools += 1
        running, broken = {}, False
        with ProcessPoolExecutor(max_workers=args.workers, initializer=_init_worker,
                                 max_tasks_per_child=1) as pool:
            while (pend and not broken) or running:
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
                        i += 1
                        continue
                    source, meta = info[ds][0], info[ds][1]
                    try:
                        running[pool.submit(run_task, ds, source, meta, rep, args.clf)] = (ds, rep)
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
