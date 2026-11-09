# Fase 0: reconhecimento (09/11/2026)

Somente leitura. Fontes: README, `experiments/exp_050` a `exp_055`, `experiments/selecao_qualificacao/`
(análise feita numa sessão anterior), `docs/papers/lorena_2025.pdf` (qualificação de uma colega com o
mesmo orientador, usada como referência de formato).

## 1. Problema e método, como entendidos

Quantificação (estimativa de prevalência de classes em lotes não rotulados) sob mudança de prior
(*prior probability shift*). O método da dissertação trata a quantificação como **regressão em nível de
lote**: para cada lote, extrai metafeatures da matriz de scores do classificador (sem os rótulos do
lote) e um regressor (RF, ET ou GBR) prevê o vetor de prevalências. O regressor é treinado em lotes
de calibração amostrados do próprio treino, com scores *out-of-fold* (`cross_val_predict`).

- **NoSyn** (`nosyn_{rf,et,gbr}`): regressor só sobre as metafeatures (sem dados sintéticos).
- **SMQ** (`smq_*`): MoSS base (RF treinado em curvas de scores sintéticas, `moss_binario_lite.pkl`)
  + calibração: `smq_base` (MoSS puro), `smq_iso` (isotônica sobre o MoSS), `smq_{rf,et,gbr}`
  (regressor sobre [predição do MoSS | metafeatures]).
- Metafeatures **intrínsecas** (entram no MoSS): momentos (4/classe), quantis, decisão.
  **Relativas** (usam scores OOF e rótulos do treino; só no NoSyn e no calibrador do SMQ):
  emq1 (estimativa final do EMQ), emq2 (trajetória), emq3 (4 inicializações), lik (curva de
  log-verossimilhança), sens (sensibilidade do EMQ ao prior e a metades do lote), strat, mmd, pair.
- Observação importante para a banca: `emq1` e `sens` contêm a estimativa do EMQ; o NoSyn com essas
  variantes é, na prática, uma **correção aprendida do EMQ**.

## 2. Protocolo experimental

| | binário | multiclasse |
|---|---|---|
| datasets | 30 UCI (QuaPy) | 40 (24 QuaPy + 16 locais; spectrometer ausente) |
| split | 70/30 estratificado, semente 42+rep, StandardScaler | idem (poker_hand limitado a 50 000 de treino) |
| classificador | LR(max_iter=1000), único para todos os métodos | idem |
| scores OOF | `cross_val_predict`, k = min(5, menor classe) | cv = 5 fixo |
| lotes de calibração | APP, grade de 21 prevalências × 48 = 1008, 500 inst., rng = semente+1 000 000 | UPP, 1000, 500 inst., rng = semente |
| lotes de teste | APP, 1008, 500 inst., rng = semente | UPP, 1000, 500 inst., rng = semente |
| métrica | AE do lote (média de \|p̂−p\| nas classes) | idem |

## 3. Inventário de resultados (classificador LR)

| exp | binário | multiclasse (LR) |
|---|---|---|
| 050 | 30 ds × 30 reps; 7 baselines + smq_* + nosyn_* (momentos); **sem EMQ_BCTS** | 33/40 ds, 1–12 reps (incompleto) |
| 051 | 30 × 30; variantes atual/pymfe/ambas; SMQ + NoSyn | 1 ds × 4 reps |
| 051.2 | 30 × 30; pymfe sem sparsity | — |
| 052 | 30 × 30; 8 variantes (momentos, quantis, decisão, drift, combinações) | **só RF** (sem LR) |
| 052.2 | 30 × 30; completo_pymfe sem sparsity | 40 ds, 2–10 reps, só NoSyn (**ainda rodando**) |
| 053 | 30 × **15**; 45 variantes | 34 ds, 1–3 reps, só NoSyn (**ainda rodando**) |
| 054 | 30 × **5**; 29 variantes, **só NoSyn** | 17 ds, 1–5 reps (+ arquivo de 15 ds × 5) |
| 055 | **rodando** (iniciado 09/11 02:03): 3 variantes × 3 regs + 8 baselines, 30 × 30 | idem, 40 × 30 |

## 4. Inconsistências encontradas

1. **Repetições**: 30 (050–052.2), 15 (053), 5 (054). Como as sementes e os lotes são idênticos por
   repetição, as reps 1–5 formam um desenho **pareado** comum a todos.
2. **exp_054 rodou em outra máquina** (Windows, Python 3.14/3.13; `revezar.ps1`). A variante
   `momentos` do 054 não é bit-idêntica à do 050–053 (GBR difere em 146/150 pares dataset×rep, RF em
   7, ET em 0; diferença máxima de AE 0,0016). 050, 051, 051.2, 052 e 053 reproduzem-se exatamente.
3. **exp_054 binário só tem NoSyn** (rodado com `--sem-smq`, alteração não commitada em
   `ablacao_binario.py`). A hipótese "descartar SMQ" só pode ser testada no 051–053.
4. **Modelos duplicados entre experimentos** (ex.: `momentos` aparece em 050, 051, 051.2, 052, 053 e
   054). A análise anterior (k = 492) não removeu as duplicatas.
5. **052.2 multiclasse tem linhas duplicadas** (552 de 4176 grupos com 2000 lotes em vez de 1000,
   provavelmente resume repetido).
6. **pymfe**: a docstring do 054 diz "pymfe descartado" (base: 051), mas no 051.2 (sem a feature de
   sparsity) o pymfe ficou à frente de `momentos`. A narrativa precisa ser corrigida.
7. **Multiclasse**: ablações parciais (16 datasets em comum entre 050/052.2/053/054, 1–5 reps), só
   NoSyn, e o 052 multiclasse foi só com RF.
8. **Baselines diferem entre cenários**: binário com QuaPy (ACC, PACC, DyS); multiclasse com
   mlquantify (AC, FM, PWK) e EMQ do QuaPy. O exp_055 multiclasse retirou PAC, KDEyHD, KDEyCS e
   EMQ_MLQ do conjunto do 050.
9. Pequenas diferenças binário × multiclasse: rng da calibração (semente+1e6 × semente) e folds do
   OOF (k adaptativo × 5 fixo).
10. **O exp_055 já foi lançado antes da Fase 1** (seleção feita em `selecao_qualificacao/` sobre dados
    parciais), com checkpoint por (dataset, repetição), não por método.
11. Arquivos sem commit: diff em `exp_054/ablacao_binario.py`, `exp_054/ablacao_multiclasse.py`,
    logs/boxplots do 054, `exp_055/`, `selecao_qualificacao/`, `comparar_052_053_054.py`.

## 5. Ferramentas LaTeX

pdflatex e bibtex (TeX Live 2023) e pdfinfo: presentes. **Ausentes**: latexmk, `harvard.sty`/`dcu.bst`,
`newtxtext`/`newtxmath`, `babel-portuges`. Sem sudo. `tlmgr` existe (modo usuário a testar).
Sem `.bib` no repositório (`project/references.bib` vazio) e sem o modelo LaTeX do PGEEC.

## 6. Orçamento de páginas (15 no total, com capa)

| parte | páginas |
|---|---|
| Capa | 1 |
| 1 Introdução (problema, pertinência, hipótese, objetivos) | 2 |
| 2 Fundamentação teórica | 2 |
| 3 Materiais e Métodos (com figura do fluxo) | 3 |
| 4 Resultados alcançados (ablações + parcial do final) | 3,5 |
| 5 Resultados e contribuições esperadas | 0,75 |
| 6 Atividades e cronograma | 0,75 |
| Referências (espaço simples) | 1,5 |
| Folga | 0,5 |
