"""exp_062 — calibração multiclasse que liga as classes, regularizada e não linear.

Pergunta: a correção que liga as classes (a ideia do Firat nas reuniões de 30/11 e 16/12, na
forma da mensagem de 17/12, p_real ≈ A·p̂ + b) passa a superar a isotônica por classe + soma
quando a ligação é regularizada, com a força escolhida pelos dados de validação, ou quando o
modelo deixa de ser linear? Ver acoplada.py para as três suspeitas que motivam as variantes.

Nada de classificador é refeito: as estimativas brutas de validação (3 divisões × 1100 batches)
e de teste (1000 batches) vêm do exp_058, lidas sem alteração (carregar do exp_059). Mesmos 40
datasets, 30 repetições, 10 quantificadores-base, batches de 100 e de 500. Toda escolha de
hiperparâmetro usa só a validação: validação cruzada deixando uma das 3 divisões de fora.

Variantes por quantificador-base
  bruto          estimativa do quantificador (referência)
  iso_l1_soma    isotônica L1 por classe + soma: a melhor calibração até aqui (exp_059)
  lin_conj       p ≈ A·p̂ + b, ligação livre (exp_060)
  lin_classe     uma reta por classe: o mesmo modelo sem ligação (exp_060)
  lin_odir       p ≈ A·p̂ + b com penalidade só fora da diagonal; a força vai de 0 (lin_conj) a
                 infinito (lin_classe) e é escolhida por validação cruzada
  iso_lin_odir   isotônica por classe e depois a ligação penalizada sobre z (z de validação
                 cruzada entre as divisões); com força infinita, volta à isotônica + soma
  dir_diag       softmax(w ⊙ log p̂ + b): log-linear sem ligação (controle)
  dir_odir       softmax(W·log p̂ + b) com penalidade ODIR fora da diagonal (força por validação)
  nw             regressão de núcleo nas estimativas (largura por validação): a média das
                 prevalências reais de validação com estimativas parecidas
  hgb_own        gradient boosting por classe só com a própria estimativa, crescente (controle)
  hgb            gradient boosting por classe com as estimativas de todas as classes, crescente
                 na própria
Variantes que ligam também os quantificadores (uma por tarefa e tamanho de batch)
  media_ovr      média das 10 isotônicas + soma
  sel_val        a isotônica + soma do quantificador com menor erro na validação cruzada
  stack_own      para cada classe, regressão linear nas estimativas dessa classe pelos 10
                 quantificadores (liga quantificadores, não classes); penalidade por validação
  stack_lin      o mesmo, com as estimativas de todas as classes e penalidade fora da própria
                 classe (liga classes e quantificadores)

Conferência: bruto, lin_conj e lin_classe são comparados batch a batch com o exp_060, e
iso_l1_soma com o exp_059. Saída: resultados/tarefas/<tarefa>.npz e resultados/medias.csv
(as variantes de empilhamento com base = "todos"). Tem resume.
Uso: python rodar.py --workers 32
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
           "NUMEXPR_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[_v] = "1"

import argparse
import glob
import importlib.util
import json
import sys
import time
import traceback
import warnings
from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, wait

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")

HERE = os.path.dirname(os.path.abspath(__file__))
EXPERIMENTOS = os.path.dirname(HERE)
EXP059 = os.path.join(EXPERIMENTOS, "exp_059 (isotonica_l1)")
EXP060 = os.path.join(EXPERIMENTOS, "exp_060 (calibracao_linear)")
sys.path.insert(0, HERE)


def _modulo(nome, caminho):
    spec = importlib.util.spec_from_file_location(nome, caminho)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


R60 = _modulo("rodar060", os.path.join(EXP060, "rodar.py"))   # traz o exp_059 e o exp_058
R59 = R60.R59
EXP058 = R59.EXP058

from calibracao import _soma          # noqa: E402  (exp_058)
import acoplada as AC                 # noqa: E402

VARIANTES = ("bruto", "iso_l1_soma", "lin_conj", "lin_classe", "lin_odir", "iso_lin_odir",
             "dir_diag", "dir_odir", "nw", "hgb_own", "hgb")
V_EMP = ("media_ovr", "sel_val", "stack_own", "stack_lin")
HIPER = ("lin_odir", "iso_lin_odir", "dir_diag", "dir_odir", "nw")
GRADE_LIN = [0.0, 1e-5, 1e-4, 1e-3, 1e-2, 1e-1, np.inf]
GRADE_DIR = [1e-4, 1e-3, 1e-2, 1e-1, 1.0]
GRADE_NW = [0.5, 1.0, 2.0, 4.0, 8.0, 16.0]
GRADE_STACK = [1e-5, 1e-4, 1e-3, 1e-2, 1e-1, np.inf]
GRADE_OWN = [1e-6, 1e-4, 1e-2, 1.0]
PEN_PROPRIA_STACK = 1e-6
SAIDA = os.path.join(HERE, "resultados")


def iso_cruzada(Ph_val, P_val, grupo):
    """z de validação: isotônica L1 de cada divisão ajustada nas outras duas."""
    Z = np.empty_like(Ph_val)
    for g in np.unique(grupo):
        m = grupo == g
        Z[m] = R59._aplicar(R59._isos_l1(Ph_val[~m], P_val[~m]), Ph_val[m])
    return Z


def calibrar_base(Ph_val, P_val, grupo, Ph_te, tam, tempo):
    K = P_val.shape[1]
    propria = [[c] for c in range(K)]
    out, hip = {"bruto": Ph_te}, {}

    t = time.perf_counter()
    Z_te = R59._aplicar(R59._isos_l1(Ph_val, P_val), Ph_te)
    out["iso_l1_soma"] = _soma(Z_te)
    Z_cf = iso_cruzada(Ph_val, P_val, grupo)
    erro_val_ovr = float(np.abs(_soma(Z_cf) - P_val).mean())
    tempo["iso"] += time.perf_counter() - t

    t = time.perf_counter()
    out["lin_conj"] = R60.renormalizar(R60._com_intercepto(Ph_te) @ R60.lin_conj(Ph_val, P_val))
    f_lin = lambda lam, Xa, Pa, Xb: AC.linear_prever(AC.linear_penalizado(Xa, Pa, propria, lam), Xb)  # noqa: E731
    out["lin_classe"] = f_lin(np.inf, Ph_val, P_val, Ph_te)
    hip["lin_odir"], _ = AC.cv_grupos(GRADE_LIN, f_lin, Ph_val, P_val, grupo)
    out["lin_odir"] = f_lin(hip["lin_odir"], Ph_val, P_val, Ph_te)
    hip["iso_lin_odir"], _ = AC.cv_grupos(GRADE_LIN, f_lin, Z_cf, P_val, grupo)
    out["iso_lin_odir"] = f_lin(hip["iso_lin_odir"], Z_cf, P_val, Z_te)
    tempo["lin"] += time.perf_counter() - t

    t = time.perf_counter()
    eps = 0.5 / tam                                  # meia instância do batch
    Lv, Lt = np.log(np.clip(Ph_val, 0, None) + eps), np.log(np.clip(Ph_te, 0, None) + eps)
    for nome, diag in (("dir_diag", True), ("dir_odir", False)):
        f = lambda lam, La, Pa, Lb, d=diag: AC.dirichlet_prever(AC.dirichlet_ajustar(La, Pa, lam, d), Lb, d)  # noqa: E731
        hip[nome], _ = AC.cv_grupos(GRADE_DIR, f, Lv, P_val, grupo)
        out[nome] = f(hip[nome], Lv, P_val, Lt)
    tempo["dir"] += time.perf_counter() - t

    t = time.perf_counter()
    Sv, St = np.sqrt(np.clip(Ph_val, 0, None)), np.sqrt(np.clip(Ph_te, 0, None))
    esc = AC.nw_escala(Sv)
    f_nw = lambda h, Sa, Pa, Sb: AC.nw_prever(h * esc, Sa, Pa, Sb)  # noqa: E731
    hip["nw"], _ = AC.cv_grupos(GRADE_NW, f_nw, Sv, P_val, grupo)
    out["nw"] = f_nw(hip["nw"], Sv, P_val, St)
    tempo["nw"] += time.perf_counter() - t

    t = time.perf_counter()
    out["hgb_own"] = AC.hgb_prever(Ph_val, P_val, Ph_te, True)
    out["hgb"] = AC.hgb_prever(Ph_val, P_val, Ph_te, False)
    tempo["hgb"] += time.perf_counter() - t
    return out, hip, erro_val_ovr


def empilhar(est_val, P_val, grupo, est_te, ovr_te, erro_val_ovr, tempo):
    """Variantes que combinam os 10 quantificadores (est_*: B × n × K)."""
    t = time.perf_counter()
    B, _, K = est_val.shape
    Xv = np.concatenate(list(est_val), axis=1)          # n × (B·K), blocos por quantificador
    Xt = np.concatenate(list(est_te), axis=1)
    propria = [[b * K + c for b in range(B)] for c in range(K)]
    out, hip = {"media_ovr": np.mean(ovr_te, axis=0)}, {}
    hip["sel_val"] = int(np.argmin(erro_val_ovr))
    out["sel_val"] = ovr_te[hip["sel_val"]]
    f_own = lambda pen, Xa, Pa, Xb: AC.linear_prever(AC.linear_penalizado(Xa, Pa, propria, np.inf, pen), Xb)  # noqa: E731
    hip["stack_own"], _ = AC.cv_grupos(GRADE_OWN, f_own, Xv, P_val, grupo)
    out["stack_own"] = f_own(hip["stack_own"], Xv, P_val, Xt)
    f_lin = lambda pen, Xa, Pa, Xb: AC.linear_prever(  # noqa: E731
        AC.linear_penalizado(Xa, Pa, propria, pen, PEN_PROPRIA_STACK), Xb)
    hip["stack_lin"], _ = AC.cv_grupos(GRADE_STACK, f_lin, Xv, P_val, grupo)
    out["stack_lin"] = f_lin(hip["stack_lin"], Xv, P_val, Xt)
    tempo["stack"] += time.perf_counter() - t
    return out, hip


def referencias(arq, D):
    ref = {}
    for exp, vs in ((EXP060, ("bruto", "lin_conj", "lin_classe")), (EXP059, ("iso_l1_soma",))):
        z = np.load(os.path.join(exp, "resultados", "tarefas", os.path.basename(arq)))
        assert [str(b) for b in z["bases"]] == D["bases"], (exp, list(z["bases"]))
        for v in vs:
            ref[v] = z["erros"][:, :, list(z["variantes"]).index(v)]
    return ref


def nome_saida(arq):
    return os.path.join(SAIDA, "tarefas", os.path.basename(arq))


def run_task(arq):
    t0 = time.perf_counter()
    D = R59.carregar(arq)
    ref = referencias(arq, D)
    S, B, nb = len(D["tamanhos"]), len(D["bases"]), D["P_te"].shape[1]
    erros = np.empty((S, B, len(VARIANTES), nb), np.float32)
    erros_emp = np.empty((S, len(V_EMP), nb), np.float32)
    hiper = np.full((S, B, len(HIPER)), np.nan)
    hiper_emp = np.full((S, 3), np.nan)
    dif = {v: 0.0 for v in ref}
    tempo = dict(iso=0.0, lin=0.0, dir=0.0, nw=0.0, hgb=0.0, stack=0.0)
    for s, tam in enumerate(D["tamanhos"]):
        P_te = D["P_te"][s].astype(float)
        P_val = D["P_val"][s].astype(float)
        ovr_te, erro_val_ovr = [], []
        for b in range(B):
            out, hip, ev = calibrar_base(D["est_val"][s, b].astype(float), P_val, D["grupo"],
                                         D["est_te"][s, b].astype(float), tam, tempo)
            ovr_te.append(out["iso_l1_soma"])
            erro_val_ovr.append(ev)
            for j, v in enumerate(VARIANTES):
                erros[s, b, j] = np.abs(out[v] - P_te).mean(axis=1)
            for j, h in enumerate(HIPER):
                hiper[s, b, j] = hip[h]
            for v in ref:
                dif[v] = max(dif[v], float(np.abs(erros[s, b, VARIANTES.index(v)] - ref[v][s, b]).max()))
        out, hip = empilhar(D["est_val"][s].astype(float), P_val, D["grupo"],
                            D["est_te"][s].astype(float), np.array(ovr_te), erro_val_ovr, tempo)
        for j, v in enumerate(V_EMP):
            erros_emp[s, j] = np.abs(out[v] - P_te).mean(axis=1)
        hiper_emp[s] = [hip["sel_val"], hip["stack_own"], hip["stack_lin"]]
    m = D["meta"]
    os.makedirs(os.path.join(SAIDA, "tarefas"), exist_ok=True)
    saida = nome_saida(arq)
    meta = dict(dataset=m["dataset"], repetition=m["repetition"], n_classes=m["n_classes"],
                origem=os.path.basename(arq), dif_max_origem=dif, tempo=tempo,
                t_total=time.perf_counter() - t0)
    np.savez_compressed(saida + ".tmp.npz", tamanhos=np.array(D["tamanhos"]), bases=np.array(D["bases"]),
                        variantes=np.array(VARIANTES), erros=erros, variantes_emp=np.array(V_EMP),
                        erros_emp=erros_emp, hiper_nomes=np.array(HIPER), hiper=hiper,
                        hiper_emp=hiper_emp, meta=json.dumps(meta))
    os.replace(saida + ".tmp.npz", saida)
    linhas = [dict(dataset=m["dataset"], repetition=m["repetition"], n_classes=m["n_classes"], batch=t,
                   base=b, variante=v, ae=float(erros[s, i, j].mean()))
              for s, t in enumerate(D["tamanhos"]) for i, b in enumerate(D["bases"])
              for j, v in enumerate(VARIANTES)]
    linhas += [dict(dataset=m["dataset"], repetition=m["repetition"], n_classes=m["n_classes"], batch=t,
                    base="todos", variante=v, ae=float(erros_emp[s, j].mean()))
               for s, t in enumerate(D["tamanhos"]) for j, v in enumerate(V_EMP)]
    return pd.DataFrame(linhas), meta


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=os.cpu_count() or 1)
    ap.add_argument("--limite", type=int, default=None, help="só as N primeiras tarefas (piloto)")
    ap.add_argument("--filtro", default=None, help="só tarefas cujo nome contém este texto (piloto)")
    args = ap.parse_args()
    tarefas = sorted(glob.glob(os.path.join(EXP058, "resultados", "tarefas", "*.npz")),
                     key=lambda a: -os.path.getsize(a))
    if args.filtro:
        tarefas = [a for a in tarefas if args.filtro in os.path.basename(a)]
    pend = [a for a in tarefas if not os.path.exists(nome_saida(a))][:args.limite]
    print(f"{len(tarefas)} tarefas; {len(pend)} pendentes; {args.workers} processos", flush=True)
    os.makedirs(SAIDA, exist_ok=True)
    medias = os.path.join(SAIDA, "medias.csv")
    t_ini, feitas, falhas = time.perf_counter(), 0, 0
    pior = {}
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        rodando = {pool.submit(run_task, a): a for a in pend}
        while rodando:
            prontos, _ = wait(list(rodando), return_when=FIRST_COMPLETED)
            for fut in prontos:
                a = rodando.pop(fut)
                try:
                    linhas, meta = fut.result()
                    linhas.to_csv(medias, mode="a", header=not os.path.exists(medias), index=False)
                    feitas += 1
                    pior = {v: max(pior.get(v, 0.0), x) for v, x in meta["dif_max_origem"].items()}
                    dec = (time.perf_counter() - t_ini) / 60
                    if feitas % 25 == 0 or feitas == len(pend) or feitas <= 3:
                        print(f"✅ {feitas}/{len(pend)} | decorrido {dec:.1f} min | última: "
                              f"{meta['dataset'][:30]} rep {meta['repetition']} K={meta['n_classes']} "
                              f"({meta['t_total'] / 60:.1f} min)", flush=True)
                except Exception:
                    falhas += 1
                    print(f"❌ {os.path.basename(a)}\n{traceback.format_exc()}", flush=True)
    print("diferença máxima por batch contra o exp_059/060: "
          + ", ".join(f"{v} {x:.1e}" for v, x in pior.items()), flush=True)
    print(f"🏁 {feitas} tarefas em {(time.perf_counter() - t_ini) / 60:.1f} min; falhas: {falhas}", flush=True)


if __name__ == "__main__":
    main()
