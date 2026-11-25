# Guia visual dos slides

Regras para os decks da quali, da defesa e de artigos. Complementa o [guia-de-escrita.md](guia-de-escrita.md), que cuida do texto. A referência visual é o `Presentación_IBERAMIA.pdf`. As regras abaixo saíram da revisão de 24/11/2026: a primeira versão dos slides da quali tinha cara de feita por IA e grandes espaços vazios.

## A base, tirada do IBERAMIA

- Todos os slides têm fundo branco.
- No topo vai uma faixa colorida, com o título em branco e "n / N" à direita. A cor marca a seção:
  - vinho `#B34057`: introdução, fundamentação e considerações;
  - verde `#357A70`: métodos;
  - azul `#3F6A9E`: resultados;
  - ardósia `#59606B`: apêndice.
- A fonte é Archivo Narrow. Cores do texto:
  - corpo: `#363C48`;
  - títulos e trechos fortes: `#1E2430`;
  - legendas e fontes: `#5F6672`.
- O título usa maiúscula só na primeira palavra e diz o que o slide mostra ("No binário, o MRQ-EM1 (GBR) empata com o EMQ").

## Composição

- Cada slide tem um elemento dominante: figura, tabela, diagrama ou equação. O texto acompanha esse elemento.
- O corpo fica centrado na altura entre a faixa e o rodapé. Num canvas de 1920 × 1080, isso dá 720 px úteis, e um slide de conteúdo deve ocupar pelo menos 430 px deles. Se sobrar espaço, aumente a figura ou a letra. Não preencha com enfeite nem com conteúdo novo.
- Escala:
  - título: 54 px;
  - frase de destaque: 40 px;
  - texto e listas: 34 px;
  - tabelas: 28 a 34 px (24 px só no apêndice);
  - legendas, notas e fontes em cinza: 26 a 30 px (com 24 px, o aluno achou pequeno).
- A legenda curta vai logo abaixo da figura. A citação ou a fonte vai numa linha cinza no rodapé.
- O roteiro completo vai nas notas do apresentador. No slide ficam frases curtas.

## O que denuncia slide feito por IA

Não usar:

- grade de cartões com borda, três ou quatro caixas lado a lado, ainda mais se forem numeradas;
- rótulo pequeno em caixa alta com letras espaçadas ("OBJETIVO GERAL", "COMO FUNCIONA");
- pílulas ou etiquetas arredondadas com fatos soltos;
- caixa creme ou colorida com uma frase de conclusão dentro;
- barra colorida à esquerda de caixa ou citação, gradiente, sombra, ícone decorativo ou emoji;
- slide inteiro na cor de destaque só para uma frase de efeito;
- número gigante com rótulo em cima, quando basta uma frase com o número em vinho;
- conteúdo colado no topo, com a metade de baixo vazia.

Usar no lugar:

- lista com marcadores, ou linhas numeradas separadas por fios finos;
- tabela com cabeçalho cinza-claro, com a linha de destaque em texto vinho (sem fundo colorido);
- ênfase em vinho no próprio texto, ou contorno vinho na figura, como no IBERAMIA;
- em diagrama, caixas brancas com borda fina; os painéis creme e azul servem só para separar treino e teste, como no slide 5 do IBERAMIA;
- no lugar de cartões com números soltos, um gráfico ou um mapa de calor feito com os dados reais. Exemplo: a ablação, com conjunto × regressor.

## Conferência antes de publicar

Renderize cada slide e confira quatro coisas:

- a altura ocupada passa de 430 px nos slides de conteúdo;
- nenhum texto tem menos de 24 px;
- nenhuma palavra foi quebrada no meio;
- nenhum rótulo está sobre linha ou borda.

Todo número continua saindo das macros, como no texto.
