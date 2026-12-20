"""Calibração linear direta com restrição do simplex: p_real ≈ M·p̂, cada coluna de M no simplex.

O exp_060 ajustou p_real ≈ A·p̂ + b sem restrição e renormalizou no final, como o orientador pediu
"inicialmente" (mensagem de 17/12/2026). Esta é a versão com a restrição. Como p̂ está no simplex,
A·p̂ + b = (A + b·1ᵀ)·p̂ = M·p̂: o modelo com intercepto é o mesmo que M·p̂ com M livre. Exigir
que a saída esteja no simplex para todo p̂ do simplex equivale a exigir cada coluna de M no
simplex, porque a coluna k é a saída quando p̂ = e_k e as demais saídas são misturas convexas das
colunas. M é uma matriz de transição: a coluna k diz como se distribuem as classes reais quando o
quantificador estima tudo na classe k. A saída já sai no simplex, sem renormalização.

Ajuste: min ||P − P̂·Mᵀ||²_F com cada coluna de M no simplex (mínimos quadrados, como o
orientador indicou para a matriz), por gradiente projetado acelerado (FISTA) com reinício
adaptativo, a partir da identidade (a calibração que não muda nada). Uma classe que nunca é
estimada não recebe gradiente e mantém a coluna da identidade. Conferido contra o SLSQP do scipy em
testes_unitarios.py.
"""
import numpy as np


def proj_simplex_colunas(V):
    """Projeção euclidiana de cada coluna de V no simplex (Duchi et al., 2008, por coluna)."""
    K, m = V.shape
    U = -np.sort(-V, axis=0)
    css = np.cumsum(U, axis=0) - 1.0
    ind = np.arange(1, K + 1)[:, None]
    cond = U - css / ind > 0
    rho = K - 1 - np.argmax(cond[::-1], axis=0)        # último índice em que cond vale
    theta = css[rho, np.arange(m)] / (rho + 1)
    return np.maximum(V - theta, 0.0)


def objetivo(M, Ph, P):
    return float(((P - Ph @ M.T) ** 2).sum())


def ajustar(Ph, P, max_iter=50000, tol=1e-9):
    """M (K × K) com colunas no simplex que minimiza ||P − Ph·Mᵀ||²_F.

    Ph, P: estimativas e prevalências reais dos batches de validação (n × K).

    Parada pelo gap de Frank-Wolfe, que limita a distância ao ótimo: com G o gradiente em M,
    gap = Σ_k (Σ_j G_jk·M_jk − min_j G_jk) ≥ f(M) − f(ótimo). Para quando gap ≤ tol·f(M), isto é,
    quando o objetivo está garantidamente a menos de uma fração tol do mínimo. Quando a matriz
    S = Phᵀ·Ph é mal condicionada (classes raramente estimadas), o mínimo não é único e M pode
    continuar mudando nessas direções sem mudar o objetivo; por isso o critério é o gap, e não a
    variação de M. Devolve M e um dicionário com o número de iterações e o gap relativo final."""
    K = P.shape[1]
    S = Ph.T @ Ph                       # o gradiente só depende de S e C: 2(M·S − C)
    C = P.T @ Ph
    const = float((P ** 2).sum())
    L = 2.0 * float(np.linalg.eigvalsh(S)[-1])
    M = np.eye(K)
    if not np.isfinite(L) or L <= 0:
        return M, dict(iteracoes=0, gap_rel=0.0, convergiu=True)

    def f(M):                           # objetivo sem a constante ||P||², pelas mesmas S e C
        return float(np.sum((M @ S) * M) - 2.0 * np.sum(M * C))

    def gap_rel(M):
        G = 2.0 * (M @ S - C)
        gap = float((G * M).sum() - G.min(axis=0).sum())
        return gap / max(const + f(M), 1e-12)

    Y, t, f_ant, g = M.copy(), 1.0, f(M), np.inf
    for it in range(1, max_iter + 1):
        M_novo = proj_simplex_colunas(Y - (2.0 * (Y @ S - C)) / L)
        f_novo = f(M_novo)
        if f_novo > f_ant:              # reinício adaptativo: volta ao passo de gradiente simples
            Y, t = M.copy(), 1.0
            M_novo = proj_simplex_colunas(M - (2.0 * (M @ S - C)) / L)
            f_novo = f(M_novo)
        t_novo = (1.0 + np.sqrt(1.0 + 4.0 * t * t)) / 2.0
        Y = M_novo + ((t - 1.0) / t_novo) * (M_novo - M)
        M, t, f_ant = M_novo, t_novo, f_novo
        if it % 10 == 0:
            g = gap_rel(M)
            if g <= tol:
                return M, dict(iteracoes=it, gap_rel=g, convergiu=True)
    g = gap_rel(M)
    return M, dict(iteracoes=max_iter, gap_rel=g, convergiu=g <= tol)


def aplicar(M, Ph):
    """Saída M·p̂ para cada linha de Ph. Com p̂ no simplex, a saída já está no simplex; a divisão
    pela soma só remove o arredondamento das estimativas gravadas em float32."""
    Z = np.clip(Ph @ M.T, 0.0, None)
    s = Z.sum(axis=1, keepdims=True)
    return np.where(s > 0, Z / np.where(s > 0, s, 1), 1.0 / Z.shape[1])
