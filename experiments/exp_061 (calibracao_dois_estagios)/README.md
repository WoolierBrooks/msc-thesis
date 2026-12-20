# exp_061: calibração multiclasse em dois estágios (correção conjunta e depois isotônica)

Origem: reunião de 16/12/2026 (`dissertacao/reuniao_2026-12-16/resumo.md`) e mensagem do
orientador de 17/12/2026.

- Na reunião, o orientador estranhou que a correção conjunta (o Firat sobre as predições, que liga
  as classes) tenha ficado pior que a isotônica por classe com divisão pela soma. Pediu: "coloca a
  isotônica depois do Firat", para corrigir o resíduo. Indicou mínimos quadrados (L2) para a
  matriz e L1 para a isotônica.
- Na mensagem, inverteu o sentido da correção conjunta: p_real ≈ A·p̂ + b (exp_060),
  "inicialmente" sem a restrição do simplex, com renormalização no final.

Nenhum classificador foi refeito: as estimativas brutas de validação e de teste vêm do exp_058,
lidas sem alteração (função `carregar` do exp_059). Mesmos 40 datasets, 30 repetições, 10
quantificadores-base, batches de 100 e de 500.

## Variantes (`rodar.py`)

| variante | o que faz | origem |
|---|---|---|
| `bruto` | estimativa do quantificador | exp_058 |
| `iso_soma` | isotônica L2 por classe + divisão pela soma | exp_058 |
| `iso_l1_soma` | isotônica L1 por classe + divisão pela soma | exp_059 |
| `firat` | Firat ao pé da letra: p̂ ≈ X·p, invertido no simplex | exp_058 |
| `lin_conj` | p ≈ A·p̂ + b, cortado em [0, 1] e dividido pela soma | exp_060 |
| `firat_iso` | `firat` e depois isotônica L1 por classe + soma (o pedido da reunião) | nova |
| `lin_iso` | `lin_conj` e depois isotônica L1 por classe + soma | nova |
| `lin_simplex` | p ≈ M·p̂ com cada coluna de M no simplex, sem renormalização | nova (proposta do assistente) |
| `lin_simplex_iso` | `lin_simplex` e depois isotônica L1 por classe + soma | nova |

**Dois estágios sem reaproveitar os pares.** A isotônica do segundo estágio é ajustada sobre
saídas do primeiro estágio obtidas por validação cruzada entre as 3 divisões de validação: o
primeiro estágio de cada divisão é ajustado nas outras duas. É o mesmo cuidado do `iso_firat` do
exp_058 e do `iso_lin_conj` do exp_060. No teste, o primeiro estágio é ajustado nas 3 divisões.

**Restrição do simplex (`simplex_linear.py`).** Como p̂ está no simplex, A·p̂ + b = (A + b·1ᵀ)·p̂
= M·p̂. Exigir a saída no simplex para todo p̂ equivale a exigir cada coluna de M no simplex: M
vira uma matriz de transição. O ajuste é por mínimos quadrados com essa restrição (gradiente
projetado acelerado, FISTA). A parada é pelo gap de Frank-Wolfe relativo de 1e-9, que limita a
distância ao ótimo. Os testes estão em `testes_unitarios.py`: igual ao SLSQP do scipy em problemas
pequenos e recuperação de M sem ruído. A variante não foi pedida pelo orientador: é a leitura do
assistente para o "inicialmente" da mensagem, e o aluno decide se fica.

## Como reproduzir

    python testes_unitarios.py
    python rodar.py --workers 32          # 25,7 min com 32 processos (20/12/2026)
    python conferir_convergencia.py --workers 32
    python analisar.py && python gerar_figura.py
    python analisar_por_quantificador.py  # tabela por quantificador, com o bruto (pedido do orientador)

## Conferências

- As 5 referências recalculadas coincidem batch a batch com o exp_059 e o exp_060, que partem
  das mesmas estimativas gravadas: diferença máxima de 0. Contra o próprio exp_058, a diferença
  não é zero, porque ele calculou os erros antes de gravar as estimativas em float32 (ver o
  exp_059 e o exp_060).
- Restrição do simplex: 1424 dos 96 000 ajustes (1,5%) pararam no limite de 50 000 iterações sem
  o gap de 1e-9, quase todos no internet_usage (K = 46; 970 dos 2400 ajustes dele).
  `conferencia_convergencia.md` refaz com até 2 000 000 de iterações o ajuste final de 60 casos:
  a repetição 1 de internet_usage, Chessgame e amazon 1457, os três datasets com mais casos. Dos 8
  que tinham parado no limite, o gap relativo ao parar era de no máximo 5,5e-8. O AE de teste muda
  no máximo 7,3e-9 na média e 5,9e-7 num batch: o limite de iterações não afeta os resultados.

## Resultados (`resultados/relatorio.md`, `figuras/dois_estagios.{pdf,png}`)

Avaliação por quantificador, a pedido do orientador: `resultados/por_quantificador.md`. Para
cada quantificador e variante, incluindo o bruto (raw): MAE médio e mediano entre os datasets e
Wilcoxon contra o bruto e contra a isotônica L1 + soma.

Testes de Wilcoxon pareados por dataset, com Holm entre os 10 quantificadores, α = 0,05.
"Empate" quer dizer diferença não significativa. Os números estão em "Destaques por comparação",
no relatório.

1. **Firat e depois isotônica (o pedido da reunião).**
   - Contra o Firat sozinho: erra menos nos 10 quantificadores, com os dois tamanhos (−23% a −34%,
     significativo em 20 de 20).
   - Contra a isotônica + soma: perde em 8 de 10, com os dois tamanhos (+2,1% a +3,0% com batch
     100; +3,1% a +4,5% com batch 500). Ganha no PCC (−6,3% e −13,0%) e empata no CC.
   - Leitura: a isotônica depois corrige a maior parte do que o Firat errava, mas a correção
     conjunta ao pé da letra continua atrás da isotônica sozinha.
2. **Linear direta e depois isotônica.**
   - Contra a linear direta sozinha: empate em 19 de 20 comparações (só o PCC melhora, −0,9%, com
     batch 100). Depois da correção linear, a isotônica não acha resíduo a corrigir.
   - Contra a isotônica + soma: empate em 8 de 10 com batch 100 e em 7 de 10 com batch 500.
     Melhor no PCC (−7,8% e −13,1%); pior no MS (+0,6% e +2,7%) e no PACC com batch 500 (+1,8%).
3. **Restrição do simplex na linear direta.**
   - Contra a renormalização (exp_060): muito pior no CC (+15,9% e +27,3%) e no PCC (+45,6% e
     +68,3%). Um pouco melhor nos outros 8 com batch 500 (−0,7% a −2,2%, significativo). Com batch
     100, as diferenças nesses 8 ficam entre −0,7% e +0,9%, todas significativas, em sentidos
     diferentes.
   - Leitura provável, a conferir: uma matriz de transição só mistura as estimativas. O CC e o PCC
     puxam a estimativa para o prior do treino, e desfazer isso exige "expandir", o que pede
     coeficientes negativos, como no ajuste do ACC. Nos quantificadores já ajustados, a correção
     necessária é pequena, e a restrição só regulariza.
   - Contra a isotônica + soma: empate em 8 de 10, pior no CC e no PCC, com os dois tamanhos.
4. **Referências.** A isotônica + soma reduz o erro dos 10 quantificadores com batch 100 (−21% a
   −39%) e de 7 com batch 500. L1 e L2 na isotônica empatam nos 20 casos, como no exp_059.

**Resposta à pergunta da reunião.** Em nenhuma configuração a correção que liga as classes supera
a isotônica por classe de forma geral. A melhor delas é a linear direta. Sozinha, ela empata com a
isotônica L1 + soma em 9 de 10 quantificadores com batch 100 e em 7 de 10 com batch 500. Ganha no
PCC (−6,9% e −12,2%) e perde no MS e no HDy com batch 500 (+1,8% e +4,2%). A isotônica depois dela
não muda esse quadro. Com estes dados, a hipótese de que ligar as classes ajuda só se confirma no
PCC.
