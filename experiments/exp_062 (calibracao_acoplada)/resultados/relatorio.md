# exp_062: correção que liga as classes, regularizada e não linear — relatório

Tarefas concluídas: 1200 de 1200 (40 datasets; de 30 a 30 repetições por dataset). Unidade dos testes: o dataset. Wilcoxon pareado bilateral, Holm entre os 10 quantificadores de cada comparação, α = 0,05. '*' = diferença significativa; ganha/perde contam quantificadores com diferença significativa a favor/contra.

Conferência contra o exp_059/060 (diferença máxima por batch): bruto 0.0e+00, lin_conj 0.0e+00, lin_classe 0.0e+00, iso_l1_soma 0.0e+00. Tempo de CPU por família (horas): iso 2.3, lin 1.0, dir 154.4, nw 23.9, hgb 57.5, stack 1.7.

## 1. Cada correção que liga as classes contra a isotônica por classe + soma

- **linear A·p̂ + b, ligação livre** (lin_conj)
  - batch 100: melhor em 1, pior em 0, sem diferença em 9; CC -1,7%, PCC -6,9%*, EMQ -0,2%, AC -2,1%, PACC -0,6%, FM -0,5%, MS +0,3%, MM -0,5%, HDy +0,7%, KDEyML -1,2%
  - batch 500: melhor em 1, pior em 2, sem diferença em 7; CC -2,8%, PCC -12,2%*, EMQ +1,6%, AC -0,8%, PACC +1,2%, FM +1,1%, MS +1,8%*, MM +2,1%, HDy +4,2%*, KDEyML +1,0%
- **linear, ligação penalizada** (lin_odir)
  - batch 100: melhor em 8, pior em 0, sem diferença em 2; CC -2,5%*, PCC -7,7%*, EMQ -1,6%*, AC -2,6%*, PACC -1,7%*, FM -1,8%*, MS -0,4%, MM -1,4%*, HDy -0,7%, KDEyML -2,1%*
  - batch 500: melhor em 8, pior em 0, sem diferença em 2; CC -4,7%*, PCC -13,7%*, EMQ -2,0%*, AC -2,5%*, PACC -1,3%*, FM -1,8%*, MS +0,2%, MM -0,7%*, HDy -0,3%, KDEyML -1,6%*
- **isotônica → ligação penalizada** (iso_lin_odir)
  - batch 100: melhor em 2, pior em 0, sem diferença em 8; CC -2,7%*, PCC -6,0%*, EMQ -0,8%, AC -1,4%, PACC -0,2%, FM -0,4%, MS +0,6%, MM -0,2%, HDy -0,2%, KDEyML -0,9%
  - batch 500: melhor em 2, pior em 1, sem diferença em 7; CC -3,6%*, PCC -10,1%*, EMQ -0,1%, AC -0,0%, PACC +1,3%, FM +0,6%, MS +2,1%*, MM +1,4%, HDy +1,1%, KDEyML +0,3%
- **log-linear, ligação penalizada** (dir_odir)
  - batch 100: melhor em 1, pior em 8, sem diferença em 1; CC -2,4%, PCC -4,5%*, EMQ +2,3%*, AC +3,7%*, PACC +4,6%*, FM +5,2%*, MS +4,1%*, MM +4,4%*, HDy +3,2%*, KDEyML +3,4%*
  - batch 500: melhor em 1, pior em 8, sem diferença em 1; CC -3,0%, PCC -7,8%*, EMQ +3,4%*, AC +8,6%*, PACC +10,0%*, FM +10,4%*, MS +8,1%*, MM +9,5%*, HDy +6,3%*, KDEyML +7,6%*
- **núcleo nas estimativas** (nw)
  - batch 100: melhor em 0, pior em 8, sem diferença em 2; CC +6,8%, PCC +3,5%, EMQ +14,9%*, AC +12,0%*, PACC +14,9%*, FM +10,6%*, MS +13,8%*, MM +16,3%*, HDy +13,1%*, KDEyML +15,7%*
  - batch 500: melhor em 0, pior em 8, sem diferença em 2; CC +6,4%, PCC +0,8%, EMQ +20,5%*, AC +16,6%*, PACC +23,7%*, FM +18,4%*, MS +20,4%*, MM +24,8%*, HDy +21,8%*, KDEyML +22,9%*
- **boosting, todas as classes** (hgb)
  - batch 100: melhor em 2, pior em 0, sem diferença em 8; CC -3,5%*, PCC -8,0%*, EMQ -0,5%, AC -2,4%, PACC -0,3%, FM -0,8%, MS +0,2%, MM -0,2%, HDy -0,0%, KDEyML -1,0%
  - batch 500: melhor em 2, pior em 4, sem diferença em 4; CC -4,9%*, PCC -13,7%*, EMQ +1,7%, AC -0,8%, PACC +2,2%*, FM +1,7%, MS +2,1%*, MM +2,4%*, HDy +3,4%*, KDEyML +0,4%

## 2. Efeito da ligação dentro de cada família (com ligação × sem ligação)

- **linear, ligação penalizada × linear, uma reta por classe**
  - batch 100: melhor em 10, pior em 0, sem diferença em 0; CC -3,4%*, PCC -9,6%*, EMQ -1,8%*, AC -3,7%*, PACC -1,9%*, FM -2,1%*, MS -0,8%*, MM -1,6%*, HDy -1,2%*, KDEyML -2,5%*
  - batch 500: melhor em 4, pior em 0, sem diferença em 6; CC -6,0%*, PCC -16,5%*, EMQ -1,6%*, AC -3,5%*, PACC -1,5%, FM -1,7%, MS -0,3%, MM -0,9%, HDy -0,4%, KDEyML -2,3%
- **linear A·p̂ + b, ligação livre × linear, uma reta por classe**
  - batch 100: melhor em 1, pior em 0, sem diferença em 9; CC -2,6%, PCC -8,8%*, EMQ -0,4%, AC -3,2%, PACC -0,8%, FM -0,8%, MS -0,1%, MM -0,7%, HDy +0,2%, KDEyML -1,5%
  - batch 500: melhor em 1, pior em 2, sem diferença em 7; CC -4,1%, PCC -15,1%*, EMQ +2,0%, AC -1,8%, PACC +1,0%, FM +1,2%, MS +1,3%*, MM +1,8%, HDy +4,1%*, KDEyML +0,3%
- **log-linear, ligação penalizada × log-linear sem ligação**
  - batch 100: melhor em 1, pior em 0, sem diferença em 9; CC -2,5%, PCC -2,5%*, EMQ -0,6%, AC -0,9%, PACC +0,0%, FM -0,1%, MS +0,1%, MM -0,1%, HDy -0,1%, KDEyML -0,6%
  - batch 500: melhor em 1, pior em 5, sem diferença em 4; CC -2,7%, PCC -4,7%*, EMQ +0,6%, AC +0,7%, PACC +1,5%*, FM +1,6%*, MS +1,1%*, MM +1,5%*, HDy +1,8%*, KDEyML +0,6%
- **boosting, todas as classes × boosting, só a própria classe**
  - batch 100: melhor em 1, pior em 0, sem diferença em 9; CC -3,4%, PCC -7,6%*, EMQ -0,4%, AC -2,9%, PACC -0,7%, FM -1,0%, MS -0,2%, MM -0,6%, HDy -0,1%, KDEyML -1,4%
  - batch 500: melhor em 2, pior em 2, sem diferença em 6; CC -4,7%*, PCC -13,5%*, EMQ +1,9%, AC -1,2%, PACC +1,8%, FM +1,6%, MS +1,4%*, MM +1,9%, HDy +3,3%*, KDEyML -0,2%
- **isotônica → ligação penalizada × isotônica por classe + soma**
  - batch 100: melhor em 2, pior em 0, sem diferença em 8; CC -2,7%*, PCC -6,0%*, EMQ -0,8%, AC -1,4%, PACC -0,2%, FM -0,4%, MS +0,6%, MM -0,2%, HDy -0,2%, KDEyML -0,9%
  - batch 500: melhor em 2, pior em 1, sem diferença em 7; CC -3,6%*, PCC -10,1%*, EMQ -0,1%, AC -0,0%, PACC +1,3%, FM +0,6%, MS +2,1%*, MM +1,4%, HDy +1,1%, KDEyML +0,3%

## 3. Contra o bruto (quantos dos 10 quantificadores cada variante melhora / piora)

| variante | batch 100 | batch 500 |
|---|---|---|
| isotônica por classe + soma | 10 / 0 / 0 | 7 / 0 / 3 |
| linear, uma reta por classe | 10 / 0 / 0 | 6 / 0 / 4 |
| linear A·p̂ + b, ligação livre | 10 / 0 / 0 | 5 / 0 / 5 |
| linear, ligação penalizada | 10 / 0 / 0 | 7 / 0 / 3 |
| isotônica → ligação penalizada | 10 / 0 / 0 | 4 / 0 / 6 |
| log-linear sem ligação | 6 / 0 / 4 | 3 / 0 / 7 |
| log-linear, ligação penalizada | 6 / 0 / 4 | 2 / 0 / 8 |
| núcleo nas estimativas | 1 / 0 / 9 | 2 / 0 / 8 |
| boosting, só a própria classe | 10 / 0 / 0 | 4 / 0 / 6 |
| boosting, todas as classes | 10 / 0 / 0 | 4 / 0 / 6 |

## 4. Quanto de ligação a validação cruzada escolheu

Fração das escolhas (tarefa × quantificador) com penalidade infinita (sem ligação), zero (ligação livre) ou intermediária, na ligação penalizada linear.

| variante | batch | sem ligação | intermediária | livre |
|---|---|---|---|---|
| linear, ligação penalizada | 100 | 21% | 72% | 7% |
| linear, ligação penalizada | 500 | 30% | 65% | 5% |
| isotônica → ligação penalizada | 100 | 19% | 74% | 8% |
| isotônica → ligação penalizada | 500 | 28% | 66% | 6% |

Log-linear com ligação (dir_odir): fração de cada penalidade escolhida (maior = menos ligação).

- batch 100: 0.0001: 25%, 0.001: 13%, 0.01: 4%, 0.1: 4%, 1: 55%
- batch 500: 0.0001: 18%, 0.001: 9%, 0.01: 7%, 0.1: 5%, 1: 61%

## 4b. Robustez: Holm entre todas as variantes que ligam as classes

Foram testadas 6 variantes que ligam as classes. Aqui, o p de cada comparação com a isotônica por classe + soma é ajustado por Holm entre todas as 6 × 10 comparações de cada tamanho de batch (mais rigoroso que o Holm só entre os 10 quantificadores das seções anteriores). Também: em quantos datasets a variante erra menos/mais e a variação do MAE mediano.

- batch 100:
  - linear A·p̂ + b, ligação livre: melhor em 1 (PCC (27/13; mediana -26,4%)); pior em 0
  - linear, ligação penalizada: melhor em 3 (CC (27/13; mediana -10,3%); PCC (36/4; mediana -27,1%); FM (29/11; mediana -0,0%)); pior em 0
  - isotônica → ligação penalizada: melhor em 2 (CC (29/11; mediana -9,2%); PCC (35/5; mediana -24,0%)); pior em 0
  - log-linear, ligação penalizada: melhor em 0; pior em 7 (AC (8/32); PACC (7/33); FM (6/34); MS (10/30); MM (10/30); HDy (11/29); KDEyML (9/31))
  - núcleo nas estimativas: melhor em 0; pior em 8 (EMQ (11/29); AC (10/30); PACC (10/30); FM (11/29); MS (12/28); MM (9/31); HDy (8/32); KDEyML (12/28))
  - boosting, todas as classes: melhor em 1 (PCC (28/12; mediana -26,0%)); pior em 0
- batch 500:
  - linear A·p̂ + b, ligação livre: melhor em 1 (PCC (30/10; mediana -22,0%)); pior em 1 (HDy (9/31))
  - linear, ligação penalizada: melhor em 5 (CC (35/5; mediana -10,5%); PCC (39/1; mediana -29,9%); EMQ (33/7; mediana -2,5%); PACC (32/8; mediana -1,7%); FM (32/8; mediana -0,5%)); pior em 0
  - isotônica → ligação penalizada: melhor em 2 (CC (31/9; mediana -8,2%); PCC (39/1; mediana -26,7%)); pior em 0
  - log-linear, ligação penalizada: melhor em 1 (PCC (27/13; mediana -5,2%)); pior em 8 (EMQ (7/33); AC (3/37); PACC (1/39); FM (2/38); MS (5/35); MM (0/40); HDy (2/38); KDEyML (3/37))
  - núcleo nas estimativas: melhor em 0; pior em 8 (EMQ (7/33); AC (9/31); PACC (4/36); FM (8/32); MS (7/33); MM (2/38); HDy (8/32); KDEyML (9/31))
  - boosting, todas as classes: melhor em 1 (PCC (27/13; mediana -26,6%)); pior em 2 (MS (7/33); HDy (6/34))

## 5. Ligando também os quantificadores (uma predição por tarefa)

sel_val: a isotônica + soma do quantificador com menor erro na validação cruzada (escolha sem olhar o teste). Holm entre as 5 comparações de cada tabela.

### Batches de 100 (40 datasets)

| comparação | MAE médio da 1ª | MAE médio da 2ª | variação | ganha/perde | p (Holm) |
|---|---|---|---|---|---|
| empilhamento, todas as classes × isotônica do quantificador escolhido na validação | 0.0329 | 0.0337 | **-2,2%** | 26/14 | 2.2e-02 |
| empilhamento, só a própria classe × isotônica do quantificador escolhido na validação | 0.0327 | 0.0337 | **-3,0%** | 27/13 | 3.3e-04 |
| média das 10 isotônicas × isotônica do quantificador escolhido na validação | 0.0346 | 0.0337 | **+2,6%** | 14/26 | 2.2e-02 |
| empilhamento, todas as classes × empilhamento, só a própria classe | 0.0329 | 0.0327 | +0,8% | 17/23 | 5.4e-01 |
| empilhamento, todas as classes × média das 10 isotônicas | 0.0329 | 0.0346 | **-4,7%** | 36/4 | 6.1e-05 |

MAE médio entre os datasets (menor primeiro): empilhamento, só a própria classe 0.0327; empilhamento, todas as classes 0.0329; isotônica do quantificador escolhido na validação 0.0337; isotônica do KDEyML 0.0343; isotônica do EMQ 0.0344; média das 10 isotônicas 0.0346; isotônica do MM 0.0358; isotônica do PACC 0.0363; isotônica do HDy 0.0364; isotônica do MS 0.0372; isotônica do PCC 0.0391; isotônica do FM 0.0397; isotônica do CC 0.0436; isotônica do AC 0.0437

### Batches de 500 (40 datasets)

| comparação | MAE médio da 1ª | MAE médio da 2ª | variação | ganha/perde | p (Holm) |
|---|---|---|---|---|---|
| empilhamento, todas as classes × isotônica do quantificador escolhido na validação | 0.0280 | 0.0276 | +1,4% | 22/18 | 8.2e-01 |
| empilhamento, só a própria classe × isotônica do quantificador escolhido na validação | 0.0267 | 0.0276 | **-3,2%** | 29/11 | 3.0e-02 |
| média das 10 isotônicas × isotônica do quantificador escolhido na validação | 0.0282 | 0.0276 | +2,4% | 16/24 | 3.8e-01 |
| empilhamento, todas as classes × empilhamento, só a própria classe | 0.0280 | 0.0267 | +4,8% | 16/24 | 2.6e-01 |
| empilhamento, todas as classes × média das 10 isotônicas | 0.0280 | 0.0282 | -1,0% | 26/14 | 1.9e-01 |

MAE médio entre os datasets (menor primeiro): empilhamento, só a própria classe 0.0267; isotônica do quantificador escolhido na validação 0.0276; empilhamento, todas as classes 0.0280; isotônica do EMQ 0.0281; isotônica do KDEyML 0.0282; média das 10 isotônicas 0.0282; isotônica do MM 0.0291; isotônica do HDy 0.0296; isotônica do PACC 0.0300; isotônica do MS 0.0308; isotônica do FM 0.0328; isotônica do PCC 0.0352; isotônica do AC 0.0378; isotônica do CC 0.0388

