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
| `firat.py` | os quantificadores-base: CC, PCC, EMQ, KDEyML e os seis do Firat (AC, PACC, FM, MS, MM, HDy), com transformações, bins (15), limiares do MS (0 a 0,99) e perdas (L2, L1, Hellinger) do código R do autor |
| `calibracao.py` | QCal multiclasse e as variantes de normalização (`bruto`, `iso_soma`, `iso_proj`, `firat`, `iso_firat`) |
| `rodar.py` | o protocolo; importa do exp_056 (`multiclasse_mrq.py`) dados, divisão, classificador e batches de teste, sem alterar nada |
| `complementar_kdey.py`, `continuar.sh` | KDEyML nas tarefas gravadas antes de ele entrar no código (pasta `resultados_kdey/`); `continuar.sh` espera a rodada principal, refaz falhas e roda o complemento |
| `conferir_fm.py` | por que o FM do mlquantify (referência da quali) erra mais (`conferencia_fm.md`) |
| `testes_unitarios.py` | solucionadores contra SLSQP, recuperação exata, projeção no simplex, EMQ contra o do QuaPy |
| `conferir_piloto.py` | pareamento com as referências da quali e independência entre validação e teste (`conferencia.txt`) |
| `gerar_pagina.py`, `pagina/modelo.html` | página de resultados (`pagina/calibracao_multiclasse.html`), com médias e testes calculados de `resultados/` |
| `analisar.py` | análise da rodada completa: Wilcoxon pareado por dataset, Holm entre os 9 quantificadores-base (`<pasta>/relatorio.md`) |
| `analisar_piloto.py`, `comparar_protocolos.py` | relatórios do piloto (`relatorio_piloto.md`, `comparacao_protocolos.md`) |

## Protocolo padrão

Multiclasse do exp_055/056: 40 datasets, 30 repetições, divisão 70/30 estratificada (semente
42 + rep), StandardScaler, regressão logística (max_iter=1000), escores out-of-fold em 5 partes,
1000 batches UPP de teste (semente da repetição). Dois tamanhos de batch, decididos pelo aluno em
02/12/2026: **500** (os mesmos batches de teste do exp_055/056, pareados com as referências da
quali) e **100** (o do artigo do QCal). Calibração como no Algoritmo A.1 do QCal: n_val = 3
divisões estratificadas 70/30 do treino, R = 1100 batches UPP tirados dos 30%, do mesmo tamanho
dos de teste, 3300 pares por quantificador. Os classificadores (o principal e os 3 da validação)
servem aos dois tamanhos. Sementes da validação: divisão + 3 000 000 + k, UPP + 2 000 000 + k.
Erro: AE por batch (média do erro absoluto entre as classes).

Opções de linha de comando: `--n-val`, `--r-val`, `--tamanhos` (lista; cada tamanho vale para a
validação e o teste), `--saida` (pasta própria; não mistura com `resultados/`).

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

## KDEyML (incluído em 02/12/2026, a pedido do aluno)

Mesmo modelo do KDEyML do mlquantify usado na quali: uma KDE gaussiana (bandwidth 0,1) por classe
sobre os escores out-of-fold, densidades + 1e-10, prevalência = máximo da verossimilhança da
mistura no batch. O mlquantify maximiza com SLSQP na tolerância padrão; aqui, até a convergência
por gradiente projetado (problema côncavo, ótimo único; 1,2 ms por batch com 50 classes, contra
~0,5 s do SLSQP). No cmc (repetição 1, batch 500), o AE médio coincide com o da quali (0,08717); a
diferença por batch tem mediana 2,8e-6 e máximo 4,8e-5.

O KDEyML entrou no `firat.py` às 23h02 de 02/12, com a rodada completa em andamento: cada tarefa
abre um processo novo que relê o código, então as tarefas iniciadas depois o incluem, e os 9
quantificadores anteriores continuam idênticos (conferido no cmc). As tarefas anteriores (cerca de
150) recebem o KDEyML pelo `complementar_kdey.py`, que refaz a mesma tarefa só com ele.

## FM do mlquantify (conferência pedida pelo aluno)

`conferencia_fm.md` (8 datasets, repetição 1): o FM multiclasse do mlquantify 0.2.1, refeito,
reproduz a referência da quali batch a batch, e o vetor do batch de teste que ele monta é sempre
[fração de falsos, fração de verdadeiros, 0, ...] da matriz `escores > prevalências`: o
`CC().aggregate` conta os valores da matriz booleana como rótulos 0 e 1. Trocar só esse vetor não
resolve, porque a matriz do FM usa outra regra (uma classe por instância); com a mesma regra nos
dois lados, o erro fica no nível do FM do Firat.

## Diferenças em relação aos artigos (decisões deste experimento)

- Firat: escores de treinamento por validação cruzada em 5 partes (no R, 50 divisões ao meio),
  regressão logística do exp_055/056 (no R, LiblineaR), sem o ruído de 1e-4 em X (o NNLS não
  precisa dele).
- QCal: além dos batches de 100 do artigo, batches de 500, para parear com os batches de teste
  da quali.

## Custo

Tempo por tarefa no piloto (máquina dividida com outro usuário): de 0,5 a 1,4 min nos datasets
com até 10 classes e até ~6 mil instâncias; letter (26 classes) 4,9 min; amazon (50 classes)
13,3 min, quase tudo no MM (programação linear) e no MS (100 limiares); connect-4 (67 mil
instâncias) 0,6 min. Pelos logs do exp_056, os datasets grandes (fashion-mnist, Walking, isolet)
gastam a maior parte nos ajustes da regressão logística, que aqui são 24 por tarefa (o principal
e as 3 divisões de validação, cada um com 5 partes de validação cruzada). Estimativa da rodada
completa com o protocolo padrão: ~180 h de CPU, de 6 a 8 h com 32 processos.

## Estado

02/12/2026, 17h30: rodada completa lançada (decisões do aluno: batches de 500 e 100, n_val = 3,
16 processos, porque a máquina está dividida com outro usuário):

    setsid nohup python rodar.py --workers 16 --mem-gb 70 > run.log 2>&1 < /dev/null &

- Acompanhar: `grep -c ✅ run.log` (1200 tarefas) e `tail run.log`.
- Parar: `kill -- -<PGID>` (o PGID é o PID do `python rodar.py`; no lançamento, 1568550).
- Retomar: o mesmo comando; as tarefas com `.npz` gravado são puladas.
- Continuação agendada às 23h10 de 02/12: `setsid nohup bash continuar.sh 1568550 > continuar.log
  2>&1 < /dev/null &` (PID 2568803). Ela espera o fim da rodada principal, refaz o que tiver
  falhado e roda o complemento do KDEyML (`complemento.log`). Para parar tudo: primeiro
  `kill 2568803` (a continuação), depois `kill -- -1568550` (a rodada principal).
- Ao terminar: `python conferir_piloto.py resultados && python analisar.py` (grava
  `resultados/conferencia.txt` e `resultados/relatorio.md`; a análise junta `resultados_kdey/`).

Piloto (repetição 1), nas pastas `piloto_b500`, `piloto_b100` e `piloto_nval10_b500`. Rodou com
a versão do commit 847f993, de um tamanho de batch por execução e Hellinger por SLSQP. Com o
código atual, os comandos equivalentes são:

    python testes_unitarios.py
    python rodar.py --datasets cmc mhr wine-quality page_block digits Mfeat.csv letter yeast dataset_44478_amazon-commerce-reviews_seed_0_nrows_2000_nclasses_10_ncols_100_stratify_True.csv connect-4 --reps 1 --workers 8 --tamanhos 500 --saida piloto_b500
    python rodar.py --datasets cmc mhr wine-quality page_block digits Mfeat.csv yeast --reps 1 --workers 7 --n-val 10 --tamanhos 500 --saida piloto_nval10_b500
    python rodar.py --datasets cmc mhr wine-quality page_block digits Mfeat.csv yeast --reps 1 --workers 7 --tamanhos 100 --saida piloto_b100
    python conferir_piloto.py piloto_b500 && python analisar_piloto.py && python comparar_protocolos.py

Teste de regressão (02/12/2026): a versão atual, com `--tamanhos 500 100`, reproduz no cmc os dois
pilotos com diferença zero em 8 dos 9 quantificadores; no HDy, as estimativas brutas diferem em até
1,2e-7 (troca do SLSQP pelo SPG) e o AE médio de cada variante é igual até a 6ª casa.

04/12/2026: rodada principal e complemento concluídos, salvo as 30 tarefas do isolet, que falharam
no KDEyML por perda de precisão na projeção no simplex (densidades de até 4e15). Corrigido em
`kdey_simplex` e relançado: `python rodar.py --workers 16 --mem-gb 70 --datasets isolet`
(`run_isolet.log`). Depois: `python analisar.py && python gerar_pagina.py`.
