# exp_060: calibração multiclasse por regressão linear direta (A·p̂ + b)

Pedido do orientador (17/12/2026): o exp_058 seguia o Firat ao pé da letra, com um modelo da
estimativa a partir da verdade, p̂ ≈ X·p, invertido no simplex. Para calibrar, o que se quer é o
contrário: prever a verdade a partir da estimativa, **p_real ≈ A·p̂ + b**, por mínimos quadrados nos
pares de validação, sem a restrição do simplex, com renormalização no final.

Nenhum classificador foi refeito: as estimativas brutas de validação e de teste vêm do exp_058
(lidas sem alteração, com a função `carregar` do exp_059). Mesmos 40 datasets, 30 repetições,
10 quantificadores-base, batches de 100 e de 500.

## Variantes (`rodar.py`)

| variante | o que faz |
|---|---|
| `bruto` | estimativa do quantificador |
| `iso_soma` | isotônica por classe + divisão pela soma (exp_058, recalculada) |
| `firat` | Firat sobre as predições, p̂ ≈ X·p invertido no simplex (exp_058, recalculada) |
| `lin_conj` | **p ≈ A·p̂ + b** com A cheia (K × K), renormalizada (proposta do orientador) |
| `lin_classe` | controle: uma reta por classe, p_c ≈ a_c·p̂_c + b_c (A diagonal) |
| `iso_lin_conj` | isotônica por classe e depois A·z + b (z de validação cruzada entre as divisões de validação) |

Renormalização: corte em [0, 1] e divisão pela soma (como o `safe_prevalence_vector` da quali).
Com intercepto, as predições de mínimos quadrados já somam 1, porque as prevalências reais somam 1
em todos os pares de validação. A renormalização só age nos valores negativos, que aparecem em
parte dos batches (por exemplo, 20% no cmc e 89% num amazon de 50 classes, repetição 1).

## Detalhe numérico

A matriz [p̂, 1] é degenerada: as estimativas somam 1, então o intercepto é a soma das outras
colunas, e com muitas classes há colunas quase sempre nulas. Na primeira rodada (17/12, guardada
em `resultados_primeira_rodada_sem_corte/`), o `lstsq` com o corte padrão usou direções que o
arredondamento float32 das estimativas gravadas (~1e-7) tirava do zero: coeficientes de até ~1e9 e
somas de A·p̂ + b de até 21 em 95 de 1200 tarefas (amazon 1457, internet_usage, poker_hand e
outras). A rodada final usa a pseudo-inversa com corte relativo de 1e-6 dos valores singulares,
isto é, a solução de norma mínima tratando como nulas as direções indistinguíveis de zero na
precisão dos dados. Nas tarefas afetadas, os coeficientes caem para dezenas ou centenas e o erro
melhora um pouco. O corte não foi escolhido pelo resultado do teste.

## Como reproduzir

    python rodar.py --workers 10          # 8,3 min com 10 processos (máquina dividida)
    python analisar_linear.py && python gerar_figura.py

## Resultados (`resultados/relatorio.md`, `figuras/linear_direta.{pdf,png}`)

- A·p̂ + b × sem calibração: menor nos 10 quantificadores; significativo em 10 de 10 com batch
  100 e em 5 de 10 com batch 500 (CC, PCC, EMQ, HDy, KDEyML).
- A·p̂ + b × Firat ao pé da letra: menor em todos, de −22% a −37%, significativo em 20 de 20.
- A·p̂ + b × isotônica + soma: sem diferença significativa em 16 de 20 comparações; melhor no PCC
  (−6,4% com batch 100 e −11,9% com batch 500, significativo); pior no HDy com batch 500 (+4,2%,
  significativo).
- A cheia × uma reta por classe: ligar as classes só ajuda, com significância, o PCC (−8,8% e
  −15,1%); com batch 500, piora um pouco o MS e o HDy (+1,3% e +4,1%, significativo).
- Isotônica e depois A·z + b × isotônica + soma: melhor no PCC; com batch 500, pior em PACC, FM,
  MS, MM, HDy e KDEyML (+3% a +5,5%, significativo).
- Conferência: as variantes recalculadas (bruto, iso_soma, firat) reproduzem o exp_058 como no
  exp_059 (bruto até 6e-8; o Firat varia com o arredondamento float32).
