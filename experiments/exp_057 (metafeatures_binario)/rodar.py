"""exp_057 — o que o regressor do MRQ precisa ver (cenário binário).

Perguntas da banca da qualificação (28/11/2026) e do plano da dissertação:
  1. Um regressor que recebe os atributos do batch, sem classificador e sem
     escores, estima a prevalência tão bem quanto o MRQ atual? E um que recebe
     os escores do batch diretamente, sem metacaracterísticas?
  2. Partindo do modelo mais simples (só a média dos escores), o que cada
     metacaracterística acrescenta, e a que custo computacional?
  3. Como o resultado muda com o tamanho do batch e com o número de batches
     de treinamento?

Protocolo IDÊNTICO ao exp_056 binário, portanto pareado com ele e com as
referências do exp_055: 30 datasets, 30 repetições, divisão 70/30 com semente
42+rep, padronização, regressão logística, escores out-of-fold, 1008 batches
de teste do APP (rng = semente) e 1008 batches de treinamento com prevalência
U(0,1) (rng = semente + 1 000 000), ambos com 500 exemplos.

Partes
------
  principal  n = 500, B = 1008: todos os conjuntos de grupos.CONJUNTOS x 4
             regressores (LIN, RF, ET, GBR), mais o controle "ctrl056|GBR",
             réplica exata do MRQ-EM1 (GBR) do exp_056.
  tamanho    n em {50, 100, 250, 1000}: grupos.CONJUNTOS_TAMANHO x 4
             regressores e as referências (8 agregativas do exp_055 e 2 não
             agregativas: DMx, MLPE). Em n = 500 só as não agregativas
             (as agregativas estão no exp_055 e o MRQ na parte principal).
  naoagreg   n = 500: HDx (QuaPy), referência não agregativa cara (cerca de 6 s por
             batch no semeion), última na fila; DMx e MLPE estão na parte tamanho.
  nlotes     n = 500, B em {100, 250, 500, 2000, 4000}: grupos.CONJUNTOS_NLOTES
             x 4 regressores. Os B primeiros batches de treinamento são os
             mesmos para todo B (o gerador é sequencial), e os 1008 primeiros
             são os da parte principal.

Saída: resultados/<parte>/<dataset>__rNN[__nNNNN|__BNNNN].npz, um arquivo por
tarefa, com a prevalência real e a estimada (classe positiva) de cada batch de
teste e os tempos de cada etapa. Tem resume: arquivo existente = feito.

Uso
---
    python rodar.py --partes principal --reps 1 --workers 30           # piloto
    python rodar.py --partes principal tamanho nlotes --workers 32     # tudo
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
           "NUMEXPR_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[_v] = "1"

import argparse
import json
import sys
import time
import traceback
import warnings
from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, wait

import numpy as np

warnings.filterwarnings("ignore")

HERE = os.path.dirname(os.path.abspath(__file__))
EXPS = os.path.dirname(HERE)
EXP055 = os.path.join(EXPS, "exp_055 (quali_final)")
EXP056 = os.path.join(EXPS, "exp_056 (calibracao_independente)")
for p in (HERE, EXP055, EXP056):
    if p not in sys.path:
        sys.path.insert(0, p)

OFFSET = 1_000_000
N_PRINCIPAL = 500
TAMANHOS = (50, 100, 250, 1000)
NLOTES = (100, 250, 500, 2000, 4000)
NAOAGREG = ("DMx", "MLPE")       # na parte tamanho (baratos)
NAOAGREG_CAROS = ("HDx",)         # parte naoagreg, só em n = 500 (6 s por batch no semeion)
RESULTADOS = os.path.join(HERE, "resultados")


def regressores():
    from sklearn.ensemble import (ExtraTreesRegressor, GradientBoostingRegressor,
                                  RandomForestRegressor)
    from sklearn.linear_model import RidgeCV
    return {
        "LIN": lambda seed: RidgeCV(alphas=np.logspace(-6, 3, 19)),
        "RF": lambda seed: RandomForestRegressor(n_estimators=300, n_jobs=1, random_state=seed,
                                                 min_samples_leaf=2),
        "ET": lambda seed: ExtraTreesRegressor(n_estimators=300, n_jobs=1, random_state=seed,
                                               min_samples_leaf=2),
        "GBR": lambda seed: GradientBoostingRegressor(n_estimators=200, random_state=seed),
    }


def arquivo(parte, ds, rep, n=None, B=None):
    nome = f"{ds}__r{rep + 1:02d}"
    if n is not None:
        nome += f"__n{n:04d}"
    if B is not None:
        nome += f"__B{B:04d}"
    return os.path.join(RESULTADOS, parte, nome + ".npz")


def salvar(path, p_real, nomes, preds, tempos, meta):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path[:-4] + ".tmp.npz"
    np.savez(tmp, p_real=np.asarray(p_real, dtype=float),
             pred=np.vstack(preds).astype(np.float32) if preds else np.zeros((0, len(p_real)), np.float32),
             nomes=np.array(nomes), tempos=json.dumps(tempos), meta=json.dumps(meta))
    os.replace(tmp, path)


# ------------------------------------------------------------------
# dados de uma tarefa (idênticos ao exp_056)
# ------------------------------------------------------------------

def preparar(ds, rep):
    import binario as B
    from sklearn.model_selection import cross_val_predict, train_test_split
    from sklearn.preprocessing import StandardScaler
    rep_seed = B.SEED + rep
    np.random.seed(rep_seed)
    X, y = B.get_data(ds)
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.3, random_state=rep_seed, stratify=y)
    sc = StandardScaler().fit(Xtr)
    Xtr, Xte = sc.transform(Xtr), sc.transform(Xte)
    comum = {}
    t = time.perf_counter()
    clf = B.make_clf(rep_seed).fit(Xtr, ytr)
    S_te = clf.predict_proba(Xte)
    comum["clf"] = time.perf_counter() - t
    t = time.perf_counter()
    oof = cross_val_predict(B.make_clf(rep_seed), Xtr, ytr, cv=B.n_folds(ytr), method="predict_proba")
    comum["oof"] = time.perf_counter() - t
    return dict(rep_seed=rep_seed, Xtr=Xtr, Xte=Xte, ytr=ytr, yte=yte, S_te=S_te, oof=oof, comum=comum)


def lotes_teste(D, n):
    import binario as B
    rng = np.random.default_rng(D["rep_seed"])
    teste = list(B.artificial_prevalence_batches(D["Xte"], D["yte"], 2, B.N_TEST_BATCHES, n, rng))
    return [i for i, _ in teste], np.array([p[1] for _, p in teste])


def lotes_treino(D, n, quantos):
    from mrq import lotes_uniformes            # exp_056, sem alteração
    rng = np.random.default_rng(D["rep_seed"] + OFFSET)
    cal = list(lotes_uniformes(D["ytr"], quantos, n, rng))
    return [i for i, _ in cal], np.array([p for _, p in cal])      # duas colunas, como no exp_056


def referencia(D):
    import grupos as G
    t = time.perf_counter()
    R = G.Referencia(D["oof"], D["ytr"])
    D["comum"]["ref"] = time.perf_counter() - t
    return R


def extrair_grupos(gs, D, R, cal_idx, te_idx, tempos):
    import grupos as G
    F = {"cal": {}, "te": {}}
    for g in gs:
        for parte, S, X, lotes in (("cal", D["oof"], D["Xtr"], cal_idx), ("te", D["S_te"], D["Xte"], te_idx)):
            t = time.perf_counter()
            F[parte][g] = G.extrair(g, S, X, lotes, R)
            tempos.setdefault(g, {})[parte] = time.perf_counter() - t
            tempos[g][f"n_{parte}"] = len(lotes)
    return F


def ajustar(conjuntos, F, R_cal, seed, tempos, sufixo="", fatia=None):
    """Ajusta cada (conjunto, regressor); devolve nomes e predições da classe positiva."""
    import grupos as G
    from sklearn.preprocessing import StandardScaler
    regs = regressores()
    nomes, preds = [], []
    for c in conjuntos:
        Fc = np.hstack([F["cal"][g] for g in G.CONJUNTOS[c]])
        Ft = np.hstack([F["te"][g] for g in G.CONJUNTOS[c]])
        if fatia is not None:
            Fc = Fc[:fatia]
        Fc = np.clip(np.nan_to_num(Fc, nan=0.0, posinf=1e6, neginf=-1e6), -1e6, 1e6)
        Ft = np.clip(np.nan_to_num(Ft, nan=0.0, posinf=1e6, neginf=-1e6), -1e6, 1e6)
        for rn, fab in regs.items():
            nome = f"{c}|{rn}{sufixo}"
            t = time.perf_counter()
            sc = StandardScaler().fit(Fc)
            m = fab(seed).fit(sc.transform(Fc), R_cal)
            t_fit = time.perf_counter() - t
            t = time.perf_counter()
            p = np.clip(m.predict(sc.transform(Ft)), 0.0, 1.0)
            t_pred = time.perf_counter() - t
            nomes.append(nome)
            preds.append(p)
            tempos[nome] = {"fit": t_fit, "pred": t_pred, "dim": int(Fc.shape[1])}
    return nomes, preds


# ------------------------------------------------------------------
# parte principal
# ------------------------------------------------------------------

def tarefa_principal(ds, rep, checar055=False):
    import binario as B
    import grupos as G
    import metafeats as M55
    from sklearn.preprocessing import StandardScaler
    t0 = time.perf_counter()
    D = preparar(ds, rep)
    te_idx, p_real = lotes_teste(D, N_PRINCIPAL)
    cal_idx, R2 = lotes_treino(D, N_PRINCIPAL, len(te_idx))
    R_cal = R2[:, 1]
    R = referencia(D)
    tg = {}
    F = extrair_grupos(G.GRUPOS, D, R, cal_idx, te_idx, tg)
    tc = {}
    nomes, preds = ajustar(list(G.CONJUNTOS), F, R_cal, D["rep_seed"], tc)
    # controle: réplica exata do MRQ-EM1 (GBR) do exp_056 (duas colunas, MultiOutput)
    t = time.perf_counter()
    Fc = np.nan_to_num(M55.matriz_grupo(D["oof"], cal_idx, 2, "emq1", ref=D["oof"], ref_y=D["ytr"]),
                       nan=0.0, posinf=1e6, neginf=-1e6)
    Ft = np.nan_to_num(M55.matriz_grupo(D["S_te"], te_idx, 2, "emq1", ref=D["oof"], ref_y=D["ytr"]),
                       nan=0.0, posinf=1e6, neginf=-1e6)
    s = StandardScaler().fit(Fc)
    p = B.safe_rows(B.REGRESSORS["gbr"](D["rep_seed"]).fit(s.transform(Fc), R2).predict(s.transform(Ft)))
    tc["ctrl056|GBR"] = {"total": time.perf_counter() - t}
    nomes.append("ctrl056|GBR")
    preds.append(p[:, 1])
    tr = {}
    if checar055:                              # referências agregativas em n = 500 (só no piloto)
        n2, p2 = quantificar_refs(B.BASELINES, D, {N_PRINCIPAL: te_idx}, tr, "agreg")
        nomes += n2[N_PRINCIPAL]
        preds += p2[N_PRINCIPAL]
    tempos = {"comum": D["comum"], "grupos": tg, "configs": tc, "refs": tr,
              "total": time.perf_counter() - t0}
    meta = {"dataset": ds, "rep": rep + 1, "n": N_PRINCIPAL, "B": len(cal_idx),
            "n_treino": int(len(D["ytr"])), "n_teste": int(len(D["yte"])),
            "n_atributos": int(D["Xtr"].shape[1])}
    salvar(arquivo("principal", ds, rep), p_real, nomes, preds, tempos, meta)
    return time.perf_counter() - t0


# ------------------------------------------------------------------
# referências (agregativas do exp_055 e não agregativas do QuaPy)
# ------------------------------------------------------------------

def fit_naoagreg(nome, Xtr, ytr):
    from quapy.method.non_aggregative import DMx, MaximumLikelihoodPrevalenceEstimation
    if nome == "HDx":
        m = DMx.HDx(n_jobs=1)
    elif nome == "DMx":
        m = DMx()
    else:
        m = MaximumLikelihoodPrevalenceEstimation()
    return m.fit(Xtr, ytr)


def quantificar_refs(lista, D, lotes_por_n, tempos, tipo):
    """Ajusta cada referência uma vez e estima a prevalência em cada tamanho."""
    import binario as B
    nomes = {n: [] for n in lotes_por_n}
    preds = {n: [] for n in lotes_por_n}
    for nome in lista:
        t = time.perf_counter()
        try:
            m = (B.fit_baseline(nome, D["Xtr"], D["ytr"], D["rep_seed"]) if tipo == "agreg"
                 else fit_naoagreg(nome, D["Xtr"], D["ytr"]))
        except Exception as e:                  # registra e segue
            tempos[nome] = {"erro": repr(e)}
            continue
        tempos[nome] = {"fit": time.perf_counter() - t}
        for n, lotes in lotes_por_n.items():
            t = time.perf_counter()
            try:
                P = B.safe_rows([m.quantify(D["Xte"][i]) for i in lotes])
            except Exception as e:
                tempos[nome][f"erro_{n}"] = repr(e)
                continue
            tempos[nome][f"quant_{n}"] = time.perf_counter() - t
            nomes[n].append(f"ref|{nome}")
            preds[n].append(P[:, 1])
    return nomes, preds


# ------------------------------------------------------------------
# tamanho do batch
# ------------------------------------------------------------------

def tarefa_tamanho(ds, rep):
    import binario as B
    import grupos as G
    t0 = time.perf_counter()
    falta = [n for n in TAMANHOS + (N_PRINCIPAL,) if not os.path.exists(arquivo("tamanho", ds, rep, n=n))]
    if not falta:
        return 0.0
    D = preparar(ds, rep)
    R = referencia(D)
    gs = sorted({g for c in G.CONJUNTOS_TAMANHO for g in G.CONJUNTOS[c]})
    te = {n: lotes_teste(D, n) for n in falta}
    tr_ag, tr_na = {}, {}
    sem500 = {n: te[n][0] for n in falta if n != N_PRINCIPAL}
    nag, pag = quantificar_refs(B.BASELINES, D, sem500, tr_ag, "agreg") if sem500 else ({}, {})
    nna, pna = quantificar_refs(NAOAGREG, D, {n: te[n][0] for n in falta}, tr_na, "naoagreg")
    for n in falta:
        nomes, preds, tg, tc = [], [], {}, {}
        if n != N_PRINCIPAL:
            cal_idx, R2 = lotes_treino(D, n, len(te[n][0]))
            F = extrair_grupos(gs, D, R, cal_idx, te[n][0], tg)
            nomes, preds = ajustar(G.CONJUNTOS_TAMANHO, F, R2[:, 1], D["rep_seed"], tc)
            nomes, preds = nomes + nag[n], preds + pag[n]
        nomes, preds = nomes + nna[n], preds + pna[n]
        tempos = {"comum": D["comum"], "grupos": tg, "configs": tc,
                  "refs": {**tr_ag, **tr_na}, "total": time.perf_counter() - t0}
        meta = {"dataset": ds, "rep": rep + 1, "n": n, "B": len(te[n][0]),
                "n_treino": int(len(D["ytr"])), "n_teste": int(len(D["yte"])),
                "n_atributos": int(D["Xtr"].shape[1])}
        salvar(arquivo("tamanho", ds, rep, n=n), te[n][1], nomes, preds, tempos, meta)
    return time.perf_counter() - t0


# ------------------------------------------------------------------
# número de batches de treinamento
# ------------------------------------------------------------------

def tarefa_nlotes(ds, rep):
    import grupos as G
    t0 = time.perf_counter()
    falta = [b for b in NLOTES if not os.path.exists(arquivo("nlotes", ds, rep, B=b))]
    if not falta:
        return 0.0
    D = preparar(ds, rep)
    R = referencia(D)
    te_idx, p_real = lotes_teste(D, N_PRINCIPAL)
    cal_idx, R2 = lotes_treino(D, N_PRINCIPAL, max(falta))
    R_cal = R2[:, 1]
    gs = sorted({g for c in G.CONJUNTOS_NLOTES for g in G.CONJUNTOS[c]})
    tg = {}
    F = extrair_grupos(gs, D, R, cal_idx, te_idx, tg)
    for b in falta:
        tc = {}
        nomes, preds = ajustar(G.CONJUNTOS_NLOTES, F, R_cal[:b], D["rep_seed"], tc, fatia=b)
        tempos = {"comum": D["comum"], "grupos": tg, "configs": tc, "total": time.perf_counter() - t0}
        meta = {"dataset": ds, "rep": rep + 1, "n": N_PRINCIPAL, "B": b,
                "n_treino": int(len(D["ytr"])), "n_teste": int(len(D["yte"])),
                "n_atributos": int(D["Xtr"].shape[1])}
        salvar(arquivo("nlotes", ds, rep, B=b), p_real, nomes, preds, tempos, meta)
    return time.perf_counter() - t0


# ------------------------------------------------------------------

def tarefa_naoagreg(ds, rep):
    t0 = time.perf_counter()
    D = preparar(ds, rep)
    te_idx, p_real = lotes_teste(D, N_PRINCIPAL)
    tr = {}
    nomes, preds = quantificar_refs(NAOAGREG_CAROS, D, {N_PRINCIPAL: te_idx}, tr, "naoagreg")
    meta = {"dataset": ds, "rep": rep + 1, "n": N_PRINCIPAL, "B": 0,
            "n_treino": int(len(D["ytr"])), "n_teste": int(len(D["yte"])),
            "n_atributos": int(D["Xtr"].shape[1])}
    salvar(arquivo("naoagreg", ds, rep), p_real, nomes[N_PRINCIPAL], preds[N_PRINCIPAL],
           {"comum": D["comum"], "refs": tr, "total": time.perf_counter() - t0}, meta)
    return time.perf_counter() - t0


def feito(parte, ds, rep):
    if parte in ("principal", "naoagreg"):
        return os.path.exists(arquivo(parte, ds, rep))
    if parte == "tamanho":
        return all(os.path.exists(arquivo("tamanho", ds, rep, n=n)) for n in TAMANHOS + (N_PRINCIPAL,))
    return all(os.path.exists(arquivo("nlotes", ds, rep, B=b)) for b in NLOTES)


def rodar(parte, ds, rep, checar055):
    import grupos as G
    G._LAYOUT_PYM.clear()
    fun = {"principal": lambda: tarefa_principal(ds, rep, checar055),
           "tamanho": lambda: tarefa_tamanho(ds, rep),
           "nlotes": lambda: tarefa_nlotes(ds, rep),
           "naoagreg": lambda: tarefa_naoagreg(ds, rep)}[parte]
    return fun()


def main():
    import binario as B
    ap = argparse.ArgumentParser()
    ap.add_argument("--partes", nargs="+", default=["principal"], choices=["principal", "tamanho", "nlotes", "naoagreg"])
    ap.add_argument("--datasets", nargs="*", default=None)
    ap.add_argument("--reps", type=int, default=30)
    ap.add_argument("--rep-inicial", type=int, default=1)
    ap.add_argument("--workers", type=int, default=32)
    ap.add_argument("--checar055", action="store_true",
                    help="na parte principal, roda também as referências do exp_055 em n = 500")
    a = ap.parse_args()
    nomes = [d for d in B.UCI_BINARY_DATASETS if not a.datasets or d in a.datasets]
    tam = {}
    for d in nomes:
        X, _ = B.get_data(d)
        tam[d] = X.size
    reps = range(a.rep_inicial - 1, a.reps)
    pend = []
    for parte in a.partes:                      # partes em ordem de prioridade
        ps = [(parte, d, r) for r in reps for d in nomes if not feito(parte, d, r)]
        ps.sort(key=lambda t: (t[2], -tam[t[1]]))
        pend += ps
    print(f"{len(pend)} tarefas pendentes ({', '.join(a.partes)}) | workers {a.workers}", flush=True)
    t_ini = time.perf_counter()
    n_ok = n_falha = 0
    with ProcessPoolExecutor(a.workers) as pool:
        futs = {pool.submit(rodar, p, d, r, a.checar055): (p, d, r) for p, d, r in pend}
        while futs:
            prontos, _ = wait(list(futs), return_when=FIRST_COMPLETED)
            for f in prontos:
                p, d, r = futs.pop(f)
                try:
                    dt = f.result()
                    n_ok += 1
                    print(f"[{n_ok}/{len(pend)}] {p} {d} rep {r + 1} ({dt:.0f} s) | decorrido "
                          f"{(time.perf_counter() - t_ini) / 3600:.2f} h", flush=True)
                except Exception:
                    n_falha += 1
                    print(f"FALHOU {p} {d} rep {r + 1}:\n{traceback.format_exc()}", flush=True)
    print(f"fim: {n_ok} tarefas, {n_falha} falhas, {(time.perf_counter() - t_ini) / 3600:.2f} h", flush=True)


if __name__ == "__main__":
    main()
