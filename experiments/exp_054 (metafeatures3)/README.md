# exp_054 — terceira rodada de metafeatures (SMQ / NoSyn), binário

Ablação de metafeatures para o SMQ e o NoSyn, com o **mesmo protocolo** do
exp_050/052/053 binário, de modo que os resultados são diretamente
comparáveis com eles.

Este experimento é **autocontido e portátil**: não importa código dos outros
experimentos e não usa caminho absoluto nenhum. Basta o repositório.

---

## 1. Preparar a máquina

```bash
pip install numpy pandas scipy scikit-learn quapy==0.2.2
git lfs pull          # traz datasets/moss/lite/moss_binario_lite.pkl
```

O `.pkl` das curvas sintéticas é procurado nesta ordem:

1. variável de ambiente `MOSS_BINARIO_PKL`
2. `<raiz do repo>/datasets/moss/lite/moss_binario_lite.pkl`

Se ele não existir, o experimento **ainda roda**, mas só com os modelos
`nosyn_*` (o MoSS é o que define os `smq_*`). O script avisa.

Os 30 datasets binários vêm do QuaPy e são baixados sozinhos na primeira
execução (ficam no cache do QuaPy, em `~/quapy_data`).

## 2. Rodar

```bash
python moss54.py --classes 2                     # 1x, treina os 3 MoSS base
python ablacao_binario.py --clf lr --workers N   # N = nº de núcleos
python ablacao_binario.py --clf rf --workers N
python gerar_boxplots.py                         # boxplots de rank
```

Teste rápido antes de soltar tudo (uma tarefa, ~5 min):

```bash
python ablacao_binario.py --clf lr --datasets iris.1 --reps 1 \
    --workers 1 --output teste.csv
```

**Resume automático** por `(dataset, repetição)`: se cair ou se você
interromper, basta rodar o mesmo comando de novo que ele continua de onde
parou. Para reduzir o custo, use `--reps 15` (o exp_053 usou 15).

### Custo

Por tarefa (= um dataset × uma repetição): ~3,5 min de extração de features
mais os fits dos regressores, que dominam. No servidor saturado (32 workers
disputando 32 núcleos), o exp_053 levava ~22 min por tarefa com 290 modelos;
aqui são **172 modelos**, então espere algo como 12–15 min por tarefa sob
carga, bem menos numa máquina dedicada.

Total: 30 datasets × `--reps` tarefas. Com `--reps 15` são 450 tarefas.

## 3. Protocolo (idêntico ao exp_050/052/053)

- 30 datasets binários UCI do QuaPy
- split 70/30 estratificado, semente `42 + rep`, `StandardScaler`
- **um único classificador base para todos os modelos** (`--clf rf` ou `lr`)
  - `rf`: RandomForest, 300 árvores, `random_state` = semente da repetição
  - `lr`: LogisticRegression, `max_iter=1000` (sem `class_weight`, que
    distorce as posteriores usadas por PCC/EMQ)
- scores out-of-fold por `cross_val_predict` (k = min(5, menor classe))
- 1000 batches APP de calibração e 1008 de teste (grade de 21 prevalências,
  500 instâncias), com os mesmos rng dos experimentos anteriores
  (teste: `rep_seed`; calibração: `rep_seed + 1_000_000`)

Como os batches são os mesmos, as comparações **com o exp_052 e o exp_053 são
pareadas**, não só "no mesmo dataset".

## 4. O que está sendo testado

### Referências (vindas do exp_052 e do exp_053)

| variante | o que é | resultado anterior |
|---|---|---|
| `momentos` | as 4 metafeatures por classe de hoje | baseline: AE 0,0461 (LR) / 0,0409 (RF) |
| `mom_qua` | + quantis e histograma | −10% |
| `mom_qua_dec` | + fração de argmax, confiança, entropia | −10% (melhor do exp_052) |
| `emq2` | trajetória do EMQ | melhor grupo isolado do exp_053 |
| `mqd_emq2` | `mom_qua_dec` + `emq2` | **AE 0,0394 / 0,0341 — o alvo a bater** |

### Família EMQ (do mais simples ao mais informativo)

| grupo | o que é | por quê |
|---|---|---|
| `emq1` | só a estimativa final do EMQ | **controle**: mede quanto a trajetória acrescenta sobre a resposta pronta |
| `emq2` | a trajetória (10 iterações, passo, nº de iterações) | o vencedor do exp_053 |
| `emq3` | EMQ a partir de 4 inicializações + dispersão | mede a bacia de atração: partidas que convergem ao mesmo ponto = máximo bem identificado |

### Os cinco grupos novos

| grupo | o que é | por quê |
|---|---|---|
| **`lik`** | a **curva de log-verossimilhança** sob 21 prevalências hipotéticas, a curvatura no ótimo e a razão de verossimilhança contra o prior | a aposta principal. O EMQ é só um otimizador desta curva; a curva inteira é a estatística suficiente. Curvatura alta = prevalência identificada; curva chata = o batch não a identifica |
| `sens` | quanto a estimativa muda ao perturbar o prior (±10%, ±20%) e ao usar metade do batch | sensibilidade a premissas: o regressor aprende quando desconfiar |
| `strat` | ACC aplicado em 5 faixas de score + dispersão | discordância entre faixas denuncia violação do prior shift puro |
| `mmd` | MMD (2 larguras) e energy distance contra cada classe do treino | distribution matching sem bins e sem ordenação — terceira família, ao lado de DyS (histograma) e ECDF |
| `pair` | diferenças par-a-par entre as 7 estimativas clássicas | árvores não constroem diferenças sozinhas; quando o sinal é a discordância, é preciso entregá-la pronta |

São **29 variantes** e **172 modelos por tarefa** (8 modelos nas variantes com
parte intrínseca, 3 nas demais — veja abaixo).

### Intrínsecas x relativas

O MoSS base é treinado em curvas sintéticas, que não têm treino de
referência. Só os grupos **intrínsecos** (`momentos`, `quantis`, `decisao`)
entram nele; todos os grupos novos são **relativos** (precisam dos scores OOF
e dos rótulos de treino) e aparecem apenas no calibrador do SMQ e no NoSyn.

Consequência: uma variante sem parte intrínseca (por exemplo `lik` sozinho)
gera só os modelos `nosyn_*`. Foi assim com `emq2` no exp_053 — e ainda assim
ele ficou em primeiro lugar.

Isso também é o que mantém este experimento barato: são **3 MoSS** no total
(um por assinatura intrínseca), contra os 270 que o multiclasse do exp_053
exigiria.

## 5. Saída

`results_mf3_binario_<clf>.csv` — uma linha por `(dataset, repetição, modelo,
variante, batch)`:

| coluna | conteúdo |
|---|---|
| `dataset`, `repetition`, `batch` | identificação |
| `modelo` | `smq_base`, `smq_iso`, `smq_rf/et/gbr`, `nosyn_rf/et/gbr` |
| `variante` | o conjunto de metafeatures |
| `prev_real`, `prev_pred` | prevalência da classe 1, real e prevista |
| `erro` | AE do batch |

`gerar_boxplots.py` produz os boxplots de rank no mesmo padrão dos
experimentos anteriores (média do AE nas repetições por dataset → rank por
dataset → boxplot ordenado pela mediana), em `boxplots_binario_<clf>/`:
`rank_boxplot_todos.png`, um por família de modelo e um por variante.

## 6. Como ler o resultado

A comparação que interessa para a qualificação:

1. `momentos` → `mom_qua_dec`: o ganho já conhecido (−10%)
2. `mom_qua_dec` → `mqd_emq2`: o ganho do exp_053 (−5%)
3. `mqd_emq2` → `mqd_lik` / `mqd_emq2_*`: **o que este experimento responde**
4. `emq1` vs `emq2` vs `emq3`: quanto vale a trajetória e as múltiplas
   partidas sobre a estimativa pronta
5. `mqd_todos_novos`: controle. No exp_053, juntar tudo **piorou** — com 1000
   batches de calibração, dimensionalidade demais mata o regressor. Se isso se
   repetir, é argumento a favor de um conjunto enxuto.

## 7. Arquivos

| arquivo | o que é |
|---|---|
| `metafeats.py` | os 11 grupos e as 29 variantes |
| `moss54.py` | treina/carrega o MoSS base por assinatura (cache em `moss_cache/`) |
| `ablacao_binario.py` | o experimento |
| `gerar_boxplots.py` | boxplots de rank |
