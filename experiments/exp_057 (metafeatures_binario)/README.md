# exp_057: o que o regressor do MRQ precisa ver (binário)

Motivação: colocações da banca da qualificação (`dissertacao/COLOCACOES_BANCA.md`, B5 a B10).

1. Um regressor que recebe os atributos do batch, sem classificador e sem escores, estima a
   prevalência tão bem quanto o MRQ atual? E um que recebe os escores sem resumo? Hipótese do
   aluno: não; o experimento confirma ou refuta.
2. Do modelo mais simples (só a média dos escores) às metacaracterísticas de quantificação: o que
   cada degrau acrescenta, e a que custo computacional?
3. Como o resultado muda com o tamanho do batch e com o número de batches de treinamento?

## Protocolo

Idêntico ao exp_056 binário, portanto pareado com ele e com as referências do exp_055: 30
datasets, 30 repetições, divisão 70/30 estratificada com semente 42 + rep, padronização com o
treinamento, regressão logística (LR) como classificador, escores out-of-fold com até 5
partições, 1008 batches de teste do APP (21 prevalências × 48, rng = semente) e 1008 batches de
treinamento com prevalência U(0, 1) (rng = semente + 1 000 000), de 500 exemplos cada.
As funções de dados, batches, EM e referências vêm do exp_055 e do exp_056, importadas sem
alteração. A configuração `ctrl056|GBR` é a réplica exata do MRQ-EM1 (GBR) do exp_056 e serve de
conferência em toda tarefa.

Metacaracterísticas: ver `grupos.py` (docstring). Três famílias:
- descritivas (só os escores do batch): média, variância, assimetria e curtose, quantis,
  histograma, decisão, PyMFE e os escores ordenados;
- de quantificação (usam o treinamento como referência): CC, ACC, PACC, EM1, DyS, as sete
  estimativas clássicas, SEN (como no exp_056), SEN corrigido, trajetória do EM e curva de
  verossimilhança;
- de atributos (sem classificador): média de cada atributo, quatro momentos de cada atributo e o
  grupo statistical do PyMFE resumido entre atributos.

No binário só entra a classe positiva (a negativa é espelho). Regressores, todos com uma saída
(a prevalência da classe positiva, cortada em [0, 1]): LIN (RidgeCV, α de 1e-6 a 1e3), RF e ET
(300 árvores, mínimo de 2 exemplos por folha) e GBR (200 estágios), com as metacaracterísticas
padronizadas nos batches de treinamento, como no exp_056.

## Partes

| parte | o que varia | conjuntos × regressores | referências |
|---|---|---|---|
| principal | nada (n = 500, B = 1008) | 28 × 4 + `ctrl056` | exp_055 (pareadas) |
| tamanho | n ∈ {50, 100, 250, 1000} | 12 × 4 | 8 agregativas (exp_055) e DMx, MLPE; em n = 500 só as não agregativas |
| nlotes | B ∈ {100, 250, 500, 2000, 4000} | 7 × 4 | as da parte principal (mesmo teste) |
| naoagreg | nada (n = 500) | — | HDx, última na fila |

O HDx saiu da parte tamanho depois do piloto: medido com a máquina cheia, custa cerca de 6 s
por batch no semeion e 1 s no spambase, e nos cinco tamanhos acrescentaria de 10 a 20 horas.
Ele serve à comparação com os não agregativos (próxima etapa) e roda só em n = 500, na parte
naoagreg, que pode ser cancelada sem afetar as outras. Os arquivos da repetição 1 da parte
tamanho gravados antes da mudança (n = 50, 100 e 250 de alguns datasets) ainda têm linhas
`ref|HDx`; a análise as ignora.

Na parte nlotes, os B batches de treinamento são os B primeiros do mesmo gerador, e os 1008
primeiros coincidem com os da parte principal.

## Escopo final (30/11/2026, 17h36, pedido do aluno)

Só batches de 500 exemplos e 1008 batches de treinamento: rodam as partes principal e naoagreg
(HDx, também em n = 500). As partes tamanho e nlotes foram canceladas; o que o piloto gravou
delas está em `piloto_descartado/` e não entra na análise. O código delas continua em `rodar.py`.

## Como rodar

```bash
setsid nohup python -u rodar.py --partes principal naoagreg --workers 32 >> run.log 2>&1 < /dev/null &
python conferir_piloto.py      # reprodução do exp_056 e do exp_055 na repetição 1
python agregar.py && python analisar.py   # agg/ e relatorio_principal.md
python analisar_sensibilidade.py          # relatorio_sensibilidade.md (tamanho e nlotes)
```

Tem resume por arquivo: `resultados/<parte>/<dataset>__rNN[__nNNNN|__BNNNN].npz`. Cada arquivo
guarda a prevalência real e a estimada da classe positiva em cada batch de teste e os tempos de
cada etapa (extração de cada grupo, ajuste e predição de cada configuração, ajuste e estimativa
das referências). O piloto (repetição 1) rodou com `--checar055`, que acrescenta as referências
agregativas em n = 500 nos arquivos da repetição 1 da parte principal, só para conferência.
