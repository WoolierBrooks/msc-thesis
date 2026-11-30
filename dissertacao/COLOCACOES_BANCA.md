# Colocações da banca da qualificação

Fonte: relato do aluno em 30/11/2026, ditado e transcrito abaixo sem alteração. A data exata da
qualificação não está registrada no repositório. O texto foi enviado à banca em 13/11/2026, "15 dias
antes" (correcoes_orientador.md, item 50), o que aponta para 28/11/2026. Banca: Profs. André e
Marcelo, além do orientador, Prof. Dr. Willian Zalewski (item 57). Confirmar a data e os nomes completos.

## Relato original

> Pode pegar meu documento da Qualy e fazer dele minha dissertação completa? Não se preocupe com o
> número de páginas e escreva tudo: nomes das siglas, o que é classificação e como se compara com a
> quantificação. Descreva melhor a entrada dos quantificadores. Alguma das ideias que foram dadas foi
> aplicar os scores diretamente do regressor, aplicar diretamente os atributos de cada dataset, sem
> classificadores e sem scores. Podemos fazer um experimento para testar isso agora? A ideia, a
> hipótese, é que não seja melhor do que temos agora, mas precisamos confirmar. Não sendo melhor, a
> ideia é explorar as influências das meta features na área de quantificação. Basicamente, partimos
> do modelo mais simples e vamos construindo em cima dele, começando talvez com a média apenas,
> depois adicionando mais features descritivas até testar uma quantidade significativa e daí
> passamos para as features mais quantification based, como a EM1 ou SEN Ou mais simples ainda, e
> demonstramos qual vai ser melhor considerando custo computacional. Também batch size etc. Quero
> melhorar o storytelling do texto. Quero que seja como um video essay que leve o leitor da mão para
> o processo que eu segui para chegar nos melhores modelos, explorando tudo que tem escrito sobre
> meta-features na literatura. Quando você escrever o experimento, pode comparar diretamente com o
> experimento 56. Vamos a trabalhar só no binário por enquanto Terminado isso, esse experimento a
> ideia é explorar também usar nosso quantificador, fazer um quantificador que seja não agregativo e
> comparar aí com os métodos não agregativos. E depois os agregativos, obviamente. Os textos da Quali
> eles ficaram muito longos, então considere encurtar eles da próxima, incluindo definição dos nomes
> e das siglas. [...] Também lembre sempre de conferir referências apontando para tabelas ou para
> apêndices, porque os membros da banca não receberam os apêndices e, portanto, ficaram referências
> perdidas, como o da tabela 5 ou falando de coisas que tem nos apêndices, sendo que eles não
> receberam o apêndice porque tem limite de 15 páginas.

## As colocações, uma a uma

Estado: ⏳ a fazer · 🔄 em andamento · ✅ feito · ❓ depende de decisão do aluno.

| # | Colocação | Como foi entendida | Onde será tratada | Estado |
|---|---|---|---|---|
| B1 | Escrever tudo, sem se preocupar com o número de páginas | A dissertação não tem o limite de 15 páginas: entram as explicações que a quali cortou, e tudo o que o texto cita fica no documento | Todo o texto; [GUIA_DISSERTACAO.md](GUIA_DISSERTACAO.md), seção 1 | ⏳ |
| B2 | Nomes das siglas | Toda sigla por extenso no primeiro uso, com lista de siglas e tabela-mestra única | Guia, seção 3; lista de siglas | ⏳ |
| B3 | O que é classificação e como se compara com a quantificação | Um capítulo (ou seção longa) que define classificação, classificador, escores, matriz de confusão e taxas de acerto, e só então a quantificação, com uma comparação explícita (entrada, saída, unidade de avaliação, medida de erro, efeito da mudança na probabilidade a priori) | Capítulo de fundamentação | ⏳ |
| B4 | Descrever melhor a entrada dos quantificadores | Para cada método: o que recebe no treinamento (atributos, rótulos, classificador, escores out-of-fold) e na aplicação (atributos do batch, predições rígidas, escores), e que hipótese faz sobre essa entrada. Uma tabela de entradas e um diagrama por família | Capítulo de quantificadores; Capítulo do MRQ | ⏳ |
| B5 | Aplicar os escores diretamente no regressor | Em vez de metacaracterísticas, o regressor recebe os escores do batch sem resumo. Como a ordem das instâncias não carrega informação, os escores entram em ordem crescente (conjunto `ord` do exp_057) | exp_057, parte principal | 🔄 |
| B6 | Aplicar diretamente os atributos de cada dataset, sem classificador e sem escores | O regressor recebe metacaracterísticas dos atributos do batch: a média de cada atributo (`xmed`), os quatro momentos de cada atributo (`x4m`) e o grupo statistical do PyMFE resumido entre os atributos (`xmfe`, no espírito do MLQ). É um MRQ não agregativo | exp_057, parte principal | 🔄 |
| B7 | Hipótese: B5 e B6 não são melhores que o MRQ atual; precisa ser confirmado | Teste pareado contra o MRQ-EM1 (GBR) do exp_056, nos mesmos batches de teste | exp_057, análise | 🔄 |
| B8 | Se não for melhor, estudar a influência das metacaracterísticas: do modelo mais simples (só a média) às descritivas, até um número significativo, e depois às de quantificação (EM1, SEN ou mais simples), com custo computacional; também o tamanho do batch | Escada descritiva (média → variância → assimetria e curtose → quantis → histograma → decisão → PyMFE → escores ordenados) e escada de quantificação (CC → ACC → PACC → EM1 → DyS → as sete estimativas → SEN, SEN corrigido, trajetória do EM, curva de verossimilhança), com tempo de extração e de ajuste medidos; tamanho do batch (50 a 1000) e número de batches de treinamento (100 a 4000) | exp_057, partes principal, tamanho e nlotes | 🔄 |
| B9 | Storytelling como um *video essay*: levar o leitor pela mão pelo processo até os melhores modelos, explorando o que a literatura escreveu sobre metacaracterísticas | O texto segue a ordem do percurso, do mais simples ao mais completo; cada seção abre com a pergunta e fecha com a resposta e a próxima pergunta; revisão de literatura de metacaracterísticas (meta-aprendizado em geral e na quantificação) | Guia, seção 2; proposta de estrutura | ❓ estrutura |
| B10 | Comparar diretamente com o exp_056; só o binário por enquanto | Protocolo idêntico ao exp_056 binário (mesmas sementes, divisões, classificador e batches), conferido pela réplica `ctrl056` | exp_057 | 🔄 |
| B11 | Depois: um MRQ não agregativo comparado aos métodos não agregativos; depois aos agregativos | Referências não agregativas do QuaPy (HDx, DMx, MLPE) já rodam na parte "tamanho" do exp_057; a HistNetQ (implementada no exp_046) fica para o experimento seguinte | Próximo experimento | ⏳ |
| B12 | Os textos da quali ficaram muito longos; encurtar, com definição dos nomes e das siglas | Frases e parágrafos mais curtos, uma ideia por parágrafo, sem cortar as definições. O tamanho total do documento pode crescer (B1); o que encurta é cada frase | Guia, seção 4 | ⏳ |
| B13 | Referências perdidas: a banca não recebeu os apêndices (limite de 15 páginas) e o texto remetia a eles | Na quali, o texto principal citava a Tabela 5 e os Apêndices B, C e D, que ficaram fora do PDF da banca. Regra: todo `\ref` aponta para algo que está no documento entregue, e o texto principal se sustenta sem os apêndices. Conferência por script antes de cada entrega | Guia, seção 5 | ⏳ |

## Pontos de interpretação para o aluno confirmar

1. B5 e B6 foram tratadas como duas ideias distintas (escores sem resumo; atributos sem
   classificador). Se a banca propôs só uma delas, a outra continua no experimento como controle.
2. Em B12, "encurtar [...] incluindo definição dos nomes e das siglas" foi lida como "frases mais
   curtas, sem deixar de definir nomes e siglas", coerente com B1 e B2.
3. Data da qualificação, nomes completos dos membros da banca e se houve ata com recomendações
   por escrito (se houver, ela entra aqui).
