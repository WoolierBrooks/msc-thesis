"""Calibrações que ligam as classes (exp_062): regularizadas e não lineares.

Ponto de partida (exp_058 a exp_061): a correção conjunta, que corrige cada classe olhando as
estimativas de todas, no máximo empata com a isotônica por classe + soma. Três suspeitas, e a
variante que ataca cada uma:

  sobreajuste   a matriz cheia tem K² parâmetros, ajustados em 3300 pares de validação de
                classificadores treinados em 70% do treino; com a isotônica antes (exp_060) ela
                piorou com batch 500. -> penalizar só os termos FORA da diagonal, com a força
                escolhida por validação cruzada entre as divisões de validação (de "sem ligação"
                a "ligação livre"): linear_penalizado e dirichlet_* (penalidade ODIR).
  linearidade   uma reta não acompanha a curvatura perto de 0 e de 1, que a isotônica acompanha.
                -> modelo log-linear com softmax (a saída já fica no simplex) e modelos não
                lineares: regressão de núcleo (Nadaraya-Watson) no espaço das estimativas e
                gradient boosting por classe, crescente na própria classe.
  mistura       uma matriz de transição só mistura (exp_061). -> nenhuma variante aqui impõe
                coeficientes não negativos.

Cada função recebe as estimativas e as prevalências reais dos batches de validação e devolve as
predições para outros batches.
"""
import numpy as np
from scipy.optimize import minimize
from scipy.special import logsumexp
from sklearn.ensemble import HistGradientBoostingRegressor

RCOND = 1e-6   # o mesmo corte de valores singulares do exp_060


def renormalizar(Z):
    """Corta em [0, 1] e divide pela soma (uniforme se tudo for zero), como no exp_060."""
    Z = np.clip(np.nan_to_num(Z), 0.0, 1.0)
    s = Z.sum(axis=1, keepdims=True)
    return np.where(s > 0, Z / np.where(s > 0, s, 1), 1.0 / Z.shape[1])


def cv_grupos(grade, ajustar_prever, X, P, grupo):
    """Escolhe o valor da grade pelo MAE com validação cruzada deixando uma divisão de validação
    de fora (as 3 divisões têm classificadores diferentes, como o teste tem o seu).
    ajustar_prever(valor, X_treino, P_treino, X_aval) devolve as predições já normalizadas."""
    erros = []
    for v in grade:
        tot = 0.0
        for g in np.unique(grupo):
            m = grupo == g
            tot += float(np.abs(ajustar_prever(v, X[~m], P[~m], X[m]) - P[m]).sum())
        erros.append(tot / P.size)
    return grade[int(np.argmin(erros))], erros


# ------------------------------------------------------------------ linear com ligação penalizada
def linear_penalizado(X, Y, propria, pen_fora, pen_propria=0.0):
    """Coeficientes B ((F+1) × K) de Y ≈ [X, 1]·B, uma regressão por classe de saída c:

        min ||Y_c − [X, 1]·β||² + n·pen_fora·Σ_{j ∉ propria[c]} β_j² + n·pen_propria·Σ_{j ∈ propria[c]} β_j²

    propria[c]: colunas de X que estimam a própria classe c (uma com um quantificador, uma por
    quantificador no empilhamento). pen_fora = inf: só as próprias colunas (sem ligação);
    pen_fora = pen_propria = 0: mínimos quadrados com pseudo-inversa, como o lin_conj do exp_060."""
    n, F = X.shape
    K = Y.shape[1]
    Xa = np.column_stack([X, np.ones(n)])
    if pen_fora == 0 and pen_propria == 0:
        return np.linalg.lstsq(Xa, Y, rcond=RCOND)[0]
    B = np.zeros((F + 1, K))
    if np.isinf(pen_fora):
        for c in range(K):
            cols = list(propria[c]) + [F]
            A = Xa[:, cols]
            if pen_propria == 0:
                B[cols, c] = np.linalg.lstsq(A, Y[:, c], rcond=RCOND)[0]
            else:
                d = np.r_[np.full(len(propria[c]), n * pen_propria), 0.0]
                B[cols, c] = np.linalg.solve(A.T @ A + np.diag(d), A.T @ Y[:, c])
        return B
    G = Xa.T @ Xa
    XtY = Xa.T @ Y
    for c in range(K):
        d = np.full(F + 1, n * pen_fora)
        d[F] = 0.0
        # piso de 1e-9 na própria coluna: uma classe nunca estimada (coluna nula) deixaria o
        # sistema singular; o piso dá coeficiente 0 a ela e não muda as demais soluções
        d[list(propria[c])] = n * max(pen_propria, 1e-9)
        B[:, c] = np.linalg.solve(G + np.diag(d), XtY[:, c])
    return B


def linear_prever(B, X):
    return renormalizar(np.column_stack([X, np.ones(len(X))]) @ B)


# ------------------------------------------------- log-linear com softmax (estilo Dirichlet, ODIR)
def dirichlet_ajustar(L, P, lam, diagonal, maxiter=300):
    """q = softmax(W·L + b), L = log(p̂ + ε), ajustado por entropia cruzada com as prevalências
    reais como alvo, a partir da identidade (W = I, b = 0, que devolve p̂ normalizado).
    Penalidade no estilo ODIR: lam·Σ_{fora da diagonal} W²/(K(K−1)) + lam·Σ b²/K. Com diagonal=True,
    W é diagonal (cada classe só olha a própria estimativa): o controle sem ligação."""
    n, K = L.shape
    fora = ~np.eye(K, dtype=bool)

    def fg(t):
        if diagonal:
            w, b = t[:K], t[K:]
            Z = L * w + b
        else:
            W, b = t[:K * K].reshape(K, K), t[K * K:]
            Z = L @ W.T + b
        logq = Z - logsumexp(Z, axis=1, keepdims=True)
        G = (np.exp(logq) - P) / n                     # derivada da entropia cruzada em Z
        f = -float((P * logq).sum()) / n + lam * float(b @ b) / K
        gb = G.sum(axis=0) + 2 * lam * b / K
        if diagonal:
            return f, np.concatenate([(G * L).sum(axis=0), gb])
        Wf = W * fora
        f += lam * float((Wf ** 2).sum()) / (K * (K - 1))
        gW = G.T @ L + 2 * lam * Wf / (K * (K - 1))
        return f, np.concatenate([gW.ravel(), gb])

    t0 = np.concatenate([np.ones(K) if diagonal else np.eye(K).ravel(), np.zeros(K)])
    r = minimize(fg, t0, jac=True, method="L-BFGS-B", options=dict(maxiter=maxiter))
    return r.x


def dirichlet_prever(t, L, diagonal):
    K = L.shape[1]
    Z = L * t[:K] + t[K:] if diagonal else L @ t[:K * K].reshape(K, K).T + t[K * K:]
    return np.exp(Z - logsumexp(Z, axis=1, keepdims=True))


# --------------------------------------------------- regressão de núcleo no espaço das estimativas
def nw_escala(S, m=1500, semente=0):
    """Mediana da distância ao vizinho mais próximo (numa amostra), a unidade da grade de larguras."""
    rng = np.random.default_rng(semente)
    A = S[rng.choice(len(S), min(m, len(S)), replace=False)]
    D2 = (A ** 2).sum(1)[:, None] + (A ** 2).sum(1)[None, :] - 2 * A @ A.T
    np.fill_diagonal(D2, np.inf)
    d = np.sqrt(np.maximum(D2.min(axis=1), 0))
    med = float(np.median(d[np.isfinite(d)]))
    return med if med > 1e-6 else 1e-3


def nw_prever(h, S_treino, P_treino, S_aval):
    """Nadaraya-Watson com núcleo gaussiano: média das prevalências reais de validação, pesada
    pela proximidade das estimativas. Com S = sqrt(p̂), a distância euclidiana é √2 vezes a de
    Hellinger. A saída é uma média de vetores do simplex, então já está no simplex."""
    D2 = (S_aval ** 2).sum(1)[:, None] + (S_treino ** 2).sum(1)[None, :] - 2 * S_aval @ S_treino.T
    A = -np.maximum(D2, 0) / (2 * h * h)
    A -= A.max(axis=1, keepdims=True)
    W = np.exp(A)
    W /= W.sum(axis=1, keepdims=True)
    return W @ P_treino


# ----------------------------------------- gradient boosting por classe, crescente na própria classe
def hgb_prever(X_treino, P_treino, X_aval, so_propria, semente=0):
    """Para cada classe c, um regressor da prevalência real a partir das estimativas de todas as
    classes (ou só da própria, no controle), restrito a ser crescente na estimativa da própria
    classe, como a isotônica do QCal. A soma é normalizada no fim."""
    K = P_treino.shape[1]
    out = np.zeros((len(X_aval), K))
    for c in range(K):
        y = P_treino[:, c]
        if np.ptp(y) == 0:
            out[:, c] = y[0]
            continue
        cols = [c] if so_propria else list(range(K))
        cst = [1 if j == c else 0 for j in cols]
        m = HistGradientBoostingRegressor(max_iter=150, learning_rate=0.06, max_leaf_nodes=15,
                                          min_samples_leaf=20, monotonic_cst=cst, early_stopping=True,
                                          validation_fraction=0.15, n_iter_no_change=15,
                                          random_state=semente)
        m.fit(X_treino[:, cols], y)
        out[:, c] = m.predict(X_aval[:, cols])
    return renormalizar(out)
