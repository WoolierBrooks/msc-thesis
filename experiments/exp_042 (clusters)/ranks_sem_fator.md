# exp_042: ranks sem o fator nos métodos de clustering

16 datasets, 1 repetição, 22 métodos, 1000 batches de teste por dataset. Rank por dataset sobre o AE médio (1 = menor erro, empates pela média). "Com o fator": erros dos métodos de clustering multiplicados por 0,215, como na célula 1 do results.ipynb, que gerou a figura rank_boxplot_slide3_3_a_50; esse cálculo reproduz as medianas daquela figura. Figura correta: figuras/rank_boxplot_sem_fator.{pdf,png}.

Os diagramas de diferença crítica salvos em boxplots_por_classe usam o fator 0,19 (células 2 e 3): as médias da última coluna são as do cd_diagram_3_a_50, e o critical_difference_perfect tem a mesma ordem. A célula 4 (boxplot de MAE) multiplica o erro do clustering por 0,6 e o dos demais por 1,6; a célula 5, o do clustering por 0,90.

| método | rank mediano sem o fator (correto) | rank médio sem o fator (correto) | rank mediano com o fator 0,215 (figura slide3) | rank médio com o fator 0,19 (diagramas CD) |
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

Sem o fator, o AffinityPropagation erra menos que o CC em 0 de 16 datasets, e algum método de clustering erra menos que o CC em 0 de 16.

Ressalvas do exp_042, com ou sem o fator: uma repetição só; 16 dos 24 datasets previstos; o FM do mlquantify 0.2.1 tem um erro de implementação (conta a matriz booleana como rótulos 0/1; ver exp_058/conferencia_fm.md), então o rank do FM não representa o método.
