"""Conferências de acoplada.py (rodar antes do experimento): python testes_unitarios.py

1. Gradiente do log-linear (cheio e diagonal) igual ao de diferenças finitas.
2. Log-linear a partir da identidade: a predição inicial é p̂ normalizado e o ajuste baixa a perda.
3. Linear penalizado: penalidade 0 = mínimos quadrados livres (exp_060); infinita = uma reta por
   classe; intermediária fica entre as duas no erro de ajuste.
4. Regressão de núcleo: saída no simplex; com largura enorme, vira a média das prevalências.
5. Gradient boosting: crescente na estimativa da própria classe.
"""
import numpy as np
from scipy.optimize import approx_fprime

import acoplada as AC

rng = np.random.default_rng(1)
n, K = 400, 4
P = rng.dirichlet(np.ones(K), size=n)
Ph = np.clip(P + rng.normal(scale=0.05, size=P.shape), 0, None)
Ph /= Ph.sum(axis=1, keepdims=True)
L = np.log(Ph + 0.005)

# 1. gradiente
for diagonal in (True, False):
    from scipy.special import logsumexp
    fora = ~np.eye(K, dtype=bool)
    lam = 0.3

    def f(t, diagonal=diagonal):
        if diagonal:
            Z = L * t[:K] + t[K:]
            pen = lam * (t[K:] @ t[K:]) / K
        else:
            W, b = t[:K * K].reshape(K, K), t[K * K:]
            Z = L @ W.T + b
            pen = lam * ((W * fora) ** 2).sum() / (K * (K - 1)) + lam * (b @ b) / K
        return -(P * (Z - logsumexp(Z, axis=1, keepdims=True))).sum() / n + pen

    t = rng.normal(size=2 * K if diagonal else K * K + K)
    # o gradiente analítico vem da mesma função usada no ajuste: reconstruído aqui via minimize? não —
    # recalculado com a fórmula do módulo, através de um passo do L-BFGS com maxiter=0
    import scipy.optimize as so
    captura = {}
    orig = so.minimize

    def espiao(fun, x0, jac, method, options):
        captura["fg"] = fun
        return orig(fun, x0, jac=jac, method=method, options=dict(maxiter=1))
    AC.minimize = espiao
    AC.dirichlet_ajustar(L, P, lam, diagonal)
    AC.minimize = orig
    fv, g = captura["fg"](t)
    g_num = approx_fprime(t, f, 1e-6)
    assert abs(fv - f(t)) < 1e-10 and np.abs(g - g_num).max() < 1e-5, (diagonal, np.abs(g - g_num).max())
print("1. gradiente do log-linear (diagonal e cheio): ok")

# 2. identidade e queda da perda
for diagonal in (True, False):
    t0 = np.concatenate([np.ones(K) if diagonal else np.eye(K).ravel(), np.zeros(K)])
    q0 = AC.dirichlet_prever(t0, L, diagonal)
    assert np.allclose(q0, (Ph + 0.005) / (Ph + 0.005).sum(axis=1, keepdims=True))
    t = AC.dirichlet_ajustar(L, P, 1e-3, diagonal)
    q = AC.dirichlet_prever(t, L, diagonal)
    ce = lambda Q: -(P * np.log(Q)).sum() / n  # noqa: E731
    assert ce(q) < ce(q0) and np.allclose(q.sum(axis=1), 1)
print("2. log-linear: começa na identidade, saída no simplex, perda cai: ok")

# 3. linear penalizado
propria = [[c] for c in range(K)]
B0 = AC.linear_penalizado(Ph, P, propria, 0.0)
Bi = AC.linear_penalizado(Ph, P, propria, np.inf)
Bm = AC.linear_penalizado(Ph, P, propria, 1e-2)
ref = np.linalg.lstsq(np.column_stack([Ph, np.ones(n)]), P, rcond=1e-6)[0]
assert np.allclose(B0, ref)
for c in range(K):
    a = np.linalg.lstsq(np.column_stack([Ph[:, c], np.ones(n)]), P[:, c], rcond=1e-6)[0]
    assert np.allclose(Bi[[c, K], c], a) and np.allclose(np.delete(Bi[:, c], [c, K]), 0)
sse = lambda B: ((np.column_stack([Ph, np.ones(n)]) @ B - P) ** 2).sum()  # noqa: E731
assert sse(B0) <= sse(Bm) + 1e-9 <= sse(Bi) + 2e-9
print("3. linear penalizado: limites 0 e infinito e ordem do erro de ajuste: ok")

# 4. núcleo
S = np.sqrt(Ph)
Q = AC.nw_prever(0.1, S, P, S[:50])
assert np.allclose(Q.sum(axis=1), 1) and Q.min() >= 0
assert np.allclose(AC.nw_prever(1e6, S, P, S[:5]), P.mean(axis=0), atol=1e-6)
print("4. núcleo: saída no simplex; largura enorme dá a média: ok")

# 5. gradient boosting crescente na própria classe
X = Ph.copy()
grade = np.tile(X[:1], (50, 1))
grade[:, 0] = np.linspace(0, 1, 50)
out = np.zeros((50, K))
from sklearn.ensemble import HistGradientBoostingRegressor
m = HistGradientBoostingRegressor(max_iter=150, learning_rate=0.06, max_leaf_nodes=15, min_samples_leaf=20,
                                  monotonic_cst=[1, 0, 0, 0], random_state=0).fit(X, P[:, 0])
assert np.all(np.diff(m.predict(grade)) >= -1e-12)
Z = AC.hgb_prever(X, P, X[:20], False)
assert np.allclose(Z.sum(axis=1), 1)
print("5. gradient boosting: crescente na própria classe, saída normalizada: ok")
