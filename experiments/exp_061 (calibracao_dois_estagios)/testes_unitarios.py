"""Conferências do simplex_linear.py (rodar antes do experimento): python testes_unitarios.py

1. A projeção por coluna coincide com a projeção do exp_058 (firat.proj_simplex) coluna a coluna.
2. O ajuste por FISTA chega ao mesmo objetivo que o SLSQP do scipy em problemas pequenos, com as
   colunas no simplex.
3. Com dados gerados por uma M conhecida e sem ruído, o ajuste recupera M.
4. Em estimativas reais do exp_058 (K = 50), o ajuste converge e a saída fica no simplex.
"""
import glob
import os
import sys

import numpy as np
from scipy.optimize import minimize

HERE = os.path.dirname(os.path.abspath(__file__))
EXP058 = os.path.join(os.path.dirname(HERE), "exp_058 (calibracao_multiclasse)")
sys.path.insert(0, HERE)
sys.path.insert(1, EXP058)

from firat import proj_simplex                          # noqa: E402
from simplex_linear import aplicar, ajustar, objetivo, proj_simplex_colunas   # noqa: E402

rng = np.random.default_rng(0)


def amostra_simplex(n, K):
    return rng.dirichlet(np.ones(K) * 0.7, size=n)


# 1. projeção por coluna
for K in (2, 3, 7, 50):
    V = rng.normal(size=(K, 9)) * 2
    ref = np.column_stack([proj_simplex(V[:, j]) for j in range(V.shape[1])])
    assert np.abs(proj_simplex_colunas(V) - ref).max() < 1e-12, K
print("1. projeção por coluna: ok")

# 2. FISTA contra SLSQP
for K in (2, 3, 4):
    for _ in range(5):
        Ph = amostra_simplex(300, K)
        M0 = rng.dirichlet(np.ones(K), size=K).T
        P = np.clip(Ph @ M0.T + rng.normal(scale=0.05, size=(300, K)), 0, None)
        P /= P.sum(axis=1, keepdims=True)
        M, info = ajustar(Ph, P)
        cons = [{"type": "eq", "fun": (lambda m, k=k: m.reshape(K, K)[:, k].sum() - 1.0)} for k in range(K)]
        r = minimize(lambda m: objetivo(m.reshape(K, K), Ph, P), np.eye(K).ravel(), method="SLSQP",
                     bounds=[(0, None)] * K * K, constraints=cons, options=dict(ftol=1e-14, maxiter=1000))
        f_fista, f_slsqp = objetivo(M, Ph, P), r.fun
        assert info["convergiu"] and f_fista <= f_slsqp * (1 + 1e-7) + 1e-12, (K, f_fista, f_slsqp)
        assert M.min() >= 0 and np.abs(M.sum(axis=0) - 1).max() < 1e-10
print("2. FISTA = SLSQP no objetivo (K = 2, 3, 4): ok")

# 3. recuperação sem ruído
for K in (3, 10):
    Ph = amostra_simplex(2000, K)
    M0 = rng.dirichlet(np.ones(K) * 0.5, size=K).T
    M, info = ajustar(Ph, Ph @ M0.T)
    assert np.abs(M - M0).max() < 1e-5, (K, np.abs(M - M0).max())
print("3. recuperação de M sem ruído (K = 3, 10): ok")

# 4. estimativas reais do exp_058 com K = 50
arq = sorted(glob.glob(os.path.join(EXP058, "resultados", "tarefas", "*.npz")), key=os.path.getsize)[-1]
z = np.load(arq)
for s in range(2):
    for b in range(z["est_val"].shape[1]):
        Ph, P = z["est_val"][s, b].astype(float), z["P_val"][s].astype(float)
        M, info = ajustar(Ph, P)
        Z = aplicar(M, z["est_te"][s, b].astype(float))
        assert info["convergiu"], (s, b, info)
        assert Z.min() >= 0 and np.abs(Z.sum(axis=1) - 1).max() < 1e-9
        assert objetivo(M, Ph, P) <= objetivo(np.eye(P.shape[1]), Ph, P) + 1e-9
print(f"4. {os.path.basename(arq)[:40]}… (K = {z['P_val'].shape[2]}): convergiu em todos os "
      "quantificadores e tamanhos, saída no simplex, objetivo abaixo da identidade: ok")
