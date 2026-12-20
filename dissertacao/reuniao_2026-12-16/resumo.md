# Reunião de orientação de 16/12/2026: resumo

Fonte: `12-16-2026 16.53.m4a` (43 min), transcrito em `transcricao.md` (passe 1) e conferido no
`passe2_audio_normalizado.txt` nos trechos-chave. A conversa vai de 09:56 a 42:45; antes disso há
só espera (o texto do passe 1 em 04:21–05:27 é eco do vocabulário dado ao Whisper, não fala). O
Whisper não separa falantes: quem disse cada coisa foi inferido pelo conteúdo. Os horários remetem
à transcrição; "MQ" na transcrição é o EMQ, e "Firad", "Firate" e "Pirate" são o Firat.

## Ideia principal

O orientador estranhou o resultado do exp_058: a normalização combinada (o Firat sobre as
predições) ficou pior que a isotônica por classe com divisão pela soma, que ele chama de OVR. Pela
hipótese, ligar as classes deveria ajudar. No binário, corrigir uma classe corrige a outra. No
multiclasse, corrigir uma classe deveria mexer nas classes que o classificador confunde com ela, e
não nas distantes. "Pelo menos deveriam empatar."

Ele pediu duas coisas: conferir se algo é feito antes do ajuste da matriz e testar **a isotônica
depois do Firat**, para corrigir o resíduo. Ficou de revisar o material. Na mensagem de 17/12,
depois de ler o código, concluiu que a implementação era fiel ao Firat, mas no sentido errado para
calibrar. Em vez de p̂ ≈ X·p_real, o que se quer é **p_real ≈ A·p̂ + b**, "inicialmente" sem a
restrição do simplex, com renormalização no final (feito no exp_060, em 17/12).

A segunda metade da reunião tratou do meta-aprendizado (MRQ) e de uma possível submissão ao ICML.

## Cronologia

| Trecho | Assunto |
|---|---|
| 09:56–12:13 | O orientador pede para entender a adaptação do Firat. O aluno descreve a matriz com uma coluna por classe e o processo inverso, que escolhe o vetor de mistura que melhor explica a estimativa (L1, L2 ou Hellinger, conforme o quantificador). O orientador resume a leitura dele: tuplas (real, predito), uma matriz classe × classe ajustada por mínimos quadrados e um "vetor de correção": ao corrigir uma classe, corrigem-se também as próximas. |
| 12:14–14:45 | "É estranho ter ficado pior." Pergunta se algo é feito antes do ajuste por mínimos quadrados. Para ele, a isotônica por classe sem olhar a relação entre as classes não deveria superar a correção que olha as interações. |
| 14:45–15:40 | O aluno diz que são 30 datasets (no exp_058 são 40), com 3 a 50 classes. Explica a divisão pela soma. |
| 15:40–18:45 | Desencontro sobre o pedido de L1. O aluno aplicou L1 na isotônica (exp_059); o orientador perguntou pelo Firat com L1, que não foi testado e "não é um método redondinho": não é mínimos quadrados, é aproximado e iterativo. Dá para aplicar a isotônica por classe depois da matriz, "outro estágio", que ainda não tinha sido pedido. |
| 18:49–20:26 | Leitura da figura: abaixo da linha, melhor que o não calibrado. O orientador: "o P, acredito, vai ser a matriz multiplicada por um vetor, ou somado com um P real". É a ideia da mensagem de 17/12. |
| 20:36–21:10 | "Um outro passo, que é óbvio: depois da normalização combinada do Firat, aplicar a isotônica de novo para corrigir algum eventual resíduo. Mas a teoria era essa normalização combinada já trazer bastante ganho." |
| 21:10–25:00 | Revisão das variantes. Isotônica + Firat (isotônica primeiro) e isotônica normal (L2) com divisão pela soma. "O do Firat e depois isotônica não foi testado"; "cabe incluir mais um, Firat + isotônica". L1 e L2 na isotônica "a princípio é pra ser igual". |
| 25:05–30:22 | A hipótese, com um exemplo em 2D: três classes misturadas e uma distante, de viés bem definido. Classes próximas no espaço dos escores têm o mesmo viés de correção. A isotônica por classe trata cada classe contra o resto e mexe em todas; a ideia do Firat é "mexer só onde precisaria". O aluno lembra que, com UPP, é difícil analisar o erro por prevalência. |
| 30:52–31:37 | "Faz esse teste: coloca a isotônica depois do Firat." Os dois esperavam que o Firat superasse o OVR. Perdas: L2 para ajustar a matriz; na isotônica sozinha, "é melhor você usar o L1 mesmo". |
| 31:43–34:56 | Meta-aprendizado. O orientador continua interessado e acha fáceis de testar as tarefas iniciais (só atributos; depois os escores). O aluno descreve as metacaracterísticas do MRQ, quase todas tiradas da saída do EMQ: convergência, diferença entre treino e teste, um teste de deriva que compara a prevalência do batch com a do treino (trecho pouco claro) e a distância do batch ao treino, tipo kNN (Hellinger evitado por complicar). |
| 35:00–39:00 | ICML, com prazo em janeiro (consultado na reunião: resumo em 14/01 e artigo completo em 22/01). Para levar o meta-aprendizado seria preciso algo bem estruturado: comparar com abordagens mais simples e com outro método (trecho incompreensível) e abrir espaço para um modelo não agregativo baseado em metacaracterísticas. Uma sequência possível: só atributos; atributos e escores; atributos tirados dos quantificadores (histogramas do HDy e do DyS, a distância do DyS). Outra linha parte de o EMQ ser o melhor: um "meta-EMQ". |
| 39:09–41:21 | Pelo prazo ("agora já é dia 16"), teria que ser algo mais pronto, na linha do meta-EMQ, justificando a escolha por o EMQ ser dos melhores. O aluno: o EMQ fica em primeiro no binário; no multiclasse, o EMQ-BCTS fica em primeiro e o EMQ em segundo; o MRQ passa à frente quando entra. O ICML é mais difícil que o IBERAMIA: "o sarrafo fica um pouco mais alto". |
| 41:56–42:45 | Encaminhamento: "coloca a isotônica depois do Firat, pra gente ver como é que fica"; o orientador revisa o material; mandar ou não algo ao ICML "é teu critério", sabendo que exigiria trabalhar em dezembro e janeiro. |

## Notas principais

1. **Pedido experimental da reunião: isotônica depois da correção conjunta** ("Firat e depois
   isotônica"), para corrigir o resíduo. Nunca foi testado: o exp_058 só tem a ordem contrária
   (isotônica e depois Firat), e o exp_060 também (isotônica e depois A·z + b).
2. **Conferir se algo é feito antes do ajuste da matriz.** Conferido no código do exp_058: a
   matriz é ajustada direto nas estimativas brutas de validação. O orientador confirmou na mensagem
   de 17/12 que a implementação é fiel ao Firat.
3. **Perdas.** L2 para ajustar a matriz; L1 na isotônica. O exp_059 mostrou L1 e L2 empatados na
   isotônica. O Firat com L1 não foi testado: exige otimização iterativa, e não houve pedido.
4. **Revisão do orientador (mensagem de 17/12).** Inverter o sentido: p_real ≈ A·p̂ + b por
   mínimos quadrados, "inicialmente" sem restrição do simplex, com renormalização no final. Feito no
   exp_060. Erra menos que o sem calibração nos 10 quantificadores, com diferença significativa em
   10 de 10 com batch 100 e em 5 de 10 com batch 500. Erra de 22% a 37% menos que o Firat ao pé da
   letra (significativo em 20 de 20). Não difere significativamente da isotônica + soma em 16 de 20
   comparações. O "inicialmente" deixa a versão com restrição do simplex como passo seguinte.
5. **MRQ (mensagem de 17/12).** Respondido no PROGRESSO (exp_060): não há batches por fold; os
   batches de treinamento do regressor saem do treino inteiro, com escores out-of-fold de 5 partes,
   numa meta-tabela única.
6. **ICML: decisão do aluno.** Datas citadas na reunião (a conferir no site oficial): resumo em
   14/01 e artigo em 22/01. Dois caminhos: (a) uma sequência de experimentos com metacaracterísticas
   (só atributos; atributos e escores; histogramas do HDy e do DyS) e um modelo não agregativo;
   (b) o "meta-EMQ", mais próximo do que já existe, justificado por o EMQ ser dos melhores.
7. **O orientador revisa o material** do aluno (feito antes da mensagem de 17/12).

## Experimento derivado: exp_061

As notas 1, 3 e 4 viram um experimento único sobre as estimativas gravadas no exp_058, sem refazer
classificadores (`experiments/exp_061 (calibracao_dois_estagios)/README.md`):

- **isotônica depois da correção conjunta**, para as duas correções: o Firat ao pé da letra (o
  pedido da reunião) e a linear direta A·p̂ + b (a forma corrigida pela mensagem de 17/12);
- isotônica com perda L1 e ajuste da matriz por mínimos quadrados, como o orientador indicou;
- a linear direta **com restrição do simplex** (proposta do assistente, a confirmar com o aluno):
  p_real ≈ M·p̂ com cada coluna de M no simplex, o que garante a saída no simplex sem
  renormalizar.
