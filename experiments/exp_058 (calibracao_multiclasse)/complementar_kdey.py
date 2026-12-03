"""Complemento do exp_058: KDEyML nas tarefas gravadas antes de ele entrar no código.

O KDEyML entrou no firat.py às 23h02 de 02/12/2026, com a rodada completa em andamento (pedido do
aluno). As tarefas iniciadas depois já o incluem; as anteriores (resultados/tarefas/*.npz sem
"KDEyML" em `bases`) são refeitas aqui só com o KDEyML: mesma função run_task, mesmas sementes,
divisões, classificadores e batches, gravando em resultados_kdey/. A análise junta as duas pastas.

Uso: python complementar_kdey.py --workers 16   (tem resume: pula o que já está em resultados_kdey)
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
           "NUMEXPR_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[_v] = "1"

import argparse
import glob
import json
import time
import traceback
from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, wait

import numpy as np

import rodar

HERE = os.path.dirname(os.path.abspath(__file__))
SAIDA = "resultados_kdey"


def pendentes():
    entradas = {ds: (src, meta) for ds, src, meta in rodar.P.ALL_ENTRIES}
    pend = []
    for arq in sorted(glob.glob(os.path.join(HERE, "resultados", "tarefas", "*.npz"))):
        z = np.load(arq)
        if "KDEyML" in list(z["bases"]):
            continue
        m = json.loads(str(z["meta"]))
        ds, rep = m["dataset"], m["repetition"] - 1
        if not os.path.exists(rodar.nome_arquivo(ds, rep, SAIDA)):
            pend.append((ds, rep) + entradas[ds])
    return pend


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=16)
    ap.add_argument("--mem-gb", type=float, default=70.0)
    args = ap.parse_args()
    cfg = dict(rodar.PADRAO, tamanhos=list(rodar.PADRAO["tamanhos"]), saida=SAIDA, bases=["KDEyML"])
    pend = pendentes()
    mem = {}
    for ds, _, src, meta in pend:
        if ds not in mem:
            X, _ = rodar.P.load_full_dataset(ds, src, meta)
            mem[ds] = rodar.P.estimate_gb(min(X.shape[0], 2 * rodar.P.MAX_TRAIN_SAMPLES), X.shape[1])
    print(f"{len(pend)} tarefas sem KDEyML; {args.workers} processos; {cfg}", flush=True)
    medias = os.path.join(HERE, SAIDA, "medias.csv")
    os.makedirs(os.path.join(HERE, SAIDA), exist_ok=True)
    t_ini, feitas, falhas = time.perf_counter(), 0, 0
    with ProcessPoolExecutor(max_workers=args.workers, max_tasks_per_child=1) as pool:
        rodando = {}
        while pend or rodando:
            usado = sum(mem[ds] for ds, _ in rodando.values())
            i = 0
            while i < len(pend) and len(rodando) < args.workers:
                ds, r, src, meta = pend[i]
                if usado + mem[ds] <= args.mem_gb or not rodando:
                    rodando[pool.submit(rodar.run_task, ds, src, meta, r, cfg)] = (ds, r)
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
                          f"KDEyML {te / 60:.1f}) | decorrido {(time.perf_counter() - t_ini) / 3600:.2f} h",
                          flush=True)
                except Exception:
                    falhas += 1
                    print(f"❌ {ds} rep {r + 1}\n{traceback.format_exc()}", flush=True)
    print(f"🏁 {feitas} tarefas em {(time.perf_counter() - t_ini) / 3600:.2f} h; falhas: {falhas}",
          flush=True)


if __name__ == "__main__":
    main()
