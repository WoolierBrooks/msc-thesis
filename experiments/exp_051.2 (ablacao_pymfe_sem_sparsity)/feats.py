"""
Extratores de metafeatures da ablação — exp_051.2 = exp_051 SEM a medida
"sparsity" do pymfe.

Por que: sparsity = n/nº de valores únicos - 1 mede repetição de instâncias
no batch, não a distribuição dos scores. Como os batches APP são sorteados com
reposição, ela (i) codifica a prevalência na calibração (corr ~0,8 no cmc.2) e
(ii) muda de nível entre calibração (pool de treino, 70%) e teste (pool de
teste, 30%, mais repetições) — atalho que não transfere e derrubava RF/GBR.
Todo o resto é idêntico ao exp_051.

--- docstring original (exp_051) ---

Três variantes, todas calculadas sobre a MESMA entrada: a matriz de scores
(n_instâncias x C) que o classificador base produz para um batch. Nenhuma usa
rótulos — no teste eles não existem, e calibração e teste precisam da mesma
função de features.

  atual   as 4 features por classe do SMQ/NoSyn (média, variância, assimetria
          e curtose dos scores de cada classe) -> 4C valores.

  pymfe   grupo "statistical" do pymfe 0.4.4 com summary=None (sem resumir
          entre colunas), sobre a mesma matriz de scores.
          - As medidas de comprimento C (mean, sd, kurtosis, skewness, max,
            min, median, mad, iq_range, range, g_mean, h_mean, t_mean,
            var, sparsity, eigenvalues, ...) entram POR CLASSE, como as atuais.
          - cor e cov crescem com C^2 (em C=50 são 2450 valores para 1000
            batches de calibração); entram resumidos em média e desvio.
          - Medidas escalares (nr_norm, nr_outliers, nr_cor_attr, ...) entram
            como estão.
          O grupo "info-theory" (attr_ent, attr_conc) ficou DE FORA: exige
          discretização (transform_num=True), que custa ~1 s por batch (~36 min
          por tarefa só de features) contra ~0,02-0,05 s do "statistical".
          Os grupos model-based, landmarking e clustering são supervisionados
          (0 features sem y) e também ficam de fora.

  ambas   concatenação de atual + pymfe.

O LAYOUT (nomes e comprimentos) é fixado por C na primeira chamada, a partir de
uma matriz de referência, e reaproveitado: o pymfe pode omitir uma medida num
batch degenerado, e o vetor precisa ter sempre o mesmo tamanho e a mesma ordem.
Medida ausente vira zeros, como o nan_to_num que o SMQ já fazia.
"""
import warnings

import numpy as np
from scipy.stats import kurtosis, skew

warnings.filterwarnings("ignore")

VARIANTES = ("atual", "pymfe", "ambas")
PYMFE_GROUPS = ["statistical"]
PYMFE_EXCLUIR = {"sparsity"}       # exp_051.2
_LAYOUT = {}


def feats_atual(S, C):
    """As 4 features por classe do SMQ/NoSyn (mesma função do exp_050)."""
    S = np.asarray(S, dtype=float)
    feats = []
    for c in range(S.shape[1]):
        s = S[:, c]
        feats.extend([np.mean(s), np.var(s), skew(s), kurtosis(s)])
    total = 4 * C
    if len(feats) < total:
        feats.extend([0.0] * (total - len(feats)))
    return np.nan_to_num(np.array(feats[:total], dtype=float),
                         nan=0.0, posinf=0.0, neginf=0.0)


def _extract_raw(S):
    """{nome: vetor 1-D} do grupo statistical, sem resumo entre colunas."""
    from pymfe.mfe import MFE
    mfe = MFE(groups=PYMFE_GROUPS, summary=None, random_state=0)
    mfe.fit(np.asarray(S, dtype=float), transform_num=False, suppress_warnings=True)
    names, vals = mfe.extract(suppress_warnings=True)
    out = {}
    for a, b in zip(names, vals):
        out[a] = np.atleast_1d(np.asarray(b, dtype=float)).ravel()
    return out


def _layout(C):
    """Nomes e comprimentos esperados, fixados numa matriz de referência."""
    if C in _LAYOUT:
        return _LAYOUT[C]
    rng = np.random.default_rng(0)
    ref = _extract_raw(rng.dirichlet(np.ones(C), size=200))
    lay = []
    for name in sorted(ref):
        if name in PYMFE_EXCLUIR:
            continue
        n = ref[name].size
        if n == C:
            lay.append((name, C))        # por classe
        elif n <= 1:
            lay.append((name, 1))        # escalar
        else:
            lay.append((name, -2))       # O(C^2) (cor, cov): média e desvio
    _LAYOUT[C] = lay
    return lay


def feats_pymfe(S, C):
    lay = _layout(C)
    raw = _extract_raw(S)
    out = []
    for name, n in lay:
        v = raw.get(name)
        if v is None or v.size == 0:
            out.append(np.zeros(2 if n == -2 else n))
            continue
        v = np.nan_to_num(v, nan=0.0, posinf=0.0, neginf=0.0)
        if n == -2:
            out.append(np.array([v.mean(), v.std()]))
        elif v.size == n:
            out.append(v)
        elif v.size > n:
            out.append(v[:n])
        else:
            out.append(np.concatenate([v, np.zeros(n - v.size)]))
    return np.nan_to_num(np.concatenate(out), nan=0.0, posinf=0.0, neginf=0.0)


def extrair(S, C, variante):
    if variante == "atual":
        return feats_atual(S, C)
    if variante == "pymfe":
        return feats_pymfe(S, C)
    if variante == "ambas":
        return np.concatenate([feats_atual(S, C), feats_pymfe(S, C)])
    raise ValueError(variante)


def extrair_batches(scores, batches_idx, C, variante):
    """Matriz (n_batches x n_features) para uma lista de índices de batch."""
    return np.array([extrair(scores[i], C, variante) for i in batches_idx])


def dim(C, variante):
    if variante == "atual":
        return 4 * C
    n = sum(2 if k == -2 else k for _, k in _layout(C))
    return n if variante == "pymfe" else 4 * C + n
