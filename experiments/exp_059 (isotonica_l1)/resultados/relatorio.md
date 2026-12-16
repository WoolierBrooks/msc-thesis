# exp_059: isotônica L1 — relatório

40 datasets, de 30 a 30 repetições por dataset, 10 quantificadores-base. Unidade dos testes: o dataset (média das repetições). Wilcoxon pareado bilateral, Holm entre os quantificadores-base de cada tabela, α = 0,05. Variação: AE médio da primeira coluna em relação ao da segunda; ganha/perde: em quantos datasets a primeira erra menos/mais.

## Batches de 100

### Isotônica L1 contra L2, com divisão pela soma (iso_l1_soma × iso_soma)

| base | AE iso_l1_soma | AE iso_soma | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0436 | 0.0435 | +0.2% | 19/21 | 1.0e+00 | sem diferença significativa |
| PCC | 0.0391 | 0.0389 | +0.6% | 14/26 | 2.3e-01 | sem diferença significativa |
| EMQ | 0.0344 | 0.0343 | +0.3% | 27/13 | 1.0e+00 | sem diferença significativa |
| AC | 0.0437 | 0.0438 | -0.3% | 24/16 | 1.0e+00 | sem diferença significativa |
| PACC | 0.0363 | 0.0364 | -0.1% | 25/15 | 1.0e+00 | sem diferença significativa |
| FM | 0.0397 | 0.0397 | -0.0% | 22/18 | 1.0e+00 | sem diferença significativa |
| MS | 0.0372 | 0.0373 | -0.2% | 25/15 | 1.0e+00 | sem diferença significativa |
| MM | 0.0358 | 0.0359 | -0.1% | 24/16 | 1.0e+00 | sem diferença significativa |
| HDy | 0.0364 | 0.0364 | +0.2% | 22/18 | 1.0e+00 | sem diferença significativa |
| KDEyML | 0.0343 | 0.0343 | -0.2% | 26/14 | 1.0e+00 | sem diferença significativa |

### Isotônica L1 + soma contra o quantificador sem calibração (iso_l1_soma × bruto)

| base | AE iso_l1_soma | AE bruto | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0436 | 0.0690 | -36.8% | 34/6 | 6.5e-09 | menor (significativo) |
| PCC | 0.0391 | 0.0643 | -39.1% | 39/1 | 4.9e-11 | menor (significativo) |
| EMQ | 0.0344 | 0.0435 | -20.9% | 32/8 | 1.1e-06 | menor (significativo) |
| AC | 0.0437 | 0.0630 | -30.6% | 35/5 | 2.1e-07 | menor (significativo) |
| PACC | 0.0363 | 0.0483 | -24.7% | 33/7 | 2.1e-05 | menor (significativo) |
| FM | 0.0397 | 0.0532 | -25.5% | 30/10 | 3.8e-06 | menor (significativo) |
| MS | 0.0372 | 0.0582 | -36.2% | 33/7 | 1.6e-06 | menor (significativo) |
| MM | 0.0358 | 0.0476 | -24.7% | 33/7 | 3.3e-05 | menor (significativo) |
| HDy | 0.0364 | 0.0518 | -29.7% | 40/0 | 1.8e-11 | menor (significativo) |
| KDEyML | 0.0343 | 0.0514 | -33.3% | 28/12 | 1.2e-04 | menor (significativo) |

### Referência: isotônica L2 + soma contra o sem calibração (recalculada aqui) (iso_soma × bruto)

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

### Isotônica L1 contra L2, com a normalização combinada (Firat) (iso_l1_firat × iso_firat)

| base | AE iso_l1_firat | AE iso_firat | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0629 | 0.0610 | +3.0% | 12/28 | 3.2e-02 | maior (significativo) |
| PCC | 0.0502 | 0.0499 | +0.6% | 12/28 | 7.4e-03 | maior (significativo) |
| EMQ | 0.0483 | 0.0479 | +0.7% | 5/35 | 1.3e-06 | maior (significativo) |
| AC | 0.0665 | 0.0642 | +3.5% | 12/28 | 3.2e-02 | maior (significativo) |
| PACC | 0.0522 | 0.0518 | +0.9% | 9/31 | 1.6e-03 | maior (significativo) |
| FM | 0.0570 | 0.0568 | +0.4% | 6/34 | 4.8e-05 | maior (significativo) |
| MS | 0.0571 | 0.0547 | +4.5% | 10/30 | 7.4e-03 | maior (significativo) |
| MM | 0.0522 | 0.0514 | +1.6% | 7/33 | 7.1e-05 | maior (significativo) |
| HDy | 0.0533 | 0.0526 | +1.3% | 8/32 | 7.4e-03 | maior (significativo) |
| KDEyML | 0.0502 | 0.0490 | +2.5% | 10/30 | 3.1e-02 | maior (significativo) |

### Normalização combinada contra isolada, com a isotônica L1 (iso_l1_firat × iso_l1_soma)

| base | AE iso_l1_firat | AE iso_l1_soma | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0629 | 0.0436 | +44.2% | 4/36 | 7.4e-09 | maior (significativo) |
| PCC | 0.0502 | 0.0391 | +28.3% | 13/27 | 3.5e-03 | maior (significativo) |
| EMQ | 0.0483 | 0.0344 | +40.4% | 0/40 | 1.8e-11 | maior (significativo) |
| AC | 0.0665 | 0.0437 | +52.2% | 0/40 | 1.8e-11 | maior (significativo) |
| PACC | 0.0522 | 0.0363 | +43.8% | 0/40 | 1.8e-11 | maior (significativo) |
| FM | 0.0570 | 0.0397 | +43.8% | 0/40 | 1.8e-11 | maior (significativo) |
| MS | 0.0571 | 0.0372 | +53.7% | 0/40 | 1.8e-11 | maior (significativo) |
| MM | 0.0522 | 0.0358 | +45.7% | 0/40 | 1.8e-11 | maior (significativo) |
| HDy | 0.0533 | 0.0364 | +46.3% | 0/40 | 1.8e-11 | maior (significativo) |
| KDEyML | 0.0502 | 0.0343 | +46.6% | 0/40 | 1.8e-11 | maior (significativo) |

### Controle: projeção no simplex contra divisão pela soma, com a L1 (iso_l1_proj × iso_l1_soma)

| base | AE iso_l1_proj | AE iso_l1_soma | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0432 | 0.0436 | -0.9% | 21/19 | 1.9e-01 | sem diferença significativa |
| PCC | 0.0384 | 0.0391 | -1.8% | 30/10 | 9.4e-04 | menor (significativo) |
| EMQ | 0.0343 | 0.0344 | -0.3% | 17/23 | 1.0e+00 | sem diferença significativa |
| AC | 0.0434 | 0.0437 | -0.7% | 19/21 | 7.0e-01 | sem diferença significativa |
| PACC | 0.0362 | 0.0363 | -0.2% | 15/25 | 1.0e+00 | sem diferença significativa |
| FM | 0.0394 | 0.0397 | -0.5% | 23/17 | 5.2e-02 | sem diferença significativa |
| MS | 0.0372 | 0.0372 | -0.1% | 16/24 | 1.0e+00 | sem diferença significativa |
| MM | 0.0358 | 0.0358 | -0.2% | 16/24 | 1.0e+00 | sem diferença significativa |
| HDy | 0.0365 | 0.0364 | +0.1% | 16/24 | 1.0e+00 | sem diferença significativa |
| KDEyML | 0.0341 | 0.0343 | -0.4% | 18/22 | 1.0e+00 | sem diferença significativa |

### Conclusão do exp_058 refeita: Firat sobre as predições contra isotônica L2 + soma (firat × iso_soma)

| base | AE firat | AE iso_soma | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0626 | 0.0435 | +43.8% | 8/32 | 2.1e-06 | maior (significativo) |
| PCC | 0.0492 | 0.0389 | +26.6% | 17/23 | 2.4e-02 | maior (significativo) |
| EMQ | 0.0493 | 0.0343 | +43.7% | 4/36 | 3.3e-09 | maior (significativo) |
| AC | 0.0676 | 0.0438 | +54.3% | 2/38 | 1.1e-10 | maior (significativo) |
| PACC | 0.0531 | 0.0364 | +46.0% | 2/38 | 3.6e-10 | maior (significativo) |
| FM | 0.0579 | 0.0397 | +46.1% | 2/38 | 3.2e-10 | maior (significativo) |
| MS | 0.0562 | 0.0373 | +50.7% | 2/38 | 1.1e-10 | maior (significativo) |
| MM | 0.0525 | 0.0359 | +46.2% | 3/37 | 1.9e-09 | maior (significativo) |
| HDy | 0.0538 | 0.0364 | +47.9% | 0/40 | 1.8e-11 | maior (significativo) |
| KDEyML | 0.0510 | 0.0343 | +48.7% | 4/36 | 2.0e-08 | maior (significativo) |

## Batches de 500

### Isotônica L1 contra L2, com divisão pela soma (iso_l1_soma × iso_soma)

| base | AE iso_l1_soma | AE iso_soma | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0388 | 0.0386 | +0.3% | 16/24 | 4.5e-01 | sem diferença significativa |
| PCC | 0.0352 | 0.0351 | +0.4% | 15/25 | 6.7e-02 | sem diferença significativa |
| EMQ | 0.0281 | 0.0280 | +0.3% | 21/19 | 1.0e+00 | sem diferença significativa |
| AC | 0.0378 | 0.0379 | -0.3% | 17/23 | 1.0e+00 | sem diferença significativa |
| PACC | 0.0300 | 0.0300 | -0.2% | 16/24 | 1.0e+00 | sem diferença significativa |
| FM | 0.0328 | 0.0328 | +0.1% | 18/22 | 1.0e+00 | sem diferença significativa |
| MS | 0.0308 | 0.0310 | -0.5% | 22/18 | 1.0e+00 | sem diferença significativa |
| MM | 0.0291 | 0.0292 | -0.3% | 21/19 | 1.0e+00 | sem diferença significativa |
| HDy | 0.0296 | 0.0295 | +0.1% | 10/30 | 1.3e-01 | sem diferença significativa |
| KDEyML | 0.0282 | 0.0283 | -0.3% | 21/19 | 1.0e+00 | sem diferença significativa |

### Isotônica L1 + soma contra o quantificador sem calibração (iso_l1_soma × bruto)

| base | AE iso_l1_soma | AE bruto | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0388 | 0.0659 | -41.2% | 37/3 | 9.0e-10 | menor (significativo) |
| PCC | 0.0352 | 0.0618 | -43.0% | 39/1 | 7.8e-10 | menor (significativo) |
| EMQ | 0.0281 | 0.0336 | -16.4% | 29/11 | 7.0e-03 | menor (significativo) |
| AC | 0.0378 | 0.0518 | -27.1% | 21/19 | 3.6e-02 | menor (significativo) |
| PACC | 0.0300 | 0.0379 | -20.9% | 17/23 | 2.7e-01 | sem diferença significativa |
| FM | 0.0328 | 0.0424 | -22.5% | 24/16 | 4.8e-02 | menor (significativo) |
| MS | 0.0308 | 0.0485 | -36.5% | 21/19 | 2.6e-01 | sem diferença significativa |
| MM | 0.0291 | 0.0370 | -21.3% | 15/25 | 3.5e-01 | sem diferença significativa |
| HDy | 0.0296 | 0.0379 | -22.1% | 34/6 | 1.7e-04 | menor (significativo) |
| KDEyML | 0.0282 | 0.0438 | -35.7% | 22/18 | 2.5e-02 | menor (significativo) |

### Referência: isotônica L2 + soma contra o sem calibração (recalculada aqui) (iso_soma × bruto)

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

### Isotônica L1 contra L2, com a normalização combinada (Firat) (iso_l1_firat × iso_firat)

| base | AE iso_l1_firat | AE iso_firat | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0531 | 0.0518 | +2.5% | 12/28 | 1.5e-02 | maior (significativo) |
| PCC | 0.0424 | 0.0420 | +1.0% | 12/28 | 2.2e-02 | maior (significativo) |
| EMQ | 0.0383 | 0.0382 | +0.5% | 6/34 | 5.4e-04 | maior (significativo) |
| AC | 0.0556 | 0.0547 | +1.7% | 13/27 | 8.7e-02 | sem diferença significativa |
| PACC | 0.0420 | 0.0418 | +0.6% | 10/30 | 2.7e-02 | maior (significativo) |
| FM | 0.0464 | 0.0464 | +0.2% | 11/29 | 1.7e-02 | maior (significativo) |
| MS | 0.0473 | 0.0457 | +3.5% | 9/31 | 9.3e-03 | maior (significativo) |
| MM | 0.0418 | 0.0415 | +0.6% | 15/25 | 8.7e-02 | sem diferença significativa |
| HDy | 0.0435 | 0.0429 | +1.3% | 8/32 | 4.3e-03 | maior (significativo) |
| KDEyML | 0.0420 | 0.0416 | +1.1% | 11/29 | 2.8e-02 | maior (significativo) |

### Normalização combinada contra isolada, com a isotônica L1 (iso_l1_firat × iso_l1_soma)

| base | AE iso_l1_firat | AE iso_l1_soma | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0531 | 0.0388 | +36.9% | 12/28 | 6.7e-04 | maior (significativo) |
| PCC | 0.0424 | 0.0352 | +20.4% | 18/22 | 1.4e-01 | sem diferença significativa |
| EMQ | 0.0383 | 0.0281 | +36.3% | 2/38 | 2.0e-09 | maior (significativo) |
| AC | 0.0556 | 0.0378 | +47.3% | 0/40 | 1.8e-11 | maior (significativo) |
| PACC | 0.0420 | 0.0300 | +40.2% | 0/40 | 1.8e-11 | maior (significativo) |
| FM | 0.0464 | 0.0328 | +41.4% | 0/40 | 1.8e-11 | maior (significativo) |
| MS | 0.0473 | 0.0308 | +53.4% | 0/40 | 1.8e-11 | maior (significativo) |
| MM | 0.0418 | 0.0291 | +43.3% | 0/40 | 1.8e-11 | maior (significativo) |
| HDy | 0.0435 | 0.0296 | +47.0% | 0/40 | 1.8e-11 | maior (significativo) |
| KDEyML | 0.0420 | 0.0282 | +48.9% | 1/39 | 1.5e-09 | maior (significativo) |

### Controle: projeção no simplex contra divisão pela soma, com a L1 (iso_l1_proj × iso_l1_soma)

| base | AE iso_l1_proj | AE iso_l1_soma | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0383 | 0.0388 | -1.2% | 23/17 | 1.6e-01 | sem diferença significativa |
| PCC | 0.0344 | 0.0352 | -2.4% | 28/12 | 5.8e-04 | menor (significativo) |
| EMQ | 0.0281 | 0.0281 | -0.0% | 16/24 | 1.0e+00 | sem diferença significativa |
| AC | 0.0377 | 0.0378 | -0.1% | 18/22 | 1.0e+00 | sem diferença significativa |
| PACC | 0.0301 | 0.0300 | +0.3% | 11/29 | 2.9e-01 | sem diferença significativa |
| FM | 0.0328 | 0.0328 | -0.1% | 22/18 | 4.2e-01 | sem diferença significativa |
| MS | 0.0310 | 0.0308 | +0.5% | 11/29 | 1.1e-01 | sem diferença significativa |
| MM | 0.0293 | 0.0291 | +0.5% | 11/29 | 1.6e-01 | sem diferença significativa |
| HDy | 0.0298 | 0.0296 | +0.9% | 11/29 | 7.8e-02 | sem diferença significativa |
| KDEyML | 0.0283 | 0.0282 | +0.2% | 16/24 | 7.6e-01 | sem diferença significativa |

### Conclusão do exp_058 refeita: Firat sobre as predições contra isotônica L2 + soma (firat × iso_soma)

| base | AE firat | AE iso_soma | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0526 | 0.0386 | +36.2% | 15/25 | 2.9e-03 | maior (significativo) |
| PCC | 0.0399 | 0.0351 | +13.9% | 21/19 | 6.9e-01 | sem diferença significativa |
| EMQ | 0.0389 | 0.0280 | +38.9% | 11/29 | 1.1e-04 | maior (significativo) |
| AC | 0.0566 | 0.0379 | +49.4% | 5/35 | 7.2e-08 | maior (significativo) |
| PACC | 0.0427 | 0.0300 | +42.2% | 6/34 | 5.7e-07 | maior (significativo) |
| FM | 0.0471 | 0.0328 | +43.5% | 3/37 | 5.0e-09 | maior (significativo) |
| MS | 0.0459 | 0.0310 | +48.3% | 6/34 | 6.2e-07 | maior (significativo) |
| MM | 0.0422 | 0.0292 | +44.3% | 6/34 | 6.2e-07 | maior (significativo) |
| HDy | 0.0431 | 0.0295 | +45.9% | 2/38 | 9.1e-11 | maior (significativo) |
| KDEyML | 0.0419 | 0.0283 | +47.9% | 7/33 | 1.6e-06 | maior (significativo) |
