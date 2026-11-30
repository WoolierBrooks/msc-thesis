"""Exemplo do capítulo de classificação e quantificação: por que contar não basta.

Usa o dataset mammographic na repetição 1, com as mesmas funções do exp_057 (que reproduzem
o exp_055/056): divisão, regressão logística, escores out-of-fold e batches de teste do APP.
Gera:
  tabelas/exemplo_cc.tex           macros com as taxas do classificador e as estimativas do CC,
                                   do PCC e do ACC nos batches com prevalência 0,2 e 0,8;
  figuras/escores_batches.pdf      (a) escores out-of-fold dos positivos e dos negativos no
                                   treinamento; (b) escores de um batch de teste com
                                   prevalência 0,2 e de outro com 0,8.
Uso: python exemplo_cc.py
"""
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

AQUI = os.path.dirname(os.path.abspath(__file__))
DISS = os.path.dirname(AQUI)
RAIZ = os.path.dirname(DISS)
EXP057 = os.path.join(RAIZ, "experiments", "exp_057 (metafeatures_binario)")
sys.path.insert(0, EXP057)
import rodar as Rd  # noqa: E402

DATASET = "mammographic"
REP = 0                       # repetição 1
NIVEIS = {"Baixa": 0.2, "Alta": 0.8}


def br(x, nd=3):
    return f"{x:.{nd}f}".replace(".", "{,}")


def main():
    D = Rd.preparar(DATASET, REP)
    te_idx, p = Rd.lotes_teste(D, Rd.N_PRINCIPAL)
    s_oof, y = D["oof"][:, 1], D["ytr"]
    tpr, fpr = (s_oof[y == 1] > 0.5).mean(), (s_oof[y == 0] > 0.5).mean()
    st = D["S_te"][:, 1]
    yte = D["yte"]
    tpr_te, fpr_te = (st[yte == 1] > 0.5).mean(), (st[yte == 0] > 0.5).mean()
    cc = np.array([(st[i] > 0.5).mean() for i in te_idx])
    pcc = np.array([st[i].mean() for i in te_idx])
    nivel = np.round(p, 2)
    m = {
        "ExDataset": DATASET, "ExNTreino": str(len(y)), "ExNTeste": str(len(D["yte"])),
        "ExPrevTreino": br(y.mean(), 2), "ExTpr": br(tpr), "ExFpr": br(fpr),
        "ExTprPct": br(100 * tpr, 1), "ExFprPct": br(100 * fpr, 1),
        "ExTamLote": str(Rd.N_PRINCIPAL),
        "ExTprTeste": br(tpr_te), "ExFprTeste": br(fpr_te),
    }
    exemplos = {}
    for nome, alvo in NIVEIS.items():
        sel = nivel == alvo
        m[f"ExP{nome}"] = br(alvo, 1)
        m[f"ExNLotes{nome}"] = str(int(sel.sum()))
        m[f"ExPReal{nome}"] = br(p[sel].mean())
        pr = p[sel].mean()                     # prevalência real (0,802 no ponto 0,8 da grade)
        m[f"ExCCEsp{nome}"] = br(pr * tpr + (1 - pr) * fpr)
        m[f"ExCCObs{nome}"] = br(cc[sel].mean())
        m[f"ExCCEspTeste{nome}"] = br(pr * tpr_te + (1 - pr) * fpr_te)
        m[f"ExPCCObs{nome}"] = br(pcc[sel].mean())
        m[f"ExACCObs{nome}"] = br(((cc[sel] - fpr) / (tpr - fpr)).mean())
        exemplos[nome] = te_idx[int(np.flatnonzero(sel)[0])]
    os.makedirs(os.path.join(DISS, "tabelas"), exist_ok=True)
    with open(os.path.join(DISS, "tabelas", "exemplo_cc.tex"), "w") as f:
        f.write("% gerado por scripts/exemplo_cc.py — não editar à mão\n")
        for k, v in m.items():
            f.write(f"\\newcommand{{\\{k}}}{{{v}}}\n")

    os.makedirs(os.path.join(DISS, "figuras"), exist_ok=True)
    plt.rcParams.update({"font.family": "serif", "font.size": 9})
    fig, ax = plt.subplots(1, 2, figsize=(6.3, 2.4), sharex=True)
    bins = np.linspace(0, 1, 21)
    ax[0].hist(s_oof[y == 0], bins=bins, density=True, alpha=0.55, color="#4a6fa5", label="negativos")
    ax[0].hist(s_oof[y == 1], bins=bins, density=True, alpha=0.55, color="#c0504d", label="positivos")
    ax[0].set_title("(a) treinamento, por classe", fontsize=9)
    ax[0].set_ylabel("densidade")
    for nome, cor in (("Baixa", "#4a6fa5"), ("Alta", "#c0504d")):
        ax[1].hist(st[exemplos[nome]], bins=bins, density=True, alpha=0.55, color=cor,
                   label=f"prevalência {NIVEIS[nome]:.1f}".replace(".", ","))
    ax[1].set_title("(b) dois batches de teste", fontsize=9)
    for a in ax:
        a.axvline(0.5, color="0.3", lw=0.8, ls="--")
        a.set_xlabel("escore da classe positiva")
        a.legend(frameon=False, fontsize=8)
        a.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(os.path.join(DISS, "figuras", "escores_batches.pdf"))
    print("\n".join(f"{k} = {v}" for k, v in m.items()))


if __name__ == "__main__":
    main()
