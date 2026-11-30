# PROGRESSO: Dissertação

Guia: [GUIA_DISSERTACAO.md](GUIA_DISSERTACAO.md). Colocações da banca:
[COLOCACOES_BANCA.md](COLOCACOES_BANCA.md). Estrutura proposta: [ESTRUTURA_PROPOSTA.md](ESTRUTURA_PROPOSTA.md).
Histórico da qualificação: [../quali/PROGRESSO.md](../quali/PROGRESSO.md).

## Estado das fases

| fase | estado | data |
|---|---|---|
| D0 Colocações da banca, guia e estrutura proposta | concluída (estrutura aguarda o aluno) | 30/11/2026 |
| D1 exp_057: entradas e metacaracterísticas, binário | piloto rodando | 30/11/2026 |
| D2 Texto: capítulos de fundamentação (classificação, quantificadores, meta-aprendizado) | aguarda a estrutura | |
| D3 Texto: capítulos de resultados do exp_057 | aguarda os resultados | |
| D4 MRQ não agregativo × não agregativos e agregativos | aguarda D1 | |
| D5 Multiclasse | aguarda D1–D4 | |

## Decisões do aluno

30/11/2026 (relato das colocações da banca):
- Fazer da quali a dissertação completa, sem limite de páginas.
- Experimento novo agora, só no binário, pareado com o exp_056: atributos sem classificador,
  escores sem resumo, escada de metacaracterísticas com custo computacional, tamanho do batch.
- Depois: MRQ não agregativo × não agregativos e, em seguida, × agregativos.

## exp_057 (metafeatures_binario)

Pasta: `experiments/exp_057 (metafeatures_binario)/`. Código: `grupos.py` (metacaracterísticas),
`rodar.py` (partes principal, tamanho e nlotes, com resume por arquivo), `conferir_piloto.py`,
`corrigir_ctrl.py`, `agregar.py`, `analisar.py`. Ver o README da pasta.

30/11/2026:
- Piloto (repetição 1, 30 datasets, as três partes, `piloto.log`) lançado às 16h38.
- Conferência (`conferir_piloto.py`): batches de teste idênticos aos do exp_056; as 8 referências
  reproduzem o exp_055 até a precisão do float32 (3e-8). O controle `ctrl056|GBR` diferia do
  exp_056 em até 0,01 numa predição: o alvo da classe negativa era 1 − n₁/500, e o exp_056 usa
  (500 − n₁)/500, o que muda o desempate das divisões do GBR. Corrigido em `rodar.py` às 16h50;
  a linha do controle dos arquivos da repetição 1 foi refeita por `corrigir_ctrl.py`. As outras
  configurações usam só a classe positiva (alvo n₁/500, idêntico) e não mudaram. Também
  conferido: o código do exp_056, rodado de novo, reproduz o CSV dele até 1e-16.
- Rodada completa (repetições 2 a 30, as três partes, `run.log`) lançada às 16h51 com 32
  processos; fila: principal, depois tamanho, depois nlotes. Para retomar depois de uma queda,
  repetir o comando do README (o resume pula o que já existe).
- Leitura preliminar da repetição 1 (29 datasets, sem valor estatístico) em
  `relatorio_principal.md`: os conjuntos de atributos (`xmed`, `x4m`, `xmfe`) erram cerca de duas
  vezes mais que o MRQ-EM1 (GBR); `med|LIN` ≈ PACC e `dys` ≈ DyS, como a teoria prevê.

## Pendências com o aluno

Ver "O que depende do aluno" em ESTRUTURA_PROPOSTA.md e "Pontos de interpretação" em
COLOCACOES_BANCA.md.
