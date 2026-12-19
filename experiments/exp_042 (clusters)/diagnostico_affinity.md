# exp_042: o que o AffinityPropagation achou (diagnóstico)

Ajuste refeito com o mesmo código e as mesmas sementes da repetição 1 do exp.py (ver diagnostico_affinity.py). AffinityPropagation com os parâmetros padrão do sklearn (similaridade = −distância euclidiana ao quadrado, preference = mediana das similaridades, damping 0,5, até 200 iterações), ajustado numa subamostra estratificada de até 3000 instâncias do treino; o número de clusters é decidido pelo algoritmo. O MiniBatchKMeans usa k = número de classes, como no exp.py. Acurácia: no teste (30%), com cada instância recebendo a classe majoritária do seu cluster. AE: erro médio do exp_042 (tabela_erros_medios.csv), sem recálculo.

| dataset | classes | instâncias no ajuste | clusters do AP | tamanho mediano | aviso de não convergência | acurácia AP | acurácia KMeans | AE AP | AE KMeans |
|---|---|---|---|---|---|---|---|---|---|
| dry-bean | 7 | 3000 | 92 | 27 | não | 0,880 | 0,720 | 0,015 | 0,051 |
| wine-quality | 5 | 3000 | 145 | 19 | sim | 0,532 | 0,468 | 0,205 | 0,250 |
| academic-success | 3 | 3000 | 209 | 12 | não | 0,678 | 0,661 | 0,226 | 0,249 |
| digits | 10 | 3000 | 185 | 15 | não | 0,945 | 0,680 | 0,006 | 0,035 |
| letter | 26 | 3000 | 161 | 18 | não | 0,604 | 0,291 | 0,015 | 0,036 |
| abalone | 11 | 2689 | 48 | 54 | não | 0,280 | 0,247 | 0,089 | 0,109 |
| obesity | 7 | 1477 | 122 | 9 | não | 0,719 | 0,442 | 0,038 | 0,130 |
| nursery | 4 | 3000 | 259 | 11 | sim | 0,581 | 0,348 | 0,167 | 0,211 |
| yeast | 4 | 909 | 72 | 12 | não | 0,554 | 0,479 | 0,126 | 0,244 |
| hand_digits | 10 | 3000 | 103 | 25 | não | 0,958 | 0,682 | 0,006 | 0,047 |
| satellite | 6 | 3000 | 72 | 32 | não | 0,867 | 0,745 | 0,041 | 0,127 |
| shuttle | 4 | 3000 | 64 | 33 | não | 0,986 | 0,834 | 0,130 | 0,274 |
| cmc | 3 | 1031 | 62 | 15 | não | 0,462 | 0,416 | 0,179 | 0,252 |
| isolet | 26 | 3000 | 152 | 19 | não | 0,734 | 0,570 | 0,012 | 0,021 |
| waveform-v1 | 3 | 3000 | 115 | 25 | não | 0,780 | 0,531 | 0,081 | 0,267 |
| molecular | 3 | 2233 | 203 | 8 | sim | 0,670 | 0,519 | 0,141 | 0,451 |

Clusters do AP: de 48 a 259 (mediana 118); avisos de não convergência: 3 de 16; instâncias de teste sem cluster: 0. Acurácia do AP maior que a do KMeans em 16 de 16 datasets.
