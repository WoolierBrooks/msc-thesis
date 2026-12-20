# exp_061: calibração em dois estágios — relatório

40 datasets, de 30 a 30 repetições por dataset, 10 quantificadores-base. Unidade dos testes: o dataset (média das repetições). Wilcoxon pareado bilateral, Holm entre os quantificadores-base de cada tabela, α = 0,05. Variação: AE médio da primeira variante em relação ao da segunda; ganha/perde: em quantos datasets a primeira erra menos/mais.

Conferências (1200 tarefas): diferença máxima por batch das referências recalculadas contra o exp_059 e o exp_060: bruto 0.0e+00, iso_soma 0.0e+00, iso_l1_soma 0.0e+00, firat 0.0e+00, lin_conj 0.0e+00. Restrição do simplex (FISTA): no máximo 50000 iterações, 1424 ajustes sem convergir. Tarefa mais lenta: 9.2 min.

## Resumo: em quantos dos 10 quantificadores cada variante erra menos / mais (diferença significativa) / sem diferença significativa

| variante | batch | × sem calibração | × isotônica L1 + soma | × o próprio primeiro estágio |
|---|---|---|---|---|
| Firat → isotônica | 100 | 10 / 0 / 0 | 1 / 8 / 1 | 10 / 0 / 0 |
| Firat → isotônica | 500 | 2 / 0 / 8 | 1 / 8 / 1 | 10 / 0 / 0 |
| linear direta → isotônica | 100 | 10 / 0 / 0 | 1 / 1 / 8 | 1 / 0 / 9 |
| linear direta → isotônica | 500 | 4 / 0 / 6 | 1 / 2 / 7 | 0 / 0 / 10 |
| linear direta com simplex | 100 | 10 / 0 / 0 | 0 / 2 / 8 | — |
| linear direta com simplex | 500 | 7 / 0 / 3 | 0 / 2 / 8 | — |
| linear com simplex → isotônica | 100 | 10 / 0 / 0 | 0 / 2 / 8 | 2 / 1 / 7 |
| linear com simplex → isotônica | 500 | 4 / 0 / 6 | 0 / 2 / 8 | 2 / 3 / 5 |

## Destaques por comparação

Para cada comparação e tamanho de batch: em quantos quantificadores a primeira variante erra menos ou mais com diferença significativa, em quantos não há diferença significativa, e a faixa da variação do AE médio (com * as significativas).

- **Firat e depois isotônica, contra o Firat sozinho (o pedido da reunião de 16/12)**
  - batch 100: menor em 10, maior em 0, sem diferença significativa em 0; CC -30,1%*, PCC -25,6%*, EMQ -28,6%*, AC -33,7%*, PACC -29,8%*, FM -29,9%*, MS -32,0%*, MM -30,0%*, HDy -30,3%*, KDEyML -31,5%*
  - batch 500: menor em 10, maior em 0, sem diferença significativa em 0; CC -27,9%*, PCC -23,3%*, EMQ -25,5%*, AC -30,7%*, PACC -26,8%*, FM -27,5%*, MS -30,2%*, MM -27,9%*, HDy -28,3%*, KDEyML -30,5%*
- **Firat e depois isotônica, contra a isotônica por classe + soma**
  - batch 100: menor em 1, maior em 8, sem diferença significativa em 1; CC +0,3%, PCC -6,3%*, EMQ +2,4%*, AC +2,5%*, PACC +2,6%*, FM +2,5%*, MS +2,7%*, MM +2,5%*, HDy +3,0%*, KDEyML +2,1%*
  - batch 500: menor em 1, maior em 8, sem diferença significativa em 1; CC -2,1%, PCC -13,0%*, EMQ +3,1%*, AC +3,8%*, PACC +4,3%*, FM +3,9%*, MS +4,1%*, MM +4,2%*, HDy +4,5%*, KDEyML +3,1%*
- **Linear direta e depois isotônica, contra a linear direta sozinha (exp_060)**
  - batch 100: menor em 1, maior em 0, sem diferença significativa em 9; CC -0,8%, PCC -0,9%*, EMQ -0,1%, AC +0,1%, PACC +0,2%, FM -0,1%, MS +0,4%, MM +0,3%, HDy -0,4%, KDEyML +0,2%
  - batch 500: menor em 0, maior em 0, sem diferença significativa em 10; CC -0,6%, PCC -1,1%, EMQ -0,3%, AC +0,4%, PACC +0,5%, FM +0,2%, MS +0,9%, MM +0,0%, HDy -1,6%, KDEyML -0,2%
- **Linear direta e depois isotônica, contra a isotônica por classe + soma**
  - batch 100: menor em 1, maior em 1, sem diferença significativa em 8; CC -2,5%, PCC -7,8%*, EMQ -0,4%, AC -2,1%, PACC -0,3%, FM -0,5%, MS +0,6%*, MM -0,2%, HDy +0,3%, KDEyML -1,0%
  - batch 500: menor em 1, maior em 2, sem diferença significativa em 7; CC -3,4%, PCC -13,1%*, EMQ +1,3%, AC -0,4%, PACC +1,8%*, FM +1,3%, MS +2,7%*, MM +2,1%, HDy +2,5%, KDEyML +0,7%
- **Linear direta com restrição do simplex, contra a com renormalização (exp_060)**
  - batch 100: menor em 6, maior em 4, sem diferença significativa em 0; CC +15,9%*, PCC +45,6%*, EMQ -0,1%*, AC -0,0%*, PACC -0,6%*, FM -0,7%*, MS -0,3%*, MM -0,2%*, HDy +0,9%*, KDEyML +0,5%*
  - batch 500: menor em 8, maior em 2, sem diferença significativa em 0; CC +27,3%*, PCC +68,3%*, EMQ -1,9%*, AC -1,3%*, PACC -2,1%*, FM -2,2%*, MS -1,8%*, MM -1,6%*, HDy -1,9%*, KDEyML -0,7%*
- **Linear direta com restrição do simplex, contra a isotônica por classe + soma**
  - batch 100: menor em 0, maior em 2, sem diferença significativa em 8; CC +13,9%*, PCC +35,5%*, EMQ -0,4%, AC -2,2%, PACC -1,1%, FM -1,2%, MS -0,0%, MM -0,7%, HDy +1,5%, KDEyML -0,7%
  - batch 500: menor em 0, maior em 2, sem diferença significativa em 8; CC +23,7%*, PCC +47,7%*, EMQ -0,3%, AC -2,1%, PACC -0,9%, FM -1,1%, MS -0,0%, MM +0,4%, HDy +2,2%, KDEyML +0,3%
- **Restrição do simplex e depois isotônica, contra a restrição sozinha**
  - batch 100: menor em 2, maior em 1, sem diferença significativa em 7; CC -11,4%*, PCC -22,5%*, EMQ -0,0%, AC +0,0%, PACC +0,6%, FM +0,5%, MS +0,4%, MM +0,2%*, HDy -1,6%, KDEyML -0,5%
  - batch 500: menor em 2, maior em 3, sem diferença significativa em 5; CC -16,6%*, PCC -27,3%*, EMQ +1,1%, AC +1,2%, PACC +2,0%*, FM +1,8%, MS +1,8%*, MM +0,7%*, HDy -1,3%, KDEyML -0,4%
- **Restrição do simplex e depois isotônica, contra a isotônica por classe + soma**
  - batch 100: menor em 0, maior em 2, sem diferença significativa em 8; CC +0,9%, PCC +5,1%*, EMQ -0,4%, AC -2,1%, PACC -0,6%, FM -0,7%, MS +0,4%*, MM -0,5%, HDy -0,1%, KDEyML -1,2%
  - batch 500: menor em 0, maior em 2, sem diferença significativa em 8; CC +3,2%, PCC +7,4%*, EMQ +0,7%, AC -0,9%, PACC +1,1%, FM +0,7%, MS +1,8%*, MM +1,1%, HDy +0,9%, KDEyML -0,1%
- **Referência: linear direta sozinha (exp_060) contra a isotônica L1 + soma**
  - batch 100: menor em 1, maior em 0, sem diferença significativa em 9; CC -1,7%, PCC -6,9%*, EMQ -0,2%, AC -2,1%, PACC -0,6%, FM -0,5%, MS +0,3%, MM -0,5%, HDy +0,7%, KDEyML -1,2%
  - batch 500: menor em 1, maior em 2, sem diferença significativa em 7; CC -2,8%, PCC -12,2%*, EMQ +1,6%, AC -0,8%, PACC +1,2%, FM +1,1%, MS +1,8%*, MM +2,1%, HDy +4,2%*, KDEyML +1,0%
- **Referência: isotônica L1 + soma contra o sem calibração**
  - batch 100: menor em 10, maior em 0, sem diferença significativa em 0; CC -36,8%*, PCC -39,1%*, EMQ -20,9%*, AC -30,6%*, PACC -24,7%*, FM -25,5%*, MS -36,2%*, MM -24,7%*, HDy -29,7%*, KDEyML -33,3%*
  - batch 500: menor em 7, maior em 0, sem diferença significativa em 3; CC -41,2%*, PCC -43,0%*, EMQ -16,4%*, AC -27,1%*, PACC -20,9%, FM -22,5%*, MS -36,5%, MM -21,3%, HDy -22,1%*, KDEyML -35,7%*
- **Referência: isotônica L1 contra L2 (exp_059, recalculado)**
  - batch 100: menor em 0, maior em 0, sem diferença significativa em 10; CC +0,2%, PCC +0,6%, EMQ +0,3%, AC -0,3%, PACC -0,1%, FM -0,0%, MS -0,2%, MM -0,1%, HDy +0,2%, KDEyML -0,2%
  - batch 500: menor em 0, maior em 0, sem diferença significativa em 10; CC +0,3%, PCC +0,4%, EMQ +0,3%, AC -0,3%, PACC -0,2%, FM +0,1%, MS -0,5%, MM -0,3%, HDy +0,1%, KDEyML -0,3%

## Batches de 100

### Firat e depois isotônica, contra o Firat sozinho (o pedido da reunião de 16/12) (firat_iso × firat)

| base | AE firat_iso | AE firat | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0437 | 0.0626 | -30.1% | 38/2 | 9.1e-11 | menor (significativo) |
| PCC | 0.0367 | 0.0492 | -25.6% | 38/2 | 3.4e-09 | menor (significativo) |
| EMQ | 0.0352 | 0.0493 | -28.6% | 36/4 | 7.0e-10 | menor (significativo) |
| AC | 0.0448 | 0.0676 | -33.7% | 38/2 | 2.8e-10 | menor (significativo) |
| PACC | 0.0373 | 0.0531 | -29.8% | 36/4 | 1.1e-08 | menor (significativo) |
| FM | 0.0406 | 0.0579 | -29.9% | 36/4 | 7.8e-09 | menor (significativo) |
| MS | 0.0382 | 0.0562 | -32.0% | 37/3 | 5.8e-09 | menor (significativo) |
| MM | 0.0367 | 0.0525 | -30.0% | 36/4 | 1.1e-08 | menor (significativo) |
| HDy | 0.0375 | 0.0538 | -30.3% | 38/2 | 9.1e-11 | menor (significativo) |
| KDEyML | 0.0350 | 0.0510 | -31.5% | 35/5 | 1.1e-08 | menor (significativo) |

### Firat e depois isotônica, contra a isotônica por classe + soma (firat_iso × iso_l1_soma)

| base | AE firat_iso | AE iso_l1_soma | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0437 | 0.0436 | +0.3% | 20/20 | 8.1e-01 | sem diferença significativa |
| PCC | 0.0367 | 0.0391 | -6.3% | 31/9 | 5.6e-04 | menor (significativo) |
| EMQ | 0.0352 | 0.0344 | +2.4% | 6/34 | 7.3e-06 | maior (significativo) |
| AC | 0.0448 | 0.0437 | +2.5% | 1/39 | 5.5e-11 | maior (significativo) |
| PACC | 0.0373 | 0.0363 | +2.6% | 1/39 | 6.3e-10 | maior (significativo) |
| FM | 0.0406 | 0.0397 | +2.5% | 2/38 | 1.7e-07 | maior (significativo) |
| MS | 0.0382 | 0.0372 | +2.7% | 1/39 | 7.0e-10 | maior (significativo) |
| MM | 0.0367 | 0.0358 | +2.5% | 1/39 | 1.6e-10 | maior (significativo) |
| HDy | 0.0375 | 0.0364 | +3.0% | 5/35 | 1.2e-08 | maior (significativo) |
| KDEyML | 0.0350 | 0.0343 | +2.1% | 3/37 | 2.0e-07 | maior (significativo) |

### Linear direta e depois isotônica, contra a linear direta sozinha (exp_060) (lin_iso × lin_conj)

| base | AE lin_iso | AE lin_conj | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0425 | 0.0429 | -0.8% | 25/15 | 1.5e-01 | sem diferença significativa |
| PCC | 0.0361 | 0.0364 | -0.9% | 27/13 | 4.4e-02 | menor (significativo) |
| EMQ | 0.0343 | 0.0343 | -0.1% | 19/21 | 1.0e+00 | sem diferença significativa |
| AC | 0.0428 | 0.0428 | +0.1% | 15/25 | 1.0e+00 | sem diferença significativa |
| PACC | 0.0362 | 0.0361 | +0.2% | 18/22 | 1.0e+00 | sem diferença significativa |
| FM | 0.0394 | 0.0395 | -0.1% | 18/22 | 1.0e+00 | sem diferença significativa |
| MS | 0.0374 | 0.0373 | +0.4% | 18/22 | 1.0e+00 | sem diferença significativa |
| MM | 0.0358 | 0.0356 | +0.3% | 13/27 | 3.6e-01 | sem diferença significativa |
| HDy | 0.0365 | 0.0367 | -0.4% | 25/15 | 1.0e+00 | sem diferença significativa |
| KDEyML | 0.0339 | 0.0339 | +0.2% | 15/25 | 1.0e+00 | sem diferença significativa |

### Linear direta e depois isotônica, contra a isotônica por classe + soma (lin_iso × iso_l1_soma)

| base | AE lin_iso | AE iso_l1_soma | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0425 | 0.0436 | -2.5% | 22/18 | 7.8e-02 | sem diferença significativa |
| PCC | 0.0361 | 0.0391 | -7.8% | 28/12 | 2.1e-04 | menor (significativo) |
| EMQ | 0.0343 | 0.0344 | -0.4% | 18/22 | 1.0e+00 | sem diferença significativa |
| AC | 0.0428 | 0.0437 | -2.1% | 15/25 | 1.0e+00 | sem diferença significativa |
| PACC | 0.0362 | 0.0363 | -0.3% | 13/27 | 1.0e+00 | sem diferença significativa |
| FM | 0.0394 | 0.0397 | -0.5% | 19/21 | 1.0e+00 | sem diferença significativa |
| MS | 0.0374 | 0.0372 | +0.6% | 8/32 | 2.4e-03 | maior (significativo) |
| MM | 0.0358 | 0.0358 | -0.2% | 13/27 | 1.0e+00 | sem diferença significativa |
| HDy | 0.0365 | 0.0364 | +0.3% | 9/31 | 1.8e-01 | sem diferença significativa |
| KDEyML | 0.0339 | 0.0343 | -1.0% | 19/21 | 1.0e+00 | sem diferença significativa |

### Linear direta com restrição do simplex, contra a com renormalização (exp_060) (lin_simplex × lin_conj)

| base | AE lin_simplex | AE lin_conj | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0497 | 0.0429 | +15.9% | 11/28 | 1.4e-03 | maior (significativo) |
| PCC | 0.0530 | 0.0364 | +45.6% | 9/31 | 8.7e-06 | maior (significativo) |
| EMQ | 0.0343 | 0.0343 | -0.1% | 28/12 | 1.0e-02 | menor (significativo) |
| AC | 0.0427 | 0.0428 | -0.0% | 32/7 | 1.7e-03 | menor (significativo) |
| PACC | 0.0359 | 0.0361 | -0.6% | 35/4 | 4.6e-05 | menor (significativo) |
| FM | 0.0392 | 0.0395 | -0.7% | 34/5 | 1.1e-04 | menor (significativo) |
| MS | 0.0372 | 0.0373 | -0.3% | 33/5 | 1.4e-03 | menor (significativo) |
| MM | 0.0356 | 0.0356 | -0.2% | 35/5 | 1.4e-05 | menor (significativo) |
| HDy | 0.0370 | 0.0367 | +0.9% | 27/13 | 4.5e-02 | maior (significativo) |
| KDEyML | 0.0340 | 0.0339 | +0.5% | 33/7 | 4.3e-04 | maior (significativo) |

### Linear direta com restrição do simplex, contra a isotônica por classe + soma (lin_simplex × iso_l1_soma)

| base | AE lin_simplex | AE iso_l1_soma | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0497 | 0.0436 | +13.9% | 11/29 | 8.5e-03 | maior (significativo) |
| PCC | 0.0530 | 0.0391 | +35.5% | 7/33 | 5.1e-07 | maior (significativo) |
| EMQ | 0.0343 | 0.0344 | -0.4% | 22/18 | 1.0e+00 | sem diferença significativa |
| AC | 0.0427 | 0.0437 | -2.2% | 24/16 | 2.1e-01 | sem diferença significativa |
| PACC | 0.0359 | 0.0363 | -1.1% | 21/19 | 1.0e+00 | sem diferença significativa |
| FM | 0.0392 | 0.0397 | -1.2% | 27/13 | 2.2e-01 | sem diferença significativa |
| MS | 0.0372 | 0.0372 | -0.0% | 18/22 | 1.0e+00 | sem diferença significativa |
| MM | 0.0356 | 0.0358 | -0.7% | 27/13 | 2.9e-01 | sem diferença significativa |
| HDy | 0.0370 | 0.0364 | +1.5% | 16/24 | 1.0e+00 | sem diferença significativa |
| KDEyML | 0.0340 | 0.0343 | -0.7% | 25/15 | 3.9e-01 | sem diferença significativa |

### Restrição do simplex e depois isotônica, contra a restrição sozinha (lin_simplex_iso × lin_simplex)

| base | AE lin_simplex_iso | AE lin_simplex | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0440 | 0.0497 | -11.4% | 30/10 | 9.4e-05 | menor (significativo) |
| PCC | 0.0411 | 0.0530 | -22.5% | 32/8 | 9.2e-07 | menor (significativo) |
| EMQ | 0.0343 | 0.0343 | -0.0% | 15/25 | 8.4e-01 | sem diferença significativa |
| AC | 0.0428 | 0.0427 | +0.0% | 14/26 | 2.9e-01 | sem diferença significativa |
| PACC | 0.0361 | 0.0359 | +0.6% | 13/27 | 2.1e-01 | sem diferença significativa |
| FM | 0.0394 | 0.0392 | +0.5% | 14/26 | 2.7e-01 | sem diferença significativa |
| MS | 0.0373 | 0.0372 | +0.4% | 14/26 | 2.7e-01 | sem diferença significativa |
| MM | 0.0357 | 0.0356 | +0.2% | 12/28 | 4.9e-02 | maior (significativo) |
| HDy | 0.0364 | 0.0370 | -1.6% | 19/21 | 8.9e-01 | sem diferença significativa |
| KDEyML | 0.0339 | 0.0340 | -0.5% | 13/27 | 1.2e-01 | sem diferença significativa |

### Restrição do simplex e depois isotônica, contra a isotônica por classe + soma (lin_simplex_iso × iso_l1_soma)

| base | AE lin_simplex_iso | AE iso_l1_soma | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0440 | 0.0436 | +0.9% | 11/29 | 7.6e-01 | sem diferença significativa |
| PCC | 0.0411 | 0.0391 | +5.1% | 12/28 | 1.2e-02 | maior (significativo) |
| EMQ | 0.0343 | 0.0344 | -0.4% | 19/21 | 1.0e+00 | sem diferença significativa |
| AC | 0.0428 | 0.0437 | -2.1% | 21/19 | 1.0e+00 | sem diferença significativa |
| PACC | 0.0361 | 0.0363 | -0.6% | 14/26 | 1.0e+00 | sem diferença significativa |
| FM | 0.0394 | 0.0397 | -0.7% | 19/21 | 1.0e+00 | sem diferença significativa |
| MS | 0.0373 | 0.0372 | +0.4% | 10/30 | 1.5e-02 | maior (significativo) |
| MM | 0.0357 | 0.0358 | -0.5% | 18/22 | 1.0e+00 | sem diferença significativa |
| HDy | 0.0364 | 0.0364 | -0.1% | 9/31 | 3.7e-01 | sem diferença significativa |
| KDEyML | 0.0339 | 0.0343 | -1.2% | 22/18 | 1.0e+00 | sem diferença significativa |

### Referência: linear direta sozinha (exp_060) contra a isotônica L1 + soma (lin_conj × iso_l1_soma)

| base | AE lin_conj | AE iso_l1_soma | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0429 | 0.0436 | -1.7% | 22/18 | 7.1e-01 | sem diferença significativa |
| PCC | 0.0364 | 0.0391 | -6.9% | 27/13 | 3.8e-03 | menor (significativo) |
| EMQ | 0.0343 | 0.0344 | -0.2% | 19/21 | 1.0e+00 | sem diferença significativa |
| AC | 0.0428 | 0.0437 | -2.1% | 23/17 | 1.0e+00 | sem diferença significativa |
| PACC | 0.0361 | 0.0363 | -0.6% | 16/24 | 1.0e+00 | sem diferença significativa |
| FM | 0.0395 | 0.0397 | -0.5% | 17/23 | 1.0e+00 | sem diferença significativa |
| MS | 0.0373 | 0.0372 | +0.3% | 15/25 | 7.8e-01 | sem diferença significativa |
| MM | 0.0356 | 0.0358 | -0.5% | 20/20 | 1.0e+00 | sem diferença significativa |
| HDy | 0.0367 | 0.0364 | +0.7% | 9/31 | 1.4e-01 | sem diferença significativa |
| KDEyML | 0.0339 | 0.0343 | -1.2% | 19/21 | 1.0e+00 | sem diferença significativa |

### Referência: isotônica L1 + soma contra o sem calibração (iso_l1_soma × bruto)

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

### Referência: isotônica L1 contra L2 (exp_059, recalculado) (iso_l1_soma × iso_soma)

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

## Batches de 500

### Firat e depois isotônica, contra o Firat sozinho (o pedido da reunião de 16/12) (firat_iso × firat)

| base | AE firat_iso | AE firat | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0379 | 0.0526 | -27.9% | 32/8 | 1.5e-05 | menor (significativo) |
| PCC | 0.0306 | 0.0399 | -23.3% | 29/11 | 1.9e-04 | menor (significativo) |
| EMQ | 0.0290 | 0.0389 | -25.5% | 29/11 | 9.3e-04 | menor (significativo) |
| AC | 0.0392 | 0.0566 | -30.7% | 28/12 | 2.1e-04 | menor (significativo) |
| PACC | 0.0313 | 0.0427 | -26.8% | 27/13 | 9.1e-04 | menor (significativo) |
| FM | 0.0341 | 0.0471 | -27.5% | 28/12 | 2.5e-04 | menor (significativo) |
| MS | 0.0321 | 0.0459 | -30.2% | 26/14 | 9.3e-04 | menor (significativo) |
| MM | 0.0304 | 0.0422 | -27.9% | 28/12 | 9.3e-04 | menor (significativo) |
| HDy | 0.0309 | 0.0431 | -28.3% | 27/13 | 1.9e-04 | menor (significativo) |
| KDEyML | 0.0291 | 0.0419 | -30.5% | 26/14 | 9.3e-04 | menor (significativo) |

### Firat e depois isotônica, contra a isotônica por classe + soma (firat_iso × iso_l1_soma)

| base | AE firat_iso | AE iso_l1_soma | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0379 | 0.0388 | -2.1% | 20/20 | 2.4e-01 | sem diferença significativa |
| PCC | 0.0306 | 0.0352 | -13.0% | 28/12 | 2.5e-04 | menor (significativo) |
| EMQ | 0.0290 | 0.0281 | +3.1% | 11/29 | 9.6e-04 | maior (significativo) |
| AC | 0.0392 | 0.0378 | +3.8% | 1/39 | 1.8e-08 | maior (significativo) |
| PACC | 0.0313 | 0.0300 | +4.3% | 1/39 | 4.1e-09 | maior (significativo) |
| FM | 0.0341 | 0.0328 | +3.9% | 3/37 | 5.8e-07 | maior (significativo) |
| MS | 0.0321 | 0.0308 | +4.1% | 1/39 | 2.5e-10 | maior (significativo) |
| MM | 0.0304 | 0.0291 | +4.2% | 2/38 | 3.0e-08 | maior (significativo) |
| HDy | 0.0309 | 0.0296 | +4.5% | 5/35 | 3.0e-07 | maior (significativo) |
| KDEyML | 0.0291 | 0.0282 | +3.1% | 4/36 | 1.4e-06 | maior (significativo) |

### Linear direta e depois isotônica, contra a linear direta sozinha (exp_060) (lin_iso × lin_conj)

| base | AE lin_iso | AE lin_conj | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0374 | 0.0377 | -0.6% | 16/24 | 1.0e+00 | sem diferença significativa |
| PCC | 0.0306 | 0.0309 | -1.1% | 19/21 | 1.0e+00 | sem diferença significativa |
| EMQ | 0.0285 | 0.0286 | -0.3% | 13/27 | 1.0e+00 | sem diferença significativa |
| AC | 0.0376 | 0.0374 | +0.4% | 11/29 | 1.0e+00 | sem diferença significativa |
| PACC | 0.0305 | 0.0303 | +0.5% | 13/27 | 1.0e+00 | sem diferença significativa |
| FM | 0.0333 | 0.0332 | +0.2% | 17/23 | 1.0e+00 | sem diferença significativa |
| MS | 0.0316 | 0.0314 | +0.9% | 11/29 | 2.2e-01 | sem diferença significativa |
| MM | 0.0297 | 0.0297 | +0.0% | 15/25 | 1.0e+00 | sem diferença significativa |
| HDy | 0.0303 | 0.0308 | -1.6% | 16/24 | 1.0e+00 | sem diferença significativa |
| KDEyML | 0.0284 | 0.0285 | -0.2% | 11/29 | 8.0e-01 | sem diferença significativa |

### Linear direta e depois isotônica, contra a isotônica por classe + soma (lin_iso × iso_l1_soma)

| base | AE lin_iso | AE iso_l1_soma | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0374 | 0.0388 | -3.4% | 23/17 | 7.5e-02 | sem diferença significativa |
| PCC | 0.0306 | 0.0352 | -13.1% | 28/12 | 6.0e-04 | menor (significativo) |
| EMQ | 0.0285 | 0.0281 | +1.3% | 15/25 | 3.9e-01 | sem diferença significativa |
| AC | 0.0376 | 0.0378 | -0.4% | 10/30 | 3.9e-01 | sem diferença significativa |
| PACC | 0.0305 | 0.0300 | +1.8% | 8/32 | 4.3e-02 | maior (significativo) |
| FM | 0.0333 | 0.0328 | +1.3% | 12/28 | 3.9e-01 | sem diferença significativa |
| MS | 0.0316 | 0.0308 | +2.7% | 2/38 | 2.5e-06 | maior (significativo) |
| MM | 0.0297 | 0.0291 | +2.1% | 8/32 | 5.1e-02 | sem diferença significativa |
| HDy | 0.0303 | 0.0296 | +2.5% | 12/28 | 1.0e-01 | sem diferença significativa |
| KDEyML | 0.0284 | 0.0282 | +0.7% | 12/28 | 2.3e-01 | sem diferença significativa |

### Linear direta com restrição do simplex, contra a com renormalização (exp_060) (lin_simplex × lin_conj)

| base | AE lin_simplex | AE lin_conj | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0480 | 0.0377 | +27.3% | 9/30 | 1.2e-04 | maior (significativo) |
| PCC | 0.0520 | 0.0309 | +68.3% | 10/30 | 1.5e-05 | maior (significativo) |
| EMQ | 0.0280 | 0.0286 | -1.9% | 32/8 | 1.4e-03 | menor (significativo) |
| AC | 0.0370 | 0.0374 | -1.3% | 36/3 | 3.5e-05 | menor (significativo) |
| PACC | 0.0297 | 0.0303 | -2.1% | 39/1 | 7.8e-10 | menor (significativo) |
| FM | 0.0325 | 0.0332 | -2.2% | 39/1 | 1.4e-09 | menor (significativo) |
| MS | 0.0308 | 0.0314 | -1.8% | 36/2 | 9.9e-06 | menor (significativo) |
| MM | 0.0293 | 0.0297 | -1.6% | 39/1 | 1.3e-07 | menor (significativo) |
| HDy | 0.0302 | 0.0308 | -1.9% | 34/6 | 1.5e-05 | menor (significativo) |
| KDEyML | 0.0283 | 0.0285 | -0.7% | 37/3 | 9.9e-06 | menor (significativo) |

### Linear direta com restrição do simplex, contra a isotônica por classe + soma (lin_simplex × iso_l1_soma)

| base | AE lin_simplex | AE iso_l1_soma | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0480 | 0.0388 | +23.7% | 10/30 | 2.6e-04 | maior (significativo) |
| PCC | 0.0520 | 0.0352 | +47.7% | 7/33 | 7.8e-08 | maior (significativo) |
| EMQ | 0.0280 | 0.0281 | -0.3% | 25/15 | 6.8e-01 | sem diferença significativa |
| AC | 0.0370 | 0.0378 | -2.1% | 28/12 | 3.1e-01 | sem diferença significativa |
| PACC | 0.0297 | 0.0300 | -0.9% | 27/13 | 6.8e-01 | sem diferença significativa |
| FM | 0.0325 | 0.0328 | -1.1% | 29/11 | 4.6e-01 | sem diferença significativa |
| MS | 0.0308 | 0.0308 | -0.0% | 25/15 | 1.0e+00 | sem diferença significativa |
| MM | 0.0293 | 0.0291 | +0.4% | 28/12 | 4.6e-01 | sem diferença significativa |
| HDy | 0.0302 | 0.0296 | +2.2% | 21/19 | 1.0e+00 | sem diferença significativa |
| KDEyML | 0.0283 | 0.0282 | +0.3% | 28/12 | 6.8e-01 | sem diferença significativa |

### Restrição do simplex e depois isotônica, contra a restrição sozinha (lin_simplex_iso × lin_simplex)

| base | AE lin_simplex_iso | AE lin_simplex | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0400 | 0.0480 | -16.6% | 31/9 | 1.7e-05 | menor (significativo) |
| PCC | 0.0378 | 0.0520 | -27.3% | 32/8 | 8.2e-07 | menor (significativo) |
| EMQ | 0.0283 | 0.0280 | +1.1% | 13/27 | 1.1e-01 | sem diferença significativa |
| AC | 0.0374 | 0.0370 | +1.2% | 11/29 | 9.6e-02 | sem diferença significativa |
| PACC | 0.0303 | 0.0297 | +2.0% | 9/31 | 2.8e-02 | maior (significativo) |
| FM | 0.0330 | 0.0325 | +1.8% | 13/27 | 9.6e-02 | sem diferença significativa |
| MS | 0.0314 | 0.0308 | +1.8% | 9/31 | 2.1e-02 | maior (significativo) |
| MM | 0.0295 | 0.0293 | +0.7% | 9/31 | 2.4e-02 | maior (significativo) |
| HDy | 0.0298 | 0.0302 | -1.3% | 14/26 | 1.1e-01 | sem diferença significativa |
| KDEyML | 0.0282 | 0.0283 | -0.4% | 11/29 | 1.1e-01 | sem diferença significativa |

### Restrição do simplex e depois isotônica, contra a isotônica por classe + soma (lin_simplex_iso × iso_l1_soma)

| base | AE lin_simplex_iso | AE iso_l1_soma | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0400 | 0.0388 | +3.2% | 14/26 | 4.3e-01 | sem diferença significativa |
| PCC | 0.0378 | 0.0352 | +7.4% | 12/28 | 9.1e-04 | maior (significativo) |
| EMQ | 0.0283 | 0.0281 | +0.7% | 15/25 | 4.6e-01 | sem diferença significativa |
| AC | 0.0374 | 0.0378 | -0.9% | 11/29 | 4.6e-01 | sem diferença significativa |
| PACC | 0.0303 | 0.0300 | +1.1% | 8/32 | 8.2e-02 | sem diferença significativa |
| FM | 0.0330 | 0.0328 | +0.7% | 12/28 | 4.6e-01 | sem diferença significativa |
| MS | 0.0314 | 0.0308 | +1.8% | 3/37 | 1.7e-05 | maior (significativo) |
| MM | 0.0295 | 0.0291 | +1.1% | 9/31 | 1.3e-01 | sem diferença significativa |
| HDy | 0.0298 | 0.0296 | +0.9% | 10/30 | 1.3e-01 | sem diferença significativa |
| KDEyML | 0.0282 | 0.0282 | -0.1% | 12/28 | 4.3e-01 | sem diferença significativa |

### Referência: linear direta sozinha (exp_060) contra a isotônica L1 + soma (lin_conj × iso_l1_soma)

| base | AE lin_conj | AE iso_l1_soma | variação | ganha/perde | p (Holm) | conclusão |
|---|---|---|---|---|---|---|
| CC | 0.0377 | 0.0388 | -2.8% | 25/15 | 2.4e-01 | sem diferença significativa |
| PCC | 0.0309 | 0.0352 | -12.2% | 30/10 | 7.2e-03 | menor (significativo) |
| EMQ | 0.0286 | 0.0281 | +1.6% | 21/19 | 9.4e-01 | sem diferença significativa |
| AC | 0.0374 | 0.0378 | -0.8% | 15/25 | 6.8e-01 | sem diferença significativa |
| PACC | 0.0303 | 0.0300 | +1.2% | 16/24 | 6.6e-01 | sem diferença significativa |
| FM | 0.0332 | 0.0328 | +1.1% | 14/26 | 4.3e-01 | sem diferença significativa |
| MS | 0.0314 | 0.0308 | +1.8% | 11/29 | 1.6e-02 | maior (significativo) |
| MM | 0.0297 | 0.0291 | +2.1% | 13/27 | 1.8e-01 | sem diferença significativa |
| HDy | 0.0308 | 0.0296 | +4.2% | 9/31 | 4.5e-03 | maior (significativo) |
| KDEyML | 0.0285 | 0.0282 | +1.0% | 18/22 | 6.8e-01 | sem diferença significativa |

### Referência: isotônica L1 + soma contra o sem calibração (iso_l1_soma × bruto)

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

### Referência: isotônica L1 contra L2 (exp_059, recalculado) (iso_l1_soma × iso_soma)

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
