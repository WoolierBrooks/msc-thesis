# exp_058: relatório

Pasta `resultados`: 40 datasets, de 30 a 30 repetições por dataset. Unidade dos testes: o dataset (média das repetições). Wilcoxon pareado bilateral, Holm entre os quantificadores-base de cada tabela. Variação: AE médio da primeira coluna em relação ao da segunda; ganha/perde: em quantos datasets a primeira erra menos/mais.

## Batches de 100

### A. Calibração contra o quantificador bruto

**iso_soma × bruto**

| base | AE iso_soma | AE bruto | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0435 | 0.0690 | -37.0% | 34/6 | 4.7e-08 | menor (significativo) |
| PCC | 0.0389 | 0.0643 | -39.5% | 39/1 | 3.3e-11 | menor (significativo) |
| EMQ | 0.0343 | 0.0435 | -21.1% | 30/10 | 8.9e-06 | menor (significativo) |
| AC | 0.0438 | 0.0630 | -30.4% | 29/11 | 3.8e-05 | menor (significativo) |
| PACC | 0.0364 | 0.0483 | -24.7% | 29/11 | 3.5e-04 | menor (significativo) |
| FM | 0.0397 | 0.0532 | -25.5% | 29/11 | 1.3e-05 | menor (significativo) |
| MS | 0.0373 | 0.0582 | -36.0% | 29/11 | 6.2e-05 | menor (significativo) |
| MM | 0.0359 | 0.0476 | -24.6% | 28/12 | 9.6e-04 | menor (significativo) |
| HDy | 0.0364 | 0.0518 | -29.8% | 40/0 | 1.8e-11 | menor (significativo) |
| KDEyML | 0.0343 | 0.0514 | -33.2% | 24/16 | 9.6e-04 | menor (significativo) |

**iso_proj × bruto**

| base | AE iso_proj | AE bruto | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0433 | 0.0690 | -37.3% | 34/6 | 5.4e-08 | menor (significativo) |
| PCC | 0.0384 | 0.0643 | -40.2% | 39/1 | 3.3e-11 | menor (significativo) |
| EMQ | 0.0343 | 0.0435 | -21.1% | 31/9 | 1.1e-05 | menor (significativo) |
| AC | 0.0435 | 0.0630 | -31.0% | 29/11 | 5.2e-05 | menor (significativo) |
| PACC | 0.0363 | 0.0483 | -24.8% | 28/12 | 4.8e-04 | menor (significativo) |
| FM | 0.0395 | 0.0532 | -25.8% | 29/11 | 8.9e-06 | menor (significativo) |
| MS | 0.0373 | 0.0582 | -36.0% | 29/11 | 1.4e-04 | menor (significativo) |
| MM | 0.0358 | 0.0476 | -24.7% | 28/12 | 1.1e-03 | menor (significativo) |
| HDy | 0.0365 | 0.0518 | -29.6% | 40/0 | 1.8e-11 | menor (significativo) |
| KDEyML | 0.0342 | 0.0514 | -33.3% | 24/16 | 1.1e-03 | menor (significativo) |

**firat × bruto**

| base | AE firat | AE bruto | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0634 | 0.0690 | -8.2% | 22/17 | 4.6e-01 | sem diferença significativa |
| PCC | 0.0492 | 0.0643 | -23.4% | 26/14 | 8.6e-02 | sem diferença significativa |
| EMQ | 0.0493 | 0.0435 | +13.4% | 7/33 | 6.8e-05 | maior (significativo) |
| AC | 0.0681 | 0.0630 | +8.1% | 2/38 | 8.3e-08 | maior (significativo) |
| PACC | 0.0531 | 0.0483 | +10.0% | 1/39 | 1.1e-09 | maior (significativo) |
| FM | 0.0579 | 0.0532 | +8.9% | 0/40 | 1.8e-11 | maior (significativo) |
| MS | 0.0569 | 0.0582 | -2.2% | 12/26 | 7.5e-01 | sem diferença significativa |
| MM | 0.0526 | 0.0476 | +10.4% | 2/38 | 1.4e-07 | maior (significativo) |
| HDy | 0.0539 | 0.0518 | +3.9% | 20/20 | 7.5e-01 | sem diferença significativa |
| KDEyML | 0.0511 | 0.0514 | -0.5% | 10/30 | 7.5e-01 | sem diferença significativa |

**iso_firat × bruto**

| base | AE iso_firat | AE bruto | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0614 | 0.0690 | -11.0% | 21/19 | 7.0e-01 | sem diferença significativa |
| PCC | 0.0499 | 0.0643 | -22.4% | 27/13 | 9.3e-02 | sem diferença significativa |
| EMQ | 0.0479 | 0.0435 | +10.3% | 8/32 | 1.0e-03 | maior (significativo) |
| AC | 0.0645 | 0.0630 | +2.4% | 5/35 | 1.0e-03 | maior (significativo) |
| PACC | 0.0518 | 0.0483 | +7.3% | 2/38 | 4.0e-07 | maior (significativo) |
| FM | 0.0568 | 0.0532 | +6.7% | 2/38 | 2.1e-07 | maior (significativo) |
| MS | 0.0551 | 0.0582 | -5.5% | 16/24 | 1.0e+00 | sem diferença significativa |
| MM | 0.0514 | 0.0476 | +7.9% | 2/38 | 3.4e-06 | maior (significativo) |
| HDy | 0.0526 | 0.0518 | +1.5% | 21/19 | 1.0e+00 | sem diferença significativa |
| KDEyML | 0.0491 | 0.0514 | -4.4% | 11/29 | 1.0e+00 | sem diferença significativa |

### B. Normalização combinada contra isolada

**firat × iso_soma**

| base | AE firat | AE iso_soma | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0634 | 0.0435 | +45.7% | 8/32 | 2.1e-06 | maior (significativo) |
| PCC | 0.0492 | 0.0389 | +26.6% | 17/23 | 2.4e-02 | maior (significativo) |
| EMQ | 0.0493 | 0.0343 | +43.7% | 4/36 | 3.3e-09 | maior (significativo) |
| AC | 0.0681 | 0.0438 | +55.4% | 2/38 | 1.1e-10 | maior (significativo) |
| PACC | 0.0531 | 0.0364 | +46.0% | 2/38 | 3.6e-10 | maior (significativo) |
| FM | 0.0579 | 0.0397 | +46.1% | 2/38 | 3.2e-10 | maior (significativo) |
| MS | 0.0569 | 0.0373 | +52.7% | 2/38 | 1.1e-10 | maior (significativo) |
| MM | 0.0526 | 0.0359 | +46.5% | 3/37 | 1.9e-09 | maior (significativo) |
| HDy | 0.0539 | 0.0364 | +48.1% | 0/40 | 1.8e-11 | maior (significativo) |
| KDEyML | 0.0511 | 0.0343 | +48.9% | 4/36 | 2.0e-08 | maior (significativo) |

**iso_firat × iso_soma**

| base | AE iso_firat | AE iso_soma | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0614 | 0.0435 | +41.2% | 4/36 | 2.8e-08 | maior (significativo) |
| PCC | 0.0499 | 0.0389 | +28.2% | 15/25 | 5.8e-03 | maior (significativo) |
| EMQ | 0.0479 | 0.0343 | +39.7% | 2/38 | 3.8e-11 | maior (significativo) |
| AC | 0.0645 | 0.0438 | +47.2% | 0/40 | 1.8e-11 | maior (significativo) |
| PACC | 0.0518 | 0.0364 | +42.4% | 0/40 | 1.8e-11 | maior (significativo) |
| FM | 0.0568 | 0.0397 | +43.2% | 0/40 | 1.8e-11 | maior (significativo) |
| MS | 0.0551 | 0.0373 | +47.7% | 0/40 | 1.8e-11 | maior (significativo) |
| MM | 0.0514 | 0.0359 | +43.1% | 0/40 | 1.8e-11 | maior (significativo) |
| HDy | 0.0526 | 0.0364 | +44.6% | 0/40 | 1.8e-11 | maior (significativo) |
| KDEyML | 0.0491 | 0.0343 | +43.1% | 0/40 | 1.8e-11 | maior (significativo) |

### C. Controle: projeção no simplex contra divisão pela soma

| base | AE iso_proj | AE iso_soma | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0433 | 0.0435 | -0.5% | 27/12 | 3.7e-01 | sem diferença significativa |
| PCC | 0.0384 | 0.0389 | -1.2% | 27/13 | 8.5e-02 | sem diferença significativa |
| EMQ | 0.0343 | 0.0343 | -0.1% | 19/21 | 1.0e+00 | sem diferença significativa |
| AC | 0.0435 | 0.0438 | -0.8% | 26/14 | 6.2e-01 | sem diferença significativa |
| PACC | 0.0363 | 0.0364 | -0.2% | 18/22 | 1.0e+00 | sem diferença significativa |
| FM | 0.0395 | 0.0397 | -0.4% | 32/8 | 1.5e-03 | menor (significativo) |
| MS | 0.0373 | 0.0373 | -0.1% | 15/23 | 5.8e-01 | sem diferença significativa |
| MM | 0.0358 | 0.0359 | -0.1% | 18/22 | 1.0e+00 | sem diferença significativa |
| HDy | 0.0365 | 0.0364 | +0.3% | 15/25 | 4.8e-02 | maior (significativo) |
| KDEyML | 0.0342 | 0.0343 | -0.3% | 19/21 | 1.0e+00 | sem diferença significativa |

## Batches de 500

### A. Calibração contra o quantificador bruto

**iso_soma × bruto**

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

**iso_proj × bruto**

| base | AE iso_proj | AE bruto | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0383 | 0.0659 | -41.9% | 36/4 | 9.0e-10 | menor (significativo) |
| PCC | 0.0344 | 0.0618 | -44.4% | 39/1 | 7.8e-10 | menor (significativo) |
| EMQ | 0.0281 | 0.0336 | -16.4% | 29/11 | 1.7e-02 | menor (significativo) |
| AC | 0.0377 | 0.0518 | -27.2% | 20/20 | 5.6e-02 | sem diferença significativa |
| PACC | 0.0301 | 0.0379 | -20.5% | 17/23 | 5.2e-01 | sem diferença significativa |
| FM | 0.0328 | 0.0424 | -22.6% | 24/16 | 5.6e-02 | sem diferença significativa |
| MS | 0.0311 | 0.0485 | -35.9% | 19/21 | 5.2e-01 | sem diferença significativa |
| MM | 0.0294 | 0.0370 | -20.7% | 15/25 | 5.2e-01 | sem diferença significativa |
| HDy | 0.0299 | 0.0379 | -21.2% | 32/8 | 1.6e-03 | menor (significativo) |
| KDEyML | 0.0284 | 0.0438 | -35.3% | 20/20 | 5.6e-02 | sem diferença significativa |

**firat × bruto**

| base | AE firat | AE bruto | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0532 | 0.0659 | -19.3% | 27/12 | 3.5e-02 | menor (significativo) |
| PCC | 0.0399 | 0.0618 | -35.4% | 30/10 | 1.0e-02 | menor (significativo) |
| EMQ | 0.0389 | 0.0336 | +15.7% | 16/24 | 3.8e-02 | maior (significativo) |
| AC | 0.0569 | 0.0518 | +9.9% | 2/38 | 6.5e-09 | maior (significativo) |
| PACC | 0.0427 | 0.0379 | +12.7% | 0/40 | 1.8e-11 | maior (significativo) |
| FM | 0.0471 | 0.0424 | +11.1% | 1/39 | 3.3e-11 | maior (significativo) |
| MS | 0.0466 | 0.0485 | -3.9% | 6/32 | 3.8e-02 | menor (significativo) |
| MM | 0.0423 | 0.0370 | +14.1% | 1/39 | 5.5e-08 | maior (significativo) |
| HDy | 0.0431 | 0.0379 | +13.6% | 16/24 | 3.8e-02 | maior (significativo) |
| KDEyML | 0.0419 | 0.0438 | -4.4% | 12/28 | 6.7e-01 | sem diferença significativa |

**iso_firat × bruto**

| base | AE iso_firat | AE bruto | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0518 | 0.0659 | -21.4% | 27/13 | 3.3e-02 | menor (significativo) |
| PCC | 0.0420 | 0.0618 | -32.1% | 28/12 | 3.2e-02 | menor (significativo) |
| EMQ | 0.0382 | 0.0336 | +13.5% | 16/24 | 3.8e-02 | maior (significativo) |
| AC | 0.0546 | 0.0518 | +5.5% | 3/37 | 5.7e-05 | maior (significativo) |
| PACC | 0.0418 | 0.0379 | +10.2% | 1/39 | 8.1e-08 | maior (significativo) |
| FM | 0.0464 | 0.0424 | +9.4% | 2/38 | 5.0e-08 | maior (significativo) |
| MS | 0.0458 | 0.0485 | -5.5% | 8/32 | 1.3e-01 | sem diferença significativa |
| MM | 0.0415 | 0.0370 | +12.2% | 1/39 | 9.6e-08 | maior (significativo) |
| HDy | 0.0429 | 0.0379 | +13.0% | 14/26 | 3.8e-02 | maior (significativo) |
| KDEyML | 0.0416 | 0.0438 | -5.2% | 12/28 | 7.3e-01 | sem diferença significativa |

### B. Normalização combinada contra isolada

**firat × iso_soma**

| base | AE firat | AE iso_soma | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0532 | 0.0386 | +37.6% | 15/25 | 2.9e-03 | maior (significativo) |
| PCC | 0.0399 | 0.0351 | +13.9% | 21/19 | 6.9e-01 | sem diferença significativa |
| EMQ | 0.0389 | 0.0280 | +38.9% | 11/29 | 1.1e-04 | maior (significativo) |
| AC | 0.0569 | 0.0379 | +50.4% | 6/34 | 8.3e-08 | maior (significativo) |
| PACC | 0.0427 | 0.0300 | +42.2% | 6/34 | 5.7e-07 | maior (significativo) |
| FM | 0.0471 | 0.0328 | +43.5% | 3/37 | 5.0e-09 | maior (significativo) |
| MS | 0.0466 | 0.0310 | +50.4% | 6/34 | 6.2e-07 | maior (significativo) |
| MM | 0.0423 | 0.0292 | +44.6% | 6/34 | 6.5e-07 | maior (significativo) |
| HDy | 0.0431 | 0.0295 | +45.9% | 2/38 | 9.1e-11 | maior (significativo) |
| KDEyML | 0.0419 | 0.0283 | +48.1% | 7/33 | 1.6e-06 | maior (significativo) |

**iso_firat × iso_soma**

| base | AE iso_firat | AE iso_soma | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0518 | 0.0386 | +34.1% | 12/28 | 8.5e-04 | maior (significativo) |
| PCC | 0.0420 | 0.0351 | +19.7% | 20/20 | 1.6e-01 | sem diferença significativa |
| EMQ | 0.0382 | 0.0280 | +36.1% | 6/34 | 6.8e-07 | maior (significativo) |
| AC | 0.0546 | 0.0379 | +44.3% | 0/40 | 1.8e-11 | maior (significativo) |
| PACC | 0.0418 | 0.0300 | +39.0% | 1/39 | 2.2e-11 | maior (significativo) |
| FM | 0.0464 | 0.0328 | +41.4% | 1/39 | 2.2e-11 | maior (significativo) |
| MS | 0.0458 | 0.0310 | +48.0% | 0/40 | 1.8e-11 | maior (significativo) |
| MM | 0.0415 | 0.0292 | +42.1% | 0/40 | 1.8e-11 | maior (significativo) |
| HDy | 0.0429 | 0.0295 | +45.1% | 0/40 | 1.8e-11 | maior (significativo) |
| KDEyML | 0.0416 | 0.0283 | +46.8% | 1/39 | 2.2e-09 | maior (significativo) |

### C. Controle: projeção no simplex contra divisão pela soma

| base | AE iso_proj | AE iso_soma | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0383 | 0.0386 | -0.9% | 20/19 | 6.0e-01 | sem diferença significativa |
| PCC | 0.0344 | 0.0351 | -2.0% | 19/21 | 2.3e-01 | sem diferença significativa |
| EMQ | 0.0281 | 0.0280 | +0.3% | 9/31 | 3.0e-02 | maior (significativo) |
| AC | 0.0377 | 0.0379 | -0.3% | 12/28 | 2.4e-01 | sem diferença significativa |
| PACC | 0.0301 | 0.0300 | +0.2% | 4/36 | 2.4e-05 | maior (significativo) |
| FM | 0.0328 | 0.0328 | -0.0% | 18/22 | 6.0e-01 | sem diferença significativa |
| MS | 0.0311 | 0.0310 | +0.4% | 1/37 | 1.1e-05 | maior (significativo) |
| MM | 0.0294 | 0.0292 | +0.5% | 2/38 | 4.0e-07 | maior (significativo) |
| HDy | 0.0299 | 0.0295 | +1.2% | 1/39 | 5.5e-11 | maior (significativo) |
| KDEyML | 0.0284 | 0.0283 | +0.2% | 7/33 | 9.1e-03 | maior (significativo) |
