# PROGRESSO: Exame de Qualificação

Instruções mestras: [INSTRUCOES.md](INSTRUCOES.md). Detalhes da Fase 0: [fase0_reconhecimento.md](fase0_reconhecimento.md).

## Estado das fases

| fase | estado | data |
|---|---|---|
| 0 Reconhecimento | concluída, aguardando respostas (PARADA) | 09/11/2026 |
| 1 Seleção de modelos | não iniciada | |
| 2 Experimento final | exp_055 já rodando (lançado por sessão anterior, antes deste protocolo) | |
| 3 Escrita | não iniciada | |
| 4 Revisão | não iniciada | |

## Decisões tomadas

- (nenhuma decisão científica ainda; todas aguardam o aluno)

## Propostas da Fase 0 (aguardando escolha)

Títulos provisórios:
1. Meta-quantificação: estimativa de prevalências por regressão sobre metafeatures da distribuição de scores
2. Quantificação como regressão em nível de lote: metafeatures de scores e correção aprendida do EMQ
3. Aprendendo a quantificar com lotes de calibração: metafeatures de scores para estimativa de prevalências sob mudança de prior

Objetivo geral: propor e avaliar um quantificador baseado em regressão sobre metafeatures dos
scores de cada lote, comparando-o com quantificadores do estado da arte em cenários binários e
multiclasse.

Objetivos específicos:
1. Organizar famílias de metafeatures de lote (intrínsecas e relativas ao treino);
2. Medir, por ablação, a contribuição de cada família, do regressor e do pré-treino sintético (SMQ × NoSyn);
3. Comparar as configurações selecionadas com os baselines em 30 bases binárias e 40 multiclasse, LR, 30 repetições, com testes estatísticos;
4. Analisar em que condições o método ganha ou perde (nº de classes, faixa de prevalência, características das bases).

## Pendências com o aluno

Ver a lista de dúvidas no fim da resposta da Fase 0 (também abaixo, resumida):
- nome, orientador (README: Dr. Willian Zalewski), coorientador, data da quali, prazo da defesa;
- .bib (o repositório não tem) e modelo LaTeX do PGEEC (não está no repositório);
- permissão para instalar harvard/dcu, newtx, babel-portuges e latexmk em ~/texmf;
- manter ou pausar o exp_055 que já roda;
- parâmetros da Fase 1: pós-teste, α, N, reps comuns (1–5) × todas, conjunto de candidatos, papel do multiclasse;
- significado da sigla SMQ, referência do MoSS, artigo IBERAMIA (exp_041), diferença para a qualificação de Isabella Lorena;
- commit dos arquivos não versionados de exp_054/055 e selecao_qualificacao.
