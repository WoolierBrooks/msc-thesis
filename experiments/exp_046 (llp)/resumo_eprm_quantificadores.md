# Quantificadores sobre o classificador LLP_EPRM (exp_046)

30 datasets binários (UCI, QuaPy), 30 repetições, 1008 batches de teste (APP, 21 prevalências, 500 instâncias). O EPRM é treinado só com bags e suas proporções; os quantificadores usam os escores dele, e as estatísticas que cada um precisa saem só das bags: o EMQ usa como prior a média das proporções das bags (ponderada pelo tamanho), e o DyS usa histogramas por classe desmisturados das bags por NNLS, com escores out-of-fold por bag (ver run_llp_dys_emq.py). Regimes de bags: iid (r instâncias sorteadas do treino inteiro) e hier (cada bag com seu próprio prior ~ U(0,1)); r = tamanho da bag (r = 1 é o caso supervisionado). Tarefas fora por falha na conferência de pareamento: 1.

## AE médio entre os datasets

| regime | r | EPRM + CC | EPRM + PCC | EPRM + EMQ | EPRM + DyS |
|---|---|---|---|---|---|
| hier | 1 | 0,0940 | 0,1168 | 0,0506 | 0,0537 |
| hier | 5 | 0,0970 | 0,1131 | 0,0682 | 0,0589 |
| hier | 10 | 0,0974 | 0,1133 | 0,0732 | 0,0622 |
| hier | 30 | 0,0969 | 0,1106 | 0,0736 | 0,0602 |
| hier | 100 | 0,0940 | 0,1037 | 0,0753 | 0,0583 |
| iid | 1 | 0,1555 | 0,1493 | 0,0515 | 0,0577 |
| iid | 5 | 0,1671 | 0,1693 | 0,0682 | 0,0829 |
| iid | 10 | 0,1790 | 0,1811 | 0,0783 | 0,1048 |
| iid | 30 | 0,1992 | 0,1989 | 0,0927 | 0,1441 |
| iid | 100 | 0,2211 | 0,2126 | 0,1063 | 0,1847 |

Referência, oráculo supervisionado (vê o rótulo de cada instância do treino): CC 0,0904; PCC 0,1157; EMQ 0,1706; DyS 0,0447. Atenção: o oráculo usa regressão logística com class_weight="balanced" (make_lr em llp_vs_quantification.py), que treina como se as classes fossem equilibradas e desloca as probabilidades; isso prejudica o EMQ e o PCC do oráculo, que não são um limite superior justo. O EPRM não usa esse balanceamento.

## EPRM + DyS contra EPRM + CC (o operador φ do artigo de Yu et al.)

| regime | r | DyS ganha / perde (datasets) | p (Holm) | conclusão |
|---|---|---|---|---|
| hier | 1 | 26 / 4 | 2.5e-06 | DyS menor, significativo |
| hier | 5 | 25 / 5 | 1.4e-05 | DyS menor, significativo |
| hier | 10 | 25 / 5 | 1.5e-05 | DyS menor, significativo |
| hier | 30 | 26 / 4 | 9.2e-07 | DyS menor, significativo |
| hier | 100 | 26 / 4 | 3.3e-06 | DyS menor, significativo |
| iid | 1 | 27 / 3 | 4.7e-07 | DyS menor, significativo |
| iid | 5 | 28 / 2 | 4.1e-06 | DyS menor, significativo |
| iid | 10 | 25 / 5 | 1.5e-05 | DyS menor, significativo |
| iid | 30 | 22 / 8 | 2.1e-03 | DyS menor, significativo |
| iid | 100 | 17 / 13 | 6.1e-02 | sem diferença significativa |
