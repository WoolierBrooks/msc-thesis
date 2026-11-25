# PROGRESSO: Exame de Qualificação

Instruções mestras: [INSTRUCOES.md](INSTRUCOES.md). Guia de estilo: [guia-de-escrita.md](guia-de-escrita.md).
Detalhes da Fase 0: [fase0_reconhecimento.md](fase0_reconhecimento.md).

## Estado das fases

| fase | estado | data |
|---|---|---|
| 0 Reconhecimento | concluída | 09/11/2026 |
| 1 Seleção de modelos | substituída por decisão do aluno: só o exp_055 entra | 09/11/2026 |
| 2 Experimento final | exp_056 concluído; reexecução no Linux concluída às 17h12: as 1200 tarefas multiclasse do MRQ e as 1200 das referências vêm do servidor (`procedencia.json`: todos_linux = true) | 10/11/2026 |
| 3 Escrita | versão com uma configuração principal + ablação; 15 páginas (capa, texto e referências) + 10 de apêndices | 10/11/2026 |
| 4 Revisão como banca | concluída: REVISAO.md e quali_overleaf.zip | 10/11/2026 |
| 5 Correções do orientador (reunião 11/11) | concluída: 54 mudanças em `mudancas_orientador.md`; decisões do aluno em `correcoes_orientador.md`. Falta só informação do aluno: nome na capa e situação do artigo IBERAMIA no .bib | 12/11/2026 |
| 6 Correções do orientador (reunião 12/11, 16h23) | concluída: Mudanças 83–93 em `mudancas_orientador.md`; itens 37–50 e decisões pendentes em `correcoes_orientador.md` | 12/11/2026 |

### Reexecução no Linux (exp_056): concluída

Resultado (10/11/2026, 17h12): 832 tarefas de referência e 181 do MRQ refeitas no servidor, sem
falhas. As referências mudaram no máximo na quarta casa do AE ×100 (EMQ idêntico); só as
configurações SEN e o PWK variaram um pouco, como já se via entre máquinas. Única mudança visível no
texto: na ablação multiclasse, MRQ-SEN (GBR) 3,55 → 3,48 e MRQ-EMQ (GBR) 3,58 → 3,65 (terceira
posição). Ablações do exp_054 retomadas (SIGCONT) às 17h13.


O texto deve dizer que tudo rodou no servidor Linux. Em 10/11/2026 havia 832 tarefas multiclasse
de referência (exp_055) e 181 do MRQ (exp_056) vindas de outras máquinas. `rodar_linux.sh` reexecuta
as duas partes no servidor (`multiclasse_mrq.py --modo referencias` e o resume do MRQ). Ao terminar:

    cd "experiments/exp_056 (calibracao_independente)" && python juntar_linux.py
    # confere procedencia.json -> "todos_linux": true
    cd ../../quali && make tabelas && make pdf && make zip

`protocolo.py` só escreve "Todos os experimentos foram executados em um servidor Linux" se
`procedencia.json` confirmar; caso contrário, a frase diz que parte do multiclasse rodou em outra
máquina. As ablações do exp_054 (grupos 2370202 e 2370203) foram pausadas (SIGSTOP) para dar
prioridade à reexecução; retomar com `kill -CONT -2370202 -2370203`.

## Decisões do aluno

09/11/2026:
- Um único modelo, o antigo NoSyn, renomeado; SMQ e MoSS fora da qualificação.
- Só o exp_055 importa; as ablações 050–054 não entram no texto.
- Sem .bib e sem modelo LaTeX: .bib montado do zero (todas as entradas "% VERIFICAR").
- Teste estatístico a critério do Claude, com diagrama CD.

10/11/2026:
- Título: "MRQ: quantificação por regressão sobre metacaracterísticas da distribuição de escores".
- MRQ = Metafeature Regression Quantifier. Orientador: Prof. Dr. Willian Zalewski. Sem coorientador.
- Prazo da defesa: 25/07/2027 (último dia possível) → cronograma até jul/27.
- As 16 bases multiclasse locais foram enviadas por um colega da área; ficam as 40 bases.
- Manter os logos na capa.
- Narrativa: quantificação → meta-aprendizado → proposta.
- Pedidos: gráfico de rank por número mínimo de classes, boxplots, diagramas CD, análise de
  como as metacaracterísticas variam com a prevalência, tabela por base, gráficos com o nome MRQ.
  O que não coube nas 15 páginas foi para os apêndices (`secoes/apendices.tex`).
- Último pedido do dia: "batch" no lugar de "lote" e "dataset" no lugar de "base" (macros
  `\batch`, `\dataset` em itálico, em `formatacao.tex`); nenhuma menção ao experimento anterior
  (exp_055 com vazamento) no texto nem nos apêndices; afirmar que tudo rodou no Linux; boxplot
  principal com uma única configuração do MRQ contra as referências e as nove variantes em uma
  figura separada de ablação, "para evitar inflar os resultados"; Figura de AE por prevalência com
  cores distintas para KDEy, EMQ e EMQ-BCTS.
- Boxplots ordenados pelo rank médio (como a Tabela 1 e o diagrama CD), com a média marcada; frase
  gerada explica por que, no binário, o EMQ tem a menor mediana e o MRQ-EMQ (GBR) a menor média.
- Figura do rank por número mínimo de classes (opção A, escolhida pelo aluno): sai do texto principal.
  O aluno queria mostrar que o modelo melhora com mais classes (padrão do MRQ-EMQ (ET)); a análise
  mostrou que não se sustenta: em faixas disjuntas o rank do ET não é monotônico (2,25; 3,50; 7,55;
  4,12; 1,86), o salto na curva acumulada vem da saída dos datasets de 10 e de 26 classes, e a
  correlação de Spearman entre nº de classes e razão de AE MRQ/EMQ é nula (ET −0,05, p = 0,77;
  GBR −0,16, p = 0,31). O AE bruto cai com o nº de classes para todos os métodos (efeito da métrica).
  No texto fica só a frase com o resultado nulo; as curvas ficam no Apêndice C com a nota de composição.

## Como a versão atual foi montada (10/11/2026)

- Configuração principal: a de menor rank médio entre as nove, na média dos dois cenários
  (`analise.escolher_principal`): MRQ-EMQ (GBR). Comparação principal com k = 9 métodos
  (principal + 8 referências): Friedman/Iman-Davenport, Nemenyi (CD), Wilcoxon-Holm (8 comparações).
  Ablação: as nove configurações entre si (Friedman, Nemenyi, figura `boxplot_ablacao.pdf`; tabela
  no Apêndice B por causa do limite de páginas).
- Removidos (estão no commit f27706b): `scripts/vazamento.py`, `scripts/reprodutibilidade.py`,
  `suplementar.tex`, as tabelas antes/depois e as de reprodutibilidade, e os CSV de `dados/` que eles
  geravam.

## Achados que o aluno precisa conhecer

0. **Calibração com as mesmas prevalências do teste (exp_055).** Corrigido no exp_056, que é o
   que o texto usa (MRQ do exp_056; referências do exp_055 ou da reexecução no Linux, que não usam
   os lotes de calibração). O texto não menciona mais o exp_055.
1. **Escolha da configuração principal com os mesmos lotes de teste.** É um viés de seleção a favor
   do MRQ; o texto declara isso e propõe confirmar com novas sementes (primeira atividade do
   cronograma).
2. **SEN degenerado.** Em `metafeats.py` (exp_054/055), a perturbação do prior multiplica todas
   as classes pelo mesmo fator e renormaliza, o que devolve o prior original. As 4c variações e os
   2 resumos ficam nulos (≤ 2e-15 nas 30 bases binárias). O SEN efetivo = estimativa do EM +
   variação entre metades do lote. O texto descreve isso; corrigir exige rodar o SEN de novo.
3. **Número de classes.** Não explica o desempenho relativo do MRQ (Spearman da razão de AE
   MRQ-EMQ (GBR)/EMQ com o nº de classes: −0,16, p = 0,31; −0,28, p = 0,13 sem duplicatas). Com
   k ≥ 46, o PCC tem rank médio menor que o do MRQ-EMQ (GBR) (Wilcoxon p = 0,938, 7 bases); com
   k ≥ 50, também o CC (0 x 6, p = 0,031 sem correção), mas são 6 bases da Amazon, 5 delas
   subamostras quase idênticas (no Apêndice C). O nome `nclasses_10` dessas subamostras engana: os
   arquivos têm 50 classes (conferido).
4. **Binário.** MRQ-EMQ (GBR) empata com o EMQ (15 x 15, p ajustado 0,382); melhor que 6 das 8
   referências. Multiclasse: melhor que as 8 (Wilcoxon-Holm), inclusive sem as 9 bases quase
   duplicadas (p = 0,0117 contra o EMQ-BCTS); o Nemenyi não o separa do EMQ.
5. **Desajuste calibração/teste.** Correlação de Spearman 0,17 (p = 0,367) com a razão de AE,
   sem significância; o desajuste correlaciona 0,81 com o AE do EMQ.

## Como regenerar

`cd quali && make` (tabelas, figuras e main.pdf com apêndices). `make zip` gera
`quali_overleaf.zip` na raiz do repositório (main.tex na raiz). Análise custosa sob demanda:
`make features`. O nome do modelo fica em `scripts/config.py`; capa em `dados_capa.tex`;
cronograma em `cronograma.csv`.

## Pendências com o aluno

2. Ler as entradas "% VERIFICAR" do `referencias.bib`.
3. Confirmar a regra de escolha da configuração principal (menor rank médio na média dos dois
   cenários). Alternativa: fixar uma configuração por cenário (binário MRQ-EMQ (GBR), multiclasse
   MRQ-SEN (GBR)), o que aumenta o viés de seleção.
4. Decidir se corrige o SEN (nova rodada só com o SEN) antes da dissertação.
5. Espaçamento 1,5: o texto usa \onehalfspacing (padrão LaTeX/abnTeX2); com o 1,5 do Word
   passaria de 15 páginas.

## 12/11/2026 — 2ª rodada (pedidos do aluno)

Fundamentação expandida e introdução reorganizada; 70 mudanças registradas em `mudancas_orientador.md`. Texto: 15 páginas sem a capa (última página quase cheia). Pendente: escolha do título (alternativas propostas), nome na capa e situação do artigo IBERAMIA no .bib.

## 12/11/2026 — capa, páginas e Figura 4

- Decisões do aluno: nome "Julio Cesar Riveros Cardus"; título "Aprendendo a quantificar a partir de metacaracterísticas da distribuição de escores".
- Contagem de páginas: o TeX local (TeX Live 2023 do sistema) não tinha a hifenização do português, e o Overleaf usa TeX Live 2026; com a última página cheia, o Overleaf passava para 16. Para medir como no Overleaf, o script de compilação local usa um formato pdflatex com a hifenização do português (padrões do hyph-utf8 baixados do repositório tex-hyphen para a árvore TEXMFHOME do job e formato em TEXMFVAR do job). Folga aberta: cerca de 14 linhas na última página de referências (página 15 sem a capa).
- Figura 4 reduzida de forma visível (cerca de 5,6 cm de altura no PDF).
- Pendências: situação do artigo IBERAMIA no .bib ([PREENCHER]); ler as entradas % VERIFICAR.

## 12/11/2026 — reunião com o orientador (16h23)

- Título de volta ao do MRQ (enviado à Fabiana); introdução em funil: constatações (ii) e (iii) encurtadas e sem figura; §4 só com trabalhos no nível do batch (MLQ, HistNetQ, QuaNet, RQ como stacking), Gomes só na 2.3; retomada da constatação (iii) antes da hipótese; hipótese sem o critério do erro absoluto.
- Seções 2.3 e 2.4 unidas ("Meta-aprendizado e trabalhos relacionados"), com o stacking explicado na frase do RQ; motivo dos histogramas do KDEy-ML na 2.2; frase na 3.2 sobre a HistNetQ (não agregativa) fora da avaliação.
- QuaNet e HistNetQ conferidas nos artigos (arXiv 1809.00836 e 2403.15123); KDEy no resumo do arXiv 2401.00490.
- `make tabelas` refeito: tabelas idênticas; só mudaram as três figuras que o aluno aumentou (Fig. 3, Fig. 4 e ablação).
- Páginas: referências terminam na página 15 (sem a capa) com cerca de 20 linhas livres.
- Pendências: título exato do formulário; QuaNet fora da avaliação; "quantificadores" × "quantificadores de referência"; "como no stacking" na 3.1 e na Discussão; Figura 4 (manter, boxplots ou remover); [PREENCHER] do IBERAMIA; % VERIFICAR.
- Depois da reunião (pedidos do aluno): constatação (ii) com as citações de Schumacher et al. (2025) e González et al. (2024) e sem os números (corrige a Mudança 84); Figuras 1 e 2 com a largura do texto; capa sem o rótulo "TÍTULO:". Mudanças 94–97. Referências terminam na página 15 com cerca de 17 linhas livres.
- Figura 4: recomendada ao aluno a diferença pareada AE(MRQ-EM1 (GBR)) − AE(EMQ) por dataset em cada prevalência (prévia fora do texto); decisão pendente.
- Figura 4 no texto, para avaliação do aluno: diferença pareada AE(MRQ-EM1 (GBR)) − AE(EMQ) por dataset em cada prevalência (`scripts/analise.py`, figura_prevalencia_pareada; arquivo ae_prevalencia_binario_pareada.pdf), com frase gerada na 4.1 (macros \BinPar*). A curva de médias continua gerada. Mudanças 98–99. Referências terminam na página 15 com cerca de 11 linhas livres.
- Figura 4 maior (pedido do aluno): largura total e 3,4 polegadas de altura (`scripts/analise.py`, figura_prevalencia_pareada); +1,5 cm no PDF. Figuras 3 e 4 juntas na página 10. Referências terminam na página 15 com cerca de 3 cm livres no PDF local. Mudança 100.

## 13/11/2026 — reunião com o orientador (16h33)

- Áudio transcrito em `reuniao_2026-11-13/` (faster-whisper large-v3 num ambiente temporário do job; duas passagens).
- Frases do RQ reescritas na introdução e na 2.3 ("tenta ajustar"; estimativas de vários batches; RQ proposto para a quantificação multirrótulo). Mudanças 101–103.
- Ajuste ao limite de páginas: a explicação de "multirrótulo" ficou fora (a última referência passava para a página 16). Referências terminam na página 15, como antes (cerca de 4 linhas de referência livres).
- Figura 4 (diferença pareada) aprovada como está; o orientador avisou que ela vai gerar perguntas na arguição.
- Pendente do aluno: enviar o texto à banca (avisar o Prof. Marcelo do limite de 15 páginas da normativa); [PREENCHER] do IBERAMIA no .bib; % VERIFICAR.
- Pedido do aluno (13/11): tiradas as marcas de texto inacabado: nota [PREENCHER] da referência do SMQ; "ainda precisam ser confirmadas" → "estão sujeitas a viés de seleção" (frase gerada); SEN "com a perturbação aplicada a cada classe separadamente"; cronograma "Consolidação dos resultados experimentais". Mantidos de propósito: título da Seção 5 ("Considerações parciais...", pedido do orientador em 11/11), a descrição da perturbação sem efeito no SEN (3.1 e Apêndice D) e as limitações da Discussão. Mudanças 104–107.

## 23/11/2026 — Fase 5: apresentação da qualificação

- Pasta nova `quali/apresentacao/` (ver README): figuras refeitas no estilo do IBERAMIA (`figuras.py`, com conferência dos ranks contra `resumo_*.json`), roteiro e perguntas em `conteudo.py` (números por extenso gerados das macros), deck em `project/` (`gerar_slides.py`), app de estudo (`app/build_app.py`) e `roteiro_qualificacao.md`.
- Deck: 30 slides principais (Introdução, Fundamentação, Métodos, Resultados, Considerações e contribuições, Cronograma) + 8 de reserva; roteiro de 2.749 palavras (~25 min, dentro dos 20–30 da normativa) nas notas do apresentador. https://claude.ai/artifact/VfnekXhvBPzjjBuuZg15SB
- App de estudo (FSRS, roteiro, 27 perguntas, números e conceitos; voz e resposta falada em pt-BR): https://claude.ai/artifact/SNGxbGFMWQC9eacFgQEP5z
- Conferido: o exp_055/056 codifica treino e teste juntos (sem o problema de rótulos encontrado no exp_040 do IBERAMIA).
- Pendências do aluno: data da qualificação (campo em Ajustes do app); revisar o roteiro e as respostas sugeridas (as que propõem trabalho futuro são propostas, não decisões); decidir com o orientador o que dizer sobre o SMQ diante do problema de codificação do exp_040.

## 24/11/2026 — Fase 5: slides refeitos sem cara de IA

- Pedido do aluno: os slides tinham grandes espaços em branco e cara de feitos por IA. Não havia guia visual, só o `guia-de-escrita.md`; as regras agora estão em `quali/guia-de-slides.md`, tiradas do PDF do IBERAMIA.
- `apresentacao/gerar_slides.py` reescrito: fundo branco, faixa com título e "n / 30", corpo centrado na altura útil, um elemento dominante por slide. Saíram as grades de cartões, os rótulos em caixa alta, as pílulas, as caixas creme e o slide vinho da hipótese.
- Novos elementos, todos gerados dos dados: barras do APP (21 prevalências), mapa de calor da ablação (conjunto × regressor, com as médias conferidas contra as macros `\BinAblRank*` e `\McAblRank*`) e fluxo curto na hipótese.
- Conteúdo, títulos, números e roteiro sem mudança; o app de estudo não precisou ser refeito. Deck publicado no mesmo link (versão 6).

## 24/11/2026 — Fase 5: roteiro falado mais natural

- Pedidos do aluno, todos aplicados em `apresentacao/conteudo.py`:
  - roteiro sem ":" e ";", com conectores no lugar;
  - primeira pessoa do plural ("usamos", "esperamos consolidar");
  - abertura menos formal ("Olá a todos...");
  - exemplo do CC com verdadeiros positivos, falsos negativos e falsos positivos, e a frase da mudança na probabilidade a priori traduzida do roteiro do SMQ;
  - "Vamos aos resultados" no lugar de "Passo aos resultados".
- As 27 respostas das perguntas seguiram a mesma regra.
- Cada slide manteve o número de trechos, de modo que os cartões do app conservam o progresso. O roteiro tem 2.974 palavras, cerca de 25 minutos.
- Stacking: alinhado ao texto da quali (Seção 3, "usa a saída de um quantificador como entrada do regressor, como no stacking"), nas falas e nos slides 12 e 23.
- Números que estavam por extenso à mão passaram a vir das macros: "trinta datasets" em dois slides, "cinco por cento" e "terceiro" na ablação (com conferência), e "quinhentos", "dezesseis", "sete" e "vinte e quatro" nas perguntas.
- Slide 9: pontos do simplex com a cor da mistura das três classes, vértices rotulados e folga mínima até as arestas garantida no script.
- App: instruções por slide atualizadas para o layout novo; tirados textos herdados do app do IBERAMIA ("Plano até quinta", "reserva 14 a 18", "prova em 4 dias").
- Deck e app republicados nos mesmos links. Depois, a pedido do aluno, a abertura passou de "Olá a todos" para "Boa tarde a todos" (a qualificação será à tarde).
- App: cada cartão do roteiro mostra a miniatura do slide ao lado da pergunta (toque amplia). As miniaturas saem de `app/miniaturas.py` e são publicadas junto com o app em `slides/<id>.webp`.

## 25/11/2026 — Fase 5: ajustes pedidos pelo aluno nos slides

- Slide 5: constatação (iii) agora diz "Nos quantificadores agregativos, o erro depende...", no slide e na fala; a fala explica de passagem que agregativos partem das predições de um classificador, e a do slide 10 diz que todas as referências são agregativas. O texto da quali (introdução) continua com "o erro dos quantificadores", sem "agregativos".
- Textos em cinza maiores: legendas 28 px, notas 30 px, rodapés 26 px, subtítulos dos diagramas e meses do cronograma 28 px (caixas do diagrama do MRQ com 184 px de altura). `guia-de-slides.md` atualizado.
- Slide 12: tabela com a coluna do MLQ (Maletzke et al., 2020), como descrito na Seção 2.3 do texto, e uma frase sobre ele na fala.
- Miniaturas e app refeitos; deck e app republicados.
- App: na resposta falada, "score" e "scores" (pronúncia em inglês) valem como "escore" e "escores" (`NEUTRO` em `app/build_app.py`).
- Slide 4, a pedido do aluno: a fala do exemplo do CC ficou só com os verdadeiros e os falsos positivos (sem os falsos negativos e sem "bem maior").
- Nova pergunta A no app ("hipoteses"): o que significa o erro depender das hipóteses que cada método faz sobre a distribuição dos escores (ACC: taxas de acerto do treinamento; EM: calibração; DyS e KDEy: mistura das distribuições das classes), com base na Seção 2.2.

## 25/11/2026 — Fase 5: preparação para as perguntas (slides 20 a 23)

- O orientador garantiu ao aluno que vão perguntar sobre os slides 20 a 23. Foram para o app 14 perguntas novas e uma resposta reescrita (agora são 42):
  - escores sintéticos;
  - se todos os métodos usam os mesmos escores (conferido no código do exp_055);
  - prevalência zero e faixa central (slide 20);
  - ablação (slide 21);
  - variância, média, haberman e escolha dos datasets (slide 22);
  - eta ao quadrado, diferença entre metades e importância por impureza (slide 23);
  - hipótese para o gradient boosting no multiclasse.
- Novo `apresentacao/extremos.py` → `figuras/extremos.json`, a partir dos resultados por batch. Na prevalência 0, o EMQ estima menos de 0,001 em 57% dos batches, contra 9% do MRQ-EM1 (GBR). Isso explica por que o MRQ só erra menos em 17% dos datasets em p = 0 e em 80% em p = 0,05.
- Corrigida no caminho uma suposição: a diferença entre metades do SEN é um valor absoluto (sempre positivo, maior perto de 0,5), e não algo centrado em zero.
- Respostas que dependem de decisão do aluno estão marcadas na nota do cartão: a motivação para deixar os escores sintéticos e o teste com florestas uma por classe.
- Banca simulada (pedido do aluno): 30 perguntas em ordem de arguição (`BANCA` em `conteudo.py`), na aba Estudo do app com as respostas recolhidas e em `roteiro_qualificacao.md`. Quatro cartões novos: como se obtêm os escores out-of-fold e quem os usa (5 partições; ACC, PACC, FM, DyS, KDEy-ML e EMQ-BCTS também usam predições out-of-fold), leitura do gráfico do slide 20, por que não houve teste por faixa e para que servem as outras metacaracterísticas (a importância é do RF, não do GBR da configuração principal). O app tem agora 46 perguntas.
- App (pedido do aluno): nos cartões do roteiro e das perguntas, "Digitar a resposta" confere o texto escrito com a mesma conta da resposta falada (`speechScore` e os limiares de rigor). Na resposta digitada, acentos não contam (`SEM_ACENTO` em `app/build_app.py`); números em algarismos valem como por extenso.
