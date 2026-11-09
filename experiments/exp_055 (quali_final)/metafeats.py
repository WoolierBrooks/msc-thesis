"""
Metafeatures do exp_054 — terceira rodada, focada no que o exp_053 revelou.

Tudo é calculado sobre a matriz de scores (n_instâncias x C) do batch, sem os
rótulos do batch. O que vem do TREINO (scores out-of-fold e os rótulos de
treino) é permitido: já existe quando o SMQ calibra e quando ele prediz.

O que os experimentos anteriores decidiram (binário, LR e RF)
-------------------------------------------------------------
  exp_051  pymfe                   +13% a +32% PIOR   -> descartado
  exp_052  momentos (4/classe)     AE 0,0461 / 0,0409 -> baseline
           mom_qua                 -10%
           mom_qua_dec             -10%
           drift                   neutro ou pior     -> descartado
  exp_053  emq2 (trajetória EMQ)   melhor grupo isolado (1º nos dois clf)
           mqd_emq2                AE 0,0394 / 0,0341  -15% a -17%  <- a bater
           quant                   8º                 (bom, não ótimo)
           juntar tudo             PIOR que o baseline

A leitura: o ganho veio de expor o CAMINHO do EMQ até a estimativa, não a
estimativa em si. O exp_054 ataca essa direção por seis ângulos novos, e
mantém as referências do exp_052/053 para o resultado ser diretamente
comparável (mesmos datasets, mesmos batches, mesmo classificador base).

Grupos
------
REFERÊNCIAS (iguais ao exp_052/053, para comparar)
  momentos  média, variância, assimetria e curtose por classe          4C
  quantis   11 quantis + histograma de 10 bins por classe             21C
  decisao   fração de argmax (= CC), confiança, entropia, margem       C+9

A FAMÍLIA EMQ (do mais simples ao mais informativo)
  emq1      só a estimativa final do EMQ e o deslocamento vs. prior   C+2
            É o CONTROLE: mostra quanto a trajetória acrescenta sobre
            a resposta pronta.
  emq2      a trajetória: prevalência nas 10 primeiras iterações,     11C+3
            passo final, nº de iterações, deslocamento total
            (o vencedor do exp_053)
  emq3      EMQ com 4 inicializações (uniforme, CC, PCC, prior) +     5C+6
            dispersão entre os pontos finais
            Mede a bacia de atração: quatro partidas que convergem
            para o mesmo ponto indicam MLE bem identificado.

OS NOVOS
  lik       a CURVA de log-verossimilhança do batch sob uma grade de  24C
            21 prevalências hipotéticas, mais a curvatura no ótimo
            (informação de Fisher) e a razão de verossimilhança
            contra o prior do treino.
            A aposta principal: o EMQ é só um otimizador desta curva;
            a curva inteira é a estatística suficiente. Curvatura alta
            = prevalência bem identificada; curva chata = o batch não
            a identifica, e o regressor deve encolher para o prior.
  sens      sensibilidade: quanto a estimativa muda ao perturbar o    7C+3
            prior de treino (±10%, ±20%) e ao usar metade do batch.
  strat     ACC aplicado dentro de 5 faixas de score, com as          7C
            estimativas locais e sua dispersão. Discordância entre
            faixas denuncia violação do prior shift puro.
  mmd       MMD (kernel gaussiano, 2 larguras) e energy distance      6C
            entre o batch e cada classe de referência. Distribution
            matching sem bins e sem ordenação.
  pair      diferenças par-a-par entre as 7 estimativas clássicas    21C+2
            (CC, PCC, ACC, PACC, EMQ, DyS, MS). Árvores não constroem
            diferenças sozinhas; entregá-las prontas costuma ajudar.

Intrínsecas x relativas
-----------------------
O MoSS base é treinado em curvas sintéticas, que não têm treino de
referência: só os grupos INTRÍNSECOS entram nele. Todos os grupos novos são
relativos (precisam dos scores OOF e dos rótulos de treino), então aparecem
só no calibrador do SMQ e no NoSyn. Uma variante sem parte intrínseca gera
apenas os modelos nosyn_*; é por isso que "emq2" sozinho, no exp_053, só tem
nosyn_* — e ainda assim ficou em primeiro.
"""
import warnings

import numpy as np
from scipy.stats import kurtosis, skew

warnings.filterwarnings("ignore")

INTRINSECOS = ("momentos", "quantis", "decisao")
RELATIVOS = ("emq1", "emq2", "emq3", "lik", "sens", "strat", "mmd", "pair")

_MQD = ("momentos", "quantis", "decisao")
_EMQS = ("emq1", "emq2", "emq3")
_NOVOS = ("lik", "sens", "strat", "mmd", "pair")

VARIANTES = {
    # ---- referências do exp_052/053 (para o resultado ser comparável) ----
    "momentos":        ("momentos",),
    "mom_qua":         ("momentos", "quantis"),
    "mom_qua_dec":     _MQD,
    "emq2":            ("emq2",),                 # melhor grupo isolado do 053
    "mqd_emq2":        _MQD + ("emq2",),          # melhor conjunto do 053
    # ---- família EMQ: cada degrau isolado ----
    "emq1":            ("emq1",),
    "emq3":            ("emq3",),
    "emqs":            _EMQS,
    # ---- grupos novos isolados ----
    "lik":             ("lik",),
    "sens":            ("sens",),
    "strat":           ("strat",),
    "mmd":             ("mmd",),
    "pair":            ("pair",),
    # ---- cada novo somado ao melhor conjunto do exp_052 ----
    "mqd_emq1":        _MQD + ("emq1",),
    "mqd_emq3":        _MQD + ("emq3",),
    "mqd_lik":         _MQD + ("lik",),
    "mqd_sens":        _MQD + ("sens",),
    "mqd_strat":       _MQD + ("strat",),
    "mqd_mmd":         _MQD + ("mmd",),
    "mqd_pair":        _MQD + ("pair",),
    # ---- combinações sobre o campeão do exp_053 ----
    "mqd_emqs":        _MQD + _EMQS,
    "lik_emq2":        ("lik", "emq2"),
    "mqd_lik_emq2":    _MQD + ("lik", "emq2"),
    "mqd_lik_sens":    _MQD + ("lik", "sens"),
    "mqd_emq2_strat":  _MQD + ("emq2", "strat"),
    "mqd_emq2_mmd":    _MQD + ("emq2", "mmd"),
    # ---- tudo (controle: no exp_053 juntar tudo PIOROU) ----
    "novos":           _NOVOS,
    "todos_novos":     _EMQS + _NOVOS,
    "mqd_todos_novos": _MQD + _EMQS + _NOVOS,
}

QUANTIS = np.linspace(0.0, 1.0, 11)
N_BINS = 10
LIMIARES = (0.5, 0.75, 0.9)
DYS_GRID = np.linspace(0.0, 1.0, 51)
DYS_BINS = 10
MS_LIMIARES = np.linspace(0.05, 0.95, 19)
EMQ_ITERS = 30
LIK_GRID = np.linspace(0.0, 1.0, 21)
STRAT_FAIXAS = np.linspace(0.0, 1.0, 6)
MMD_BWS = (0.05, 0.15)
MMD_MAX = 300          # subamostra das referências: MMD exato é O(n²)
SENS_DELTAS = (-0.2, -0.1, 0.1, 0.2)
EPS = 1e-12


def _fix(v):
    return np.nan_to_num(np.asarray(v, dtype=float).ravel(),
                         nan=0.0, posinf=0.0, neginf=0.0)


def _col(S, c):
    return S[:, c] if c < S.shape[1] else np.zeros(S.shape[0])


def _pad(S, C):
    n = S.shape[0]
    return S if S.shape[1] == C else np.hstack([S, np.zeros((n, C - S.shape[1]))])


# ============================================================
# GRUPOS INTRÍNSECOS (idênticos ao exp_052/053)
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
    P = _pad(S, C)
    n = P.shape[0]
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


# ============================================================
# NÚCLEO COMPARTILHADO: EMQ e as estimativas clássicas
# ============================================================

def _priors(ref_y, C):
    p = np.array([(ref_y == c).mean() for c in range(C)])
    return np.where(p > 0, p, EPS)


def _emq(P, priors, iters=EMQ_ITERS, p0=None, guardar=0):
    """EM de Saerens-Latinne-Decaestecker. Devolve (estimativa, trajetória,
    passo final, nº de iterações)."""
    Pc = np.clip(P, EPS, 1.0)
    p_s = priors.copy() if p0 is None else np.clip(np.asarray(p0, float), EPS, 1.0)
    p_s = p_s / p_s.sum()
    traj, n_it, passo = [], iters, 0.0
    for it in range(iters):
        w = Pc * (p_s / priors)[None, :]
        w = w / np.clip(w.sum(axis=1, keepdims=True), EPS, None)
        novo = w.mean(axis=0)
        passo = float(np.abs(novo - p_s).max())
        p_s = novo
        if it < guardar:
            traj.append(p_s.copy())
        if passo < 1e-6:
            n_it = it + 1
            break
    while len(traj) < guardar:
        traj.append(p_s.copy())
    return p_s, traj, passo, n_it


def _ovr_rates(ref, ref_y, c, limiar=0.5):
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


def _estimativas_classicas(P, ref, ref_y, C):
    """CC, PCC, ACC, PACC, EMQ, DyS e Median Sweep, one-vs-rest.
    Devolve uma matriz (7 x C) na ordem fixa abaixo."""
    n = P.shape[0]
    arg = P.argmax(axis=1)
    cc = np.bincount(arg, minlength=C)[:C] / max(n, 1)
    pcc = P.mean(axis=0)
    acc, pacc, dys, ms = [], [], [], []
    for c in range(C):
        tpr, fpr = _ovr_rates(ref, ref_y, c)
        acc.append(_ajusta(float(cc[c]), tpr, fpr))
        pos = ref_y == c
        sref = ref[:, c] if c < ref.shape[1] else np.zeros(len(ref_y))
        stpr = float(sref[pos].mean()) if pos.sum() else 1.0
        sfpr = float(sref[~pos].mean()) if (~pos).sum() else 0.0
        pacc.append(_ajusta(float(pcc[c]), stpr, sfpr))
        sb = _col(P, c)
        hb = _hist(sb)
        hp = _hist(sref[pos]) if pos.sum() else np.zeros(DYS_BINS)
        hn = _hist(sref[~pos]) if (~pos).sum() else np.zeros(DYS_BINS)
        d = [_hellinger(hb, a * hp + (1 - a) * hn) for a in DYS_GRID]
        dys.append(float(DYS_GRID[int(np.argmin(d))]))
        est = []
        for t in MS_LIMIARES:
            tp, fp = _ovr_rates(ref, ref_y, c, t)
            if abs(tp - fp) >= 0.05:
                est.append(_ajusta(float((sb > t).mean()), tp, fp))
        ms.append(float(np.median(est)) if est else float(cc[c]))
    emq, _, _, _ = _emq(P, _priors(ref_y, C))
    return np.vstack([cc, pcc, np.array(acc), np.array(pacc), emq,
                      np.array(dys), np.array(ms)])


NOMES_CLASSICOS = ("CC", "PCC", "ACC", "PACC", "EMQ", "DyS", "MS")


# ============================================================
# FAMÍLIA EMQ
# ============================================================

def g_emq1(S, C, ref=None, ref_y=None):
    """Só a estimativa final do EMQ. Controle para medir o que a trajetória
    (emq2) e as múltiplas partidas (emq3) acrescentam."""
    if ref is None or ref_y is None:
        return np.zeros(C + 2)
    P = _pad(S, C)
    priors = _priors(np.asarray(ref_y), C)
    p_s, _, passo, n_it = _emq(P, priors)
    out = list(p_s) + [float(np.abs(p_s - priors).mean()), n_it / EMQ_ITERS]
    return _fix(out)


def g_emq2(S, C, ref=None, ref_y=None):
    """A trajetória do EMQ (vencedor do exp_053): prevalência nas 10 primeiras
    iterações, estimativa final, passo final, nº de iterações e deslocamento
    total em relação ao prior."""
    if ref is None or ref_y is None:
        return np.zeros(11 * C + 3)
    P = _pad(S, C)
    priors = _priors(np.asarray(ref_y), C)
    p_s, traj, passo, n_it = _emq(P, priors, guardar=10)
    out = list(np.concatenate(traj)) + list(p_s)
    out += [passo, n_it / EMQ_ITERS, float(np.abs(p_s - priors).mean())]
    return _fix(out)


def g_emq3(S, C, ref=None, ref_y=None):
    """EMQ a partir de quatro pontos de partida: prior do treino, uniforme,
    CC e PCC. Se as quatro convergem para o mesmo ponto, o máximo é único e a
    estimativa é confiável; se divergem, a verossimilhança tem vários modos."""
    if ref is None or ref_y is None:
        return np.zeros(5 * C + 6)
    P = _pad(S, C)
    ref_y = np.asarray(ref_y)
    priors = _priors(ref_y, C)
    n = P.shape[0]
    cc = np.bincount(P.argmax(axis=1), minlength=C)[:C] / max(n, 1)
    inits = [priors, np.ones(C) / C, np.clip(cc, EPS, None), np.clip(P.mean(axis=0), EPS, None)]
    finais, iters = [], []
    for p0 in inits:
        p_s, _, _, n_it = _emq(P, priors, p0=p0)
        finais.append(p_s)
        iters.append(n_it / EMQ_ITERS)
    M = np.vstack(finais)
    out = list(M.ravel()) + list(M.mean(axis=0))
    out += [float(M.std(axis=0).mean()),
            float((M.max(axis=0) - M.min(axis=0)).mean())]
    out += iters
    return _fix(out)


# ============================================================
# OS NOVOS
# ============================================================

def g_lik(S, C, ref=None, ref_y=None):
    """Curva de log-verossimilhança do batch sob prevalências hipotéticas.

    Sob prior shift, p_alfa(x) ∝ sum_c (alfa_c / pi_c) * s_c(x), onde s são os
    scores do classificador e pi o prior do treino. Varrendo alfa_c numa grade
    (one-vs-rest, o resto repartido na proporção do treino) obtém-se a curva
    de log L. O EMQ é apenas o argmax disso.

    Por classe: a curva em 21 pontos (centrada no máximo, para ser comparável
    entre batches), o argmax, a curvatura no ótimo e a razão de
    verossimilhança contra o prior do treino.
    """
    if ref is None or ref_y is None:
        return np.zeros(24 * C)
    P = np.clip(_pad(S, C), EPS, 1.0)
    ref_y = np.asarray(ref_y)
    priors = _priors(ref_y, C)
    n = P.shape[0]
    out = []
    for c in range(C):
        resto = np.delete(priors, c)
        resto = resto / max(resto.sum(), EPS)
        curva = []
        for a in LIK_GRID:
            alpha = np.empty(C)
            alpha[c] = a
            idx = [k for k in range(C) if k != c]
            if idx:
                alpha[idx] = (1.0 - a) * resto
            mix = (P * (np.clip(alpha, EPS, None) / priors)[None, :]).sum(axis=1)
            curva.append(float(np.log(np.clip(mix, EPS, None)).mean()))
        curva = np.array(curva)
        i = int(np.argmax(curva))
        centrada = curva - curva[i]                      # escala comparável
        # curvatura no ótimo (segunda diferença; quanto mais negativa, mais
        # identificada está a prevalência)
        if 0 < i < len(curva) - 1:
            curv = float(curva[i - 1] - 2 * curva[i] + curva[i + 1])
        else:
            curv = 0.0
        # razão de verossimilhança contra o prior do treino
        j = int(np.argmin(np.abs(LIK_GRID - priors[c])))
        out.extend(centrada)                              # 21
        out.extend([float(LIK_GRID[i]), curv, float(curva[i] - curva[j])])  # 3
    return _fix(out)


def g_sens(S, C, ref=None, ref_y=None):
    """Sensibilidade da estimativa a premissas: prior do treino perturbado em
    ±10% e ±20%, e metades do batch. Uma estimativa que se mexe muito quando a
    premissa muda é uma estimativa em que não se deve confiar."""
    if ref is None or ref_y is None:
        return np.zeros(7 * C + 3)
    P = _pad(S, C)
    ref_y = np.asarray(ref_y)
    priors = _priors(ref_y, C)
    base, _, _, _ = _emq(P, priors)
    out, desvios = [], []
    for d in SENS_DELTAS:
        pr = np.clip(priors * (1.0 + d), EPS, None)
        pr = pr / pr.sum()
        p_s, _, _, _ = _emq(P, pr)
        out.extend(p_s - base)
        desvios.append(float(np.abs(p_s - base).mean()))
    n = P.shape[0]
    meio = n // 2
    h1, _, _, _ = _emq(P[:meio], priors) if meio > 0 else (base, None, None, None)
    h2, _, _, _ = _emq(P[meio:], priors) if meio < n else (base, None, None, None)
    out.extend(h1 - base)
    out.extend(h2 - base)
    out.extend(base)
    out += [float(np.mean(desvios)), float(np.max(desvios)),
            float(np.abs(h1 - h2).mean())]
    return _fix(out)


def g_strat(S, C, ref=None, ref_y=None):
    """ACC aplicado dentro de 5 faixas de score. Sob prior shift puro, a razão
    entre a massa observada e a esperada deveria ser a mesma em todas as
    faixas; discordância entre faixas indica que a hipótese não vale ali."""
    if ref is None or ref_y is None:
        return np.zeros(7 * C)
    P = _pad(S, C)
    ref_y = np.asarray(ref_y)
    out = []
    for c in range(C):
        sb = _col(P, c)
        pos = ref_y == c
        sref = ref[:, c] if c < ref.shape[1] else np.zeros(len(ref_y))
        locais = []
        for lo, hi in zip(STRAT_FAIXAS[:-1], STRAT_FAIXAS[1:]):
            obs = float(((sb >= lo) & (sb < hi)).mean())
            tp = float(((sref[pos] >= lo) & (sref[pos] < hi)).mean()) if pos.sum() else 0.0
            fp = float(((sref[~pos] >= lo) & (sref[~pos] < hi)).mean()) if (~pos).sum() else 0.0
            locais.append(_ajusta(obs, tp, fp) if abs(tp - fp) > 1e-3 else 0.0)
        locais = np.array(locais)
        validos = locais[locais > 0]
        out.extend(locais)                                   # 5
        out.append(float(np.median(validos)) if validos.size else 0.0)
        out.append(float(validos.std()) if validos.size else 0.0)
    return _fix(out)


def _mmd2(a, b, bw):
    """MMD² com kernel gaussiano, estimador enviesado (rápido e estável)."""
    if len(a) == 0 or len(b) == 0:
        return 0.0
    def k(x, y):
        d = (x[:, None] - y[None, :]) / bw
        return np.exp(-0.5 * d * d).mean()
    return float(k(a, a) + k(b, b) - 2 * k(a, b))


def _energy(a, b):
    if len(a) == 0 or len(b) == 0:
        return 0.0
    def d(x, y):
        return np.abs(x[:, None] - y[None, :]).mean()
    return float(2 * d(a, b) - d(a, a) - d(b, b))


def g_mmd(S, C, ref=None, ref_y=None):
    """MMD (duas larguras de kernel) e energy distance entre os scores do
    batch e os de cada classe no treino. Distribution matching sem bins e sem
    ordenação — uma terceira família, ao lado do histograma (DyS) e da ECDF."""
    if ref is None or ref_y is None:
        return np.zeros(6 * C)
    P = _pad(S, C)
    ref_y = np.asarray(ref_y)
    rng = np.random.default_rng(0)
    out = []
    for c in range(C):
        sb = _col(P, c)
        if len(sb) > MMD_MAX:
            sb = rng.choice(sb, MMD_MAX, replace=False)
        sref = ref[:, c] if c < ref.shape[1] else np.zeros(len(ref_y))
        for alvo in (sref[ref_y == c], sref[ref_y != c]):
            if len(alvo) > MMD_MAX:
                alvo = rng.choice(alvo, MMD_MAX, replace=False)
            for bw in MMD_BWS:
                out.append(_mmd2(sb, alvo, bw))
            out.append(_energy(sb, alvo))
    return _fix(out)


def g_pair(S, C, ref=None, ref_y=None):
    """Diferenças par-a-par entre as 7 estimativas clássicas (CC, PCC, ACC,
    PACC, EMQ, DyS, MS), mais a dispersão e a amplitude. Modelos de árvore não
    constroem diferenças entre features; quando a discordância entre dois
    quantificadores é o sinal, é preciso entregá-la pronta."""
    if ref is None or ref_y is None:
        return np.zeros(21 * C + 2)
    P = _pad(S, C)
    M = _estimativas_classicas(P, ref, np.asarray(ref_y), C)   # (7, C)
    out = []
    for i in range(len(NOMES_CLASSICOS)):
        for j in range(i + 1, len(NOMES_CLASSICOS)):
            out.extend(M[i] - M[j])
    out += [float(M.std(axis=0).mean()),
            float((M.max(axis=0) - M.min(axis=0)).mean())]
    return _fix(out)


FUNCS = {"momentos": g_momentos, "quantis": g_quantis, "decisao": g_decisao,
         "emq1": g_emq1, "emq2": g_emq2, "emq3": g_emq3,
         "lik": g_lik, "sens": g_sens, "strat": g_strat, "mmd": g_mmd,
         "pair": g_pair}


def extrair_grupo(S, C, grupo, ref=None, ref_y=None):
    return FUNCS[grupo](np.asarray(S, dtype=float), C, ref, ref_y)


def matriz_grupo(scores, batches_idx, C, grupo, ref=None, ref_y=None):
    """Matriz (n_batches x dim) de um grupo para uma lista de índices."""
    return np.array([extrair_grupo(scores[i], C, grupo, ref, ref_y)
                     for i in batches_idx])


def montar(mats, variante, parte="todas"):
    gs = [g for g in VARIANTES[variante] if parte == "todas" or g in INTRINSECOS]
    if not gs:
        return None
    return np.hstack([mats[g] for g in gs])


def assinatura_intrinseca(variante):
    """Chave do MoSS: os grupos intrínsecos da variante (None se não houver,
    caso em que a variante só gera modelos nosyn_*)."""
    gs = [g for g in VARIANTES[variante] if g in INTRINSECOS]
    return "+".join(gs) if gs else None


GRUPOS = tuple(FUNCS)
