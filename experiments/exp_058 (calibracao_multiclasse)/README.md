# exp_058: calibração de quantificadores multiclasse (QCal + Firat)

Origem: reunião de orientação de 30/11/2026 (`dissertacao/reuniao_2026-11-30/resumo.md`). A linha
das metacaracterísticas ficou de lado; a proposta é calibrar quantificadores multiclasse unindo:

- **QCal** (Lorena, Maletzke e Zalewski, *On Binary Quantification Calibration*): regressão
  isotônica sobre a estimativa do próprio quantificador, aprendida em batches UPP de validação;
- **Firat (2016)**, *Unified Framework for Quantification* (arXiv:1606.00868): quantificação
  como regressão com restrições no simplex, y = Xπ, π ≥ 0, Σπ = 1.

A pergunta do orientador: depois de calibrar cada classe, como devolver o vetor ao simplex?
Normalização **isolada** (dividir pela soma, como no SMQ ISO) ou **combinada** (Firat: uma
minimização com a matriz que liga as classes)?

## Arquivos

| arquivo | o que faz |
|---|---|
| `firat.py` | os quantificadores-base: CC, PCC, EMQ e os seis do Firat (AC, PACC, FM, MS, MM, HDy), com transformações, bins (15), limiares do MS (0 a 0,99) e perdas (L2, L1, Hellinger) do código R do autor |
| `calibracao.py` | QCal multiclasse e as variantes de normalização (`bruto`, `iso_soma`, `iso_proj`, `firat`, `iso_firat`) |
| `rodar.py` | o protocolo; importa do exp_056 (`multiclasse_mrq.py`) dados, divisão, classificador e batches de teste, sem alterar nada |
| `testes_unitarios.py` | solucionadores contra SLSQP, recuperação exata, projeção no simplex, EMQ contra o do QuaPy |
| `conferir_piloto.py` | pareamento com as referências da quali e independência entre validação e teste (`conferencia.txt`) |
| `analisar_piloto.py`, `comparar_protocolos.py` | relatórios do piloto (`relatorio_piloto.md`, `comparacao_protocolos.md`) |

## Protocolo padrão

Multiclasse do exp_055/056: 40 datasets, 30 repetições, divisão 70/30 estratificada (semente
42 + rep), StandardScaler, regressão logística (max_iter=1000), escores out-of-fold em 5 partes,
1000 batches UPP de teste com 500 instâncias (semente da repetição). Calibração como no Algoritmo
A.1 do QCal: n_val = 3 divisões estratificadas 70/30 do treino, R = 1100 batches UPP de 500 tirados
dos 30%, 3300 pares por quantificador. Sementes da validação: divisão + 3 000 000 + k, UPP
+ 2 000 000 + k. Erro: AE por batch (média do erro absoluto entre as classes).

Opções de linha de comando para pilotos com outro protocolo: `--n-val`, `--r-val`, `--batch-val`,
`--batch-teste`, `--saida` (pasta própria; não mistura com `resultados/`).

Cada tarefa grava em `<saida>/tarefas/*.npz` as estimativas brutas de validação e de teste. Uma
variante nova de normalização pode ser calculada depois sobre elas, sem refazer classificadores.

## Variantes de calibração (`calibracao.py`)

| variante | o que faz |
|---|---|
| `bruto` | a estimativa do quantificador |
| `iso_soma` | regressão isotônica por classe e divisão pela soma (normalização isolada) |
| `iso_proj` | regressão isotônica por classe e projeção euclidiana no simplex (controle: não linear, sem matriz) |
| `firat` | X (K × K) por mínimos quadrados nos pares de validação, p̂ ≈ Xp; predição = argmin ‖p̂ − Xπ‖² no simplex (normalização combinada sobre as predições) |
| `iso_firat` | isotônica por classe e depois a normalização combinada sobre z, com X_z de validação cruzada entre as divisões de validação |

## Diferenças em relação aos artigos (decisões deste experimento)

- Firat: escores de treinamento por validação cruzada em 5 partes (no R, 50 divisões ao meio),
  regressão logística do exp_055/056 (no R, LiblineaR), sem o ruído de 1e-4 em X (o NNLS não
  precisa dele).
- QCal: batches de 500 (no artigo, 100), para parear com os batches de teste da quali.

## Custo

Tempo por tarefa no piloto (máquina dividida com outro usuário): de 0,5 a 1,4 min nos datasets
com até 10 classes e até ~6 mil instâncias; letter (26 classes) 4,9 min; amazon (50 classes)
13,3 min, quase tudo no MM (programação linear) e no MS (100 limiares); connect-4 (67 mil
instâncias) 0,6 min. Pelos logs do exp_056, os datasets grandes (fashion-mnist, Walking, isolet)
gastam a maior parte nos ajustes da regressão logística, que aqui são 24 por tarefa (o principal
e as 3 divisões de validação, cada um com 5 partes de validação cruzada). Estimativa da rodada
completa com o protocolo padrão: ~180 h de CPU, de 6 a 8 h com 32 processos.

## Estado

02/12/2026: código e piloto (repetição 1). Rodada completa aguarda as decisões do aluno
(ver `dissertacao/PROGRESSO.md`). Como reproduzir o piloto:

    python testes_unitarios.py
    python rodar.py --datasets cmc --reps 1 --workers 1
    python rodar.py --datasets mhr wine-quality page_block digits Mfeat.csv letter yeast --reps 1 --workers 8
    python rodar.py --datasets dataset_44478_amazon-commerce-reviews_seed_0_nrows_2000_nclasses_10_ncols_100_stratify_True.csv connect-4 --reps 1 --workers 2
    python rodar.py --datasets cmc mhr wine-quality page_block digits Mfeat.csv yeast --reps 1 --workers 7 --n-val 10 --saida piloto_nval10
    python rodar.py --datasets cmc mhr wine-quality page_block digits Mfeat.csv yeast --reps 1 --workers 7 --batch-val 100 --batch-teste 100 --saida piloto_batch100
    python conferir_piloto.py && python analisar_piloto.py && python comparar_protocolos.py
