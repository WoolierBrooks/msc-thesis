"""Calibração das predições de um quantificador multiclasse (QCal multiclasse) e normalizações.

QCal (Lorena, Maletzke e Zalewski, "On Binary Quantification Calibration"): pares (estimativa do
quantificador, prevalência real) vêm de batches UPP de validação; uma regressão isotônica crescente,
limitada a [0, 1], aprende a correção phi. No binário basta a classe positiva. No multiclasse há
uma regressão por classe, phi_c, e o vetor z = (phi_1(p_1), ..., phi_K(p_K)) não soma 1. A
normalização devolve z ao simplex, e é ela que se compara aqui (reunião de 30/11/2026):

  bruto       a estimativa do quantificador, sem calibração;
  iso_soma    normalização isolada: phi_c por classe e divisão pela soma (o que o SMQ ISO fazia);
  iso_proj    controle: phi_c por classe e projeção euclidiana no simplex (não linear, mas sem
              a matriz que liga as classes);
  firat       normalização combinada (Firat sobre as predições): X (K x K) estimada por mínimos
              quadrados nos pares de validação, p_hat ~ X p, e a predição é
              argmin ||p_hat - X pi||^2 no simplex. A coluna k de X é a estimativa média do
              quantificador quando o batch é todo da classe k; fora da diagonal fica o quanto ele
              confunde as classes ("a massa vai junto");
  iso_firat   as duas ideias juntas: phi_c por classe e depois a normalização combinada sobre z,
              com X_z estimada com z de validação cruzada entre as repetições de validação (para
              que X_z não seja ajustada nos mesmos pares da regressão isotônica).
"""
import numpy as np
from sklearn.isotonic import IsotonicRegression

from firat import ls_simplex, proj_simplex

VARIANTES = ("bruto", "iso_soma", "iso_proj", "firat", "iso_firat")


def _isotonicas(Ph, P):
    regs = []
    for c in range(P.shape[1]):
        r = IsotonicRegression(y_min=0.0, y_max=1.0, increasing=True, out_of_bounds="clip")
        regs.append(r.fit(Ph[:, c], P[:, c]))
    return regs


def _aplicar_iso(regs, Ph):
    return np.column_stack([r.predict(Ph[:, c]) for c, r in enumerate(regs)])


def _matriz(Ph, P):
    """X (K x K) com P X^T ~ Ph por mínimos quadrados. Classe que nunca aparece na validação
    recebe a coluna identidade (sem informação para corrigi-la)."""
    Xt = np.linalg.lstsq(P, Ph, rcond=None)[0]
    X = Xt.T
    for k in np.where(P.max(axis=0) <= 0)[0]:
        X[:, k] = 0.0
        X[k, k] = 1.0
    return X


def _soma(Z):
    s = Z.sum(axis=1, keepdims=True)
    K = Z.shape[1]
    return np.where(s > 0, Z / np.where(s > 0, s, 1), 1.0 / K)


class Calibrador:
    def __init__(self, Ph_val, P_val, grupo_val):
        """Ph_val, P_val: estimativas e prevalências reais dos batches de validação (n x K);
        grupo_val: repetição de validação de cada batch (0 a n_val - 1)."""
        self.iso = _isotonicas(Ph_val, P_val)
        self.X = _matriz(Ph_val, P_val)
        Z_cf = np.empty_like(Ph_val)
        for g in np.unique(grupo_val):
            m = grupo_val == g
            Z_cf[m] = _aplicar_iso(_isotonicas(Ph_val[~m], P_val[~m]), Ph_val[m])
        self.X_z = _matriz(Z_cf, P_val)

    def aplicar(self, Ph, variantes=VARIANTES):
        Z = _aplicar_iso(self.iso, Ph)
        out = {}
        for v in variantes:
            if v == "bruto":
                out[v] = Ph
            elif v == "iso_soma":
                out[v] = _soma(Z)
            elif v == "iso_proj":
                out[v] = np.array([proj_simplex(z) for z in Z])
            elif v == "firat":
                out[v] = np.array([ls_simplex(self.X, p) for p in Ph])
            elif v == "iso_firat":
                out[v] = np.array([ls_simplex(self.X_z, z) for z in Z])
            else:
                raise ValueError(v)
        return out
