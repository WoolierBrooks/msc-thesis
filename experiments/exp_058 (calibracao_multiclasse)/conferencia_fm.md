# Conferência do FM do mlquantify (referência multiclasse da quali)

Repetição 1, batches de 500 (os do exp_055/056). AE médio nos 1000 batches de teste.

| dataset | C | FM mlquantify (refeito) | FM da quali | dif. máx. por batch | vetor do batch = [frac. falsos, frac. verdadeiros, 0, ...] | só o vetor trocado (Friedman) | vetor com a regra da matriz | FM do Firat (exp_058) |
|---|---|---|---|---|---|---|---|---|
| cmc | 3 | 0.2983 | 0.2983 | 9.0e-17 | sim | 0.3127 | 0.0995 | 0.1228 |
| mhr | 3 | 0.2380 | 0.2380 | 9.7e-17 | sim | 0.2238 | 0.1136 | 0.0838 |
| wine-quality | 5 | 0.2392 | 0.2392 | 9.7e-17 | sim | 0.2462 | 0.1221 | 0.1137 |
| page_block | 3 | 0.0402 | 0.0402 | 9.7e-17 | sim | 0.0377 | 0.0174 | 0.0192 |
| digits | 10 | 0.0071 | 0.0071 | 1.0e-16 | sim | 0.0062 | 0.0035 | 0.0044 |
| Mfeat.csv | 10 | 0.0633 | 0.0633 | 9.7e-17 | sim | 0.0750 | 0.0317 | 0.0404 |
| yeast | 4 | 0.1257 | 0.1257 | 9.7e-17 | sim | 0.1106 | 0.0543 | 0.0583 |
| letter | 26 | 0.0233 | 0.0233 | 9.7e-17 | sim | 0.0319 | 0.0062 | 0.0134 |

Leitura: se a coluna do vetor do batch diz "sim" em todos, o FM multiclasse do mlquantify 0.2.1 usa como vetor de teste a fração de falsos e verdadeiros da matriz inteira, atribuída às classes 0 e 1, e não a fração por classe. Compare as duas últimas colunas antes de concluir se a regra coerente basta.
