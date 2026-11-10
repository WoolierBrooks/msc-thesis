# Guia de escrita sem cara de IA

Este guia junta o que cinco estudos acadêmicos (2024–2025) e o guia de sinais de IA da Wikipédia descobriram sobre os padrões que denunciam texto gerado por modelos de linguagem. Ele serve como referência para revisar textos e como instrução para o Claude nos seus projetos. A seção 10 tem uma versão curta para colar nas instruções do projeto.

Os próprios autores fazem um aviso que vale repetir: nenhum desses sinais prova nada sozinho. Gente escreve assim também. A lista existe para melhorar o texto, e texto específico e bem editado perde a cara de IA como consequência.

## As fontes

| Fonte | O que analisou | O que traz para este guia |
|---|---|---|
| Russell, Karpinska e Iyyer (ACL 2025) | 300 artigos de não ficção em inglês, julgados por leitores contratados; os mais precisos eram os que usam IA com frequência para escrever | As pistas que esses leitores usam. Votando juntos, cinco deles erraram só 1 dos 300 artigos |
| Wikipédia, "Signs of AI writing" (WikiProject AI Cleanup) | Milhares de rascunhos e edições suspeitas | Catálogo de padrões de conteúdo, linguagem, estilo e formatação |
| Kobak et al. (Science Advances, 2025) | 15,1 milhões de resumos do PubMed, de 2010 a 2024 | As palavras cuja frequência disparou depois do ChatGPT |
| Liang et al. (ICML 2024) | Pareceres de conferências de IA antes e depois do ChatGPT | Adjetivos marcadores e o que acontece quando a IA infla um texto |
| Reinhart et al. (PNAS, 2025) | Textos humanos e de LLMs escritos a partir dos mesmos trechos iniciais | Diferenças de gramática e de registro |
| Chakrabarty, Laban e Wu (2025) | 1.057 parágrafos gerados por IA e editados por 18 escritores profissionais | Sete categorias de vício e como editá-las |

## 1. Por que a IA soa como IA

- Modelos treinados para seguir instruções escrevem num estilo denso, carregado de substantivos, e repetem esse estilo em qualquer gênero. Esse treinamento afasta o texto do jeito humano de escrever, e modelos maiores não resolvem a diferença. [Reinhart]
- O modelo escolhe a continuação mais provável, e clichê é provável por definição. No estudo de Chakrabarty, os textos vieram cheios de clichês mesmo com o prompt pedindo para evitá-los. [Chakrabarty]
- O resultado tende ao genérico: pouco detalhe concreto, poucas referências, os mesmos tópicos de sempre. Textos com mais influência de IA ficam parecidos entre si. [Liang, Chakrabarty]
- Leitores experientes reparam primeiro no vocabulário, mas também percebem falta de originalidade, citações artificiais e explicação demais. [Russell]

Na prática, o que mais funciona é dar ao texto o que o modelo não tem (fatos, detalhes, opinião, experiência) e editar com critério. Trocar palavras da lista é a camada mais rasa.

### Um exemplo

Antes:

> Em um cenário cada vez mais competitivo, a empresa se configura como um verdadeiro divisor de águas no setor, reforçando seu compromisso com a inovação. Mais do que vender produtos, trata-se de transformar vidas. Com soluções robustas, abrangentes e sustentáveis, a marca segue firme rumo a um futuro promissor.

Depois (com dados fictícios):

> A empresa vende bombas de calor para casas no Sul. Em 2025 instalou 3.200 unidades, o dobro do ano anterior, e reduziu o prazo de instalação de três semanas para cinco dias.

O "antes" acumula quase tudo deste guia: abertura genérica, "se configura como", palavra de efeito, cauda de gerúndio, paralelismo negativo, trio de adjetivos e otimismo no fim. O "depois" só existe porque alguém forneceu os fatos.

## 2. Vocabulário

### 2.1 O que os estudos mediram (em inglês)

| Fonte | Palavras e expressões | Dado |
|---|---|---|
| Kobak | delve(s), underscore(s), showcasing; entre as frequentes, potential, findings, crucial | Em 2024, "delves" apareceu 28 vezes mais que o esperado; "underscores", 13,8 vezes; "showcasing", 10,7 |
| Kobak | across, additionally, comprehensive, crucial, enhancing, exhibited, insights, notably, particularly, within | Conjunto de 10 palavras comuns usado para estimar o uso de IA |
| Kobak | align, amidst, bolster, burgeoning, commendable, compelling, elucidate, encompass, endeavor, enduring, foster, garner, groundbreaking, harness, imperative, interplay, intricate, invaluable, leverage, meticulous, multifaceted, noteworthy, nuanced, pave, pivotal, poised, realm, remarkable, renowned, seamless, showcase, streamline, transformative, uncharted, unparalleled, unravel, unveil | Amostra das 291 palavras raras em excesso em 2024. Das palavras de estilo em excesso naquele ano, 66% eram verbos |
| Liang | commendable, meticulous, intricate | Ficaram 9,8, 34,7 e 11,2 vezes mais prováveis numa frase dos pareceres do ICLR 2024 |
| Reinhart | camaraderie, tapestry, intricate, palpable, underscore, unspoken, amidst, solace, fleeting, unravel, grapple, vibrant | Várias são usadas pelo GPT-4o a mais de 100 vezes a taxa humana; "tapestry" estava em 23% dos textos dele e "amidst" em 27% |
| Russell | vibrant, crucial, significantly, testament, delve, tapestry | As pistas de vocabulário mais citadas pelos especialistas. Humanos repetem "says"; a IA alterna "notes" e "explains" |
| Wikipédia | additionally, testament, landscape, showcasing, pivotal, underscore, foster, enhance, moreover, furthermore; "stands as a testament", "plays a vital role", "a pivotal moment", "rich cultural heritage", "nestled" | Vocabulário e fórmulas recorrentes nos rascunhos gerados por IA |
| Chakrabarty | unspoken, weight of, sense of, mix of, "the air was thick", "hung in the air", "eyes darting", "a pang of", "a flicker of" | "Unspoken" apareceu em cerca de 15% dos parágrafos gerados; as outras expressões são raras nos textos humanos de referência |

### 2.2 Equivalentes em português

Os estudos mediram textos em inglês. Esta tabela é uma adaptação, sem medição por trás: mostra as formas que os mesmos vícios costumam assumir em português. Use como lista de atenção, não de proibição.

| Em inglês | Em português, desconfie de | Costuma funcionar melhor |
|---|---|---|
| delve into | mergulhar em, adentrar, debruçar-se sobre | analisar, examinar, ou entrar direto no assunto |
| underscore, highlight | ressaltar, sublinhar, evidenciar | mostrar, ou cortar a frase |
| showcase | evidenciar, exibir, demonstrar | mostrar |
| crucial, pivotal, vital | crucial, fundamental, essencial, vital, divisor de águas | importante, ou dizer qual é a consequência |
| testament to | é um testemunho de, é a prova viva de | mostra que |
| tapestry | tapeçaria, mosaico, teia, caldeirão cultural | nomear as partes |
| landscape, realm | cenário, panorama, universo, âmbito | o nome do setor ou do lugar |
| foster, enhance, leverage | fomentar, potencializar, alavancar, impulsionar | aumentar, melhorar, usar |
| seamless, robust, comprehensive | fluido, sem atritos, robusto, abrangente | dizer o que funciona e como |
| intricate, nuanced, multifaceted | intrincado, complexo, cheio de nuances, multifacetado | dizer quais são as partes |
| vibrant, rich cultural heritage | vibrante, rica herança cultural | um fato concreto sobre o lugar |
| meticulous, commendable | meticuloso, louvável | o que exatamente foi bem feito |
| additionally, moreover | além disso, ademais, adicionalmente | "e", "também", ou nada |
| notably, it's important to note | vale destacar, é importante notar, cabe ressaltar | dizer a coisa |
| unspoken, palpable | não dito, silencioso, palpável | o gesto ou a fala que mostra isso |
| a sense of, the weight of, a mix of X and Y | uma sensação de, o peso de, uma mistura de X e Y | mostrar a emoção pelo que a pessoa faz |

### 2.3 Como usar essas listas

- O que pesa é densidade e encaixe. Um "crucial" bem colocado passa despercebido; três no mesmo parágrafo chamam atenção. A mesma palavra de efeito voltando ao longo do texto é um sinal mais forte que uma ocorrência isolada.
- No estudo de Russell, leitores sem prática tomavam qualquer palavra rara por sinal de IA e erravam muito. Os experientes conheciam o conjunto específico de palavras gastas. Vocabulário rico continua permitido.
- Até os especialistas erravam quando um texto humano trazia "delve" ou "crucial". Se você usa essas palavras naturalmente, compensa trocá-las mesmo assim.
- Kobak e colegas levantam a hipótese de que falantes nativos removem essas palavras ao revisar, o que esconde o uso de IA da contagem. Limpar o vocabulário apaga só a camada mais visível.
- Prefira a palavra curta e comum: é, tem, mostra, usa, disse. Chakrabarty e colegas lembram o conselho de Orwell de não usar palavra longa quando uma curta resolve.

## 3. Frases

| Padrão | Como aparece | O que fazer | Fonte |
|---|---|---|---|
| Paralelismo negativo | "Não se trata apenas de X, mas de Y"; "Não é só X, é Y"; "Mais do que X, é Y" | Afirme Y direto. Use a construção só quando alguém de fato pensaria X. | Russell, Wikipédia |
| "Não só... mas também" | "não só reduz custos, mas também melhora o atendimento" | Duas frases, ou "e". | Russell |
| Regra de três | "inovador, eficiente e sustentável"; todo exemplo vem em trio | Use o número real de itens. Um ou dois é normal. | Russell, Wikipédia |
| Cauda de gerúndio | "..., destacando a importância de...", "..., reforçando o compromisso com...", "..., contribuindo para..." | Corte, ou transforme em frase própria com um fato. | Reinhart, Wikipédia |
| Nominalização | "a realização da análise", "a promoção do engajamento" | Use o verbo: "analisamos", "engajar". | Reinhart |
| Fuga do "ser" e do "ter" | "serve como", "atua como", "se configura como", "conta com", "ostenta" | "é", "tem". | Wikipédia |
| Sinônimos em rodízio | "o autor... o escritor... o romancista"; "afirma, pontua, ressalta, observa" | Repita a palavra mais clara. "Disse" pode se repetir. | Wikipédia, Russell |
| Falso intervalo | "da tradição à inovação", "do campo à mesa" | Liste o que realmente está incluído. | Wikipédia |
| Frase longa e emendada | várias orações ligadas por vírgula, gerúndio e "que" | Quebre em duas ou três. Alterne frases curtas e longas. | Chakrabarty, Russell |
| Explicação pendurada no fim | "[oração principal], um lembrete silencioso de tudo o que..." | Corte a partir da vírgula. | Chakrabarty |
| "Parece + verbo" | "o silêncio parecia pesar sobre a sala" | Use o verbo, a não ser que haja dúvida real. | Chakrabarty |
| Abstração em fórmula | "uma mistura de alívio e gratidão", "um lampejo de esperança", "o peso das expectativas" | Mostre o que a pessoa faz ou diz. | Chakrabarty |
| Tempo verbal oscilando | passado e presente no mesmo parágrafo | Escolha um e mantenha. | Chakrabarty |

Números por trás da tabela:

- O GPT-4o usou orações reduzidas com "-ing" (em português, o equivalente são as de gerúndio) 5,3 vezes mais que humanos, orações com "that" como sujeito 2,6 vezes mais e nominalizações 2,1 vezes mais. [Reinhart]
- Nas edições dos escritores profissionais, 28% corrigiram palavra ou construção desajeitada, 20% estrutura de frase, 18% explicação desnecessária e 17% clichê. [Chakrabarty]
- A voz passiva tem evidência mista. Chakrabarty conta o excesso de passiva entre as construções desajeitadas, enquanto Reinhart mediu o GPT-4o usando a passiva sem agente com metade da frequência humana. Use a forma mais clara em cada caso.

## 4. Abertura, fechamento e estrutura

- Na abertura, a IA tende a montar uma cena ou um contexto genérico. Os especialistas de Russell achavam essas aberturas formulaicas, enquanto as humanas tinham ganchos mais específicos. Comece pelo fato, pela tese ou pelo caso.
- Frases que explicam em termos vagos por que o assunto importa ("um marco", "um momento decisivo", "parte de um movimento mais amplo") quase sempre podem sair. Se a importância for real, diga a consequência concreta. [Wikipédia]
- Enfileirar veículos e prêmios para provar relevância ("já foi destaque na Folha, no Estadão e na CNN") é outro padrão catalogado. Uma menção com conteúdo vale mais: o que foi dito, onde e quando. [Wikipédia]
- O parágrafo de "desafios e perspectivas" ("Apesar dos desafios, a cidade segue prosperando...") aparece por reflexo. Se houver desafios reais, nomeie com fatos. [Wikipédia]
- A IA fecha sempre de forma arrumada, com conclusão longa que repete o que já foi dito e termina num otimismo vago. Também costuma resumir cada seção. Termine quando o conteúdo acabar: o último parágrafo pode ser um fato, uma consequência ou uma pergunta em aberto. [Russell, Wikipédia]
- Os títulos gerados costumam ser repetitivos e vir em Title Case à inglesa ("Estratégias De Crescimento E Parcerias"). Em português, use maiúscula só na primeira palavra e em nomes próprios, e escreva títulos que digam alguma coisa. [Russell, Wikipédia]
- Aberturas e fechos que soam automáticos em português (adaptação, sem medição): "No cenário atual", "Em um mundo cada vez mais...", "Nos dias de hoje", "Em suma", "Em última análise", "Fica claro, portanto, que", "O futuro é promissor".

## 5. Tom

- A IA soa floreada e formal, com frases de observador contemplativo seja qual for o assunto. [Russell]
- Tende à positividade constante e tenta emocionar o leitor perto do fim. [Russell]
- Cai em linguagem de folheto turístico: "rica herança cultural", "paisagens de tirar o fôlego", "aninhada entre montanhas". [Wikipédia]
- Comenta em vez de informar: "é importante notar que", "vale lembrar que", "cabe ressaltar". Diga a coisa. [Wikipédia]
- Atribui de forma vaga: "especialistas afirmam", "estudos mostram", "observadores apontam". Diga quem, onde e quando, ou corte. [Wikipédia]
- Faz ressalvas genéricas: "embora as informações disponíveis sejam limitadas", "pode-se argumentar que talvez". Em outubro de 2026, ressalvas sobre a disponibilidade de fontes estavam entre os sinais mais comuns de texto novo gerado por IA na Wikipédia. [Wikipédia]
- Deixa escapar vícios de chatbot no texto final: "Ótima pergunta!", "Claro!", "Espero ter ajudado", "Me avise se quiser que eu desenvolva algum ponto". [Wikipédia]
- Escorrega para o clichê e para a prosa rebuscada. Clichê, palavra desajeitada, frase mal montada e explicação desnecessária somaram mais de 80% das edições dos escritores profissionais. [Chakrabarty]
- Usa o mesmo registro denso em e-mail, conto e artigo científico. Ajuste o registro ao gênero e a quem vai ler. [Reinhart]

## 6. Conteúdo

- Falta especificidade: muitas frases serviriam para qualquer assunto. É a categoria que os modelos têm mais dificuldade de corrigir sozinhos, porque detalhe vivo vem de experiência. Quem fornece isso é você. [Chakrabarty]
- Falta originalidade. Texto "seguro", sem surpresa e sem humor, deixava os especialistas entediados. [Russell]
- As citações soam artificiais: formais demais, no mesmo estilo do resto do texto e sempre no mesmo ponto do parágrafo. Citações reais costumam ser curtas e menos arrumadas. [Russell]
- Os nomes são genéricos. Nos testes em inglês, 63% dos artigos do GPT-4o e 70% dos do Claude 3.5 Sonnet traziam Emily ou Sarah. Textos "humanizados" abusavam de títulos como Dr. e Prof. [Russell]
- Há poucas referências e muita padronização. Pareceres com mais sinal de IA tinham menos citações acadêmicas e eram mais parecidos entre si. [Liang]
- As conexões ficam vagas: "X está ligado a Y", "tem relação com", sem dizer qual é a relação. [Wikipédia]
- Explica demais: conta o que a cena já mostra, repete o óbvio, explicita o subtexto. [Russell, Chakrabarty]
- Expandir uma lista de tópicos com IA reproduziu a mesma assinatura estatística encontrada nos pareceres. Usar a IA só para corrigir gramática e digitação quase não mexeu na medida. [Liang]
- Modelos são conhecidos por inventar referências. Confira cada uma. [Kobak]

## 7. Pontuação e formatação

- O travessão (—) é o sinal mais comentado, mas varia muito de modelo para modelo. Num estudo com preprints do medRxiv, a parcela de seções de Discussão com pelo menos um travessão subiu de 4,2% para 11,6% depois do ChatGPT. Outro trabalho mediu de zero travessão no Llama a cerca de 9 por mil palavras no GPT-4.1, mesmo com instrução para evitar formatação. Já os especialistas de Russell viam o texto de IA como avesso a travessões. Em português, o travessão é legítimo em diálogos e apostos; o vício é usá-lo como conector para tudo. Prefira vírgula, dois-pontos, parênteses ou ponto.
- Gramática perfeita demais também chama atenção: os especialistas notaram que humanos cometem mais pequenos deslizes e variam mais a pontuação. Não insira erros de propósito, porque isso piora o texto e não resolve o resto. Varie a pontuação quando ela servir ao sentido. [Russell]
- Negrito decorativo, listas com rótulo em negrito seguido de dois-pontos e emojis em texto sério são sinais catalogados. [Russell, Wikipédia]
- Markdown fora de lugar também. Em outubro de 2026, a presença de Markdown era um dos sinais mais comuns de texto novo gerado por IA na Wikipédia. Em e-mail, mensagem ou texto que vai ser colado em outro sistema, escreva em parágrafos. [Wikipédia]

## 8. Como trabalhar com o Claude

1. Entregue a matéria-prima: números, nomes, datas, exemplos, sua opinião, episódios reais. O modelo não tem especificidade verdadeira, e quando tenta supri-la, inventa.
2. Mostre o registro. Cole dois ou três trechos seus, ou do veículo onde o texto vai sair.
3. Peça um rascunho e, depois, uma revisão em duas etapas. Primeiro, marcar os trechos problemáticos com as sete categorias de Chakrabarty: clichê, explicação desnecessária, prosa rebuscada, frase mal estruturada, falta de especificidade, palavra ou construção desajeitada e tempo verbal inconsistente. Depois, reescrever só esses trechos. No estudo, textos revisados assim foram preferidos aos rascunhos originais, embora tenham ficado abaixo da edição feita por escritores.
4. Faça a última passada você. Leia em voz alta, corte o que sobra (na dúvida, corte) e acrescente o detalhe que só você sabe.
5. Não conte com "humanizadores" nem com paráfrase automática. No estudo de Russell, nem a paráfrase nem uma humanização montada com o próprio guia de pistas enganou a votação dos especialistas.

## 9. Checklist de revisão

- [ ] A primeira frase já diz algo concreto?
- [ ] Cada parágrafo tem um dado, nome, exemplo ou detalhe que só serve para este texto?
- [ ] Alguma palavra da seção 2 (ou equivalente) aparece mais de uma vez?
- [ ] Sobrou "não é só X, é Y", "não só... mas também" ou trio automático?
- [ ] Alguma frase termina em gerúndio que só anuncia importância?
- [ ] "Serve como" e "conta com" viraram "é" e "tem"?
- [ ] O tamanho das frases varia? Alguma pede para ser quebrada?
- [ ] As citações soam como gente falando e têm fonte verificável?
- [ ] "Especialistas dizem" e afins viraram fontes com nome?
- [ ] O texto termina no conteúdo, sem resumo, moral ou otimismo genérico?
- [ ] Negrito, listas, emojis e travessões têm motivo para estar ali?
- [ ] O registro combina com o gênero e com quem vai ler?
- [ ] Toda referência foi conferida?

## 10. Versão curta para as instruções do projeto

Cole o bloco abaixo nas instruções do projeto (Set project instructions) e suba este arquivo no conhecimento do projeto (botão +).

```
Ao escrever qualquer texto, siga o arquivo guia-de-escrita-sem-cara-de-ia.md. Regras principais:

1. Comece pelo ponto. Nada de abertura com cena ou contexto genérico.
2. Seja específico: números, nomes, datas, exemplos. Se faltar informação para isso, pergunte antes de escrever. Nunca invente fatos, citações, nomes ou referências.
3. Use com muita parcimônia o vocabulário gasto da seção 2 do guia, como: crucial, fundamental, essencial, ressaltar, evidenciar, mergulhar em, cenário, panorama, fomentar, potencializar, alavancar, robusto, abrangente, vibrante, tapeçaria, "testemunho de".
4. Evite as fórmulas: "não é só X, é Y", "não só... mas também", trios automáticos e frases que terminam em gerúndio anunciando importância (", destacando...", ", reforçando...").
5. Use "é" e "tem" em vez de "serve como", "atua como", "se configura como", "conta com".
6. Prefira verbos a substantivos abstratos. Repita a palavra mais clara em vez de rodar sinônimos.
7. Varie o tamanho das frases e quebre as que tiverem orações demais.
8. Nada de comentário editorial ("é importante notar"), atribuição vaga ("especialistas afirmam"), ressalva genérica, elogio ao pedido ou "espero ter ajudado".
9. Termine quando o conteúdo acabar, sem resumo final, moral ou otimismo vago.
10. Formatação mínima: sem negrito decorativo, sem listas no formato "rótulo em negrito: texto", sem emojis, títulos com maiúscula só na primeira palavra. Travessão só em diálogo ou aposto, nunca como conector padrão.
11. Ajuste o registro ao gênero e ao leitor (e-mail, relatório, artigo, conto).
12. Em textos longos, revise antes de entregar: marque trechos com clichê, explicação desnecessária, prosa rebuscada, frase mal estruturada, falta de especificidade, palavra desajeitada ou tempo verbal inconsistente, e reescreva só esses trechos.
```

## 11. Limites deste guia

- Sinal não é prova. A Wikipédia recomenda procurar combinações de sinais e lembra que os modelos aprenderam com texto humano. No estudo de Russell, leitores sem prática acertaram perto do acaso e marcavam como IA qualquer texto de tom neutro. [Wikipédia, Russell]
- Os marcadores mudam com o modelo e com o tempo. O travessão varia de modelo para modelo, e o o1-Pro já usava contrações e coloquialismos que enganaram um dos especialistas. Listas de palavras envelhecem. [Russell]
- Quase tudo foi medido em inglês e em gêneros específicos: jornalismo, ficção literária, resumos científicos e pareceres. As equivalências em português são adaptação.
- A própria Wikipédia avisa que tratar os sinais como se fossem o problema só torna a detecção mais difícil. Os problemas de verdade estão mais fundo, nas fontes e na precisão do conteúdo.
- Detectores automáticos erram, e há registro de viés contra quem escreve em variedades não dominantes do inglês. [Liang]

## Referências

1. Russell, J., Karpinska, M., & Iyyer, M. (2025). People who frequently use ChatGPT for writing tasks are accurate and robust detectors of AI-generated text. ACL 2025. https://aclanthology.org/2025.acl-long.267/
2. WikiProject AI Cleanup. Wikipedia: Signs of AI writing (página atualizada continuamente). https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing
3. Kobak, D., González-Márquez, R., Horvát, E.-Á., & Lause, J. (2025). Delving into LLM-assisted writing in biomedical publications through excess vocabulary. Science Advances, 11(27), eadt3813. https://doi.org/10.1126/sciadv.adt3813
4. Liang, W., Izzo, Z., Zhang, Y., et al. (2024). Monitoring AI-modified content at scale: A case study on the impact of ChatGPT on AI conference peer reviews. ICML 2024. https://arxiv.org/abs/2403.07183
5. Reinhart, A., Markey, B., Laudenbach, M., et al. (2025). Do LLMs write like humans? Variation in grammatical and rhetorical styles. PNAS. https://doi.org/10.1073/pnas.2422455122
6. Chakrabarty, T., Laban, P., & Wu, C.-S. (2025). Can AI writing be salvaged? Mitigating idiosyncrasies and improving human-AI alignment in the writing process through edits. https://arxiv.org/abs/2409.14509

Sobre o travessão:

- Em-ergence of the em-dash: a population-level rise in em-dash frequency in medRxiv preprints at the dawn of the large-language-model era (2026). https://arxiv.org/abs/2606.29540
- The Last Fingerprint: How Markdown Training Shapes LLM Prose (2026). https://arxiv.org/abs/2603.27006
