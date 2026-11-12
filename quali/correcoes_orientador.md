# Correções pedidas pelo orientador (reunião de 11/11/2026)

Fonte: `2026-11-11 17-56-13.txt` (transcrição Whisper, 00:03:38 a 01:49:23; o que vem depois é ruído).
Estado: correções aplicadas em 11–12/11/2026 depois da confirmação do aluno; detalhe de cada mudança em `mudancas_orientador.md`. Ver o status final no fim deste arquivo.
Legenda de status: ⏳ a aplicar depois da confirmação · ❓ decisão do aluno · — sem ação.

Páginas atuais (main.pdf): capa + 14 páginas de texto e referências (a 14ª com cerca de 1/3 ocupado)
+ 10 de apêndices = 25 no total. Limite informado pelo aluno: 15 páginas sem a capa.

## Quali da Isabella: o que foi consultado

| ponto | onde está na quali dela | achado |
|---|---|---|
| MLQ do Prof. André (itens 3 e 16) | p. 1 (PDF p. 2): "Maletzke et al. (2021) propuseram o framework Meta-Learning Quantification (MLQ)" | a entrada "Maletzke et al. (2021)" da lista dela (p. 15) é "The importance of the test set size in quantification assessment" (IJCAI-20, p. 2640–2646), que não é o MLQ. Referência correta do MLQ não identificada |
| Trabalho do Moreo com regressão (itens 4 e 16) | não encontrado | Moreo só aparece em QuaPy (2021) e González, Moreo e Sebastiani (2024) |
| Assertivas (item 10) | p. 4 (PDF p. 5), fim da seção "Quantificação": constatações (i)–(iii) com citações | estrutura: lista de constatações → hipótese. A (i) usa o IJCAI-20 de Maletzke et al., que já está no .bib do aluno (maletzke2020) |
| Imagens de distribuição de escores (item 11) | p. 7–8 (PDF p. 8–9), Figs. 5 e 6 | curvas de densidade dos escores de batches com p = 1,0 e p = 0,6 de um mesmo dataset |
| Configuração da máquina (item 26) | o orientador citou o artigo Iberamia dela, não a quali | não consultado; a informação vem do próprio servidor |

## Tabela de comentários

| # | Timestamp | Comentário (resumo) | Quali da Isabella | Trecho afetado | Ação proposta | Status |
|---|---|---|---|---|---|---|
| 1 | 00:06:36–00:11:15 | Por que só 4 metacaracterísticas (MOM)? Um experimento com o PyMFE mostraria a escolha de forma sistemática; "não sei se dá para incluir"; o essencial é saber justificar | não | 3.1, item MOM | 1–2 frases justificando os momentos; PyMFE como próximo passo (os resultados atuais do PyMFE têm o problema da semente) | ❓ |
| 2 | 00:11:38–00:12:13 | Introdução, §1: em vez de áreas (ciências sociais, epidemiologia...), citar 2–3 exemplos concretos de aplicação | não | Intro §1, última frase | 2–3 exemplos com citações do .bib (esuli2023, gonzalez2017, forman2008, esuli2018) | ⏳ |
| 3 | 00:12:33–00:16:11 | Intro §4, após Gomes et al. (2024): citar o MLQ do Prof. André (meta-learning para quantificação, ~2020), que extrai metacaracterísticas por batch da tabela atributo-valor; diferença: o MRQ usa a distribuição dos escores | (a) referência; ver tabela acima | Intro §4 e 2.3 | Frase sobre o MLQ, com a referência correta | ❓ |
| 4 | 00:16:17–00:18:52 | Junto com QuaNet e HistNetQ, citar o trabalho do Moreo ("Regressor Quantification"/RQ, 2023–2025): regressor sobre as prevalências preditas por um quantificador em batches de validação (perto de stacking/calibração); o MRQ olha um passo antes, a distribuição dos escores | (a) referência; não encontrada | Intro §4 e 2.3 | Frase com a referência, quando identificada | ❓ |
| 5 | 00:18:54–00:21:13; 00:47:36–00:49:31 | Stacking: predições de um modelo base alimentam um segundo modelo que prevê a mesma coisa. MRQ-MOM = meta-aprendizado clássico; variantes com a estimativa do EM = meta-aprendizado em nível de batch + stacking. Explicar stacking em 2.3 e dizer no método que o MRQ une os dois | não | 2.3 e 3.1 | Definição curta de stacking (Wolpert, 1992, referência nova, % VERIFICAR) e frase em 3.1 | ⏳ |
| 6 | 00:22:06–00:23:10; 00:25:10–00:25:41; 00:37:56–00:38:15 | Evitar "calibração" por ora: "batches de calibração" → batches amostrados do próprio conjunto de treinamento | não | Intro §5 e obj. 1; 3.1 (4×), Fig. 1; 3.2; 4.4; 5; Apêndice D (7×); rótulos das Figs. 1, 8 e 10 | Trocar por "batches de treinamento" (proposta); manter os usos da literatura (escores calibrados, BCTS) | ⏳ (confirmar termo) |
| 7 | 00:23:43–00:25:10; 00:38:15–00:38:29 | "Regressor baseado em árvores" amarra o método e exige justificativa; deixar genérico. Idem no objetivo específico 2 | não | Intro §5; obj. 2 | "um regressor" / "regressores" | ⏳ |
| 8 | 00:25:41–00:28:58 | Última frase do §5 ("podem incluir a estimativa do EM; nesse caso, o regressor aprende uma correção") adianta o método e "correção" remete a calibração: remover ou mover sem "correção" | não | Intro §5; 3.1 ("aprendem uma correção"); 4.4 ("correção não linear"); Discussão ("aprende a corrigi-la") | Remover da intro; nos demais, formulação neutra (o regressor combina a estimativa do EM às outras metacaracterísticas) | ⏳ |
| 9 | 00:29:02–00:30:38 | §5 ("Este projeto propõe o MRQ...") já é o objetivo geral; deixar no fim da intro ou incorporar à 1.1 | não | Intro §5 | Incorporar à 1.1 | ⏳ (confirmar opção) |
| 10 | 00:30:43–00:37:52 | Hipótese "rasa"; deve vir antes do objetivo e se apoiar em assertivas: o mesmo quantificador varia entre batches do mesmo experimento, até com a mesma prevalência; o erro muda com a prevalência (Fig. 4); logo, as características do batch importam. Fontes: MLQ, Moreo, talvez QuaNet/HistNetQ e Gomes, "o trabalho do Iberamia". "Na quali da Isabela ela estruturou assertivas" | (b) algo específico: p. 4 (PDF p. 5) | Intro §4–§6 | Parágrafo de assertivas + hipótese reescrita (maletzke2020, schumacher2025, gonzalez2024, alexandari2020/maletzke2019, Fig. 4) | ❓ (hipótese é decisão do aluno) |
| 11 | 00:36:40–00:37:17 | Lembra das imagens da quali da Isabela: batches com a mesma prevalência e curvas de escores bem diferentes | (b) algo específico: p. 7–8 (PDF p. 8–9), Figs. 5 e 6 | Intro (apoio às assertivas) | Opcional: figura análoga gerada por script com os dados do aluno (≈ 1/3 de página) | ❓ |
| 12 | 00:38:29–00:38:54 | Objetivo 3 sem números (30/40 datasets, 30 repetições): "comparar o MRQ com quantificadores de referência em datasets binários e multiclasse, com protocolo experimental robusto" | não | obj. 3 | Reescrever sem números | ⏳ |
| 13 | 00:38:54–00:39:13 | Objetivo 4 ("em que condições...") pode sair: é discussão | não | obj. 4 | Remover | ⏳ |
| 14 | 00:39:19–00:40:56 | 2.1: "O erro é medido pelo AE" dá a entender que só há essa medida; citar outras e destacar o AE como uma das mais usadas, segundo Sebastiani | não | 2.1, antes da Eq. 3 | Reescrever com sebastiani2020 (conferir o que o artigo conclui) | ⏳ |
| 15 | 00:41:04–00:42:32 | 2.2: introduzir brevemente a taxonomia (agregativos × não agregativos), "só se couber" | não | 2.2, início | Parágrafo curto com esuli2023 | ⏳ |
| 16 | 00:42:32–00:50:04 | 2.3: fundamentar meta-aprendizado (meta-target, uso clássico); Gomes = clássico; transição para o nível de batch (MLQ, QuaNet, HistNetQ); Moreo = stacking; tirar a apresentação do MRQ da seção (fim da seção ou início do método); pode virar "Trabalhos relacionados", "mas tá bom assim também" | não | 2.3 | Reescrever 2.3; mover o MRQ para o início de 3.1 | ⏳ / ❓ (título) |
| 17 | 00:50:28–00:52:58 | Variante "EMQ" confunde com o baseline EMQ; renomear a variante (ex.: "EM1", "E1") | não | 3.1, tabelas e figuras | Trocar o rótulo em config.py | ❓ (nome) |
| 18 | 00:53:02–00:53:29 | Por que "MOM" (= antigo 4MF)? Momentos; "só pra eu confirmar" | não | — | — | — |
| 19 | 00:53:34–00:54:44 | ±10%/±20%: como gerou e por quê — vai ser perguntado; responder que foi escolha inicial e que se pretende avaliar até 50% | não | 3.1, SEN | Opcional: meia frase | ❓ |
| 20 | 00:54:51–00:56:40 | Não entendeu "a perturbação multiplica... devolve as prevalências originais" nem "por isso, as diferenças... são nulas"; explicar melhor | não | 3.1, último § | Reescrever de forma direta | ⏳ |
| 21 | 00:56:43–00:57:13 | "Maior valor absoluto 2×10⁻¹⁵" é resultado no método | não | 3.1, último § | Tirar (o valor já está no Apêndice D) | ⏳ |
| 22 | 00:57:40–01:06:08 | 3.2: "AE médio sobre todos os batches das 30 repetições" é ambíguo (30 mil × média das médias); testes com 30 observações, não 30 mil; conferir a mediana das 30 médias: se muito diferente da média, usar a mediana | não | 3.2, penúltimo § | Explicitar o cálculo; rodar a versão com a mediana e relatar em frase gerada | ⏳ |
| 23 | 01:03:51–01:04:18; 01:24:44–01:26:33 | Boxplots: deixar claro que cada ponto é um dataset, não uma repetição | não | Legendas das Figs. 3 e 5 | Acrescentar à legenda | ⏳ |
| 24 | 01:06:22–01:10:16 | Incluir, além da melhor, a pior configuração ("pelo menos no gráfico") para mostrar a distância; o ideal (próximo passo) seria escolher a configuração só com o treino | não | Tab. 1, Fig. 2 e/ou Fig. 3; Seção 5 | Incluir MRQ-MOM (RF) — onde? | ❓ |
| 25 | 01:10:19–01:22:02 | Não gosta muito do Wilcoxon, "podemos deixar"; estudar erros tipo I/II; com comparações pareadas não se conclui que um método é melhor que todos | não | 3.2, 4.1, 4.2, Discussão | Manter; reescrever frases que somam pares em conclusão geral | ⏳ |
| 26 | 01:22:10–01:22:58 | Detalhar a máquina: processador e RAM | não (cita o artigo Iberamia dela) | 3.2, último § | Gerar a partir do servidor (lscpu, /proc/meminfo) | ⏳ |
| 27 | 01:23:02–01:23:15 | Frase "Tabelas, figuras e valores... gerados por scripts" não precisa | não | 3.2, último § | Remover | ⏳ |
| 28 | 01:23:33–01:24:44 | Distribuir figuras; depois "deixa assim" | não | — | — | — |
| 29 | 01:26:33–01:26:47 | Fig. 4 grande; pode reduzir se precisar de espaço | não | Fig. 4 | Só como ajuste ao limite | — |
| 30 | 01:26:50–01:35:02 | Fig. 4: a média sobre datasets esconde variabilidade; ideal mostrar dispersão (ex.: boxplots em 0; 0,2; ...; 1,0); "vou deixar para você pensar" | não | 4.1, Fig. 4 | (a) manter + ressalva; (b) boxplots por nível de prevalência | ❓ |
| 31 | 01:35:44–01:40:11 | Seção 5 parece listar o que já foi feito; sugere "Considerações parciais e próximos passos": retomar a hipótese, confrontar com resultados, próximos passos e linhas de estudo | não | Seção 5 | Reescrever; ATENÇÃO: a normativa exige "resultados e contribuições esperadas" | ❓ |
| 32 | 01:40:17–01:41:11 | Cronograma mais genérico (ex.: "estudo dos próximos passos/linhas de estudo", sem "correção do SEN") | não | Seção 6 | Editar cronograma.csv e o parágrafo | ⏳ |
| 33 | 01:41:12–01:41:45 | Texto termina no meio da p. 14; há espaço na 15 (e 16); Tabelas 3 e 4 do apêndice não cabem | não | — | — | — |
| 34 | 01:43:47–01:44:04 | A variante EMQ usa só a prevalência? Não: estimativa, iterações, deslocamento; "tempo" = iterações | não | 3.1 | — (o texto já diz iterações) | — |
| 35 | 01:45:38–01:47:23 | Fig. 6 (ap. C): ET melhora com classes, GBR já é o melhor; "pode ser que não" | não | Ap. C | — | — |
| 36 | 01:47:27–01:49:05 | Fig. 8 (ap. D): confuso o eixo y e o que é cada linha | não | Ap. D, Fig. 8 | Legenda/rótulos explícitos | ⏳ |

## Decisões do aluno (resposta de 11/11/2026)

1. Apêndices não contam no limite (15 páginas sem a capa).
2. Procurar na internet o artigo do MLQ (pode ser a tese): é o IJCAI-20 (maletzke2020, já no .bib); a tese de 2019 também cita um framework de meta-aprendizado.
3. "batches de treinamento" no lugar de "batches de calibração".
4. Variante EMQ → EM1.
5. Pior configuração na Tab. 1, Fig. 2 e Fig. 3 (Friedman/Nemenyi com 10 métodos).
6. Fazer os boxplots por prevalência para ver como ficam (prévia: figuras/ae_prevalencia_binario_box.pdf).
7. Item 11: não lembra o que foi falado (explicado de novo na resposta).
8. Título da Seção 5: "Considerações parciais, próximos passos e contribuições esperadas".
9. Itens 1 e 19: não precisa (fica para a defesa).
10. Citar o artigo do IBERAMIA (quali/Julio_IBERAMIA_2026.pdf) sem que fique estranho.
11. Seção 2.3 vira "Trabalhos relacionados", com os itens 5 e 16.
Também: trocar MOM por 4MF em tudo; distribuir as figuras (item 28).

## Status final dos itens

| # | status | observação |
|---|---|---|
| 1 | — | não precisa (decisão do aluno) |
| 2 | ✅ | exemplos do IJCAI-20 (maletzke2020) |
| 3 | ✅ | MLQ = maletzke2020 (IJCAI-20), conferido no PDF do artigo |
| 4 | ✅ | RQ = moreo2023 (arXiv 2211.08063; ACM TKDD; % VERIFICAR) |
| 5 | ✅ | stacking (wolpert1992, % VERIFICAR) em 2.3; frase em 3.1 |
| 6 | ✅ | "batches de treinamento" em todo o texto e figuras |
| 7 | ✅ | |
| 8 | ✅ | intro, 3.1, 4.4 e Discussão |
| 9 | ✅ | §5 fundido ao objetivo geral |
| 10 | ✅ | assertivas (i)–(iii) e hipótese; a (iv), com o SMQ, saiu a pedido do aluno; hipótese aprovada em 12/11 |
| 11 | — | figura não incluída ("o resto está ok", 12/11) |
| 12 | ✅ | |
| 13 | ✅ | |
| 14 | ✅ | conclusões de Sebastiani (2020) conferidas no texto do artigo |
| 15 | ✅ | |
| 16 | ✅ | |
| 17 | ✅ | EM1 |
| 18 | — | |
| 19 | — | não precisa (decisão do aluno) |
| 20 | ✅ | |
| 21 | ✅ | |
| 22 | ✅ | cálculo do AE explicitado no texto; conferência pela mediana feita (muda o binário: melhor referência EMQ-BCTS; diferença para o EMQ significativa, p = 0,044); decisão do aluno em 12/11: manter a média e não relatar a mediana no texto |
| 23 | ✅ | |
| 24 | ✅ | MRQ-4MF (RF) |
| 25 | ✅ | |
| 26 | ✅ | memória: 125 GiB utilizáveis segundo o sistema (nominal provavelmente 128 GB) |
| 27 | ✅ | |
| 28 | ✅ | floats depois do parágrafo que os cita |
| 29 | — | não foi preciso |
| 30 | — | Fig. 4 mantida como curva de médias ("o resto está ok", 12/11); prévia dos boxplots em figuras/ae_prevalencia_binario_box.pdf, fora do texto |
| 31 | ✅ | |
| 32 | ✅ | |
| 33–35 | — | |
| 36 | ✅ | |

12/11/2026: citação do SMQ como "Riveros et al." (pedido do aluno); item 22 encerrado (média).
12/11/2026: constatação (iv) removida; aluno aprovou o restante ("O resto está ok").
12/11/2026 (2ª rodada, pedido do aluno): fundamentação expandida (tipos de mudança de distribuição, APP e UPP, medidas com fórmulas, taxonomia, nova 2.3 Meta-aprendizado e stacking, 2.4 Trabalhos relacionados) e introdução reorganizada na sequência contextualização → assertivas → lacuna → hipótese → objetivo; cortes para caber em 15 páginas documentados em mudancas_orientador.md. Título: alternativas propostas ao aluno (decisão dele).
