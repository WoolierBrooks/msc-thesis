# Registro das mudanças (reuniões de 11/11, 12/11 e 13/11/2026)

Gerado por `gerar_registro.py`: cada texto ANTES foi conferido na cópia salva antes das edições e cada texto DEPOIS no arquivo atual. Trechos gerados por script (macros) aparecem já expandidos.
Numeração na ordem do texto, da introdução ao final, dentro de cada bloco.

## (a) Pedidas pelo orientador (incluindo as que usam a quali da Isabella)


### Mudança 1: Exemplos concretos de aplicação no lugar da lista de áreas

- **Onde:** Seção 1 (Introdução), 1º parágrafo, última frase; página 1.
- **Origem:** comentário do orientador [00:11:44–00:12:09]: "E daí você fala que é importante para as áreas de ciências sociais, epidemiologia, análise de sentimentos, pesquisa de mercado. Ali, nesse caso, eu acho que é melhor você citar alguns exemplos de aplicação, tá, Júlio? [...] Se você tem muitos, dois, três exemplos, já é suficiente".
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** a lista de áreas era vaga e citava o KDEy (moreo2025), que não trata de aplicações.
- **Texto ANTES:**

  ```latex
  Ciências sociais, epidemiologia, análise de sentimentos e pesquisa de mercado são áreas que precisam desse tipo de estimativa \cite{moreo2025}.
  ```
- **Texto DEPOIS:**

  ```latex
  Estimar a proporção de mensagens positivas sobre um produto em uma rede social, a composição da fauna marinha a partir de imagens e o número de mosquitos transmissores de doenças capturados por uma armadilha são exemplos dessa tarefa \cite{maletzke2020}.
  ```
- **O que foi alterado, passo a passo:**
  1. troquei a lista de quatro áreas por três exemplos concretos;
  2. os três exemplos são os que Maletzke et al. (2020) dão na introdução do artigo do IJCAI (conferido no PDF): tweets positivos sobre um produto, ecologia marinha a partir de imagens e mosquitos transmissores capturados em armadilhas;
  3. troquei a citação moreo2025 por maletzke2020, que já estava no .bib e não era citado.
- **Impacto em outras partes:** nenhum; maletzke2020 passa a aparecer na lista de referências.
- **Efeito no tamanho:** neutro.
- **Confiança:** alta.

### Mudança 2: MLQ (Prof. André Maletzke) na introdução

- **Onde:** Seção 1, 4º parágrafo, depois da frase sobre Gomes et al. (2024); página 1.
- **Origem:** comentário do orientador [00:13:07–00:13:31]: "Que daria para incluir também, seria importante incluir. [...] Tem um trabalho do professor André, que é precursor disso, que é uma versão inicial do meta-learning para quantificação, que é o MLQ"; [00:16:12]: "Então, talvez valha a pena citar aqui também."
- **Uso da quali da Isabella:** consultei a p. 1 da quali (PDF p. 2): "Maletzke et al. (2021) propuseram o framework Meta-Learning Quantification (MLQ)"; a entrada correspondente na lista dela (p. 15) é o artigo do IJCAI-20 "The importance of the test set size in quantification assessment". Conferi no PDF do artigo que o MLQ é proposto ali (Seção 5); o ano correto é 2020. Aproveitei só a referência, que já estava no meu .bib (maletzke2020); o texto é meu.
- **Problema:** o trabalho precursor do grupo, de meta-aprendizado por batch, não era citado.
- **Texto ANTES:**

  ```latex
  \citeasnoun{gomes2024} usaram metacaracterísticas de \datasets para recomendar o quantificador mais adequado a cada \dataset.
  ```
- **Texto DEPOIS:**

  ```latex
  \citeasnoun{gomes2024} usaram metacaracterísticas de \datasets para recomendar o quantificador mais adequado a cada \dataset, e \citeasnoun{maletzke2020} já haviam proposto o MLQ (\textit{Meta-Learning Quantification}), que recomenda um quantificador para cada \batch a partir de metacaracterísticas extraídas dos atributos do próprio \batch.
  ```
- **O que foi alterado, passo a passo:**
  1. acrescentei o MLQ logo depois de Gomes et al. (2024), como o orientador pediu;
  2. a descrição (recomendação por batch, metacaracterísticas extraídas dos atributos do batch) foi conferida na Seção 5 do artigo do IJCAI-20, onde o nome MLQ aparece;
  3. a diferença para o MRQ (atributos × distribuição dos escores) fica explícita na Seção 2.3.
- **Impacto em outras partes:** Seção 2.3 descreve o MLQ com mais detalhe.
- **Efeito no tamanho:** aumenta (~2 linhas).
- **Confiança:** alta.

### Mudança 3: RQ (Moreo, Francisco e Sebastiani) na lista de quantificadores que aprendem com batches

- **Onde:** Seção 1, 4º parágrafo, final; página 1.
- **Origem:** comentário do orientador [00:16:33–00:16:42]: "Aí tem um outro estudo, que também eu acho que está na qualificação da Isabela, que é do Morel"; [00:18:27–00:18:32]: "Então, talvez, incluir ele também nessa lista que você mencionou, com a NET, o STNET".
- **Uso da quali da Isabella:** procurei o trabalho na quali (todas as páginas e a lista de referências): não está lá; Moreo só aparece no QuaPy (2021) e em González, Moreo e Sebastiani (2024). Por isso não aproveitei nada da quali aqui; a referência veio da busca na internet (arXiv 2211.08063 lido; versão publicada na ACM TKDD, DOI 10.1145/3606264), e o seu artigo SMQ já a cita (ref. 22). A "confusão" de que o orientador falou parece ser a sigla MLQ: no artigo do Moreo ela significa multi-label quantification.
- **Problema:** o trabalho de regressão sobre as prevalências estimadas por um quantificador, o mais próximo do MRQ quanto ao uso de um regressor, não era citado. A frase sobre regressão sobre distribuições saiu daqui e foi para a 2.3.
- **Texto ANTES:**

  ```latex
  e a HistNetQ trata o \batch como um conjunto, com camadas invariantes à permutação \cite{perezmon2024}. Nos dois casos, o problema é uma regressão sobre distribuições, em que cada distribuição é observada apenas por uma amostra \cite{szabo2016}.
  ```
- **Texto DEPOIS:**

  ```latex
  a HistNetQ trata o \batch como um conjunto, com camadas invariantes à permutação \cite{perezmon2024}, e o RQ ajusta um regressor que leva as prevalências estimadas por um quantificador às prevalências reais \cite{moreo2023}.
  ```
- **O que foi alterado, passo a passo:**
  1. incluí o RQ na mesma enumeração da QuaNet e da HistNetQ;
  2. a descrição foi conferida na Seção 5.2.1 do artigo (arXiv 2211.08063): um regressor multissaída aprende a levar as prevalências "não corrigidas" do quantificador às verdadeiras;
  3. movi a frase sobre regressão sobre distribuições (szabo2016) para a Seção 2.3, onde descrevo QuaNet e HistNetQ.
- **Impacto em outras partes:** nova entrada moreo2023 no .bib (% VERIFICAR); Seção 2.3 descreve o RQ como stacking.
- **Efeito no tamanho:** neutro.
- **Confiança:** alta.

### Mudança 4: Parágrafo de assertivas (constatações) antes da hipótese

- **Onde:** Seção 1, novo 5º parágrafo; páginas 1–2.
- **Origem:** comentário do orientador [00:31:27–00:31:33]: "Mas a gente precisa fundamentar essa tua hipótese, tá? Ela precisa vir de algumas assertivas"; [00:35:27–00:35:38]: "na qualificação da Isabela, ela estruturou ali algumas assertivas que eu acho que você pode incluir no teu trabalho, para além dessas que você já tem"; [00:36:09]: "Até referenciar talvez o trabalho do Iberamia".
- **Uso da quali da Isabella:** consultei a p. 4 da quali (PDF p. 5), fim da seção "Quantificação": constatações i)–iii) com citações. Aproveitei só a estrutura (lista numerada de constatações antes da hipótese); o conteúdo e as referências são do seu trabalho. A constatação (i) dela usa o mesmo artigo do IJCAI-20, que já estava no seu .bib.
- **Problema:** a hipótese não tinha fundamentação explícita.
- **Texto ANTES:**

  ```latex
  (não havia este parágrafo)
  ```
- **Texto DEPOIS:**

  ```latex
  Esses trabalhos e os resultados empíricos da área permitem reunir algumas constatações: (i) o desempenho de um quantificador muda com o tamanho e a composição dos \batches de teste \cite{maletzke2020}; (ii) nenhum quantificador supera os demais em todos os \datasets e tipos de mudança de distribuição \cite{schumacher2025,gonzalez2024}; e (iii) o erro dos quantificadores depende da distribuição dos escores do classificador, como visto acima, e varia com a prevalência real do \batch (Figura~\ref{fig:prev}). Em conjunto, essas constatações indicam que as características de cada \batch, e não só a sua prevalência, influenciam o resultado da quantificação.
  ```
- **O que foi alterado, passo a passo:**
  1. criei um parágrafo com constatações numeradas, na mesma forma (lista de constatações que leva à hipótese) que a Isabella usou;
  2. (i) vem do IJCAI-20 (maletzke2020), cujo resumo diz que o tamanho do conjunto de teste muda o desempenho;
  3. (ii) retoma Schumacher et al. (2025) e González et al. (2024), já citados;
  4. (iii) junta o que o 3º parágrafo já diz sobre os escores com a Figura 4 (constatação empírica sua, sugerida pelo orientador em [00:33:32–00:33:43]);
  5. havia uma constatação (iv), com o seu artigo do IBERAMIA; ela foi removida a seu pedido em 12/11, e o artigo continua citado na Seção 2.3 e na Seção 3.1;
  6. fechei com a conclusão que o orientador formulou em [00:36:33–00:36:37] (as características do batch são relevantes).
- **Impacto em outras partes:** maletzke2020 passa a ser citado.
- **Efeito no tamanho:** aumenta (~5 linhas).
- **Confiança:** alta (texto aprovado por você em 12/11).

### Mudança 5: Hipótese reformulada e fundamentada

- **Onde:** Seção 1, parágrafo da hipótese (agora o 6º); página 2.
- **Origem:** comentário do orientador [00:30:47–00:31:19]: "Eu até escrevi ali no comentário, parece um pouco rasa [...] tudo que a gente propõe, a gente propõe de certo modo pra melhorar em algum sentido"; [00:36:33–00:36:37]: "a hipótese é que as características que compõem o batch, são relevantes também para a quantificação".
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** a hipótese só dizia que o erro seria menor, o que vale para qualquer proposta; faltava o porquê.
- **Texto ANTES:**

  ```latex
  A hipótese deste trabalho é que, sob mudança na probabilidade a priori, esse regressor estima prevalências com erro absoluto menor que o do quantificador de referência de melhor desempenho em cada cenário.
  ```
- **Texto DEPOIS:**

  ```latex
  A hipótese deste trabalho é que a distribuição dos escores de um \batch traz informação sobre a sua prevalência além da que os quantificadores de referência aproveitam. Se for assim, um regressor que aprende, com \batches amostrados do conjunto de treinamento, a relação entre metacaracterísticas dessa distribuição e a prevalência deve estimar prevalências com erro absoluto menor que o do quantificador de referência de melhor desempenho em cada cenário, sob mudança na probabilidade a priori.
  ```
- **O que foi alterado, passo a passo:**
  1. a primeira frase passou a enunciar a hipótese de fundo (a distribuição dos escores do batch carrega informação), como o orientador formulou;
  2. a segunda frase mantém a consequência testável que já existia (erro menor que o da melhor referência em cada cenário), agora derivada da primeira;
  3. "esse regressor" deixou de existir como antecedente (o §5 saiu), por isso o regressor é descrito na própria frase.
- **Impacto em outras partes:** Seção 5 retoma a primeira frase da hipótese e a confronta com os resultados.
- **Efeito no tamanho:** aumenta (~2 linhas).
- **Confiança:** alta (aprovada por você em 12/11: "O resto está ok").

### Mudança 6: Parágrafo "Este projeto propõe o MRQ..." retirado da introdução

- **Onde:** Seção 1, antigo 5º parágrafo; página 2 da versão anterior.
- **Origem:** comentários do orientador [00:30:20–00:30:29]: "esse parágrafo aqui de esse projeto propõe [...] ou deixa no final da introdução, ou incorpora ele lá na seção 1.1"; [00:24:32–00:24:35] (árvores): "é melhor deixar genérico, né? Um regressor estima o vetor de prevalências"; [00:25:19–00:25:23] (calibração): "é só remover essa palavra de calibração. O regressor é treinado com batches amostrados do próprio conjunto de treinamento"; [00:28:00–00:28:13] (última frase): "remover ou mover pra outro lugar [...] tirar essa parte que o regressor aprende uma correção dessa estimativa".
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** o parágrafo repetia o objetivo geral, adiantava o método (árvores, estimativa do EM) e usava "calibração" e "correção".
- **Texto ANTES:**

  ```latex
  Este projeto propõe o \NomeModelo{} (\textit{\NomeModeloExtenso}), que aplica a lógica do meta-aprendizado no nível do \batch. Cada \batch é descrito por metacaracterísticas da distribuição dos escores de um classificador, e um regressor baseado em árvores de decisão estima o vetor de prevalências a partir delas. O regressor é treinado com \batches de calibração amostrados do próprio conjunto de treinamento. As metacaracterísticas podem incluir a estimativa do EM; nesse caso, o regressor aprende uma correção dessa estimativa.
  ```
- **Texto DEPOIS:**

  ```latex
  (parágrafo removido; o conteúdo passou para o objetivo geral, na mudança seguinte)
  ```
- **O que foi alterado, passo a passo:**
  1. removi o parágrafo da introdução (opção "incorporar na 1.1", que você não contestou);
  2. a ideia central (meta-aprendizado no nível do batch, descrição por metacaracterísticas dos escores, regressor treinado com batches do treinamento) foi para o objetivo geral;
  3. não levei "baseado em árvores de decisão" (item 7), "de calibração" (item 6) nem a frase sobre a estimativa do EM e a "correção" (item 8).
- **Impacto em outras partes:** objetivo geral (mudança seguinte); a hipótese deixou de usar "esse regressor".
- **Efeito no tamanho:** reduz (~4 linhas).
- **Confiança:** alta.

### Mudança 7: Objetivo geral com o conteúdo do antigo §5

- **Onde:** Seção 1.1, 1º parágrafo; página 2.
- **Origem:** comentário do orientador [00:29:25–00:29:36]: "Que é o que você coloca ali no início da sessão 1.1. O objetivo geral é propor e avaliar o MRQ [...] então ali é o teu objetivo, que é a mesma frase."
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** o objetivo geral e o §5 diziam a mesma coisa com palavras diferentes.
- **Texto ANTES:**

  ```latex
  O objetivo geral é propor e avaliar o \NomeModelo{}, um quantificador que estima o vetor de prevalências de um \batch por regressão multissaída sobre metacaracterísticas da distribuição dos escores de um classificador, em cenários binários e multiclasse.
  ```
- **Texto DEPOIS:**

  ```latex
  O objetivo geral é propor e avaliar o \NomeModelo{} (\textit{\NomeModeloExtenso}), um quantificador que aplica o meta-aprendizado no nível do \batch: cada \batch é descrito por metacaracterísticas da distribuição dos escores de um classificador, e um regressor multissaída, treinado com \batches amostrados do próprio conjunto de treinamento, estima o vetor de prevalências a partir delas, em cenários binários e multiclasse.
  ```
- **O que foi alterado, passo a passo:**
  1. acrescentei o nome por extenso (antes estava no §5);
  2. acrescentei "aplica o meta-aprendizado no nível do batch" e "treinado com batches amostrados do próprio conjunto de treinamento", vindos do §5;
  3. mantive "regressor multissaída" sem mencionar árvores.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** aumenta (~1 linha).
- **Confiança:** alta.

### Mudança 8: Objetivo específico 1: "batches de treinamento"

- **Onde:** Seção 1.1, item 1; página 2.
- **Origem:** comentário do orientador [00:22:06–00:22:22] e [00:37:56–00:38:06]: "a minha sugestão é só tirar a questão da palavra calibração pra esse momento".
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** "batches de calibração" remete a calibração de probabilidades, que o orientador quer evitar por ora.
- **Texto ANTES:**

  ```latex
  \item formalizar o \NomeModelo{}: geração dos \batches de calibração a partir do conjunto de treinamento, extração das metacaracterísticas e treinamento do regressor;
  ```
- **Texto DEPOIS:**

  ```latex
  \item formalizar o \NomeModelo{}: geração dos \batches de treinamento a partir do conjunto de treinamento, extração das metacaracterísticas e treinamento do regressor;
  ```
- **O que foi alterado, passo a passo:**
  1. troquei "de calibração" por "de treinamento" (termo aprovado por você).
- **Impacto em outras partes:** a mesma troca foi feita em todo o texto (mudanças nas Seções 3, 4, 5 e no Apêndice D) e nas Figuras 1, 8 e 10.
- **Efeito no tamanho:** neutro.
- **Confiança:** alta.

### Mudança 9: Objetivo específico 2 sem "baseados em árvores"

- **Onde:** Seção 1.1, item 2; página 2.
- **Origem:** comentário do orientador [00:38:15–00:38:22]: "A questão, de novo, né, somente em árvores".
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** restringir a árvores exigiria justificativa.
- **Texto ANTES:**

  ```latex
  descritores derivados do algoritmo EM, e comparar regressores baseados em árvores;
  ```
- **Texto DEPOIS:**

  ```latex
  descritores derivados do algoritmo EM, e comparar regressores;
  ```
- **O que foi alterado, passo a passo:**
  1. removi "baseados em árvores".
- **Impacto em outras partes:** nenhum (a Seção 3 continua dizendo quais regressores foram testados).
- **Efeito no tamanho:** neutro.
- **Confiança:** alta.

### Mudança 10: Objetivo específico 3 sem números

- **Onde:** Seção 1.1, item 3; página 2.
- **Origem:** comentário do orientador [00:38:29–00:38:54]: "não preciso apresentar números aqui, aqui também é uma questão de adiantar o método [...] Comparar o MRQ com quantificadores de referência em vários datasets binários e multiclasse e definir um protocolo experimental robusto".
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** os números (30, 40, 30 repetições) adiantavam o método.
- **Texto ANTES:**

  ```latex
  \item comparar o \NomeModelo{} com quantificadores de referência em \BinBases{} \datasets binários e \McBases{} multiclasse, com protocolo pareado, \NRep{} repetições e testes estatísticos não paramétricos;
  ```
- **Texto DEPOIS:**

  ```latex
  \item comparar o \NomeModelo{} com quantificadores de referência em \datasets binários e multiclasse, com um protocolo experimental pareado e testes estatísticos não paramétricos.
  ```
- **O que foi alterado, passo a passo:**
  1. tirei os números de datasets e de repetições;
  2. "protocolo pareado" virou "protocolo experimental pareado" (o orientador falou em "protocolo experimental robusto"; preferi descrever o que o protocolo é);
  3. troquei o ponto e vírgula final por ponto, porque este passou a ser o último item.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** neutro.
- **Confiança:** alta.

### Mudança 11: Objetivo específico 4 removido

- **Onde:** Seção 1.1, item 4; página 2.
- **Origem:** comentário do orientador [00:38:54–00:39:13]: "eu acho até que daria pra tirar esse último objetivo ali, não entendo como necessariamente objetivo [...] me parece um aspecto de discussão do teu trabalho".
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** era um aspecto de discussão, não um objetivo.
- **Texto ANTES:**

  ```latex
  \item analisar em que condições o \NomeModelo{} reduz ou aumenta o erro em relação aos quantificadores de referência, considerando a prevalência real, o número de classes e as características dos \datasets.
  ```
- **Texto DEPOIS:**

  ```latex
  (item removido)
  ```
- **O que foi alterado, passo a passo:**
  1. removi o item 4.
- **Impacto em outras partes:** a análise continua como próximo passo na Seção 5 ("explicar em que condições o MRQ reduz ou aumenta o erro").
- **Efeito no tamanho:** reduz (~2 linhas).
- **Confiança:** alta.

### Mudança 12: Medidas de erro: AE situado entre as outras medidas

- **Onde:** Seção 2.1, frase antes da Equação 3; página 3.
- **Origem:** comentário do orientador [00:40:26–00:40:56]: "existem outras medidas na literatura pra fazer a medição de erro [...] Você pode mencionar, citar elas, quais são, e ressaltar o erro absoluto, que é uma das principais, mais utilizadas lá, segundo o Sebastiani".
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** a frase dava a entender que o AE é a única medida.
- **Texto ANTES:**

  ```latex
  O erro de uma estimativa é medido pelo erro absoluto (AE, do inglês \textit{absolute error}), uma das medidas analisadas por \citeasnoun{sebastiani2020}:
  ```
- **Texto DEPOIS:**

  ```latex
  Há diversas medidas para o erro de uma estimativa de prevalência, como o erro absoluto (AE, do inglês \textit{absolute error}), o erro absoluto relativo, o erro quadrático e a divergência de Kullback-Leibler. Na análise axiomática de \citeasnoun{sebastiani2020}, o AE e o erro absoluto relativo se destacam como as medidas mais adequadas, e o AE aparece como a mais usada na literatura; este trabalho adota o AE:
  ```
- **O que foi alterado, passo a passo:**
  1. listei quatro das nove medidas que Sebastiani (2020) analisa (AE, RAE, SE, KLD);
  2. registrei a conclusão do artigo, conferida no texto: AE e RAE "stand out as the most satisfactory ones", e a KLD é "the 2nd most frequently used EMQ, after AE";
  3. deixei explícito que o trabalho adota o AE.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** aumenta (~2 linhas).
- **Confiança:** alta.

### Mudança 13: Taxonomia dos quantificadores (agregativos × não agregativos)

- **Onde:** Seção 2.2, início do 1º parágrafo; página 3.
- **Origem:** comentário do orientador [00:41:46–00:42:16]: "Seria importante introduzir, mesmo que brevemente, a taxonomia [...] na questão de agregativo, não agregativo [...] que a maioria dos quantificadores são do tipo agregativo e daí você explica os agregativos ali somente".
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** a seção começava direto pelos agregativos, sem situá-los.
- **Texto ANTES:**

  ```latex
  A maioria dos quantificadores parte de um classificador $h$ que fornece, para cada exemplo,
  ```
- **Texto DEPOIS:**

  ```latex
  Os quantificadores costumam ser divididos em agregativos, que estimam a prevalência a partir das predições de um classificador para cada exemplo, e não agregativos, que estimam a distribuição das classes no \batch sem classificar os exemplos individualmente \cite{esuli2023}. A maioria é agregativa, como todos os métodos usados neste trabalho, e parte de um classificador $h$ que fornece, para cada exemplo,
  ```
- **O que foi alterado, passo a passo:**
  1. acrescentei uma frase com a taxonomia, citando esuli2023 (já no .bib);
  2. emendei a frase existente, que agora diz que a maioria é agregativa, como os métodos usados aqui.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** aumenta (~2 linhas).
- **Confiança:** média: confira se a definição bate com a do livro de Esuli et al. (2023).

### Mudança 14: Seção 2.3 renomeada para "Trabalhos relacionados"

- **Onde:** Título da Seção 2.3; página 4.
- **Origem:** comentário do orientador [00:46:28–00:46:39]: "Ela poderia até ser trocada por trabalhos relacionados"; decisão sua (resposta de 11/11): "vamos fazer trabalhos relacionados".
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** a seção misturava fundamentação e trabalhos relacionados e apresentava o MRQ.
- **Texto ANTES:**

  ```latex
  \subsection{Meta-aprendizado e aprendizado a partir de \batches}
  ```
- **Texto DEPOIS:**

  ```latex
  \subsection{Trabalhos relacionados}
  \label{sec:relacionados}
  ```
- **O que foi alterado, passo a passo:**
  1. troquei o título;
  2. acrescentei o rótulo sec:relacionados, usado na Seção 3.1.
- **Impacto em outras partes:** Seção 3.1 passa a citar a Seção 2.3.
- **Efeito no tamanho:** neutro.
- **Confiança:** alta.

### Mudança 15: 2.3, 1º parágrafo: meta-aprendizado clássico e Gomes et al. (2024)

- **Onde:** Seção 2.3, 1º parágrafo; página 4.
- **Origem:** comentário do orientador [00:43:29–00:44:31]: "fundamentar um pouco mais a parte de meta-aprendizado [...] caracterizar um pouco mais [...] questão de meta-target, pra que, como que é usado ali o meta-aprendizado no geral [...] Aí você pode [...] seguir com o trabalho do Gomes, que daí, o Gomes é mais parecido com esse meta-learning clássico".
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** faltavam o meta-alvo e o uso clássico; Gomes não era situado como meta-aprendizado clássico.
- **Texto ANTES:**

  ```latex
  No meta-aprendizado, um metaexemplo descreve uma tarefa por meio de metacaracterísticas, como medidas estatísticas, de teoria da informação ou de complexidade dos dados, e o alvo é alguma propriedade do aprendizado nessa tarefa, por exemplo o algoritmo de melhor desempenho \cite{brazdil2022,rivolli2022}. Na quantificação, \citeasnoun{gomes2024} seguiram esse esquema com \datasets como metaexemplos e o quantificador recomendado como alvo.
  ```
- **Texto DEPOIS:**

  ```latex
  No meta-aprendizado, cada metaexemplo descreve uma tarefa de aprendizado por meio de metacaracterísticas, como medidas estatísticas, de teoria da informação ou de complexidade dos dados, e associa a elas um meta-alvo, por exemplo o algoritmo de melhor desempenho na tarefa; um metamodelo treinado com esses metaexemplos recomenda algoritmos para tarefas novas \cite{brazdil2022,rivolli2022}. Na quantificação, \citeasnoun{gomes2024} seguiram esse esquema clássico, com \datasets como metaexemplos e o quantificador recomendado como meta-alvo.
  ```
- **O que foi alterado, passo a passo:**
  1. introduzi o termo "meta-alvo" e o metamodelo que recomenda algoritmos para tarefas novas;
  2. chamei o esquema de Gomes et al. de "clássico", como o orientador caracterizou.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** aumenta (~1 linha).
- **Confiança:** alta.

### Mudança 16: 2.3, 2º parágrafo: aprendizado no nível do batch (MLQ, QuaNet, HistNetQ, SMQ)

- **Onde:** Seção 2.3, 2º parágrafo (novo); página 4.
- **Origem:** comentário do orientador [00:44:46–00:45:50]: "aí vai ter uma transição daqui, para o meta-aprendizado a nível de batch [...] aí você vai mencionar o trabalho do professor André, né, e também do QANET, da Xnet [...] o QANET a gente pode entender como meta-aprendizado, o Xnet também"; citação do IBERAMIA: decisão sua.
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** faltava a transição para o nível do batch, com os trabalhos que fazem isso.
- **Texto ANTES:**

  ```latex
  No \NomeModelo{}, o metaexemplo é o \batch, as metacaracterísticas resumem a distribuição de seus escores e o alvo é o próprio vetor de prevalências. A QuaNet \cite{esuli2018} e a HistNetQ \cite{perezmon2024} também aprendem com \batches de prevalência conhecida, mas com redes neurais; o \NomeModelo{} usa descritores explícitos e de baixa dimensão e comitês de árvores: florestas aleatórias (RF, \textit{random forests}) \cite{breiman2001}, árvores extremamente aleatorizadas (ET, \textit{extremely randomized trees}) \cite{geurts2006} e \textit{gradient boosting} (GBR) \cite{friedman2001}.
  ```
- **Texto DEPOIS:**

  ```latex
  Outros trabalhos levam essa ideia ao nível do \batch. No MLQ \cite{maletzke2020}, \batches de tamanhos e prevalências variados são extraídos de uma parte do treinamento reservada para validação; cada um é descrito pelo seu tamanho, por estatísticas dos atributos, como coeficiente de variação, assimetria e curtose, e pela distância calculada pelo DyS, e um classificador aprende a recomendar o quantificador mais adequado a cada \batch. A QuaNet \cite{esuli2018} e a HistNetQ \cite{perezmon2024} aprendem com \batches de prevalência conhecida por meio de redes neurais, o que pode ser visto como uma regressão sobre distribuições, em que cada distribuição é observada apenas por uma amostra \cite{szabo2016}. O SMQ \cite{riveros2026} descreve distribuições de escores sintéticas pela média, variância, assimetria e curtose e treina um regressor que associa esses descritores à prevalência.
  ```
- **O que foi alterado, passo a passo:**
  1. tirei a apresentação do MRQ deste parágrafo (o orientador não gostou de ver o método aqui, [00:46:14–00:46:24]);
  2. descrevi o MLQ com o que conferi no artigo (batches da metade de validação, tamanho, estatísticas dos atributos, distância do DyS, classificador recomendador);
  3. mantive QuaNet e HistNetQ e trouxe para cá a frase de regressão sobre distribuições (szabo2016), que estava na introdução;
  4. acrescentei o SMQ, seu artigo do IBERAMIA;
  5. a menção aos regressores RF, ET e GBR, com as citações, foi para a Seção 3.1.
- **Impacto em outras partes:** Seção 3.1 recebe as citações dos regressores; .bib ganha riveros2026.
- **Efeito no tamanho:** aumenta (~4 linhas).
- **Confiança:** alta.

### Mudança 17: 2.3, 3º parágrafo: stacking e RQ

- **Onde:** Seção 2.3, 3º parágrafo (novo); página 4.
- **Origem:** comentário do orientador [00:47:36–00:48:05]: "daria para trazer ali o trabalho do Moreu [...] é mais caracterizado com uma técnica de stacking, no qual ele utiliza a predição de um modelo base para construir um segundo método. E ele faz esse tipo de construção também a partir de batchs"; [00:49:08–00:49:16]: "talvez você tenha que brevemente dar uma explicada [...] sobre stacking".
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** stacking não era definido, e o RQ não era descrito.
- **Texto ANTES:**

  ```latex
  (não havia este parágrafo)
  ```
- **Texto DEPOIS:**

  ```latex
  No \textit{stacking}, as predições de um ou mais modelos base são a entrada de um segundo modelo, treinado para prever a mesma variável \cite{wolpert1992}. O RQ \cite{moreo2023} aplica essa ideia a \batches: um quantificador é aplicado a \batches extraídos de uma parte separada do treinamento, e um regressor multissaída aprende a levar as prevalências estimadas às prevalências reais, o que permite captar dependências entre as classes no cenário multirrótulo.
  ```
- **O que foi alterado, passo a passo:**
  1. defini stacking em uma frase, citando Wolpert (1992) (referência nova, DOI conferido);
  2. descrevi o RQ como stacking em nível de batch, com os passos conferidos no artigo (divisão LQ/LR, amostras ML-APP, regressor multissaída).
- **Impacto em outras partes:** novas entradas wolpert1992 e moreo2023 no .bib (% VERIFICAR).
- **Efeito no tamanho:** aumenta (~4 linhas).
- **Confiança:** alta.

### Mudança 18: 3.1: o MRQ entre meta-aprendizado em nível de batch e stacking

- **Onde:** Seção 3.1, 1º parágrafo, início; página 4.
- **Origem:** comentário do orientador [00:48:56–00:49:08]: "E depois ali, em modelo proposto, você fala, olha, o MRQ então é uma técnica que nós estamos propondo, que busca unir meta-aprendizado a nível de batch e de stacking"; [00:20:39–00:21:05]: "É um meta-aprendizado que você está extraindo features da distribuição de scores e também está adicionando a predição do modelo [...] dá para dizer que são as duas coisas". Item 6 (calibração).
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** o método não se situava em relação aos trabalhos da Seção 2.3; usava "batches de calibração".
- **Texto ANTES:**

  ```latex
  O \NomeModelo{} estima a prevalência de um \batch em duas etapas (Figura~\ref{fig:fluxo}). No treinamento, um classificador gera escores para os exemplos de $D$, \batches de calibração com prevalência conhecida são amostrados de $D$,
  ```
- **Texto DEPOIS:**

  ```latex
  O \NomeModelo{} combina as duas linhas da Seção~\ref{sec:relacionados}: como o MLQ e o SMQ, descreve cada \batch por metacaracterísticas, aqui extraídas da distribuição dos escores de um classificador, e, nas configurações que incluem a estimativa do EM, usa a saída de um quantificador como entrada do regressor, como no \textit{stacking}. Ele estima a prevalência de um \batch em duas etapas (Figura~\ref{fig:fluxo}). No treinamento, um classificador gera escores para os exemplos de $D$, \batches de treinamento com prevalência conhecida são amostrados de $D$,
  ```
- **O que foi alterado, passo a passo:**
  1. acrescentei uma frase que situa o MRQ: meta-aprendizado em nível de batch e, nas configurações com o EM, stacking;
  2. troquei "batches de calibração" por "batches de treinamento".
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** aumenta (~2 linhas).
- **Confiança:** alta.

### Mudança 19: Legenda e rótulo da Figura 1 sem "calibração"

- **Onde:** Seção 3.1, Figura 1 (legenda e caixa do diagrama); página 5.
- **Origem:** item 6 (orientador, [00:23:01–00:23:10]): "você fala dados ou treino de calibração ou batches de calibração".
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** a figura e a legenda usavam "calibração".
- **Texto ANTES:**

  ```latex
  (a) treinamento do regressor com \batches de calibração;
  ```
- **Texto DEPOIS:**

  ```latex
  (a) treinamento do regressor com \batches de treinamento;
  ```
- **O que foi alterado, passo a passo:**
  1. troquei o termo na legenda;
  2. troquei "Batches de calibração" por "Batches de treinamento" na caixa do diagrama (scripts/figura_fluxo.py).
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** neutro.
- **Confiança:** alta.

### Mudança 20: 3.1, 2º parágrafo: "batches de treinamento"

- **Onde:** Seção 3.1, 2º parágrafo; página 5.
- **Origem:** item 6 (orientador).
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** termo a evitar.
- **Texto ANTES:**

  ```latex
  São amostrados $B$ \batches de calibração $S_b$,
  ```
- **Texto DEPOIS:**

  ```latex
  São amostrados $B$ \batches de treinamento $S_b$,
  ```
- **O que foi alterado, passo a passo:**
  1. troquei o termo.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** neutro.
- **Confiança:** alta.

### Mudança 21: Conjunto MOM renomeado para 4MF, com a origem no SMQ

- **Onde:** Seção 3.1, lista dos conjuntos, item 1; página 5. Também nas tabelas e figuras (gerado).
- **Origem:** pedido seu (resposta de 11/11): "Troque tudo o MOM por 4MF"; citação do SMQ: decisão sua sobre o IBERAMIA.
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** o nome MOM não era o usado no grupo (4MF).
- **Texto ANTES:**

  ```latex
  \item MOM: média, variância, assimetria e curtose dos escores de cada classe no \batch ($4c$ valores);
  ```
- **Texto DEPOIS:**

  ```latex
  \item 4MF: média, variância, assimetria e curtose dos escores de cada classe no \batch ($4c$ valores), os descritores usados no SMQ \cite{riveros2026};
  ```
- **O que foi alterado, passo a passo:**
  1. troquei MOM por 4MF aqui e, via scripts/config.py, em todas as tabelas, figuras e frases geradas;
  2. acrescentei que são os descritores do SMQ, o que faz a citação ao IBERAMIA aparecer de forma natural.
- **Impacto em outras partes:** Seções 4.3 e 4.4 e Apêndices B–D (rótulos 4MF).
- **Efeito no tamanho:** neutro.
- **Confiança:** alta.

### Mudança 22: Conjunto EMQ renomeado para EM1

- **Onde:** Seção 3.1, lista dos conjuntos, item 2; página 5. Também nas tabelas e figuras (gerado).
- **Origem:** comentário do orientador [00:50:38–00:51:14]: "essa questão aqui do [...] de você nomear uma das suas variantes como MQ [...] vai inevitavelmente causar alguma confusão [...] a minha sugestão seria você mudar, mesmo que pouca coisa, essa nomenclatura"; [00:52:44]: "Você poderia chamar de EM1, E1"; nome escolhido por você: EM1.
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** MRQ-EMQ e o baseline EMQ se confundiam nos resultados.
- **Texto ANTES:**

  ```latex
  \item EMQ: estimativa final do EM
  ```
- **Texto DEPOIS:**

  ```latex
  \item EM1: estimativa final do EM
  ```
- **O que foi alterado, passo a passo:**
  1. troquei EMQ por EM1 no nome do conjunto; a configuração principal passa a ser MRQ-EM1 (GBR);
  2. a troca vale para todas as tabelas, figuras e frases geradas (scripts/config.py).
- **Impacto em outras partes:** Seções 4.3 e 4.4 e Apêndices B–D.
- **Efeito no tamanho:** neutro.
- **Confiança:** alta.

### Mudança 23: Perturbação do SEN explicada de forma direta, sem o resultado 2×10⁻¹⁵ e sem "correção"

- **Onde:** Seção 3.1, último parágrafo; página 6.
- **Origem:** comentários do orientador [00:55:07–00:56:40]: "A perturbação multiplica as prevalências de todas as classes pelo mesmo fator. Após renormalização, devolve as... Eu acho que eu não entendi essa frase [...] Se você conseguir explicar melhor"; [00:56:47–00:57:03]: "Nos 30 datasets binários, o maior valor absoluto observado foi 2 elevado a 10 menos 15. Essa parte aqui [...] Não é bom tá aqui [...] Aqui você já tá adiantando uma parte de resultado"; item 8 ("correção").
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** a explicação era confusa, havia um resultado no método e a frase "aprendem uma correção" remetia a calibração.
- **Texto ANTES:**

  ```latex
  Na implementação avaliada, a perturbação multiplica as prevalências de todas as classes pelo mesmo fator e, após a renormalização, devolve as prevalências originais. Por isso, as diferenças por perturbação e seus resumos ($4c+2$ valores) são nulos em todos os \batches: nos \BinBases{} \datasets binários, o maior valor absoluto observado foi \FeatNulasMax. Na prática, o conjunto SEN é a estimativa do EM acrescida da variação entre as metades do \batch. Como os conjuntos EMQ e SEN contêm a estimativa do EM, as configurações que os usam aprendem uma correção dessa estimativa.
  ```
- **Texto DEPOIS:**

  ```latex
  Na implementação avaliada, a perturbação não teve efeito. Ela multiplicava as prevalências de treinamento de todas as classes pelo mesmo fator e depois as dividia pela soma, para que voltassem a somar 1, o que as devolvia aos valores originais: com prevalências de 0,3 e 0,7 e perturbação de $+10\%$, por exemplo, os valores passavam a 0,33 e 0,77, que somam 1,1 e, divididos por 1,1, voltam a ser 0,3 e 0,7. Para mudar a proporção entre as classes, cada classe teria de ser perturbada separadamente. O EM perturbado rodou, portanto, com as prevalências originais, e as diferenças por perturbação e seus resumos ($4c+2$ valores) foram nulos (Apêndice~\ref{ap:features}). Na prática, o conjunto SEN é a estimativa do EM acrescida da variação entre as metades do \batch.
  ```
- **O que foi alterado, passo a passo:**
  1. comecei pela consequência ("não teve efeito") e depois expliquei o mecanismo (multiplicação de todas as classes pelo mesmo fator, divisão pela soma que desfaz a multiplicação), com um exemplo numérico (0,3 e 0,7 com +10%), reescrito em 12/11 porque a primeira versão também não ficou clara;
  2. acrescentei que a correção exige perturbar cada classe separadamente;
  3. tirei o valor 2×10⁻¹⁵, que já está no Apêndice D, e passei a remeter a ele;
  4. removi a frase "aprendem uma correção dessa estimativa" (a ideia agora está na frase de stacking do 1º parágrafo).
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** aumenta (~3 linhas).
- **Confiança:** alta.

### Mudança 24: Regressores com as citações que estavam na 2.3

- **Onde:** Seção 3.1, último parágrafo; página 6.
- **Origem:** consequência do item 16 (tirar o MRQ da 2.3, [00:46:14–00:46:24]).
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** as citações de RF, ET e GBR estavam na 2.3, junto da descrição do MRQ.
- **Texto ANTES:**

  ```latex
  Cada conjunto foi combinado com três regressores: RF e ET com \NArvores{} árvores e no mínimo \MinFolha{} exemplos por folha, e GBR com \NEstGBR{} estágios, ajustado separadamente para cada classe.
  ```
- **Texto DEPOIS:**

  ```latex
  Cada conjunto foi combinado com três regressores: florestas aleatórias (RF, \textit{random forests}) \cite{breiman2001} e árvores extremamente aleatorizadas (ET, \textit{extremely randomized trees}) \cite{geurts2006}, com \NArvores{} árvores e no mínimo \MinFolha{} exemplos por folha, e \textit{gradient boosting} (GBR) \cite{friedman2001}, com \NEstGBR{} estágios, ajustado separadamente para cada classe.
  ```
- **O que foi alterado, passo a passo:**
  1. escrevi os nomes por extenso e as siglas, que antes eram definidos na 2.3;
  2. trouxe as três citações.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** aumenta (~1 linha).
- **Confiança:** alta.

### Mudança 25: 3.2: "batches de treinamento" no protocolo

- **Onde:** Seção 3.2, 3º parágrafo; página 6.
- **Origem:** item 6 (orientador).
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** termo a evitar.
- **Texto ANTES:**

  ```latex
  Os \batches de calibração do \NomeModelo{} são sorteados do conjunto de treinamento,
  ```
- **Texto DEPOIS:**

  ```latex
  Os \batches de treinamento do \NomeModelo{} são sorteados da partição de treinamento,
  ```
- **O que foi alterado, passo a passo:**
  1. troquei o termo;
  2. troquei "do conjunto de treinamento" por "da partição de treinamento" para não repetir "treinamento" na mesma oração e para casar com o parágrafo anterior, que fala em partição.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** neutro.
- **Confiança:** alta.

### Mudança 26: Cálculo do AE por dataset explicitado e pior configuração na comparação

- **Onde:** Seção 3.2, penúltimo parágrafo, início; página 7.
- **Origem:** comentários do orientador [00:58:00–01:01:17] ("Aqui eu não entendi bem o que você tá querendo dizer [...] É a média dos 30 mil? Ou é [...] Média das médias"; "o menos pior é você aplicar as avaliações estatísticas sobre as 30 estimativas") e [01:06:42–01:07:10] ("Interessante incluir [...] A de menor e a de maior [...] Para ver onde que a melhor fica. E onde que a pior vai [...] Pelo menos no gráfico"); opção (b) escolhida por você.
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** o cálculo era ambíguo; só a melhor configuração entrava na comparação.
- **Texto ANTES:**

  ```latex
  O desempenho de cada método em cada \dataset é o AE (Equação~\ref{eq:ae}) médio sobre todos os \batches de teste das \NRep{} repetições. A comparação com os quantificadores de referência usa uma única configuração do \NomeModelo{}, a de menor rank médio entre as nove na média dos dois cenários. Com as nove no mesmo ranking, as referências perderiam posições para variantes de um mesmo modelo, e o resultado do \NomeModelo{} ficaria inflado.
  ```
- **Texto DEPOIS:**

  ```latex
  O desempenho de cada método em cada \dataset é calculado em três passos: o AE (Equação~\ref{eq:ae}) de cada \batch de teste, a média desses erros nos \batches de cada repetição e a média das \NRep{} repetições. Como todas as repetições têm o mesmo número de \batches, o resultado coincide com a média dos AE de todos os \batches, e os testes estatísticos usam esse valor, um por \dataset. A comparação com os quantificadores de referência inclui duas das nove configurações do \NomeModelo{}, a de menor e a de maior rank médio na média dos dois cenários, para mostrar a distância entre a melhor e a pior escolha; com as nove no mesmo ranking, as referências perderiam posições para variantes de um mesmo modelo, e o resultado do \NomeModelo{} ficaria inflado.
  ```
- **O que foi alterado, passo a passo:**
  1. descrevi o cálculo em três passos (batch → repetição → média das 30) e deixei claro que os testes usam um valor por dataset;
  2. a pior configuração entra pela mesma regra da melhor (maior rank médio na média dos dois cenários): é a MRQ-4MF (RF), a mesma que você citou na reunião [01:07:25];
  3. mantive a justificativa de não pôr as nove no mesmo ranking.
- **Impacto em outras partes:** Tabela 1, Figuras 2 e 3 e texto da Seção 4 passam a ter a pior configuração; Friedman e Nemenyi passam a 10 métodos.
- **Efeito no tamanho:** aumenta (~3 linhas).
- **Confiança:** alta.

### Mudança 27: Wilcoxon: cada teste vale para o seu par

- **Onde:** Seção 3.2, penúltimo parágrafo, final; página 7.
- **Origem:** comentário do orientador [01:20:02–01:20:49]: "A única coisa no Wilcoxon que você não pode fazer é tirar nenhuma conclusão a respeito de mais de uma comparação [...] você não vai poder falar, olha, o método A é o melhor dentre todos"; [01:21:21]: "Podemos deixar".
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** o texto não dizia que o Wilcoxon só vale para cada par.
- **Texto ANTES:**

  ```latex
  a configuração escolhida também é comparada a cada quantificador de referência pelo teste de postos sinalizados de Wilcoxon \cite{wilcoxon1945}, com correção de Holm \cite{holm1979} para as comparações de cada cenário.
  ```
- **Texto DEPOIS:**

  ```latex
  a configuração de menor rank também é comparada a cada quantificador de referência pelo teste de postos sinalizados de Wilcoxon \cite{wilcoxon1945}, com correção de Holm \cite{holm1979}; cada um desses testes vale para o seu par e não ordena os métodos entre si.
  ```
- **O que foi alterado, passo a passo:**
  1. "a configuração escolhida" virou "a configuração de menor rank" (agora há duas configurações na comparação);
  2. acrescentei que cada teste vale para o seu par e não ordena os métodos.
- **Impacto em outras partes:** as frases geradas da Seção 4 foram reescritas no mesmo sentido (mudança na Seção 4).
- **Efeito no tamanho:** aumenta (~1 linha).
- **Confiança:** alta.

### Mudança 28: Máquina descrita (processador e memória) e frase sobre scripts removida

- **Onde:** Seção 3.2, último parágrafo; página 7.
- **Origem:** comentários do orientador [01:22:21–01:22:33]: "É pra você detalhar um pouco melhor a configuração das máquinas. [...] Falar ali o tipo do processador [...] e quantidade de memória RAM"; [01:23:06–01:23:10]: "Eu acho que essa parte não precisa falar. Tabelas, figuras e valores numéricos desse texto são gerados por scripts".
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** faltavam processador e memória; a frase sobre scripts era desnecessária no texto.
- **Texto ANTES:**

  ```latex
  \Procedencia{} Tabelas, figuras e valores numéricos deste texto são gerados por \textit{scripts} a partir dos arquivos de resultados.
  ```
- **Texto DEPOIS:**

  ```latex
  \Procedencia
  ```
- **O que foi alterado, passo a passo:**
  1. removi a frase sobre os scripts;
  2. a macro \Procedencia passou de "Todos foram executados em um servidor Linux de 32 núcleos." para "Todos foram executados em um servidor Linux com processador Intel Core i9-14900 (24 núcleos e 32 \textit{threads}) e 125 GiB de memória RAM.";
  3. processador, núcleos, threads e memória são lidos do próprio servidor pelo scripts/protocolo.py (lscpu e /proc/meminfo); 125 GiB é a memória utilizável informada pelo sistema.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** neutro.
- **Confiança:** alta (valor da memória: ver pendências).

### Mudança 29: Abertura da Seção 4: melhor e pior configuração e conferência com a mediana

- **Onde:** Seção 4, 1º parágrafo; página 7.
- **Origem:** itens 24 (pior configuração, [01:06:42–01:07:10]) e 22 ([01:05:07–01:05:21]: "Depois gerar a tabela da mediana [...] Se a média e a mediana ficarem muito diferentes [...] É melhor seguir a mediana. [...] Se ficar igual, aí pode deixar a média").
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** faltavam a pior configuração e a conferência com a mediana.
- **Texto ANTES:**

  ```latex
  A configuração de menor rank médio entre as nove, na média dos dois cenários, foi a \Principal{}, comparada aos quantificadores de referência nas Seções~\ref{sec:bin} e \ref{sec:mc}; as nove configurações são comparadas entre si na Seção~\ref{sec:ablacao}.
  ```
- **Texto DEPOIS:**

  ```latex
  Entre as nove configurações, a de menor rank médio na média dos dois cenários foi a \Principal{}, e a de maior, a \Pior{}; as duas são comparadas aos quantificadores de referência nas Seções~\ref{sec:bin} e \ref{sec:mc}, e as nove são comparadas entre si na Seção~\ref{sec:ablacao}.
  ```
- **O que foi alterado, passo a passo:**
  1. acrescentei a pior configuração;
  2. a conferência pela mediana (pedido do orientador) foi feita por script; por decisão sua (12/11), o texto mantém a média e não relata a conferência; o resultado dela está em scripts/analise.py (macro FraseMedianaRep, não usada no texto).
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** aumenta (~1 linha).
- **Confiança:** alta.

### Mudança 30: Citação do SMQ como "Riveros et al."

- **Onde:** Seções 1, 2.3 e 3.1 (citações do SMQ) e lista de referências; páginas 1, 4, 5 e 15.
- **Origem:** pedido seu (12/11): "quando se faz a citação não pode ser só Riveros et al?".
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** a citação saía "Riveros Cardus et al.", com os dois sobrenomes.
- **Texto ANTES:**

  ```latex
  author = {Riveros Cardus, Julio Cesar and ...}  →  citação "(Riveros Cardus et al., 2026)"
  ```
- **Texto DEPOIS:**

  ```latex
  author = {Riveros{\SegundoSobrenome{Cardus}}, Julio Cesar and ...}  →  citação "(Riveros et al., 2026)"; lista: "Riveros Cardus, J. C., Maletzke, A. G. e Zalewski, W. (2026)"
  ```
- **O que foi alterado, passo a passo:**
  1. criei em formatacao.tex a macro \SegundoSobrenome, que só imprime o argumento dentro da lista de referências (chave \ifnabibliografia ligada em \referencias);
  2. no .bib, o sobrenome passou a ser Riveros{\SegundoSobrenome{Cardus}}: a citação usa só "Riveros", e a lista mostra os dois sobrenomes, na ordem alfabética de "Riveros Cardus".
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** neutro.
- **Confiança:** alta.

### Mudança 31: Tabela 1 com a pior configuração

- **Onde:** Seção 4, Tabela 1 (legenda e linhas); página 8.
- **Origem:** item 24 (orientador), opção (b) escolhida por você.
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** a tabela só tinha a melhor configuração.
- **Texto ANTES:**

  ```latex
  \caption{AE médio e rank médio por método (rank 1 corresponde ao menor AE), com os ranks calculados entre o \Principal{} e os quantificadores de referência\SufTab.}
  ```
- **Texto DEPOIS:**

  ```latex
  \caption{AE médio e rank médio por método (rank 1 corresponde ao menor AE), com os ranks calculados entre as configurações \Principal{} e \Pior{} e os quantificadores de referência\SufTab.}
  ```
- **O que foi alterado, passo a passo:**
  1. a tabela (gerada) ganhou a linha MRQ-4MF (RF) abaixo da MRQ-EM1 (GBR);
  2. os ranks passaram a ser calculados entre 10 métodos (por isso mudam: binário, MRQ-EM1 (GBR) 2,60 → 2,67; multiclasse, 2,48 → 2,80);
  3. a legenda menciona as duas configurações.
- **Impacto em outras partes:** Figuras 2 e 3 e texto das Seções 4.1 e 4.2.
- **Efeito no tamanho:** aumenta (~1 linha).
- **Confiança:** alta.

### Mudança 32: Seções 4.1 e 4.2: frase sobre a pior configuração

- **Onde:** Seção 4.1, 1º parágrafo, e Seção 4.2, parágrafo único; página 8.
- **Origem:** item 24 (orientador).
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** o texto não dizia onde a pior configuração fica.
- **Texto ANTES:**

  ```latex
  (não havia esta frase)
  ```
- **Texto DEPOIS:**

  ```latex
  Já \BinFrasePior.
  ```
- **O que foi alterado, passo a passo:**
  1. acrescentei "Já \BinFrasePior." na 4.1 e "Já \McFrasePior." na 4.2;
  2. no PDF (binário): "Já a configuração de maior rank médio, a MRQ-4MF (RF), teve rank 5,13 e AE médio 0,0472, atrás de 4 das 8 referências; a distância entre o rank dela e o da MRQ-EM1 (GBR) (2,467) fica logo abaixo da diferença crítica (2,473), de modo que o teste de Nemenyi não as distingue.";
  3. no PDF (multiclasse): "Já a configuração de maior rank médio, a MRQ-4MF (RF), teve rank 5,30 e AE médio 0,0367, atrás de 3 das 8 referências; a distância entre o rank dela e o da MRQ-EM1 (GBR) (2,50) supera a diferença crítica."
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** aumenta (~4 linhas no total).
- **Confiança:** alta.

### Mudança 33: Comparações pareadas descritas par a par (Wilcoxon)

- **Onde:** Seções 4.1 e 4.2, frase "Pelo mesmo teste, ..." (gerada); páginas 8 e 10.
- **Origem:** item 25 (orientador).
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** "teve AE significativamente menor que o de todas as 8 referências" soava como conclusão geral.
- **Texto ANTES:**

  ```latex
  o MRQ-EMQ (GBR) teve AE significativamente menor que o de 6 das 8 referências, e nenhuma teve AE significativamente menor que o dele / o MRQ-EMQ (GBR) teve AE significativamente menor que o de todas as 8 referências
  ```
- **Texto DEPOIS:**

  ```latex
  nas 8 comparações pareadas do MRQ-EM1 (GBR) com cada referência, a diferença foi significativa a favor dele em 6, e em nenhuma foi significativa contra ele / nas 8 comparações pareadas do MRQ-EM1 (GBR) com cada referência, a diferença foi significativa a favor dele em todas
  ```
- **O que foi alterado, passo a passo:**
  1. reescrevi o gerador (scripts/analise.py, frase_refs) para descrever o resultado de cada comparação pareada, sem ordenar os métodos.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** neutro.
- **Confiança:** alta.

### Mudança 34: Figura 2 (diagramas CD) com a pior configuração

- **Onde:** Seção 4.1, Figura 2 (legenda e figura); página 9.
- **Origem:** item 24 (orientador), opção (b).
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** a figura só tinha a melhor configuração.
- **Texto ANTES:**

  ```latex
  \caption{Diagramas de diferença crítica entre o \Principal{} e os quantificadores de referência\SufBin.
  ```
- **Texto DEPOIS:**

  ```latex
  \caption{Diagramas de diferença crítica entre as configurações \Principal{} e \Pior{} e os quantificadores de referência\SufBin.
  ```
- **O que foi alterado, passo a passo:**
  1. o diagrama (gerado) passou a ter 10 métodos, com as duas configurações em azul;
  2. a diferença crítica muda com k = 10 (binário 2,19 → 2,47; multiclasse 1,90 → 2,14);
  3. a legenda menciona as duas configurações.
- **Impacto em outras partes:** texto das Seções 4.1 e 4.2 (valores gerados).
- **Efeito no tamanho:** neutro.
- **Confiança:** alta.

### Mudança 35: Figura 3 (boxplots) com a pior configuração e com o que cada caixa resume

- **Onde:** Seção 4.1, Figura 3 (legenda e figura); página 9.
- **Origem:** itens 24 e 23 (orientador, [01:25:15–01:25:24]: "os pontos que estão ali são datasets?").
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** a figura não tinha a pior configuração e não dizia que cada caixa resume os datasets.
- **Texto ANTES:**

  ```latex
  \caption{Rank de cada método por \dataset{} na comparação entre o \Principal{} (caixa azul) e os quantificadores de referência (1 = menor AE). Os métodos estão ordenados pelo rank médio (losango); a linha vertical na caixa é a mediana.}
  ```
- **Texto DEPOIS:**

  ```latex
  \caption{Rank de cada método por \dataset{} na comparação entre as configurações \Principal{} e \Pior{} (caixas azuis) e os quantificadores de referência (1 = menor AE). Cada caixa resume os \BinN{} \datasets binários ou os \McN{} multiclasse; os métodos estão ordenados pelo rank médio (losango), e a linha vertical na caixa é a mediana.}
  ```
- **O que foi alterado, passo a passo:**
  1. o boxplot (gerado) ganhou a MRQ-4MF (RF), também em azul;
  2. a legenda diz que cada caixa resume os 30 datasets binários ou os 40 multiclasse.
- **Impacto em outras partes:** frase gerada \BinFraseMediana passa a considerar 10 métodos.
- **Efeito no tamanho:** aumenta (~1 linha).
- **Confiança:** alta.

### Mudança 36: Figuras distribuídas ao longo do texto

- **Onde:** Seção 4: posição da Tabela 1 e das Figuras 2–5 no código; páginas 7–11.
- **Origem:** comentário do orientador [01:23:33–01:23:56]: "se você conseguir distribuir um pouco melhor aqui os gráficos [...] Já mostra a tabela 1, figura 2 e a figura 3"; decisão sua (resposta de 11/11): "28 distribuir as figuras seria interessante".
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** a Tabela 1 e as Figuras 2 e 3 vinham juntas antes de qualquer texto da seção.
- **Texto ANTES:**

  ```latex
  Tabela 1, Figura 2 e Figura 3 declaradas logo depois do 1º parágrafo da Seção 4, antes da 4.1 (posicionamento [htbp]).
  ```
- **Texto DEPOIS:**

  ```latex
  Tabela 1 depois do 1º parágrafo; Figura 2 depois do 1º parágrafo da 4.1; Figura 3 depois do parágrafo que a explica; Figura 4 depois do seu parágrafo; Figura 5 na 4.3 (posicionamento [!htb]).
  ```
- **O que foi alterado, passo a passo:**
  1. movi cada float para logo depois do parágrafo que o cita pela primeira vez;
  2. troquei [htbp] por [!htb] nesses floats, para o LaTeX aceitar pô-los no próprio ponto;
  3. separei a frase da Figura 3 ("Na Figura 3a, a ordem pela mediana seria outra...") em um parágrafo próprio, entre a Figura 2 e a Figura 3.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** neutro.
- **Confiança:** alta.

### Mudança 37: Seção 4.2: remissão às figuras

- **Onde:** Seção 4.2, 1ª frase; página 8.
- **Origem:** consequência do item 28 (figuras distribuídas).
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** com as figuras na 4.1, a 4.2 precisava remeter a elas.
- **Texto ANTES:**

  ```latex
  e a diferença crítica é \McCD. O \Principal{} teve rank médio
  ```
- **Texto DEPOIS:**

  ```latex
  e a diferença crítica é \McCD{} (Tabela~\ref{tab:resultados} e Figuras~\ref{fig:cd} e \ref{fig:boxplot}). O \Principal{} teve rank médio
  ```
- **O que foi alterado, passo a passo:**
  1. acrescentei a remissão à Tabela 1 e às Figuras 2 e 3.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** neutro.
- **Confiança:** alta.

### Mudança 38: Figura 5 (ablação): o que cada caixa resume

- **Onde:** Seção 4.3, legenda da Figura 5; página 11.
- **Origem:** item 23 (orientador).
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** mesma dúvida dos pontos (datasets ou repetições).
- **Texto ANTES:**

  ```latex
  \caption{Rank de cada configuração do \NomeModelo{} por \dataset{}, calculado apenas entre as nove configurações (1 = menor AE). As configurações estão ordenadas pelo rank médio (losango); a linha vertical na caixa é a mediana.}
  ```
- **Texto DEPOIS:**

  ```latex
  \caption{Rank de cada configuração do \NomeModelo{} por \dataset{}, calculado apenas entre as nove configurações (1 = menor AE). Cada caixa resume os \BinN{} \datasets binários ou os \McN{} multiclasse; as configurações estão ordenadas pelo rank médio (losango), e a linha vertical na caixa é a mediana.}
  ```
- **O que foi alterado, passo a passo:**
  1. acrescentei o que cada caixa resume.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** aumenta (~1 linha).
- **Confiança:** alta.

### Mudança 39: Seção 4.3: nomes 4MF e EM1

- **Onde:** Seção 4.3, 2º parágrafo; página 11.
- **Origem:** pedido seu (4MF) e item 17 (EM1).
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** nomes antigos.
- **Texto ANTES:**

  ```latex
  o rank foi \BinAblRankMom{} com MOM, \BinAblRankSen{} com SEN e \BinAblRankEmq{} com EMQ no binário
  ```
- **Texto DEPOIS:**

  ```latex
  o rank foi \BinAblRankMom{} com 4MF, \BinAblRankSen{} com SEN e \BinAblRankEmq{} com EM1 no binário
  ```
- **O que foi alterado, passo a passo:**
  1. troquei MOM por 4MF e EMQ por EM1.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** neutro.
- **Confiança:** alta.

### Mudança 40: Seção 4.4: "batches de treinamento", 4MF/EM1 e sem "correção não linear"

- **Onde:** Seção 4.4, parágrafo único; página 11.
- **Origem:** itens 6, 8 e 17 (orientador) e pedido seu (4MF).
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** termos a evitar e nomes antigos.
- **Texto ANTES:**

  ```latex
  Nos \batches de calibração da primeira repetição de cada \dataset binário, a fração da variância de cada metacaracterística associada à prevalência real ($\eta^2$) tem mediana \EtaMedEm{} para a estimativa do EM e \EtaMedMedia{} para a média dos escores, mas apenas \EtaMedSenMetades{} para a diferença entre as metades do \batch; no RF, a metacaracterística mais importante foi a \ImpMomTop{} no conjunto MOM (\ImpMomTopVal) e a \ImpEmqTop{} nos conjuntos EMQ (\ImpEmqTopVal) e SEN (\ImpSenTopVal). Nas configurações com a estimativa do EM, o regressor funciona, portanto, como uma correção não linear dessa estimativa (Apêndice~\ref{ap:features}).
  ```
- **Texto DEPOIS:**

  ```latex
  Nos \batches de treinamento da primeira repetição de cada \dataset binário, a fração da variância de cada metacaracterística associada à prevalência real ($\eta^2$) tem mediana \EtaMedEm{} para a estimativa do EM e \EtaMedMedia{} para a média dos escores, mas apenas \EtaMedSenMetades{} para a diferença entre as metades do \batch; no RF, a metacaracterística mais importante foi a \ImpMomTop{} no conjunto 4MF (\ImpMomTopVal) e a \ImpEmqTop{} nos conjuntos EM1 (\ImpEmqTopVal) e SEN (\ImpSenTopVal). Nas configurações com a estimativa do EM, o regressor parte, portanto, dessa estimativa e a combina às demais metacaracterísticas (Apêndice~\ref{ap:features}).
  ```
- **O que foi alterado, passo a passo:**
  1. troquei "de calibração" por "de treinamento";
  2. troquei "conjunto MOM" por "conjunto 4MF" e "conjuntos EMQ" por "conjuntos EM1";
  3. troquei "o regressor funciona, portanto, como uma correção não linear dessa estimativa" por "o regressor parte, portanto, dessa estimativa e a combina às demais metacaracterísticas";
  4. acrescentei o rótulo sec:features, usado pela Discussão.
- **Impacto em outras partes:** Discussão remete a esta seção.
- **Efeito no tamanho:** neutro.
- **Confiança:** alta.

### Mudança 41: Discussão: interpretação em termos de stacking; veredito da hipótese vai para a Seção 5

- **Onde:** Seção 4.5, 1º parágrafo (gerado); página 11.
- **Origem:** itens 8 ("correção"), 5 (stacking) e 31 ([01:38:00–01:38:07]: "você traz aquela hipótese [...] confronta ela com os resultados que você obteve e tira suas conclusões parciais").
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** a Discussão dava o veredito da hipótese, que agora fica na Seção 5, e dizia que o regressor "aprende a corrigi-la".
- **Texto ANTES:**

  ```latex
  No binário, o MRQ-EMQ (GBR) não teve AE significativamente diferente do EMQ, a melhor referência. No multiclasse, teve AE significativamente menor que o do EMQ pelo teste de Wilcoxon, embora o teste de Nemenyi, mais conservador, não separe os dois. Sem os 9 \datasets{} quase duplicados, também teve AE significativamente menor que o da melhor referência nesse subconjunto, o EMQ-BCTS. A hipótese se sustenta, portanto, no cenário multiclasse e não no binário. Como a configuração MRQ-EMQ (GBR) foi escolhida com os mesmos \batches{} de teste, essas conclusões devem ser confirmadas com novas sementes. A estimativa do EM é a metacaracterística mais usada pelo regressor, o que é coerente com o bom desempenho do EM sob mudança na probabilidade a priori \cite{tasche2017,alexandari2020}: o regressor parte de uma estimativa competitiva e aprende a corrigi-la, como a QuaNet faz com estimativas de métodos de contagem \cite{esuli2018}.
  ```
- **Texto DEPOIS:**

  ```latex
  A estimativa do EM foi a metacaracterística mais usada pelo regressor nos conjuntos que a contêm (Seção~\ref{sec:features}), o que é coerente com o bom desempenho do EM sob mudança na probabilidade a priori \cite{tasche2017,alexandari2020}. Nessas configurações, o \NomeModelo{} usa a saída de um quantificador como entrada de um segundo modelo, como no \textit{stacking} \cite{wolpert1992} e no RQ \cite{moreo2023}, mas acrescenta descritores da distribuição dos escores do \batch.
  ```
- **O que foi alterado, passo a passo:**
  1. tirei da Discussão o resumo dos testes e o veredito da hipótese (foram para a Seção 5, frase \ConclusaoParcial);
  2. a frase sobre a seleção da configuração nos mesmos batches de teste também foi para a Seção 5;
  3. troquei "aprende a corrigi-la, como a QuaNet faz..." por stacking (Wolpert, 1992) e RQ (Moreo et al., 2023);
  4. o gerador inclui uma frase sobre a distância entre a melhor e a pior configuração só se ela superar a diferença crítica nos dois cenários (não é o caso no binário, então a frase não aparece).
- **Impacto em outras partes:** Seção 5 recebe o veredito.
- **Efeito no tamanho:** reduz (~5 linhas).
- **Confiança:** alta.

### Mudança 42: Título da Seção 5

- **Onde:** Seção 5, título; página 12.
- **Origem:** comentário do orientador [01:36:42–01:36:47]: "minha sugestão fosse você mudar pra algo do tipo, considerações parciais e próximos passos"; título escolhido por você, que também cobre a exigência da normativa.
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** o título anunciava só resultados esperados, e a seção parecia listar o que já foi feito.
- **Texto ANTES:**

  ```latex
  \section{Resultados e contribuições esperadas}
  ```
- **Texto DEPOIS:**

  ```latex
  \section{Considerações parciais, próximos passos e contribuições esperadas}
  ```
- **O que foi alterado, passo a passo:**
  1. troquei o título.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** neutro.
- **Confiança:** alta.

### Mudança 43: Seção 5, 1º parágrafo: hipótese confrontada com os resultados

- **Onde:** Seção 5, 1º parágrafo; página 12.
- **Origem:** comentário do orientador [01:37:08–01:38:21]: "Você faria uma espécie de uma conclusão resumida, você retomaria a tua hipótese [...] confronta ela com os resultados que você obteve e tira suas conclusões parciais [...] se você respondeu completamente ou parcialmente".
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** a seção começava pela confirmação dos resultados, sem retomar a hipótese.
- **Texto ANTES:**

  ```latex
  O primeiro resultado esperado é a confirmação dos resultados da Seção~\ref{sec:resultados} com uma única configuração do \NomeModelo{}, fixada antes da análise e avaliada com novas sementes.
  ```
- **Texto DEPOIS:**

  ```latex
  A hipótese deste trabalho é que a distribuição dos escores de um \batch traz informação sobre a sua prevalência além da que os quantificadores de referência aproveitam. \ConclusaoParcial
  ```
- **O que foi alterado, passo a passo:**
  1. retomei a hipótese da introdução;
  2. acrescentei a conclusão parcial gerada a partir dos testes, que no PDF fica: "No binário, o MRQ-EM1 (GBR) não teve AE significativamente diferente do da melhor referência, o EMQ; no multiclasse, teve AE significativamente menor que o do EMQ pelo teste de Wilcoxon, embora o teste de Nemenyi não separe os dois, e o resultado se manteve sem os 9 \datasets{} quase duplicados. Os resultados sustentam a hipótese, portanto, no cenário multiclasse, mas não no binário. Como a configuração MRQ-EM1 (GBR) foi escolhida com os mesmos \batches{} de teste, essas conclusões ainda precisam ser confirmadas.";
  3. a confirmação dos resultados passou para o parágrafo de próximos passos.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** neutro.
- **Confiança:** alta.

### Mudança 44: Seção 5, 2º parágrafo: próximos passos

- **Onde:** Seção 5, 2º parágrafo; página 12.
- **Origem:** comentários do orientador [01:07:39–01:09:25] ("o ideal [...] seria a gente propor uma abordagem que a gente conseguisse determinar no treino já, qual é a melhor configuração do MRQ"), [00:24:43–00:24:48] ("fica para um segundo momento testar outros tipos de regressores") e [01:39:19–01:39:47] ("não somente experimental, mas até linhas de estudo").
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** faltavam a escolha da configuração só com o treino e regressores de outras famílias; "batches de calibração".
- **Texto ANTES:**

  ```latex
  Em seguida, espera-se explicar em que condições o \NomeModelo{} reduz ou aumenta o erro, relacionando o ganho à prevalência real, ao número de classes, à dificuldade do \dataset e ao desajuste entre os \batches de calibração e de teste. Também se espera avaliar o conjunto SEN com a perturbação de prevalências corrigida, medir o custo computacional e analisar a sensibilidade do \NomeModelo{} ao tamanho do \batch, ao número de \batches de calibração e ao classificador base.
  ```
- **Texto DEPOIS:**

  ```latex
  O primeiro dos próximos passos é escolher a configuração do \NomeModelo{} apenas com os dados de treinamento, em vez de compará-las nos \batches de teste, e confirmar os resultados com novas sementes. Em seguida, pretende-se estudar quais metacaracterísticas e quais regressores determinam o desempenho, incluindo regressores de outras famílias, e explicar em que condições o \NomeModelo{} reduz ou aumenta o erro, relacionando-o à prevalência real, à dificuldade do \dataset e ao desajuste entre os \batches de treinamento e de teste. Também se pretende avaliar o conjunto SEN com a perturbação de prevalências corrigida, medir o custo computacional e analisar a sensibilidade do \NomeModelo{} ao tamanho do \batch, ao número de \batches de treinamento e ao classificador base.
  ```
- **O que foi alterado, passo a passo:**
  1. o primeiro passo passou a ser escolher a configuração só com o treino e confirmar com novas sementes;
  2. acrescentei o estudo de metacaracterísticas e regressores, com regressores de outras famílias;
  3. tirei "ao número de classes" das condições (a análise mostrou que ele não explica o desempenho relativo);
  4. troquei "de calibração" por "de treinamento" (2×) e "espera-se"/"se espera" por "pretende-se"/"se pretende" (são planos, não resultados).
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** aumenta (~2 linhas).
- **Confiança:** alta.

### Mudança 45: Seção 5: contribuições 2 e 3 reformuladas

- **Onde:** Seção 5, lista de contribuições, itens 2 e 3; página 12.
- **Origem:** comentário do orientador [01:38:24–01:38:38]: "ali onde você tem ali as contribuições esperadas parece as coisas que você já fez [...] uma avaliação pareada de 30 datasets binários e 40 multiclasse, isso você já não fez?".
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** o item 2 descrevia o que já foi feito; o item 3 falava em "efeito do número de classes", e a análise não achou efeito.
- **Texto ANTES:**

  ```latex
  \item uma avaliação pareada em \BinBases{} \datasets binários e \McBases{} multiclasse, com \NRep{} repetições, contra quantificadores clássicos e recentes, como o EMQ-BCTS, o KDEy-ML e o FM;
  \item evidências sobre quais metacaracterísticas e quais regressores determinam o desempenho, incluindo o papel da estimativa do EM e o efeito do número de classes.
  ```
- **Texto DEPOIS:**

  ```latex
  \item uma avaliação experimental do \NomeModelo{} frente a quantificadores clássicos e recentes, como o EMQ-BCTS, o KDEy-ML e o FM, em cenários binários e multiclasse, com protocolo pareado e testes estatísticos;
  \item evidências sobre quais metacaracterísticas e quais regressores determinam o desempenho, incluindo o papel da estimativa do EM e a relação com o número de classes.
  ```
- **O que foi alterado, passo a passo:**
  1. item 2: tirei os números e descrevi a avaliação como contribuição da dissertação;
  2. item 3: troquei "o efeito do número de classes" por "a relação com o número de classes".
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** neutro.
- **Confiança:** média: as contribuições são decisão sua (regra 5); a mudança é mínima, mas confirme.

### Mudança 46: Seção 6: texto e cronograma mais genéricos

- **Onde:** Seção 6, parágrafo e Tabela 2; páginas 12–13.
- **Origem:** comentário do orientador [01:40:43–01:41:03]: "eu acho que você pode deixar de maneira mais genérica, você pode, por exemplo, deixar um item [...] estudo dos próximos passos, ou das próximas linhas de estudo, não necessariamente especificar correção do SEN".
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** o cronograma detalhava atividades (correção do SEN, custo, sensibilidade) que podem mudar.
- **Texto ANTES:**

  ```latex
  A primeira atividade é confirmar os resultados com uma configuração do \NomeModelo{} fixada antes da análise.
  ```
- **Texto DEPOIS:**

  ```latex
  A primeira atividade é confirmar os resultados parciais, e a terceira reúne os próximos passos e as linhas de estudo descritos na Seção~\ref{sec:esperados}.
  ```
- **O que foi alterado, passo a passo:**
  1. reescrevi a frase do parágrafo;
  2. no cronograma.csv, "Confirmação com configuração fixada a priori" virou "Confirmação dos resultados parciais";
  3. juntei "Análise das condições de ganho e perda do modelo proposto" e "Análises complementares (correção do SEN, custo e sensibilidade)" em "Estudo dos próximos passos e linhas de estudo", com os meses das duas (nov/26 a fev/27).
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** reduz (~1 linha na tabela).
- **Confiança:** alta.

### Mudança 47: Apêndices: "batches de calibração" → "batches de treinamento" (7 ocorrências)

- **Onde:** Apêndice D: 1º parágrafo, 2º parágrafo, legenda da Figura 8, 3º parágrafo (2×), legendas das Figuras 9 e 11; páginas 21–25.
- **Origem:** item 6 (orientador, [00:37:56–00:38:06]): "a minha sugestão é só tirar a questão da palavra calibração pra esse momento".
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** termo a evitar.
- **Texto ANTES:**

  ```latex
  \batches de calibração (prevalência uniforme) e de teste
  ```
- **Texto DEPOIS:**

  ```latex
  \batches de treinamento (prevalência uniforme) e de teste
  ```
- **O que foi alterado, passo a passo:**
  1. troquei "\batches de calibração" por "\batches de treinamento" nas 7 ocorrências (o trecho acima é a primeira; as outras seguem o mesmo padrão);
  2. nas figuras (geradas): legenda "batches de treinamento (escores out-of-fold)" na Figura 8 e eixo "Desajuste treinamento/teste" na Figura 11.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** neutro.
- **Confiança:** alta.

### Mudança 48: Apêndice C: \NomeModelo-EMQ → \NomeModelo-EM1

- **Onde:** Apêndice C, 1º parágrafo e legenda da Figura 7; páginas 19–22.
- **Origem:** item 17 (orientador).
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** nome antigo.
- **Texto ANTES:**

  ```latex
  \caption{Razão entre o AE de cada configuração \NomeModelo-EMQ e o do EMQ em função
  ```
- **Texto DEPOIS:**

  ```latex
  \caption{Razão entre o AE de cada configuração \NomeModelo-EM1 e o do EMQ em função
  ```
- **O que foi alterado, passo a passo:**
  1. troquei o nome na legenda (acima) e no texto do 1º parágrafo do Apêndice C ("à razão entre o AE de cada configuração \NomeModelo-EM1 e o do EMQ").
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** neutro.
- **Confiança:** alta.

### Mudança 49: Apêndice D: cores da Figura 9 com os nomes novos

- **Onde:** Apêndice D, legenda da Figura 9; página 24.
- **Origem:** pedido seu (4MF) e item 17 (EM1).
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** nomes antigos.
- **Texto ANTES:**

  ```latex
  Cores: MOM (claro), EMQ (azul) e SEN (verde).
  ```
- **Texto DEPOIS:**

  ```latex
  Cores: 4MF (claro), EM1 (azul) e SEN (verde).
  ```
- **O que foi alterado, passo a passo:**
  1. troquei MOM por 4MF e EMQ por EM1 na legenda; os títulos dos painéis da Figura 10 (gerada) também mudaram.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** neutro.
- **Confiança:** alta.

### Mudança 50: Apêndice D: leitura da Figura 8 explicada

- **Onde:** Apêndice D, 2º parágrafo, e rótulos do eixo y da Figura 8; página 22.
- **Origem:** comentário do orientador [01:47:31–01:49:05]: "o que que é o eixo Y [...] quando você coloca aqui estimativa do MQ não é que é só estimativa do MQ, né [...] tá, vou demorar depois, meio confuso".
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** não estava dito que cada linha da figura é uma metacaracterística; o rótulo "(EMQ)" confundia com o quantificador EMQ.
- **Texto ANTES:**

  ```latex
  A Figura~\ref{fig:featprev} mostra quatro metacaracterísticas em função da prevalência real em três \datasets de dificuldade crescente.
  ```
- **Texto DEPOIS:**

  ```latex
  A Figura~\ref{fig:featprev} mostra quatro metacaracterísticas em função da prevalência real em três \datasets de dificuldade crescente: cada linha da figura é uma metacaracterística, com o conjunto a que pertence entre parênteses, e cada coluna é um \dataset.
  ```
- **O que foi alterado, passo a passo:**
  1. expliquei no texto como ler a figura (linhas = metacaracterísticas, colunas = datasets);
  2. no eixo y (gerado), o rótulo passou de "estimativa do EM (EMQ)" para "estimativa do EM (conjunto EM1)", e o mesmo nas outras linhas.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** aumenta (~1 linha).
- **Confiança:** alta.

### Mudança 51: Bibliografia: três referências novas

- **Onde:** referencias.bib (fim do arquivo).
- **Origem:** itens 4 (RQ) e 5 (stacking) do orientador e sua decisão de citar o artigo do IBERAMIA.
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** faltavam as referências citadas nas mudanças acima.
- **Texto ANTES:**

  ```latex
  (entradas inexistentes)
  ```
- **Texto DEPOIS:**

  ```latex
  moreo2023, wolpert1992 e riveros2026, todas marcadas "% VERIFICAR" (ver lista de referências novas).
  ```
- **O que foi alterado, passo a passo:**
  1. moreo2023: conferida no arXiv 2211.08063 (texto) e no registro da versão publicada (ACM TKDD 18(1), art. 4, DOI 10.1145/3606264);
  2. wolpert1992: DOI 10.1016/S0893-6080(05)80023-1 conferido;
  3. riveros2026: dados do PDF do artigo; sem DOI; nota [PREENCHER] para a situação da publicação.
- **Impacto em outras partes:** lista de referências do PDF.
- **Efeito no tamanho:** aumenta (~6 linhas na lista de referências).
- **Confiança:** média para riveros2026 (situação da publicação desconhecida); alta para as outras.

## (b) Português e clareza


### Mudança 52: "Outras limitações permanecem" → "Há limitações"

- **Onde:** Seção 4.5, 2º parágrafo; página 11.
- **Origem:** correção de clareza por iniciativa minha.
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** "Outras" pressupunha limitações citadas antes, e elas saíram da Discussão (foram para a Seção 5).
- **Texto ANTES:**

  ```latex
  Outras limitações permanecem.
  ```
- **Texto DEPOIS:**

  ```latex
  Há limitações.
  ```
- **O que foi alterado, passo a passo:**
  1. troquei a abertura do parágrafo.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** neutro.
- **Confiança:** alta.

### Mudança 53: Introdução, 4º parágrafo: enumeração com três itens

- **Onde:** Seção 1, 4º parágrafo; página 1.
- **Origem:** ajuste de coesão por iniciativa minha (consequência da mudança do RQ).
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** com o RQ, a enumeração passou a ter três itens e o "e" mudou de lugar.
- **Texto ANTES:**

  ```latex
  a QuaNet combina as predições do classificador às estimativas de métodos de contagem \cite{esuli2018}, e a HistNetQ
  ```
- **Texto DEPOIS:**

  ```latex
  a QuaNet combina as predições do classificador às estimativas de métodos de contagem \cite{esuli2018}, a HistNetQ
  ```
- **O que foi alterado, passo a passo:**
  1. tirei o "e" antes da HistNetQ, que passou a ser o segundo de três itens.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** neutro.
- **Confiança:** alta.

## (c) Diagramação e limite de páginas


### Mudança 54: Diagramas CD um pouco mais estreitos

- **Onde:** Seção 4.1, Figura 2; página 9.
- **Origem:** ajuste de diagramação (não de limite de páginas): com 10 métodos, a página com as Figuras 2 e 3 passava 10 pt da altura útil (aviso "Overfull \vbox" do LaTeX).
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** a página com as Figuras 2 e 3 estourava a altura útil.
- **Texto ANTES:**

  ```latex
  \includegraphics[width=0.95\textwidth]{figuras/cd_binario.pdf}
  ```
- **Texto DEPOIS:**

  ```latex
  \includegraphics[width=0.9\textwidth]{figuras/cd_multiclasse.pdf}
  ```
- **O que foi alterado, passo a passo:**
  1. reduzi a largura dos dois diagramas de 95% para 90% da largura do texto; margens, fonte e espaçamento não mudaram.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** reduz (~0,3 cm).
- **Confiança:** alta.

---

# Rodada de 12/11/2026: pedidos do aluno

Texto ANTES conferido na cópia salva no início desta rodada.

## (r) Fundamentação expandida e introdução reorganizada


### Mudança 55: Introdução: assertivas reunidas logo após a contextualização

- **Onde:** Seção 1, 3º parágrafo; página 1.
- **Origem:** pedido seu (12/11): "Contextualização -> Assertivas -> Lacuna -> Hipótese -> Objetivo esses itens precisam ter uma fluidez sequencial para que o leitor entenda claramente a motivação da sua proposta".
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** as constatações estavam espalhadas: parte no 3º parágrafo e parte no 5º, depois do meta-aprendizado.
- **Texto ANTES:**

  ```latex
  Nenhum desses métodos supera os demais em todos os \datasets. A comparação de \citeasnoun{schumacher2025}, com 24 métodos e mais de 40 \datasets, chegou a essa conclusão, e \citeasnoun{gonzalez2024} mostraram que métodos que funcionam bem sob mudança na probabilidade a priori podem falhar sob outros tipos de mudança de distribuição. Cada método depende de hipóteses próprias: o EM supõe probabilidades a posteriori calibradas \cite{alexandari2020}, e os métodos de correspondência usuais representam as distribuições por histogramas, o que limita o seu uso com muitas classes \cite{moreo2025}.

  [...]

  Esses trabalhos e os resultados empíricos da área permitem reunir algumas constatações: (i) o desempenho de um quantificador muda com o tamanho e a composição dos \batches de teste \cite{maletzke2020}; (ii) nenhum quantificador supera os demais em todos os \datasets e tipos de mudança de distribuição \cite{schumacher2025,gonzalez2024}; e (iii) o erro dos quantificadores depende da distribuição dos escores do classificador, como visto acima, e varia com a prevalência real do \batch (Figura~\ref{fig:prev}).
  ```
- **Texto DEPOIS:**

  ```latex
  O desempenho desses métodos, porém, depende de mais do que a prevalência a estimar, como mostram três constatações. (i) O desempenho de um quantificador muda com o tamanho e a composição dos \batches de teste \cite{maletzke2020}. (ii) Nenhum quantificador supera os demais em todos os \datasets: a comparação de \citeasnoun{schumacher2025}, com 24 métodos e mais de 40 \datasets, chegou a essa conclusão, e \citeasnoun{gonzalez2024} mostraram que métodos que funcionam bem sob mudança na probabilidade a priori podem falhar sob outros tipos de mudança de distribuição. (iii) O erro dos quantificadores depende da distribuição dos escores do classificador e das hipóteses de cada método sobre ela, como a de probabilidades a posteriori calibradas, no EM \cite{alexandari2020}, e a de distribuições representadas por histogramas, que limita o uso dos métodos de correspondência com muitas classes \cite{moreo2025}; além disso, varia com a prevalência real do \batch (Figura~\ref{fig:prev}). Em conjunto, essas constatações indicam que as características de cada \batch, e não só a sua prevalência, influenciam o resultado da quantificação.
  ```
- **O que foi alterado, passo a passo:**
  1. juntei o antigo 3º parágrafo (Schumacher, González, hipóteses do EM e dos histogramas) às constatações (i)–(iii), que antes vinham depois do meta-aprendizado;
  2. abri o parágrafo com uma frase de ligação com o parágrafo anterior ("O desempenho desses métodos, porém, depende de mais do que a prevalência a estimar");
  3. cada constatação virou uma frase própria, com o detalhe que antes estava no 3º parágrafo; o conteúdo aprovado não mudou.
- **Impacto em outras partes:** o parágrafo de meta-aprendizado passa a vir depois das assertivas (mudança seguinte).
- **Efeito no tamanho:** neutro.
- **Confiança:** alta.

### Mudança 56: Introdução: meta-aprendizado como caminho e lacuna explícita

- **Onde:** Seção 1, 4º parágrafo; páginas 1–2.
- **Origem:** pedido seu (12/11): "Contextualização -> Assertivas -> Lacuna -> Hipótese -> Objetivo esses itens precisam ter uma fluidez sequencial para que o leitor entenda claramente a motivação da sua proposta".
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** faltava dizer o que os trabalhos existentes não fazem; o parágrafo vinha antes das assertivas.
- **Texto ANTES:**

  ```latex
  O meta-aprendizado oferece outra forma de lidar com essa variação.
  ```
- **Texto DEPOIS:**

  ```latex
  O meta-aprendizado oferece um caminho para explorar essas características: nele, cada tarefa é descrita por metacaracterísticas, medidas extraídas dos dados, e um modelo aprende a relação entre essas medidas e o comportamento dos algoritmos \cite{brazdil2022,rivolli2022}. No grupo de pesquisa em que este trabalho se insere, o meta-aprendizado foi usado para recomendar quantificadores: \citeasnoun{gomes2024} recomendaram o quantificador mais adequado a cada \dataset, e o MLQ (\textit{Meta-Learning Quantification}) recomenda um quantificador para cada \batch a partir de metacaracterísticas extraídas dos atributos do próprio \batch \cite{maletzke2020}. Outros métodos aprendem diretamente com \batches de prevalência conhecida: a QuaNet combina as predições do classificador às estimativas de métodos de contagem \cite{esuli2018}, a HistNetQ trata o \batch como um conjunto, com camadas invariantes à permutação \cite{perezmon2024}, e o RQ ajusta um regressor que leva as prevalências estimadas por um quantificador às prevalências reais \cite{moreo2023}. Nenhum desses trabalhos, porém, estima a prevalência diretamente a partir de metacaracterísticas explícitas da distribuição dos escores de cada \batch: os dois primeiros escolhem entre quantificadores existentes, as redes neurais aprendem representações do \batch que não são explícitas, e o RQ parte apenas das prevalências já estimadas.
  ```
- **O que foi alterado, passo a passo:**
  1. movi o parágrafo para depois das assertivas e troquei a abertura por "O meta-aprendizado oferece um caminho para explorar essas características";
  2. deixei claro que, no grupo, o meta-aprendizado foi usado para recomendar quantificadores (Gomes et al.; MLQ);
  3. acrescentei a lacuna no fim: nenhum dos trabalhos citados estima a prevalência diretamente a partir de metacaracterísticas explícitas da distribuição dos escores de cada batch (os dois primeiros escolhem quantificadores, as redes aprendem representações não explícitas, e o RQ parte só das prevalências estimadas).
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** aumenta (~3 linhas).
- **Confiança:** alta.

### Mudança 57: Introdução: hipótese e objetivo ligados à lacuna

- **Onde:** Seção 1, 5º parágrafo, e Seção 1.1, 1º parágrafo; página 2.
- **Origem:** pedido seu (12/11): "Contextualização -> Assertivas -> Lacuna -> Hipótese -> Objetivo esses itens precisam ter uma fluidez sequencial para que o leitor entenda claramente a motivação da sua proposta".
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** a hipótese e o objetivo não se ligavam ao parágrafo anterior.
- **Texto ANTES:**

  ```latex
  A hipótese deste trabalho é que a distribuição dos escores  /  O objetivo geral é propor e avaliar o \NomeModelo{}
  ```
- **Texto DEPOIS:**

  ```latex
  Diante dessa lacuna, a hipótese deste trabalho é que a distribuição dos escores  /  Para testar essa hipótese, o objetivo geral é propor e avaliar o \NomeModelo{}
  ```
- **O que foi alterado, passo a passo:**
  1. acrescentei "Diante dessa lacuna," no início da hipótese;
  2. acrescentei "Para testar essa hipótese," no início do objetivo geral; o texto aprovado não mudou.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** neutro.
- **Confiança:** alta.

### Mudança 58: Fundamentação 2.1: tipos de mudança de distribuição

- **Onde:** Seção 2.1, novo título e 2º e 3º parágrafos; página 2.
- **Origem:** pedido seu (12/11): "Seria importante incluir mais sobre a fundamentação de quantificação, expandir a taxonomia dos quantificadores, abordar os tipos de shift, protocolos de avaliação (APP e UPP) e principais métricas de avaliação. Também daria para abordar mais sobre os conceitos de meta-aprendizado e stacking".
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** a seção só definia a mudança na probabilidade a priori.
- **Texto ANTES:**

  ```latex
  \subsection{Quantificação sob mudança na probabilidade a priori}
  [...]
  Há mudança na probabilidade a priori quando a distribuição das classes difere entre treinamento e teste e a distribuição dos atributos condicionada à classe se mantém \cite{morenotorres2012}:
  ```
- **Texto DEPOIS:**

  ```latex
  \subsection{Quantificação e mudança de distribuição}
  [...]
  A quantificação interessa quando há mudança de distribuição (\textit{dataset shift}), isto é, quando a distribuição conjunta $P(\mathbf{x},y)$ difere entre treinamento e teste. O tipo de mudança depende de quais fatores dessa distribuição se alteram \cite{morenotorres2012,gonzalez2024}. Na mudança na probabilidade a priori, muda a distribuição das classes e se mantém a dos atributos condicionada à classe:
  [Equação 2, sem mudança]
  Na mudança de covariáveis (\textit{covariate shift}), muda a distribuição dos atributos e se mantém $P(y\mid\mathbf{x})$; na mudança de conceito (\textit{concept shift}), muda a relação entre atributos e classes. Este trabalho considera a mudança na probabilidade a priori, que é a hipótese dos métodos descritos na Seção~\ref{sec:quantificadores}; métodos que funcionam bem sob ela podem falhar sob as outras \cite{gonzalez2024}.
  ```
- **O que foi alterado, passo a passo:**
  1. renomeei a subseção e acrescentei o rótulo sec:quantificacao;
  2. defini dataset shift e os três tipos (probabilidade a priori, covariáveis, conceito), com Moreno-Torres et al. (2012) e González et al. (2024); conferi no artigo de González et al. as definições dos três tipos;
  3. situei o trabalho na mudança na probabilidade a priori.
- **Impacto em outras partes:** a introdução passa a remeter à 2.1 para a definição.
- **Efeito no tamanho:** aumenta (~4 linhas).
- **Confiança:** alta.

### Mudança 59: Fundamentação 2.1: protocolos de avaliação (APP e UPP)

- **Onde:** Seção 2.1, novo parágrafo; página 3.
- **Origem:** pedido seu (12/11): "Seria importante incluir mais sobre a fundamentação de quantificação, expandir a taxonomia dos quantificadores, abordar os tipos de shift, protocolos de avaliação (APP e UPP) e principais métricas de avaliação. Também daria para abordar mais sobre os conceitos de meta-aprendizado e stacking".
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** os protocolos só apareciam no método, sem explicação.
- **Texto ANTES:**

  ```latex
  (não havia este parágrafo)
  ```
- **Texto DEPOIS:**

  ```latex
  Para avaliar um quantificador, é preciso testá-lo em muitos \batches com prevalências diferentes. No protocolo de prevalência artificial (APP, \textit{artificial prevalence protocol}), que está na base da maioria das avaliações empíricas da área, os \batches são extraídos do conjunto de teste com a prevalência da classe positiva fixada em cada ponto de uma grade, como $0;\,0{,}05;\,\dots;\,1$ \cite{gonzalez2024}. Proposto para o caso binário, o APP foi estendido ao multiclasse com o sorteio dos vetores de prevalência \cite{gonzalez2024}, já que uma grade regular no simplex tem um número de pontos que cresce rapidamente com o número de classes. O protocolo de prevalência uniforme (UPP, \textit{uniform prevalence protocol}) sorteia esses vetores uniformemente no simplex \cite{mlquantify}.
  ```
- **O que foi alterado, passo a passo:**
  1. expliquei o APP (grade de prevalências, batches extraídos do teste) e que ele está na base da maioria das avaliações, conferido no texto de González et al. (2024);
  2. expliquei a extensão ao multiclasse por sorteio dos vetores de prevalência (mesma fonte) e o porquê (grade no simplex cresce rapidamente com o número de classes);
  3. o UPP é citado pela documentação da mlquantify, como já era no método: não confirmei que o livro de Esuli et al. defina o UPP.
- **Impacto em outras partes:** Seção 3.2 passa a remeter à 2.1 (mudança adiante).
- **Efeito no tamanho:** aumenta (~5 linhas).
- **Confiança:** alta.

### Mudança 60: Fundamentação 2.1: medidas de erro com fórmulas

- **Onde:** Seção 2.1, último parágrafo e Equação 3; página 3.
- **Origem:** pedido seu (12/11): "Seria importante incluir mais sobre a fundamentação de quantificação, expandir a taxonomia dos quantificadores, abordar os tipos de shift, protocolos de avaliação (APP e UPP) e principais métricas de avaliação. Também daria para abordar mais sobre os conceitos de meta-aprendizado e stacking".
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** as medidas eram só nomeadas.
- **Texto ANTES:**

  ```latex
  Há diversas medidas para o erro de uma estimativa de prevalência, como o erro absoluto (AE, do inglês \textit{absolute error}), o erro absoluto relativo, o erro quadrático e a divergência de Kullback-Leibler. Na análise axiomática de \citeasnoun{sebastiani2020}, o AE e o erro absoluto relativo se destacam como as medidas mais adequadas, e o AE aparece como a mais usada na literatura; este trabalho adota o AE:
  ```
- **Texto DEPOIS:**

  ```latex
  O erro de cada estimativa pode ser medido de várias formas, como o erro absoluto (AE, do inglês \textit{absolute error}), o erro absoluto relativo (RAE, \textit{relative absolute error}), o erro quadrático e a divergência de Kullback-Leibler (KLD), em que $\mathbf{p}$ é a prevalência real e $\hat{\mathbf{p}}$ a estimada:
  \begin{equation}
  \mathrm{AE} = \frac{1}{c}\sum_{j=1}^{c}\big|\hat{p}_j - p_j\big|, \qquad
  \mathrm{RAE} = \frac{1}{c}\sum_{j=1}^{c}\frac{\big|\hat{p}_j - p_j\big|}{p_j}, \qquad
  \mathrm{KLD} = \sum_{j=1}^{c} p_j \log\frac{p_j}{\hat{p}_j}.
  \label{eq:ae}
  \end{equation}
  O RAE dá mais peso aos erros nas classes raras e não é definido quando alguma prevalência real é nula; a KLD não é definida quando uma prevalência estimada é nula e a real não. Na análise axiomática de \citeasnoun{sebastiani2020}, o AE e o RAE se destacam como as medidas mais adequadas, e o AE aparece como a mais usada na literatura. Este trabalho adota o AE, que também é definido nos \batches com prevalência 0 ou 1 do APP.
  O RAE dá mais peso aos erros nas classes raras e não é definido quando alguma prevalência real é nula; a KLD não é definida quando uma prevalência estimada é nula e a real não. Na análise axiomática de \citeasnoun{sebastiani2020}, o AE e o RAE se destacam como as medidas mais adequadas, e o AE aparece como a mais usada na literatura. Este trabalho adota o AE, que também é definido nos \batches com prevalência 0 ou 1 do APP.
  ```
- **O que foi alterado, passo a passo:**
  1. acrescentei as fórmulas do RAE e da KLD na Equação 3, ao lado do AE;
  2. expliquei o que cada uma pondera e quando não são definidas (fato matemático, sem citação);
  3. mantive a conclusão de Sebastiani (2020) e acrescentei por que o AE serve ao APP (definido com prevalências 0 e 1).
- **Impacto em outras partes:** a Equação 3 continua sendo a do AE citada nos métodos.
- **Efeito no tamanho:** aumenta (~4 linhas).
- **Confiança:** alta.

### Mudança 61: Fundamentação 2.2: taxonomia expandida

- **Onde:** Seção 2.2, título e 1º parágrafo; página 3.
- **Origem:** pedido seu (12/11): "Seria importante incluir mais sobre a fundamentação de quantificação, expandir a taxonomia dos quantificadores, abordar os tipos de shift, protocolos de avaliação (APP e UPP) e principais métricas de avaliação. Também daria para abordar mais sobre os conceitos de meta-aprendizado e stacking".
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** a taxonomia tinha só a divisão agregativos × não agregativos.
- **Texto ANTES:**

  ```latex
  \subsection{Quantificadores de referência}
  Os quantificadores costumam ser divididos em agregativos, que estimam a prevalência a partir das predições de um classificador para cada exemplo, e não agregativos, que estimam a distribuição das classes no \batch sem classificar os exemplos individualmente \cite{esuli2023}. A maioria é agregativa, como todos os métodos usados neste trabalho, e parte de um classificador $h$
  ```
- **Texto DEPOIS:**

  ```latex
  \subsection{Taxonomia e quantificadores de referência}
  Os quantificadores costumam ser divididos em agregativos, que estimam a prevalência a partir das predições de um classificador para cada exemplo, e não agregativos, que estimam a distribuição das classes no \batch sem classificar os exemplos individualmente, como o HDx, que compara diretamente as distribuições dos atributos \cite{esuli2023,gonzalezcastro2013}. Entre os agregativos, há os que corrigem a contagem do classificador, os que estimam a prevalência por máxima verossimilhança, os que ajustam uma mistura das distribuições de escores das classes, chamados de métodos de correspondência de distribuições, e os que treinam modelos próprios para quantificar, como a QuaNet \cite{esuli2023}. Todos os métodos usados neste trabalho são agregativos e partem de um classificador $h$
  ```
- **O que foi alterado, passo a passo:**
  1. renomeei a subseção e acrescentei o rótulo sec:quantificadores;
  2. dei o HDx (González-Castro et al., 2013) como exemplo de não agregativo;
  3. dividi os agregativos em quatro famílias (correção da contagem, máxima verossimilhança, correspondência de distribuições, modelos próprios), com Esuli et al. (2023);
  4. acrescentei "Entre os de contagem" e "Entre os de máxima verossimilhança" antes da descrição dos métodos, para ligar a descrição à taxonomia.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** aumenta (~3 linhas).
- **Confiança:** média: confira se as quatro famílias correspondem à organização do livro de Esuli et al. (2023).

### Mudança 62: Fundamentação 2.3 (nova): meta-aprendizado e stacking

- **Onde:** Seção 2.3, dois parágrafos novos; páginas 3–4.
- **Origem:** pedido seu (12/11): "Seria importante incluir mais sobre a fundamentação de quantificação, expandir a taxonomia dos quantificadores, abordar os tipos de shift, protocolos de avaliação (APP e UPP) e principais métricas de avaliação. Também daria para abordar mais sobre os conceitos de meta-aprendizado e stacking".
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** os conceitos eram resumidos em uma frase cada, dentro dos trabalhos relacionados.
- **Texto ANTES:**

  ```latex
  No meta-aprendizado, cada metaexemplo descreve uma tarefa de aprendizado por meio de metacaracterísticas, como medidas estatísticas, de teoria da informação ou de complexidade dos dados, e associa a elas um meta-alvo, por exemplo o algoritmo de melhor desempenho na tarefa; um metamodelo treinado com esses metaexemplos recomenda algoritmos para tarefas novas \cite{brazdil2022,rivolli2022}.
  No \textit{stacking}, as predições de um ou mais modelos base são a entrada de um segundo modelo, treinado para prever a mesma variável \cite{wolpert1992}.
  ```
- **Texto DEPOIS:**

  ```latex
  No meta-aprendizado, o aprendizado ocorre em dois níveis: no nível base, algoritmos são aplicados a tarefas; no metanível, um metamodelo aprende com a experiência acumulada nessas aplicações \cite{brazdil2022}. Cada metaexemplo descreve uma tarefa por meio de metacaracterísticas, que podem ser simples, como o número de exemplos e de atributos, estatísticas, como médias, assimetria e curtose dos atributos, de teoria da informação, baseadas em modelos ou de \textit{landmarking}, isto é, o desempenho de algoritmos simples na tarefa \cite{rivolli2022}. A cada metaexemplo associa-se um meta-alvo, como o algoritmo de melhor desempenho, o desempenho de cada algoritmo ou uma ordenação deles, e o metamodelo treinado com esses metaexemplos recomenda algoritmos para tarefas novas \cite{brazdil2022}.

  No \textit{stacking}, as predições de um ou mais modelos de nível 0 são a entrada de um modelo de nível 1, treinado para prever a mesma variável \cite{wolpert1992}. Para que o modelo de nível 1 aprenda como os de nível 0 se comportam em dados novos, as predições usadas no seu treinamento vêm de exemplos que não participaram do treinamento dos modelos de nível 0, por exemplo por validação cruzada \cite{wolpert1992}. As duas ideias se cruzam: as predições de um modelo base podem ser tratadas como metacaracterísticas, e o meta-alvo pode ser a própria variável que o modelo base prevê.
  ```
- **O que foi alterado, passo a passo:**
  1. criei a subseção "Meta-aprendizado e stacking" (rótulo sec:meta);
  2. meta-aprendizado: níveis base e meta, tipos de metacaracterísticas (simples, estatísticas, teoria da informação, baseadas em modelos, landmarking; Rivolli et al., 2022), tipos de meta-alvo e recomendação (Brazdil et al., 2022);
  3. stacking: modelos de nível 0 e 1 e o uso de predições de exemplos não vistos (validação cruzada), como em Wolpert (1992);
  4. fechei com a interseção entre as duas ideias, que o orientador apontou na reunião.
- **Impacto em outras partes:** Seção 3.1 passa a remeter a esta subseção.
- **Efeito no tamanho:** aumenta (~10 linhas).
- **Confiança:** média: confira a lista de tipos de metacaracterísticas com Rivolli et al. (2022).

### Mudança 63: Fundamentação 2.4: trabalhos relacionados sem os conceitos

- **Onde:** Seção 2.4, parágrafo único; página 4.
- **Origem:** pedido seu (12/11): "Seria importante incluir mais sobre a fundamentação de quantificação, expandir a taxonomia dos quantificadores, abordar os tipos de shift, protocolos de avaliação (APP e UPP) e principais métricas de avaliação. Também daria para abordar mais sobre os conceitos de meta-aprendizado e stacking". (consequência da 2.3 nova)
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** os conceitos passaram para a 2.3.
- **Texto ANTES:**

  ```latex
  Na quantificação, \citeasnoun{gomes2024} seguiram esse esquema clássico, com \datasets como metaexemplos e o quantificador recomendado como meta-alvo.
  O RQ \cite{moreo2023} aplica essa ideia a \batches:
  ```
- **Texto DEPOIS:**

  ```latex
  Na quantificação, \citeasnoun{gomes2024} seguiram o esquema clássico do meta-aprendizado, com \datasets como metaexemplos e o quantificador recomendado como meta-alvo.
  Por fim, o RQ \cite{moreo2023} aplica o \textit{stacking} a \batches:
  ```
- **O que foi alterado, passo a passo:**
  1. tirei as definições, que foram para a 2.3;
  2. juntei os três parágrafos em um.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** reduz (~3 linhas).
- **Confiança:** alta.

### Mudança 64: Métodos: remissões à fundamentação nova

- **Onde:** Seção 3.1, 1º parágrafo, e Seção 3.2, 3º parágrafo; páginas 4–6.
- **Origem:** pedido seu (12/11): "Seria importante incluir mais sobre a fundamentação de quantificação, expandir a taxonomia dos quantificadores, abordar os tipos de shift, protocolos de avaliação (APP e UPP) e principais métricas de avaliação. Também daria para abordar mais sobre os conceitos de meta-aprendizado e stacking". (consequência)
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** APP e UPP eram definidos no método; o MRQ remetia só aos trabalhos relacionados.
- **Texto ANTES:**

  ```latex
  O \NomeModelo{} combina as duas linhas da Seção~\ref{sec:relacionados}: como o MLQ e o SMQ,
  No binário, segue-se o protocolo de prevalência artificial (APP, \textit{artificial prevalence protocol}) \cite{esuli2023}:
  No multiclasse, os \NLotesTesteMc{} \batches têm vetores de prevalência sorteados uniformemente no simplex (UPP, \textit{uniform prevalence protocol}), como implementado na biblioteca mlquantify \cite{mlquantify}.
  ```
- **Texto DEPOIS:**

  ```latex
  O \NomeModelo{} combina as duas ideias da Seção~\ref{sec:meta}: como o MLQ e o SMQ (Seção~\ref{sec:relacionados}),
  No binário, segue-se o APP (Seção~\ref{sec:quantificacao}):
  No multiclasse, os \NLotesTesteMc{} \batches seguem o UPP, na implementação da biblioteca mlquantify \cite{mlquantify}.
  ```
- **O que foi alterado, passo a passo:**
  1. a 3.1 passa a remeter à 2.3 (conceitos) e à 2.4 (MLQ e SMQ);
  2. a 3.2 passa a remeter à 2.1 para APP e UPP, sem repetir as definições.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** reduz (~1 linha).
- **Confiança:** alta.

## (s) Ajustes ao limite de páginas


### Mudança 65: Introdução: definição da mudança na probabilidade a priori remetida à 2.1

- **Onde:** Seção 1, 2º parágrafo; página 1.
- **Origem:** ajuste ao limite de páginas: com a fundamentação expandida, as referências passaram 14 linhas para a página 17 do PDF (16 páginas sem a capa).
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** a definição repetia a da Seção 2.1.
- **Texto ANTES:**

  ```latex
  Essa situação é a mudança na probabilidade a priori (\textit{prior probability shift}): a distribuição das classes muda e a distribuição dos atributos condicionada à classe permanece a mesma \cite{morenotorres2012}.
  ```
- **Texto DEPOIS:**

  ```latex
  Essa situação é a mudança na probabilidade a priori (\textit{prior probability shift}), definida na Seção~\ref{sec:quantificacao}.
  ```
- **O que foi alterado, passo a passo:**
  1. troquei a definição pela remissão à Seção 2.1, onde ela está com a Equação 2.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** reduz (~1 linha).
- **Confiança:** alta.

### Mudança 66: 2.2: detalhe sobre o artigo do DyS removido

- **Onde:** Seção 2.2, 2º parágrafo; página 3.
- **Origem:** ajuste ao limite de páginas: com a fundamentação expandida, as referências passaram 14 linhas para a página 17 do PDF (16 páginas sem a capa).
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** detalhe secundário.
- **Texto ANTES:**

  ```latex
  o DyS (\textit{Distribution y-Similarity}) generaliza essa família, e o trabalho que o propôs comparou dissimilaridades e números de intervalos \cite{maletzke2019};
  ```
- **Texto DEPOIS:**

  ```latex
  o DyS (\textit{Distribution y-Similarity}) generaliza essa família \cite{maletzke2019};
  ```
- **O que foi alterado, passo a passo:**
  1. removi a comparação de dissimilaridades e intervalos feita no artigo do DyS.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** reduz (~1 linha).
- **Confiança:** alta.

### Mudança 67: 2.4: detalhe sobre dependências entre classes no RQ removido

- **Onde:** Seção 2.4; página 4.
- **Origem:** ajuste ao limite de páginas: com a fundamentação expandida, as referências passaram 14 linhas para a página 17 do PDF (16 páginas sem a capa).
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** detalhe secundário para este trabalho.
- **Texto ANTES:**

  ```latex
  um regressor multissaída aprende a levar as prevalências estimadas às prevalências reais, o que permite captar dependências entre as classes no cenário multirrótulo.
  ```
- **Texto DEPOIS:**

  ```latex
  um regressor multissaída aprende a levar as prevalências estimadas às prevalências reais.
  ```
- **O que foi alterado, passo a passo:**
  1. removi a observação sobre o cenário multirrótulo.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** reduz (~1 linha).
- **Confiança:** alta.

### Mudança 68: Figura 4 mais baixa

- **Onde:** Seção 4.1, Figura 4; página 10.
- **Origem:** ajuste ao limite de páginas: com a fundamentação expandida, as referências passaram 14 linhas para a página 17 do PDF (16 páginas sem a capa). O orientador disse que dava para reduzir esta figura se faltasse espaço ([01:26:33–01:26:47]).
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** figura alta para o conteúdo.
- **Texto ANTES:**

  ```latex
  altura de 3,1 polegadas (scripts/analise.py, figura_prevalencia)
  ```
- **Texto DEPOIS:**

  ```latex
  altura de 2,6 polegadas; largura, cores e marcadores iguais
  ```
- **O que foi alterado, passo a passo:**
  1. reduzi a altura em 0,5 polegada; conferi que as quatro curvas continuam distinguíveis.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** reduz (~2 linhas).
- **Confiança:** alta.

### Mudança 69: Discussão: limitação do protocolo remetida à 2.1

- **Onde:** Seção 4.5, 2º parágrafo; página 11.
- **Origem:** ajuste ao limite de páginas: com a fundamentação expandida, as referências passaram 14 linhas para a página 17 do PDF (16 páginas sem a capa).
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** a frase repetia a Seção 2.1.
- **Texto ANTES:**

  ```latex
  Há limitações. O protocolo cobre apenas a mudança na probabilidade a priori, e métodos que funcionam bem nesse caso podem falhar em outros \cite{gonzalez2024}.
  ```
- **Texto DEPOIS:**

  ```latex
  Há limitações. O protocolo cobre apenas a mudança na probabilidade a priori (Seção~\ref{sec:quantificacao}).
  ```
- **O que foi alterado, passo a passo:**
  1. troquei a segunda metade da frase pela remissão à Seção 2.1.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** reduz (~1 linha).
- **Confiança:** alta.

### Mudança 70: Seção 5: frase sobre reprodutibilidade removida

- **Onde:** Seção 5, fim; página 12.
- **Origem:** ajuste ao limite de páginas: com a fundamentação expandida, as referências passaram 14 linhas para a página 17 do PDF (16 páginas sem a capa). O orientador já tinha pedido para tirar a frase equivalente do método ([01:23:06]).
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** frase parecida com a que saiu do método.
- **Texto ANTES:**

  ```latex
  O código e os resultados ficam reprodutíveis, com tabelas e figuras geradas dos arquivos de resultados, e está prevista a submissão de ao menos um artigo.
  ```
- **Texto DEPOIS:**

  ```latex
  Está prevista a submissão de ao menos um artigo.
  ```
- **O que foi alterado, passo a passo:**
  1. removi a parte sobre reprodutibilidade e mantive a previsão de artigo.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** reduz (~1 linha).
- **Confiança:** alta.

---

# Rodada de 12/11/2026 (2): capa, contagem de páginas e Figura 4

Texto ANTES conferido no commit 161a408.

## (u) Capa


### Mudança 71: Capa: nome do aluno e título escolhido

- **Onde:** Capa (dados_capa.tex).
- **Origem:** pedido seu (12/11): "Meu nome pode deixar Julio Cesar Riveros Cardus e vamos usar Aprendendo a quantificar a partir de metacaracterísticas da distribuição de escores como título".
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** o nome era um marcador e o título era o provisório.
- **Texto ANTES:**

  ```latex
  \newcommand{\Aluno}{[NOME COMPLETO DO ALUNO]}
  \newcommand{\TituloTrabalho}{\NomeModelo: quantificação por regressão sobre metacaracterísticas da distribuição de escores}
  ```
- **Texto DEPOIS:**

  ```latex
  \newcommand{\Aluno}{Julio Cesar Riveros Cardus}
  \newcommand{\TituloTrabalho}{Aprendendo a quantificar a partir de metacaracterísticas da distribuição de escores}
  ```
- **O que foi alterado, passo a passo:**
  1. troquei o marcador pelo seu nome;
  2. troquei o título; a capa o imprime em maiúsculas.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** neutro.
- **Confiança:** alta.

## (v) Figura 4 e ajustes ao limite de páginas


### Mudança 72: Figura 4 visivelmente menor

- **Onde:** Seção 4.1, Figura 4; página 10.
- **Origem:** observação sua (12/11): "a figura 4 não parece ter diminuído de tamanho"; ajuste ao limite de páginas (12/11): o seu Overleaf mostrava 16 páginas. Achei a causa da diferença: o TeX local (TeX Live 2023) não tinha a hifenização do português e o Overleaf usa TeX Live 2026; com a última página praticamente cheia, qualquer diferença empurrava referências para a página 16. Montei um formato local com a hifenização do português e abri uma folga de cerca de 14 linhas na última página.
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** a redução anterior (8,4 → 7,0 cm de altura) quase não aparecia.
- **Texto ANTES:**

  ```latex
  \includegraphics[width=\textwidth]{figuras/ae_prevalencia_binario.pdf}  (figura gerada com 6,3 × 2,6 polegadas)
  ```
- **Texto DEPOIS:**

  ```latex
  \includegraphics[width=0.92\textwidth]{figuras/ae_prevalencia_binario.pdf}  (figura gerada com 6,3 × 2,25 polegadas)
  ```
- **O que foi alterado, passo a passo:**
  1. reduzi a altura da figura gerada de 2,6 para 2,25 polegadas e a largura no texto para 92%: a altura no PDF caiu para cerca de 5,6 cm (era 8,4 cm no original);
  2. conferi que as quatro curvas continuam distinguíveis.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** reduz (~3 linhas).
- **Confiança:** alta.

### Mudança 73: Figuras 1, 2, 3 e 5 um pouco menores

- **Onde:** Figuras 1 (p. 5), 2 e 3 (p. 9) e 5 (p. 11).
- **Origem:** ajuste ao limite de páginas (12/11): o seu Overleaf mostrava 16 páginas. Achei a causa da diferença: o TeX local (TeX Live 2023) não tinha a hifenização do português e o Overleaf usa TeX Live 2026; com a última página praticamente cheia, qualquer diferença empurrava referências para a página 16. Montei um formato local com a hifenização do português e abri uma folga de cerca de 14 linhas na última página.
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** figuras mais altas que o necessário.
- **Texto ANTES:**

  ```latex
  \includegraphics[width=\textwidth]{figuras/fluxo_modelo.pdf}
  \includegraphics[width=0.9\textwidth]{figuras/cd_binario.pdf}
  boxplots gerados com 6,3 × 3,15 (Fig. 3) e 6,3 × 2,85 polegadas (Fig. 5)
  ```
- **Texto DEPOIS:**

  ```latex
  \includegraphics[width=0.9\textwidth]{figuras/fluxo_modelo.pdf}
  \includegraphics[width=0.85\textwidth]{figuras/cd_binario.pdf}
  boxplots gerados com 6,3 × 2,9 (Fig. 3) e 6,3 × 2,6 polegadas (Fig. 5)
  ```
- **O que foi alterado, passo a passo:**
  1. Figura 1 a 90% da largura;
  2. diagramas CD a 85% (os dois painéis);
  3. boxplots 0,25 polegada mais baixos (scripts/figuras_extra.py).
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** reduz (~3 linhas).
- **Confiança:** alta.

### Mudança 74: Introdução: recalibração no EM retirada do 2º parágrafo

- **Onde:** Seção 1, 2º parágrafo; página 1.
- **Origem:** ajuste ao limite de páginas (12/11): o seu Overleaf mostrava 16 páginas. Achei a causa da diferença: o TeX local (TeX Live 2023) não tinha a hifenização do português e o Overleaf usa TeX Live 2026; com a última página praticamente cheia, qualquer diferença empurrava referências para a página 16. Montei um formato local com a hifenização do português e abri uma folga de cerca de 14 linhas na última página.
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** o detalhe está na Seção 2.2 (EMQ-BCTS).
- **Texto ANTES:**

  ```latex
  Outros estimam a prevalência por máxima verossimilhança com o algoritmo EM (\textit{Expectation-Maximization}) \cite{saerens2002}, às vezes depois de recalibrar as probabilidades \cite{alexandari2020}.
  ```
- **Texto DEPOIS:**

  ```latex
  Outros estimam a prevalência por máxima verossimilhança com o algoritmo EM (\textit{Expectation-Maximization}) \cite{saerens2002}.
  ```
- **O que foi alterado, passo a passo:**
  1. removi a oração sobre a recalibração; alexandari2020 continua citado na constatação (iii) e na Seção 2.2.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** neutro.
- **Confiança:** alta.

### Mudança 75: 2.1: extensão multiclasse do APP em uma frase

- **Onde:** Seção 2.1, 4º parágrafo; página 3.
- **Origem:** ajuste ao limite de páginas (12/11): o seu Overleaf mostrava 16 páginas. Achei a causa da diferença: o TeX local (TeX Live 2023) não tinha a hifenização do português e o Overleaf usa TeX Live 2026; com a última página praticamente cheia, qualquer diferença empurrava referências para a página 16. Montei um formato local com a hifenização do português e abri uma folga de cerca de 14 linhas na última página.
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** duas frases para uma ideia.
- **Texto ANTES:**

  ```latex
  Proposto para o caso binário, o APP foi estendido ao multiclasse com o sorteio dos vetores de prevalência \cite{gonzalez2024}, já que uma grade regular no simplex tem um número de pontos que cresce rapidamente com o número de classes. O protocolo de prevalência uniforme (UPP, \textit{uniform prevalence protocol}) sorteia esses vetores uniformemente no simplex \cite{mlquantify}.
  ```
- **Texto DEPOIS:**

  ```latex
  No multiclasse, em que uma grade regular no simplex teria pontos demais, o APP foi estendido com o sorteio dos vetores de prevalência \cite{gonzalez2024}; o protocolo de prevalência uniforme (UPP, \textit{uniform prevalence protocol}) os sorteia uniformemente no simplex \cite{mlquantify}.
  ```
- **O que foi alterado, passo a passo:**
  1. juntei as duas frases, com o mesmo conteúdo.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** reduz (~1 linha).
- **Confiança:** alta.

### Mudança 76: 3.2: número de partições da validação cruzada simplificado

- **Onde:** Seção 3.2, 2º parágrafo; página 6.
- **Origem:** ajuste ao limite de páginas (12/11): o seu Overleaf mostrava 16 páginas. Achei a causa da diferença: o TeX local (TeX Live 2023) não tinha a hifenização do português e o Overleaf usa TeX Live 2026; com a última página praticamente cheia, qualquer diferença empurrava referências para a página 16. Montei um formato local com a hifenização do português e abri uma folga de cerca de 14 linhas na última página.
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** detalhe de implementação.
- **Texto ANTES:**

  ```latex
  Os escores \textit{out-of-fold} usam $k=\min(\KFolds, m_{\min})$ partições no binário, em que $m_{\min}$ é o número de exemplos da classe minoritária, e $k=\KFolds$ no multiclasse.
  ```
- **Texto DEPOIS:**

  ```latex
  Os escores \textit{out-of-fold} usam validação cruzada com até \KFolds{} partições.
  ```
- **O que foi alterado, passo a passo:**
  1. troquei a regra exata pelo limite (até 5 partições); a regra continua no código.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** reduz (~1 linha).
- **Confiança:** alta.

### Mudança 77: 4.1: explicação da Figura 3 mais curta

- **Onde:** Seção 4.1, parágrafo da Figura 3 (gerado); página 9.
- **Origem:** ajuste ao limite de páginas (12/11): o seu Overleaf mostrava 16 páginas. Achei a causa da diferença: o TeX local (TeX Live 2023) não tinha a hifenização do português e o Overleaf usa TeX Live 2026; com a última página praticamente cheia, qualquer diferença empurrava referências para a página 16. Montei um formato local com a hifenização do português e abri uma folga de cerca de 14 linhas na última página.
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** frase longa.
- **Texto ANTES:**

  ```latex
  O EMQ foi o primeiro colocado em 9 \datasets{}, e o MRQ-EM1 (GBR), em 4; em compensação, a pior posição do MRQ-EM1 (GBR) foi a quinta, e o EMQ ficou entre as quatro últimas em 4. Por isso, o EMQ tem a menor mediana de rank, e o MRQ-EM1 (GBR), o menor rank médio.
  ```
- **Texto DEPOIS:**

  ```latex
  O EMQ tem a menor mediana de rank, por ter sido o primeiro colocado em mais \datasets{} (9, contra 4), e o MRQ-EM1 (GBR), o menor rank médio, por nunca ter ficado abaixo da quinta posição.
  ```
- **O que foi alterado, passo a passo:**
  1. reescrevi o gerador (scripts/figuras_extra.py, frase_mediana) com a mesma informação em menos palavras.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** reduz (~1 linha).
- **Confiança:** alta.

### Mudança 78: 4.3: frase gerada sobre os conjuntos mais curta

- **Onde:** Seção 4.3, 2º parágrafo (gerado); página 11.
- **Origem:** ajuste ao limite de páginas (12/11): o seu Overleaf mostrava 16 páginas. Achei a causa da diferença: o TeX local (TeX Live 2023) não tinha a hifenização do português e o Overleaf usa TeX Live 2026; com a última página praticamente cheia, qualquer diferença empurrava referências para a página 16. Montei um formato local com a hifenização do português e abri uma folga de cerca de 14 linhas na última página.
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** a frase descrevia os conjuntos em vez de citá-los pelo nome.
- **Texto ANTES:**

  ```latex
  nos dois cenários, os dois conjuntos que contêm a estimativa do EM tiveram rank médio menor que o do conjunto baseado apenas nos momentos dos escores
  ```
- **Texto DEPOIS:**

  ```latex
  nos dois cenários, EM1 e SEN, que contêm a estimativa do EM, tiveram rank médio menor que o 4MF
  ```
- **O que foi alterado, passo a passo:**
  1. passei a citar os conjuntos pelo nome (scripts/analise.py).
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** neutro.
- **Confiança:** alta.

### Mudança 79: 4.4: valores de η² só no Apêndice D

- **Onde:** Seção 4.4; página 11.
- **Origem:** ajuste ao limite de páginas (12/11): o seu Overleaf mostrava 16 páginas. Achei a causa da diferença: o TeX local (TeX Live 2023) não tinha a hifenização do português e o Overleaf usa TeX Live 2026; com a última página praticamente cheia, qualquer diferença empurrava referências para a página 16. Montei um formato local com a hifenização do português e abri uma folga de cerca de 14 linhas na última página.
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** os valores de η² repetiam o Apêndice D.
- **Texto ANTES:**

  ```latex
  Nos \batches de treinamento da primeira repetição de cada \dataset binário, a fração da variância de cada metacaracterística associada à prevalência real ($\eta^2$) tem mediana \EtaMedEm{} para a estimativa do EM e \EtaMedMedia{} para a média dos escores, mas apenas \EtaMedSenMetades{} para a diferença entre as metades do \batch; no RF, a metacaracterística mais importante foi a \ImpMomTop{} no conjunto 4MF (\ImpMomTopVal) e a \ImpEmqTop{} nos conjuntos EM1 (\ImpEmqTopVal) e SEN (\ImpSenTopVal).
  ```
- **Texto DEPOIS:**

  ```latex
  No RF ajustado nos \batches de treinamento da primeira repetição de cada \dataset binário, a metacaracterística mais importante foi a \ImpMomTop{} no conjunto 4MF (\ImpMomTopVal) e a \ImpEmqTop{} nos conjuntos EM1 (\ImpEmqTopVal) e SEN (\ImpSenTopVal).
  ```
- **O que foi alterado, passo a passo:**
  1. mantive as importâncias, que sustentam a discussão, e deixei os valores de η² no Apêndice D, onde já estavam.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** reduz (~2 linhas).
- **Confiança:** alta.

### Mudança 80: Discussão: frase sobre stacking mais curta

- **Onde:** Seção 4.5, 1º parágrafo (gerado); página 11.
- **Origem:** ajuste ao limite de páginas (12/11): o seu Overleaf mostrava 16 páginas. Achei a causa da diferença: o TeX local (TeX Live 2023) não tinha a hifenização do português e o Overleaf usa TeX Live 2026; com a última página praticamente cheia, qualquer diferença empurrava referências para a página 16. Montei um formato local com a hifenização do português e abri uma folga de cerca de 14 linhas na última página.
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** a frase repetia a Seção 3.1.
- **Texto ANTES:**

  ```latex
  A estimativa do EM foi a metacaracterística mais usada pelo regressor nos conjuntos que a contêm (Seção~\ref{sec:features}), o que é coerente com o bom desempenho do EM sob mudança na probabilidade a priori \cite{tasche2017,alexandari2020}. Nessas configurações, o \NomeModelo{} usa a saída de um quantificador como entrada de um segundo modelo, como no \textit{stacking} \cite{wolpert1992} e no RQ \cite{moreo2023}, mas acrescenta descritores da distribuição dos escores do \batch.
  ```
- **Texto DEPOIS:**

  ```latex
  A estimativa do EM foi a metacaracterística mais usada pelo regressor nos conjuntos que a contêm (Seção~\ref{sec:features}), o que é coerente com o bom desempenho do EM sob mudança na probabilidade a priori \cite{tasche2017,alexandari2020}. Nessas configurações, o \NomeModelo{} funciona como um \textit{stacking} no nível do \batch \cite{wolpert1992,moreo2023}, com descritores da distribuição dos escores.
  ```
- **O que foi alterado, passo a passo:**
  1. encurtei a segunda frase (scripts/figuras_extra.py), com as mesmas citações.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** reduz (~1 linha).
- **Confiança:** alta.

### Mudança 81: Discussão: limitações já ditas em outras seções retiradas

- **Onde:** Seção 4.5, 2º parágrafo; página 11.
- **Origem:** ajuste ao limite de páginas (12/11): o seu Overleaf mostrava 16 páginas. Achei a causa da diferença: o TeX local (TeX Live 2023) não tinha a hifenização do português e o Overleaf usa TeX Live 2026; com a última página praticamente cheia, qualquer diferença empurrava referências para a página 16. Montei um formato local com a hifenização do português e abri uma folga de cerca de 14 linhas na última página.
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** as duas frases repetiam a Seção 3 e os próximos passos.
- **Texto ANTES:**

  ```latex
   A perturbação de prevalências do conjunto SEN não teve efeito (Seção~\ref{sec:metodos}). Por fim, o custo computacional do \NomeModelo{} ainda não foi medido.
  ```
- **Texto DEPOIS:**

  ```latex
  (frases removidas; a perturbação está na Seção 3.1 e o custo, nos próximos passos da Seção 5)
  ```
- **O que foi alterado, passo a passo:**
  1. removi as duas frases.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** reduz (~2 linhas).
- **Confiança:** alta.

### Mudança 82: Seção 6: frase sobre as atividades retirada

- **Onde:** Seção 6, parágrafo; página 13.
- **Origem:** ajuste ao limite de páginas (12/11): o seu Overleaf mostrava 16 páginas. Achei a causa da diferença: o TeX local (TeX Live 2023) não tinha a hifenização do português e o Overleaf usa TeX Live 2026; com a última página praticamente cheia, qualquer diferença empurrava referências para a página 16. Montei um formato local com a hifenização do português e abri uma folga de cerca de 14 linhas na última página.
- **Uso da quali da Isabella:** não se aplica.
- **Problema:** a frase repetia a tabela.
- **Texto ANTES:**

  ```latex
   A primeira atividade é confirmar os resultados parciais, e a terceira reúne os próximos passos e as linhas de estudo descritos na Seção~\ref{sec:esperados}.
  ```
- **Texto DEPOIS:**

  ```latex
  (frase removida; a Tabela 2 lista as atividades)
  ```
- **O que foi alterado, passo a passo:**
  1. removi a frase.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** reduz (~1 linha).
- **Confiança:** alta.

---

# Rodada de 12/11/2026 (3): reunião com o orientador (16h23)

Origem: `quali/reuniao_2026-11-12/passe1_audio_original.txt` (horários do áudio; trechos pouco claros conferidos em `passe2_audio_normalizado.txt`). Texto ANTES conferido na cópia salva no início desta rodada (commit 91c435e com as suas figuras maiores); texto DEPOIS conferido nos arquivos atuais.

## (w) Pedidas pelo orientador


### Mudança 83: Título de volta ao do MRQ

- **Onde:** Capa (dados_capa.tex, \TituloTrabalho); página de rosto.
- **Origem:** reunião de 12/11 [00:00:48–00:01:29]: "Pensou no título novo? Senão eu vou mandar a MRQ mesmo" — (você) "Eu estou pedindo pra IA, porque eu não pensei em título novo" — "Então vai ter o MRQ" — "Tá bom. Ficou MRQ, quantificação por regressão sobre metacaracterísticas da distribuição dos [escores]. Eu gostei desse. [...] Eu vou mandar esse aqui para a Fabiana."; [00:07:38–00:07:42]: "Inclusive tem que mudar o título, né? Tem que ficar o MRQ aí" — "Sim".
- **Uso da quali da Isabella:** não se aplica (o orientador não mencionou a quali da Isabella neste ponto).
- **Problema:** o título da capa (rodada anterior) não era o que o orientador enviou à secretaria.
- **Texto ANTES:**

  ```latex
  \newcommand{\TituloTrabalho}{Aprendendo a quantificar a partir de metacaracterísticas da distribuição de escores}
  ```
- **Texto DEPOIS:**

  ```latex
  \newcommand{\TituloTrabalho}{\NomeModelo: quantificação por regressão sobre metacaracterísticas da distribuição de escores}
  ```
- **O que foi alterado, passo a passo:**
  1. voltei ao título do commit 60ece27, o mesmo que o orientador leu na reunião;
  2. mantive "escores" (o Whisper ouviu "códigos"; no texto todo o termo é "escores").
- **Impacto em outras partes:** nenhum; o título só aparece na capa.
- **Efeito no tamanho:** neutro.
- **Confiança:** média-alta: confira se é, letra por letra, o título do formulário enviado à Fabiana.

### Mudança 84: Constatação (ii) sem a frase de González et al. (2024)

- **Onde:** Seção 1, 3º parágrafo, constatação (ii); página 1.
- **Origem:** reunião de 12/11 [00:09:24–00:10:27]: "É que aqui o seu texto leva para outro lugar: 'mostraram que métodos que funcionam bem sob mudança de probabilidade a priori podem falhar sob outros tipos de mudança de distribuição'. Mas por que você está trazendo essa frase? Porque você não vai tratar outras mudanças de distribuição [...] Importante é, mas não sei se ele contribui para as suas assertivas, as suas constatações. [...] se essa frase tivesse aqui ou não tivesse, não mudaria nada."
- **Uso da quali da Isabella:** o orientador perguntou se você tinha olhado a quali da Isabella [00:08:14–00:08:21] logo antes de comentar esta frase. Consultei a p. 4 (PDF p. 5): a constatação ii) dela cita González et al. (2023) sobre robustez a diferentes mudanças de distribuição, que era a origem desta oração. Nada foi aproveitado: a mudança é uma remoção.
- **Problema:** a oração tratava de outros tipos de mudança, que o trabalho não estuda: uma saída lateral no funil da introdução.
- **Texto ANTES:**

  ```latex
  (ii) Nenhum quantificador supera os demais em todos os \datasets: a comparação de \citeasnoun{schumacher2025}, com 24 métodos e mais de 40 \datasets, chegou a essa conclusão, e \citeasnoun{gonzalez2024} mostraram que métodos que funcionam bem sob mudança na probabilidade a priori podem falhar sob outros tipos de mudança de distribuição.
  ```
- **Texto DEPOIS:**

  ```latex
  (ii) Nenhum quantificador supera os demais em todos os \datasets: a comparação de \citeasnoun{schumacher2025}, com 24 métodos e mais de 40 \datasets, chegou a essa conclusão.
  ```
- **O que foi alterado, passo a passo:**
  1. removi a oração sobre González et al. (2024);
  2. a mesma ideia continua na Seção 2.1 ("métodos que funcionam bem sob ela podem falhar sob as outras"), onde os tipos de mudança são definidos.
- **Impacto em outras partes:** gonzalez2024 continua citado na Seção 2.1.
- **Efeito no tamanho:** reduz (~2 linhas).
- **Confiança:** alta.

### Mudança 85: Constatação (iii) reduzida à primeira frase, sem citar figura

- **Onde:** Seção 1, 3º parágrafo, constatação (iii); página 1.
- **Origem:** reunião de 12/11 [00:11:29–00:11:43]: "Essa frase está muito grande, para não confundir. E aqui também é melhor você não mencionar figuras aqui na introdução"; [00:12:27–00:12:36]: "essa primeira frase aqui, eu achei legal. [...] não está errado, mas eu acho que daí você já está especificando demais"; [00:15:25–00:15:41]: "'O erro dos quantificadores depende da distribuição dos scores do classificador e das hipóteses de cada método sobre ela', você pode citar o Alexandari e o Moreo. Se você quer entrar um pouco mais nisso, daí você entra lá dentro em trabalhos relacionados"; [00:41:28–00:41:36]: "Eu acho que dá pra tirar tudo de lá, desde como você fala 'como a probabilidade a posteriori calibradas' até a figura 4, deixa só as constatações".
- **Uso da quali da Isabella:** não se aplica (o orientador não mencionou a quali da Isabella neste ponto).
- **Problema:** os exemplos (calibração no EM, histogramas com muitas classes) e a remissão à Figura 4 desviavam do caminho até a hipótese.
- **Texto ANTES:**

  ```latex
  (iii) O erro dos quantificadores depende da distribuição dos escores do classificador e das hipóteses de cada método sobre ela, como a de probabilidades a posteriori calibradas, no EM \cite{alexandari2020}, e a de distribuições representadas por histogramas, que limita o uso dos métodos de correspondência com muitas classes \cite{moreo2025}; além disso, varia com a prevalência real do \batch (Figura~\ref{fig:prev}).
  ```
- **Texto DEPOIS:**

  ```latex
  (iii) O erro dos quantificadores depende da distribuição dos escores do classificador e das hipóteses de cada método sobre ela \cite{alexandari2020,moreo2025}.
  ```
- **O que foi alterado, passo a passo:**
  1. mantive a primeira oração, que o orientador aprovou, com as duas citações juntas;
  2. removi tudo de "como a de probabilidades a posteriori calibradas" até "(Figura~\ref{fig:prev})", como o orientador indicou;
  3. o detalhe da calibração já está na Seção 2.2 (EMQ-BCTS); o dos histogramas foi para a Seção 2.2 (mudança sobre o KDEy-ML, abaixo).
- **Impacto em outras partes:** a Figura 4 deixa de ser citada na introdução e continua na Seção 4.1.
- **Efeito no tamanho:** reduz (~3 linhas).
- **Confiança:** alta.

### Mudança 86: Parágrafo do meta-aprendizado: só trabalhos no nível do batch, RQ como stacking e lacuna sem a explicação final

- **Onde:** Seção 1, 4º parágrafo; páginas 1–2.
- **Origem:** reunião de 12/11 [00:22:59–00:23:18]: "talvez fosse o caso de comentar aqui, no trabalho do Gomes, deixar para comentar só lá para frente, para baixo, e fala só dos que trabalham no nível de batch"; [00:23:21–00:23:43]: "enquadra diretamente aqui o MLQ, só que daí pra recomendação [...] o QuaNet você tem que dar uma confirmada depois, o que ele usa mais? Se ele só pega as predições, a gente pode enquadrar ele lá no stack"; [00:23:59–00:24:55]: "um dos caminhos para explorar, essa frase ficou legal [...] Outro trabalho com uma ideia similar, baseada em meta-aprendizado, é o HistNetQ [...] Você pode até colocar um pouco mais ali, que projeta um espaço latente e extrai histogramas [...] outras abordagens [...] baseiam-se numa estratégia de stacking olhando por batch, aí você pode citar se for o caso do QuaNet ele entra ali, se não ele fica no de meta-learning, daí você comenta do RQ"; [00:21:31–00:21:47]: "É importante você deixar claro aqui nessa frase que ele usa as estimativas dos batchs"; [00:40:52–00:40:58]: "você vai tirar esse, 'os dois primeiros escolhem quantificadores existentes', tira esse até o final".
- **Uso da quali da Isabella:** não se aplica (o orientador não mencionou a quali da Isabella neste ponto).
- **Problema:** a introdução geral do meta-aprendizado e o trabalho de Gomes et al. (nível do dataset) misturavam meta-aprendizado e stacking e desviavam do batch; a explicação depois da lacuna repetia o que já tinha sido dito.
- **Texto ANTES:**

  ```latex
  O meta-aprendizado oferece um caminho para explorar essas características: nele, cada tarefa é descrita por metacaracterísticas, medidas extraídas dos dados, e um modelo aprende a relação entre essas medidas e o comportamento dos algoritmos \cite{brazdil2022,rivolli2022}. No grupo de pesquisa em que este trabalho se insere, o meta-aprendizado foi usado para recomendar quantificadores: \citeasnoun{gomes2024} recomendaram o quantificador mais adequado a cada \dataset, e o MLQ (\textit{Meta-Learning Quantification}) recomenda um quantificador para cada \batch a partir de metacaracterísticas extraídas dos atributos do próprio \batch \cite{maletzke2020}. Outros métodos aprendem diretamente com \batches de prevalência conhecida: a QuaNet combina as predições do classificador às estimativas de métodos de contagem \cite{esuli2018}, a HistNetQ trata o \batch como um conjunto, com camadas invariantes à permutação \cite{perezmon2024}, e o RQ ajusta um regressor que leva as prevalências estimadas por um quantificador às prevalências reais \cite{moreo2023}. Nenhum desses trabalhos, porém, estima a prevalência diretamente a partir de metacaracterísticas explícitas da distribuição dos escores de cada \batch: os dois primeiros escolhem entre quantificadores existentes, as redes neurais aprendem representações do \batch que não são explícitas, e o RQ parte apenas das prevalências já estimadas.
  ```
- **Texto DEPOIS:**

  ```latex
  Um dos caminhos para explorar essas características é o meta-aprendizado, em que um modelo aprende a partir de metacaracterísticas, medidas extraídas dos dados que descrevem cada tarefa \cite{brazdil2022,rivolli2022}; aqui, cada tarefa é um \batch. No grupo de pesquisa em que este trabalho se insere, o MLQ (\textit{Meta-Learning Quantification}) descreve cada \batch por metacaracterísticas extraídas dos seus atributos, mas as usa para recomendar o quantificador mais adequado a ele, e não para estimar a prevalência \cite{maletzke2020}. Com uma ideia semelhante, a HistNetQ, uma rede neural treinada com \batches de prevalência conhecida, projeta os exemplos de cada \batch em um espaço latente, descreve o \batch por histogramas nesse espaço e estima a sua prevalência diretamente \cite{perezmon2024}. A QuaNet, também uma rede neural treinada com \batches, combina as probabilidades a posteriori e as representações vetoriais dos exemplos às estimativas de métodos de contagem \cite{esuli2018}. Já o RQ segue uma estratégia de \textit{stacking}: ajusta um regressor que leva as prevalências estimadas por um quantificador em \batches de prevalência conhecida às prevalências reais desses \batches \cite{moreo2023}. Nenhum desses trabalhos, porém, estima a prevalência diretamente a partir de metacaracterísticas explícitas da distribuição dos escores de cada \batch.
  ```
- **O que foi alterado, passo a passo:**
  1. abri com "Um dos caminhos para explorar essas características é o meta-aprendizado", a frase que o orientador elogiou, com a definição de metacaracterística encurtada e "aqui, cada tarefa é um batch";
  2. tirei Gomes et al. (2024) da introdução; o trabalho continua na Seção 2.3;
  3. MLQ: mantido, agora com "mas as usa para recomendar o quantificador mais adequado a ele, e não para estimar a prevalência";
  4. HistNetQ: descrita como o orientador sugeriu (espaço latente e histogramas). Conferi no artigo (arXiv 2403.15123): "HistNetQ models histograms on the latent representations of the (potentially high-dimensional) data", numa abordagem "that eliminates the need for classification as an intermediary step";
  5. QuaNet: conferi no artigo (arXiv 1809.00836, Seção 2): a entrada é a lista de pares ⟨Pr(c|x), embedding do documento⟩, ordenada por Pr(c|x); a saída da LSTM é concatenada às estimativas do CC, ACC, PCC e PACC e às taxas tpr/fpr. Como ela não usa só as predições, ficou junto da HistNetQ, e não no stacking, como o orientador indicou para esse caso (você mesmo disse isso em [00:45:14–00:45:28]);
  6. RQ: "segue uma estratégia de stacking" e deixa claro que as prevalências são estimadas em batches, como o orientador pediu; o stacking é explicado na Seção 2.3;
  7. lacuna: mantive "Nenhum desses trabalhos [...] de cada batch." e removi a explicação final.
- **Impacto em outras partes:** Seção 2.3 explica o stacking (mudança abaixo); Seção 3.2 diz por que a HistNetQ não está na avaliação.
- **Efeito no tamanho:** neutro.
- **Confiança:** alta na estrutura; média em "aqui, cada tarefa é um batch" (redação minha).

### Mudança 87: Retomada da constatação (iii) entre a lacuna e a hipótese

- **Onde:** Seção 1, final do 4º parágrafo; páginas 1–2.
- **Origem:** reunião de 12/11 [00:27:24–00:27:55]: "onde está a lacuna que você está cutucando aqui? É olhar para os scores que são produzidos pelo batch. E daí vem de onde? Vem de uma das assertivas [...] 'O erro dos quantificadores depende da distribuição dos scores do classificador e das hipóteses sobre ela'. Então, essa é uma das assertivas que vai fomentar essa tua hipótese"; [00:34:26–00:34:54]: "entre o parágrafo da hipótese e o anterior, que você comenta dos métodos, parece que está faltando [...] retomar aquela assertiva 3 [...] daí você só retoma"; [00:37:55–00:39:00]: "o quantificador [...] principalmente esses ali que se baseiam em distribuição, eles vão olhar para a distribuição dos scores, seja o PCC, o ACC, eles resumem [...] E se o algoritmo aprende sobre os scores, você olhar para esses scores, para além do que o quantificador consegue aplicar, você consegue extrair mais informação"; [00:41:03–00:41:13]: "Aí fica faltando só um pequeno link entre esse parágrafo dos métodos. Link não. Aparecer alguma coisa da tua assertiva 3 ali."
- **Uso da quali da Isabella:** não se aplica (o orientador não mencionou a quali da Isabella neste ponto).
- **Problema:** a hipótese surgia "do nada" depois da lacuna, sem ligação com a constatação que a fundamenta.
- **Texto ANTES:**

  ```latex
  (não havia esta frase)
  ```
- **Texto DEPOIS:**

  ```latex
  Os quantificadores que partem de um classificador usam esses escores, mas os resumem segundo as hipóteses de cada método, por exemplo em contagens ou médias, e, como indica a constatação (iii), o erro deles depende dessa distribuição e dessas hipóteses.
  ```
- **O que foi alterado, passo a passo:**
  1. acrescentei uma frase logo depois da lacuna e antes da hipótese, com o raciocínio do orientador: os quantificadores olham para os escores, mas os resumem (contagens, médias) segundo as suas hipóteses, e é disso que o erro depende (constatação iii);
  2. não citei PCC nem ACC pelo nome porque a introdução não os define; "contagens ou médias" são os exemplos do orientador.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** aumenta (~2 linhas).
- **Confiança:** média: a redação é minha, a partir do raciocínio do orientador; confira se diz o que você quer.

### Mudança 88: Hipótese sem o critério do erro absoluto

- **Onde:** Seção 1, 5º parágrafo; página 2.
- **Origem:** reunião de 12/11 [00:29:42–00:29:55]: "essa questão de a gente falar do erro aqui, é melhor tirar, porque isso aqui é algo que está subjacente. Você já está fazendo algo para tentar melhorar, não está para tentar piorar"; [00:30:26–00:30:41]: "a tua hipótese vem a partir das tuas assertivas [...] que existe informação importante a ser explorada nos batchs, em especial [...] nos scores produzidos pelo classificador"; [00:31:08–00:31:11]: "e a prevalência desse batch, você quer dizer, né?"; [00:37:02–00:37:24]: "Agora sim, o regressor que aprende, com batches amostrados do conjunto de treinamento, a relação entre metacaracterísticas da distribuição e a prevalência de cada batch"; [00:40:12–00:40:20]: "e esse final da hipótese não precisa ser colocado, por isso que eu falo que tem que reformular, que não é para você linkar com uma questão para reduzir o erro"; [00:36:26–00:36:38]: "você colocou quantificador de referência [...] Só quantificadores."
- **Uso da quali da Isabella:** não se aplica (o orientador não mencionou a quali da Isabella neste ponto).
- **Problema:** a segunda frase amarrava a hipótese a uma métrica (erro absoluto menor), o que o orientador considera implícito em qualquer proposta; "a relação [...] e a prevalência deve estimar" ficava ambíguo.
- **Texto ANTES:**

  ```latex
  Diante dessa lacuna, a hipótese deste trabalho é que a distribuição dos escores de um \batch traz informação sobre a sua prevalência além da que os quantificadores de referência aproveitam. Se for assim, um regressor que aprende, com \batches amostrados do conjunto de treinamento, a relação entre metacaracterísticas dessa distribuição e a prevalência deve estimar prevalências com erro absoluto menor que o do quantificador de referência de melhor desempenho em cada cenário, sob mudança na probabilidade a priori.
  ```
- **Texto DEPOIS:**

  ```latex
  Diante dessa lacuna, a hipótese deste trabalho é que, sob mudança na probabilidade a priori, a distribuição dos escores de um \batch traz informação sobre a sua prevalência além da que os quantificadores aproveitam. Se for assim, essa informação pode ser extraída por um regressor que aprende, com \batches amostrados do conjunto de treinamento, a relação entre metacaracterísticas dessa distribuição e a prevalência de cada \batch.
  ```
- **O que foi alterado, passo a passo:**
  1. removi "deve estimar prevalências com erro absoluto menor que o do quantificador de referência de melhor desempenho em cada cenário";
  2. "e a prevalência" passou a "e a prevalência de cada batch", a ambiguidade que o orientador apontou em [00:28:47–00:29:13];
  3. a segunda frase passou a dizer que essa informação pode ser extraída por um regressor (a palavra é do orientador, em [00:38:59]);
  4. "sob mudança na probabilidade a priori" saiu do fim e foi para a primeira frase, para manter o escopo;
  5. "quantificadores de referência" virou "quantificadores", aqui e na Seção 5.
- **Impacto em outras partes:** Seção 5, 1º parágrafo, repete a hipótese (mudança abaixo); o parágrafo gerado \ConclusaoParcial continua julgando a hipótese pelo AE em relação à melhor referência e não mudou.
- **Efeito no tamanho:** reduz (~1 linha).
- **Confiança:** alta na retirada do erro; média em "Só quantificadores" (trecho de áudio pouco claro).

### Mudança 89: Seções 2.3 e 2.4 unidas: meta-aprendizado e trabalhos relacionados, com o stacking explicado no RQ

- **Onde:** Seção 2.3 (antigas 2.3 e 2.4); páginas 4–5.
- **Origem:** reunião de 12/11 [00:43:06–00:43:29]: "Nessa sessão do meta-aprendizado e stacking, que é a 2.3 e a 2.4, eu ainda estou em dúvida se é melhor deixar separado ou juntar. Porque do jeito que está aqui, parece que a 2.3 está meio um pouco perdida"; [00:45:49–00:45:54]: "Para mim é o meta-learning [...] Eu colocaria tudo em meta-learning"; [00:47:08–00:48:32]: "Se você quiser facilitar a vida [...] talvez juntar as duas aqui, a 2.3, a 2.4, focar no meta aprendizado mesmo, e daí só na hora que for falar do RQ, categorizar ele também como meta aprendizado, mas com uma estrutura de stack [...] aí você explica brevemente [...] um quantificador é aplicado a batches extraídos de uma parte separada no treinamento, um regressor multi-saída [...] senão [...] o texto fica um pouco deslocado"; [00:51:59–00:52:04]: "e pensar se junta ou se vale a pena juntar os trabalhos relacionados".
- **Uso da quali da Isabella:** não se aplica (o orientador não mencionou a quali da Isabella neste ponto).
- **Problema:** a 2.3 parecia "perdida" e a 2.4 tinha um parágrafo só.
- **Texto ANTES:**

  ```latex
  \subsection{Meta-aprendizado e \textit{stacking}}
  [...]
  No \textit{stacking}, as predições de um ou mais modelos de nível 0 são a entrada de um modelo de nível 1, treinado para prever a mesma variável \cite{wolpert1992}. Para que o modelo de nível 1 aprenda como os de nível 0 se comportam em dados novos, as predições usadas no seu treinamento vêm de exemplos que não participaram do treinamento dos modelos de nível 0, por exemplo por validação cruzada \cite{wolpert1992}. As duas ideias se cruzam: as predições de um modelo base podem ser tratadas como metacaracterísticas, e o meta-alvo pode ser a própria variável que o modelo base prevê.

  \subsection{Trabalhos relacionados}
  \label{sec:relacionados}
  [...]
  A QuaNet \cite{esuli2018} e a HistNetQ \cite{perezmon2024} aprendem com \batches de prevalência conhecida por meio de redes neurais, [...]
  Por fim, o RQ \cite{moreo2023} aplica o \textit{stacking} a \batches: um quantificador é aplicado a \batches extraídos de uma parte separada do treinamento, e um regressor multissaída aprende a levar as prevalências estimadas às prevalências reais.
  ```
- **Texto DEPOIS:**

  ```latex
  \subsection{Meta-aprendizado e trabalhos relacionados}
  \label{sec:meta}
  \label{sec:relacionados}
  [...]
  A QuaNet \cite{esuli2018}, agregativa, e a HistNetQ \cite{perezmon2024}, não agregativa, aprendem com \batches de prevalência conhecida por meio de redes neurais, [...]
  Por fim, o RQ \cite{moreo2023} também pode ser visto como meta-aprendizado no nível do \batch, mas com a estrutura do \textit{stacking}, em que as predições de modelos de nível 0 são a entrada de um modelo de nível 1, treinado para prever a mesma variável com predições feitas em exemplos que não participaram do treinamento dos de nível 0, para que aprenda como eles se comportam em dados novos \cite{wolpert1992}. No RQ, um quantificador é aplicado a \batches extraídos de uma parte separada do treinamento, e um regressor multissaída aprende a levar as prevalências estimadas às prevalências reais.
  ```
- **O que foi alterado, passo a passo:**
  1. juntei as duas subseções em "Meta-aprendizado e trabalhos relacionados", com os dois rótulos (sec:meta e sec:relacionados), para as remissões continuarem válidas;
  2. o 1º parágrafo (conceito de meta-aprendizado) ficou igual; o antigo parágrafo da 2.4 virou o 2º;
  3. o parágrafo próprio do stacking saiu: a definição (nível 0 e nível 1, mesma variável, predições feitas fora do treinamento do nível 0, Wolpert) passou para a frase do RQ, que agora o apresenta como meta-aprendizado no nível do batch com estrutura de stacking, como o orientador propôs;
  4. a frase "As duas ideias se cruzam [...]" saiu, porque a do RQ já diz isso;
  5. QuaNet "agregativa" e HistNetQ "não agregativa", conforme os artigos (ver a mudança do 4º parágrafo da introdução), para apoiar a frase nova da Seção 3.2.
- **Impacto em outras partes:** Seção 3.1: a remissão "(Seção~\ref{sec:relacionados})" saiu (mudança abaixo); o texto não tem mais Seção 2.4.
- **Efeito no tamanho:** reduz (~6 linhas).
- **Confiança:** alta; o orientador deixou a decisão com você ("pensar se junta"). Se preferir separado, a versão anterior está no commit 91c435e.

### Mudança 90: KDEy-ML: por que os histogramas limitam o multiclasse (detalhe que saiu da introdução)

- **Onde:** Seção 2.2, parágrafo dos métodos de correspondência; página 4.
- **Origem:** reunião de 12/11 [00:15:36–00:15:41], sobre os detalhes da constatação (iii): "Se você quer entrar um pouco mais nisso, daí você entra lá dentro em trabalhos relacionados".
- **Uso da quali da Isabella:** não se aplica (o orientador não mencionou a quali da Isabella neste ponto).
- **Problema:** com a constatação (iii) encurtada, o motivo da citação moreo2025 deixou de aparecer no texto.
- **Texto ANTES:**

  ```latex
  o KDEy-ML troca os histogramas por densidades multivariadas estimadas por núcleos e obtém as proporções por máxima verossimilhança \cite{moreo2025}.
  ```
- **Texto DEPOIS:**

  ```latex
  o KDEy-ML troca os histogramas, que no multiclasse descrevem os escores de cada classe separadamente e perdem a informação conjunta entre as classes, por densidades multivariadas estimadas por núcleos e obtém as proporções por máxima verossimilhança \cite{moreo2025}.
  ```
- **O que foi alterado, passo a passo:**
  1. acrescentei à frase do KDEy-ML o motivo da troca, conferido no resumo do artigo (arXiv 2401.00490): "Current DM approaches model the involved populations by means of histograms of posterior probabilities [...] their application to the multiclass setting is suboptimal since the histograms become class-specific, thus missing the opportunity to model inter-class information";
  2. pus na Seção 2.2, onde o KDEy-ML é descrito, e não na 2.3; o detalhe da calibração do EM já estava na 2.2 (EMQ-BCTS).
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** aumenta (~1 linha).
- **Confiança:** alta (é opcional: o orientador disse "se você quer entrar um pouco mais nisso").

### Mudança 91: Seção 3.1: remissão ajustada à seção unida

- **Onde:** Seção 3.1, 1º parágrafo; página 5.
- **Origem:** consequência da união das Seções 2.3 e 2.4.
- **Uso da quali da Isabella:** não se aplica (o orientador não mencionou a quali da Isabella neste ponto).
- **Problema:** "Seção 2.3" e "Seção 2.4" passaram a ser a mesma seção, e a frase ficaria "da Seção 2.3: como o MLQ e o SMQ (Seção 2.3)".
- **Texto ANTES:**

  ```latex
  O \NomeModelo{} combina as duas ideias da Seção~\ref{sec:meta}: como o MLQ e o SMQ (Seção~\ref{sec:relacionados}), descreve
  ```
- **Texto DEPOIS:**

  ```latex
  O \NomeModelo{} combina as duas ideias da Seção~\ref{sec:meta}: como o MLQ e o SMQ, descreve
  ```
- **O que foi alterado, passo a passo:**
  1. removi a segunda remissão; o resto da frase, incluindo "como no stacking", não mudou (ver as pendências).
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** neutro.
- **Confiança:** alta.

### Mudança 92: Seção 3.2: por que a HistNetQ não está na avaliação

- **Onde:** Seção 3.2, parágrafo dos quantificadores de referência; página 7.
- **Origem:** reunião de 12/11 [00:25:56–00:26:30]: "O problema de a gente colocar o HistNetQ aqui e o QuaNet, principalmente o HistNetQ, ele vai levar uma pergunta natural pra gente aqui, porque a gente não colocou ele na avaliação." — (você) "do meu ponto de vista não tem sentido usar um método que não é agregativo dentro da avaliação que a gente está fazendo." — "Isso, tá. Então é importante deixar claro isso."
- **Uso da quali da Isabella:** não se aplica (o orientador não mencionou a quali da Isabella neste ponto).
- **Problema:** a HistNetQ é citada na introdução e na Seção 2.3, mas o texto não dizia por que ela não entra na comparação.
- **Texto ANTES:**

  ```latex
  além de EMQ e EMQ-BCTS, do QuaPy. Os métodos que dependem
  ```
- **Texto DEPOIS:**

  ```latex
  além de EMQ e EMQ-BCTS, do QuaPy. Todos são agregativos, como o \NomeModelo{}, porque a comparação avalia formas de estimar a prevalência a partir das predições de um classificador; por isso, métodos não agregativos, como a HistNetQ, não foram incluídos. Os métodos que dependem
  ```
- **O que foi alterado, passo a passo:**
  1. acrescentei a justificativa que você deu na reunião, logo depois da lista dos quantificadores de referência, onde o leitor procura o que foi comparado;
  2. não a pus na introdução, para não abrir uma saída lateral no funil.
- **Impacto em outras partes:** a QuaNet é agregativa (Seção 2.2 e artigo), então esta frase não explica por que ela ficou de fora: ver as pendências.
- **Efeito no tamanho:** aumenta (~2 linhas).
- **Confiança:** média: a justificativa é sua; a redação é minha.

### Mudança 93: Seção 5: hipótese repetida igual à da introdução

- **Onde:** Seção 5, 1º parágrafo; página 12.
- **Origem:** consequência da mudança na hipótese ([00:36:26–00:36:38], "Só quantificadores").
- **Uso da quali da Isabella:** não se aplica (o orientador não mencionou a quali da Isabella neste ponto).
- **Problema:** a Seção 5 repete a hipótese e precisa usar as mesmas palavras da introdução.
- **Texto ANTES:**

  ```latex
  A hipótese deste trabalho é que a distribuição dos escores de um \batch traz informação sobre a sua prevalência além da que os quantificadores de referência aproveitam.
  ```
- **Texto DEPOIS:**

  ```latex
  A hipótese deste trabalho é que a distribuição dos escores de um \batch traz informação sobre a sua prevalência além da que os quantificadores aproveitam.
  ```
- **O que foi alterado, passo a passo:**
  1. "quantificadores de referência" → "quantificadores"; o parágrafo gerado que vem depois (\ConclusaoParcial) não mudou.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** neutro.
- **Confiança:** média (segue a decisão sobre "Só quantificadores").

---

# Rodada de 12/11/2026 (4): pedidos do aluno depois da reunião

Texto ANTES conferido na cópia do commit 6315a99; texto DEPOIS conferido nos arquivos atuais.

## (x) Pedidos do aluno


### Mudança 94: Constatação (ii) com as duas citações e sem os números (corrige a Mudança 84)

- **Onde:** Seção 1, 3º parágrafo, constatação (ii); página 1.
- **Origem:** pedido do aluno (12/11, depois da reunião): "No ponto (ii) não era para remover a citação de González, era para remover 'com 24 métodos e mais de 40 datasets, chegou a essa conclusão' e manter a citação". Confere com a reunião [00:09:04–00:09:24]: "logo depois do Schumacher, é a mesma coisa que o anterior, que não existe um quantificador que é o melhor em todos os datasets, e daí cita o Schumacher e o Gonzalez".
- **Uso da quali da Isabella:** não se aplica (o orientador não mencionou a quali da Isabella neste ponto).
- **Problema:** na Mudança 84 eu retirei a citação de González junto com a oração; o pedido era encurtar a frase e manter as duas citações.
- **Texto ANTES:**

  ```latex
  (ii) Nenhum quantificador supera os demais em todos os \datasets: a comparação de \citeasnoun{schumacher2025}, com 24 métodos e mais de 40 \datasets, chegou a essa conclusão.
  ```
- **Texto DEPOIS:**

  ```latex
  (ii) Nenhum quantificador supera os demais em todos os \datasets \cite{schumacher2025,gonzalez2024}.
  ```
- **O que foi alterado, passo a passo:**
  1. removi "a comparação de Schumacher et al. (2025), com 24 métodos e mais de 40 datasets, chegou a essa conclusão";
  2. as duas referências entram numa citação só, no fim da frase: (Schumacher et al., 2025; González et al., 2024);
  3. observação: o resumo de González et al. (2024) (arXiv 2310.04565) conclui que nenhum método é robusto a todos os tipos de mudança de distribuição simulados; a afirmação sobre datasets vem de Schumacher et al. (2025).
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** reduz (~1 linha).
- **Confiança:** alta (pedido explícito).

### Mudança 95: Figura 1 com a largura do texto

- **Onde:** Seção 3.1, Figura 1; página 5.
- **Origem:** pedido do aluno (12/11, depois da reunião): "Pode aumentar o tamanho das figuras 1 e 2?".
- **Uso da quali da Isabella:** não se aplica (o orientador não mencionou a quali da Isabella neste ponto).
- **Problema:** a figura tinha sido reduzida para 90% da largura como ajuste ao limite de páginas (12/11); agora há folga.
- **Texto ANTES:**

  ```latex
  \includegraphics[width=0.9\textwidth]{figuras/fluxo_modelo.pdf}
  ```
- **Texto DEPOIS:**

  ```latex
  \includegraphics[width=\textwidth]{figuras/fluxo_modelo.pdf}
  ```
- **O que foi alterado, passo a passo:**
  1. voltei à largura total do texto (17 cm), a largura original.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** aumenta (~1 linha).
- **Confiança:** alta.

### Mudança 96: Figura 2 (diagramas CD) com a largura do texto

- **Onde:** Seção 4.1, Figura 2; página 9.
- **Origem:** pedido do aluno (12/11, depois da reunião): "Pode aumentar o tamanho das figuras 1 e 2?".
- **Uso da quali da Isabella:** não se aplica (o orientador não mencionou a quali da Isabella neste ponto).
- **Problema:** os dois painéis tinham sido reduzidos para 85% da largura como ajuste ao limite de páginas (12/11).
- **Texto ANTES:**

  ```latex
  \includegraphics[width=0.85\textwidth]{figuras/cd_binario.pdf}\par
  {\small (b) Multiclasse}\par
  \includegraphics[width=0.85\textwidth]{figuras/cd_multiclasse.pdf}
  ```
- **Texto DEPOIS:**

  ```latex
  \includegraphics[width=\textwidth]{figuras/cd_binario.pdf}\par
  {\small (b) Multiclasse}\par
  \includegraphics[width=\textwidth]{figuras/cd_multiclasse.pdf}
  ```
- **O que foi alterado, passo a passo:**
  1. os dois painéis passaram a ocupar a largura total do texto (antes de 12/11 estavam a 90%).
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** aumenta (~3 linhas).
- **Confiança:** alta.

### Mudança 97: Capa sem o rótulo "TÍTULO:"

- **Onde:** Capa (formatacao.tex, comando da capa).
- **Origem:** pedido do aluno (12/11, depois da reunião): "tira o 'TÍTULO:' da capa, deixa o título direto só".
- **Uso da quali da Isabella:** não se aplica (o orientador não mencionou a quali da Isabella neste ponto).
- **Problema:** o rótulo vinha da descrição da capa em INSTRUCOES.md ("TÍTULO: [TÍTULO EM MAIÚSCULAS]", tirada do exemplo da normativa).
- **Texto ANTES:**

  ```latex
  {\bfseries T\'ITULO: \MakeUppercase{\TituloTrabalho}\par}
  ```
- **Texto DEPOIS:**

  ```latex
  {\bfseries \MakeUppercase{\TituloTrabalho}\par}
  ```
- **O que foi alterado, passo a passo:**
  1. removi o rótulo; o título continua em maiúsculas e negrito, no mesmo lugar.
- **Impacto em outras partes:** nenhum; INSTRUCOES.md não foi alterado.
- **Efeito no tamanho:** neutro.
- **Confiança:** alta.

---

# Rodada de 12/11/2026 (5): Figura 4 com a diferença pareada, para avaliação do aluno

Texto ANTES conferido na cópia do commit a68ef39; texto DEPOIS conferido nos arquivos atuais.

## (y) Figura 4


### Mudança 98: Figura 4: diferença pareada entre o MRQ e o EMQ em cada dataset

- **Onde:** Seção 4.1, Figura 4; página 10.
- **Origem:** pedido do aluno (12/11): "Gere a figura e bote na quali para eu avaliar", depois da recomendação; reunião [00:49:34–00:51:17]: "aquele gráfico de linhas pode estar levando a gente a entender uma coisa que talvez não seja. Porque lá é uma média, então pode ser que o negócio tenha alguns outliers [...] eu talvez tiraria ou colocaria outro".
- **Uso da quali da Isabella:** não se aplica (o orientador não mencionou a quali da Isabella neste ponto).
- **Problema:** a curva de médias esconde a dispersão entre datasets, e os boxplots separados por método (prévia que o orientador viu) enganam no sentido oposto: pela mediana, o MRQ fica abaixo do EMQ em 19 das 21 prevalências, mas, dataset a dataset, o EMQ tem AE menor em 57% a 73% dos datasets entre 0,20 e 0,45.
- **Texto ANTES:**

  ```latex
  \includegraphics[width=0.92\textwidth]{figuras/ae_prevalencia_binario.pdf}
  [...]
  \caption{AE médio por prevalência real da classe positiva no cenário binário\SufBin: \Principal{} e os três quantificadores de referência de melhor rank médio.}
  ```
- **Texto DEPOIS:**

  ```latex
  \includegraphics[width=0.92\textwidth]{figuras/ae_prevalencia_binario_pareada.pdf}
  [...]
  \caption{Diferença entre o AE do \Principal{} e o do \BinMelhorBase{}, a referência de menor rank médio, em cada \dataset{} binário, por prevalência real da classe positiva\SufBin. Valores negativos indicam AE menor do \Principal{}. Cada caixa resume os \BinN{} \datasets; a linha na caixa é a mediana, o losango é a média, e o número acima da caixa é a porcentagem de \datasets{} em que o \Principal{} teve AE menor.}
  ```
- **O que foi alterado, passo a passo:**
  1. nova função figura_prevalencia_pareada em scripts/analise.py: para cada dataset e prevalência, AE do MRQ-EM1 (GBR) menos AE do EMQ (a referência de menor rank médio, escolhida pelo script), em boxplots por prevalência, com linha no zero, média (losango) e, acima de cada caixa, a porcentagem de datasets em que o MRQ teve AE menor;
  2. o filtro de dados das figuras por prevalência passou para uma função comum (dados_prevalencia); a curva de médias e os boxplots por método continuam sendo gerados e ficaram idênticos pixel a pixel, e as tabelas não mudaram, salvo as seis macros novas;
  3. o texto passou a incluir figuras/ae_prevalencia_binario_pareada.pdf, na mesma largura (92%);
  4. para voltar à curva de médias: trocar o arquivo no \includegraphics, a legenda e a frase da Seção 4.1 (mudança seguinte).
- **Impacto em outras partes:** Seção 4.1, parágrafo da Figura 4 (mudança seguinte); macros \BinPar* em tabelas/numeros.tex.
- **Efeito no tamanho:** aumenta (~3 linhas, legenda mais longa).
- **Confiança:** alta; a escolha entre as versões é sua.

### Mudança 99: Seção 4.1: porcentagem de datasets em que o MRQ teve AE menor

- **Onde:** Seção 4.1, parágrafo da Figura 4; página 9.
- **Origem:** pedido do aluno (12/11): "Gere a figura e bote na quali para eu avaliar", depois da recomendação; reunião [00:49:34–00:51:17]: "aquele gráfico de linhas pode estar levando a gente a entender uma coisa que talvez não seja. Porque lá é uma média, então pode ser que o negócio tenha alguns outliers [...] eu talvez tiraria ou colocaria outro".
- **Uso da quali da Isabella:** não se aplica (o orientador não mencionou a quali da Isabella neste ponto).
- **Problema:** a frase só trazia as médias por faixa de prevalência; a figura nova mostra a comparação dataset a dataset.
- **Texto ANTES:**

  ```latex
  Por prevalência real (Figura~\ref{fig:prev}), o AE médio do \Principal{} nas prevalências extremas ($p\le0{,}1$ ou $p\ge0{,}9$) foi \BinAEExtProp, contra \BinAEExtBase{} do \BinMelhorBase{} (\BinDifExt); na faixa central ($0{,}3\le p\le0{,}7$), foi \BinAEMeioProp, contra \BinAEMeioBase{} (\BinDifMeio). Essas diferenças são descritivas: não foi aplicado teste estatístico por faixa de prevalência.
  ```
- **Texto DEPOIS:**

  ```latex
  Por prevalência real, o AE médio do \Principal{} nas prevalências extremas ($p\le0{,}1$ ou $p\ge0{,}9$) foi \BinAEExtProp, contra \BinAEExtBase{} do \BinMelhorBase{} (\BinDifExt); na faixa central ($0{,}3\le p\le0{,}7$), foi \BinAEMeioProp, contra \BinAEMeioBase{} (\BinDifMeio). Na comparação em cada \dataset{} (Figura~\ref{fig:prev}), a porcentagem de \datasets{} em que o \Principal{} teve AE menor que o do \BinMelhorBase{} variou de \BinParMin{} ($p=\BinParMinP$) a \BinParMax{} ($p=\BinParMaxP$) e passou de 50\% em \BinParAcima{} das \BinParNiveis{} prevalências. Essas diferenças são descritivas: não foi aplicado teste estatístico por faixa de prevalência.
  ```
- **O que foi alterado, passo a passo:**
  1. mantive as médias por faixa (continuam corretas e aparecem como losangos);
  2. acrescentei uma frase com números gerados por script (\BinParMin, \BinParMax, \BinParAcima e \BinParNiveis): a porcentagem de datasets em que o MRQ teve AE menor que o do EMQ variou de 17% (p = 0) a 80% (p = 0,05) e passou de 50% em 11 das 21 prevalências;
  3. a remissão à Figura 4 passou para essa frase; o fecho ("Essas diferenças são descritivas [...]") não mudou.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** aumenta (~3 linhas).
- **Confiança:** alta.

---

# Rodada de 12/11/2026 (6): Figura 4 maior

Texto ANTES conferido na cópia do commit 61e650b; texto DEPOIS conferido nos arquivos atuais.

## (z) Figura 4


### Mudança 100: Figura 4 maior

- **Onde:** Seção 4.1, Figura 4; página 10.
- **Origem:** pedido do aluno (12/11): "Pode deixar a figura 4 maior acho que tenho umas 3 linhas de espaço antes de encher todas as paginas".
- **Uso da quali da Isabella:** não se aplica (o orientador não mencionou a quali da Isabella neste ponto).
- **Problema:** a figura estava a 92% da largura do texto e com 3,1 polegadas de altura.
- **Texto ANTES:**

  ```latex
  \includegraphics[width=0.92\textwidth]{figuras/ae_prevalencia_binario_pareada.pdf}
      venc = pd.Series([float((x < 0).mean()) for x in dados], index=niveis)
    fig, ax = plt.subplots(figsize=(6.3, 3.1))
  ```
- **Texto DEPOIS:**

  ```latex
  \includegraphics[width=\textwidth]{figuras/ae_prevalencia_binario_pareada.pdf}
      venc = pd.Series([float((x < 0).mean()) for x in dados], index=niveis)
    fig, ax = plt.subplots(figsize=(6.3, 3.4))
  ```
- **O que foi alterado, passo a passo:**
  1. largura total do texto (17 cm), o que aumenta também as letras da figura em cerca de 9%;
  2. altura de 3,1 para 3,4 polegadas em scripts/analise.py (figura_prevalencia_pareada), para separar melhor as caixas;
  3. no PDF, a figura passou de cerca de 7,7 cm para 9,2 cm de altura (cerca de 1,5 cm, perto de 2,5 linhas de texto);
  4. as Figuras 3 e 4 passaram a ocupar juntas a página 10, sem texto; o texto que estava nela foi para a página 11.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** aumenta (~1,5 cm; as referências continuam terminando na página 15).
- **Confiança:** alta.

---

# Reunião de 13/11/2026 (16h33)

Origem: `quali/reuniao_2026-11-13/` (transcrição do áudio `11-13-2026 16.33.m4a`, Whisper large-v3, duas passagens). Texto ANTES conferido na cópia do commit 3ca29ce; texto DEPOIS conferido nos arquivos atuais.

## (k) Pedidas pelo orientador


### Mudança 101: Introdução: frase do RQ reescrita

- **Onde:** Seção 1, 4º parágrafo; página 1.
- **Origem:** reunião de 13/11 (`reuniao_2026-11-13/passe1_audio_original.txt`) [00:08:19–00:10:12]: "eu ainda acho estranho essa frase do RQ: 'Já o RQ segue uma estratégia de stacking, ajusta um regressor que leva as prevalências estimadas por um quantificador em batches de prevalência conhecida às prevalências reais desses batches' [...] a frase mesmo é esquisita [...] Eu entendi, mas parece um bolo"; [00:10:24–00:10:44]: "alguma coisa do tipo: ajusta um regressor com base nas prevalências. Alguma coisa que você tem que dar sinal que ele combina, né? Vários batches, a prevalência de vários batches"; [00:12:28–00:12:37]: "Ele tenta ajustar essas prevalências estimadas às prevalências reais". Pedido do aluno: "talvez fique melhor algo do tipo o regressor tenta ajustar as prevalências estimadas às prevalências reais".
- **Uso da quali da Isabella:** não se aplica (o orientador não mencionou a quali da Isabella neste ponto).
- **Problema:** "ajusta um regressor que leva [...] às prevalências reais desses batches" ficava confuso e não deixava claro que o regressor usa as estimativas de vários batches.
- **Texto ANTES:**

  ```latex
  Já o RQ segue uma estratégia de \textit{stacking}: ajusta um regressor que leva as prevalências estimadas por um quantificador em \batches de prevalência conhecida às prevalências reais desses \batches \cite{moreo2023}.
  ```
- **Texto DEPOIS:**

  ```latex
  Já o RQ segue uma estratégia de \textit{stacking}: com base nas prevalências que um quantificador estima em vários \batches de prevalência conhecida, um regressor tenta ajustar essas estimativas às prevalências reais \cite{moreo2023}.
  ```
- **O que foi alterado, passo a passo:**
  1. a frase começa pelo que o regressor recebe ("com base nas prevalências que um quantificador estima em vários batches"), como sugerido em [00:10:24–00:10:44];
  2. "leva [...] às prevalências reais" virou "tenta ajustar essas estimativas às prevalências reais", a forma combinada em [00:12:17–00:12:37] e a sua sugestão;
  3. conferido no artigo (arXiv 2211.08063, Seção 5.2.1): o regressor é treinado com os pares (prevalências estimadas pelo quantificador, prevalências reais) de amostras extraídas de uma parte separada do treinamento.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** neutro.
- **Confiança:** alta.

### Mudança 102: Seção 2.3: o RQ foi proposto para a quantificação multirrótulo

- **Onde:** Seção 2.3, 2º parágrafo, frase do RQ; página 5.
- **Origem:** reunião de 13/11 (`reuniao_2026-11-13/passe1_audio_original.txt`) [00:10:46–00:11:08]: "Só que especificamente o RQ é pra multi-label, né? Eu acho que vale mencionar também isso. Talvez não aqui [na introdução], acho que você comenta mais pra baixo".
- **Uso da quali da Isabella:** não se aplica (o orientador não mencionou a quali da Isabella neste ponto).
- **Problema:** o texto não dizia que o RQ vem da quantificação multirrótulo.
- **Texto ANTES:**

  ```latex
  Por fim, o RQ \cite{moreo2023} também pode ser visto como meta-aprendizado no nível do \batch,
  ```
- **Texto DEPOIS:**

  ```latex
  Por fim, o RQ \cite{moreo2023}, proposto para a quantificação multirrótulo, também pode ser visto como meta-aprendizado no nível do \batch,
  ```
- **O que foi alterado, passo a passo:**
  1. acrescentei "proposto para a quantificação multirrótulo" na Seção 2.3, não na introdução, como o orientador sugeriu;
  2. conferido no artigo ("Multi-Label Quantification", arXiv 2211.08063): RQ e LPQ são os dois métodos propostos para quantificação multirrótulo, e o regressor multissaída capta as correlações entre as classes;
  3. ajuste ao limite de páginas: a versão com a explicação "em que cada exemplo pode pertencer a mais de uma classe" passava a última referência para a página 16; a explicação saiu antes do commit.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** aumenta (~0,5 linha).
- **Confiança:** alta.

### Mudança 103: Seção 2.3: "tenta ajustar" no lugar de "aprende a levar"

- **Onde:** Seção 2.3, 2º parágrafo, última frase; página 5.
- **Origem:** reunião de 13/11 (`reuniao_2026-11-13/passe1_audio_original.txt`) [00:11:32–00:12:49]: "O que a gente está achando estranho é que aprende a levar as prevalências estimadas às prevalências reais. [...] Eu acho que a questão mais é a palavra levar [...] Melhorar? Ajustar? Pode ser ajustar. [...] Ele tenta ajustar essas prevalências estimadas às prevalências reais. Não que ele vá conseguir. É que dá a sensação que ele vai e consegue e resolve o problema, 100% [...] a questão do aprende, não existe aprendizado perfeito"; [00:13:14–00:13:33]: "é tanto essa frase do RQ na introdução quanto essa outra lá embaixo".
- **Uso da quali da Isabella:** não se aplica (o orientador não mencionou a quali da Isabella neste ponto).
- **Problema:** "aprende a levar as prevalências estimadas às prevalências reais" dava a impressão de uma correção perfeita.
- **Texto ANTES:**

  ```latex
  No RQ, um quantificador é aplicado a \batches extraídos de uma parte separada do treinamento, e um regressor multissaída aprende a levar as prevalências estimadas às prevalências reais.
  ```
- **Texto DEPOIS:**

  ```latex
  No RQ, um quantificador é aplicado a \batches extraídos de uma parte separada do treinamento, e um regressor multissaída tenta ajustar as prevalências estimadas nesses \batches às prevalências reais.
  ```
- **O que foi alterado, passo a passo:**
  1. "aprende a levar" → "tenta ajustar", a forma combinada na reunião;
  2. "nesses batches" deixa claro que as estimativas vêm dos batches extraídos do treinamento.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** neutro.
- **Confiança:** alta.

---

# 13/11/2026: marcas de texto inacabado (pedido do aluno)

Texto ANTES conferido na cópia do commit ae689c6; texto DEPOIS conferido nos arquivos atuais.

## (m) Pedidos do aluno


### Mudança 104: Referência do SMQ sem a nota [PREENCHER]

- **Onde:** Referências, entrada Riveros Cardus et al. (2026); página 15.
- **Origem:** pedido do aluno (13/11): "tire o [PREENCHER: situação da publicação e páginas]" e "tire qualquer coisa que delate que o trabalho está incompleto".
- **Uso da quali da Isabella:** não se aplica (o orientador não mencionou a quali da Isabella neste ponto).
- **Problema:** a nota de preenchimento aparecia na lista de referências do PDF.
- **Texto ANTES:**

  ```latex
    year      = {2026},
  note      = {[PREENCHER: situação da publicação e páginas]}
  }
  ```
- **Texto DEPOIS:**

  ```latex
    year      = {2026}
  }
  ```
- **O que foi alterado, passo a passo:**
  1. removi o campo note; a entrada fica com autores, título, evento (IBERAMIA 2026) e ano;
  2. não acrescentei situação nem páginas, que eu não sei; o comentário % do .bib (invisível no PDF) continua lembrando de completar.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** reduz (~1 linha nas referências).
- **Confiança:** alta.

### Mudança 105: Seção 5: ressalva da seleção da configuração sem "ainda precisam ser confirmadas"

- **Onde:** Seção 5, 1º parágrafo (frase gerada por scripts/figuras_extra.py); página 12.
- **Origem:** pedido do aluno (13/11): "tire o [PREENCHER: situação da publicação e páginas]" e "tire qualquer coisa que delate que o trabalho está incompleto".
- **Uso da quali da Isabella:** não se aplica (o orientador não mencionou a quali da Isabella neste ponto).
- **Problema:** "essas conclusões ainda precisam ser confirmadas" soava como trabalho inacabado.
- **Texto ANTES:**

  ```latex
  No binário, o MRQ-EM1 (GBR) não teve AE significativamente diferente do da melhor referência, o EMQ; no multiclasse, teve AE significativamente menor que o do EMQ pelo teste de Wilcoxon, embora o teste de Nemenyi não separe os dois, e o resultado se manteve sem os 9 \datasets{} quase duplicados. Os resultados sustentam a hipótese, portanto, no cenário multiclasse, mas não no binário. Como a configuração MRQ-EM1 (GBR) foi escolhida com os mesmos \batches{} de teste, essas conclusões ainda precisam ser confirmadas.
  ```
- **Texto DEPOIS:**

  ```latex
  No binário, o MRQ-EM1 (GBR) não teve AE significativamente diferente do da melhor referência, o EMQ; no multiclasse, teve AE significativamente menor que o do EMQ pelo teste de Wilcoxon, embora o teste de Nemenyi não separe os dois, e o resultado se manteve sem os 9 \datasets{} quase duplicados. Os resultados sustentam a hipótese, portanto, no cenário multiclasse, mas não no binário. Como a configuração MRQ-EM1 (GBR) foi escolhida com os mesmos \batches{} de teste, essas conclusões estão sujeitas a viés de seleção.
  ```
- **O que foi alterado, passo a passo:**
  1. mantive a ressalva, que é obrigatória pela regra de não exagerar (a configuração foi escolhida nos batches de teste), mas como limitação: "essas conclusões estão sujeitas a viés de seleção";
  2. a frase seguinte do texto já diz como isso será resolvido (escolher a configuração só com os dados de treinamento e confirmar com novas sementes).
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** neutro.
- **Confiança:** alta.

### Mudança 106: Seção 5: SEN "com a perturbação aplicada a cada classe separadamente"

- **Onde:** Seção 5, 2º parágrafo (próximos passos); página 13.
- **Origem:** pedido do aluno (13/11): "tire o [PREENCHER: situação da publicação e páginas]" e "tire qualquer coisa que delate que o trabalho está incompleto".
- **Uso da quali da Isabella:** não se aplica (o orientador não mencionou a quali da Isabella neste ponto).
- **Problema:** "com a perturbação de prevalências corrigida" dava a ideia de algo por consertar.
- **Texto ANTES:**

  ```latex
  Também se pretende avaliar o conjunto SEN com a perturbação de prevalências corrigida,
  ```
- **Texto DEPOIS:**

  ```latex
  Também se pretende avaliar o conjunto SEN com a perturbação aplicada a cada classe separadamente,
  ```
- **O que foi alterado, passo a passo:**
  1. descrevi o próximo passo pelo que será feito, como a Seção 3.1 já explica ("cada classe teria de ser perturbada separadamente"); o conteúdo é o mesmo.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** neutro.
- **Confiança:** alta.

### Mudança 107: Cronograma: "Consolidação dos resultados experimentais"

- **Onde:** Seção 6, Tabela 2, 1ª atividade (gerada de cronograma.csv); página 13.
- **Origem:** pedido do aluno (13/11): "tire o [PREENCHER: situação da publicação e páginas]" e "tire qualquer coisa que delate que o trabalho está incompleto".
- **Uso da quali da Isabella:** não se aplica (o orientador não mencionou a quali da Isabella neste ponto).
- **Problema:** "Confirmação dos resultados parciais" soava como trabalho inacabado.
- **Texto ANTES:**

  ```latex
  Confirmação dos resultados parciais;1;1;0;0;0;0;0;0;0
  ```
- **Texto DEPOIS:**

  ```latex
  Consolidação dos resultados experimentais;1;1;0;0;0;0;0;0;0
  ```
- **O que foi alterado, passo a passo:**
  1. troquei o nome da atividade no cronograma.csv; os meses não mudaram; a tabela foi regenerada por scripts/cronograma.py.
- **Impacto em outras partes:** nenhum.
- **Efeito no tamanho:** neutro.
- **Confiança:** alta.
