# exp_061: avaliação por quantificador-base

40 datasets, 30 repetições, 1000 batches de teste por repetição. MAE de um dataset: erro absoluto médio entre as classes, em média nos batches de teste e nas repetições. MAE médio e mediano: média e mediana desse valor entre os 40 datasets (em negrito, o menor de cada quantificador). Testes: Wilcoxon pareado por dataset, bilateral, contra o bruto (a predição do quantificador-base) e contra a isotônica L1 + soma, com Holm entre os 10 quantificadores de cada comparação, α = 0,05. Em cada célula: variação do MAE médio, datasets em que a variante erra menos/mais, p ajustado; em negrito, as diferenças significativas.

## Batches de 100

### CC

| variante | MAE médio | MAE mediano | × bruto | × isotônica L1 + soma |
|---|---|---|---|---|
| bruto (raw, sem calibração) | 0,0690 | 0,0351 | — | **+58,3% (6/34; p = 6,5e-09)** |
| isotônica L2 + soma | 0,0435 | 0,0243 | **-37,0% (34/6; p = 4,7e-08)** | -0,2% (21/19; p = 1,0e+00) |
| isotônica L1 + soma | 0,0436 | 0,0243 | **-36,8% (34/6; p = 6,5e-09)** | — |
| Firat ao pé da letra | 0,0626 | 0,0292 | -9,4% (23/17; p = 3,0e-01) | **+43,5% (7/33; p = 5,1e-07)** |
| Firat → isotônica | 0,0437 | 0,0220 | **-36,6% (35/5; p = 9,3e-09)** | +0,3% (20/20; p = 8,1e-01) |
| linear direta A·p̂ + b | 0,0429 | **0,0218** | **-37,9% (35/5; p = 1,1e-08)** | -1,7% (22/18; p = 7,1e-01) |
| linear direta → isotônica | **0,0425** | 0,0221 | **-38,4% (35/5; p = 3,7e-09)** | -2,5% (22/18; p = 7,8e-02) |
| linear direta com simplex | 0,0497 | 0,0280 | **-28,1% (27/13; p = 3,5e-05)** | **+13,9% (11/29; p = 8,5e-03)** |
| linear com simplex → isotônica | 0,0440 | 0,0238 | **-36,3% (34/6; p = 6,5e-09)** | +0,9% (11/29; p = 7,6e-01) |

### PCC

| variante | MAE médio | MAE mediano | × bruto | × isotônica L1 + soma |
|---|---|---|---|---|
| bruto (raw, sem calibração) | 0,0643 | 0,0352 | — | **+64,3% (1/39; p = 4,9e-11)** |
| isotônica L2 + soma | 0,0389 | 0,0271 | **-39,5% (39/1; p = 3,3e-11)** | -0,6% (26/14; p = 2,3e-01) |
| isotônica L1 + soma | 0,0391 | 0,0271 | **-39,1% (39/1; p = 4,9e-11)** | — |
| Firat ao pé da letra | 0,0492 | 0,0280 | -23,4% (26/14; p = 8,6e-02) | **+25,9% (16/24; p = 2,3e-02)** |
| Firat → isotônica | 0,0367 | 0,0201 | **-43,0% (39/1; p = 1,8e-10)** | **-6,3% (31/9; p = 5,6e-04)** |
| linear direta A·p̂ + b | 0,0364 | 0,0200 | **-43,3% (39/1; p = 1,1e-10)** | **-6,9% (27/13; p = 3,8e-03)** |
| linear direta → isotônica | **0,0361** | **0,0199** | **-43,8% (39/1; p = 4,9e-11)** | **-7,8% (28/12; p = 2,1e-04)** |
| linear direta com simplex | 0,0530 | 0,0316 | **-17,5% (28/12; p = 1,3e-05)** | **+35,5% (7/33; p = 5,1e-07)** |
| linear com simplex → isotônica | 0,0411 | 0,0271 | **-36,0% (39/1; p = 1,1e-10)** | **+5,1% (12/28; p = 1,2e-02)** |

### EMQ

| variante | MAE médio | MAE mediano | × bruto | × isotônica L1 + soma |
|---|---|---|---|---|
| bruto (raw, sem calibração) | 0,0435 | 0,0234 | — | **+26,4% (8/32; p = 1,1e-06)** |
| isotônica L2 + soma | 0,0343 | 0,0181 | **-21,1% (30/10; p = 8,9e-06)** | -0,3% (13/27; p = 1,0e+00) |
| isotônica L1 + soma | 0,0344 | 0,0180 | **-20,9% (32/8; p = 1,1e-06)** | — |
| Firat ao pé da letra | 0,0493 | 0,0286 | **+13,4% (7/33; p = 6,8e-05)** | **+43,3% (2/38; p = 5,5e-11)** |
| Firat → isotônica | 0,0352 | 0,0182 | **-19,0% (29/11; p = 3,3e-04)** | **+2,4% (6/34; p = 7,3e-06)** |
| linear direta A·p̂ + b | 0,0343 | 0,0187 | **-21,0% (31/9; p = 3,0e-06)** | -0,2% (19/21; p = 1,0e+00) |
| linear direta → isotônica | 0,0343 | 0,0180 | **-21,1% (32/8; p = 2,4e-06)** | -0,4% (18/22; p = 1,0e+00) |
| linear direta com simplex | 0,0343 | 0,0186 | **-21,1% (29/11; p = 1,3e-05)** | -0,4% (22/18; p = 1,0e+00) |
| linear com simplex → isotônica | **0,0343** | **0,0179** | **-21,2% (32/8; p = 3,3e-06)** | -0,4% (19/21; p = 1,0e+00) |

### AC

| variante | MAE médio | MAE mediano | × bruto | × isotônica L1 + soma |
|---|---|---|---|---|
| bruto (raw, sem calibração) | 0,0630 | 0,0294 | — | **+44,1% (5/35; p = 2,1e-07)** |
| isotônica L2 + soma | 0,0438 | 0,0222 | **-30,4% (29/11; p = 3,5e-05)** | +0,3% (16/24; p = 1,0e+00) |
| isotônica L1 + soma | 0,0437 | 0,0220 | **-30,6% (35/5; p = 2,1e-07)** | — |
| Firat ao pé da letra | 0,0676 | 0,0306 | **+7,4% (2/38; p = 1,4e-06)** | **+54,7% (0/40; p = 1,8e-11)** |
| Firat → isotônica | 0,0448 | 0,0224 | **-28,8% (32/8; p = 1,2e-04)** | **+2,5% (1/39; p = 5,5e-11)** |
| linear direta A·p̂ + b | 0,0428 | 0,0219 | **-32,1% (29/11; p = 1,6e-05)** | -2,1% (23/17; p = 1,0e+00) |
| linear direta → isotônica | 0,0428 | 0,0223 | **-32,0% (32/8; p = 8,4e-06)** | -2,1% (15/25; p = 1,0e+00) |
| linear direta com simplex | **0,0427** | **0,0219** | **-32,1% (30/10; p = 1,1e-05)** | -2,2% (24/16; p = 2,1e-01) |
| linear com simplex → isotônica | 0,0428 | 0,0222 | **-32,1% (32/8; p = 3,5e-06)** | -2,1% (21/19; p = 1,0e+00) |

### PACC

| variante | MAE médio | MAE mediano | × bruto | × isotônica L1 + soma |
|---|---|---|---|---|
| bruto (raw, sem calibração) | 0,0483 | 0,0283 | — | **+32,9% (7/33; p = 2,1e-05)** |
| isotônica L2 + soma | 0,0364 | 0,0199 | **-24,7% (29/11; p = 3,5e-04)** | +0,1% (15/25; p = 1,0e+00) |
| isotônica L1 + soma | 0,0363 | 0,0198 | **-24,7% (33/7; p = 2,1e-05)** | — |
| Firat ao pé da letra | 0,0531 | 0,0297 | **+10,0% (1/39; p = 1,1e-09)** | **+46,1% (1/39; p = 5,5e-11)** |
| Firat → isotônica | 0,0373 | 0,0204 | **-22,8% (31/9; p = 4,5e-04)** | **+2,6% (1/39; p = 6,3e-10)** |
| linear direta A·p̂ + b | 0,0361 | 0,0197 | **-25,2% (29/11; p = 1,3e-04)** | -0,6% (16/24; p = 1,0e+00) |
| linear direta → isotônica | 0,0362 | 0,0200 | **-25,0% (31/9; p = 7,3e-05)** | -0,3% (13/27; p = 1,0e+00) |
| linear direta com simplex | **0,0359** | **0,0196** | **-25,6% (29/11; p = 4,3e-05)** | -1,1% (21/19; p = 1,0e+00) |
| linear com simplex → isotônica | 0,0361 | 0,0200 | **-25,2% (32/8; p = 4,6e-05)** | -0,6% (14/26; p = 1,0e+00) |

### FM

| variante | MAE médio | MAE mediano | × bruto | × isotônica L1 + soma |
|---|---|---|---|---|
| bruto (raw, sem calibração) | 0,0532 | 0,0287 | — | **+34,2% (10/30; p = 3,8e-06)** |
| isotônica L2 + soma | 0,0397 | 0,0234 | **-25,5% (29/11; p = 1,3e-05)** | +0,0% (18/22; p = 1,0e+00) |
| isotônica L1 + soma | 0,0397 | 0,0234 | **-25,5% (30/10; p = 3,8e-06)** | — |
| Firat ao pé da letra | 0,0579 | 0,0300 | **+8,9% (0/40; p = 1,8e-11)** | **+46,1% (1/39; p = 3,8e-11)** |
| Firat → isotônica | 0,0406 | 0,0238 | **-23,6% (28/12; p = 3,3e-04)** | **+2,5% (2/38; p = 1,7e-07)** |
| linear direta A·p̂ + b | 0,0395 | 0,0240 | **-25,8% (29/11; p = 2,3e-05)** | -0,5% (17/23; p = 1,0e+00) |
| linear direta → isotônica | 0,0394 | 0,0235 | **-25,9% (29/11; p = 2,7e-05)** | -0,5% (19/21; p = 1,0e+00) |
| linear direta com simplex | **0,0392** | **0,0233** | **-26,3% (29/11; p = 1,0e-05)** | -1,2% (27/13; p = 2,2e-01) |
| linear com simplex → isotônica | 0,0394 | 0,0234 | **-26,0% (30/10; p = 1,2e-05)** | -0,7% (19/21; p = 1,0e+00) |

### MS

| variante | MAE médio | MAE mediano | × bruto | × isotônica L1 + soma |
|---|---|---|---|---|
| bruto (raw, sem calibração) | 0,0582 | 0,0312 | — | **+56,6% (7/33; p = 1,6e-06)** |
| isotônica L2 + soma | 0,0373 | 0,0195 | **-36,0% (29/11; p = 6,2e-05)** | +0,2% (15/25; p = 1,0e+00) |
| isotônica L1 + soma | 0,0372 | 0,0193 | **-36,2% (33/7; p = 1,6e-06)** | — |
| Firat ao pé da letra | 0,0562 | 0,0300 | -3,6% (14/26; p = 1,0e+00) | **+51,1% (0/40; p = 1,8e-11)** |
| Firat → isotônica | 0,0382 | 0,0199 | **-34,4% (31/9; p = 3,3e-04)** | **+2,7% (1/39; p = 7,0e-10)** |
| linear direta A·p̂ + b | 0,0373 | 0,0194 | **-36,0% (29/11; p = 6,7e-05)** | +0,3% (15/25; p = 7,8e-01) |
| linear direta → isotônica | 0,0374 | 0,0197 | **-35,7% (33/7; p = 2,8e-05)** | **+0,6% (8/32; p = 2,4e-03)** |
| linear direta com simplex | **0,0372** | **0,0193** | **-36,2% (29/11; p = 2,1e-05)** | -0,0% (18/22; p = 1,0e+00) |
| linear com simplex → isotônica | 0,0373 | 0,0196 | **-35,9% (33/7; p = 1,3e-05)** | **+0,4% (10/30; p = 1,5e-02)** |

### MM

| variante | MAE médio | MAE mediano | × bruto | × isotônica L1 + soma |
|---|---|---|---|---|
| bruto (raw, sem calibração) | 0,0476 | 0,0278 | — | **+32,9% (7/33; p = 3,3e-05)** |
| isotônica L2 + soma | 0,0359 | 0,0187 | **-24,6% (28/12; p = 9,6e-04)** | +0,1% (16/24; p = 1,0e+00) |
| isotônica L1 + soma | 0,0358 | 0,0187 | **-24,7% (33/7; p = 3,3e-05)** | — |
| Firat ao pé da letra | 0,0525 | 0,0297 | **+10,2% (2/38; p = 2,5e-07)** | **+46,5% (2/38; p = 5,5e-11)** |
| Firat → isotônica | 0,0367 | 0,0190 | **-22,8% (29/11; p = 1,4e-03)** | **+2,5% (1/39; p = 1,6e-10)** |
| linear direta A·p̂ + b | 0,0356 | 0,0186 | **-25,1% (27/13; p = 2,5e-04)** | -0,5% (20/20; p = 1,0e+00) |
| linear direta → isotônica | 0,0358 | 0,0188 | **-24,9% (31/9; p = 2,2e-04)** | -0,2% (13/27; p = 1,0e+00) |
| linear direta com simplex | **0,0356** | **0,0185** | **-25,3% (28/12; p = 1,0e-04)** | -0,7% (27/13; p = 2,9e-01) |
| linear com simplex → isotônica | 0,0357 | 0,0187 | **-25,1% (31/9; p = 9,5e-05)** | -0,5% (18/22; p = 1,0e+00) |

### HDy

| variante | MAE médio | MAE mediano | × bruto | × isotônica L1 + soma |
|---|---|---|---|---|
| bruto (raw, sem calibração) | 0,0518 | 0,0268 | — | **+42,3% (0/40; p = 1,8e-11)** |
| isotônica L2 + soma | **0,0364** | 0,0189 | **-29,8% (40/0; p = 1,8e-11)** | -0,2% (18/22; p = 1,0e+00) |
| isotônica L1 + soma | 0,0364 | **0,0188** | **-29,7% (40/0; p = 1,8e-11)** | — |
| Firat ao pé da letra | 0,0538 | 0,0308 | +3,8% (20/20; p = 1,0e+00) | **+47,7% (0/40; p = 1,8e-11)** |
| Firat → isotônica | 0,0375 | 0,0196 | **-27,6% (37/3; p = 3,1e-10)** | **+3,0% (5/35; p = 1,2e-08)** |
| linear direta A·p̂ + b | 0,0367 | 0,0194 | **-29,2% (40/0; p = 1,8e-11)** | +0,7% (9/31; p = 1,4e-01) |
| linear direta → isotônica | 0,0365 | 0,0192 | **-29,5% (40/0; p = 1,8e-11)** | +0,3% (9/31; p = 1,8e-01) |
| linear direta com simplex | 0,0370 | 0,0194 | **-28,6% (40/0; p = 1,8e-11)** | +1,5% (16/24; p = 1,0e+00) |
| linear com simplex → isotônica | 0,0364 | 0,0192 | **-29,8% (40/0; p = 1,8e-11)** | -0,1% (9/31; p = 3,7e-01) |

### KDEyML

| variante | MAE médio | MAE mediano | × bruto | × isotônica L1 + soma |
|---|---|---|---|---|
| bruto (raw, sem calibração) | 0,0514 | 0,0268 | — | **+49,9% (12/28; p = 1,2e-04)** |
| isotônica L2 + soma | 0,0343 | 0,0179 | **-33,2% (24/16; p = 9,6e-04)** | +0,2% (14/26; p = 1,0e+00) |
| isotônica L1 + soma | 0,0343 | 0,0179 | **-33,3% (28/12; p = 1,2e-04)** | — |
| Firat ao pé da letra | 0,0510 | 0,0302 | -0,6% (10/30; p = 7,8e-01) | **+48,9% (2/38; p = 7,6e-11)** |
| Firat → isotônica | 0,0350 | 0,0183 | **-31,9% (24/16; p = 1,1e-03)** | **+2,1% (3/37; p = 2,0e-07)** |
| linear direta A·p̂ + b | **0,0339** | 0,0179 | **-34,1% (27/13; p = 2,5e-04)** | -1,2% (19/21; p = 1,0e+00) |
| linear direta → isotônica | 0,0339 | 0,0180 | **-33,9% (28/12; p = 1,5e-04)** | -1,0% (19/21; p = 1,0e+00) |
| linear direta com simplex | 0,0340 | **0,0178** | **-33,7% (27/13; p = 1,0e-04)** | -0,7% (25/15; p = 3,9e-01) |
| linear com simplex → isotônica | 0,0339 | 0,0179 | **-34,1% (28/12; p = 9,5e-05)** | -1,2% (22/18; p = 1,0e+00) |

## Batches de 500

### CC

| variante | MAE médio | MAE mediano | × bruto | × isotônica L1 + soma |
|---|---|---|---|---|
| bruto (raw, sem calibração) | 0,0659 | 0,0321 | — | **+70,0% (3/37; p = 9,0e-10)** |
| isotônica L2 + soma | 0,0386 | 0,0173 | **-41,4% (36/4; p = 9,0e-10)** | -0,3% (24/16; p = 4,5e-01) |
| isotônica L1 + soma | 0,0388 | 0,0171 | **-41,2% (37/3; p = 9,0e-10)** | — |
| Firat ao pé da letra | 0,0526 | 0,0245 | **-20,1% (28/12; p = 1,7e-02)** | **+35,8% (14/26; p = 2,7e-03)** |
| Firat → isotônica | 0,0379 | **0,0157** | **-42,4% (35/5; p = 2,1e-08)** | -2,1% (20/20; p = 2,4e-01) |
| linear direta A·p̂ + b | 0,0377 | 0,0164 | **-42,8% (30/10; p = 3,5e-06)** | -2,8% (25/15; p = 2,4e-01) |
| linear direta → isotônica | **0,0374** | 0,0157 | **-43,2% (35/5; p = 3,9e-08)** | -3,4% (23/17; p = 7,5e-02) |
| linear direta com simplex | 0,0480 | 0,0252 | **-27,2% (25/15; p = 4,3e-04)** | **+23,7% (10/30; p = 2,6e-04)** |
| linear com simplex → isotônica | 0,0400 | 0,0172 | **-39,3% (35/5; p = 1,0e-08)** | +3,2% (14/26; p = 4,3e-01) |

### PCC

| variante | MAE médio | MAE mediano | × bruto | × isotônica L1 + soma |
|---|---|---|---|---|
| bruto (raw, sem calibração) | 0,0618 | 0,0325 | — | **+75,5% (1/39; p = 7,8e-10)** |
| isotônica L2 + soma | 0,0351 | 0,0209 | **-43,2% (39/1; p = 7,8e-10)** | -0,4% (25/15; p = 6,7e-02) |
| isotônica L1 + soma | 0,0352 | 0,0208 | **-43,0% (39/1; p = 7,8e-10)** | — |
| Firat ao pé da letra | 0,0399 | 0,0239 | **-35,4% (30/10; p = 1,0e-02)** | +13,4% (21/19; p = 6,9e-01) |
| Firat → isotônica | 0,0306 | 0,0151 | **-50,4% (34/6; p = 1,9e-08)** | **-13,0% (28/12; p = 2,5e-04)** |
| linear direta A·p̂ + b | 0,0309 | 0,0163 | **-50,0% (34/6; p = 6,5e-07)** | **-12,2% (30/10; p = 7,2e-03)** |
| linear direta → isotônica | **0,0306** | **0,0150** | **-50,5% (35/5; p = 1,2e-08)** | **-13,1% (28/12; p = 6,0e-04)** |
| linear direta com simplex | 0,0520 | 0,0310 | **-15,8% (25/14; p = 1,8e-03)** | **+47,7% (7/33; p = 7,8e-08)** |
| linear com simplex → isotônica | 0,0378 | 0,0214 | **-38,8% (37/3; p = 8,1e-09)** | **+7,4% (12/28; p = 9,1e-04)** |

### EMQ

| variante | MAE médio | MAE mediano | × bruto | × isotônica L1 + soma |
|---|---|---|---|---|
| bruto (raw, sem calibração) | 0,0336 | 0,0170 | — | **+19,6% (11/29; p = 7,0e-03)** |
| isotônica L2 + soma | 0,0280 | **0,0141** | **-16,6% (29/11; p = 1,0e-02)** | -0,3% (19/21; p = 1,0e+00) |
| isotônica L1 + soma | 0,0281 | 0,0144 | **-16,4% (29/11; p = 7,0e-03)** | — |
| Firat ao pé da letra | 0,0389 | 0,0241 | **+15,7% (16/24; p = 3,8e-02)** | **+38,4% (9/31; p = 1,8e-05)** |
| Firat → isotônica | 0,0290 | 0,0147 | -13,8% (28/12; p = 7,1e-02) | **+3,1% (11/29; p = 9,6e-04)** |
| linear direta A·p̂ + b | 0,0286 | 0,0162 | **-15,0% (30/10; p = 1,0e-02)** | +1,6% (21/19; p = 9,4e-01) |
| linear direta → isotônica | 0,0285 | 0,0146 | **-15,3% (29/11; p = 2,0e-02)** | +1,3% (15/25; p = 3,9e-01) |
| linear direta com simplex | **0,0280** | 0,0145 | **-16,7% (26/14; p = 7,7e-03)** | -0,3% (25/15; p = 6,8e-01) |
| linear com simplex → isotônica | 0,0283 | 0,0146 | **-15,8% (29/11; p = 1,2e-02)** | +0,7% (15/25; p = 4,6e-01) |

### AC

| variante | MAE médio | MAE mediano | × bruto | × isotônica L1 + soma |
|---|---|---|---|---|
| bruto (raw, sem calibração) | 0,0518 | 0,0245 | — | **+37,2% (19/21; p = 3,6e-02)** |
| isotônica L2 + soma | 0,0379 | 0,0160 | -26,9% (19/21; p = 7,6e-02) | +0,3% (23/17; p = 1,0e+00) |
| isotônica L1 + soma | 0,0378 | **0,0158** | **-27,1% (21/19; p = 3,6e-02)** | — |
| Firat ao pé da letra | 0,0566 | 0,0269 | **+9,2% (2/38; p = 4,5e-07)** | **+49,8% (2/38; p = 2,3e-10)** |
| Firat → isotônica | 0,0392 | 0,0160 | -24,3% (19/21; p = 1,8e-01) | **+3,8% (1/39; p = 1,8e-08)** |
| linear direta A·p̂ + b | 0,0374 | 0,0172 | -27,7% (20/20; p = 6,8e-02) | -0,8% (15/25; p = 6,8e-01) |
| linear direta → isotônica | 0,0376 | 0,0160 | -27,4% (19/21; p = 1,2e-01) | -0,4% (10/30; p = 3,9e-01) |
| linear direta com simplex | **0,0370** | 0,0164 | **-28,7% (24/16; p = 1,4e-02)** | -2,1% (28/12; p = 3,1e-01) |
| linear com simplex → isotônica | 0,0374 | 0,0159 | -27,8% (19/21; p = 1,0e-01) | -0,9% (11/29; p = 4,6e-01) |

### PACC

| variante | MAE médio | MAE mediano | × bruto | × isotônica L1 + soma |
|---|---|---|---|---|
| bruto (raw, sem calibração) | 0,0379 | 0,0238 | — | +26,4% (23/17; p = 2,7e-01) |
| isotônica L2 + soma | 0,0300 | **0,0147** | -20,7% (16/24; p = 5,2e-01) | +0,2% (24/16; p = 1,0e+00) |
| isotônica L1 + soma | 0,0300 | 0,0148 | -20,9% (17/23; p = 2,7e-01) | — |
| Firat ao pé da letra | 0,0427 | 0,0261 | **+12,7% (0/40; p = 1,8e-11)** | **+42,6% (5/35; p = 1,6e-08)** |
| Firat → isotônica | 0,0313 | 0,0152 | -17,5% (15/25; p = 1,0e+00) | **+4,3% (1/39; p = 4,1e-09)** |
| linear direta A·p̂ + b | 0,0303 | 0,0163 | -19,9% (16/24; p = 5,8e-01) | +1,2% (16/24; p = 6,6e-01) |
| linear direta → isotônica | 0,0305 | 0,0152 | -19,5% (16/24; p = 8,1e-01) | **+1,8% (8/32; p = 4,3e-02)** |
| linear direta com simplex | **0,0297** | 0,0150 | -21,6% (18/22; p = 2,0e-01) | -0,9% (27/13; p = 6,8e-01) |
| linear com simplex → isotônica | 0,0303 | 0,0151 | -20,1% (17/23; p = 6,2e-01) | +1,1% (8/32; p = 8,2e-02) |

### FM

| variante | MAE médio | MAE mediano | × bruto | × isotônica L1 + soma |
|---|---|---|---|---|
| bruto (raw, sem calibração) | 0,0424 | 0,0245 | — | **+29,0% (16/24; p = 4,8e-02)** |
| isotônica L2 + soma | 0,0328 | **0,0161** | -22,6% (23/17; p = 8,6e-02) | -0,1% (22/18; p = 1,0e+00) |
| isotônica L1 + soma | 0,0328 | 0,0162 | **-22,5% (24/16; p = 4,8e-02)** | — |
| Firat ao pé da letra | 0,0471 | 0,0268 | **+11,1% (1/39; p = 3,3e-11)** | **+43,3% (1/39; p = 8,0e-10)** |
| Firat → isotônica | 0,0341 | 0,0165 | -19,5% (21/19; p = 6,5e-01) | **+3,9% (3/37; p = 5,8e-07)** |
| linear direta A·p̂ + b | 0,0332 | 0,0167 | -21,6% (23/17; p = 7,7e-02) | +1,1% (14/26; p = 4,3e-01) |
| linear direta → isotônica | 0,0333 | 0,0164 | -21,5% (21/19; p = 3,8e-01) | +1,3% (12/28; p = 3,9e-01) |
| linear direta com simplex | **0,0325** | 0,0161 | **-23,4% (24/16; p = 1,4e-02)** | -1,1% (29/11; p = 4,6e-01) |
| linear com simplex → isotônica | 0,0330 | 0,0163 | -22,0% (22/18; p = 2,6e-01) | +0,7% (12/28; p = 4,6e-01) |

### MS

| variante | MAE médio | MAE mediano | × bruto | × isotônica L1 + soma |
|---|---|---|---|---|
| bruto (raw, sem calibração) | 0,0485 | 0,0256 | — | +57,4% (19/21; p = 2,6e-01) |
| isotônica L2 + soma | 0,0310 | **0,0143** | -36,1% (21/19; p = 2,4e-01) | +0,5% (18/22; p = 1,0e+00) |
| isotônica L1 + soma | 0,0308 | 0,0146 | -36,5% (21/19; p = 2,6e-01) | — |
| Firat ao pé da letra | 0,0459 | 0,0265 | -5,2% (8/32; p = 1,3e-01) | **+49,1% (4/36; p = 2,6e-09)** |
| Firat → isotônica | 0,0321 | 0,0148 | -33,9% (17/23; p = 8,5e-01) | **+4,1% (1/39; p = 2,5e-10)** |
| linear direta A·p̂ + b | 0,0314 | 0,0163 | -35,3% (17/23; p = 5,8e-01) | **+1,8% (11/29; p = 1,6e-02)** |
| linear direta → isotônica | 0,0316 | 0,0148 | -34,8% (16/24; p = 8,1e-01) | **+2,7% (2/38; p = 2,5e-06)** |
| linear direta com simplex | **0,0308** | 0,0154 | -36,5% (20/20; p = 2,0e-01) | -0,0% (25/15; p = 1,0e+00) |
| linear com simplex → isotônica | 0,0314 | 0,0147 | -35,3% (17/23; p = 6,2e-01) | **+1,8% (3/37; p = 1,7e-05)** |

### MM

| variante | MAE médio | MAE mediano | × bruto | × isotônica L1 + soma |
|---|---|---|---|---|
| bruto (raw, sem calibração) | 0,0370 | 0,0218 | — | +27,1% (25/15; p = 3,5e-01) |
| isotônica L2 + soma | 0,0292 | **0,0143** | -21,1% (15/25; p = 5,2e-01) | +0,3% (19/21; p = 1,0e+00) |
| isotônica L1 + soma | **0,0291** | 0,0145 | -21,3% (15/25; p = 3,5e-01) | — |
| Firat ao pé da letra | 0,0422 | 0,0264 | **+13,8% (1/39; p = 8,3e-08)** | **+44,7% (5/35; p = 2,6e-09)** |
| Firat → isotônica | 0,0304 | 0,0147 | -18,0% (15/25; p = 1,0e+00) | **+4,2% (2/38; p = 3,0e-08)** |
| linear direta A·p̂ + b | 0,0297 | 0,0160 | -19,7% (16/24; p = 5,8e-01) | +2,1% (13/27; p = 1,8e-01) |
| linear direta → isotônica | 0,0297 | 0,0146 | -19,7% (15/25; p = 8,1e-01) | +2,1% (8/32; p = 5,1e-02) |
| linear direta com simplex | 0,0293 | 0,0148 | -21,0% (17/23; p = 2,4e-01) | +0,4% (28/12; p = 4,6e-01) |
| linear com simplex → isotônica | 0,0295 | 0,0146 | -20,4% (15/25; p = 6,2e-01) | +1,1% (9/31; p = 1,3e-01) |

### HDy

| variante | MAE médio | MAE mediano | × bruto | × isotônica L1 + soma |
|---|---|---|---|---|
| bruto (raw, sem calibração) | 0,0379 | 0,0196 | — | **+28,3% (6/34; p = 1,7e-04)** |
| isotônica L2 + soma | **0,0295** | **0,0146** | **-22,1% (33/7; p = 6,2e-04)** | -0,1% (30/10; p = 1,3e-01) |
| isotônica L1 + soma | 0,0296 | 0,0149 | **-22,1% (34/6; p = 1,7e-04)** | — |
| Firat ao pé da letra | 0,0431 | 0,0277 | **+13,6% (16/24; p = 3,8e-02)** | **+45,8% (2/38; p = 1,3e-10)** |
| Firat → isotônica | 0,0309 | 0,0148 | -18,5% (28/12; p = 6,1e-02) | **+4,5% (5/35; p = 3,0e-07)** |
| linear direta A·p̂ + b | 0,0308 | 0,0172 | **-18,8% (30/10; p = 1,0e-02)** | **+4,2% (9/31; p = 4,5e-03)** |
| linear direta → isotônica | 0,0303 | 0,0148 | **-20,1% (30/10; p = 3,9e-02)** | +2,5% (12/28; p = 1,0e-01) |
| linear direta com simplex | 0,0302 | 0,0151 | **-20,3% (33/7; p = 2,1e-04)** | +2,2% (21/19; p = 1,0e+00) |
| linear com simplex → isotônica | 0,0298 | 0,0149 | **-21,3% (31/9; p = 6,4e-03)** | +0,9% (10/30; p = 1,3e-01) |

### KDEyML

| variante | MAE médio | MAE mediano | × bruto | × isotônica L1 + soma |
|---|---|---|---|---|
| bruto (raw, sem calibração) | 0,0438 | 0,0206 | — | **+55,4% (18/22; p = 2,5e-02)** |
| isotônica L2 + soma | 0,0283 | **0,0146** | -35,5% (20/20; p = 5,9e-02) | +0,3% (19/21; p = 1,0e+00) |
| isotônica L1 + soma | 0,0282 | 0,0148 | **-35,7% (22/18; p = 2,5e-02)** | — |
| Firat ao pé da letra | 0,0419 | 0,0269 | -4,5% (12/28; p = 6,7e-01) | **+48,4% (6/34; p = 3,7e-07)** |
| Firat → isotônica | 0,0291 | 0,0148 | -33,6% (20/20; p = 9,2e-02) | **+3,1% (4/36; p = 1,4e-06)** |
| linear direta A·p̂ + b | 0,0285 | 0,0172 | **-35,0% (23/17; p = 4,2e-02)** | +1,0% (18/22; p = 6,8e-01) |
| linear direta → isotônica | 0,0284 | 0,0148 | -35,2% (20/20; p = 9,5e-02) | +0,7% (12/28; p = 2,3e-01) |
| linear direta com simplex | 0,0283 | 0,0154 | **-35,5% (25/15; p = 1,2e-02)** | +0,3% (28/12; p = 6,8e-01) |
| linear com simplex → isotônica | **0,0282** | 0,0148 | -35,7% (20/20; p = 6,4e-02) | -0,1% (12/28; p = 4,3e-01) |
