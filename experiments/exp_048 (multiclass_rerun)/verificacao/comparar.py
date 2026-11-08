"""Compara, batch a batch, as linhas de verificacao/teste.csv (exp_048) com as
mesmas repetições do results.csv do exp_043 (extraídas em ref_exp043.csv)."""
import numpy as np
import pandas as pd

ref = pd.read_csv("ref_exp043.csv")
new = pd.read_csv("teste.csv")
for ds in sorted(set(ref.dataset) & set(new.dataset)):
    r, n = ref[ref.dataset == ds], new[new.dataset == ds]
    print(f"== {ds}")
    for m in sorted(set(r.modelo)):
        a = r[r.modelo == m].erro.to_numpy()
        b = n[n.modelo == m].erro.to_numpy()
        print(f"   {m:26s} max|diff| = {np.abs(a - b).max():.1e}   AE médio exp_043 = {a.mean():.5f}  exp_048 = {b.mean():.5f}")
