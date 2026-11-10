# PROGRESSO: Exame de Qualificação

Instruções mestras: [INSTRUCOES.md](INSTRUCOES.md). Guia de estilo: [guia-de-escrita.md](guia-de-escrita.md).
Detalhes da Fase 0: [fase0_reconhecimento.md](fase0_reconhecimento.md).

## Estado das fases

| fase | estado | data |
|---|---|---|
| 0 Reconhecimento | concluída | 09/11/2026 |
| 1 Seleção de modelos | substituída por decisão do aluno: só o exp_055 entra | 09/11/2026 |
| 2 Experimento final | exp_055 (com vazamento) e exp_056 (MRQ corrigido) concluídos: 900 + 1200 tarefas cada | 10/11/2026 |
| 3 Escrita | versão com o exp_056: 15 páginas de texto + 9 de apêndices (24 no total) | 10/11/2026 |
| 4 Revisão como banca | concluída: REVISAO.md e quali_overleaf.zip | 10/11/2026 |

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
  como as metacaracterísticas variam com a prevalência, tabela por base (linhas = bases,
  colunas = métodos), gráficos com o nome MRQ. O que não coube nas 15 páginas foi para
  `suplementar.tex` (material suplementar, fora do limite).

## Achados que o aluno precisa conhecer

0. **Calibração com as mesmas prevalências do teste (exp_055).** Binário: mesma grade de 21
   prevalências; multiclasse: os dois UPP com random_state = semente (vetores 100% iguais).
   O MRQ acertava a prevalência exata com frequência (mediana de 30,8% dos lotes, EMQ 0,8%).
   exp_056 (calibração independente) concluído em 10/11/2026: servidor + máquina local
   (`experiments/exp056_local/`) + 1 tarefa extra; junção em `juntar_056.py`. O texto usa o MRQ do
   exp_056 e as referências do exp_055 (`config.FONTE_MRQ = "exp056"`). Resultado: binário, o MRQ
   empata com o EMQ; multiclasse, 2 configurações GBR significativas (Wilcoxon), mas não sem as 9
   bases quase duplicadas (p = 0,105) e não pelo Nemenyi. Ablações retomadas (SIGCONT).

1. **SEN degenerado.** Em `metafeats.py` (exp_054/055), a perturbação do prior multiplica todas
   as classes pelo mesmo fator e renormaliza, o que devolve o prior original. As 4c variações e os
   2 resumos ficam nulos (≤ 2e-15 nas 30 bases binárias). O SEN efetivo = estimativa do EM +
   variação entre metades do lote. O texto descreve isso; corrigir exige rodar o SEN de novo.
2. **Reprodutibilidade entre máquinas.** O multiclasse rodou em 3 máquinas. Reexecutando no
   servidor 2 tarefas do Windows (mhr e cmc, rep 1): 13 de 17 métodos idênticos; PWK e os 3 SEN
   variam até 0,0009 no AE médio da tarefa (`scripts/reprodutibilidade.py`).
3. **Número de classes.** Com k crescente, RF e ET melhoram de posição e GBR piora; os baselines
   pioram. Os dois últimos pontos (k ≥ 46 e k ≥ 50) dependem quase só das bases amazon.
4. **Limite de resolução de RF/ET.** No multiclasse, RF e ET erram mais que o EMQ nas bases em que
   o EMQ já erra pouco (isolet, digits); GBR não tem esse problema.
5. **Desajuste calibração/teste.** No binário, a vantagem do MRQ some nas bases difíceis, em que
   as metacaracterísticas dos lotes de calibração (escores out-of-fold) e de teste divergem.

## Como regenerar

`cd quali && make` (tabelas, figuras, main.pdf e suplementar.pdf). `make zip` gera
`quali_overleaf.zip` na raiz do repositório (main.tex e suplementar.tex na raiz). Análises
custosas sob demanda: `make features`, `make repro`. O nome do modelo fica em
`scripts/config.py`; capa em `dados_capa.tex`; cronograma em `cronograma.csv`.

## Pendências com o aluno

1. **Nome completo do aluno** para a capa (ainda é um marcador em `dados_capa.tex`).
2. Ler as entradas "% VERIFICAR" do `referencias.bib`.
3. Decidir se corrige o SEN (nova rodada do exp_055 só com o SEN) antes da dissertação.
4. Espaçamento 1,5: o texto usa \onehalfspacing (padrão LaTeX/abnTeX2) e fecha em 14 páginas;
   com o 1,5 do Word passaria de 15.
