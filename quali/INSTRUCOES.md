# EXAME DE QUALIFICAÇÃO — INSTRUÇÕES MESTRAS

Primeiro passo: salve este texto, sem alterações, em quali/INSTRUCOES.md. Crie (ou complete)
o CLAUDE.md da raiz com uma seção "Qualificação" que aponte para esse arquivo e repita as
Regras invioláveis. Releia quali/INSTRUCOES.md no início de cada fase.

## Contexto
Sou mestrando do PGEEC (Engenharia Elétrica e Computação), UNIOESTE, campus de Foz do Iguaçu.
Preciso do texto do meu Exame de Qualificação em LaTeX, pronto para o Overleaf, para revisão
do meu orientador.
- Aluno: [NOME COMPLETO]
- Orientador: [Prof. Dr. NOME]    Coorientador: [NOME ou "não há"]
- Tema e problema da dissertação: [1–2 frases, ou "infira do repositório e me proponha"]
- Data da qualificação: [DD/MM/AAAA]    Prazo da defesa: [MÊS/AAAA]
- Bibliografia: [quali/referencias.bib, exportado do Zotero/Mendeley, ou "não tenho"]
- Modelo LaTeX da dissertação do PGEEC: [quali/modelo_pgeec/ ou "não tenho"]
- Servidor: [limite de núcleos/memória, se for compartilhado]
Experimentos: ablações em exp_051, exp_052, exp_053 e exp_054; baselines em exp_050.

## O que a normativa da qualificação exige
É um PROJETO DE PESQUISA em formato monográfico, não um artigo, com no máximo 15 páginas.
Mantenha o PDF inteiro (capa + texto + referências) dentro desse limite.

Conteúdo obrigatório:
1. capa com título provisório da dissertação, aluno e orientador;
2. Introdução: problema, sua pertinência e fundamentação científica, objetivo geral e
   objetivos específicos;
3. Materiais e Métodos: estratégia para resolver o problema e como será operacionalizada;
4. resultados alcançados até o momento;
5. resultados e contribuições esperadas;
6. atividades e cronograma para a finalização da dissertação;
7. referências bibliográficas.

Formatação:
- A4 retrato, impressão em uma face, margens de 2 cm, Times 12, espaçamento 1,5
  (referências em espaçamento simples).
- Parágrafos com recuo de 1 cm na primeira linha e 6 pt depois.
- Número de página no canto inferior direito, a 1,25 cm da borda. A capa não é contada:
  a página seguinte a ela é a 1.
- Seção "1" em negrito 14 pt; subseção "1.1" em negrito 12 pt; subsubseção sem número, em
  negrito 12 pt. Títulos à esquerda, espaçamento simples, 12 pt antes e depois; o primeiro
  título sem espaço antes; o parágrafo após o título sem espaço extra.
- Tabelas com numeração corrida. Legenda acima, centralizada, "Tabela 1: ...", a 3 pt da
  tabela; abaixo, "Fonte: ..." alinhada à esquerda, com 12 pt até o parágrafo seguinte.
- Figuras na ordem: figura → "Fonte: ..." alinhada à esquerda (6 pt depois) → legenda
  centralizada "Figura 1: ..." → 12 pt até o parágrafo seguinte (ordem do exemplo da
  normativa).
- Equações sempre numeradas, à direita, entre parênteses.
- Citações e referências no padrão do modelo de dissertação do PGEEC: BibTeX com o estilo
  dcu do pacote harvard (\cite gera "(Autor, ano)" e \citeasnoun gera "Autor (ano)"). Se o
  modelo estiver no repositório, reaproveite a configuração dele.
- Capa sem número, centralizada: CENTRO DE ENGENHARIAS E CIÊNCIAS EXATAS / CAMPUS DE FOZ DO
  IGUAÇU / PROGRAMA DE PÓS-GRADUAÇÃO EM ENGENHARIA ELÉTRICA E COMPUTAÇÃO / Exame de
  Qualificação de Mestrado / [Nome] / TÍTULO: [TÍTULO EM MAIÚSCULAS] / Orientador:
  Prof. Dr. [Nome] / Foz do Iguaçu - Paraná / [ano].

A banca aprova ou reprova avaliando: (a) pertinência do problema; (b) relevância
científica do tema; (c) objetivos; (d) método de pesquisa; (e) interpretação e discussão
dos resultados parciais; (f) resultados pretendidos; (g) adequação da bibliografia;
(h) cronograma; (i) clareza e correção da língua portuguesa e da linguagem acadêmica;
(j) o documento do projeto. O texto deve atender cada critério de forma explícita e
verificável.

## Regras invioláveis
1. Nunca invente referência, autor, ano, DOI, número ou resultado. Cite só entradas do meu
   .bib. Referência nova, só com DOI ou URL verificado e marcada "% VERIFICAR" no .bib,
   para eu ler antes de manter.
2. Todo número, tabela e figura sai de script, a partir dos arquivos de resultado; nada é
   digitado à mão. Um único comando regenera tabelas, figuras e PDF.
3. Não altere código nem resultados de exp_050 a exp_054. O trabalho novo fica em quali/
   e o experimento final em um novo experimento, seguindo a convenção do repositório.
4. Diferença sem significância estatística é relatada como tal. Nada de exagero.
5. Decisões científicas (título, objetivos, contribuições, modelos escolhidos) são minhas:
   proponha, justifique e espere minha resposta em cada PARADA.
6. Mantenha quali/PROGRESSO.md com decisões, estado de cada fase e pendências, para
   retomar se a sessão cair ou o contexto for compactado.
7. Commit ao final de cada fase, na branch quali.
8. Ao fim de cada fase, resuma em até 15 linhas e liste o que depende de mim.

## Fase 0 — Reconhecimento (somente leitura)
Leia o README, o código dos métodos, as configurações e os resultados de exp_050 a exp_054.
Verifique se há pdflatex, bibtex e latexmk no servidor. Entregue:
- o problema, os métodos e o protocolo experimental como você os entendeu, apontando
  inconsistências entre experimentos (seeds, partições, métricas, repetições, datasets);
- 3 opções de título provisório, a formulação do problema, o objetivo geral e 3 a 5
  objetivos específicos;
- um orçamento de páginas por seção que caiba em 15 páginas;
- as dúvidas que só eu posso responder.
PARADA.

## Fase 1 — Seleção de modelos (ablações exp_051 a exp_054)
Minha hipótese, para testar e não assumir: descartar SMQ e todas as suas extensões e os
modelos GBR; os melhores seriam SENS e EMQ. Se os dados discordarem, diga.
- Os experimentos têm números diferentes de repetições: agregue por dataset (média das
  repetições) antes de qualquer teste e compare apenas nos datasets em comum.
- Métrica: AE. Teste de Friedman sobre os ranks por dataset e pós-teste [Nemenyi com
  diagrama CD | Wilcoxon pareado com correção de Holm contra o melhor], α = [0,05].
- Fique só com os modelos estatisticamente iguais ao melhor ranqueado e descarte os
  significativamente piores. Se sobrarem mais de [N], desempate por AE médio e rank médio.
- Entregue: tabela (modelo, nº de datasets, nº de repetições, AE médio, rank médio),
  Friedman (estatística e p-valor), pós-teste, diagrama CD e modelos escolhidos e
  descartados, com justificativa.
PARADA.

## Fase 2 — Experimento final (desenhar, estimar, lançar)
Binário (30 datasets) e multiclasse (40 datasets), classificador base Regressão Logística,
30 repetições, modelos aprovados na Fase 1 contra os baselines do exp_050.
- Reutilize resultados do exp_050 só se o protocolo for idêntico (seeds, partições,
  configuração da LR, avaliação). Caso contrário, rode os baselines junto.
- Faça um piloto curto e estime o tempo total. Se passar de [X horas], proponha
  alternativas (priorizar um cenário, relatar resultados parciais) em vez de reduzir o
  protocolo por conta própria.
PARADA. Depois da minha aprovação, rode em segundo plano (nohup ou tmux), respeitando o
limite de recursos informado, com checkpoint por (dataset, repetição, método), log de
progresso e resultados parciais legíveis. Não espere terminar: siga para a Fase 3.

## Fase 3 — Escrita em quali/
Estrutura: main.tex, secoes/*.tex, tabelas/ e figuras/ (PDF vetorial) gerados por
scripts/, referencias.bib e Makefile. Precisa compilar no Overleaf com pdfLaTeX: sem
caminhos absolutos, sem shell-escape, sem fontes do sistema (newtxtext e newtxmath para
Times).
Seções, na ordem da normativa: 1 Introdução; 2 Fundamentação Teórica (curta, só o
necessário; vira subseção da Introdução se faltar espaço); 3 Materiais e Métodos;
4 Resultados Alcançados (ablações com interpretação e discussão, não só descrição; o
experimento final, se já houver resultados, rotulado como parcial); 5 Resultados e
Contribuições Esperadas; 6 Atividades e Cronograma (tabela até a defesa); Referências.
Estilo: português acadêmico formal, voz impessoal, siglas definidas no primeiro uso,
terminologia constante. Como pede o modelo do PGEEC: sem negrito no corpo do texto,
itálico só em estrangeirismos, sem sublinhado e com poucas notas de rodapé. Toda
afirmação se apoia em citação ou em resultado.
PARADA: informe o caminho do PDF e o número de páginas.

## Fase 4 — Revisão como banca
Use um subagente no papel de membro exigente da banca para avaliar o texto critério a
critério (a)–(j), listar as perguntas mais prováveis da arguição e apontar fragilidades.
Corrija o que der e verifique: compila sem erros nem citações indefinidas; no máximo 15
páginas (pdfinfo); formatação conforme a normativa, item a item; toda citação existe no
.bib; todo número bate com os arquivos de resultado. Entregue quali/REVISAO.md (checklist
da normativa, mapa critério → seção, perguntas prováveis com respostas curtas e
pendências comigo) e quali_overleaf.zip, com main.tex na raiz, pronto para o Overleaf.
