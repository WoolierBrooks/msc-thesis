"""Conferências da isotônica L1 (rodar antes do experimento: python testes_unitarios.py)."""
import time

import numpy as np
from scipy import sparse
from scipy.optimize import linprog
from sklearn.isotonic import IsotonicRegression

from isotonica_l1 import IsotonicaL1, ajustar

rng = np.random.default_rng(0)


def l1_por_lp(x, y):
    """Ótimo da isotônica L1 por programação linear (HiGHS): min sum |y_i - f(x_i)|, f crescente
    nos x distintos. Variáveis: f (um por x distinto) e as folgas e_i >= |y_i - f|."""
    xs, inv = np.unique(x, return_inverse=True)
    m, n = len(xs), len(y)
    c = np.concatenate([np.zeros(m), np.ones(n)])
    Fm = sparse.csr_matrix((np.ones(n), (np.arange(n), inv)), shape=(n, m))
    I = sparse.identity(n, format="csr")
    D = sparse.diags([np.ones(m - 1), -np.ones(m - 1)], [0, 1], shape=(m - 1, m), format="csr")
    A = sparse.vstack([sparse.hstack([Fm, -I]), sparse.hstack([-Fm, -I]),
                       sparse.hstack([D, sparse.csr_matrix((m - 1, n))])], format="csr")
    b = np.concatenate([y, -y, np.zeros(m - 1)])
    r = linprog(c, A_ub=A, b_ub=b, bounds=[(None, None)] * m + [(0, None)] * n, method="highs")
    return r.fun


# 1. ótimo igual ao da programação linear, com e sem empates em x (o CC dá muitos empates)
pior = 0.0
for n, empates in [(50, False), (300, False), (300, True), (2000, True)]:
    for _ in range(10):
        x = rng.random(n)
        if empates:
            x = np.round(x * 40) / 40
        y = np.clip(x + rng.normal(0, .15, n) + rng.standard_t(2, n) * .03, 0, 1)
        xs, f = ajustar(x, y)
        assert np.all(np.diff(f) >= -1e-12), "não é crescente"
        obj = np.abs(y - np.interp(x, xs, f)).sum()
        pior = max(pior, obj - l1_por_lp(x, y))
print(f"isotônica L1 x programação linear: excesso máximo de objetivo {pior:.1e}")
assert pior < 1e-7

# 2. dados já crescentes e sem empates: L1 e L2 devolvem os próprios pontos; a predição
#    (interpolação e corte fora do intervalo) é igual à do scikit-learn usado no exp_058
x = np.sort(rng.random(200))
y = np.sort(rng.random(200))
sk = IsotonicRegression(y_min=0.0, y_max=1.0, increasing=True, out_of_bounds="clip").fit(x, y)
l1 = IsotonicaL1().fit(x, y)
novos = np.concatenate([rng.random(500), [-0.5, 1.5, x.min(), x.max()]])
assert np.abs(sk.predict(novos) - l1.predict(novos)).max() < 1e-12
print("predição igual à do scikit-learn em dados crescentes: ok")

# 3. mediana, e não média, por trecho: um ponto extremo puxa a L2, não a L1
x = np.array([0.1, 0.2, 0.3, 0.4])
y = np.array([0.5, 0.4, 0.45, 0.95])          # 0,5 > 0,4: o primeiro par vira um trecho
xs, f = ajustar(x, y)
assert np.allclose(f, [0.45, 0.45, 0.45, 0.95]), f
print("trechos pela mediana: ok")

# 4. tempo no tamanho do experimento (3300 pares)
x = rng.random(3300)
y = np.clip(x + rng.normal(0, .1, 3300), 0, 1)
t = time.perf_counter()
for _ in range(20):
    ajustar(x, y)
print(f"tempo por ajuste com 3300 pares: {(time.perf_counter() - t) / 20 * 1000:.1f} ms")
