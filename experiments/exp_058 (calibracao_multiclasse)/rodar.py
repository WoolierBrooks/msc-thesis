"""exp_058 — calibração de quantificadores multiclasse: QCal (Lorena et al.) + Firat (2016).

Pergunta (reunião de 30/11/2026): no multiclasse, depois de calibrar a estimativa de cada classe
com regressão isotônica, a normalização combinada do Firat (uma minimização com a matriz que liga
as classes) é melhor que a normalização isolada (dividir pela soma)?

Protocolo do multiclasse do exp_055/056, importado do exp_056 sem alteração (multiclasse_mrq.py):
mesmos 40 datasets, divisão 70/30 estratificada com semente 42 + rep, StandardScaler, regressão
logística (max_iter=1000), escores out-of-fold em 5 partes e 1000 batches UPP de teste com 500
instâncias (semente da repetição). Os batches de teste são os mesmos do exp_055/056: a comparação
com as referências da quali é pareada (conferida em conferir_piloto.py).

Quantificadores-base (firat.py): CC, PCC, EMQ e os seis do arcabouço do Firat (AC, PACC, FM, MS,
MM, HDy), todos sobre a mesma regressão logística.

Calibração (QCal, Algoritmo A.1 do artigo): n_val = 3 divisões estratificadas 70/30 do treino;
em cada uma, os quantificadores são ajustados nos 70% e aplicados a R = 1100 batches UPP de 500
instâncias tirados dos 30%. Os 3300 pares (estimativa, prevalência real) ajustam as variantes de
calibracao.py. As sementes da validação (divisão: semente + 3 000 000 + k; UPP: semente +
2 000 000 + k) são diferentes da semente dos batches de teste.

Saída: resultados/tarefas/<dataset>__rep<NN>.npz (estimativas de validação e de teste, prevalências
e erros por batch) e resultados/medias.csv (AE médio por dataset, repetição, base e variante).

Uso:
    python rodar.py --datasets cmc mhr --reps 1 --workers 2          # piloto
    python rodar.py --workers 32                                      # rodada completa
Tem resume: tarefas com .npz gravado são puladas.
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
           "NUMEXPR_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[_v] = "1"

import argparse
import importlib.util
import json
import re
import sys
import time
import traceback
import warnings
from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, wait

import numpy as np
import pandas as pd
from sklearn.model_selection import cross_val_predict, train_test_split
from sklearn.preprocessing import StandardScaler

warnings.filterwarnings("ignore")

HERE = os.path.dirname(os.path.abspath(__file__))
EXP056 = os.path.join(os.path.dirname(HERE), "exp_056 (calibracao_independente)")
sys.path.insert(0, HERE)
sys.path.insert(1, EXP056)

from calibracao import VARIANTES, Calibrador   # noqa: E402
from firat import BASES, estimar_todos         # noqa: E402

# Configuração padrão (a do protocolo descrito acima). As opções de linha de comando permitem
# pilotos com outro protocolo, gravados em outra pasta de saída; a configuração vai junto com
# cada tarefa porque os processos filhos (spawn) não herdam variáveis alteradas no main().
PADRAO = dict(n_val=3, r_val=1100, batch_val=500, batch_teste=500, saida="resultados")
VAL_SPLIT_OFFSET = 3_000_000
VAL_UPP_OFFSET = 2_000_000


def protocolo():
    """Módulo do multiclasse do exp_056, importado sem alteração."""
    spec = importlib.util.spec_from_file_location("exp056_multiclasse",
                                                  os.path.join(EXP056, "multiclasse_mrq.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


P = protocolo()


def nome_arquivo(ds, rep, saida):
    return os.path.join(HERE, saida, "tarefas",
                        re.sub(r"[^A-Za-z0-9_.-]", "_", ds) + f"__rep{rep + 1:02d}.npz")


def escores_completos(clf, X, C):
    """predict_proba com uma coluna por classe (zeros para classes ausentes do treino)."""
    S = np.zeros((X.shape[0], C))
    S[:, clf.classes_] = clf.predict_proba(X)
    return S


def oof_completos(X, y, C, seed):
    clf = P.make_clf(seed)
    S = cross_val_predict(clf, X, y, cv=5, method="predict_proba", n_jobs=1)
    if S.shape[1] == C:
        return S
    full = np.zeros((X.shape[0], C))
    full[:, np.unique(y)] = S
    return full


def prevalencias(y, lotes, C):
    return np.array([P.safe_prevalence_vector(P.get_prev_from_labels(y[i], classes=np.arange(C)), C)
                     for i in lotes])


def run_task(ds_name, source, meta, rep, cfg):
    t0 = time.perf_counter()
    P._FIT_CACHE.clear()
    rep_seed = P.SEED + rep
    np.random.seed(rep_seed)
    avisos = []
    X_all, y_all = P.get_data(ds_name, source, meta)

    # ---------- divisão, padronização e batches de teste: idênticos ao exp_056 ----------
    Xtr, Xte, ytr, yte = train_test_split(X_all, y_all, test_size=0.3, random_state=rep_seed,
                                          stratify=y_all)
    if ds_name in P.CAP_DATASETS and len(ytr) > P.MAX_TRAIN_SAMPLES:
        Xtr, _, ytr, _ = train_test_split(Xtr, ytr, train_size=P.MAX_TRAIN_SAMPLES,
                                          random_state=rep_seed, stratify=ytr)
    C = len(np.unique(ytr))
    yte = np.array([y if y < C else 0 for y in yte])
    scaler = StandardScaler()
    Xtr, Xte = scaler.fit_transform(Xtr), scaler.transform(Xte)

    t_fit = time.perf_counter()
    clf = P.make_clf(rep_seed).fit(Xtr, ytr)
    oof = oof_completos(Xtr, ytr, C, rep_seed)
    S_te = escores_completos(clf, Xte, C)
    t_fit = time.perf_counter() - t_fit
    lotes_te = list(P.UPP(batch_size=cfg["batch_teste"], n_prevalences=P.N_PREV_TEST,
                          repeats=P.UPP_REPEATS, random_state=rep_seed).split(Xte, yte))
    P_te = prevalencias(yte, lotes_te, C)
    t_est = time.perf_counter()
    est_te = estimar_todos(oof, ytr, S_te, lotes_te, C)
    t_est = time.perf_counter() - t_est

    # ---------- validação do QCal: n_val divisões 70/30 do treino ----------
    est_val = {b: [] for b in BASES}
    P_val, grupo = [], []
    for k in range(cfg["n_val"]):
        s_split = rep_seed + VAL_SPLIT_OFFSET + k
        try:
            Xa, Xv, ya, yv = train_test_split(Xtr, ytr, test_size=0.3, random_state=s_split,
                                              stratify=ytr)
        except ValueError:
            avisos.append(f"validação {k}: divisão sem estratificação (classe com 1 instância)")
            Xa, Xv, ya, yv = train_test_split(Xtr, ytr, test_size=0.3, random_state=s_split)
        t1 = time.perf_counter()
        clf_k = P.make_clf(rep_seed).fit(Xa, ya)
        oof_k = oof_completos(Xa, ya, C, rep_seed)
        S_v = escores_completos(clf_k, Xv, C)
        t_fit += time.perf_counter() - t1
        lotes_v = list(P.UPP(batch_size=cfg["batch_val"], n_prevalences=cfg["r_val"], repeats=1,
                             random_state=rep_seed + VAL_UPP_OFFSET + k).split(Xv, yv))
        P_val.append(prevalencias(yv, lotes_v, C))
        grupo.append(np.full(len(lotes_v), k, np.int8))
        t1 = time.perf_counter()
        e = estimar_todos(oof_k, ya, S_v, lotes_v, C)
        t_est += time.perf_counter() - t1
        for b in BASES:
            est_val[b].append(e[b])
    P_val, grupo = np.vstack(P_val), np.concatenate(grupo)
    est_val = {b: np.vstack(v) for b, v in est_val.items()}

    # ---------- calibração e erros ----------
    t_cal = time.perf_counter()
    erros = np.empty((len(BASES), len(VARIANTES), len(lotes_te)), np.float32)
    for i, b in enumerate(BASES):
        cal = Calibrador(est_val[b], P_val, grupo).aplicar(est_te[b])
        for j, v in enumerate(VARIANTES):
            erros[i, j] = np.abs(cal[v] - P_te).mean(axis=1)
    t_cal = time.perf_counter() - t_cal

    arq = nome_arquivo(ds_name, rep, cfg["saida"])
    os.makedirs(os.path.dirname(arq), exist_ok=True)
    np.savez_compressed(
        arq + ".tmp.npz",
        bases=np.array(BASES), variantes=np.array(VARIANTES), erros=erros,
        est_te=np.stack([est_te[b] for b in BASES]).astype(np.float32), P_te=P_te.astype(np.float32),
        est_val=np.stack([est_val[b] for b in BASES]).astype(np.float32),
        P_val=P_val.astype(np.float32), grupo_val=grupo,
        meta=json.dumps(dict(dataset=ds_name, repetition=rep + 1, n_classes=C, n_train=len(ytr), cfg=cfg,
                             n_test=len(yte), t_total=time.perf_counter() - t0, t_fit=t_fit,
                             t_est=t_est, t_cal=t_cal, avisos=avisos)))
    os.replace(arq + ".tmp.npz", arq)
    linhas = pd.DataFrame([dict(dataset=ds_name, repetition=rep + 1, n_classes=C, base=b,
                                variante=v, ae=float(erros[i, j].mean()))
                           for i, b in enumerate(BASES) for j, v in enumerate(VARIANTES)])
    return ds_name, rep, linhas, avisos, time.perf_counter() - t0, t_fit, t_est, t_cal


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=os.cpu_count() or 1)
    ap.add_argument("--mem-gb", type=float, default=100.0)
    ap.add_argument("--datasets", nargs="*", default=None)
    ap.add_argument("--reps", type=int, default=None, help="número de repetições (1 a N)")
    ap.add_argument("--n-val", type=int, default=PADRAO["n_val"])
    ap.add_argument("--r-val", type=int, default=PADRAO["r_val"])
    ap.add_argument("--batch-val", type=int, default=PADRAO["batch_val"])
    ap.add_argument("--batch-teste", type=int, default=PADRAO["batch_teste"])
    ap.add_argument("--saida", default=PADRAO["saida"], help="pasta de saída, relativa a este diretório")
    args = ap.parse_args()
    cfg = dict(n_val=args.n_val, r_val=args.r_val, batch_val=args.batch_val,
               batch_teste=args.batch_teste, saida=args.saida)
    medias = os.path.join(HERE, cfg["saida"], "medias.csv")

    entries = [e for e in P.ALL_ENTRIES if not args.datasets or e[0] in args.datasets]
    n_reps = args.reps or P.N_REPETITIONS
    info = {}
    for ds_name, source, meta in entries:
        X, y = P.load_full_dataset(ds_name, source, meta)
        if X is None:
            print(f"⚠️  {ds_name}: não carregou, pulando", flush=True)
            continue
        info[ds_name] = (source, meta, X.shape[0], X.shape[1], len(np.unique(y)))
        del X, y
    pend = [(ds, r) for ds in info for r in range(n_reps)
            if not os.path.exists(nome_arquivo(ds, r, cfg["saida"]))]
    custo = {ds: info[ds][2] * (info[ds][3] + 20 * info[ds][4]) for ds in info}
    pend.sort(key=lambda t: (-custo[t[0]], t[0], t[1]))
    mem = {ds: P.estimate_gb(min(info[ds][2], 2 * P.MAX_TRAIN_SAMPLES), info[ds][3]) for ds in info}
    print(f"{len(info)} datasets; {len(pend)} tarefas pendentes; {args.workers} processos; {cfg}",
          flush=True)

    os.makedirs(os.path.join(HERE, cfg["saida"]), exist_ok=True)
    t_ini, feitas, falhas = time.perf_counter(), 0, 0
    with ProcessPoolExecutor(max_workers=args.workers, max_tasks_per_child=1) as pool:
        rodando = {}
        while pend or rodando:
            usado = sum(mem[ds] for ds, _ in rodando.values())
            i = 0
            while i < len(pend) and len(rodando) < args.workers:
                ds, r = pend[i]
                if usado + mem[ds] <= args.mem_gb or not rodando:
                    src, meta = info[ds][:2]
                    rodando[pool.submit(run_task, ds, src, meta, r, cfg)] = (ds, r)
                    usado += mem[ds]
                    pend.pop(i)
                else:
                    i += 1
            prontos, _ = wait(list(rodando), return_when=FIRST_COMPLETED)
            for fut in prontos:
                ds, r = rodando.pop(fut)
                try:
                    _, _, linhas, avisos, tt, tf, te, tc = fut.result()
                    linhas.to_csv(medias, mode="a", header=not os.path.exists(medias), index=False)
                    feitas += 1
                    print(f"✅ {ds} rep {r + 1} ({tt / 60:.1f} min: classificadores {tf / 60:.1f}, "
                          f"quantificadores {te / 60:.1f}, calibração {tc / 60:.1f})"
                          + (f" | {'; '.join(avisos)}" if avisos else "")
                          + f" | decorrido {(time.perf_counter() - t_ini) / 3600:.2f} h", flush=True)
                except Exception:
                    falhas += 1
                    print(f"❌ {ds} rep {r + 1}\n{traceback.format_exc()}", flush=True)
    print(f"🏁 {feitas} tarefas em {(time.perf_counter() - t_ini) / 3600:.2f} h; falhas: {falhas}",
          flush=True)


if __name__ == "__main__":
    main()
