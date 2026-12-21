# exp_062: avaliação por quantificador-base

MAE médio e mediano entre os datasets; testes de Wilcoxon pareados por dataset contra o bruto e contra a isotônica por classe + soma (Holm entre os 10 quantificadores de cada comparação, α = 0,05). Em cada célula: variação do MAE médio (ganha/perde; p ajustado); em negrito, as significativas e o menor MAE de cada quantificador.

## Batches de 100

### CC

| variante | MAE médio | MAE mediano | × bruto | × isotônica + soma |
|---|---|---|---|---|
| bruto (raw) | 0,0690 | 0,0351 | — | **+58,3% (6/34; p = 6,5e-09)** |
| isotônica por classe + soma | 0,0436 | 0,0243 | **-36,8% (34/6; p = 6,5e-09)** | — |
| linear, uma reta por classe | 0,0440 | 0,0244 | **-36,2% (34/6; p = 3,5e-08)** | +0,9% (13/27; p = 8,7e-01) |
| linear A·p̂ + b, ligação livre | 0,0429 | 0,0218 | **-37,9% (35/5; p = 1,1e-08)** | -1,7% (22/18; p = 7,1e-01) |
| linear, ligação penalizada | 0,0425 | **0,0218** | **-38,4% (35/5; p = 6,5e-09)** | **-2,5% (27/13; p = 8,4e-03)** |
| isotônica → ligação penalizada | 0,0424 | 0,0221 | **-38,5% (35/5; p = 7,8e-09)** | **-2,7% (29/11; p = 4,9e-04)** |
| log-linear sem ligação | 0,0436 | 0,0249 | **-36,8% (34/6; p = 2,0e-06)** | +0,1% (19/21; p = 8,3e-01) |
| log-linear, ligação penalizada | 0,0426 | 0,0240 | **-38,4% (34/6; p = 1,3e-06)** | -2,4% (20/20; p = 2,3e-01) |
| núcleo nas estimativas | 0,0466 | 0,0282 | -32,5% (26/14; p = 6,3e-02) | +6,8% (19/21; p = 2,5e-01) |
| boosting, só a própria classe | 0,0436 | 0,0244 | **-36,9% (34/6; p = 9,6e-08)** | -0,1% (19/21; p = 1,0e+00) |
| boosting, todas as classes | **0,0421** | 0,0220 | **-39,0% (35/5; p = 4,7e-08)** | **-3,5% (25/15; p = 3,5e-02)** |

### PCC

| variante | MAE médio | MAE mediano | × bruto | × isotônica + soma |
|---|---|---|---|---|
| bruto (raw) | 0,0643 | 0,0352 | — | **+64,3% (1/39; p = 4,9e-11)** |
| isotônica por classe + soma | 0,0391 | 0,0271 | **-39,1% (39/1; p = 4,9e-11)** | — |
| linear, uma reta por classe | 0,0399 | 0,0272 | **-37,9% (39/1; p = 3,3e-11)** | +2,1% (16/24; p = 1,0e+00) |
| linear A·p̂ + b, ligação livre | 0,0364 | 0,0200 | **-43,3% (39/1; p = 1,1e-10)** | **-6,9% (27/13; p = 3,8e-03)** |
| linear, ligação penalizada | 0,0361 | **0,0198** | **-43,8% (39/1; p = 3,3e-11)** | **-7,7% (36/4; p = 1,0e-07)** |
| isotônica → ligação penalizada | 0,0368 | 0,0206 | **-42,8% (40/0; p = 1,8e-11)** | **-6,0% (35/5; p = 8,2e-07)** |
| log-linear sem ligação | 0,0383 | 0,0283 | **-40,4% (36/4; p = 1,4e-09)** | -2,1% (25/15; p = 4,1e-01) |
| log-linear, ligação penalizada | 0,0374 | 0,0245 | **-41,9% (36/4; p = 2,8e-09)** | **-4,5% (29/11; p = 1,2e-02)** |
| núcleo nas estimativas | 0,0405 | 0,0267 | **-37,0% (28/12; p = 1,2e-02)** | +3,5% (21/19; p = 7,5e-01) |
| boosting, só a própria classe | 0,0390 | 0,0271 | **-39,4% (39/1; p = 3,3e-11)** | -0,4% (18/22; p = 1,0e+00) |
| boosting, todas as classes | **0,0360** | 0,0201 | **-44,0% (39/1; p = 2,3e-10)** | **-8,0% (28/12; p = 7,7e-04)** |

### EMQ

| variante | MAE médio | MAE mediano | × bruto | × isotônica + soma |
|---|---|---|---|---|
| bruto (raw) | 0,0435 | 0,0234 | — | **+26,4% (8/32; p = 1,1e-06)** |
| isotônica por classe + soma | 0,0344 | 0,0180 | **-20,9% (32/8; p = 1,1e-06)** | — |
| linear, uma reta por classe | 0,0345 | 0,0181 | **-20,7% (30/10; p = 1,1e-05)** | +0,2% (14/26; p = 1,0e+00) |
| linear A·p̂ + b, ligação livre | 0,0343 | 0,0187 | **-21,0% (31/9; p = 3,0e-06)** | -0,2% (19/21; p = 1,0e+00) |
| linear, ligação penalizada | **0,0338** | **0,0178** | **-22,2% (32/8; p = 1,6e-06)** | **-1,6% (27/13; p = 4,0e-02)** |
| isotônica → ligação penalizada | 0,0341 | 0,0180 | **-21,5% (30/10; p = 1,9e-05)** | -0,8% (22/18; p = 7,6e-01) |
| log-linear sem ligação | 0,0354 | 0,0185 | **-18,6% (25/15; p = 2,7e-02)** | **+2,9% (10/30; p = 1,1e-02)** |
| log-linear, ligação penalizada | 0,0352 | 0,0185 | **-19,0% (25/15; p = 2,9e-02)** | **+2,3% (12/28; p = 1,2e-02)** |
| núcleo nas estimativas | 0,0395 | 0,0262 | -9,1% (21/19; p = 1,0e+00) | **+14,9% (11/29; p = 3,3e-04)** |
| boosting, só a própria classe | 0,0344 | 0,0182 | **-20,9% (30/10; p = 1,3e-04)** | -0,0% (13/27; p = 1,0e+00) |
| boosting, todas as classes | 0,0342 | 0,0182 | **-21,2% (30/10; p = 1,4e-04)** | -0,5% (17/23; p = 1,0e+00) |

### AC

| variante | MAE médio | MAE mediano | × bruto | × isotônica + soma |
|---|---|---|---|---|
| bruto (raw) | 0,0630 | 0,0294 | — | **+44,1% (5/35; p = 2,1e-07)** |
| isotônica por classe + soma | 0,0437 | 0,0220 | **-30,6% (35/5; p = 2,1e-07)** | — |
| linear, uma reta por classe | 0,0442 | 0,0221 | **-29,9% (28/12; p = 2,7e-05)** | +1,1% (19/21; p = 1,0e+00) |
| linear A·p̂ + b, ligação livre | 0,0428 | 0,0219 | **-32,1% (29/11; p = 1,6e-05)** | -2,1% (23/17; p = 1,0e+00) |
| linear, ligação penalizada | **0,0425** | **0,0218** | **-32,4% (29/11; p = 1,0e-05)** | **-2,6% (29/11; p = 1,7e-02)** |
| isotônica → ligação penalizada | 0,0431 | 0,0221 | **-31,6% (32/8; p = 1,9e-05)** | -1,4% (24/16; p = 7,6e-01) |
| log-linear sem ligação | 0,0457 | 0,0238 | **-27,4% (24/16; p = 1,3e-02)** | **+4,7% (11/29; p = 2,2e-03)** |
| log-linear, ligação penalizada | 0,0453 | 0,0238 | **-28,0% (24/16; p = 1,2e-02)** | **+3,7% (8/32; p = 2,0e-03)** |
| núcleo nas estimativas | 0,0489 | 0,0293 | -22,3% (22/18; p = 3,3e-01) | **+12,0% (10/30; p = 8,5e-05)** |
| boosting, só a própria classe | 0,0439 | 0,0222 | **-30,3% (29/11; p = 2,7e-04)** | +0,5% (14/26; p = 1,0e+00) |
| boosting, todas as classes | 0,0426 | 0,0222 | **-32,3% (28/12; p = 3,4e-04)** | -2,4% (20/20; p = 1,0e+00) |

### PACC

| variante | MAE médio | MAE mediano | × bruto | × isotônica + soma |
|---|---|---|---|---|
| bruto (raw) | 0,0483 | 0,0283 | — | **+32,9% (7/33; p = 2,1e-05)** |
| isotônica por classe + soma | 0,0363 | 0,0198 | **-24,7% (33/7; p = 2,1e-05)** | — |
| linear, uma reta por classe | 0,0364 | 0,0198 | **-24,6% (28/12; p = 2,2e-04)** | +0,3% (18/22; p = 1,0e+00) |
| linear A·p̂ + b, ligação livre | 0,0361 | 0,0197 | **-25,2% (29/11; p = 1,3e-04)** | -0,6% (16/24; p = 1,0e+00) |
| linear, ligação penalizada | **0,0357** | **0,0196** | **-26,0% (29/11; p = 5,4e-05)** | **-1,7% (28/12; p = 4,0e-02)** |
| isotônica → ligação penalizada | 0,0362 | 0,0200 | **-24,9% (31/9; p = 2,5e-04)** | -0,2% (17/23; p = 1,0e+00) |
| log-linear sem ligação | 0,0380 | 0,0206 | -21,3% (18/22; p = 2,1e-01) | **+4,6% (10/30; p = 3,6e-03)** |
| log-linear, ligação penalizada | 0,0380 | 0,0207 | -21,3% (19/21; p = 2,8e-01) | **+4,6% (7/33; p = 2,8e-04)** |
| núcleo nas estimativas | 0,0418 | 0,0276 | -13,5% (19/21; p = 1,0e+00) | **+14,9% (10/30; p = 1,8e-05)** |
| boosting, só a própria classe | 0,0364 | 0,0200 | **-24,5% (26/14; p = 2,4e-03)** | +0,3% (14/26; p = 1,0e+00) |
| boosting, todas as classes | 0,0362 | 0,0200 | **-25,0% (24/16; p = 2,5e-03)** | -0,3% (15/25; p = 1,0e+00) |

### FM

| variante | MAE médio | MAE mediano | × bruto | × isotônica + soma |
|---|---|---|---|---|
| bruto (raw) | 0,0532 | 0,0287 | — | **+34,2% (10/30; p = 3,8e-06)** |
| isotônica por classe + soma | 0,0397 | 0,0234 | **-25,5% (30/10; p = 3,8e-06)** | — |
| linear, uma reta por classe | 0,0398 | 0,0235 | **-25,2% (29/11; p = 1,9e-05)** | +0,3% (17/23; p = 1,0e+00) |
| linear A·p̂ + b, ligação livre | 0,0395 | 0,0240 | **-25,8% (29/11; p = 2,3e-05)** | -0,5% (17/23; p = 1,0e+00) |
| linear, ligação penalizada | **0,0389** | **0,0234** | **-26,8% (29/11; p = 1,0e-05)** | **-1,8% (29/11; p = 4,1e-03)** |
| isotônica → ligação penalizada | 0,0395 | 0,0234 | **-25,8% (29/11; p = 3,2e-05)** | -0,4% (20/20; p = 1,0e+00) |
| log-linear sem ligação | 0,0418 | 0,0248 | -21,5% (21/19; p = 6,2e-02) | **+5,3% (10/30; p = 5,6e-03)** |
| log-linear, ligação penalizada | 0,0417 | 0,0248 | -21,6% (21/19; p = 9,3e-02) | **+5,2% (6/34; p = 1,0e-04)** |
| núcleo nas estimativas | 0,0438 | 0,0303 | -17,6% (22/18; p = 5,7e-01) | **+10,6% (11/29; p = 3,3e-04)** |
| boosting, só a própria classe | 0,0397 | 0,0235 | **-25,3% (29/11; p = 6,7e-05)** | +0,2% (16/24; p = 1,0e+00) |
| boosting, todas as classes | 0,0393 | 0,0235 | **-26,1% (29/11; p = 1,4e-04)** | -0,8% (22/18; p = 1,0e+00) |

### MS

| variante | MAE médio | MAE mediano | × bruto | × isotônica + soma |
|---|---|---|---|---|
| bruto (raw) | 0,0582 | 0,0312 | — | **+56,6% (7/33; p = 1,6e-06)** |
| isotônica por classe + soma | 0,0372 | 0,0193 | **-36,2% (33/7; p = 1,6e-06)** | — |
| linear, uma reta por classe | 0,0373 | 0,0194 | **-35,9% (29/11; p = 2,8e-05)** | +0,4% (18/22; p = 1,0e+00) |
| linear A·p̂ + b, ligação livre | 0,0373 | 0,0194 | **-36,0% (29/11; p = 6,7e-05)** | +0,3% (15/25; p = 7,8e-01) |
| linear, ligação penalizada | **0,0370** | **0,0193** | **-36,4% (29/11; p = 1,3e-05)** | -0,4% (23/17; p = 5,3e-01) |
| isotônica → ligação penalizada | 0,0374 | 0,0196 | **-35,8% (33/7; p = 3,2e-05)** | +0,6% (15/25; p = 1,0e+00) |
| log-linear sem ligação | 0,0387 | 0,0206 | -33,6% (21/19; p = 5,2e-02) | **+4,0% (12/28; p = 5,6e-03)** |
| log-linear, ligação penalizada | 0,0387 | 0,0206 | -33,5% (21/19; p = 9,3e-02) | **+4,1% (10/30; p = 6,6e-04)** |
| núcleo nas estimativas | 0,0423 | 0,0276 | -27,3% (21/19; p = 8,9e-01) | **+13,8% (12/28; p = 2,6e-04)** |
| boosting, só a própria classe | 0,0373 | 0,0196 | **-35,9% (27/13; p = 3,3e-04)** | +0,4% (14/26; p = 1,0e+00) |
| boosting, todas as classes | 0,0373 | 0,0198 | **-36,0% (27/13; p = 1,3e-03)** | +0,2% (17/23; p = 1,0e+00) |

### MM

| variante | MAE médio | MAE mediano | × bruto | × isotônica + soma |
|---|---|---|---|---|
| bruto (raw) | 0,0476 | 0,0278 | — | **+32,9% (7/33; p = 3,3e-05)** |
| isotônica por classe + soma | 0,0358 | 0,0187 | **-24,7% (33/7; p = 3,3e-05)** | — |
| linear, uma reta por classe | 0,0359 | 0,0186 | **-24,6% (28/12; p = 3,4e-04)** | +0,2% (21/19; p = 1,0e+00) |
| linear A·p̂ + b, ligação livre | 0,0356 | 0,0186 | **-25,1% (27/13; p = 2,5e-04)** | -0,5% (20/20; p = 1,0e+00) |
| linear, ligação penalizada | **0,0353** | **0,0185** | **-25,8% (28/12; p = 1,3e-04)** | **-1,4% (28/12; p = 4,0e-02)** |
| isotônica → ligação penalizada | 0,0358 | 0,0188 | **-24,9% (29/11; p = 6,7e-04)** | -0,2% (18/22; p = 1,0e+00) |
| log-linear sem ligação | 0,0375 | 0,0194 | -21,3% (17/23; p = 2,4e-01) | **+4,5% (8/32; p = 1,9e-03)** |
| log-linear, ligação penalizada | 0,0374 | 0,0194 | -21,4% (18/22; p = 2,8e-01) | **+4,4% (10/30; p = 4,1e-04)** |
| núcleo nas estimativas | 0,0417 | 0,0275 | -12,4% (19/21; p = 1,0e+00) | **+16,3% (9/31; p = 1,1e-05)** |
| boosting, só a própria classe | 0,0360 | 0,0188 | **-24,5% (25/15; p = 2,4e-03)** | +0,4% (15/25; p = 1,0e+00) |
| boosting, todas as classes | 0,0358 | 0,0189 | **-24,9% (24/16; p = 3,2e-03)** | -0,2% (15/25; p = 1,0e+00) |

### HDy

| variante | MAE médio | MAE mediano | × bruto | × isotônica + soma |
|---|---|---|---|---|
| bruto (raw) | 0,0518 | 0,0268 | — | **+42,3% (0/40; p = 1,8e-11)** |
| isotônica por classe + soma | 0,0364 | **0,0188** | **-29,7% (40/0; p = 1,8e-11)** | — |
| linear, uma reta por classe | 0,0366 | 0,0192 | **-29,4% (40/0; p = 1,8e-11)** | +0,5% (15/25; p = 1,0e+00) |
| linear A·p̂ + b, ligação livre | 0,0367 | 0,0194 | **-29,2% (40/0; p = 1,8e-11)** | +0,7% (9/31; p = 1,4e-01) |
| linear, ligação penalizada | **0,0362** | 0,0192 | **-30,2% (40/0; p = 1,8e-11)** | -0,7% (20/20; p = 5,3e-01) |
| isotônica → ligação penalizada | 0,0364 | 0,0190 | **-29,9% (40/0; p = 1,8e-11)** | -0,2% (14/26; p = 1,0e+00) |
| log-linear sem ligação | 0,0376 | 0,0197 | **-27,4% (37/3; p = 6,0e-10)** | **+3,3% (10/30; p = 1,1e-02)** |
| log-linear, ligação penalizada | 0,0376 | 0,0197 | **-27,5% (36/4; p = 1,3e-09)** | **+3,2% (11/29; p = 1,2e-03)** |
| núcleo nas estimativas | 0,0412 | 0,0270 | -20,5% (26/14; p = 8,2e-02) | **+13,1% (8/32; p = 8,3e-05)** |
| boosting, só a própria classe | 0,0364 | 0,0190 | **-29,7% (40/0; p = 1,8e-11)** | +0,0% (15/25; p = 1,0e+00) |
| boosting, todas as classes | 0,0364 | 0,0192 | **-29,7% (39/1; p = 3,6e-11)** | -0,0% (17/23; p = 1,0e+00) |

### KDEyML

| variante | MAE médio | MAE mediano | × bruto | × isotônica + soma |
|---|---|---|---|---|
| bruto (raw) | 0,0514 | 0,0268 | — | **+49,9% (12/28; p = 1,2e-04)** |
| isotônica por classe + soma | 0,0343 | 0,0179 | **-33,3% (28/12; p = 1,2e-04)** | — |
| linear, uma reta por classe | 0,0344 | 0,0178 | **-33,0% (26/14; p = 3,4e-04)** | +0,4% (18/22; p = 1,0e+00) |
| linear A·p̂ + b, ligação livre | 0,0339 | 0,0179 | **-34,1% (27/13; p = 2,5e-04)** | -1,2% (19/21; p = 1,0e+00) |
| linear, ligação penalizada | **0,0335** | **0,0178** | **-34,7% (27/13; p = 1,3e-04)** | **-2,1% (27/13; p = 4,0e-02)** |
| isotônica → ligação penalizada | 0,0339 | 0,0180 | **-33,9% (26/14; p = 6,7e-04)** | -0,9% (21/19; p = 1,0e+00) |
| log-linear sem ligação | 0,0357 | 0,0181 | **-30,6% (21/19; p = 3,0e-02)** | **+4,1% (11/29; p = 4,7e-03)** |
| log-linear, ligação penalizada | 0,0354 | 0,0181 | **-31,0% (21/19; p = 2,9e-02)** | **+3,4% (9/31; p = 3,6e-03)** |
| núcleo nas estimativas | 0,0396 | 0,0266 | -22,8% (22/18; p = 1,0e+00) | **+15,7% (12/28; p = 3,1e-04)** |
| boosting, só a própria classe | 0,0344 | 0,0180 | **-33,0% (23/17; p = 2,4e-03)** | +0,4% (12/28; p = 1,0e+00) |
| boosting, todas as classes | 0,0339 | 0,0182 | **-33,9% (23/17; p = 2,1e-03)** | -1,0% (15/25; p = 1,0e+00) |

## Batches de 500

### CC

| variante | MAE médio | MAE mediano | × bruto | × isotônica + soma |
|---|---|---|---|---|
| bruto (raw) | 0,0659 | 0,0321 | — | **+70,0% (3/37; p = 9,0e-10)** |
| isotônica por classe + soma | 0,0388 | 0,0171 | **-41,2% (37/3; p = 9,0e-10)** | — |
| linear, uma reta por classe | 0,0393 | 0,0174 | **-40,4% (37/3; p = 7,8e-10)** | +1,4% (14/26; p = 2,0e-01) |
| linear A·p̂ + b, ligação livre | 0,0377 | 0,0164 | **-42,8% (30/10; p = 3,5e-06)** | -2,8% (25/15; p = 2,4e-01) |
| linear, ligação penalizada | 0,0369 | **0,0153** | **-44,0% (37/3; p = 7,8e-10)** | **-4,7% (35/5; p = 2,5e-06)** |
| isotônica → ligação penalizada | 0,0374 | 0,0157 | **-43,3% (36/4; p = 7,0e-10)** | **-3,6% (31/9; p = 1,3e-03)** |
| log-linear sem ligação | 0,0386 | 0,0192 | **-41,4% (36/4; p = 3,4e-09)** | -0,3% (21/19; p = 9,2e-01) |
| log-linear, ligação penalizada | 0,0376 | 0,0187 | **-43,0% (31/9; p = 6,5e-07)** | -3,0% (21/19; p = 1,7e-01) |
| núcleo nas estimativas | 0,0412 | 0,0223 | **-37,4% (26/14; p = 4,8e-02)** | +6,4% (18/22; p = 4,1e-01) |
| boosting, só a própria classe | 0,0387 | 0,0173 | **-41,3% (36/4; p = 1,8e-09)** | -0,2% (22/18; p = 1,0e+00) |
| boosting, todas as classes | **0,0369** | 0,0158 | **-44,1% (33/7; p = 1,6e-06)** | **-4,9% (26/14; p = 2,2e-02)** |

### PCC

| variante | MAE médio | MAE mediano | × bruto | × isotônica + soma |
|---|---|---|---|---|
| bruto (raw) | 0,0618 | 0,0325 | — | **+75,5% (1/39; p = 7,8e-10)** |
| isotônica por classe + soma | 0,0352 | 0,0208 | **-43,0% (39/1; p = 7,8e-10)** | — |
| linear, uma reta por classe | 0,0364 | 0,0214 | **-41,1% (39/1; p = 7,8e-10)** | +3,4% (16/24; p = 9,4e-02) |
| linear A·p̂ + b, ligação livre | 0,0309 | 0,0163 | **-50,0% (34/6; p = 6,5e-07)** | **-12,2% (30/10; p = 7,2e-03)** |
| linear, ligação penalizada | 0,0304 | **0,0146** | **-50,8% (39/1; p = 7,8e-10)** | **-13,7% (39/1; p = 2,0e-09)** |
| isotônica → ligação penalizada | 0,0317 | 0,0153 | **-48,8% (39/1; p = 1,8e-10)** | **-10,1% (39/1; p = 3,2e-08)** |
| log-linear sem ligação | 0,0341 | 0,0232 | **-44,9% (38/2; p = 1,0e-09)** | -3,3% (26/14; p = 2,1e-01) |
| log-linear, ligação penalizada | 0,0325 | 0,0198 | **-47,5% (32/8; p = 6,5e-07)** | **-7,8% (27/13; p = 2,6e-03)** |
| núcleo nas estimativas | 0,0355 | 0,0225 | **-42,6% (26/14; p = 3,9e-02)** | +0,8% (21/19; p = 7,4e-01) |
| boosting, só a própria classe | 0,0351 | 0,0209 | **-43,2% (39/1; p = 7,8e-10)** | -0,3% (20/20; p = 1,0e+00) |
| boosting, todas as classes | **0,0304** | 0,0153 | **-50,9% (34/6; p = 2,4e-07)** | **-13,7% (27/13; p = 6,9e-04)** |

### EMQ

| variante | MAE médio | MAE mediano | × bruto | × isotônica + soma |
|---|---|---|---|---|
| bruto (raw) | 0,0336 | 0,0170 | — | **+19,6% (11/29; p = 7,0e-03)** |
| isotônica por classe + soma | 0,0281 | 0,0144 | **-16,4% (29/11; p = 7,0e-03)** | — |
| linear, uma reta por classe | 0,0280 | **0,0140** | **-16,7% (29/11; p = 6,2e-03)** | -0,4% (26/14; p = 1,0e+00) |
| linear A·p̂ + b, ligação livre | 0,0286 | 0,0162 | **-15,0% (30/10; p = 1,0e-02)** | +1,6% (21/19; p = 9,4e-01) |
| linear, ligação penalizada | **0,0276** | 0,0141 | **-18,1% (30/10; p = 2,0e-03)** | **-2,0% (33/7; p = 2,1e-05)** |
| isotônica → ligação penalizada | 0,0281 | 0,0142 | **-16,4% (29/11; p = 1,2e-02)** | -0,1% (24/16; p = 1,0e+00) |
| log-linear sem ligação | 0,0289 | 0,0141 | -14,0% (24/16; p = 3,8e-01) | **+2,8% (9/31; p = 2,6e-03)** |
| log-linear, ligação penalizada | 0,0291 | 0,0161 | -13,6% (24/16; p = 4,6e-01) | **+3,4% (7/33; p = 6,8e-05)** |
| núcleo nas estimativas | 0,0339 | 0,0223 | +0,7% (16/24; p = 9,2e-01) | **+20,5% (7/33; p = 8,1e-06)** |
| boosting, só a própria classe | 0,0281 | 0,0141 | **-16,5% (27/13; p = 3,3e-02)** | -0,1% (17/23; p = 1,0e+00) |
| boosting, todas as classes | 0,0286 | 0,0152 | **-14,9% (28/12; p = 4,3e-02)** | +1,7% (13/27; p = 4,8e-01) |

### AC

| variante | MAE médio | MAE mediano | × bruto | × isotônica + soma |
|---|---|---|---|---|
| bruto (raw) | 0,0518 | 0,0245 | — | **+37,2% (19/21; p = 3,6e-02)** |
| isotônica por classe + soma | 0,0378 | 0,0158 | **-27,1% (21/19; p = 3,6e-02)** | — |
| linear, uma reta por classe | 0,0381 | 0,0159 | **-26,4% (22/18; p = 4,9e-02)** | +1,0% (22/18; p = 1,0e+00) |
| linear A·p̂ + b, ligação livre | 0,0374 | 0,0172 | -27,7% (20/20; p = 6,8e-02) | -0,8% (15/25; p = 6,8e-01) |
| linear, ligação penalizada | **0,0368** | **0,0156** | **-28,9% (23/17; p = 3,8e-02)** | **-2,5% (31/9; p = 1,0e-02)** |
| isotônica → ligação penalizada | 0,0378 | 0,0158 | -27,1% (20/20; p = 7,9e-02) | -0,0% (18/22; p = 1,0e+00) |
| log-linear sem ligação | 0,0407 | 0,0184 | -21,4% (17/23; p = 9,4e-01) | **+7,9% (10/30; p = 1,2e-04)** |
| log-linear, ligação penalizada | 0,0410 | 0,0185 | -20,8% (17/23; p = 1,0e+00) | **+8,6% (3/37; p = 5,5e-10)** |
| núcleo nas estimativas | 0,0440 | 0,0239 | -15,0% (19/21; p = 1,0e+00) | **+16,6% (9/31; p = 1,5e-05)** |
| boosting, só a própria classe | 0,0379 | 0,0159 | -26,8% (19/21; p = 7,6e-02) | +0,5% (16/24; p = 1,0e+00) |
| boosting, todas as classes | 0,0375 | 0,0160 | -27,7% (20/20; p = 5,9e-02) | -0,8% (11/29; p = 4,8e-01) |

### PACC

| variante | MAE médio | MAE mediano | × bruto | × isotônica + soma |
|---|---|---|---|---|
| bruto (raw) | 0,0379 | 0,0238 | — | +26,4% (23/17; p = 2,7e-01) |
| isotônica por classe + soma | 0,0300 | 0,0148 | -20,9% (17/23; p = 2,7e-01) | — |
| linear, uma reta por classe | 0,0300 | 0,0146 | -20,7% (16/24; p = 5,3e-01) | +0,2% (25/15; p = 1,0e+00) |
| linear A·p̂ + b, ligação livre | 0,0303 | 0,0163 | -19,9% (16/24; p = 5,8e-01) | +1,2% (16/24; p = 6,6e-01) |
| linear, ligação penalizada | **0,0296** | **0,0145** | -21,9% (17/23; p = 3,8e-01) | **-1,3% (32/8; p = 2,7e-03)** |
| isotônica → ligação penalizada | 0,0304 | 0,0148 | -19,9% (17/23; p = 7,3e-01) | +1,3% (15/25; p = 1,0e+00) |
| log-linear sem ligação | 0,0325 | 0,0150 | -14,3% (14/26; p = 1,0e+00) | **+8,4% (11/29; p = 8,6e-04)** |
| log-linear, ligação penalizada | 0,0330 | 0,0158 | -13,0% (15/25; p = 1,0e+00) | **+10,0% (1/39; p = 3,3e-11)** |
| núcleo nas estimativas | 0,0371 | 0,0233 | -2,2% (13/27; p = 9,0e-01) | **+23,7% (4/36; p = 6,1e-09)** |
| boosting, só a própria classe | 0,0301 | 0,0147 | -20,5% (16/24; p = 5,2e-01) | +0,5% (16/24; p = 1,0e+00) |
| boosting, todas as classes | 0,0306 | 0,0153 | -19,1% (17/23; p = 5,0e-01) | **+2,2% (7/33; p = 4,9e-02)** |

### FM

| variante | MAE médio | MAE mediano | × bruto | × isotônica + soma |
|---|---|---|---|---|
| bruto (raw) | 0,0424 | 0,0245 | — | **+29,0% (16/24; p = 4,8e-02)** |
| isotônica por classe + soma | 0,0328 | 0,0162 | **-22,5% (24/16; p = 4,8e-02)** | — |
| linear, uma reta por classe | 0,0328 | **0,0161** | -22,6% (23/17; p = 8,6e-02) | -0,1% (23/17; p = 1,0e+00) |
| linear A·p̂ + b, ligação livre | 0,0332 | 0,0167 | -21,6% (23/17; p = 7,7e-02) | +1,1% (14/26; p = 4,3e-01) |
| linear, ligação penalizada | **0,0322** | 0,0161 | **-23,9% (24/16; p = 3,8e-02)** | **-1,8% (32/8; p = 2,0e-03)** |
| isotônica → ligação penalizada | 0,0330 | 0,0161 | -22,1% (22/18; p = 2,6e-01) | +0,6% (17/23; p = 1,0e+00) |
| log-linear sem ligação | 0,0357 | 0,0166 | -15,8% (16/24; p = 1,0e+00) | **+8,7% (8/32; p = 1,6e-04)** |
| log-linear, ligação penalizada | 0,0363 | 0,0173 | -14,4% (16/24; p = 1,0e+00) | **+10,4% (2/38; p = 9,9e-09)** |
| núcleo nas estimativas | 0,0389 | 0,0244 | -8,2% (15/25; p = 1,0e+00) | **+18,4% (8/32; p = 1,2e-07)** |
| boosting, só a própria classe | 0,0328 | 0,0161 | -22,5% (20/20; p = 1,4e-01) | +0,0% (16/24; p = 1,0e+00) |
| boosting, todas as classes | 0,0334 | 0,0165 | -21,2% (20/20; p = 2,0e-01) | +1,7% (10/30; p = 7,4e-02) |

### MS

| variante | MAE médio | MAE mediano | × bruto | × isotônica + soma |
|---|---|---|---|---|
| bruto (raw) | 0,0485 | 0,0256 | — | +57,4% (19/21; p = 2,6e-01) |
| isotônica por classe + soma | **0,0308** | 0,0146 | -36,5% (21/19; p = 2,6e-01) | — |
| linear, uma reta por classe | 0,0310 | **0,0143** | -36,1% (20/20; p = 3,4e-01) | +0,5% (22/18; p = 1,0e+00) |
| linear A·p̂ + b, ligação livre | 0,0314 | 0,0163 | -35,3% (17/23; p = 5,8e-01) | **+1,8% (11/29; p = 1,6e-02)** |
| linear, ligação penalizada | 0,0309 | 0,0143 | -36,3% (20/20; p = 3,8e-01) | +0,2% (27/13; p = 2,9e-01) |
| isotônica → ligação penalizada | 0,0314 | 0,0144 | -35,1% (18/22; p = 7,3e-01) | **+2,1% (10/30; p = 1,6e-02)** |
| log-linear sem ligação | 0,0330 | 0,0150 | -32,0% (16/24; p = 1,0e+00) | **+7,0% (12/28; p = 8,6e-04)** |
| log-linear, ligação penalizada | 0,0333 | 0,0159 | -31,3% (15/25; p = 1,0e+00) | **+8,1% (5/35; p = 9,9e-09)** |
| núcleo nas estimativas | 0,0371 | 0,0233 | -23,5% (14/26; p = 1,0e+00) | **+20,4% (7/33; p = 6,3e-08)** |
| boosting, só a própria classe | 0,0310 | 0,0143 | -36,0% (20/20; p = 3,4e-01) | +0,8% (15/25; p = 1,7e-01) |
| boosting, todas as classes | 0,0315 | 0,0153 | -35,1% (16/24; p = 5,0e-01) | **+2,1% (7/33; p = 2,2e-05)** |

### MM

| variante | MAE médio | MAE mediano | × bruto | × isotônica + soma |
|---|---|---|---|---|
| bruto (raw) | 0,0370 | 0,0218 | — | +27,1% (25/15; p = 3,5e-01) |
| isotônica por classe + soma | 0,0291 | 0,0145 | -21,3% (15/25; p = 3,5e-01) | — |
| linear, uma reta por classe | 0,0292 | 0,0143 | -21,1% (16/24; p = 5,3e-01) | +0,2% (20/20; p = 1,0e+00) |
| linear A·p̂ + b, ligação livre | 0,0297 | 0,0160 | -19,7% (16/24; p = 5,8e-01) | +2,1% (13/27; p = 1,8e-01) |
| linear, ligação penalizada | **0,0290** | **0,0143** | -21,8% (16/24; p = 3,8e-01) | **-0,7% (30/10; p = 3,3e-02)** |
| isotônica → ligação penalizada | 0,0296 | 0,0143 | -20,2% (15/25; p = 7,3e-01) | +1,4% (14/26; p = 1,0e+00) |
| log-linear sem ligação | 0,0314 | 0,0145 | -15,1% (13/27; p = 1,0e+00) | **+7,9% (10/30; p = 4,7e-04)** |
| log-linear, ligação penalizada | 0,0319 | 0,0156 | -13,8% (13/27; p = 1,0e+00) | **+9,5% (0/40; p = 1,8e-11)** |
| núcleo nas estimativas | 0,0364 | 0,0231 | -1,8% (11/29; p = 3,4e-01) | **+24,8% (2/38; p = 2,5e-10)** |
| boosting, só a própria classe | 0,0293 | 0,0143 | -20,9% (15/25; p = 5,2e-01) | +0,5% (12/28; p = 5,3e-01) |
| boosting, todas as classes | 0,0298 | 0,0152 | -19,4% (15/25; p = 5,0e-01) | **+2,4% (7/33; p = 1,2e-02)** |

### HDy

| variante | MAE médio | MAE mediano | × bruto | × isotônica + soma |
|---|---|---|---|---|
| bruto (raw) | 0,0379 | 0,0196 | — | **+28,3% (6/34; p = 1,7e-04)** |
| isotônica por classe + soma | 0,0296 | 0,0149 | **-22,1% (34/6; p = 1,7e-04)** | — |
| linear, uma reta por classe | 0,0296 | 0,0145 | **-22,0% (33/7; p = 5,0e-04)** | +0,1% (26/14; p = 1,0e+00) |
| linear A·p̂ + b, ligação livre | 0,0308 | 0,0172 | **-18,8% (30/10; p = 1,0e-02)** | **+4,2% (9/31; p = 4,5e-03)** |
| linear, ligação penalizada | **0,0295** | 0,0145 | **-22,3% (32/8; p = 1,1e-03)** | -0,3% (28/12; p = 1,1e-01) |
| isotônica → ligação penalizada | 0,0299 | 0,0146 | **-21,2% (31/9; p = 6,4e-03)** | +1,1% (14/26; p = 1,0e+00) |
| log-linear sem ligação | 0,0309 | **0,0145** | **-18,6% (31/9; p = 2,7e-02)** | **+4,5% (13/27; p = 3,0e-03)** |
| log-linear, ligação penalizada | 0,0314 | 0,0166 | -17,1% (28/12; p = 9,2e-02) | **+6,3% (2/38; p = 1,0e-10)** |
| núcleo nas estimativas | 0,0360 | 0,0230 | -5,1% (13/27; p = 9,2e-01) | **+21,8% (8/32; p = 9,7e-08)** |
| boosting, só a própria classe | 0,0296 | 0,0145 | **-22,0% (32/8; p = 9,2e-04)** | +0,1% (16/24; p = 1,0e+00) |
| boosting, todas as classes | 0,0306 | 0,0157 | **-19,4% (29/11; p = 2,1e-02)** | **+3,4% (6/34; p = 8,9e-03)** |

### KDEyML

| variante | MAE médio | MAE mediano | × bruto | × isotônica + soma |
|---|---|---|---|---|
| bruto (raw) | 0,0438 | 0,0206 | — | **+55,4% (18/22; p = 2,5e-02)** |
| isotônica por classe + soma | 0,0282 | 0,0148 | **-35,7% (22/18; p = 2,5e-02)** | — |
| linear, uma reta por classe | 0,0284 | 0,0145 | **-35,2% (22/18; p = 4,0e-02)** | +0,7% (23/17; p = 1,0e+00) |
| linear A·p̂ + b, ligação livre | 0,0285 | 0,0172 | **-35,0% (23/17; p = 4,2e-02)** | +1,0% (18/22; p = 6,8e-01) |
| linear, ligação penalizada | **0,0278** | **0,0145** | **-36,7% (24/16; p = 3,1e-02)** | **-1,6% (31/9; p = 3,3e-02)** |
| isotônica → ligação penalizada | 0,0283 | 0,0145 | -35,5% (20/20; p = 6,9e-02) | +0,3% (17/23; p = 1,0e+00) |
| log-linear sem ligação | 0,0302 | 0,0145 | -31,2% (18/22; p = 8,3e-01) | **+6,9% (9/31; p = 1,1e-03)** |
| log-linear, ligação penalizada | 0,0304 | 0,0166 | -30,8% (18/22; p = 8,8e-01) | **+7,6% (3/37; p = 9,4e-08)** |
| núcleo nas estimativas | 0,0347 | 0,0230 | -20,9% (19/21; p = 1,0e+00) | **+22,9% (9/31; p = 6,4e-06)** |
| boosting, só a própria classe | 0,0284 | 0,0145 | -35,3% (20/20; p = 5,9e-02) | +0,6% (15/25; p = 1,0e+00) |
| boosting, todas as classes | 0,0283 | 0,0158 | -35,4% (20/20; p = 5,9e-02) | +0,4% (10/30; p = 2,8e-01) |

