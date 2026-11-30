"""Grupos de metacaracterísticas do exp_057 (cenário binário).

Cada grupo descreve um batch por um vetor de tamanho fixo. Há três famílias:

DESCRITIVAS (só os escores do batch; nada do treinamento)
  med   média dos escores da classe positiva (= estimativa do PCC)          1
  var   variância                                                         1
  ac    assimetria e curtose                                              2
  qua   11 quantis (0; 0,1; ...; 1)                                       11
  his   histograma de 10 faixas em [0, 1], normalizado                    10
  dec   decisão: fração com escore > 0,5 (= CC), média e desvio da
        confiança, da entropia e da margem, fração com confiança acima
        de 0,5, 0,75 e 0,9 (o grupo "decisao" do exp_054 sem a coluna
        espelhada da classe negativa)                                    10
  pym   grupo "statistical" do PyMFE 0.4.4 sobre os escores (sem a medida
        sparsity, que mede repetição de instâncias e vaza o sorteio com
        reposição; ver exp_051.2)                                         16
  ord   todos os escores do batch em ordem crescente (o batch inteiro, sem
        resumo; a ordem das instâncias no batch não carrega informação)   n

QUANTIFICAÇÃO (usam escores out-of-fold e rótulos do treinamento: tpr/fpr,
prevalências de treinamento, histogramas por classe)
  cc    estimativa do CC                                                  1
  acc   estimativa do ACC                                                 1
  pacc  estimativa do PACC                                                1
  em    EM1 do exp_055: estimativa do EM, deslocamento em relação à
        prevalência de treinamento e nº de iterações / 30                 3
  dys   estimativa do DyS (histogramas de 10 faixas, Hellinger, grade 51) 1
  cla   as 7 estimativas clássicas: CC, PCC, ACC, PACC, EM, DyS e
        Median Sweep                                                      7
  sen   SEN efetivo do exp_055/056 (a perturbação de lá não tinha efeito):
        estimativa do EM, diferença de cada metade do batch para ela e
        diferença entre as metades                                        4
  senc  SEN corrigido: a prevalência de treinamento da classe positiva é
        perturbada em -20%, -10%, +10% e +20% (a negativa recebe o
        complemento), o EM roda com cada uma, e entram as 4 diferenças,
        a média e o máximo delas, as 3 medidas das metades e a estimativa 10
  em2   trajetória do EM: estimativa nas 10 primeiras iterações, final,
        último passo, nº de iterações e deslocamento                     14
  lik   curva de log-verossimilhança do batch numa grade de 21
        prevalências (centrada no máximo), argmax, curvatura e razão de
        verossimilhança contra a prevalência de treinamento               24

ATRIBUTOS (sem classificador e sem escores: a matriz X do batch)
  xmed  média de cada atributo (padronizado com o treinamento)            F
  x4m   média, variância, assimetria e curtose de cada atributo          4F
  xmfe  grupo "statistical" do PyMFE sobre X, resumido por média e desvio
        entre os atributos (sem sparsity), no espírito do MLQ             37

No binário, os escores da classe negativa são 1 menos os da positiva, e as
metacaracterísticas dela são funções das da positiva; por isso só a classe
positiva entra (o exp_055/056 usava as duas colunas). As funções do EM vêm do
metafeats.py do exp_055, importado sem alteração, para que "em" e "sen"
reproduzam os valores do exp_056.
"""
import os
import sys
import warnings

import numpy as np
from scipy.stats import kurtosis, skew

warnings.filterwarnings("ignore")

HERE = os.path.dirname(os.path.abspath(__file__))
EXP055 = os.path.join(os.path.dirname(HERE), "exp_055 (quali_final)")
if EXP055 not in sys.path:
    sys.path.insert(0, EXP055)
import metafeats as M55  # noqa: E402  (exp_055, sem alteração)

QUANTIS = np.linspace(0.0, 1.0, 11)
N_BINS = 10
EPS = M55.EPS
SENS_DELTAS = (-0.2, -0.1, 0.1, 0.2)
PYMFE_EXCLUIR = {"sparsity"}

DESCRITIVOS = ("med", "var", "ac", "qua", "his", "dec", "pym", "ord")
QUANTIFICACAO = ("cc", "acc", "pacc", "em", "dys", "cla", "sen", "senc", "em2", "lik")
ATRIBUTOS = ("xmed", "x4m", "xmfe")
GRUPOS = DESCRITIVOS + QUANTIFICACAO + ATRIBUTOS

_DESC = ("med", "var", "ac", "qua", "his", "dec")
CONJUNTOS = {
    # escada descritiva: da média ao batch inteiro
    "med": ("med",),
    "med_var": ("med", "var"),
    "4m": ("med", "var", "ac"),
    "4m_qua": ("med", "var", "ac", "qua"),
    "4m_qua_his": ("med", "var", "ac", "qua", "his"),
    "desc": _DESC,
    "pym": ("pym",),
    "desc_pym": _DESC + ("pym",),
    "ord": ("ord",),
    # escada de quantificação: das estimativas simples às do EM
    "cc": ("cc",),
    "acc": ("acc",),
    "pacc": ("pacc",),
    "em": ("em",),
    "dys": ("dys",),
    "cla": ("cla",),
    "sen": ("sen",),
    "senc": ("senc",),
    "em2": ("em2",),
    "lik": ("lik",),
    # combinações
    "4m_em": ("med", "var", "ac", "em"),
    "desc_em": _DESC + ("em",),
    "desc_cla": _DESC + ("cla",),
    "quant": ("cla", "senc", "em2", "lik"),
    "tudo": _DESC + ("pym", "cla", "senc", "em2", "lik"),
    # atributos, sem classificador (não agregativos)
    "xmed": ("xmed",),
    "x4m": ("x4m",),
    "xmfe": ("xmfe",),
    "xmed_em": ("xmed", "em"),
}

# subconjuntos usados nas partes de sensibilidade (tamanho do batch e nº de batches)
CONJUNTOS_TAMANHO = ("med", "4m", "desc", "cc", "acc", "pacc", "em", "cla", "senc",
                     "4m_em", "xmed", "x4m")
CONJUNTOS_NLOTES = ("med", "4m", "desc", "cla", "em", "4m_em", "xmed")


def familia(conjunto):
    gs = CONJUNTOS[conjunto]
    if all(g in ATRIBUTOS for g in gs):
        return "atributos"
    if any(g in ATRIBUTOS for g in gs):
        return "atributos+escores"
    if all(g in DESCRITIVOS for g in gs):
        return "descritivas"
    if all(g in QUANTIFICACAO for g in gs):
        return "quantificacao"
    return "combinacao"


def _fix(v):
    return np.nan_to_num(np.asarray(v, dtype=float).ravel(), nan=0.0, posinf=0.0, neginf=0.0)


class Referencia:
    """O que vem do treinamento: escores out-of-fold, rótulos e o que os
    métodos de quantificação estimam a partir deles. Montada uma vez por
    tarefa; o custo dela entra como custo de treinamento."""

    def __init__(self, oof, ytr):
        self.oof = np.asarray(oof, dtype=float)
        self.y = np.asarray(ytr)
        self.priors = M55._priors(self.y, 2)
        s = self.oof[:, 1]
        pos = self.y == 1
        self.tpr, self.fpr = M55._ovr_rates(self.oof, self.y, 1)
        self.stpr = float(s[pos].mean()) if pos.sum() else 1.0
        self.sfpr = float(s[~pos].mean()) if (~pos).sum() else 0.0
        hp = M55._hist(s[pos]) if pos.sum() else np.zeros(M55.DYS_BINS)
        hn = M55._hist(s[~pos]) if (~pos).sum() else np.zeros(M55.DYS_BINS)
        self.misturas = [a * hp + (1 - a) * hn for a in M55.DYS_GRID]
        self.ms = []
        for t in M55.MS_LIMIARES:
            tp, fp = M55._ovr_rates(self.oof, self.y, 1, t)
            if abs(tp - fp) >= 0.05:
                self.ms.append((t, tp, fp))


# ------------------------------------------------------------------
# descritivas
# ------------------------------------------------------------------

def f_med(s, P, X, R):
    return np.array([np.mean(s)])


def f_var(s, P, X, R):
    return np.array([np.var(s)])


def f_ac(s, P, X, R):
    return _fix([skew(s), kurtosis(s)])


def f_qua(s, P, X, R):
    return _fix(np.quantile(s, QUANTIS))


def f_his(s, P, X, R):
    h, _ = np.histogram(s, bins=N_BINS, range=(0.0, 1.0))
    return h / max(len(s), 1)


def f_dec(s, P, X, R):
    return M55.g_decisao(P, 2)[1:]          # sem a fração espelhada da classe 0


_LAYOUT_PYM = {}


def _pymfe(M, summary, chave):
    from pymfe.mfe import MFE
    mfe = MFE(groups=["statistical"], summary=summary, random_state=0)
    mfe.fit(np.asarray(M, dtype=float), transform_num=False, suppress_warnings=True)
    nomes, vals = mfe.extract(suppress_warnings=True)
    out = {}
    for n, v in zip(nomes, vals):
        if n.split(".")[0] in PYMFE_EXCLUIR:
            continue
        v = np.atleast_1d(np.asarray(v, dtype=float)).ravel()
        if v.size == 1:                     # medidas vazias (cor, cov com 1 atributo) saem
            out[n] = float(v[0])
    if chave not in _LAYOUT_PYM:           # ordem e tamanho fixos na 1ª chamada
        _LAYOUT_PYM[chave] = sorted(out)
    return _fix([out.get(n, 0.0) for n in _LAYOUT_PYM[chave]])


def f_pym(s, P, X, R):
    return _pymfe(np.asarray(s).reshape(-1, 1), None, "pym")


def f_ord(s, P, X, R):
    return np.sort(s)


# ------------------------------------------------------------------
# quantificação (classe positiva; mesmas fórmulas do exp_055)
# ------------------------------------------------------------------

def _cc(P):
    return float((P.argmax(axis=1) == 1).mean())


def _dys(s, R):
    hb = M55._hist(s)
    d = [M55._hellinger(hb, mix) for mix in R.misturas]
    return float(M55.DYS_GRID[int(np.argmin(d))])


def _ms(s, P, R):
    est = [M55._ajusta(float((s > t).mean()), tp, fp) for t, tp, fp in R.ms]
    return float(np.median(est)) if est else _cc(P)


def f_cc(s, P, X, R):
    return np.array([_cc(P)])


def f_acc(s, P, X, R):
    return np.array([M55._ajusta(_cc(P), R.tpr, R.fpr)])


def f_pacc(s, P, X, R):
    return np.array([M55._ajusta(float(np.mean(s)), R.stpr, R.sfpr)])


def f_em(s, P, X, R):
    p_s, _, _, n_it = M55._emq(P, R.priors)
    return _fix([p_s[1], float(np.abs(p_s - R.priors).mean()), n_it / M55.EMQ_ITERS])


def f_dys(s, P, X, R):
    return np.array([_dys(s, R)])


def f_cla(s, P, X, R):
    cc = _cc(P)
    pcc = float(np.mean(s))
    em, _, _, _ = M55._emq(P, R.priors)
    return _fix([cc, pcc, M55._ajusta(cc, R.tpr, R.fpr), M55._ajusta(pcc, R.stpr, R.sfpr),
                 em[1], _dys(s, R), _ms(s, P, R)])


def _metades(P, R, base):
    n = P.shape[0]
    meio = n // 2
    h1 = M55._emq(P[:meio], R.priors)[0] if meio > 0 else base
    h2 = M55._emq(P[meio:], R.priors)[0] if meio < n else base
    return [h1[1] - base[1], h2[1] - base[1], float(np.abs(h1 - h2).mean())]


def f_sen(s, P, X, R):
    base = M55._emq(P, R.priors)[0]
    return _fix([base[1]] + _metades(P, R, base))


def f_senc(s, P, X, R):
    base = M55._emq(P, R.priors)[0]
    difs = []
    for d in SENS_DELTAS:
        p1 = float(np.clip(R.priors[1] * (1.0 + d), EPS, 1.0 - EPS))
        pr = np.array([1.0 - p1, p1])
        difs.append(M55._emq(P, pr)[0][1] - base[1])
    a = np.abs(difs)
    return _fix(difs + [a.mean(), a.max()] + _metades(P, R, base) + [base[1]])


def f_em2(s, P, X, R):
    p_s, traj, passo, n_it = M55._emq(P, R.priors, guardar=10)
    return _fix([t[1] for t in traj] + [p_s[1], passo, n_it / M55.EMQ_ITERS,
                                        float(np.abs(p_s - R.priors).mean())])


def f_lik(s, P, X, R):
    return M55.g_lik(P, 2, R.oof, R.y)[24:48]   # bloco da classe positiva


# ------------------------------------------------------------------
# atributos (sem classificador)
# ------------------------------------------------------------------

def f_xmed(s, P, X, R):
    return X.mean(axis=0)


def f_x4m(s, P, X, R):
    return _fix(np.concatenate([X.mean(axis=0), X.var(axis=0), skew(X, axis=0), kurtosis(X, axis=0)]))


def f_xmfe(s, P, X, R):
    return _pymfe(X, ("mean", "sd"), "xmfe")


FUNCS = {g: globals()[f"f_{g}"] for g in GRUPOS}


def extrair(grupo, S, X, lotes, R):
    """Matriz (n_lotes x dim) de um grupo. S: escores (n x 2), X: atributos."""
    f = FUNCS[grupo]
    usa_x = grupo in ATRIBUTOS
    linhas = []
    for idx in lotes:
        P = S[idx]
        linhas.append(f(P[:, 1], P, X[idx] if usa_x else None, R))
    return np.vstack(linhas)
