# exp_058: relatório

Pasta `resultados`: 39 datasets, de 30 a 30 repetições por dataset. Unidade dos testes: o dataset (média das repetições). Wilcoxon pareado bilateral, Holm entre os quantificadores-base de cada tabela. Variação: AE médio da primeira coluna em relação ao da segunda; ganha/perde: em quantos datasets a primeira erra menos/mais.

## Batches de 100

### A. Calibração contra o quantificador bruto

**iso_soma × bruto**

| base | AE iso_soma | AE bruto | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0445 | 0.0707 | -37.0% | 34/5 | 3.1e-08 | menor (significativo) |
| PCC | 0.0398 | 0.0658 | -39.5% | 38/1 | 6.5e-11 | menor (significativo) |
| EMQ | 0.0351 | 0.0445 | -21.1% | 30/9 | 6.0e-06 | menor (significativo) |
| AC | 0.0448 | 0.0645 | -30.5% | 29/10 | 2.6e-05 | menor (significativo) |
| PACC | 0.0372 | 0.0494 | -24.7% | 28/11 | 3.1e-04 | menor (significativo) |
| FM | 0.0405 | 0.0544 | -25.6% | 29/10 | 9.4e-06 | menor (significativo) |
| MS | 0.0381 | 0.0597 | -36.1% | 29/10 | 5.0e-05 | menor (significativo) |
| MM | 0.0367 | 0.0488 | -24.7% | 28/11 | 6.9e-04 | menor (significativo) |
| HDy | 0.0372 | 0.0530 | -29.8% | 39/0 | 3.6e-11 | menor (significativo) |
| KDEyML | 0.0351 | 0.0526 | -33.2% | 24/15 | 6.9e-04 | menor (significativo) |

**iso_proj × bruto**

| base | AE iso_proj | AE bruto | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0443 | 0.0707 | -37.3% | 34/5 | 3.7e-08 | menor (significativo) |
| PCC | 0.0393 | 0.0658 | -40.2% | 38/1 | 6.5e-11 | menor (significativo) |
| EMQ | 0.0351 | 0.0445 | -21.2% | 31/8 | 7.0e-06 | menor (significativo) |
| AC | 0.0445 | 0.0645 | -31.0% | 29/10 | 4.1e-05 | menor (significativo) |
| PACC | 0.0371 | 0.0494 | -24.9% | 28/11 | 3.9e-04 | menor (significativo) |
| FM | 0.0403 | 0.0544 | -25.9% | 29/10 | 6.0e-06 | menor (significativo) |
| MS | 0.0381 | 0.0597 | -36.1% | 29/10 | 1.0e-04 | menor (significativo) |
| MM | 0.0367 | 0.0488 | -24.8% | 28/11 | 7.8e-04 | menor (significativo) |
| HDy | 0.0373 | 0.0530 | -29.6% | 39/0 | 3.6e-11 | menor (significativo) |
| KDEyML | 0.0350 | 0.0526 | -33.4% | 24/15 | 7.8e-04 | menor (significativo) |

**firat × bruto**

| base | AE firat | AE bruto | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0649 | 0.0707 | -8.2% | 22/16 | 4.1e-01 | sem diferença significativa |
| PCC | 0.0504 | 0.0658 | -23.4% | 25/14 | 8.8e-02 | sem diferença significativa |
| EMQ | 0.0505 | 0.0445 | +13.5% | 7/32 | 8.8e-05 | maior (significativo) |
| AC | 0.0697 | 0.0645 | +8.1% | 2/37 | 1.3e-07 | maior (significativo) |
| PACC | 0.0543 | 0.0494 | +10.0% | 1/38 | 1.8e-09 | maior (significativo) |
| FM | 0.0593 | 0.0544 | +8.9% | 0/39 | 3.6e-11 | maior (significativo) |
| MS | 0.0583 | 0.0597 | -2.3% | 12/25 | 8.4e-01 | sem diferença significativa |
| MM | 0.0538 | 0.0488 | +10.4% | 2/37 | 2.2e-07 | maior (significativo) |
| HDy | 0.0551 | 0.0530 | +4.1% | 19/20 | 8.4e-01 | sem diferença significativa |
| KDEyML | 0.0523 | 0.0526 | -0.5% | 10/29 | 8.4e-01 | sem diferença significativa |

**iso_firat × bruto**

| base | AE iso_firat | AE bruto | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0629 | 0.0707 | -11.1% | 21/18 | 6.3e-01 | sem diferença significativa |
| PCC | 0.0511 | 0.0658 | -22.4% | 26/13 | 9.9e-02 | sem diferença significativa |
| EMQ | 0.0491 | 0.0445 | +10.3% | 8/31 | 1.3e-03 | maior (significativo) |
| AC | 0.0660 | 0.0645 | +2.4% | 5/34 | 1.4e-03 | maior (significativo) |
| PACC | 0.0530 | 0.0494 | +7.3% | 2/37 | 6.3e-07 | maior (significativo) |
| FM | 0.0581 | 0.0544 | +6.7% | 2/37 | 3.2e-07 | maior (significativo) |
| MS | 0.0564 | 0.0597 | -5.5% | 16/23 | 1.0e+00 | sem diferença significativa |
| MM | 0.0526 | 0.0488 | +7.9% | 2/37 | 5.6e-06 | maior (significativo) |
| HDy | 0.0538 | 0.0530 | +1.7% | 20/19 | 1.0e+00 | sem diferença significativa |
| KDEyML | 0.0503 | 0.0526 | -4.4% | 11/28 | 1.0e+00 | sem diferença significativa |

### B. Normalização combinada contra isolada

**firat × iso_soma**

| base | AE firat | AE iso_soma | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0649 | 0.0445 | +45.8% | 8/31 | 2.8e-06 | maior (significativo) |
| PCC | 0.0504 | 0.0398 | +26.7% | 17/22 | 2.4e-02 | maior (significativo) |
| EMQ | 0.0505 | 0.0351 | +43.8% | 4/35 | 4.5e-09 | maior (significativo) |
| AC | 0.0697 | 0.0448 | +55.5% | 2/37 | 2.3e-10 | maior (significativo) |
| PACC | 0.0543 | 0.0372 | +46.1% | 2/37 | 7.2e-10 | maior (significativo) |
| FM | 0.0593 | 0.0405 | +46.3% | 2/37 | 4.8e-10 | maior (significativo) |
| MS | 0.0583 | 0.0381 | +52.8% | 2/37 | 2.3e-10 | maior (significativo) |
| MM | 0.0538 | 0.0367 | +46.6% | 3/36 | 2.5e-09 | maior (significativo) |
| HDy | 0.0551 | 0.0372 | +48.2% | 0/39 | 3.6e-11 | maior (significativo) |
| KDEyML | 0.0523 | 0.0351 | +49.0% | 4/35 | 2.2e-08 | maior (significativo) |

**iso_firat × iso_soma**

| base | AE iso_firat | AE iso_soma | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0629 | 0.0445 | +41.3% | 4/35 | 3.6e-08 | maior (significativo) |
| PCC | 0.0511 | 0.0398 | +28.3% | 15/24 | 6.0e-03 | maior (significativo) |
| EMQ | 0.0491 | 0.0351 | +39.8% | 2/37 | 7.6e-11 | maior (significativo) |
| AC | 0.0660 | 0.0448 | +47.3% | 0/39 | 3.6e-11 | maior (significativo) |
| PACC | 0.0530 | 0.0372 | +42.5% | 0/39 | 3.6e-11 | maior (significativo) |
| FM | 0.0581 | 0.0405 | +43.4% | 0/39 | 3.6e-11 | maior (significativo) |
| MS | 0.0564 | 0.0381 | +47.8% | 0/39 | 3.6e-11 | maior (significativo) |
| MM | 0.0526 | 0.0367 | +43.2% | 0/39 | 3.6e-11 | maior (significativo) |
| HDy | 0.0538 | 0.0372 | +44.7% | 0/39 | 3.6e-11 | maior (significativo) |
| KDEyML | 0.0503 | 0.0351 | +43.2% | 0/39 | 3.6e-11 | maior (significativo) |

### C. Controle: projeção no simplex contra divisão pela soma

| base | AE iso_proj | AE iso_soma | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0443 | 0.0445 | -0.5% | 27/11 | 3.2e-01 | sem diferença significativa |
| PCC | 0.0393 | 0.0398 | -1.2% | 27/12 | 6.2e-02 | sem diferença significativa |
| EMQ | 0.0351 | 0.0351 | -0.1% | 19/20 | 1.0e+00 | sem diferença significativa |
| AC | 0.0445 | 0.0448 | -0.8% | 26/13 | 5.9e-01 | sem diferença significativa |
| PACC | 0.0371 | 0.0372 | -0.2% | 18/21 | 1.0e+00 | sem diferença significativa |
| FM | 0.0403 | 0.0405 | -0.4% | 31/8 | 1.7e-03 | menor (significativo) |
| MS | 0.0381 | 0.0381 | -0.1% | 15/22 | 5.9e-01 | sem diferença significativa |
| MM | 0.0367 | 0.0367 | -0.1% | 18/21 | 1.0e+00 | sem diferença significativa |
| HDy | 0.0373 | 0.0372 | +0.3% | 15/24 | 6.6e-02 | sem diferença significativa |
| KDEyML | 0.0350 | 0.0351 | -0.3% | 19/20 | 1.0e+00 | sem diferença significativa |

## Batches de 500

### A. Calibração contra o quantificador bruto

**iso_soma × bruto**

| base | AE iso_soma | AE bruto | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0396 | 0.0676 | -41.4% | 36/3 | 6.9e-10 | menor (significativo) |
| PCC | 0.0359 | 0.0633 | -43.3% | 38/1 | 1.1e-09 | menor (significativo) |
| EMQ | 0.0287 | 0.0345 | -16.7% | 29/10 | 9.2e-03 | menor (significativo) |
| AC | 0.0388 | 0.0531 | -27.0% | 19/20 | 5.6e-02 | sem diferença significativa |
| PACC | 0.0307 | 0.0388 | -20.8% | 16/23 | 4.4e-01 | sem diferença significativa |
| FM | 0.0335 | 0.0434 | -22.7% | 23/16 | 6.5e-02 | sem diferença significativa |
| MS | 0.0317 | 0.0497 | -36.2% | 21/18 | 1.9e-01 | sem diferença significativa |
| MM | 0.0299 | 0.0379 | -21.1% | 15/24 | 4.4e-01 | sem diferença significativa |
| HDy | 0.0302 | 0.0388 | -22.1% | 32/7 | 8.4e-04 | menor (significativo) |
| KDEyML | 0.0290 | 0.0449 | -35.5% | 20/19 | 4.3e-02 | menor (significativo) |

**iso_proj × bruto**

| base | AE iso_proj | AE bruto | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0392 | 0.0676 | -41.9% | 36/3 | 6.9e-10 | menor (significativo) |
| PCC | 0.0352 | 0.0633 | -44.4% | 38/1 | 1.1e-09 | menor (significativo) |
| EMQ | 0.0288 | 0.0345 | -16.5% | 29/10 | 1.5e-02 | menor (significativo) |
| AC | 0.0386 | 0.0531 | -27.2% | 20/19 | 4.1e-02 | menor (significativo) |
| PACC | 0.0308 | 0.0388 | -20.6% | 17/22 | 4.3e-01 | sem diferença significativa |
| FM | 0.0335 | 0.0434 | -22.7% | 24/15 | 4.1e-02 | menor (significativo) |
| MS | 0.0318 | 0.0497 | -35.9% | 19/20 | 4.3e-01 | sem diferença significativa |
| MM | 0.0301 | 0.0379 | -20.8% | 15/24 | 4.3e-01 | sem diferença significativa |
| HDy | 0.0306 | 0.0388 | -21.2% | 31/8 | 2.3e-03 | menor (significativo) |
| KDEyML | 0.0290 | 0.0449 | -35.4% | 20/19 | 4.1e-02 | menor (significativo) |

**firat × bruto**

| base | AE firat | AE bruto | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0545 | 0.0676 | -19.3% | 27/11 | 3.4e-02 | menor (significativo) |
| PCC | 0.0409 | 0.0633 | -35.4% | 29/10 | 1.1e-02 | menor (significativo) |
| EMQ | 0.0399 | 0.0345 | +15.7% | 16/23 | 3.6e-02 | maior (significativo) |
| AC | 0.0583 | 0.0531 | +9.9% | 2/37 | 8.9e-09 | maior (significativo) |
| PACC | 0.0438 | 0.0388 | +12.7% | 0/39 | 3.6e-11 | maior (significativo) |
| FM | 0.0482 | 0.0434 | +11.1% | 1/38 | 6.5e-11 | maior (significativo) |
| MS | 0.0477 | 0.0497 | -3.9% | 6/31 | 3.6e-02 | menor (significativo) |
| MM | 0.0433 | 0.0379 | +14.1% | 1/38 | 9.5e-08 | maior (significativo) |
| HDy | 0.0441 | 0.0388 | +13.7% | 15/24 | 3.4e-02 | maior (significativo) |
| KDEyML | 0.0429 | 0.0449 | -4.4% | 12/27 | 7.4e-01 | sem diferença significativa |

**iso_firat × bruto**

| base | AE iso_firat | AE bruto | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0531 | 0.0676 | -21.4% | 27/12 | 3.3e-02 | menor (significativo) |
| PCC | 0.0430 | 0.0633 | -32.1% | 27/12 | 3.3e-02 | menor (significativo) |
| EMQ | 0.0391 | 0.0345 | +13.4% | 16/23 | 3.8e-02 | maior (significativo) |
| AC | 0.0560 | 0.0531 | +5.5% | 3/36 | 8.7e-05 | maior (significativo) |
| PACC | 0.0428 | 0.0388 | +10.2% | 1/38 | 1.4e-07 | maior (significativo) |
| FM | 0.0474 | 0.0434 | +9.4% | 2/37 | 8.6e-08 | maior (significativo) |
| MS | 0.0469 | 0.0497 | -5.5% | 8/31 | 1.6e-01 | sem diferença significativa |
| MM | 0.0425 | 0.0379 | +12.2% | 1/38 | 1.7e-07 | maior (significativo) |
| HDy | 0.0439 | 0.0388 | +13.1% | 13/26 | 3.3e-02 | maior (significativo) |
| KDEyML | 0.0426 | 0.0449 | -5.2% | 12/27 | 8.1e-01 | sem diferença significativa |

### B. Normalização combinada contra isolada

**firat × iso_soma**

| base | AE firat | AE iso_soma | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0545 | 0.0396 | +37.7% | 14/25 | 2.4e-03 | maior (significativo) |
| PCC | 0.0409 | 0.0359 | +13.9% | 20/19 | 6.7e-01 | sem diferença significativa |
| EMQ | 0.0399 | 0.0287 | +38.9% | 11/28 | 9.7e-05 | maior (significativo) |
| AC | 0.0583 | 0.0388 | +50.4% | 6/33 | 1.1e-07 | maior (significativo) |
| PACC | 0.0438 | 0.0307 | +42.3% | 6/33 | 6.3e-07 | maior (significativo) |
| FM | 0.0482 | 0.0335 | +43.6% | 3/36 | 6.8e-09 | maior (significativo) |
| MS | 0.0477 | 0.0317 | +50.5% | 6/33 | 6.3e-07 | maior (significativo) |
| MM | 0.0433 | 0.0299 | +44.7% | 6/33 | 6.5e-07 | maior (significativo) |
| HDy | 0.0441 | 0.0302 | +46.0% | 2/37 | 1.8e-10 | maior (significativo) |
| KDEyML | 0.0429 | 0.0290 | +48.2% | 7/32 | 1.8e-06 | maior (significativo) |

**iso_firat × iso_soma**

| base | AE iso_firat | AE iso_soma | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0531 | 0.0396 | +34.2% | 12/27 | 7.8e-04 | maior (significativo) |
| PCC | 0.0430 | 0.0359 | +19.7% | 19/20 | 1.4e-01 | sem diferença significativa |
| EMQ | 0.0391 | 0.0287 | +36.2% | 6/33 | 8.7e-07 | maior (significativo) |
| AC | 0.0560 | 0.0388 | +44.4% | 0/39 | 3.6e-11 | maior (significativo) |
| PACC | 0.0428 | 0.0307 | +39.1% | 1/38 | 4.4e-11 | maior (significativo) |
| FM | 0.0474 | 0.0335 | +41.5% | 1/38 | 4.4e-11 | maior (significativo) |
| MS | 0.0469 | 0.0317 | +48.0% | 0/39 | 3.6e-11 | maior (significativo) |
| MM | 0.0425 | 0.0299 | +42.2% | 0/39 | 3.6e-11 | maior (significativo) |
| HDy | 0.0439 | 0.0302 | +45.2% | 0/39 | 3.6e-11 | maior (significativo) |
| KDEyML | 0.0426 | 0.0290 | +46.9% | 1/38 | 3.7e-09 | maior (significativo) |

### C. Controle: projeção no simplex contra divisão pela soma

| base | AE iso_proj | AE iso_soma | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0392 | 0.0396 | -0.9% | 20/18 | 5.3e-01 | sem diferença significativa |
| PCC | 0.0352 | 0.0359 | -2.0% | 19/20 | 1.8e-01 | sem diferença significativa |
| EMQ | 0.0288 | 0.0287 | +0.3% | 9/30 | 3.7e-02 | maior (significativo) |
| AC | 0.0386 | 0.0388 | -0.3% | 12/27 | 2.9e-01 | sem diferença significativa |
| PACC | 0.0308 | 0.0307 | +0.2% | 4/35 | 3.7e-05 | maior (significativo) |
| FM | 0.0335 | 0.0335 | -0.0% | 18/21 | 5.6e-01 | sem diferença significativa |
| MS | 0.0318 | 0.0317 | +0.4% | 1/36 | 1.6e-05 | maior (significativo) |
| MM | 0.0301 | 0.0299 | +0.5% | 2/37 | 7.1e-07 | maior (significativo) |
| HDy | 0.0306 | 0.0302 | +1.2% | 1/38 | 1.1e-10 | maior (significativo) |
| KDEyML | 0.0290 | 0.0290 | +0.2% | 7/32 | 1.2e-02 | maior (significativo) |
