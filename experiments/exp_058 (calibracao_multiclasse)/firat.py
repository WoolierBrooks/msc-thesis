"""Quantificadores multiclasse no arcabouço de Firat (2016), a partir dos escores de um classificador.

Firat, A. (2016). Unified Framework for Quantification. arXiv:1606.00868.

Cada método é uma transformação f(x) dos escores e uma perda. A coluna k da matriz X (L x K) é a
média de f nas instâncias de treinamento da classe k (escores out-of-fold); y é a média de f no
batch. A estimativa resolve  min perda(y, X pi)  com  pi >= 0  e  sum(pi) = 1.

Transformações, bins, limiares e perdas seguem o código R do autor (repositório
aykutfirat/Quantification, arquivo Quantification.r):

  PACC ("Prob")  f = escores                                  mínimos quadrados
  AC             f_l = 1[escore_l >= max escore] (argmax)       mínimos quadrados
  FM (Friedman)  f_l = 1[escore_l >= prevalência de treino_l]   mínimos quadrados
  MS (Forman)    f_l = 1[escore_l >= t], t = 0, 0,01, ..., 0,99; um problema por limiar,
                 mediana por classe entre os limiares e renormalização
  MM (Forman)    f = CDF dos escores de cada classe em 15 bins   desvio absoluto (L1)
  HDy            f = PMF dos escores de cada classe em 15 bins   distância de Hellinger

Diferenças em relação ao código R (decisões deste experimento, para parear com a quali): os escores
de treinamento vêm de validação cruzada em 5 partes (no R, 50 divisões aleatórias ao meio), o
classificador é a regressão logística do exp_055/056 (no R, LiblineaR), e o ruído de 1e-4 que o R
soma a X para estabilizar o solve.QP não é usado (o NNLS não precisa dele).

Também aqui, por usarem os mesmos escores: CC, PCC e EMQ (SLD; Saerens et al., 2002, com os
critérios de parada do QuaPy: epsilon 1e-4 no erro absoluto médio, mais de 10 iterações, até 1000)
e KDEyML (Moreo et al., incluído a pedido do aluno em 02/12/2026): uma KDE gaussiana (bandwidth
0,1) por classe sobre os escores out-of-fold, como o KDEyML do mlquantify usado na quali; a
prevalência maximiza a verossimilhança da mistura no batch. O mlquantify resolve essa maximização
com SLSQP na tolerância padrão; aqui ela é resolvida até a convergência por gradiente projetado
(o problema é côncavo, então o ótimo é único), porque o SLSQP leva cerca de 0,5 s por batch com 50
classes.
"""
import numpy as np
from scipy import sparse
from scipy.optimize import linprog, minimize, nnls
from sklearn.neighbors import KernelDensity

N_BINS = 15
MS_THRESHOLDS = np.arange(100) / 100.0
BASES = ("CC", "PCC", "EMQ", "AC", "PACC", "FM", "MS", "MM", "HDy", "KDEyML")
KDE_BANDWIDTH = 0.1   # o do KDEyML da quali (mlquantify, bandwidth=0.1)
KDE_EPS = 1e-10       # somado às densidades, como no mlquantify


# ----------------------------------------------------------------------------------------------
# Solucionadores no simplex
# ----------------------------------------------------------------------------------------------

def proj_simplex(v):
    """Projeção euclidiana de v no simplex (algoritmo por ordenação de Duchi et al., 2008)."""
    v = np.asarray(v, float)
    u = np.sort(v)[::-1]
    css = np.cumsum(u) - 1.0
    ind = np.arange(1, v.size + 1)
    cond = u - css / ind > 0
    rho = ind[cond][-1]
    return np.maximum(v - css[cond][-1] / rho, 0.0)


def _uniforme(K):
    return np.full(K, 1.0 / K)


def ls_simplex(X, y):
    """min ||y - X pi||^2  com  pi >= 0 e sum(pi) = 1.

    NNLS com a soma imposta por uma linha de peso alto (ponderação de Lawson e Hanson). A soma
    obtida difere de 1 por menos de 1e-8 e é renormalizada; conferido contra SLSQP em
    testes_unitarios.py."""
    X = np.asarray(X, float)
    y = np.asarray(y, float)
    K = X.shape[1]
    M = 1e4 * max(1.0, np.abs(X).max())
    A = np.vstack([X, np.full((1, K), M)])
    b = np.concatenate([y, [M]])
    try:
        pi = nnls(A, b, maxiter=100 * K)[0]
    except RuntimeError:
        return proj_simplex(np.linalg.lstsq(X, y, rcond=None)[0])
    s = pi.sum()
    return pi / s if s > 0 else _uniforme(K)


def lad_simplex(X, y):
    """min sum |y - X pi|  com  pi em [0, 1] e sum(pi) = 1 (programação linear, HiGHS)."""
    L, K = X.shape
    c = np.concatenate([np.zeros(K), np.ones(L)])
    I = sparse.identity(L, format="csr")
    Xs = sparse.csr_matrix(X)
    A_ub = sparse.vstack([sparse.hstack([Xs, -I]), sparse.hstack([-Xs, -I])], format="csr")
    b_ub = np.concatenate([y, -y])
    A_eq = np.concatenate([np.ones(K), np.zeros(L)])[None, :]
    bounds = [(0, 1)] * K + [(0, None)] * L
    r = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=[1.0], bounds=bounds, method="highs")
    if r.status != 0:
        return ls_simplex(X, y)
    pi = np.clip(r.x[:K], 0, None)
    s = pi.sum()
    return pi / s if s > 0 else _uniforme(K)


def _hellinger_fg(X, y):
    sy = np.sqrt(np.clip(y, 0, None))

    def f(p):
        return 1.0 - sy @ np.sqrt(np.clip(X @ p, 0, None))

    def g(p):
        return -(X.T @ (sy / (2.0 * np.sqrt(np.clip(X @ p, 1e-12, None)))))

    return f, g


def hellinger_slsqp(X, y, x0=None):
    """Hellinger no simplex por SLSQP (início uniforme, como o solnl do R; se falhar, parte da
    solução de mínimos quadrados). Correto, mas lento com muitas classes (cerca de 0,5 s por
    batch com 50 classes): fica como reserva e como referência nos testes unitários."""
    K = X.shape[1]
    f, g = _hellinger_fg(X, y)
    cons = [{"type": "eq", "fun": lambda p: p.sum() - 1.0, "jac": lambda p: np.ones(K)}]
    for inicio in (_uniforme(K) if x0 is None else x0, None):
        if inicio is None:
            inicio = ls_simplex(X, y)
        r = minimize(f, inicio, jac=g, method="SLSQP", bounds=[(0, 1)] * K, constraints=cons,
                     options={"maxiter": 1000, "ftol": 1e-15})
        if r.success:
            break
    pi = np.clip(r.x, 0, None)
    s = pi.sum()
    return pi / s if s > 0 else _uniforme(K)


def hellinger_simplex(X, y, maxit=5000, tol=1e-10, M=10):
    """min 1 - sum sqrt(y * max(X pi, 0))  com  pi >= 0 e sum(pi) = 1.

    O problema é convexo, então a solução não depende do método. Aqui: gradiente projetado
    espectral não monótono (SPG; Birgin, Martínez e Raydan, 2000), partindo da solução de mínimos
    quadrados, com projeção euclidiana no simplex. Dá a mesma solução do SLSQP (diferença menor
    que 1e-7; conferido em testes_unitarios.py) e é cerca de 100 vezes mais rápido com 26 ou mais
    classes. Se não convergir em maxit iterações, cai no SLSQP."""
    f, g = _hellinger_fg(X, y)
    x = ls_simplex(X, y)
    fx, gx, hist, alpha = f(x), g(x), [], 1.0
    hist.append(fx)
    for _ in range(maxit):
        d = proj_simplex(x - alpha * gx) - x
        if np.abs(d).max() < tol:
            break
        fmax, gd, lam = max(hist[-M:]), gx @ d, 1.0
        while True:
            xn = x + lam * d
            fn = f(xn)
            if fn <= fmax + 1e-4 * lam * gd or lam < 1e-12:
                break
            lam *= 0.5
        gn = g(xn)
        s, yv = xn - x, gn - gx
        syv = s @ yv
        alpha = min(1e10, max(1e-10, (s @ s) / syv)) if syv > 0 else 1e10
        x, fx, gx = xn, fn, gn
        hist.append(fx)
    else:
        return hellinger_slsqp(X, y)
    pi = np.clip(x, 0, None)
    s = pi.sum()
    return pi / s if s > 0 else _uniforme(X.shape[1])


def kdey_simplex(L, maxit=5000, tol=1e-10, M=10):
    """max sum_i log(alpha . L[:, i])  no simplex (máxima verossimilhança da mistura de KDEs).

    L: densidades (K x n) de cada classe em cada instância do batch, já com KDE_EPS. Gradiente
    projetado espectral não monótono (Birgin, Martínez e Raydan, 2000), do ponto uniforme, como o
    SLSQP do mlquantify; se não convergir, cai no SLSQP com tolerância apertada. Projeta v - max(v)
    em vez de v (a projeção é a mesma): no isolet as densidades chegam a 4e15 e, sem isso, a
    projeção perdia toda a precisão (falha das 30 tarefas do isolet na rodada de 02-03/12)."""
    K = L.shape[0]

    def f(a):
        return -np.sum(np.log(np.clip(a @ L, 1e-300, None)))

    def g(a):
        return -(L @ (1.0 / np.clip(a @ L, 1e-300, None)))

    x = _uniforme(K)
    fx, gx, hist, alpha = f(x), g(x), [], 1.0 / max(1.0, np.abs(g(x)).max())
    hist.append(fx)
    convergiu = False
    for _ in range(maxit):
        v = x - alpha * gx
        d = proj_simplex(v - v.max()) - x   # a projeção não muda com a translação; evita perda de
        if not np.all(np.isfinite(d)):      # precisão quando as densidades são enormes (isolet)
            break
        if np.abs(d).max() < tol:
            convergiu = True
            break
        fmax, gd, lam = max(hist[-M:]), gx @ d, 1.0
        while True:
            xn = x + lam * d
            fn = f(xn)
            if fn <= fmax + 1e-4 * lam * gd or lam < 1e-12:
                break
            lam *= 0.5
        gn = g(xn)
        s_, yv = xn - x, gn - gx
        syv = s_ @ yv
        alpha = min(1e10, max(1e-10, (s_ @ s_) / syv)) if syv > 0 else 1e10
        x, fx, gx = xn, fn, gn
        hist.append(fx)
    if not convergiu:
        cons = [{"type": "eq", "fun": lambda p: p.sum() - 1.0, "jac": lambda p: np.ones(K)}]
        x = minimize(f, _uniforme(K), jac=g, method="SLSQP", bounds=[(0, 1)] * K,
                     constraints=cons, options={"maxiter": 1000, "ftol": 1e-15}).x
    pi = np.clip(x, 0, None)
    s_ = pi.sum()
    return pi / s_ if s_ > 0 else _uniforme(K)


# ----------------------------------------------------------------------------------------------
# Transformações dos escores
# ----------------------------------------------------------------------------------------------

def _bins(P):
    """Índice do bin (0 a 14) como o findInterval(P, seq(0, 1, 1/15), rightmost.closed=TRUE) do R."""
    return np.clip(np.floor(P * N_BINS).astype(np.int64), 0, N_BINS - 1)


def transformar(nome, P, prior=None, t=None):
    """Matriz n x L da transformação f aplicada aos escores P (n x K)."""
    if nome == "PACC":
        return P
    if nome == "AC":
        return (P >= P.max(axis=1, keepdims=True)).astype(float)
    if nome == "FM":
        return (P >= prior[None, :]).astype(float)
    if nome == "MS":
        return (P >= t).astype(float)
    if nome in ("MM", "HDy"):
        b = _bins(P)                                                   # n x K
        onehot = (b[:, :, None] == np.arange(N_BINS)[None, None, :])   # n x K x 15
        if nome == "MM":
            onehot = np.cumsum(onehot, axis=2)                         # CDF: 1[bin <= i]
        return onehot.reshape(P.shape[0], -1).astype(float)
    raise ValueError(nome)


def matriz_X(F, y, presentes):
    """Coluna k: média de F nas instâncias da classe k (só para as classes presentes)."""
    return np.column_stack([F[y == k].mean(axis=0) for k in presentes])


def matriz_lotes(indices, n):
    """Matriz esparsa (n_batches x n) cujo produto com F dá a média de F em cada batch (os índices
    podem repetir, porque o UPP sorteia com reposição)."""
    linhas = np.repeat(np.arange(len(indices)), [len(i) for i in indices])
    cols = np.concatenate(indices)
    pesos = np.concatenate([np.full(len(i), 1.0 / len(i)) for i in indices])
    return sparse.csr_matrix((pesos, (linhas, cols)), shape=(len(indices), n))


# ----------------------------------------------------------------------------------------------
# EMQ (SLD)
# ----------------------------------------------------------------------------------------------

def emq(P, prior, epsilon=1e-4, max_iter=1000):
    """EM de Saerens et al. (2002), com as regras de parada do quapy.method.aggregative.EMQ.EM."""
    qs = prior.copy()
    anterior = None
    for s in range(max_iter):
        ps = (qs / prior) * P
        ps /= ps.sum(axis=1, keepdims=True)
        qs = ps.mean(axis=0)
        if anterior is not None and np.abs(qs - anterior).mean() < epsilon and s > 10:
            break
        anterior = qs
    return qs


# ----------------------------------------------------------------------------------------------
# Todos os quantificadores-base de uma vez
# ----------------------------------------------------------------------------------------------

def estimar_todos(P_oof, y_oof, P_inst, lotes, C, bases=BASES):
    """Estimativas (n_batches x C) de cada quantificador-base.

    P_oof, y_oof: escores out-of-fold e rótulos do treinamento (para X e para a prevalência de
    treino); P_inst: escores das instâncias de onde saem os batches; lotes: lista de vetores de
    índices em P_inst. Classes sem nenhuma instância de treino ficam com prevalência 0."""
    presentes = np.array([k for k in range(C) if np.any(y_oof == k)])
    prior = np.bincount(y_oof, minlength=C) / len(y_oof)
    B = matriz_lotes(lotes, P_inst.shape[0])
    nb = len(lotes)
    out = {}

    def embutir(v):
        full = np.zeros(C)
        full[presentes] = v
        return full

    for nome in bases:
        if nome == "CC":
            onehot = np.zeros_like(P_inst)
            onehot[np.arange(len(P_inst)), P_inst.argmax(axis=1)] = 1.0
            out[nome] = np.asarray(B @ onehot)
        elif nome == "PCC":
            out[nome] = np.asarray(B @ P_inst)
        elif nome == "EMQ":
            Pp = P_inst[:, presentes]
            pr = prior[presentes]
            out[nome] = np.array([embutir(emq(Pp[i], pr)) for i in lotes])
        elif nome == "KDEyML":
            dens = np.vstack([np.exp(KernelDensity(bandwidth=KDE_BANDWIDTH).fit(P_oof[y_oof == k])
                                     .score_samples(P_inst)) for k in presentes]) + KDE_EPS
            out[nome] = np.array([embutir(kdey_simplex(dens[:, i])) for i in lotes])
        elif nome == "MS":
            ests = np.empty((len(MS_THRESHOLDS), nb, len(presentes)))
            for j, t in enumerate(MS_THRESHOLDS):
                X = matriz_X(transformar("MS", P_oof, t=t), y_oof, presentes)
                Y = np.asarray(B @ transformar("MS", P_inst, t=t))
                ests[j] = [ls_simplex(X, y) for y in Y]
            med = np.median(ests, axis=0)                     # mediana entre os limiares
            med /= np.where(med.sum(axis=1, keepdims=True) > 0, med.sum(axis=1, keepdims=True), 1)
            out[nome] = np.array([embutir(v) for v in med])
        else:
            F_oof = transformar(nome, P_oof, prior=prior)
            X = matriz_X(F_oof, y_oof, presentes)
            Y = np.asarray(B @ transformar(nome, P_inst, prior=prior))
            if nome == "MM":
                resolver = lambda X_, y_: lad_simplex(np.clip(X_, 0, 1), np.clip(y_, 0, 1))
            elif nome == "HDy":
                resolver = hellinger_simplex
            else:
                resolver = ls_simplex
            out[nome] = np.array([embutir(resolver(X, y)) for y in Y])
    return out
