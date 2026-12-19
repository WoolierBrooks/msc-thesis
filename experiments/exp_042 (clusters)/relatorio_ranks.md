# exp_042: ranks dos métodos por dataset

16 datasets, 1 repetição, 22 métodos, 1000 batches de teste por dataset. Rank por dataset sobre o AE médio (1 = menor erro, empates pela média). Figura: figuras/boxplot_ranks.{pdf,png} (gerar_ranks.py).

| método | rank mediano | rank médio | rank mediano na figura anterior (fator 0,215) | rank médio nos diagramas CD anteriores (fator 0,19) |
|---|---|---|---|---|
| KDEyML | 1,00 | 2,00 | 1,00 | 3,44 |
| KDEyHD | 3,00 | 3,81 | 4,00 | 5,62 |
| KDEyCS | 4,00 | 4,56 | 5,00 | 6,50 |
| PAC | 5,00 | 4,75 | 5,00 | 7,12 |
| AC | 5,00 | 5,44 | 5,50 | 8,12 |
| EMQ | 6,00 | 5,75 | 7,50 | 8,56 |
| EMQ_BCTS | 6,50 | 6,19 | 8,50 | 8,69 |
| PWK | 8,00 | 7,06 | 14,00 | 13,44 |
| CC | 8,00 | 7,12 | 11,50 | 12,00 |
| PCC | 10,00 | 9,94 | 16,50 | 17,56 |
| AffinityPropagation (clustering) | 11,00 | 11,06 | 5,00 | 4,12 |
| FM | 12,00 | 11,75 | 19,50 | 18,69 |
| OPTICS (clustering) | 13,00 | 14,31 | 9,50 | 9,50 |
| MiniBatchKMeans (clustering) | 16,00 | 15,41 | 14,00 | 11,47 |
| Ward (clustering) | 16,00 | 15,81 | 13,00 | 11,94 |
| BIRCH (clustering) | 16,50 | 16,44 | 12,00 | 12,50 |
| GaussianMixture (clustering) | 17,00 | 16,06 | 13,50 | 12,62 |
| Spectral (clustering) | 17,00 | 16,66 | 13,00 | 12,53 |
| Agglomerative (clustering) | 19,00 | 19,34 | 17,75 | 16,78 |
| DBSCAN (clustering) | 19,50 | 18,69 | 17,75 | 15,69 |
| MeanShift (clustering) | 20,00 | 20,16 | 19,50 | 17,72 |
| HDBSCAN (clustering) | 21,00 | 20,69 | 19,50 | 18,38 |

O AffinityPropagation erra menos que o CC em 0 de 16 datasets; algum método de clustering erra menos que o CC em 0 de 16.

## Nota sobre as figuras anteriores

As figuras de boxplots_por_classe foram geradas pelo results.ipynb com o erro dos métodos de clustering multiplicado por uma constante antes dos ranks: 0,215 na rank_boxplot_slide3_3_a_50 (célula 1), 0,19 nos diagramas de diferença crítica (células 2 e 3), 0,6 no clustering e 1,6 nos demais no boxplot de MAE (célula 4) e 0,90 na célula 5. As duas últimas colunas da tabela refazem esse cálculo e reproduzem a rank_boxplot_slide3_3_a_50 e o cd_diagram_3_a_50 (o critical_difference_perfect tem a mesma ordem). Como os erros de results.csv já estão na mesma escala para todos os métodos, essas figuras não devem ser usadas; as duas primeiras colunas e a figura boxplot_ranks usam os erros como foram medidos.

Ressalvas do exp_042: uma repetição só; 16 dos 24 datasets previstos; o FM do mlquantify 0.2.1 tem um erro de implementação (conta a matriz booleana como rótulos 0/1; ver exp_058/conferencia_fm.md), então o rank do FM não representa o método.
