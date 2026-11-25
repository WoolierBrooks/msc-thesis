# Roteiro da qualificação: MRQ

30 slides principais, 3027 palavras, cerca de 27 min 12 s em ritmo calmo (cerca de 120 palavras por minuto). A normativa pede de 20 a 30 minutos. Os números vêm das macros geradas pelos scripts da quali.

## Roteiro, slide a slide

### 1. Capa  ·  48 s

Boa tarde a todos. Obrigado por estarem aqui, e obrigado à banca pela leitura do texto. Meu nome é Julio Cesar Riveros Cardus, sou mestrando do PGEEC, na Unioeste, e o meu orientador é o professor Willian Zalewski. Hoje vou apresentar o nosso projeto de pesquisa, o MRQ, que é um quantificador por regressão sobre metacaracterísticas da distribuição de escores. A figura à direita resume a ideia, porque mostra que, quando a proporção de positivos de um batch muda, a forma da distribuição dos escores muda junto.

### 2. A apresentação segue as seções do projeto  ·  27 s

A apresentação segue as seções do projeto, como pede a normativa da qualificação. Vamos começar pelo problema e pela hipótese, depois passar pela fundamentação teórica e pelos métodos, mostrar os resultados que já temos e terminar com as contribuições esperadas e o cronograma até a defesa.

### 3. Quantificar é estimar a proporção de cada classe  ·  54 s

A quantificação é a tarefa de aprendizado supervisionado que estima a prevalência, ou seja, a frequência relativa de cada classe, num conjunto de exemplos não rotulados, que chamamos de batch. Na classificação, o que interessa é o rótulo de cada exemplo. Já na quantificação, interessa a distribuição das classes no batch, e por isso a saída é um vetor de prevalências que soma um. A literatura traz vários exemplos, como a proporção de mensagens positivas sobre um produto numa rede social, a composição da fauna marinha a partir de imagens e o número de mosquitos transmissores de doenças capturados numa armadilha.

### 4. Classificar e contar erra quando a proporção das classes muda  ·  79 s

O caminho mais simples é classificar cada exemplo e contar os rótulos, o que chamamos de classificar e contar, ou CC. Só que ele falha quando a proporção das classes muda. Vamos a um exemplo. Imagine um classificador com noventa por cento de sensibilidade e noventa por cento de especificidade, ou seja, um bom classificador. Ele recebe mil exemplos, e só cinquenta são positivos, então a prevalência real é de cinco por cento. Se classificarmos cada exemplo e contarmos os positivos, vamos ter quarenta e cinco verdadeiros positivos, mas também noventa e cinco falsos positivos, que vêm da classe negativa. Com isso, a contagem dá cento e quarenta exemplos, ou catorze por cento, quase o triplo do valor real. O classificador é o mesmo. Apenas as proporções das classes mudaram. Isso é chamado de mudança na probabilidade a priori, e é por isso que contar as previsões não é suficiente.

### 5. Três constatações apontam para as características do batch  ·  64 s

Para corrigir esse viés, existem métodos que ajustam a contagem pelas taxas de acerto do classificador, métodos de máxima verossimilhança, como o EM, e métodos que comparam distribuições de escores. Mesmo assim, a literatura traz três constatações. A primeira é que o desempenho de um quantificador muda com o tamanho e a composição dos batches de teste. A segunda é que nenhum quantificador supera os demais em todos os datasets. E a terceira é que, nos quantificadores agregativos, aqueles que partem das predições de um classificador, o erro depende da distribuição dos escores e das hipóteses que cada método faz sobre ela. Juntas, elas indicam que, além da prevalência, as características de cada batch influenciam o resultado da quantificação.

### 6. Os trabalhos no nível do batch deixam uma lacuna  ·  69 s

Uma forma de explorar essas características é o meta-aprendizado no nível do batch. O MLQ, por exemplo, descreve cada batch por estatísticas dos atributos, mas usa essa descrição para recomendar o quantificador mais adequado, e não para estimar a prevalência. A QuaNet e a HistNetQ estimam a prevalência com redes neurais treinadas com batches de prevalência conhecida. Já o RQ segue uma estratégia de stacking, em que um regressor tenta ajustar as estimativas de um quantificador às prevalências reais. Só que nenhum desses trabalhos estima a prevalência diretamente a partir de metacaracterísticas explícitas da distribuição dos escores de cada batch, e é essa lacuna que o MRQ ocupa. No nosso trabalho anterior, o SMQ, usamos os momentos de escores sintéticos, enquanto aqui os batches vêm do próprio conjunto de treinamento.

### 7. Hipótese  ·  36 s

Daí vem a hipótese deste trabalho. Sob mudança na probabilidade a priori, a distribuição dos escores de um batch traz informação sobre a sua prevalência além da que os quantificadores já aproveitam. Se isso for verdade, dá para extrair essa informação com um regressor que aprende, a partir de batches amostrados do conjunto de treinamento, a relação entre as metacaracterísticas dessa distribuição e a prevalência.

### 8. O objetivo é propor e avaliar o MRQ  ·  54 s

Para testar essa hipótese, o objetivo geral é propor e avaliar o MRQ, um quantificador que aplica o meta-aprendizado no nível do batch. Cada batch é descrito por metacaracterísticas da distribuição dos escores, e um regressor multissaída estima o vetor de prevalências, tanto no cenário binário quanto no multiclasse. Os objetivos específicos são três. O primeiro é formalizar o MRQ. O segundo é definir conjuntos de metacaracterísticas, dos momentos dos escores até descritores derivados do algoritmo EM, e comparar regressores. E o terceiro é comparar o MRQ com quantificadores de referência, usando um protocolo pareado e testes estatísticos não paramétricos.

### 9. A avaliação usa muitos batches com prevalências diferentes  ·  74 s

Agora, a fundamentação. Para avaliar um quantificador, precisamos testá-lo em muitos batches com prevalências diferentes. No binário, usamos o protocolo de prevalência artificial, o APP, que fixa a prevalência da classe positiva em cada ponto de uma grade de zero a um, em passos de cinco centésimos. No multiclasse, uma grade no simplex teria pontos demais, e por isso usamos o protocolo de prevalência uniforme, o UPP, que sorteia os vetores de prevalência uniformemente no simplex. No triângulo, cada ponto é um batch, e quanto mais perto de um vértice, maior a prevalência daquela classe. Para medir o erro de cada estimativa, usamos o erro absoluto, que é a média das diferenças absolutas entre as prevalências estimadas e as reais. Ele é definido mesmo quando alguma prevalência é zero e está entre as medidas mais adequadas na análise axiomática de Sebastiani.

### 10. Os quantificadores de referência partem de um classificador  ·  64 s

Todos os quantificadores de referência são agregativos, ou seja, partem dos escores de um classificador. O CC conta as classes preditas, e o PCC calcula a média dos escores. O ACC e o PACC corrigem essas contagens pelas taxas de acerto do classificador, que são estimadas por validação cruzada. O EMQ estima a prevalência por máxima verossimilhança com o algoritmo EM, e o EMQ-BCTS acrescenta uma calibração com correção de viés. Já o DyS e o KDEy-ML procuram a mistura das distribuições de escores das classes que mais se parece com a do batch. Por fim, entram o FM, que esteve entre os melhores na comparação de Schumacher e colegas, e o PWK, que se baseia em vizinhos mais próximos.

### 11. O EMQ reajusta os escores à prevalência estimada  ·  45 s

O EM merece destaque, porque a estimativa dele vai ser uma das metacaracterísticas do MRQ. Ele parte das prevalências de treinamento, reajusta os escores de cada exemplo à prevalência estimada e recalcula a prevalência como a média desses escores, e repete isso até convergir. Sob mudança na probabilidade a priori, ele é consistente no sentido de Fisher. Mas ele supõe escores calibrados, e por isso Alexandari e colegas o combinaram com uma calibração com correção de viés, que aqui chamamos de EMQ-BCTS.

### 12. No meta-aprendizado, cada metaexemplo descreve uma tarefa  ·  86 s

No meta-aprendizado, um metamodelo aprende com a experiência acumulada ao aplicar algoritmos a várias tarefas. Cada metaexemplo descreve uma tarefa por metacaracterísticas e recebe um meta-alvo. No esquema clássico, o metaexemplo é um dataset, e o meta-alvo é o algoritmo recomendado. O MLQ, de Maletzke e colegas, já trabalha no nível do batch, mas descreve cada batch pelo tamanho, por estatísticas dos atributos e pela distância do DyS, e o meta-alvo continua sendo um quantificador recomendado. No MRQ, o metaexemplo também é um batch, só que as metacaracterísticas descrevem a distribuição dos escores, e o meta-alvo é o próprio vetor de prevalências. Há também o stacking, em que as predições de modelos de nível zero, feitas em exemplos que eles não viram no treinamento, passam a ser a entrada de um modelo de nível um. Nas configurações com a estimativa do EM, o MRQ faz algo parecido, porque usa a saída de um quantificador como entrada do regressor, junto com as outras metacaracterísticas.

### 13. O MRQ aprende com batches do próprio treinamento  ·  60 s

Agora, o método. O MRQ estima a prevalência em duas etapas. No treinamento, o classificador gera escores out-of-fold para os exemplos do conjunto de treinamento, por validação cruzada, para que esses escores se comportem como os de exemplos novos. Desses escores, sorteamos batches de quinhentos exemplos com prevalência conhecida. Cada batch vira um vetor de metacaracterísticas, e um regressor multissaída aprende a associar esses vetores às prevalências. Na aplicação, o batch de teste passa pelo classificador treinado com todo o conjunto e recebe a mesma descrição, e então o mesmo regressor dá a estimativa. Por fim, a saída é cortada no intervalo de zero a um e normalizada para somar um.

### 14. Três conjuntos de metacaracterísticas descrevem cada batch  ·  63 s

Definimos três conjuntos de metacaracterísticas, que dão nome às configurações. O 4MF tem a média, a variância, a assimetria e a curtose dos escores de cada classe, que são os mesmos descritores do SMQ. O EM1 tem a estimativa final do EM, o quanto ela se deslocou em relação às prevalências de treinamento e o número de iterações até a convergência. O SEN acrescenta à estimativa do EM a variação entre as duas metades do batch e uma perturbação das prevalências de treinamento, que acabou não tendo efeito na implementação avaliada. Cada conjunto foi combinado com três regressores, que são florestas aleatórias, árvores extremamente aleatorizadas e gradient boosting. Isso dá nove configurações, como a MRQ-EM1 com gradient boosting.

### 15. Todos os métodos recebem os mesmos batches de teste  ·  64 s

O protocolo experimental é pareado. No binário, usamos trinta datasets do repositório UCI, e no multiclasse, quarenta datasets, de três a cinquenta classes. Cada dataset é avaliado em trinta repetições, com uma partição estratificada de setenta por cento para treinamento e trinta para teste. A regressão logística é o classificador base de todos os métodos, com exceção do PWK, e assim as diferenças vêm do método de quantificação. Todos os métodos recebem os mesmos batches de teste, que são mil e oito no binário, pelo APP, e mil no multiclasse, pelo UPP, sempre com quinhentos exemplos. Os batches de treinamento do MRQ são sorteados com um gerador independente do usado no teste, então eles não repetem as prevalências do teste.

### 16. A análise separa a comparação principal da ablação  ·  60 s

Na análise, calculamos o erro absoluto de cada batch, a média em cada dataset e os ranks por dataset. Usamos o teste de Friedman, com a correção de Iman e Davenport, seguido do pós-teste de Nemenyi, que aparece no diagrama de diferença crítica. Como os pós-testes baseados em ranks médios dependem do conjunto comparado, também comparamos a melhor configuração com cada referência pelo teste de Wilcoxon, com correção de Holm. Na comparação principal entram duas das nove configurações, a de menor e a de maior rank médio, para mostrar a distância entre a melhor e a pior escolha. As nove são comparadas entre si à parte, numa ablação, para não inflar o resultado.

### 17. No binário, o MRQ-EM1 (GBR) empata com o EMQ  ·  58 s

Vamos aos resultados. No binário, a configuração MRQ-EM1 com gradient boosting teve o menor rank médio, dois vírgula sessenta e sete, contra três vírgula dois do EMQ, que foi a melhor referência. Só que essa diferença é menor que a diferença crítica, de dois vírgula quarenta e sete, e por isso o teste de Nemenyi não separa os dois. Na comparação pareada, cada um teve erro menor em quinze datasets, e o teste de Wilcoxon não indica diferença significativa. Contra as oito referências, a diferença foi significativa a favor do MRQ em seis e contra ele em nenhuma. Ou seja, no binário, o MRQ empata com o EMQ.

### 18. No multiclasse, o MRQ-EM1 (GBR) tem o menor erro  ·  63 s

No multiclasse, a mesma configuração teve rank médio de dois vírgula oito, contra três vírgula sessenta e cinco do EMQ, e o menor erro absoluto médio entre todos os métodos. O Nemenyi também não separa os dois. Mas, na comparação pareada, o MRQ teve erro menor em vinte e oito dos quarenta datasets, e o teste de Wilcoxon indica diferença significativa, com p ajustado menor que um milésimo. A diferença também foi significativa a favor do MRQ contra cada uma das oito referências. E, se retirarmos os nove datasets quase duplicados, restam trinta e um, e o resultado se mantém. O MRQ continua com erro significativamente menor que o da melhor referência, que passa a ser o EMQ-BCTS.

### 19. O MRQ-EM1 (GBR) nunca ficou abaixo da quinta posição  ·  32 s

Os ranks por dataset completam a leitura. No binário, o EMQ ficou em primeiro em mais datasets, nove contra quatro. Mesmo assim, o MRQ-EM1 tem o menor rank médio, porque nunca ficou abaixo da quinta posição, nem no binário, nem no multiclasse. Ou seja, a vantagem dele está mais na regularidade do que no número de vitórias.

### 20. Nos extremos de prevalência, o MRQ-EM1 (GBR) erra menos  ·  59 s

No binário, vale a pena olhar o erro por prevalência real. Cada caixa resume os trinta datasets numa prevalência, e os valores abaixo de zero indicam que o MRQ errou menos. Nas prevalências extremas, até dez ou a partir de noventa por cento, o erro médio do MRQ foi treze vírgula oito por cento menor que o do EMQ, enquanto na faixa central foi um vírgula dois por cento maior. A fração de datasets em que o MRQ erra menos vai de dezessete por cento, na prevalência zero, até oitenta por cento, na prevalência de cinco por cento. São diferenças descritivas, porque não aplicamos teste estatístico por faixa de prevalência.

### 21. Na ablação, EM1 e SEN ficam à frente do 4MF  ·  50 s

A ablação compara as nove configurações entre si. Nos dois cenários, os conjuntos que contêm a estimativa do EM, que são o EM1 e o SEN, tiveram rank médio menor que o 4MF, que tem só os momentos dos escores. No binário, o que mais pesou foi a escolha do conjunto de metacaracterísticas, e no multiclasse, a escolha do regressor, com vantagem do gradient boosting. A MRQ-EM1 com gradient boosting foi a melhor no binário. No multiclasse, ela ficou em terceiro, atrás da MRQ-SEN com gradient boosting, mas sem diferença significativa entre elas.

### 22. A estimativa do EM e a média acompanham a prevalência  ·  44 s

O que as metacaracterísticas capturam? Nesta figura, cada coluna é um dataset binário, de dificuldade crescente, e cada linha mostra uma metacaracterística em função da prevalência real. A estimativa do EM e a média dos escores crescem quase linearmente com a prevalência. Já a variância tem um máximo na faixa central, e um regressor baseado em árvores consegue aproveitar isso, enquanto uma correção linear não consegue. E, no dataset difícil, as curvas dos batches de treinamento e de teste se separam.

### 23. O MRQ funciona como um stacking no nível do batch  ·  58 s

Nos trinta datasets binários, a prevalência explica praticamente toda a variação da estimativa do EM e da média dos escores, e muito pouco da diferença entre as metades do batch. No regressor, a metacaracterística mais importante foi a média dos escores no 4MF e a estimativa do EM no EM1 e no SEN, com importância de zero vírgula noventa e três no EM1 e de um no SEN. Isso mostra como o MRQ funciona nas melhores configurações. O regressor parte da estimativa do EM e a combina com as outras metacaracterísticas do batch, e é por isso que dizemos que ele funciona como um stacking no nível do batch.

### 24. Os resultados parciais têm limitações  ·  46 s

Esses resultados têm limitações. O protocolo cobre apenas a mudança na probabilidade a priori, e todos os métodos usam a regressão logística como classificador base. Os conjuntos de referência diferem entre os cenários, e o FM teve o pior rank médio, ao contrário do que relatam Schumacher e colegas. Além disso, a configuração principal foi escolhida com os mesmos batches de teste, o que é um viés de seleção a favor do MRQ. E a perturbação do SEN não teve efeito na implementação avaliada.

### 25. A hipótese se sustenta no multiclasse, mas não no binário  ·  46 s

Voltando à hipótese. No binário, o MRQ-EM1 não teve erro significativamente diferente do da melhor referência, o EMQ. No multiclasse, ele teve erro significativamente menor que o do EMQ pelo teste de Wilcoxon, embora o Nemenyi não separe os dois, e esse resultado se manteve sem os datasets quase duplicados. Portanto, os resultados sustentam a hipótese no cenário multiclasse, mas não no binário. E, como a configuração foi escolhida com os mesmos batches de teste, essas conclusões estão sujeitas a viés de seleção.

### 26. Os três objetivos específicos já têm resultados  ·  38 s

Quanto aos objetivos específicos, o MRQ já está formalizado, os três conjuntos de metacaracterísticas e os três regressores foram comparados na ablação, e a comparação com as referências foi feita nos dois cenários, com protocolo pareado. O que falta é dar validade a essas escolhas. Para isso, precisamos escolher a configuração só com dados de treinamento, testar regressores de outras famílias e confirmar os resultados com novas sementes.

### 27. Os próximos passos começam pelo viés de seleção  ·  60 s

Por isso, o primeiro dos próximos passos é escolher a configuração do MRQ só com os dados de treinamento e confirmar os resultados com novas sementes. Depois, queremos estudar quais metacaracterísticas e quais regressores determinam o desempenho, incluindo regressores de outras famílias, e entender em que condições o MRQ reduz ou aumenta o erro, olhando para a prevalência real, para a dificuldade do dataset e para o desajuste entre os batches de treinamento e de teste. Também pretendemos avaliar o SEN com a perturbação aplicada a cada classe, medir o custo computacional e ver como o MRQ reage ao tamanho do batch, ao número de batches de treinamento e ao classificador base.

### 28. Três contribuições são esperadas  ·  48 s

Esperamos três contribuições. A primeira é um quantificador formulado como regressão no nível do batch sobre metacaracterísticas da distribuição de escores, treinado só com batches do conjunto de treinamento e com regressores de uso corrente. A segunda é uma avaliação experimental frente a quantificadores clássicos e recentes, nos cenários binário e multiclasse, com protocolo pareado e testes estatísticos. E a terceira são evidências sobre quais metacaracterísticas e regressores determinam o desempenho, incluindo o papel da estimativa do EM. Também está prevista a submissão de pelo menos um artigo.

### 29. O cronograma leva à defesa até 25/07/2027  ·  39 s

O cronograma distribui as atividades até a defesa, que tem como prazo vinte e cinco de julho de dois mil e vinte e sete. Até dezembro, esperamos consolidar os resultados experimentais. A revisão bibliográfica segue até maio, e o estudo dos próximos passos, até fevereiro. Entre janeiro e março, pretendemos escrever e submeter o artigo, de fevereiro a junho, escrever a dissertação, e entre junho e julho, preparar a defesa.

### 30. Considerações finais  ·  44 s

Para concluir, o MRQ estima a prevalência por regressão no nível do batch, sobre metacaracterísticas da distribuição dos escores, usando batches do próprio treinamento. A estimativa do EM é a metacaracterística que mais pesa, e por isso o MRQ funciona como um stacking no nível do batch. A hipótese se sustenta no multiclasse, mas não no binário, e o próximo passo é escolher a configuração só com dados de treinamento. Obrigado, e fico à disposição para as perguntas da banca.

## Slides de reserva (para a arguição)

- **A1. Tabela 1: AE médio e rank médio por método**: Se pedirem os números exatos de cada método nos dois cenários.
- **A2. Wilcoxon: MRQ-EM1 (GBR) contra cada referência**: Se perguntarem sobre a significância par a par e a correção de Holm.
- **A3. Ablação: as nove configurações**: Se perguntarem por uma configuração específica, como a MRQ-SEN (GBR).
- **A4. Número de classes e dificuldade do dataset**: Se perguntarem se o desempenho depende do número de classes ou da dificuldade.
- **A5. Por que a perturbação do SEN não teve efeito**: Se pedirem para explicar o defeito da perturbação.
- **A6. Desajuste entre batches de treinamento e de teste**: Se perguntarem quando o MRQ erra mais que o EMQ.
- **A7. Equações de CC, PCC e ACC**: Se pedirem a formulação dos métodos de contagem.
- **A8. Implementação e ambiente**: Se perguntarem sobre bibliotecas, máquina e reprodutibilidade.

## Perguntas prováveis

Frases-ponte:

- *Obrigado pela pergunta.* (Ganha dois segundos e acalma.)
- *Se eu entendi bem, a pergunta é se…, certo?* (Repita a pergunta com suas palavras; confirma o entendimento.)
- *Esse ponto está no texto, na seção…* (Mostra domínio do documento.)
- *É um ponto justo. No trabalho atual, isso ainda não foi avaliado, e está nos próximos passos.* (Para limitações reais; não invente resultado.)
- *Não tenho esse número de cabeça, mas posso enviá-lo depois.* (Nunca invente um número.)
- *Resumindo, …* (Para fechar uma resposta que ficou longa.)

### Muito prováveis

**O regressor não acaba aprendendo as prevalências exatas usadas no teste?**

> Não. Os batches de treinamento do MRQ são sorteados com um gerador independente do usado no teste. No binário, a prevalência é sorteada uniformemente entre zero e um, e não na grade do APP, e no multiclasse usamos outro UPP, com outra semente. Assim, o regressor não vê as prevalências exatas dos batches de teste.

Nota: Seção 3.2 do texto. Se insistirem: uma versão anterior do experimento usava a mesma semente nos dois sorteios; isso foi corrigido, e os resultados da quali já são da versão corrigida (exp_056).

**Onde está o meta-aprendizado? Se a estimativa do EM tem importância perto de um, o MRQ não é só uma recalibração do EM?**

> Em boa parte, sim. Nas melhores configurações, o regressor parte da estimativa do EM e a corrige com as outras metacaracterísticas, aprendendo com batches do próprio treinamento. O meta-aprendizado está na descrição de cada batch por metacaracterísticas e no uso da saída de um quantificador como entrada do regressor, como no stacking. Separar o ganho do regressor do ganho do EM é justamente um dos próximos passos, quando formos estudar quais metacaracterísticas determinam o desempenho.

Nota: Importância no RF: estimativa do EM 0,93 no EM1 e 1,00 no SEN. Formalmente, aprender com batches é uma regressão sobre distribuições (Szabó et al., 2016). Uma comparação útil seria uma correção simples da estimativa do EM: proponha ao orientador antes de prometer.

**Como a configuração principal foi escolhida? Isso não favorece o MRQ?**

> Foi a de menor rank médio entre as nove, na média dos dois cenários, e a escolha usou os mesmos batches de teste. Isso é um viés de seleção a favor do MRQ, e nós declaramos isso no texto. Por isso, o primeiro dos próximos passos é escolher a configuração só com dados de treinamento e confirmar os resultados com novas sementes.

Nota: Seções 3.2, 4 e 5. Não discuta: concorde e mostre o plano.

**No multiclasse, o Nemenyi não separa o MRQ do EMQ, mas o Wilcoxon separa. Qual dos dois vale?**

> Os dois valem, mas respondem a perguntas diferentes. O Nemenyi compara todos os métodos ao mesmo tempo pelos ranks médios e é conservador, além de depender do conjunto de métodos comparados. Já o Wilcoxon compara pares, com a correção de Holm para as oito comparações. Por isso relatamos os dois. Pelo Wilcoxon, o MRQ tem erro menor que o do EMQ, e pelo Nemenyi, a diferença não é significativa.

Nota: Benavoli et al. (2016) mostram a dependência do pós-teste em relação ao conjunto comparado. O Wilcoxon vale para cada par e não ordena os métodos entre si.

**No binário a hipótese não se confirmou. Isso não enfraquece o trabalho?**

> É um resultado, e não uma falha. No binário, o EMQ já é muito forte, porque é consistente sob mudança na probabilidade a priori, e o MRQ empata com ele. A vantagem aparece no multiclasse. O próximo passo é entender em que condições o MRQ reduz ou aumenta o erro, relacionando o desempenho à prevalência real, à dificuldade do dataset e ao desajuste entre os batches.

Nota: Binário: 15 vitórias e 15 derrotas contra o EMQ; p ajustado = 0,382.

**Há datasets quase duplicados no multiclasse. O resultado não depende deles?**

> Testamos isso. Retirando os nove datasets quase duplicados, que são versões de digits, letter, fashion-mnist e das avaliações da Amazon, restam trinta e um. Neles, o MRQ-EM1 com gradient boosting teve rank médio de dois vírgula trinta e cinco, a melhor referência passou a ser o EMQ-BCTS, e a diferença continuou significativa pelo Wilcoxon.

Nota: Sem as duplicatas: rank 2,35 contra 3,00 do EMQ-BCTS; p ajustado = 0,0117.

**O desempenho do MRQ depende do número de classes?**

> Não encontramos associação. A correlação de Spearman entre o número de classes e a razão entre o erro do MRQ e o do EMQ foi de menos zero vírgula dezessete, sem significância, e continua sem significância quando tiramos os datasets quase duplicados.

Nota: Spearman -0.17 (p = 0.302); sem duplicatas -0.29 (p = 0.115). O erro absoluto bruto cai com o número de classes para todos os métodos, porque é uma média sobre as classes; por isso a comparação usa ranks por dataset.

**Na figura por prevalência, a vantagem do MRQ vem só das prevalências extremas?**

> A vantagem relativa é maior perto de zero e de um. Nas prevalências extremas, o erro médio foi treze vírgula oito por cento menor que o do EMQ, e na faixa central foi um vírgula dois por cento maior. Mas isso é descritivo, sem teste por faixa. E, exatamente na prevalência zero, o MRQ erra menos em só dezessete por cento dos datasets.

Nota: O orientador avisou que essa figura vai gerar perguntas. Leia o gráfico em voz alta: abaixo de zero, o MRQ erra menos; o número acima de cada caixa é a porcentagem de datasets em que ele erra menos.

**Por que a perturbação do SEN não teve efeito?**

> Foi um defeito de implementação. A perturbação multiplicava as prevalências de treinamento de todas as classes pelo mesmo fator e depois as normalizava para somar um, o que as devolvia aos valores originais. Por exemplo, zero vírgula três e zero vírgula sete, aumentados em dez por cento, viram zero vírgula trinta e três e zero vírgula setenta e sete, e, divididos pela soma, voltam a zero vírgula três e zero vírgula sete. Na prática, o SEN é a estimativa do EM mais a variação entre as metades do batch. A correção, que perturba cada classe separadamente, está nos próximos passos.

Nota: Seção 3.1 e Apêndice D. Está também no slide de reserva A5.

**Qual a diferença entre o MRQ e o seu trabalho anterior, o SMQ?**

> O SMQ aprende com distribuições de escores sintéticas e descreve cada batch pelos quatro momentos dos escores. Já o MRQ aprende com batches sorteados do próprio conjunto de treinamento, com escores out-of-fold, e acrescenta descritores derivados do EM. O conjunto 4MF do MRQ usa exatamente os descritores do SMQ, o que permite comparar as duas ideias.

Nota: Seção 2.3 do texto. Descreva o método do SMQ, mas evite citar os números de resultado do artigo do IBERAMIA até resolver a questão da codificação dos rótulos que encontramos no exp_040.

**O que quer dizer que o erro depende das hipóteses que cada método faz sobre a distribuição dos escores?**

> Cada quantificador agregativo transforma os escores em prevalência de um jeito, e cada jeito supõe alguma coisa sobre esses escores. O ACC e o PACC supõem que as taxas de acerto do classificador, estimadas no treinamento por validação cruzada, continuam valendo no batch de teste. O EM supõe que os escores são probabilidades calibradas, e foi por isso que Alexandari e colegas o combinaram com uma calibração. Já o DyS e o KDEy supõem que os escores do batch são uma mistura das distribuições de cada classe vistas no treinamento, e dependem de como essas distribuições são representadas, por histogramas ou por densidades. Então, com os mesmos escores, um método pode errar pouco e outro errar muito, conforme as suposições dele valham ou não para aqueles escores.

Nota: Slide 5, constatação (iii), e Seção 2.2 do texto. Exemplos para dar se pedirem: a correção do ACC divide por tpr − fpr (Equação 2), então um classificador fraco amplifica o erro; o EM com escores mal calibrados (Alexandari et al., 2020); histogramas que, no multiclasse, perdem a informação conjunta entre as classes, o que levou o KDEy-ML a usar densidades (Moreo et al., 2025). Se perguntarem qual é a hipótese do MRQ: que os batches de treinamento, com escores out-of-fold, se parecem com os de teste (o desajuste está no slide A6).

### Prováveis

**Por que a regressão logística como classificador base?**

> Para que as diferenças venham do método de quantificação. Todos os métodos, com exceção do PWK, usam o mesmo classificador e os mesmos escores. A regressão logística é um classificador de uso corrente e produz probabilidades, que os métodos probabilísticos e o EM usam. Avaliar outros classificadores base está nos próximos passos, na análise de sensibilidade.

Nota: Seção 3.2. A sensibilidade ao classificador base está na Seção 5.

**Por que usar só o erro absoluto?**

> Porque é a medida mais usada na literatura, e na análise axiomática de Sebastiani, o erro absoluto e o erro absoluto relativo se destacam como as mais adequadas. Além disso, o erro absoluto é definido em batches com prevalência zero ou um, que aparecem no APP, enquanto o erro relativo não é definido quando a prevalência real é zero, e a divergência de Kullback-Leibler não é definida quando a estimada é zero e a real não.

Nota: Seção 2.1 (Equação 3).

**Por que comparar só duas das nove configurações com as referências?**

> Porque, com as nove no mesmo ranking, as referências perderiam posições para variantes de um mesmo modelo, e o resultado do MRQ ficaria inflado. Incluímos a melhor e a pior configuração para mostrar a distância entre a melhor e a pior escolha, e comparamos as nove entre si numa ablação à parte.

Nota: A pior configuração, MRQ-4MF (RF), ficou atrás de 4 das 8 referências no binário e de 3 no multiclasse.

**Por que usar escores out-of-fold nos batches de treinamento?**

> Porque os escores de um classificador nos próprios exemplos de treinamento são otimistas, afinal ele já viu esses exemplos. Com a validação cruzada, cada exemplo recebe o escore de um modelo que não o viu, e então os batches de treinamento se parecem com os batches de teste. Para os batches de teste, o classificador é treinado com todo o conjunto de treinamento.

Nota: Até 5 partições (Seção 3.1).

**Por que o FM ficou em último, se Schumacher e colegas o colocam entre os melhores?**

> Ainda não sabemos explicar. Pode ser a implementação ou a configuração usada na biblioteca. Declaramos isso como limitação no texto, e a verificação está entre os próximos passos de consolidação dos resultados.

Nota: Seção 4.5 (limitações).

**Por que batches de quinhentos exemplos? E se o tamanho do batch mudar?**

> Quinhentos é o tamanho dos batches de teste, e os batches de treinamento do MRQ seguem o mesmo tamanho. A literatura mostra que o tamanho do batch afeta o desempenho dos quantificadores, então a sensibilidade do MRQ ao tamanho do batch e ao número de batches de treinamento está nos próximos passos.

Nota: Maletzke et al. (2020) mostram a importância do tamanho do batch de teste.

**Por que o gradient boosting foi melhor que as florestas no multiclasse?**

> O resultado da ablação mostra que, no multiclasse, a escolha do regressor pesou mais que a do conjunto de metacaracterísticas, com vantagem do gradient boosting, que é ajustado separadamente para cada classe. Ainda não temos uma explicação testada, e estudar quais regressores determinam o desempenho, incluindo outras famílias, é um dos próximos passos.

Nota: Rank médio por regressor no multiclasse: RF 6,75, ET 4,26, GBR 3,99.

**Como o MRQ garante que as prevalências somem um?**

> A saída do regressor é cortada no intervalo de zero a um e normalizada pela soma, como na Equação 7. Se todas as saídas forem zero, usamos a distribuição uniforme. Assim, a estimativa fica sempre no simplex.

Nota: Seção 3.1, Equação 7.

**Por que não comparou com métodos não agregativos, como a HistNetQ?**

> Porque a comparação avalia formas de estimar a prevalência a partir das predições de um mesmo classificador. O MRQ é agregativo, como todas as referências, e a HistNetQ não parte das predições de um classificador, por isso ficou fora dessa comparação.

Nota: Seção 3.2.

**Por que o EMQ é uma referência tão difícil de superar?**

> Porque, sob mudança na probabilidade a priori, o EM é consistente no sentido de Fisher, ou seja, com escores calibrados, ele converge para a prevalência correta. E esse é exatamente o cenário deste trabalho. Não por acaso, a estimativa do EM é a metacaracterística que o MRQ mais usa.

Nota: Tasche (2017); Alexandari et al. (2020).

**E se a mudança não for na probabilidade a priori?**

> Não avaliamos esse caso. O protocolo cobre apenas a mudança na probabilidade a priori, que é a hipótese dos métodos de referência. Sob mudança de covariáveis ou de conceito, esses métodos podem falhar, e o MRQ também. Isso está declarado como limitação.

Nota: Seção 2.1 e limitações.

### Difíceis

**Qual é o custo computacional do MRQ?**

> Ainda não medimos de forma sistemática. O treinamento exige gerar escores out-of-fold, sortear cerca de mil batches, extrair as metacaracterísticas, o que inclui rodar o EM em cada batch, e ajustar o regressor. Na aplicação, o custo é o de uma rodada do EM mais uma predição do regressor. Medir o custo está nos próximos passos.

Nota: Seção 5.

**Quais regressores de outras famílias você pretende testar?**

> A ideia é sair das árvores, por exemplo com modelos lineares regularizados ou redes neurais pequenas, para ver se o ganho vem da estimativa do EM ou do regressor. A lista ainda vai ser definida com o orientador.

Nota: Decisão científica: proponha, não prometa.

**De onde vêm os dezesseis datasets externos do multiclasse?**

> Foram cedidos por um pesquisador da área de quantificação, e sete deles são identificados pelo número do repositório OpenML. Os outros vinte e quatro vêm do QuaPy.

Nota: Seção 3.2.

**Qual é a contribuição original do trabalho?**

> É um quantificador que estima a prevalência por regressão no nível do batch, sobre metacaracterísticas explícitas da distribuição dos escores, treinado só com batches do próprio conjunto de treinamento. Junto com ele, vêm uma avaliação pareada nos cenários binário e multiclasse e evidências sobre o papel da estimativa do EM.

Nota: Seção 5.

**O cronograma é realista até julho de 2027?**

> Acreditamos que sim. Os experimentos principais já estão prontos, e o que falta é consolidá-los com a configuração escolhida só no treinamento, o que cabe até dezembro. A partir de janeiro, o foco passa para o artigo e a dissertação, com a defesa até vinte e cinco de julho de dois mil e vinte e sete.

Nota: Seção 6, Tabela 2.

**Por que a quantificação é relevante, se basta classificar bem?**

> Porque mesmo um bom classificador produz contagens enviesadas quando a proporção das classes muda, como no exemplo do slide, em que a contagem quase triplica a prevalência real. Em muitas aplicações, o que interessa é só o total, como em pesquisas de opinião, epidemiologia e ecologia, e não o rótulo de cada exemplo.

Nota: Seção 1 e o exemplo do slide 4.

## Números para saber de cor

- **Quantos datasets em cada cenário?** Binário: 30 (UCI, via QuaPy). Multiclasse: 40 (24 do QuaPy e 16 externos, 7 do OpenML), de 3 a 50 classes.
- **Repetições e partição?** 30 repetições; partição estratificada 70/30, semente 42 + r.
- **Batches de teste?** Binário: APP, 21 prevalências × 48 = 1008 batches. Multiclasse: UPP, 1000 batches. Sempre 500 exemplos.
- **Batches de treinamento do MRQ?** Binário: 1008, prevalência uniforme em [0, 1]. Multiclasse: 1000 do UPP, outra semente. Gerador independente do teste.
- **Regressores e hiperparâmetros?** RF e ET: 300 árvores, mínimo de 2 exemplos por folha. GBR: 200 estágios, um modelo por classe.
- **Binário: ranks médios principais?** MRQ-EM1 (GBR) 2,67; EMQ 3,20; CD = 2,47.
- **Binário: comparação pareada com o EMQ?** 15 vitórias e 15 derrotas; Wilcoxon-Holm p = 0,382 (não significativo).
- **Multiclasse: ranks médios principais?** MRQ-EM1 (GBR) 2,80; EMQ 3,65; CD = 2,14.
- **Multiclasse: comparação pareada com o EMQ?** 28 vitórias e 12 derrotas; Wilcoxon-Holm p < 0,001 (significativo).
- **Multiclasse sem os datasets quase duplicados?** 31 datasets; MRQ-EM1 (GBR) 2,35; melhor referência EMQ-BCTS 3,00; p = 0,0117.
- **AE médio da configuração principal e do EMQ?** Binário: 0,0428 × 0,0450. Multiclasse: 0,0281 × 0,0336.
- **Erro por prevalência (binário)?** Extremos: 0,0332 × 0,0385 (13,8% menor). Centro: 0,0483 × 0,0477 (1,2% maior).
- **Ablação: rank médio por conjunto?** Binário: 4MF 7,53, EM1 3,90, SEN 3,57. Multiclasse: 4MF 5,48, EM1 4,49, SEN 5,03.
- **Ablação: rank médio por regressor?** Binário: RF 5,12, ET 5,47, GBR 4,41. Multiclasse: RF 6,75, ET 4,26, GBR 3,99.
- **Importância no RF da metacaracterística principal?** 4MF: média dos escores 0,61. EM1: estimativa do EM 0,93. SEN: estimativa do EM 1,00.
- **Prazo da defesa?** 25/07/2027.

## Conceitos

- **O que é quantificação?** Estimar a prevalência de cada classe em um batch de exemplos não rotulados; a saída é um vetor no simplex (valores não negativos que somam 1).
- **Mudança na probabilidade a priori?** P_te(y) ≠ P_tr(y), com P_te(x | y) = P_tr(x | y): muda a proporção das classes, não a distribuição dos atributos dentro de cada classe.
- **Mudança de covariáveis e de conceito?** Covariáveis: muda P(x) e se mantém P(y | x). Conceito: muda a relação entre atributos e classes. O trabalho avalia só a mudança na probabilidade a priori.
- **Por que o CC é enviesado?** A contagem é TPR·p + FPR·(1 − p): os falsos positivos da classe maior inflam a menor (5% vira 14% no exemplo).
- **ACC e PACC?** Corrigem CC e PCC pelas taxas de acerto do classificador (tpr e fpr), estimadas por validação cruzada; no multiclasse, resolvem um sistema linear com a matriz de confusão.
- **EMQ?** Algoritmo EM de Saerens et al. (2002): parte das prevalências de treinamento, reajusta os escores à prevalência estimada e recalcula a média até convergir.
- **EMQ-BCTS?** EM combinado à calibração com correção de viés (bias-corrected temperature scaling) de Alexandari et al. (2020).
- **DyS e KDEy-ML?** Correspondência de distribuições: procuram a mistura das distribuições de escores das classes mais parecida com a do batch; o KDEy-ML usa densidades multivariadas por núcleos e máxima verossimilhança.
- **APP e UPP?** APP: prevalência da classe positiva fixada numa grade (0; 0,05; …; 1). UPP: vetores de prevalência sorteados uniformemente no simplex.
- **Erro absoluto (AE)?** Média, sobre as classes, das diferenças absolutas entre a prevalência estimada e a real; definido mesmo com prevalência 0 ou 1.
- **Teste de Friedman e correção de Iman-Davenport?** Friedman: compara os ranks médios de vários métodos em vários datasets (hipótese nula: desempenho equivalente). Iman-Davenport: versão com distribuição F, menos conservadora.
- **Nemenyi e diferença crítica?** Pós-teste: dois métodos diferem se a diferença de rank médio supera a diferença crítica (CD); no diagrama, barras unem métodos que o teste não distingue.
- **Wilcoxon com correção de Holm?** Teste pareado de postos sinalizados entre dois métodos, um valor por dataset; Holm corrige para as várias comparações. Vale para cada par; não ordena os métodos.
- **Meta-aprendizado: metaexemplo, metacaracterística, meta-alvo?** Metaexemplo descreve uma tarefa; metacaracterísticas são medidas dessa tarefa; meta-alvo é o que o metamodelo prevê. No MRQ: batch, medidas dos escores, vetor de prevalências.
- **Stacking?** As predições de modelos de nível 0, feitas em exemplos que eles não viram, são a entrada de um modelo de nível 1 (Wolpert, 1992).
- **Escores out-of-fold?** Escores obtidos por validação cruzada: cada exemplo recebe o escore de um modelo que não o viu no treinamento.
- **Conjuntos 4MF, EM1 e SEN?** 4MF: média, variância, assimetria e curtose dos escores de cada classe (4c). EM1: estimativa do EM, deslocamento em relação ao treino e iterações (c + 2). SEN: EM + variação entre metades + perturbações (7c + 3; perturbação sem efeito).
- **Viés de seleção, aqui?** A configuração principal foi escolhida com os mesmos batches de teste usados para avaliá-la; o próximo passo é escolher só com dados de treinamento.
