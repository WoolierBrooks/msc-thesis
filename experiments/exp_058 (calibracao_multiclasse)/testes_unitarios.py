"""Conferências dos solucionadores e do EMQ (rodar antes do piloto: python testes_unitarios.py)."""
import numpy as np
from scipy.optimize import minimize

from firat import emq, hellinger_simplex, lad_simplex, ls_simplex, proj_simplex

rng = np.random.default_rng(0)


def slsqp_ls(X, y):
    K = X.shape[1]
    r = minimize(lambda p: np.sum((y - X @ p) ** 2), np.full(K, 1 / K), method="SLSQP",
                 bounds=[(0, 1)] * K, constraints=[{"type": "eq", "fun": lambda p: p.sum() - 1}],
                 options={"ftol": 1e-14, "maxiter": 1000})
    return r.x


# 1. ls_simplex == SLSQP (objetivo igual ou menor)
pior = 0.0
for K, L in [(3, 3), (10, 10), (26, 26), (50, 50), (10, 150)]:
    for _ in range(20):
        X = rng.dirichlet(np.ones(L), size=K).T + 0.05 * rng.random((L, K))
        y = X @ rng.dirichlet(np.ones(K)) + 0.02 * rng.normal(size=L)
        a, b = ls_simplex(X, y), slsqp_ls(X, y)
        fa, fb = np.sum((y - X @ a) ** 2), np.sum((y - X @ b) ** 2)
        assert abs(a.sum() - 1) < 1e-9 and a.min() >= 0
        pior = max(pior, fa - fb)
print(f"ls_simplex: pior excesso de objetivo sobre o SLSQP = {pior:.2e}")
assert pior < 1e-7

# 2. recupera prevalência exata quando y = X pi
X = rng.dirichlet(np.ones(10), size=10).T
pi = rng.dirichlet(np.ones(10))
assert np.abs(ls_simplex(X, X @ pi) - pi).max() < 1e-6
assert np.abs(lad_simplex(X, X @ pi) - pi).max() < 1e-6
assert np.abs(hellinger_simplex(X, X @ pi) - pi).max() < 1e-3
print("recuperação exata: ok (L2, L1, Hellinger)")

# 3. projeção no simplex == ls_simplex com X = I
for _ in range(50):
    v = rng.normal(size=12)
    assert np.abs(proj_simplex(v) - ls_simplex(np.eye(12), v)).max() < 1e-7
print("projeção no simplex: ok")

# 3b. Hellinger: SPG (usado no experimento) == SLSQP (referência), em problemas do tipo HDy
from firat import hellinger_slsqp, matriz_X, transformar
pior_p, pior_f = 0.0, 0.0
for K in (3, 10, 26, 50):
    n = 3000
    y_ = rng.integers(0, K, n)
    P = rng.dirichlet(np.ones(K) * 0.3, n)
    P[np.arange(n), y_] += rng.uniform(0.2, 2)
    P /= P.sum(1, keepdims=True)
    F = transformar("HDy", P)
    X = matriz_X(F, y_, np.arange(K))
    for _ in range(5):
        yb = F[rng.integers(0, n, 500)].mean(0)
        a, b = hellinger_simplex(X, yb), hellinger_slsqp(X, yb)
        sy = np.sqrt(yb)
        fobj = lambda p: 1 - sy @ np.sqrt(np.clip(X @ p, 0, None))
        pior_p, pior_f = max(pior_p, np.abs(a - b).max()), max(pior_f, fobj(a) - fobj(b))
print(f"Hellinger SPG x SLSQP: diferença máxima {pior_p:.1e}; excesso de objetivo {pior_f:.1e}")
assert pior_p < 1e-6 and pior_f < 1e-10

# 3c. KDEyML: SPG (usado no experimento) == SLSQP com tolerância apertada
from firat import KDE_EPS, kdey_simplex
pior = 0.0
for K in (3, 10, 26, 50):
    for _ in range(5):
        L = rng.gamma(0.5, 1.0, size=(K, 500)) * (rng.random((K, 1)) + 0.1) + KDE_EPS
        a = kdey_simplex(L)
        nll = lambda x: -np.sum(np.log(np.clip(x @ L, 1e-300, None)))
        b = minimize(nll, np.full(K, 1 / K), method="SLSQP", bounds=[(0, 1)] * K,
                     constraints=[{"type": "eq", "fun": lambda p: p.sum() - 1}],
                     options={"ftol": 1e-15, "maxiter": 2000}).x
        b = np.clip(b, 0, None) / np.clip(b, 0, None).sum()
        pior = max(pior, nll(a) - nll(b))
print(f"KDEyML SPG x SLSQP: excesso de -log verossimilhança {pior:.1e}")
assert pior < 1e-6

# 4. EMQ == quapy EMQ.EM
from quapy.method.aggregative import EMQ as QEMQ
for K in (3, 10, 26):
    P = rng.dirichlet(np.ones(K) * 0.5, size=500)
    prior = rng.dirichlet(np.ones(K) * 5)
    a = emq(P, prior)
    b = QEMQ.EM(prior, P)[0]
    assert np.abs(a - b).max() < 1e-12, (a, b)
print("EMQ igual ao quapy EMQ.EM: ok")

# 5. KDEyML com densidades de escalas muito diferentes (caso do isolet: até 4e15)
for K in (26, 50):
    for _ in range(5):
        L = np.exp(rng.uniform(-48, 36, size=(K, 500))) + KDE_EPS
        a = kdey_simplex(L)
        nll = lambda x: -np.sum(np.log(np.clip(x @ L, 1e-300, None)))
        b = minimize(nll, np.full(K, 1 / K), method="SLSQP", bounds=[(0, 1)] * K,
                     constraints=[{"type": "eq", "fun": lambda p: p.sum() - 1}],
                     options={"ftol": 1e-15, "maxiter": 2000}).x
        b = np.clip(b, 0, None) / np.clip(b, 0, None).sum()
        assert np.isfinite(a).all() and abs(a.sum() - 1) < 1e-9 and nll(a) <= nll(b) + 1e-6 * abs(nll(b))
print("KDEyML com densidades de 1e-21 a 4e15: ok")
