# exp_059: QCal multiclasse com isotônica de perda L1

Pedido do orientador (16/12/2026): "teste a isotônica com perda L1". No exp_058, cada classe foi
calibrada com a isotônica do scikit-learn, que minimiza o erro quadrático (L2): cada trecho
constante recebe a média dos pontos. Aqui a isotônica minimiza o erro absoluto (L1): cada trecho
recebe a mediana, a mesma perda do AE usado na avaliação.

Nenhum classificador foi refeito. O exp_058 gravou as estimativas brutas dos 10
quantificadores-base nos batches de validação e de teste (1200 tarefas, batches de 500 e de 100);
este experimento as lê sem alterá-las e recalcula só a calibração.

## Arquivos

| arquivo | o que faz |
|---|---|
| `isotonica_l1.py` | isotônica crescente com perda L1 (PAV com medianas); predição por interpolação linear, igual à do scikit-learn |
| `testes_unitarios.py` | ótimo igual ao da programação linear (diferença de 6e-14), predição igual à do scikit-learn, trechos pela mediana |
| `rodar.py` | recalcula as variantes L2 do exp_058 (bruto, iso_soma, iso_proj, firat, iso_firat) e as L1 (iso_l1_soma, iso_l1_proj, iso_l1_firat) |
| `analisar_l1.py` | testes (Wilcoxon pareado por dataset, Holm entre os 10 quantificadores) em `resultados/relatorio.md` |
| `gerar_figura.py` | `figuras/l1_vs_l2.{pdf,png}` |

## Como reproduzir

    python testes_unitarios.py
    python rodar.py --workers 32          # 6,8 min com 32 processos (16/12/2026)
    python analisar_l1.py && python gerar_figura.py

## Conferência com o exp_058

As variantes L2 recalculadas aqui reproduzem o exp_058 na média por dataset, que é a unidade dos
testes: diferença máxima de 1,5e-5 na isotônica + soma e na isotônica + projeção, e 4e-9 no bruto.
As estimativas foram gravadas em float32, e esse arredondamento (perturbação de ~1e-7) muda a
normalização combinada do Firat em até 0,028 no AE médio de um dataset (148 de 1200 tarefas com
algum batch mudando mais de 0,001; piores casos: MS no hcv; CC, MM e MS no poker_hand). A solução
do Firat sobre as predições é, portanto, sensível a perturbações mínimas da matriz. A conclusão do
exp_058 (Firat pior que a isotônica + soma) se mantém com os valores recalculados.

## Resultados (40 datasets × 30 repetições; `resultados/relatorio.md`)

- Isotônica L1 × L2, com divisão pela soma: nenhuma diferença significativa em 10 quantificadores
  × 2 tamanhos de batch; variação do AE médio entre −0,5% e +0,6%.
- L1 + soma × sem calibração: batch 100, menor em 10 de 10, com significância; batch 500, menor em
  10 de 10, significativo em 7 (CC, PCC, EMQ, AC, FM, HDy, KDEyML). Com a L2, recalculada aqui:
  10 de 10 e 4 de 10 (CC, PCC, EMQ, HDy). A diferença no número de significâncias não autoriza
  dizer que a L1 é melhor: a comparação direta L1 × L2 não é significativa em nenhum caso.
- Com a normalização combinada (Firat), a L1 erra um pouco mais que a L2 (+0,2% a +4,5%),
  significativo em 10 de 10 no batch 100 e em 8 de 10 no batch 500; e a combinada continua pior que
  a isolada (+20% a +54%).
- Projeção × soma, com a L1: sem diferença significativa, salvo o PCC (projeção −1,8% e −2,4%).
