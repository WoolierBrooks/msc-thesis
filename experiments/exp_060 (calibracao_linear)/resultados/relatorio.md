# exp_060: calibração linear direta (A·p̂ + b) — relatório

40 datasets, de 30 a 30 repetições por dataset, 10 quantificadores-base. Unidade dos testes: o dataset (média das repetições). Wilcoxon pareado bilateral, Holm entre os quantificadores-base de cada tabela, α = 0,05. Variação: AE médio da primeira coluna em relação ao da segunda; ganha/perde: em quantos datasets a primeira erra menos/mais.

## Batches de 100

### Linear direta (A·p̂ + b) contra o quantificador sem calibração (lin_conj × bruto)

| base | AE lin_conj | AE bruto | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0429 | 0.0690 | -37.9% | 35/5 | 1.1e-08 | menor (significativo) |
| PCC | 0.0364 | 0.0643 | -43.3% | 39/1 | 1.1e-10 | menor (significativo) |
| EMQ | 0.0343 | 0.0435 | -21.0% | 31/9 | 3.0e-06 | menor (significativo) |
| AC | 0.0428 | 0.0630 | -32.1% | 29/11 | 1.6e-05 | menor (significativo) |
| PACC | 0.0361 | 0.0483 | -25.2% | 29/11 | 1.3e-04 | menor (significativo) |
| FM | 0.0395 | 0.0532 | -25.8% | 29/11 | 2.3e-05 | menor (significativo) |
| MS | 0.0373 | 0.0582 | -36.0% | 29/11 | 6.7e-05 | menor (significativo) |
| MM | 0.0356 | 0.0476 | -25.1% | 27/13 | 2.5e-04 | menor (significativo) |
| HDy | 0.0367 | 0.0518 | -29.2% | 40/0 | 1.8e-11 | menor (significativo) |
| KDEyML | 0.0339 | 0.0514 | -34.1% | 27/13 | 2.5e-04 | menor (significativo) |

### Linear direta (A·p̂ + b) contra isotônica por classe + soma (lin_conj × iso_soma)

| base | AE lin_conj | AE iso_soma | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0429 | 0.0435 | -1.5% | 26/13 | 7.8e-01 | sem diferença significativa |
| PCC | 0.0364 | 0.0389 | -6.4% | 28/12 | 1.4e-02 | menor (significativo) |
| EMQ | 0.0343 | 0.0343 | +0.0% | 21/19 | 1.0e+00 | sem diferença significativa |
| AC | 0.0428 | 0.0438 | -2.4% | 27/13 | 2.8e-01 | sem diferença significativa |
| PACC | 0.0361 | 0.0364 | -0.7% | 20/20 | 1.0e+00 | sem diferença significativa |
| FM | 0.0395 | 0.0397 | -0.5% | 24/16 | 1.0e+00 | sem diferença significativa |
| MS | 0.0373 | 0.0373 | +0.0% | 14/24 | 1.0e+00 | sem diferença significativa |
| MM | 0.0356 | 0.0359 | -0.7% | 23/17 | 1.0e+00 | sem diferença significativa |
| HDy | 0.0367 | 0.0364 | +0.8% | 11/29 | 1.4e-01 | sem diferença significativa |
| KDEyML | 0.0339 | 0.0343 | -1.3% | 26/14 | 1.0e+00 | sem diferença significativa |

### Linear direta (A·p̂ + b) contra o Firat ao pé da letra (p̂ ≈ X·p, invertido) (lin_conj × firat)

| base | AE lin_conj | AE firat | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0429 | 0.0626 | -31.5% | 39/1 | 3.0e-10 | menor (significativo) |
| PCC | 0.0364 | 0.0492 | -26.1% | 39/1 | 4.0e-10 | menor (significativo) |
| EMQ | 0.0343 | 0.0493 | -30.4% | 36/4 | 4.0e-10 | menor (significativo) |
| AC | 0.0428 | 0.0676 | -36.7% | 40/0 | 1.8e-11 | menor (significativo) |
| PACC | 0.0361 | 0.0531 | -31.9% | 40/0 | 1.8e-11 | menor (significativo) |
| FM | 0.0395 | 0.0579 | -31.9% | 39/1 | 1.8e-11 | menor (significativo) |
| MS | 0.0373 | 0.0562 | -33.6% | 40/0 | 1.8e-11 | menor (significativo) |
| MM | 0.0356 | 0.0525 | -32.1% | 40/0 | 1.8e-11 | menor (significativo) |
| HDy | 0.0367 | 0.0538 | -31.9% | 40/0 | 1.8e-11 | menor (significativo) |
| KDEyML | 0.0339 | 0.0510 | -33.6% | 39/1 | 2.4e-10 | menor (significativo) |

### A cheia contra A diagonal (uma reta por classe): efeito de ligar as classes (lin_conj × lin_classe)

| base | AE lin_conj | AE lin_classe | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0429 | 0.0440 | -2.6% | 24/15 | 2.0e-01 | sem diferença significativa |
| PCC | 0.0364 | 0.0399 | -8.8% | 28/12 | 4.8e-03 | menor (significativo) |
| EMQ | 0.0343 | 0.0345 | -0.4% | 23/17 | 1.0e+00 | sem diferença significativa |
| AC | 0.0428 | 0.0442 | -3.2% | 25/15 | 3.4e-01 | sem diferença significativa |
| PACC | 0.0361 | 0.0364 | -0.8% | 20/20 | 1.0e+00 | sem diferença significativa |
| FM | 0.0395 | 0.0398 | -0.8% | 19/21 | 1.0e+00 | sem diferença significativa |
| MS | 0.0373 | 0.0373 | -0.1% | 16/22 | 1.0e+00 | sem diferença significativa |
| MM | 0.0356 | 0.0359 | -0.7% | 22/18 | 1.0e+00 | sem diferença significativa |
| HDy | 0.0367 | 0.0366 | +0.2% | 11/29 | 9.2e-01 | sem diferença significativa |
| KDEyML | 0.0339 | 0.0344 | -1.5% | 22/18 | 1.0e+00 | sem diferença significativa |

### Isotônica e depois A·z + b, contra isotônica + soma (iso_lin_conj × iso_soma)

| base | AE iso_lin_conj | AE iso_soma | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0424 | 0.0435 | -2.5% | 23/16 | 1.8e-01 | sem diferença significativa |
| PCC | 0.0366 | 0.0389 | -5.9% | 27/13 | 3.6e-03 | menor (significativo) |
| EMQ | 0.0344 | 0.0343 | +0.1% | 17/23 | 1.0e+00 | sem diferença significativa |
| AC | 0.0433 | 0.0438 | -1.2% | 19/21 | 1.0e+00 | sem diferença significativa |
| PACC | 0.0365 | 0.0364 | +0.5% | 17/23 | 1.0e+00 | sem diferença significativa |
| FM | 0.0399 | 0.0397 | +0.5% | 18/22 | 1.0e+00 | sem diferença significativa |
| MS | 0.0378 | 0.0373 | +1.4% | 11/27 | 4.7e-02 | maior (significativo) |
| MM | 0.0360 | 0.0359 | +0.3% | 16/24 | 1.0e+00 | sem diferença significativa |
| HDy | 0.0367 | 0.0364 | +1.0% | 8/32 | 1.1e-01 | sem diferença significativa |
| KDEyML | 0.0345 | 0.0343 | +0.5% | 17/23 | 1.0e+00 | sem diferença significativa |

### Referência: isotônica + soma contra o sem calibração (recalculada aqui) (iso_soma × bruto)

| base | AE iso_soma | AE bruto | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0435 | 0.0690 | -37.0% | 34/6 | 4.7e-08 | menor (significativo) |
| PCC | 0.0389 | 0.0643 | -39.5% | 39/1 | 3.3e-11 | menor (significativo) |
| EMQ | 0.0343 | 0.0435 | -21.1% | 30/10 | 8.9e-06 | menor (significativo) |
| AC | 0.0438 | 0.0630 | -30.4% | 29/11 | 3.5e-05 | menor (significativo) |
| PACC | 0.0364 | 0.0483 | -24.7% | 29/11 | 3.5e-04 | menor (significativo) |
| FM | 0.0397 | 0.0532 | -25.5% | 29/11 | 1.3e-05 | menor (significativo) |
| MS | 0.0373 | 0.0582 | -36.0% | 29/11 | 6.2e-05 | menor (significativo) |
| MM | 0.0359 | 0.0476 | -24.6% | 28/12 | 9.6e-04 | menor (significativo) |
| HDy | 0.0364 | 0.0518 | -29.8% | 40/0 | 1.8e-11 | menor (significativo) |
| KDEyML | 0.0343 | 0.0514 | -33.2% | 24/16 | 9.6e-04 | menor (significativo) |

## Batches de 500

### Linear direta (A·p̂ + b) contra o quantificador sem calibração (lin_conj × bruto)

| base | AE lin_conj | AE bruto | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0377 | 0.0659 | -42.8% | 30/10 | 3.5e-06 | menor (significativo) |
| PCC | 0.0309 | 0.0618 | -50.0% | 34/6 | 6.5e-07 | menor (significativo) |
| EMQ | 0.0286 | 0.0336 | -15.0% | 30/10 | 1.0e-02 | menor (significativo) |
| AC | 0.0374 | 0.0518 | -27.7% | 20/20 | 6.8e-02 | sem diferença significativa |
| PACC | 0.0303 | 0.0379 | -19.9% | 16/24 | 5.8e-01 | sem diferença significativa |
| FM | 0.0332 | 0.0424 | -21.6% | 23/17 | 7.7e-02 | sem diferença significativa |
| MS | 0.0314 | 0.0485 | -35.3% | 17/23 | 5.8e-01 | sem diferença significativa |
| MM | 0.0297 | 0.0370 | -19.7% | 16/24 | 5.8e-01 | sem diferença significativa |
| HDy | 0.0308 | 0.0379 | -18.8% | 30/10 | 1.0e-02 | menor (significativo) |
| KDEyML | 0.0285 | 0.0438 | -35.0% | 23/17 | 4.2e-02 | menor (significativo) |

### Linear direta (A·p̂ + b) contra isotônica por classe + soma (lin_conj × iso_soma)

| base | AE lin_conj | AE iso_soma | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0377 | 0.0386 | -2.5% | 27/12 | 3.3e-01 | sem diferença significativa |
| PCC | 0.0309 | 0.0351 | -11.9% | 30/10 | 1.3e-02 | menor (significativo) |
| EMQ | 0.0286 | 0.0280 | +1.9% | 26/14 | 1.0e+00 | sem diferença significativa |
| AC | 0.0374 | 0.0379 | -1.1% | 21/19 | 1.0e+00 | sem diferença significativa |
| PACC | 0.0303 | 0.0300 | +1.0% | 19/21 | 1.0e+00 | sem diferença significativa |
| FM | 0.0332 | 0.0328 | +1.2% | 16/24 | 1.0e+00 | sem diferença significativa |
| MS | 0.0314 | 0.0310 | +1.2% | 15/23 | 3.3e-01 | sem diferença significativa |
| MM | 0.0297 | 0.0292 | +1.8% | 19/21 | 1.0e+00 | sem diferença significativa |
| HDy | 0.0308 | 0.0295 | +4.2% | 9/31 | 3.8e-03 | maior (significativo) |
| KDEyML | 0.0285 | 0.0283 | +0.6% | 21/19 | 1.0e+00 | sem diferença significativa |

### Linear direta (A·p̂ + b) contra o Firat ao pé da letra (p̂ ≈ X·p, invertido) (lin_conj × firat)

| base | AE lin_conj | AE firat | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0377 | 0.0526 | -28.4% | 38/2 | 1.8e-09 | menor (significativo) |
| PCC | 0.0309 | 0.0399 | -22.6% | 37/3 | 1.8e-08 | menor (significativo) |
| EMQ | 0.0286 | 0.0389 | -26.6% | 37/3 | 5.4e-10 | menor (significativo) |
| AC | 0.0374 | 0.0566 | -33.8% | 40/0 | 1.8e-11 | menor (significativo) |
| PACC | 0.0303 | 0.0427 | -29.0% | 39/1 | 1.8e-09 | menor (significativo) |
| FM | 0.0332 | 0.0471 | -29.5% | 39/1 | 1.0e-09 | menor (significativo) |
| MS | 0.0314 | 0.0459 | -31.7% | 39/1 | 1.8e-09 | menor (significativo) |
| MM | 0.0297 | 0.0422 | -29.4% | 39/1 | 1.5e-09 | menor (significativo) |
| HDy | 0.0308 | 0.0431 | -28.5% | 39/1 | 1.1e-09 | menor (significativo) |
| KDEyML | 0.0285 | 0.0419 | -32.0% | 39/1 | 1.5e-09 | menor (significativo) |

### A cheia contra A diagonal (uma reta por classe): efeito de ligar as classes (lin_conj × lin_classe)

| base | AE lin_conj | AE lin_classe | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0377 | 0.0393 | -4.1% | 25/14 | 1.2e-01 | sem diferença significativa |
| PCC | 0.0309 | 0.0364 | -15.1% | 29/11 | 5.7e-03 | menor (significativo) |
| EMQ | 0.0286 | 0.0280 | +2.0% | 20/20 | 1.0e+00 | sem diferença significativa |
| AC | 0.0374 | 0.0381 | -1.8% | 16/24 | 1.0e+00 | sem diferença significativa |
| PACC | 0.0303 | 0.0300 | +1.0% | 11/29 | 3.7e-01 | sem diferença significativa |
| FM | 0.0332 | 0.0328 | +1.2% | 13/27 | 6.5e-01 | sem diferença significativa |
| MS | 0.0314 | 0.0310 | +1.3% | 6/32 | 5.7e-03 | maior (significativo) |
| MM | 0.0297 | 0.0292 | +1.8% | 11/29 | 2.1e-01 | sem diferença significativa |
| HDy | 0.0308 | 0.0296 | +4.1% | 6/34 | 3.6e-03 | maior (significativo) |
| KDEyML | 0.0285 | 0.0284 | +0.3% | 12/28 | 6.5e-01 | sem diferença significativa |

### Isotônica e depois A·z + b, contra isotônica + soma (iso_lin_conj × iso_soma)

| base | AE iso_lin_conj | AE iso_soma | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0374 | 0.0386 | -3.3% | 25/14 | 8.2e-02 | sem diferença significativa |
| PCC | 0.0315 | 0.0351 | -10.2% | 29/11 | 9.8e-04 | menor (significativo) |
| EMQ | 0.0288 | 0.0280 | +2.7% | 19/21 | 1.1e-01 | sem diferença significativa |
| AC | 0.0383 | 0.0379 | +1.2% | 10/30 | 8.2e-02 | sem diferença significativa |
| PACC | 0.0310 | 0.0300 | +3.2% | 8/32 | 6.8e-03 | maior (significativo) |
| FM | 0.0339 | 0.0328 | +3.4% | 8/32 | 5.6e-03 | maior (significativo) |
| MS | 0.0322 | 0.0310 | +3.9% | 3/35 | 2.5e-05 | maior (significativo) |
| MM | 0.0303 | 0.0292 | +3.8% | 6/34 | 6.6e-04 | maior (significativo) |
| HDy | 0.0310 | 0.0295 | +4.9% | 6/34 | 1.8e-04 | maior (significativo) |
| KDEyML | 0.0299 | 0.0283 | +5.5% | 10/30 | 3.8e-02 | maior (significativo) |

### Referência: isotônica + soma contra o sem calibração (recalculada aqui) (iso_soma × bruto)

| base | AE iso_soma | AE bruto | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0386 | 0.0659 | -41.4% | 36/4 | 9.0e-10 | menor (significativo) |
| PCC | 0.0351 | 0.0618 | -43.2% | 39/1 | 7.8e-10 | menor (significativo) |
| EMQ | 0.0280 | 0.0336 | -16.6% | 29/11 | 1.0e-02 | menor (significativo) |
| AC | 0.0379 | 0.0518 | -26.9% | 19/21 | 7.6e-02 | sem diferença significativa |
| PACC | 0.0300 | 0.0379 | -20.7% | 16/24 | 5.2e-01 | sem diferença significativa |
| FM | 0.0328 | 0.0424 | -22.6% | 23/17 | 8.6e-02 | sem diferença significativa |
| MS | 0.0310 | 0.0485 | -36.1% | 21/19 | 2.4e-01 | sem diferença significativa |
| MM | 0.0292 | 0.0370 | -21.1% | 15/25 | 5.2e-01 | sem diferença significativa |
| HDy | 0.0295 | 0.0379 | -22.1% | 33/7 | 6.2e-04 | menor (significativo) |
| KDEyML | 0.0283 | 0.0438 | -35.5% | 20/20 | 5.9e-02 | sem diferença significativa |
