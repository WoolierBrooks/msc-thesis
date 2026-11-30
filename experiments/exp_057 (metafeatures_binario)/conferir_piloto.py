"""Confere se o exp_057 reproduz o exp_056 e o exp_055 na repetição 1.

- ctrl056|GBR (réplica do MRQ-EM1 (GBR)) contra nosyn_gbr|emq1 do exp_056;
- em|GBR (só a classe positiva, um regressor) contra o mesmo;
- ref|<método> (só no piloto, --checar055) contra as referências do exp_055;
- as prevalências reais dos batches de teste contra as dos dois experimentos.
Uso: python conferir_piloto.py
"""
import glob
import os

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
EXPS = os.path.dirname(HERE)
CSV056 = os.path.join(EXPS, "exp_056 (calibracao_independente)", "results_mrq_binario_final.csv")
CSV055 = os.path.join(EXPS, "exp_055 (quali_final)", "results_binario_lr.csv")


def ler_rep1(path, filtro):
    partes = []
    for ch in pd.read_csv(path, usecols=["dataset", "repetition", "modelo", "variante", "batch",
                                         "prev_real", "prev_pred"], chunksize=3_000_000):
        ch = ch[(ch.repetition == 1) & filtro(ch)]
        if len(ch):
            partes.append(ch)
    return pd.concat(partes)


def main():
    arqs = sorted(glob.glob(os.path.join(HERE, "resultados", "principal", "*__r01.npz")))
    if not arqs:
        print("sem resultados da repetição 1")
        return
    d56 = ler_rep1(CSV056, lambda c: (c.modelo == "nosyn_gbr") & (c.variante == "emq1"))
    d55 = ler_rep1(CSV055, lambda c: c.variante == "-")
    linhas = []
    for a in arqs:
        z = np.load(a)
        ds = os.path.basename(a).split("__")[0]
        nomes = list(z["nomes"])
        pred = z["pred"].astype(float)
        p = z["p_real"]
        r56 = d56[d56.dataset == ds].sort_values("batch")
        lin = {"dataset": ds}
        if len(r56) == len(p):
            lin["prev_real_igual_056"] = bool(np.allclose(r56.prev_real.values, p))
            lin["ctrl056_vs_056"] = float(np.abs(pred[nomes.index("ctrl056|GBR")] - r56.prev_pred.values).max())
            lin["em_gbr_vs_056"] = float(np.abs(pred[nomes.index("em|GBR")] - r56.prev_pred.values).max())
            lin["dAE_em_gbr"] = float(np.abs(pred[nomes.index("em|GBR")] - p).mean()
                                      - np.abs(r56.prev_pred.values - p).mean())
        difs = []
        for n in nomes:
            if not n.startswith("ref|"):
                continue
            r = d55[(d55.dataset == ds) & (d55.modelo == n[4:])].sort_values("batch")
            if len(r) == len(p):
                difs.append(float(np.abs(pred[nomes.index(n)] - r.prev_pred.values).max()))
        if difs:
            lin["refs_vs_055_max"] = max(difs)
        linhas.append(lin)
    df = pd.DataFrame(linhas)
    pd.set_option("display.width", 200)
    print(df.to_string(index=False))
    print("\nresumo:")
    for c in df.columns[1:]:
        print(f"  {c}: max {df[c].max()}")


if __name__ == "__main__":
    main()
