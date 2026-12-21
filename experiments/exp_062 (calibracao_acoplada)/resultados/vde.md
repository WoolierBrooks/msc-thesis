# exp_062: vitórias, empates e derrotas com a resolução do batch

Pedido do orientador (21/12/2026). Empate quando a diferença de erro é menor que τ = 1/(2n): 0,005 com batch 100 e 0,001 com batch 500 (meia instância).

**Decisão batch a batch.** Em cada batch de teste, A vence B se o erro dela (AE do batch: erro absoluto médio entre as classes) for menor que o de B por pelo menos τ, perde se for maior por pelo menos τ e empata se a diferença for menor que τ. Motivo: a resolução 1/n é de um batch (as prevalências reais de um batch de n instâncias são múltiplos de 1/n), e é no batch que o erro é medido. A média de um dataset junta 30 000 batches e tem resolução muito mais fina; aplicar τ a ela misturaria resolução com precisão (a seção 4 mostra essa visão como complemento).

Contagens: 1200 tarefas (40 datasets × 30 repetições), 1.200.000 batches por quantificador e tamanho; em % dos batches. Saldo = vitórias − derrotas (pontos percentuais). Números exatos em resultados/vde.csv. Só os arquivos já gravados do exp_062 foram lidos.

## 1. Principal: linear, ligação penalizada × isotônica por classe + soma

### Batches de 100 (τ = 0,005)

| quantificador | vitórias | empates | derrotas | saldo |
|---|---|---|---|---|
| CC | 18,5% | 69,2% | 12,3% | +6,1 |
| PCC | 24,5% | 64,2% | 11,3% | +13,2 |
| EMQ | 14,1% | 75,3% | 10,6% | +3,6 |
| AC | 17,0% | 71,4% | 11,6% | +5,3 |
| PACC | 14,6% | 74,4% | 11,0% | +3,5 |
| FM | 16,1% | 71,8% | 12,1% | +4,0 |
| MS | 10,7% | 78,8% | 10,5% | +0,2 |
| MM | 13,5% | 75,8% | 10,7% | +2,9 |
| HDy | 13,1% | 75,7% | 11,2% | +1,9 |
| KDEyML | 14,1% | 75,9% | 10,0% | +4,0 |
| **todos** | **15,6%** | **73,3%** | **11,1%** | **+4,5** |

### Batches de 500 (τ = 0,001)

| quantificador | vitórias | empates | derrotas | saldo |
|---|---|---|---|---|
| CC | 40,9% | 39,0% | 20,1% | +20,7 |
| PCC | 53,2% | 30,1% | 16,6% | +36,6 |
| EMQ | 31,9% | 46,9% | 21,2% | +10,7 |
| AC | 29,6% | 49,1% | 21,2% | +8,4 |
| PACC | 28,6% | 49,7% | 21,7% | +7,0 |
| FM | 31,4% | 44,6% | 24,0% | +7,3 |
| MS | 23,7% | 54,1% | 22,2% | +1,5 |
| MM | 26,6% | 51,9% | 21,5% | +5,1 |
| HDy | 27,2% | 50,4% | 22,4% | +4,9 |
| KDEyML | 28,1% | 51,5% | 20,4% | +7,7 |
| **todos** | **32,1%** | **46,7%** | **21,1%** | **+11,0** |

## 2. Cada calibração × bruto (sem calibração)

Cada célula: vitórias / empates / derrotas da variante da linha, em % dos batches.

### Batches de 100 (τ = 0,005)

| variante | CC | PCC | EMQ | AC | PACC | FM | MS | MM | HDy | KDEyML | todos |
|---|---|---|---|---|---|---|---|---|---|---|---|
| isotônica por classe + soma | 53/37/10 | 55/37/8 | 43/46/11 | 49/40/11 | 45/44/12 | 49/39/12 | 47/42/11 | 43/45/12 | 65/24/10 | 47/43/10 | **50/40/11** |
| linear, uma reta por classe | 54/36/10 | 59/33/8 | 43/45/12 | 48/40/12 | 44/44/12 | 48/40/12 | 47/42/11 | 43/45/12 | 63/26/11 | 46/44/10 | **49/39/11** |
| linear A·p̂ + b, ligação livre | 53/37/10 | 58/35/6 | 42/46/12 | 49/39/12 | 45/43/12 | 49/39/12 | 47/41/11 | 44/44/12 | 63/26/11 | 47/43/10 | **50/39/11** |
| linear, ligação penalizada | 56/34/10 | 64/30/6 | 44/44/11 | 49/39/12 | 45/43/12 | 50/38/12 | 47/42/11 | 44/44/12 | 64/25/11 | 47/43/10 | **51/38/11** |
| isotônica → ligação penalizada | 56/34/10 | 62/32/6 | 44/43/13 | 49/38/13 | 45/42/14 | 50/36/14 | 48/40/13 | 44/43/14 | 64/24/12 | 47/42/12 | **51/37/12** |
| log-linear sem ligação | 55/34/12 | 58/33/8 | 43/43/14 | 48/37/15 | 43/41/16 | 47/35/17 | 47/39/14 | 42/42/16 | 62/25/13 | 45/42/13 | **49/37/14** |
| log-linear, ligação penalizada | 54/35/12 | 56/36/8 | 42/43/14 | 48/36/16 | 44/40/16 | 48/34/18 | 47/38/15 | 43/41/16 | 62/25/13 | 46/41/13 | **49/37/14** |
| núcleo nas estimativas | 51/12/37 | 52/21/27 | 40/17/43 | 47/12/42 | 42/15/43 | 46/16/37 | 46/13/40 | 41/14/45 | 49/19/32 | 45/12/43 | **46/15/39** |
| boosting, só a própria classe | 55/35/10 | 59/33/8 | 44/44/13 | 49/39/13 | 44/43/13 | 49/38/13 | 47/41/12 | 43/44/13 | 64/24/12 | 46/42/12 | **50/38/12** |
| boosting, todas as classes | 54/36/10 | 59/35/7 | 44/43/13 | 50/37/13 | 45/41/14 | 50/36/14 | 48/39/13 | 44/42/14 | 64/24/12 | 47/41/12 | **50/37/12** |

### Batches de 500 (τ = 0,001)

| variante | CC | PCC | EMQ | AC | PACC | FM | MS | MM | HDy | KDEyML | todos |
|---|---|---|---|---|---|---|---|---|---|---|---|
| isotônica por classe + soma | 67/19/14 | 72/16/12 | 53/26/22 | 53/24/23 | 49/26/24 | 56/19/24 | 53/25/22 | 47/28/25 | 62/16/22 | 53/27/21 | **57/22/21** |
| linear, uma reta por classe | 68/17/14 | 74/16/10 | 53/26/22 | 51/26/23 | 48/28/24 | 55/21/24 | 51/27/22 | 46/29/25 | 62/16/22 | 52/28/21 | **56/23/21** |
| linear A·p̂ + b, ligação livre | 65/16/19 | 74/11/16 | 48/27/25 | 52/24/24 | 48/27/25 | 55/20/25 | 51/25/23 | 46/28/26 | 57/18/25 | 50/28/22 | **55/22/23** |
| linear, ligação penalizada | 71/17/12 | 79/15/6 | 55/25/21 | 52/26/22 | 49/28/23 | 56/21/24 | 52/27/22 | 47/29/24 | 62/16/22 | 52/28/20 | **57/23/20** |
| isotônica → ligação penalizada | 70/17/13 | 78/15/7 | 53/24/23 | 52/23/26 | 48/25/27 | 55/18/27 | 51/24/25 | 46/26/28 | 61/15/24 | 52/25/23 | **57/21/22** |
| log-linear sem ligação | 66/17/17 | 72/17/11 | 50/24/25 | 49/22/29 | 45/25/30 | 50/16/34 | 50/23/27 | 43/26/32 | 58/15/27 | 50/25/26 | **53/21/26** |
| log-linear, ligação penalizada | 63/17/21 | 70/15/15 | 46/26/28 | 49/20/31 | 45/23/31 | 50/15/35 | 50/21/29 | 43/24/33 | 55/16/29 | 49/24/27 | **52/20/28** |
| núcleo nas estimativas | 53/7/40 | 54/11/34 | 40/6/55 | 45/2/53 | 41/3/56 | 46/3/51 | 46/3/51 | 38/3/59 | 41/4/55 | 47/3/51 | **45/4/51** |
| boosting, só a própria classe | 68/17/15 | 73/16/10 | 52/24/24 | 52/22/26 | 49/24/27 | 55/18/27 | 52/23/25 | 46/25/28 | 61/15/23 | 52/24/24 | **56/21/23** |
| boosting, todas as classes | 66/17/17 | 75/13/12 | 50/24/26 | 52/21/27 | 49/23/28 | 56/16/28 | 52/22/26 | 47/24/30 | 59/16/25 | 52/23/25 | **56/20/24** |

## 3. Cada calibração × linear com ligação livre (lin_conj, exp_060)

Cada célula: vitórias / empates / derrotas da variante da linha, em % dos batches.

### Batches de 100 (τ = 0,005)

| variante | CC | PCC | EMQ | AC | PACC | FM | MS | MM | HDy | KDEyML | todos |
|---|---|---|---|---|---|---|---|---|---|---|---|
| isotônica por classe + soma | 13/68/19 | 13/61/26 | 12/73/15 | 13/70/18 | 13/72/15 | 15/68/17 | 12/77/11 | 12/74/14 | 13/73/14 | 11/74/15 | **13/71/16** |
| linear, uma reta por classe | 11/71/18 | 12/62/25 | 9/80/11 | 9/75/15 | 9/79/12 | 11/76/13 | 7/86/7 | 8/81/11 | 9/81/10 | 8/80/12 | **9/77/14** |
| linear, ligação penalizada | 4/93/3 | 5/91/4 | 4/93/3 | 4/93/3 | 5/92/3 | 5/91/3 | 3/94/3 | 4/93/3 | 5/91/4 | 3/94/3 | **4/93/3** |
| isotônica → ligação penalizada | 12/76/12 | 13/71/16 | 10/80/10 | 10/78/12 | 10/79/11 | 11/77/12 | 8/83/9 | 9/81/10 | 11/79/11 | 8/82/9 | **10/79/11** |
| log-linear sem ligação | 13/68/18 | 14/60/26 | 10/73/17 | 9/71/20 | 9/72/19 | 10/68/22 | 8/78/14 | 8/74/18 | 11/71/18 | 8/75/17 | **10/71/19** |
| log-linear, ligação penalizada | 13/73/14 | 13/68/19 | 9/76/14 | 9/73/18 | 9/75/17 | 9/72/19 | 8/79/14 | 8/76/16 | 11/73/16 | 8/78/14 | **10/74/16** |
| núcleo nas estimativas | 14/42/44 | 14/41/44 | 11/42/47 | 11/40/49 | 11/41/48 | 13/44/43 | 9/49/42 | 10/41/49 | 11/45/44 | 9/43/48 | **11/43/46** |
| boosting, só a própria classe | 13/69/18 | 13/62/25 | 11/75/14 | 11/72/17 | 12/74/15 | 14/70/16 | 10/80/11 | 11/76/14 | 12/75/13 | 10/76/14 | **12/73/16** |
| boosting, todas as classes | 14/73/13 | 15/71/14 | 12/76/12 | 12/74/13 | 12/75/13 | 14/72/14 | 10/79/11 | 11/77/12 | 12/76/12 | 10/79/11 | **12/75/12** |

### Batches de 500 (τ = 0,001)

| variante | CC | PCC | EMQ | AC | PACC | FM | MS | MM | HDy | KDEyML | todos |
|---|---|---|---|---|---|---|---|---|---|---|---|
| isotônica por classe + soma | 33/29/39 | 31/20/50 | 34/36/30 | 35/37/29 | 35/38/28 | 39/30/30 | 34/43/23 | 34/40/26 | 39/35/25 | 34/39/27 | **35/35/31** |
| linear, uma reta por classe | 32/30/38 | 32/19/50 | 33/41/26 | 32/42/26 | 32/44/24 | 36/37/27 | 29/54/17 | 31/47/22 | 37/43/21 | 31/45/24 | **32/40/27** |
| linear, ligação penalizada | 25/63/11 | 28/59/13 | 27/62/11 | 26/62/11 | 28/60/12 | 31/55/14 | 25/64/11 | 26/62/12 | 33/54/13 | 24/66/10 | **28/61/12** |
| isotônica → ligação penalizada | 34/38/28 | 36/30/34 | 33/42/25 | 33/41/27 | 32/41/27 | 37/35/28 | 29/48/23 | 31/44/25 | 38/38/25 | 32/44/24 | **34/40/27** |
| log-linear sem ligação | 32/26/42 | 32/14/54 | 32/34/34 | 28/35/37 | 29/36/36 | 31/26/43 | 27/44/29 | 27/39/34 | 35/32/33 | 29/39/32 | **30/33/37** |
| log-linear, ligação penalizada | 28/36/36 | 31/20/49 | 25/41/34 | 22/41/37 | 23/41/36 | 24/32/44 | 21/49/31 | 20/44/36 | 27/39/34 | 22/45/32 | **24/39/37** |
| núcleo nas estimativas | 30/13/57 | 32/9/59 | 27/10/63 | 27/10/63 | 26/10/65 | 29/10/61 | 24/19/57 | 24/12/64 | 29/10/61 | 27/11/62 | **27/11/61** |
| boosting, só a própria classe | 33/28/39 | 33/17/50 | 35/34/31 | 34/36/30 | 35/36/29 | 39/29/32 | 32/44/24 | 33/39/28 | 39/35/26 | 33/38/29 | **35/34/32** |
| boosting, todas as classes | 32/41/27 | 35/34/31 | 32/40/28 | 31/40/28 | 31/40/28 | 36/34/30 | 28/47/25 | 29/44/27 | 34/39/27 | 31/43/26 | **32/40/28** |

## 4. Complemento: o mesmo τ aplicado ao MAE médio de cada dataset

Para cada dataset, a diferença entre os MAEs médios (média dos 1000 batches de teste e das 30 repetições) da comparação principal. Vitória se a linear com ligação penalizada erra menos por pelo menos τ; empate se a diferença é menor que τ. Número de datasets (de 40).

| quantificador | batch 100: vitórias / empates / derrotas | batch 500: vitórias / empates / derrotas |
|---|---|---|
| CC | 2 / 38 / 0 | 19 / 20 / 1 |
| PCC | 7 / 33 / 0 | 26 / 13 / 1 |
| EMQ | 0 / 40 / 0 | 8 / 32 / 0 |
| AC | 2 / 38 / 0 | 9 / 29 / 2 |
| PACC | 1 / 39 / 0 | 7 / 32 / 1 |
| FM | 1 / 39 / 0 | 7 / 32 / 1 |
| MS | 0 / 40 / 0 | 1 / 37 / 2 |
| MM | 0 / 40 / 0 | 5 / 33 / 2 |
| HDy | 1 / 39 / 0 | 5 / 33 / 2 |
| KDEyML | 1 / 39 / 0 | 8 / 29 / 3 |

