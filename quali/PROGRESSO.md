# PROGRESSO: Exame de Qualificação

Instruções mestras: [INSTRUCOES.md](INSTRUCOES.md). Detalhes da Fase 0: [fase0_reconhecimento.md](fase0_reconhecimento.md).

## Estado das fases

| fase | estado | data |
|---|---|---|
| 0 Reconhecimento | concluída | 09/11/2026 |
| 1 Seleção de modelos | substituída por decisão do aluno: só o exp_055 entra (ver Decisões) | 09/11/2026 |
| 2 Experimento final | exp_055 rodando (binário quase pronto; multiclasse em andamento) | 09/11/2026 |
| 3 Escrita | rascunho completo compilado (14 páginas); PARADA aguardando revisão | 09/11/2026 |
| 4 Revisão como banca | não iniciada | |

## Decisões do aluno (09/11/2026)

- Um único modelo: o antigo NoSyn, renomeado. SMQ e MoSS estão fora da qualificação.
- Só o exp_055 importa; as ablações 050–054 e suas inconsistências não entram no texto.
- Título no formato "SIGLA: significado". Nome proposto: MRQ (Metafeature Regression Quantifier);
  título provisório no texto: "MRQ: quantificação por regressão sobre metacaracterísticas da
  distribuição de escores" (o aluno gostou de "Meta-quantificação: ... por regressão sobre
  metafeatures da distribuição de scores" e do formato com a sigla). Falta confirmar a expansão.
- Não há .bib nem modelo LaTeX: o .bib foi montado do zero, só com entradas verificadas
  (todas marcadas "% VERIFICAR"); a formatação segue a normativa em formatacao.tex.
- Teste estatístico a critério do Claude, com diagrama CD: Friedman + Iman-Davenport, Nemenyi
  com diagrama CD (α = 0,05) e, como complemento (Benavoli et al., 2016), Wilcoxon + Holm de
  cada configuração do MRQ contra o baseline de melhor rank médio.
- O aluno compila no Overleaf; localmente o PDF é conferido com uma árvore TeX temporária.

## Como regenerar

`cd quali && make` (agrega o exp_055, gera macros/tabelas/figuras e compila). `make zip` gera
`quali_overleaf.zip` na raiz do repositório. O nome do modelo fica em `scripts/config.py`
(NOME_MODELO); o título e os dados da capa, em `dados_capa.tex`; o cronograma, em `cronograma.csv`.
Todo número de resultado vem de `tabelas/numeros.tex` (gerado); todo número do protocolo vem de
`tabelas/protocolo.tex` (lido do código do exp_055). As frases que dependem da direção do
resultado (significância, qual conjunto é melhor) também são geradas.

## Estado do exp_055 (09/11/2026, 03:38)

- Binário: 821/900 tarefas; análise parcial com 28 bases.
- Multiclasse: 0/1200 (começa pelas bases mais caras; estimativa de 1 a 2 dias, ou mais
  enquanto as ablações 052.2 e 053 multiclasse disputarem a CPU).
- Pausar as ablações foi bloqueado pela permissão do modo automático; o aluno pode rodar
  `kill -STOP -2370202 -2370203` (retomar com `kill -CONT -2370202 -2370203`).

## Pendências com o aluno

1. Confirmar nome/expansão do modelo (MRQ = Metafeature Regression Quantifier) e o título.
2. Aprovar os objetivos revisados (Seção 1.1), sem a parte de SMQ.
3. Dados da capa: nome completo, orientador (README: Willian Zalewski), coorientador, ano.
4. Cronograma: meses até a defesa (hoje nov/26 a jun/27, a confirmar).
5. Origem das 16 bases multiclasse locais (o texto diz "repositórios públicos como o OpenML").
6. Bases multiclasse quase duplicadas (digits ×2, letter ×2, fashion-mnist ×3, amazon ×6):
   manter as 40 ou fazer análise de sensibilidade sem as duplicatas?
7. Logos na capa (extraídos da qualificação de I. Lorena): manter?
8. Ler as entradas "% VERIFICAR" do referencias.bib.
9. Espaçamento 1,5: o texto usa \onehalfspacing (padrão LaTeX/abnTeX2), 14 páginas. Com o
   1,5 do Word o documento iria a 15 páginas, e o multiclasse ainda vai acrescentar conteúdo.
