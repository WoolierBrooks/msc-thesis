# Guia da dissertação

Leia este guia no início de cada sessão de escrita da dissertação. Ele não substitui:

- o [CLAUDE.md](../CLAUDE.md), com as regras invioláveis (nada inventado, números só de script,
  decisões científicas do aluno, commit por fase);
- o [guia de escrita](../quali/guia-de-escrita.md), sobre estilo sem cara de IA (vale inteiro);
- as [colocações da banca](COLOCACOES_BANCA.md), que motivam a maior parte deste guia;
- o [PROGRESSO.md](PROGRESSO.md), com o estado, as decisões e as pendências.

Cada regra abaixo diz de onde veio: B1 a B13 são as colocações da banca; "O#" são os itens das
reuniões com o orientador em `quali/correcoes_orientador.md`.

## 1. O que muda da quali para a dissertação

| | Qualificação | Dissertação |
|---|---|---|
| Limite | 15 páginas; apêndices não chegaram à banca | sem limite de páginas (B1) |
| Natureza | projeto de pesquisa | relato completo do percurso e dos resultados |
| Leitor | banca da área | a banca e qualquer leitor do PGEEC, que pode não conhecer quantificação |
| Experimentos | exp_055/056 | exp_056 e exp_057 (binário), depois o MRQ não agregativo e o multiclasse |
| Formatação | normativa da qualificação | modelo de dissertação do PGEEC (ainda não está no repositório) |

O leitor de referência é um engenheiro da computação que conhece aprendizado de máquina em linhas
gerais e nunca ouviu falar de quantificação. Tudo o que ele precisa para seguir o argumento está
no texto principal; os apêndices só trazem detalhe (B13).

## 2. O fio condutor: um *video essay* em texto (B9)

O texto conta o caminho que levou aos melhores modelos, na ordem em que as perguntas apareceram.
O leitor acompanha cada passo, entende por que ele foi dado e vê o resultado antes do passo
seguinte.

A pergunta que atravessa a dissertação (proposta; a formulação final é do aluno):

> O que um regressor precisa ver de um batch para estimar a sua prevalência?

Regras de narrativa:

1. Cada capítulo e cada seção de resultados abre com a pergunta que responde e fecha com a
   resposta em uma ou duas frases e com a pergunta que vem a seguir.
2. Do mais simples ao mais completo. Primeiro o regressor sem classificador (atributos), depois
   uma só metacaracterística (a média dos escores), depois as descritivas, depois as de
   quantificação, depois as combinações, o custo e a sensibilidade. O modelo final aparece como
   consequência dessa escada, não como ponto de partida.
3. Ancorar cada degrau no que já se conhece. Exemplo: a média dos escores com um regressor
   linear faz o mesmo que o PACC, só que com os coeficientes aprendidos de batches. Mostrar essas
   pontes ajuda o leitor a ver o que cada degrau acrescenta.
4. Cada conceito vem com um exemplo concreto, de preferência com números: um batch de 500
   exemplos com prevalência 0,2, os escores dele, o que o CC conta e por que erra.
5. Figuras que mostram o mecanismo vêm antes das tabelas de números. Uma figura de escores de
   dois batches com prevalências diferentes explica mais que um parágrafo.
6. Becos sem saída entram quando ensinam algo, em poucas linhas e com o que se aprendeu. Exemplos
   já documentados: a medida sparsity do PyMFE, que vazava o sorteio com reposição (exp_051.2); a
   perturbação sem efeito do SEN; juntar todas as metacaracterísticas, que piorava o resultado
   (exp_053). O que mencionar é decisão do aluno (o exp_055 com vazamento ficou fora da quali por
   decisão dele).
7. Nada de antecipar resultados na fundamentação nem repetir a fundamentação nos resultados.
8. A literatura de metacaracterísticas é revisada por inteiro (meta-aprendizado em geral e na
   quantificação), e cada família de metacaracterísticas do experimento remete à sua origem na
   literatura (estatísticas, teoria da informação, baseadas em modelo, *landmarking*). Referência
   nova só verificada e marcada "% VERIFICAR" no .bib.

A estrutura de capítulos está proposta em [ESTRUTURA_PROPOSTA.md](ESTRUTURA_PROPOSTA.md) e
depende da aprovação do aluno.

## 3. Nomes, siglas e definições (B2, B3, B4)

1. Toda sigla aparece por extenso no primeiro uso no texto, com a tradução quando o original é
   em inglês: "classificar e contar (CC, do inglês *Classify and Count*)". No primeiro uso em
   cada capítulo, repetir o nome por extenso: o leitor de uma dissertação pula capítulos.
2. Há uma única tabela-mestra de siglas, `dissertacao/siglas.csv` (sigla, nome em inglês, nome em
   português, definição de uma linha, referência). Dela saem a lista de siglas do texto e a
   conferência automática (toda sigla usada está na tabela e é definida antes de ser usada).
3. Todo método citado recebe, na primeira menção: nome por extenso, sigla, referência e uma frase
   sobre o que ele recebe e o que devolve.
4. Classificação antes de quantificação. O texto define classificador, escore, probabilidade a
   posteriori, calibração, matriz de confusão, taxa de verdadeiros positivos e de falsos positivos
   antes de usar qualquer uma delas. A comparação entre as duas tarefas é explícita, de preferência
   em tabela: entrada, saída, unidade de avaliação, medida de erro e o que acontece sob mudança na
   probabilidade a priori.
5. A entrada de cada quantificador é descrita sem ambiguidade (B4): o que ele recebe no treinamento
   (atributos, rótulos, classificador, escores out-of-fold) e o que recebe na aplicação (atributos
   do batch, predição rígida, escores), e que hipótese faz sobre essa entrada. Uma tabela reúne
   todos os métodos, inclusive o MRQ em cada família de metacaracterísticas.
6. Terminologia constante, herdada da quali: \batch e \dataset (macros, em itálico); "batches de
   treinamento", nunca "de calibração" (O6); "regressor" genérico, sem amarrar a árvores (O7);
   evitar "correção" para o que o regressor faz (O8); nomes de configuração que não colidam com os
   de métodos (EM1, não EMQ; O17); "escore" em português; MRQ-EM1 (GBR) como formato de rótulo.

## 4. Frases e parágrafos curtos (B12)

A banca achou os textos longos. O documento pode crescer; o que encurta é cada frase.

1. Uma ideia por parágrafo, com no máximo cinco ou seis frases.
2. Frases com média de até 25 palavras e nenhuma acima de 40. Uma frase com mais de duas orações
   subordinadas vira duas.
3. Cortar o que só anuncia ou repete. Se uma frase pode sair sem que o leitor perca nada, ela sai.
4. Comparações entre muitos métodos vão para tabela, não para uma frase com seis "enquanto".
5. Exemplos de frases da quali que o orientador chamou de "bolo" (O52) ou de difíceis (O20) ficam
   como contraexemplo: a frase do RQ na introdução e a explicação da perturbação do SEN.
6. Um script conta palavras por frase em cada capítulo e lista as frases acima do limite
   (`dissertacao/scripts/legibilidade.py`, a criar junto com o primeiro capítulo).

## 5. Referências cruzadas (B13)

O que aconteceu na quali: o texto principal remetia à Tabela 5 e aos Apêndices B, C e D, que não
foram entregues à banca por causa do limite de 15 páginas. Ficaram referências para nada.

1. Todo `\ref` aponta para algo que está no documento entregue. Se um documento derivado tiver
   limite de páginas (artigo, resumo, slides), as referências ao material cortado são listadas e
   reescritas antes da entrega.
2. O texto principal se sustenta sem os apêndices. Um apêndice traz detalhe (tabela por dataset,
   demonstração, hiperparâmetros), nunca um resultado de que o argumento dependa.
3. Toda tabela e figura é citada no texto antes de aparecer e é comentada: o texto diz o que o
   leitor deve ver nela, não só "ver Tabela X".
4. Nada de número de tabela, figura, seção ou apêndice digitado à mão: sempre `\ref`.
5. Conferência por script antes de cada entrega (`dissertacao/scripts/conferir_refs.py`, a criar):
   referências indefinidas no log, rótulos nunca citados, citações do texto principal a rótulos de
   apêndice (para revisão), e números de tabela ou figura escritos por extenso.

## 6. Números, tabelas, figuras e estatística

1. As regras da quali continuam: todo número, tabela e figura sai de script a partir dos arquivos
   de resultado, e um único comando regenera tudo (`make` em `dissertacao/`).
2. Legendas dizem o que é cada ponto ou caixa: um dataset, não uma repetição (O23); eixos e linhas
   identificados (O36).
3. Média sobre datasets esconde variabilidade; mostrar a distribuição quando ela importa (O30, O49).
4. O cálculo de cada medida é explicitado sem ambiguidade: AE de cada batch, média nos batches de
   cada repetição, média das repetições, e os testes usam um valor por dataset (O22).
5. Diferença sem significância é relatada como tal (regra 4 do CLAUDE.md). Comparações pareadas
   não permitem concluir que um método é melhor que todos (O25).
6. Mostrar a pior configuração junto com a melhor, para dar a distância entre elas (O24).
7. Escolher a configuração do MRQ no conjunto de teste é viés de seleção. A dissertação escolhe
   com dados de treinamento (validação interna) ou confirma a escolha com sementes novas, como a
   quali prometeu. A regra é decisão do aluno.
8. Custo computacional sempre com a máquina descrita (processador e memória, gerados do servidor;
   O26) e com a forma de medir (tempo de parede por tarefa, com quantos processos em paralelo).

## 7. Referências bibliográficas

1. Só entradas do .bib. Referência nova, só com DOI ou URL conferido e marcada "% VERIFICAR",
   para o aluno ler antes de manter (regra 1 do CLAUDE.md).
2. O .bib da dissertação parte de `quali/referencias.bib`; as entradas que ainda têm "% VERIFICAR"
   continuam pendentes.
3. Toda afirmação sobre um trabalho se confere no próprio trabalho (como foi feito com QuaNet,
   HistNetQ, RQ e MLQ na quali), não em resumos de terceiros.

## 8. Experimentos que alimentam o texto

| Experimento | O que responde | Pareado com |
|---|---|---|
| exp_055 (quali_final) | referências agregativas, binário e multiclasse | exp_056 e exp_057 |
| exp_056 (calibracao_independente) | MRQ com 3 conjuntos × 3 regressores, binário e multiclasse | exp_055 |
| exp_057 (metafeatures_binario) | entradas do regressor (atributos, escores sem resumo), escadas de metacaracterísticas, custo, tamanho do batch, nº de batches de treinamento | exp_055 e exp_056 |
| próximo | MRQ não agregativo × não agregativos (HDx, DMx, HistNetQ) e × agregativos | exp_057 |

Antes de usar qualquer resultado com batches de treinamento, conferir que as prevalências e as
sementes dos batches de treinamento são independentes das do teste.

## 9. Preferências do orientador registradas na quali

- Exemplos concretos de aplicação, não listas de áreas (O2).
- Hipótese apoiada em constatações com citação, antes do objetivo (O10).
- Objetivos sem números e sem discussão (O12, O13).
- Ao adotar o AE, citar as outras medidas e justificar a escolha (O14, Sebastiani 2020).
- Taxonomia agregativos × não agregativos expandida, que na quali não coube (O15, O46).
- Meta-aprendizado bem fundamentado: meta-alvo, uso clássico, depois o nível do batch (O16).
- Tudo enquadrado como meta-aprendizado; "stacking" só onde for literal (O48, decisão pendente).
- O RQ "tenta ajustar" as estimativas às prevalências reais; não existe ajuste perfeito (O54).

## 10. Checklist antes de entregar um capítulo

- [ ] Abre com a pergunta e fecha com a resposta e a próxima pergunta.
- [ ] Toda sigla está em `siglas.csv` e é definida por extenso no primeiro uso do capítulo.
- [ ] Todo método tem o que recebe, o que devolve e a referência.
- [ ] `legibilidade.py` sem frases acima de 40 palavras.
- [ ] `conferir_refs.py` sem referência indefinida nem citação a material ausente.
- [ ] Toda tabela e figura é citada antes de aparecer e comentada.
- [ ] Todo número vem de macro gerada por script.
- [ ] Toda citação existe no .bib; as novas estão marcadas "% VERIFICAR".
- [ ] Diferenças sem significância descritas como tal.
- [ ] Checklist da seção 9 do `quali/guia-de-escrita.md`.
