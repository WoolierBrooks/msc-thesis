"""Vitórias, empates e derrotas com a resolução do batch (pedido do orientador, 21/12/2026).

"se o batch é de tamanho 100, o erro abaixo de 1/(2*100) não tem sentido": num batch de n
instâncias, as prevalências reais são múltiplos de 1/n, e uma diferença de erro menor que meia
instância, τ = 1/(2n), não distingue dois métodos. τ = 0,005 com batch 100 e 0,001 com batch 500.

Decisão por BATCH (critério principal): em cada batch de teste, a variante A vence B se o erro
dela (AE do batch, o erro absoluto médio entre as classes) for menor que o de B por pelo menos τ,
perde se for maior por pelo menos τ, e empata se |AE_A − AE_B| < τ. A resolução 1/n é uma
propriedade de um batch, e é no batch que o erro é medido; a média de um dataset junta 30 000
batches (30 repetições × 1000) e tem resolução muito mais fina, então aplicar τ a ela misturaria
resolução com precisão. Contagens somadas nos 40 datasets × 30 repetições × 1000 batches
(1 200 000 batches por quantificador e tamanho). Como complemento, a seção final aplica o mesmo
τ ao MAE médio de cada dataset (a unidade dos testes de Wilcoxon dos relatórios anteriores).

Só lê os arquivos do exp_062; nada é rodado de novo. Grava resultados/vde.md e resultados/vde.csv.
Uso: python analisar_vde.py
"""
import glob
import os

import numpy as np
import pandas as pd

import analisar as AN

HERE = os.path.dirname(os.path.abspath(__file__))
TAU = {100: 1 / 200, 500: 1 / 1000}
CAL = ["iso_l1_soma", "lin_classe", "lin_conj", "lin_odir", "iso_lin_odir", "dir_diag", "dir_odir",
       "nw", "hgb_own", "hgb"]
PRINCIPAL = ("lin_odir", "iso_l1_soma")
COMPARACOES = [PRINCIPAL] + [(v, "bruto") for v in CAL] + [(v, "lin_conj") for v in CAL if v != "lin_conj"]


def contar():
    arqs = sorted(glob.glob(os.path.join(HERE, "resultados", "tarefas", "*.npz")))
    z0 = np.load(arqs[0])
    tams, bases, variantes = [int(t) for t in z0["tamanhos"]], [str(b) for b in z0["bases"]], list(z0["variantes"])
    idx = {v: variantes.index(v) for v in set(sum(COMPARACOES, ()))}
    cont = np.zeros((len(COMPARACOES), len(tams), len(bases), 3), np.int64)   # vitória, empate, derrota
    for a in arqs:
        E = np.load(a)["erros"]                                              # S × B × V × batches
        for k, (va, vb) in enumerate(COMPARACOES):
            d = E[:, :, idx[va], :].astype(np.float64) - E[:, :, idx[vb], :]
            for s, t in enumerate(tams):
                v = (d[s] <= -TAU[t]).sum(axis=-1)
                p = (d[s] >= TAU[t]).sum(axis=-1)
                cont[k, s, :, 0] += v
                cont[k, s, :, 2] += p
                cont[k, s, :, 1] += d.shape[-1] - v - p
    return len(arqs), tams, bases, cont


def virg(x):
    return f"{x:g}".replace(".", ",")


def pct(c):
    tot = c.sum()
    return [100 * x / tot for x in c]


def main():
    n_tarefas, tams, bases, cont = contar()
    linhas = [dict(variante=va, contra=vb, batch=t, base=b, vitorias=int(cont[k, s, i, 0]),
                   empates=int(cont[k, s, i, 1]), derrotas=int(cont[k, s, i, 2]))
              for k, (va, vb) in enumerate(COMPARACOES) for s, t in enumerate(tams) for i, b in enumerate(bases)]
    pd.DataFrame(linhas).to_csv(os.path.join(HERE, "resultados", "vde.csv"), index=False)
    nb = int(cont[0, 0, 0].sum())
    out = ["# exp_062: vitórias, empates e derrotas com a resolução do batch", "",
           "Pedido do orientador (21/12/2026). Empate quando a diferença de erro é menor que τ = 1/(2n): "
           f"{virg(TAU[100])} com batch 100 e {virg(TAU[500])} com batch 500 (meia instância).", "",
           "**Decisão batch a batch.** Em cada batch de teste, A vence B se o erro dela (AE do batch: erro "
           "absoluto médio entre as classes) for menor que o de B por pelo menos τ, perde se for maior por "
           "pelo menos τ e empata se a diferença for menor que τ. Motivo: a resolução 1/n é de um batch (as "
           "prevalências reais de um batch de n instâncias são múltiplos de 1/n), e é no batch que o erro é "
           "medido. A média de um dataset junta 30 000 batches e tem resolução muito mais fina; aplicar τ a ela "
           "misturaria resolução com precisão (a seção 4 mostra essa visão como complemento).", "",
           f"Contagens: {n_tarefas} tarefas (40 datasets × 30 repetições), {f'{nb:,}'.replace(',', '.')} batches "
           "por quantificador e tamanho; em % dos batches. Saldo = vitórias − derrotas (pontos percentuais). Números exatos em "
           "resultados/vde.csv. Só os arquivos já gravados do exp_062 foram lidos.", ""]

    def tabela_principal(k):
        va, vb = COMPARACOES[k]
        o = []
        for s, t in sorted(enumerate(tams), key=lambda x: x[1]):
            o += [f"### Batches de {t} (τ = {virg(TAU[t])})", "",
                  "| quantificador | vitórias | empates | derrotas | saldo |", "|---|---|---|---|---|"]
            for i, b in enumerate(bases):
                v, e, d = pct(cont[k, s, i])
                o.append(f"| {b} | {v:.1f}% | {e:.1f}% | {d:.1f}% | {v - d:+.1f} |".replace(".", ","))
            v, e, d = pct(cont[k, s].sum(axis=0))
            o += [f"| **todos** | **{v:.1f}%** | **{e:.1f}%** | **{d:.1f}%** | **{v - d:+.1f}** |".replace(".", ","), ""]
        return o

    out += [f"## 1. Principal: {AN.NOMES[PRINCIPAL[0]]} × {AN.NOMES[PRINCIPAL[1]]}", ""] + tabela_principal(0)

    def tabela_grade(contra, titulo, numero):
        o = [f"## {numero}. {titulo}", "",
             "Cada célula: vitórias / empates / derrotas da variante da linha, em % dos batches.", ""]
        ks = [k for k, (va, vb) in enumerate(COMPARACOES) if vb == contra and (va, vb) != PRINCIPAL]
        for s, t in sorted(enumerate(tams), key=lambda x: x[1]):
            o += [f"### Batches de {t} (τ = {virg(TAU[t])})", "",
                  "| variante | " + " | ".join(bases) + " | todos |", "|---" * (len(bases) + 2) + "|"]
            for k in ks:
                cel = ["/".join(f"{x:.0f}" for x in pct(cont[k, s, i])) for i in range(len(bases))]
                cel.append("**" + "/".join(f"{x:.0f}" for x in pct(cont[k, s].sum(axis=0))) + "**")
                o.append(f"| {AN.NOMES[COMPARACOES[k][0]]} | " + " | ".join(cel) + " |")
            o.append("")
        return o

    out += tabela_grade("bruto", "Cada calibração × bruto (sem calibração)", 2)
    out += tabela_grade("lin_conj", "Cada calibração × linear com ligação livre (lin_conj, exp_060)", 3)

    dB, _ = AN.carregar()
    out += ["## 4. Complemento: o mesmo τ aplicado ao MAE médio de cada dataset", "",
            "Para cada dataset, a diferença entre os MAEs médios (média dos 1000 batches de teste e das 30 "
            "repetições) da comparação principal. Vitória se a linear com ligação penalizada erra menos por pelo "
            "menos τ; empate se a diferença é menor que τ. Número de datasets (de 40).", "",
            "| quantificador | batch 100: vitórias / empates / derrotas | batch 500: vitórias / empates / derrotas |",
            "|---|---|---|"]
    cel = {}
    for t, g in dB.groupby("batch"):
        W = g.groupby(["dataset", "base", "variante"])["ae"].mean().unstack("variante")
        for b in bases:
            dd = (W.xs(b, level="base")[PRINCIPAL[0]] - W.xs(b, level="base")[PRINCIPAL[1]]).values
            cel[(t, b)] = f"{int((dd <= -TAU[t]).sum())} / {int((np.abs(dd) < TAU[t]).sum())} / {int((dd >= TAU[t]).sum())}"
    for b in bases:
        out.append(f"| {b} | {cel[(100, b)]} | {cel[(500, b)]} |")
    out.append("")
    with open(os.path.join(HERE, "resultados", "vde.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")
    print("resultados/vde.{md,csv}")


if __name__ == "__main__":
    main()
