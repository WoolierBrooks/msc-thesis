"""
Metafeatures do exp_053 — segunda rodada, partindo do que o exp_052 mostrou.

Tudo é calculado sobre a matriz de scores (n_instâncias x C) do batch, sem os
rótulos do batch. O que vem do TREINO (scores OOF e os rótulos de treino) é
permitido: já existe quando o SMQ calibra e quando ele prediz.

O que o exp_052 decidiu (binário, 30 datasets x 30 reps, LR e RF)
----------------------------------------------------------------
  momentos (4/classe, atual)  AE 0,0464 (LR) / 0,0416 (RF)   <- baseline
  mom_qua                     AE 0,0422 / 0,0372   -10%      <- o ganho real
  mom_qua_dec                 AE 0,0419 / 0,0373   -10%
  drift                       neutro ou pior        -> DESCARTADO
  pymfe (exp_051)             +13% a +32% pior      -> DESCARTADO

Grupos mantidos
---------------
momentos  média, variância, assimetria e curtose por classe.            4C
quantis   11 quantis + histograma de 10 bins por classe.               21C
decisao   fração de argmax (= CC), confiança, entropia, margem.         C+9

Grupos novos (a aposta desta rodada)
------------------------------------
quant     RELATIVO. As estimativas de prevalência dos quantificadores
          clássicos aplicadas ao próprio batch: PCC, ACC, PACC (com a matriz
          de confusão OOF do treino), EMQ/SLD, DyS-Hellinger e Median Sweep,
          todos one-vs-rest. ~6C+2.
          Por quê: é a aposta principal. Hoje o SMQ aprende a prever a
          prevalência a partir de uma DESCRIÇÃO do batch; aqui ele recebe
          também as RESPOSTAS dos quantificadores consagrados e aprende a
          corrigi-las e combiná-las — stacking em vez de descrição. O
          exp_052 já deu uma pista forte disso: "decisao" sozinho, que
          contém só o CC, foi o melhor grupo isolado em vários modelos. Os
          quantificadores corrigidos (ACC/PACC/EMQ/DyS) carregam muito mais
          sinal que o CC cru, e cada um erra de um jeito diferente, que é
          exatamente o que um regressor sabe explorar.

kde       Densidade (KDE gaussiana, bw=0,05) avaliada numa grade fixa de 20
          pontos em [0,1], por classe.                                  20C
          Por quê: é a versão suave do histograma, e o histograma foi o que
          mais ajudou. O KDEy ganha dos métodos de histograma justamente por
          trocar os bins por densidade contínua; com 500 instâncias por
          batch, 10 bins é uma estimativa grosseira da distribuição.

logit     Momentos e 5 quantis do log-odds log(p/(1-p)) por classe.      9C
          Por quê: scores se acumulam perto de 0 e 1, onde a escala de
          probabilidade comprime diferenças grandes. Em log-odds a cauda
          volta a ser visível, e é na cauda que o deslocamento de prior
          aparece primeiro.

Intrínsecas x relativas
-----------------------
O MoSS base é treinado em curvas sintéticas, que não têm treino de
referência: só os grupos INTRÍNSECOS entram nele. O grupo quant é relativo
(precisa da matriz de confusão OOF) e entra apenas no calibrador do SMQ e no
NoSyn.
"""
import warnings

import numpy as np
from scipy.stats import kurtosis, skew

warnings.filterwarnings("ignore")

INTRINSECOS = ("momentos", "quantis", "decisao", "kde", "logit", "boot",
               "mix", "shape")
RELATIVOS = ("quant", "quant2", "dist", "ecdf", "emq2", "emd", "rank")

_MQD = ("momentos", "quantis", "decisao")
_INTR = _MQD + ("kde", "logit", "boot", "mix", "shape")
_QUANTS = ("quant", "quant2", "emq2", "emd")
_REL = _QUANTS + ("dist", "ecdf", "rank")

VARIANTES = {
    # --- referências do exp_052 (sem drift) ---
    "momentos":      ("momentos",),
    "mom_qua":       ("momentos", "quantis"),
    "mom_qua_dec":   _MQD,
    "completo":      _INTR,                       # todos os intrínsecos
    # --- cada grupo novo isolado (mede a contribuição pura) ---
    "quant":         ("quant",),
    "quant2":        ("quant2",),
    "emq2":          ("emq2",),
    "emd":           ("emd",),
    "dist":          ("dist",),
    "ecdf":          ("ecdf",),
    "rank":          ("rank",),
    "kde":           ("kde",),
    "logit":         ("logit",),
    "mix":           ("mix",),
    "shape":         ("shape",),
    "boot":          ("boot",),
    # --- cada grupo somado ao melhor do exp_052 (mede o incremento) ---
    "mqd_quant":     _MQD + ("quant",),
    "mqd_quant2":    _MQD + ("quant2",),
    "mqd_emq2":      _MQD + ("emq2",),
    "mqd_emd":       _MQD + ("emd",),
    "mqd_dist":      _MQD + ("dist",),
    "mqd_ecdf":      _MQD + ("ecdf",),
    "mqd_rank":      _MQD + ("rank",),
    "mqd_kde":       _MQD + ("kde",),
    "mqd_logit":     _MQD + ("logit",),
    "mqd_mix":       _MQD + ("mix",),
    "mqd_shape":     _MQD + ("shape",),
    # --- combinações ---
    "quants":        _QUANTS,                      # só os quantificadores
    "quants_rank":   _QUANTS + ("rank", "ecdf"),
    "mqd_quants":    _MQD + _QUANTS,
    "mqd_quants_kde": _MQD + _QUANTS + ("kde",),
    "mqd_quants_shape": _MQD + _QUANTS + ("shape", "mix"),
    "intr_quants":   _INTR + _QUANTS,
    "rel":           _REL,                         # só os relativos
    "tudo":          _INTR + _REL,
    # --- o que cada grupo acrescenta ao melhor candidato (quant) ---
    "quant_kde":     ("quant", "kde"),
    "quant_logit":   ("quant", "logit"),
    "quant_mix":     ("quant", "mix"),
    "quant_shape":   ("quant", "shape"),
    "quant_ecdf":    ("quant", "ecdf"),
    "quant_dist":    ("quant", "dist"),
    "quant_boot":    ("quant", "boot"),
    "quant_qua":     ("quant", "quantis"),
    "emd_quant2":    ("emd", "quant2"),
    "sem_quant":     ("dist", "ecdf", "rank"),     # relativos que não são quantificadores
}

QUANTIS = np.linspace(0.0, 1.0, 11)
QUANTIS_LOGIT = np.linspace(0.1, 0.9, 5)
N_BINS = 10
LIMIARES = (0.5, 0.75, 0.9)
KDE_GRID = np.linspace(0.0, 1.0, 20)
KDE_BW = 0.05
DYS_GRID = np.linspace(0.0, 1.0, 51)
DYS_BINS = 10
MS_LIMIARES = np.linspace(0.05, 0.95, 19)
EMQ_ITERS = 30
EPS = 1e-12


def _fix(v):
    return np.nan_to_num(np.asarray(v, dtype=float).ravel(),
                         nan=0.0, posinf=0.0, neginf=0.0)


def _col(S, c):
    return S[:, c] if c < S.shape[1] else np.zeros(S.shape[0])


# ============================================================
# GRUPOS INTRÍNSECOS
# ============================================================

def g_momentos(S, C, ref=None, ref_y=None):
    out = []
    for c in range(S.shape[1]):
        s = S[:, c]
        out.extend([np.mean(s), np.var(s), skew(s), kurtosis(s)])
    out.extend([0.0] * (4 * C - len(out)))
    return _fix(out[:4 * C])


def g_quantis(S, C, ref=None, ref_y=None):
    out = []
    for c in range(C):
        s = _col(S, c)
        out.extend(np.quantile(s, QUANTIS))
        h, _ = np.histogram(s, bins=N_BINS, range=(0.0, 1.0))
        out.extend(h / max(len(s), 1))
    return _fix(out)


def g_decisao(S, C, ref=None, ref_y=None):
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


def g_kde(S, C, ref=None, ref_y=None):
    """Densidade gaussiana em grade fixa, por classe (versão suave do histograma)."""
    out = []
    inv = 1.0 / (KDE_BW * np.sqrt(2 * np.pi))
    for c in range(C):
        s = _col(S, c)
        if len(s) == 0:
            out.extend(np.zeros(len(KDE_GRID)))
            continue
        d = (KDE_GRID[:, None] - s[None, :]) / KDE_BW
        dens = inv * np.exp(-0.5 * d * d).mean(axis=1)
        out.extend(dens)
    return _fix(out)


def g_logit(S, C, ref=None, ref_y=None):
    out = []
    for c in range(C):
        s = np.clip(_col(S, c), 1e-6, 1 - 1e-6)
        z = np.log(s / (1 - s))
        out.extend([z.mean(), z.std(), skew(z), kurtosis(z)])
        out.extend(np.quantile(z, QUANTIS_LOGIT))
    return _fix(out)


# ============================================================
# GRUPO RELATIVO: estimativas dos quantificadores clássicos
# ============================================================

def _ovr_rates(ref, ref_y, c, limiar=0.5):
    """tpr e fpr da classe c (one-vs-rest) nos scores OOF do treino."""
    pos = ref_y == c
    s = ref[:, c] if c < ref.shape[1] else np.zeros(len(ref_y))
    if pos.sum() == 0 or (~pos).sum() == 0:
        return 1.0, 0.0
    return float((s[pos] > limiar).mean()), float((s[~pos] > limiar).mean())


def _ajusta(p_hat, tpr, fpr):
    den = tpr - fpr
    return p_hat if abs(den) < 1e-3 else float(np.clip((p_hat - fpr) / den, 0.0, 1.0))


def _hist(v, bins=DYS_BINS):
    h, _ = np.histogram(v, bins=bins, range=(0.0, 1.0))
    return h / max(h.sum(), 1)


def _hellinger(a, b):
    return float(np.sqrt(np.maximum(0.0, 1.0 - np.sum(np.sqrt(a * b)))))


def g_quant(S, C, ref=None, ref_y=None):
    """PCC, CC, ACC, PACC, EMQ, DyS e Median Sweep aplicados ao batch."""
    n = S.shape[0]
    if ref is None or ref_y is None:
        return np.zeros(6 * C + 2)
    P = S if S.shape[1] == C else np.hstack([S, np.zeros((n, C - S.shape[1]))])
    ref_y = np.asarray(ref_y)
    arg = P.argmax(axis=1)
    cc = np.bincount(arg, minlength=C)[:C] / max(n, 1)
    pcc = P.mean(axis=0)

    acc, pacc, dys, ms = [], [], [], []
    for c in range(C):
        tpr, fpr = _ovr_rates(ref, ref_y, c)
        acc.append(_ajusta(float(cc[c]), tpr, fpr))
        # PACC: taxas "soft" (média dos scores nos positivos e negativos do treino)
        pos = ref_y == c
        sref = ref[:, c] if c < ref.shape[1] else np.zeros(len(ref_y))
        stpr = float(sref[pos].mean()) if pos.sum() else 1.0
        sfpr = float(sref[~pos].mean()) if (~pos).sum() else 0.0
        pacc.append(_ajusta(float(pcc[c]), stpr, sfpr))
        # DyS one-vs-rest: casa o histograma do batch com a mistura do treino
        sb = _col(P, c)
        hb = _hist(sb)
        hp = _hist(sref[pos]) if pos.sum() else np.zeros(DYS_BINS)
        hn = _hist(sref[~pos]) if (~pos).sum() else np.zeros(DYS_BINS)
        dist = [_hellinger(hb, a * hp + (1 - a) * hn) for a in DYS_GRID]
        dys.append(float(DYS_GRID[int(np.argmin(dist))]))
        # Median Sweep: mediana das correções ACC numa varredura de limiares
        est = []
        for t in MS_LIMIARES:
            tp, fp = _ovr_rates(ref, ref_y, c, t)
            if abs(tp - fp) >= 0.05:
                est.append(_ajusta(float((sb > t).mean()), tp, fp))
        ms.append(float(np.median(est)) if est else float(cc[c]))

    # EMQ / SLD: EM a partir dos priores do treino
    priors = np.array([(ref_y == c).mean() for c in range(C)])
    priors = np.where(priors > 0, priors, EPS)
    p_s = priors.copy()
    Pc = np.clip(P, EPS, 1.0)
    for _ in range(EMQ_ITERS):
        w = Pc * (p_s / priors)[None, :]
        w = w / np.clip(w.sum(axis=1, keepdims=True), EPS, None)
        novo = w.mean(axis=0)
        if np.abs(novo - p_s).max() < 1e-6:
            p_s = novo
            break
        p_s = novo

    out = list(pcc) + list(acc) + list(pacc) + list(dys) + list(ms) + list(p_s)
    # discordância entre os quantificadores: quanto divergem entre si
    M = np.vstack([pcc, acc, pacc, dys, ms, p_s])
    out += [float(M.std(axis=0).mean()), float(M.max(axis=0).mean() - M.min(axis=0).mean())]
    return _fix(out)


def g_quant2(S, C, ref=None, ref_y=None):
    """Quantificadores de limiar (Forman) e distribution matching em várias
    resoluções, one-vs-rest: T50, MAX, X, MS2, HDy com 4, 8, 16 e 32 bins,
    DyS-Topsøe, e o PERFIL da distância do DyS em 11 valores de alfa.
    O perfil dá ao regressor a forma da função objetivo, não só o mínimo:
    um vale raso indica estimativa pouco confiável."""
    if ref is None or ref_y is None:
        return np.zeros(20 * C)
    n = S.shape[0]
    P = S if S.shape[1] == C else np.hstack([S, np.zeros((n, C - S.shape[1]))])
    ref_y = np.asarray(ref_y)
    out = []
    for c in range(C):
        sb = _col(P, c)
        pos = ref_y == c
        sref = ref[:, c] if c < ref.shape[1] else np.zeros(len(ref_y))
        sp, sn = sref[pos], sref[~pos]
        # varredura de limiares
        tpr = np.array([(sp > t).mean() if len(sp) else 1.0 for t in MS_LIMIARES])
        fpr = np.array([(sn > t).mean() if len(sn) else 0.0 for t in MS_LIMIARES])
        obs = np.array([(sb > t).mean() for t in MS_LIMIARES])
        est = np.array([_ajusta(o, a, b) for o, a, b in zip(obs, tpr, fpr)])
        i50 = int(np.argmin(np.abs(tpr - 0.5)))              # T50
        imax = int(np.argmax(tpr - fpr))                     # MAX
        ix = int(np.argmin(np.abs(fpr - (1 - tpr))))         # X
        sel = np.abs(tpr - fpr) > 0.25                       # MS2
        out += [est[i50], est[imax], est[ix],
                float(np.median(est[sel])) if sel.any() else float(np.median(est))]
        # HDy em várias resoluções
        for nb in (4, 8, 16, 32):
            hb, hp, hn = _hist(sb, nb), _hist(sp, nb), _hist(sn, nb)
            d = [_hellinger(hb, a * hp + (1 - a) * hn) for a in DYS_GRID]
            out.append(float(DYS_GRID[int(np.argmin(d))]))
        # DyS com Topsøe + perfil da distância
        hb, hp, hn = _hist(sb), _hist(sp), _hist(sn)
        dt = []
        for a in DYS_GRID:
            m = a * hp + (1 - a) * hn
            dt.append(float(np.sum(np.where((hb > 0) & (m > 0),
                                            hb * np.log(2 * hb / (hb + m + EPS) + EPS)
                                            + m * np.log(2 * m / (hb + m + EPS) + EPS), 0.0))))
        dt = np.array(dt)
        out.append(float(DYS_GRID[int(np.argmin(dt))]))
        idx = np.linspace(0, len(DYS_GRID) - 1, 11).astype(int)
        out.extend(dt[idx])
    return _fix(out)


def g_dist(S, C, ref=None, ref_y=None):
    """Distâncias entre o histograma do batch e os histogramas de referência
    das classes positiva e negativa do treino (Hellinger, Topsøe, variação
    total e KS). Diferente do grupo drift do exp_052, que comparava com a
    mistura global: aqui a comparação é com cada classe separadamente, que é
    o que muda quando a prevalência muda."""
    if ref is None or ref_y is None:
        return np.zeros(8 * C)
    n = S.shape[0]
    P = S if S.shape[1] == C else np.hstack([S, np.zeros((n, C - S.shape[1]))])
    ref_y = np.asarray(ref_y)
    out = []
    for c in range(C):
        sb = _col(P, c)
        pos = ref_y == c
        sref = ref[:, c] if c < ref.shape[1] else np.zeros(len(ref_y))
        for s_alvo in (sref[pos], sref[~pos]):
            if len(s_alvo) == 0 or len(sb) == 0:
                out.extend([0.0, 0.0, 0.0, 0.0])
                continue
            hb, ha = _hist(sb), _hist(s_alvo)
            m = 0.5 * (hb + ha)
            tops = float(np.sum(np.where((hb > 0) & (ha > 0),
                                         hb * np.log(hb / (m + EPS) + EPS)
                                         + ha * np.log(ha / (m + EPS) + EPS), 0.0)))
            a_s, b_s = np.sort(sb), np.sort(s_alvo)
            grid = np.union1d(a_s, b_s)
            ks = float(np.max(np.abs(np.searchsorted(a_s, grid, "right") / len(a_s)
                                     - np.searchsorted(b_s, grid, "right") / len(b_s))))
            out.extend([_hellinger(hb, ha), tops, float(0.5 * np.abs(hb - ha).sum()), ks])
    return _fix(out)


def g_ecdf(S, C, ref=None, ref_y=None):
    """Posição dos scores do batch dentro da distribuição de scores do treino
    (ECDF do treino aplicada ao batch): média, desvio e 5 quantis por classe.
    É invariante a qualquer transformação monótona dos scores, ou seja,
    imune a diferenças de calibração entre classificadores."""
    if ref is None:
        return np.zeros(7 * C)
    out = []
    for c in range(C):
        sb = _col(S, c)
        r = np.sort(ref[:, c]) if c < ref.shape[1] else np.zeros(ref.shape[0])
        if len(r) == 0 or len(sb) == 0:
            out.extend(np.zeros(7))
            continue
        u = np.searchsorted(r, sb, side="right") / len(r)
        out.extend([u.mean(), u.std()])
        out.extend(np.quantile(u, QUANTIS_LOGIT))
    return _fix(out)


def g_boot(S, C, ref=None, ref_y=None, n_boot=10, seed=0):
    """Incerteza do próprio batch: desvio das estimativas de CC e PCC em
    reamostragens bootstrap. Diz ao regressor o quanto confiar no batch —
    batches pequenos ou ambíguos merecem mais encolhimento para o prior."""
    n = S.shape[0]
    if n == 0:
        return np.zeros(2 * C + 2)
    P = S if S.shape[1] == C else np.hstack([S, np.zeros((n, C - S.shape[1]))])
    rng = np.random.default_rng(seed)
    arg = P.argmax(axis=1)
    ccs, pccs = [], []
    for _ in range(n_boot):
        i = rng.integers(0, n, n)
        ccs.append(np.bincount(arg[i], minlength=C)[:C] / n)
        pccs.append(P[i].mean(axis=0))
    ccs, pccs = np.array(ccs), np.array(pccs)
    out = list(ccs.std(axis=0)) + list(pccs.std(axis=0))
    out += [float(ccs.std(axis=0).mean()), float(pccs.std(axis=0).mean())]
    return _fix(out)


def g_emq2(S, C, ref=None, ref_y=None):
    """Trajetória do EMQ/SLD: a prevalência estimada nas 10 primeiras
    iterações, o passo final, o número de iterações até convergir e o
    deslocamento total em relação ao prior. Uma trajetória que anda muito ou
    não estabiliza é sinal de que o EMQ está extrapolando — informação que a
    estimativa final sozinha esconde."""
    if ref is None or ref_y is None:
        return np.zeros(11 * C + 3)
    n = S.shape[0]
    P = np.clip(S if S.shape[1] == C else np.hstack([S, np.zeros((n, C - S.shape[1]))]),
                EPS, 1.0)
    ref_y = np.asarray(ref_y)
    priors = np.array([(ref_y == c).mean() for c in range(C)])
    priors = np.where(priors > 0, priors, EPS)
    p_s = priors.copy()
    traj, n_it, passo = [], EMQ_ITERS, 0.0
    for it in range(EMQ_ITERS):
        w = P * (p_s / priors)[None, :]
        w = w / np.clip(w.sum(axis=1, keepdims=True), EPS, None)
        novo = w.mean(axis=0)
        passo = float(np.abs(novo - p_s).max())
        p_s = novo
        if it < 10:
            traj.append(p_s.copy())
        if passo < 1e-6:
            n_it = it + 1
            break
    while len(traj) < 10:
        traj.append(p_s.copy())
    out = list(np.concatenate(traj)) + list(p_s)
    out += [passo, n_it / EMQ_ITERS, float(np.abs(p_s - priors).mean())]
    return _fix(out)


def g_emd(S, C, ref=None, ref_y=None):
    """DyS sem bins: casa a ECDF do batch com a mistura das ECDFs das classes
    do treino, minimizando a distância de Wasserstein-1 numa grade de alfa.
    Sem bins não há a arbitrariedade do número de bins, que é a principal
    fragilidade do HDy/DyS."""
    if ref is None or ref_y is None:
        return np.zeros(13 * C)
    n = S.shape[0]
    P = S if S.shape[1] == C else np.hstack([S, np.zeros((n, C - S.shape[1]))])
    ref_y = np.asarray(ref_y)
    grid = np.linspace(0.0, 1.0, 101)
    out = []
    for c in range(C):
        sb = _col(P, c)
        pos = ref_y == c
        sref = ref[:, c] if c < ref.shape[1] else np.zeros(len(ref_y))
        sp, sn = np.sort(sref[pos]), np.sort(sref[~pos])
        if len(sb) == 0 or len(sp) == 0 or len(sn) == 0:
            out.extend(np.zeros(13))
            continue
        fb = np.searchsorted(np.sort(sb), grid, "right") / len(sb)
        fp = np.searchsorted(sp, grid, "right") / len(sp)
        fn = np.searchsorted(sn, grid, "right") / len(sn)
        d = np.array([np.abs(fb - (a * fp + (1 - a) * fn)).mean() for a in DYS_GRID])
        i = int(np.argmin(d))
        out.append(float(DYS_GRID[i]))
        out.append(float(d[i]))
        idx = np.linspace(0, len(DYS_GRID) - 1, 11).astype(int)
        out.extend(d[idx])
    return _fix(out)


def g_mix(S, C, ref=None, ref_y=None):
    """Mistura de duas gaussianas ajustada por EM sobre os log-odds de cada
    classe: peso, médias e desvios das componentes. O peso da componente
    superior é, por si só, uma estimativa de prevalência que não depende de
    limiar nem de bins."""
    out = []
    for c in range(C):
        s = np.clip(_col(S, c), 1e-6, 1 - 1e-6)
        z = np.log(s / (1 - s))
        if len(z) < 4 or z.std() < 1e-9:
            out.extend([0.5, 0.0, 0.0, 0.0, 0.0])
            continue
        mu = np.array([np.quantile(z, 0.25), np.quantile(z, 0.75)])
        sd = np.array([max(z.std(), 1e-3)] * 2)
        w = np.array([0.5, 0.5])
        for _ in range(15):
            d = np.stack([w[k] * np.exp(-0.5 * ((z - mu[k]) / sd[k]) ** 2) / sd[k]
                          for k in range(2)])
            d = d / np.clip(d.sum(axis=0, keepdims=True), EPS, None)
            nk = np.clip(d.sum(axis=1), EPS, None)
            w = nk / len(z)
            mu = (d * z[None, :]).sum(axis=1) / nk
            sd = np.sqrt(np.clip((d * (z[None, :] - mu[:, None]) ** 2).sum(axis=1) / nk,
                                 1e-6, None))
        hi = int(np.argmax(mu))
        out.extend([float(w[hi]), float(mu[0]), float(mu[1]), float(sd[0]), float(sd[1])])
    return _fix(out)


def g_shape(S, C, ref=None, ref_y=None):
    """Forma da distribuição de scores: inclinação do histograma (diferenças
    entre bins), bimodalidade de Sarle, massa nas duas pontas e número de
    picos locais. Sob prior shift a distribuição troca massa entre os modos,
    e é isso que estas medidas capturam diretamente."""
    out = []
    for c in range(C):
        s = _col(S, c)
        if len(s) == 0:
            out.extend(np.zeros(N_BINS + 5))
            continue
        h, _ = np.histogram(s, bins=N_BINS, range=(0.0, 1.0))
        h = h / max(h.sum(), 1)
        out.extend(np.diff(h))                      # inclinação (N_BINS-1)
        g1, k = skew(s), kurtosis(s, fisher=False)
        out.append(float((g1 ** 2 + 1) / max(k, 1e-6)))   # bimodalidade de Sarle
        out.append(float(h[0]))
        out.append(float(h[-1]))
        out.append(float(h[1:-1].sum()))
        picos = int(np.sum((h[1:-1] > h[:-2]) & (h[1:-1] > h[2:])))
        out.append(float(picos))
    return _fix(out)


def g_rank(S, C, ref=None, ref_y=None):
    """Probabilidade de superioridade (Mann-Whitney) dos scores do batch
    contra os scores das classes positiva e negativa do treino, e contra o
    treino inteiro. É puro ranking: não muda se o classificador for
    recalibrado, só se a composição do batch mudar."""
    if ref is None or ref_y is None:
        return np.zeros(3 * C)
    n = S.shape[0]
    P = S if S.shape[1] == C else np.hstack([S, np.zeros((n, C - S.shape[1]))])
    ref_y = np.asarray(ref_y)
    out = []
    for c in range(C):
        sb = np.sort(_col(P, c))
        sref = ref[:, c] if c < ref.shape[1] else np.zeros(len(ref_y))
        for alvo in (sref[ref_y == c], sref[ref_y != c], sref):
            if len(sb) == 0 or len(alvo) == 0:
                out.append(0.5)
                continue
            r = np.searchsorted(sb, np.sort(alvo), "left") / len(sb)
            out.append(float(1.0 - r.mean()))
    return _fix(out)


FUNCS = {"momentos": g_momentos, "quantis": g_quantis, "decisao": g_decisao,
         "kde": g_kde, "logit": g_logit, "boot": g_boot, "mix": g_mix,
         "shape": g_shape,
         "quant": g_quant, "quant2": g_quant2, "dist": g_dist, "ecdf": g_ecdf,
         "emq2": g_emq2, "emd": g_emd, "rank": g_rank}


def extrair_grupo(S, C, grupo, ref=None, ref_y=None):
    return FUNCS[grupo](np.asarray(S, dtype=float), C, ref, ref_y)


def matriz_grupo(scores, batches_idx, C, grupo, ref=None, ref_y=None):
    return np.array([extrair_grupo(scores[i], C, grupo, ref, ref_y) for i in batches_idx])


def montar(mats, variante, parte="todas"):
    gs = [g for g in VARIANTES[variante] if parte == "todas" or g in INTRINSECOS]
    if not gs:
        return None
    return np.hstack([mats[g] for g in gs])


def assinatura_intrinseca(variante):
    gs = [g for g in VARIANTES[variante] if g in INTRINSECOS]
    return "+".join(gs) if gs else None
