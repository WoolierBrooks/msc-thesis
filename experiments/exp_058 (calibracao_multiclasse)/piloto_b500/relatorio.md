# exp_058: relatório

Pasta `piloto_b500`: 10 datasets, de 1 a 1 repetições por dataset. Unidade dos testes: o dataset (média das repetições). Wilcoxon pareado bilateral, Holm entre os 9 quantificadores-base de cada tabela. Variação: AE médio da primeira coluna em relação ao da segunda; ganha/perde: em quantos datasets a primeira erra menos/mais.

## Batches de 500

### A. Calibração contra o quantificador bruto

**iso_soma × bruto**

| base | AE iso_soma | AE bruto | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0637 | 0.1140 | -44.1% | 9/1 | 3.1e-02 | menor (significativo) |
| PCC | 0.0559 | 0.1066 | -47.6% | 10/0 | 1.8e-02 | menor (significativo) |
| EMQ | 0.0452 | 0.0384 | +17.6% | 5/5 | 1.0e+00 | sem diferença significativa |
| AC | 0.0645 | 0.0691 | -6.5% | 5/5 | 1.0e+00 | sem diferença significativa |
| PACC | 0.0470 | 0.0417 | +12.7% | 3/7 | 1.0e+00 | sem diferença significativa |
| FM | 0.0513 | 0.0520 | -1.4% | 7/3 | 1.0e+00 | sem diferença significativa |
| MS | 0.0463 | 0.0463 | -0.1% | 3/7 | 1.0e+00 | sem diferença significativa |
| MM | 0.0483 | 0.0451 | +6.9% | 4/6 | 1.0e+00 | sem diferença significativa |
| HDy | 0.0411 | 0.0374 | +9.9% | 7/3 | 1.0e+00 | sem diferença significativa |

**iso_proj × bruto**

| base | AE iso_proj | AE bruto | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0645 | 0.1140 | -43.5% | 9/1 | 3.1e-02 | menor (significativo) |
| PCC | 0.0547 | 0.1066 | -48.7% | 10/0 | 1.8e-02 | menor (significativo) |
| EMQ | 0.0451 | 0.0384 | +17.3% | 5/5 | 1.0e+00 | sem diferença significativa |
| AC | 0.0643 | 0.0691 | -6.9% | 5/5 | 1.0e+00 | sem diferença significativa |
| PACC | 0.0470 | 0.0417 | +12.8% | 3/7 | 1.0e+00 | sem diferença significativa |
| FM | 0.0520 | 0.0520 | +0.0% | 7/3 | 1.0e+00 | sem diferença significativa |
| MS | 0.0465 | 0.0463 | +0.5% | 3/7 | 1.0e+00 | sem diferença significativa |
| MM | 0.0487 | 0.0451 | +7.8% | 4/6 | 1.0e+00 | sem diferença significativa |
| HDy | 0.0413 | 0.0374 | +10.4% | 6/4 | 1.0e+00 | sem diferença significativa |

**firat × bruto**

| base | AE firat | AE bruto | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0800 | 0.1140 | -29.8% | 6/4 | 3.2e-01 | sem diferença significativa |
| PCC | 0.0575 | 0.1066 | -46.1% | 9/1 | 8.2e-02 | sem diferença significativa |
| EMQ | 0.0504 | 0.0384 | +31.1% | 3/7 | 3.2e-01 | sem diferença significativa |
| AC | 0.0815 | 0.0691 | +18.0% | 0/10 | 1.8e-02 | maior (significativo) |
| PACC | 0.0541 | 0.0417 | +29.8% | 0/10 | 1.8e-02 | maior (significativo) |
| FM | 0.0618 | 0.0520 | +18.9% | 2/8 | 2.6e-01 | sem diferença significativa |
| MS | 0.0558 | 0.0463 | +20.6% | 1/9 | 1.9e-01 | sem diferença significativa |
| MM | 0.0560 | 0.0451 | +24.0% | 0/10 | 1.8e-02 | maior (significativo) |
| HDy | 0.0475 | 0.0374 | +26.9% | 4/6 | 3.2e-01 | sem diferença significativa |

**iso_firat × bruto**

| base | AE iso_firat | AE bruto | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0784 | 0.1140 | -31.2% | 6/4 | 3.2e-01 | sem diferença significativa |
| PCC | 0.0566 | 0.1066 | -46.9% | 8/2 | 1.2e-01 | sem diferença significativa |
| EMQ | 0.0507 | 0.0384 | +31.9% | 2/8 | 3.2e-01 | sem diferença significativa |
| AC | 0.0792 | 0.0691 | +14.7% | 0/10 | 1.8e-02 | maior (significativo) |
| PACC | 0.0546 | 0.0417 | +30.9% | 0/10 | 1.8e-02 | maior (significativo) |
| FM | 0.0621 | 0.0520 | +19.4% | 1/9 | 1.4e-01 | sem diferença significativa |
| MS | 0.0558 | 0.0463 | +20.6% | 1/9 | 2.0e-01 | sem diferença significativa |
| MM | 0.0556 | 0.0451 | +23.2% | 0/10 | 1.8e-02 | maior (significativo) |
| HDy | 0.0477 | 0.0374 | +27.5% | 4/6 | 3.2e-01 | sem diferença significativa |

### B. Normalização combinada contra isolada

**firat × iso_soma**

| base | AE firat | AE iso_soma | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0800 | 0.0637 | +25.7% | 1/9 | 3.9e-02 | maior (significativo) |
| PCC | 0.0575 | 0.0559 | +2.9% | 5/5 | 5.6e-01 | sem diferença significativa |
| EMQ | 0.0504 | 0.0452 | +11.5% | 1/9 | 3.1e-02 | maior (significativo) |
| AC | 0.0815 | 0.0645 | +26.2% | 0/10 | 1.8e-02 | maior (significativo) |
| PACC | 0.0541 | 0.0470 | +15.2% | 1/9 | 3.1e-02 | maior (significativo) |
| FM | 0.0618 | 0.0513 | +20.6% | 2/8 | 3.9e-02 | maior (significativo) |
| MS | 0.0558 | 0.0463 | +20.7% | 1/9 | 3.1e-02 | maior (significativo) |
| MM | 0.0560 | 0.0483 | +15.9% | 1/9 | 3.1e-02 | maior (significativo) |
| HDy | 0.0475 | 0.0411 | +15.4% | 1/9 | 3.9e-02 | maior (significativo) |

**iso_firat × iso_soma**

| base | AE iso_firat | AE iso_soma | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0784 | 0.0637 | +23.1% | 0/10 | 1.8e-02 | maior (significativo) |
| PCC | 0.0566 | 0.0559 | +1.2% | 5/5 | 7.7e-01 | sem diferença significativa |
| EMQ | 0.0507 | 0.0452 | +12.2% | 2/8 | 4.1e-02 | maior (significativo) |
| AC | 0.0792 | 0.0645 | +22.7% | 0/10 | 1.8e-02 | maior (significativo) |
| PACC | 0.0546 | 0.0470 | +16.2% | 0/10 | 1.8e-02 | maior (significativo) |
| FM | 0.0621 | 0.0513 | +21.1% | 2/8 | 3.9e-02 | maior (significativo) |
| MS | 0.0558 | 0.0463 | +20.7% | 0/10 | 1.8e-02 | maior (significativo) |
| MM | 0.0556 | 0.0483 | +15.3% | 0/10 | 1.8e-02 | maior (significativo) |
| HDy | 0.0477 | 0.0411 | +16.0% | 1/9 | 4.1e-02 | maior (significativo) |

### C. Controle: projeção no simplex contra divisão pela soma

| base | AE iso_proj | AE iso_soma | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0645 | 0.0637 | +1.2% | 1/9 | 3.3e-01 | sem diferença significativa |
| PCC | 0.0547 | 0.0559 | -2.0% | 4/6 | 1.0e+00 | sem diferença significativa |
| EMQ | 0.0451 | 0.0452 | -0.3% | 5/5 | 1.0e+00 | sem diferença significativa |
| AC | 0.0643 | 0.0645 | -0.4% | 4/6 | 1.0e+00 | sem diferença significativa |
| PACC | 0.0470 | 0.0470 | +0.1% | 3/7 | 1.0e+00 | sem diferença significativa |
| FM | 0.0520 | 0.0513 | +1.4% | 5/5 | 1.0e+00 | sem diferença significativa |
| MS | 0.0465 | 0.0463 | +0.6% | 4/6 | 1.0e+00 | sem diferença significativa |
| MM | 0.0487 | 0.0483 | +0.8% | 3/7 | 1.0e+00 | sem diferença significativa |
| HDy | 0.0413 | 0.0411 | +0.5% | 1/9 | 5.2e-01 | sem diferença significativa |
