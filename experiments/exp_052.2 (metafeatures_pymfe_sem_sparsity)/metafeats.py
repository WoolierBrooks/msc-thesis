"""
exp_052.2 = exp_052 com o pymfe SEM "sparsity". Binário: só completo_pymfe
(restrição feita em ablacao_binario.py); multiclasse: as 8 variantes.

Metafeatures candidatas do exp_052 — tudo calculado sobre a matriz de scores
(n_instâncias x C) de um batch, SEM rótulos (no teste eles não existem, e
calibração e teste precisam da mesma função).

Grupos
------
momentos  (G1, o que o SMQ/NoSyn usam hoje)
    média, variância, assimetria e curtose dos scores de cada classe. 4C.

quantis   (G2)
    11 quantis (0, .1, ..., 1) e histograma de 10 bins normalizado, por classe.
    21C. Por quê: DyS, HDy e KDEy quantificam fazendo *distribution matching*
    sobre a distribuição de scores — é essa a informação que decide a
    prevalência, e os 4 momentos só a resumem. Sob prior shift a distribuição
    de scores de uma classe desloca massa entre as caudas de um jeito que a
    média e a variância capturam mal.

decisao   (G3)
    fração de argmax por classe (= a estimativa do CC), média e dp do score
    máximo, da entropia e da margem (top1 - top2), e a fração de instâncias
    com score máximo acima de 0,5 / 0,75 / 0,9. C + 9. Por quê: a contagem de
    argmax é um quantificador inteiro (CC) entregue de graça como feature, e
    confiança/entropia medem o quanto o batch é difícil — é o sinal que
    distingue "prevalência mudou" de "o classificador está inseguro".

drift     (G4, RELATIVA)
    por classe, contra a distribuição de referência (os scores OOF do treino):
    estatística de Kolmogorov-Smirnov, distância de Wasserstein-1, diferença
    de médias e log da razão de desvios. 4C. Por quê: prior shift é
    literalmente um deslocamento da distribuição de scores em relação ao
    treino; medir esse deslocamento é mais direto do que descrever o batch
    isolado. Usa só o batch (sem rótulos) e os scores OOF que o SMQ já calcula.

pymfe     (G5)
    grupo "statistical" do pymfe, como no exp_051 (ver feats.py de lá).

Intrínsecas x relativas
-----------------------
O MoSS base é treinado em curvas sintéticas, que não têm "treino de
referência": o grupo drift não existe lá. Então cada variante tem duas partes:

    intrínsecas  (momentos, quantis, decisao, pymfe) — entram no MoSS base E
                 no calibrador;
    relativas    (drift) — entram SÓ no calibrador (smq_*) e no nosyn_*.

Uma variante sem parte intrínseca (só drift) não tem MoSS: nela só os nosyn_*
são gerados.
"""
import warnings

import numpy as np
from scipy.stats import kurtosis, skew

warnings.filterwarnings("ignore")

INTRINSECOS = ("momentos", "quantis", "decisao", "pymfe")
RELATIVOS = ("drift",)

# variante -> tupla de grupos (a ordem define a ordem do vetor)
VARIANTES = {
    "momentos":   ("momentos",),
    "quantis":    ("quantis",),
    "decisao":    ("decisao",),
    "drift":      ("drift",),
    "mom_qua":    ("momentos", "quantis"),
    "mom_qua_dec": ("momentos", "quantis", "decisao"),
    "completo":   ("momentos", "quantis", "decisao", "drift"),
    "completo_pymfe": ("momentos", "quantis", "decisao", "pymfe", "drift"),
}

QUANTIS = np.linspace(0.0, 1.0, 11)
N_BINS = 10
LIMIARES = (0.5, 0.75, 0.9)


def _fix(v):
    return np.nan_to_num(np.asarray(v, dtype=float).ravel(),
                         nan=0.0, posinf=0.0, neginf=0.0)


def g_momentos(S, C, ref=None):
    out = []
    for c in range(S.shape[1]):
        s = S[:, c]
        out.extend([np.mean(s), np.var(s), skew(s), kurtosis(s)])
    out.extend([0.0] * (4 * C - len(out)))
    return _fix(out[:4 * C])


def g_quantis(S, C, ref=None):
    out = []
    for c in range(C):
        s = S[:, c] if c < S.shape[1] else np.zeros(S.shape[0])
        out.extend(np.quantile(s, QUANTIS))
        h, _ = np.histogram(s, bins=N_BINS, range=(0.0, 1.0))
        out.extend(h / max(len(s), 1))
    return _fix(out)


def g_decisao(S, C, ref=None):
    n = S.shape[0]
    P = S if S.shape[1] == C else np.hstack([S, np.zeros((n, C - S.shape[1]))])
    arg = P.argmax(axis=1)
    frac = np.bincount(arg, minlength=C)[:C] / max(n, 1)
    mx = P.max(axis=1)
    srt = np.sort(P, axis=1)
    margem = srt[:, -1] - (srt[:, -2] if C >= 2 else 0.0)
    ent = -(np.where(P > 0, P * np.log(np.where(P > 0, P, 1.0)), 0.0)).sum(axis=1)
    out = list(frac) + [mx.mean(), mx.std(), ent.mean(), ent.std(),
                        np.mean(margem), np.std(margem)]
    out += [float((mx > t).mean()) for t in LIMIARES]
    return _fix(out)


def g_pymfe(S, C, ref=None):
    import feats_pymfe
    return feats_pymfe.feats_pymfe(S, C)


def g_drift(S, C, ref=None):
    """Deslocamento, por classe, contra os scores OOF do treino (ref)."""
    if ref is None:
        return np.zeros(4 * C)
    out = []
    for c in range(C):
        s = np.sort(S[:, c]) if c < S.shape[1] else np.zeros(S.shape[0])
        r = np.sort(ref[:, c]) if c < ref.shape[1] else np.zeros(ref.shape[0])
        if len(s) == 0 or len(r) == 0:
            out.extend([0.0, 0.0, 0.0, 0.0])
            continue
        # KS e Wasserstein-1 pelas ECDFs, numa grade comum
        grid = np.union1d(s, r)
        cs = np.searchsorted(s, grid, side="right") / len(s)
        cr = np.searchsorted(r, grid, side="right") / len(r)
        ks = float(np.max(np.abs(cs - cr)))
        w = float(np.sum(np.abs(cs[:-1] - cr[:-1]) * np.diff(grid))) if len(grid) > 1 else 0.0
        dmean = float(s.mean() - r.mean())
        dsd = float(np.log((s.std() + 1e-12) / (r.std() + 1e-12)))
        out.extend([ks, w, dmean, dsd])
    return _fix(out)


FUNCS = {"momentos": g_momentos, "quantis": g_quantis, "decisao": g_decisao,
         "pymfe": g_pymfe, "drift": g_drift}


def extrair_grupo(S, C, grupo, ref=None):
    return FUNCS[grupo](np.asarray(S, dtype=float), C, ref)


def matriz_grupo(scores, batches_idx, C, grupo, ref=None):
    """(n_batches x dim) de um grupo para uma lista de índices de batch."""
    return np.array([extrair_grupo(scores[i], C, grupo, ref) for i in batches_idx])


def montar(mats, variante, parte="todas"):
    """Concatena os grupos da variante a partir de {grupo: matriz}.
    parte='intrinsecas' deixa de fora os grupos relativos (para o MoSS)."""
    gs = [g for g in VARIANTES[variante]
          if parte == "todas" or g in INTRINSECOS]
    if not gs:
        return None
    return np.hstack([mats[g] for g in gs])


def assinatura_intrinseca(variante):
    """Chave de cache do MoSS: os grupos intrínsecos da variante."""
    gs = [g for g in VARIANTES[variante] if g in INTRINSECOS]
    return "+".join(gs) if gs else None
