# Calibração de quantificadores multiclasse: relato desde a reunião de 30/11

Professor, segue o que fiz desde a nossa reunião de 30/11.

**Resumo:** a regressão isotônica por classe (o QCal da Isabella estendido ao multiclasse) reduz o
erro dos 10 quantificadores testados. A normalização combinada do Firat, aplicada às predições,
erra mais que a simples divisão pela soma em 19 de 20 comparações.

## O que combinamos

- Deixar de lado, por enquanto, a linha das metacaracterísticas.
- Unir o QCal da Isabella (regressão isotônica sobre a estimativa do quantificador, aprendida em
  batches de validação) ao arcabouço do Firat (2016), no multiclasse.
- Comparar as duas formas de devolver ao simplex o vetor calibrado por classe: normalização
  isolada (dividir pela soma, como no SMQ ISO) e combinada (a regressão no simplex do Firat, com a
  matriz que liga as classes).
- Deixar o Venn-Abers de fora (só existe no binário). Prazo para testar a ideia: fim de dezembro.

## O que foi feito (exp_058)

- Protocolo multiclasse da qualificação, sem alteração: 40 datasets (3 a 50 classes), 30
  repetições, regressão logística, 1000 batches de teste por repetição. Os batches de 500 são os
  mesmos da quali (comparação pareada); rodei também batches de 100, o tamanho do artigo da Isabella.
- 10 quantificadores-base: CC, PCC, EMQ, KDEyML e os seis do arcabouço do Firat (AC, PACC, FM, MS,
  MM, HDy), implementados a partir do código R do próprio Firat.
- Calibração como no QCal: 3 divisões 70/30 do treino, 1100 batches de validação em cada.
- Cinco variantes para cada quantificador: sem calibração; isotônica + divisão pela soma (isolada);
  isotônica + projeção no simplex (controle); Firat sobre as predições (combinada); isotônica +
  Firat.
- Comparações por dataset com Wilcoxon pareado e correção de Holm entre os 10 quantificadores.

## Resultados

Erro absoluto médio entre os 40 datasets. "Isotônica" = isotônica + soma, comparada com o
quantificador sem calibração; "Firat" = normalização combinada, comparada com a isotônica + soma.
"(n.s.)" = diferença sem significância estatística (Holm, α = 0,05).

| Quantificador | Batch 100: sem calibr. | isotônica | variação | Firat × isotônica | Batch 500: sem calibr. | isotônica | variação | Firat × isotônica |
|---|---|---|---|---|---|---|---|---|
| CC | 0,0690 | 0,0435 | −37,0% | +45,7% | 0,0659 | 0,0386 | −41,4% | +37,6% |
| PCC | 0,0643 | 0,0389 | −39,5% | +26,6% | 0,0618 | 0,0351 | −43,2% | +13,9% (n.s.) |
| EMQ | 0,0435 | 0,0343 | −21,1% | +43,7% | 0,0336 | 0,0280 | −16,6% | +38,9% |
| AC | 0,0630 | 0,0438 | −30,4% | +55,4% | 0,0518 | 0,0379 | −26,9% (n.s.) | +50,4% |
| PACC | 0,0483 | 0,0364 | −24,7% | +46,0% | 0,0379 | 0,0300 | −20,7% (n.s.) | +42,2% |
| FM | 0,0532 | 0,0397 | −25,5% | +46,1% | 0,0424 | 0,0328 | −22,6% (n.s.) | +43,5% |
| MS | 0,0582 | 0,0373 | −36,0% | +52,7% | 0,0485 | 0,0310 | −36,1% (n.s.) | +50,4% |
| MM | 0,0476 | 0,0359 | −24,6% | +46,5% | 0,0370 | 0,0292 | −21,1% (n.s.) | +44,6% |
| HDy | 0,0518 | 0,0364 | −29,8% | +48,1% | 0,0379 | 0,0295 | −22,1% | +45,9% |
| KDEyML | 0,0514 | 0,0343 | −33,2% | +48,9% | 0,0438 | 0,0283 | −35,5% (n.s.) | +48,1% |

- **Isotônica + soma:** com batches de 100, reduz o erro dos 10 quantificadores, todos com
  significância. Com batches de 500, a média cai nos 10, mas só é significativa em CC, PCC, EMQ e
  HDy; nos outros, ganha em alguns datasets e perde em outros.
- **Normalização combinada (Firat):** erra mais que a isolada em todos os casos, com
  significância em 19 de 20 (a exceção é o PCC com batches de 500). Juntar as duas ideias (isotônica
  e depois Firat) também erra mais que a isotônica + soma.
- **Projeção no simplex × divisão pela soma:** diferenças de −2,0% a +1,2%. Com batches de 500, a
  projeção erra um pouco mais, com significância, em 6 de 10 quantificadores.
- **Menor erro médio:** EMQ com isotônica + soma (0,0280) nos batches de 500.

Leitura provável: a matriz do Firat corrige um viés linear e, ao invertê-la, soma variância (como o
ACC em relação ao CC). Depois da isotônica, sobra pouco viés para corrigir e ela passa a corrigir
ruído. Não testei essa explicação diretamente.

## Conferências e achados laterais

- CC, PCC e EMQ reproduzem os erros da qualificação batch a batch nas 1200 tarefas (diferença
  máxima de 3e-8): mesmos batches, mesmas divisões, mesmo classificador. Os batches de validação
  são independentes dos de teste.
- **FM:** é o método de Friedman (2014); o Firat o reescreveu no arcabouço dele. O FM multiclasse
  do mlquantify 0.2.1, que usei como referência na quali, tem um erro de implementação no vetor do
  batch de teste; corrigido, o erro cai ao nível do FM do código do Firat (por exemplo, cmc 0,298 →
  0,100, em uma repetição). No exp_058 usei o FM do código do Firat.
- O KDEyML do mlquantify às vezes para antes do ótimo; no exp_058 a maximização vai até o fim, e o
  erro médio nunca fica acima do da quali.

## Conclusão e próximos passos

A pergunta da reunião era se a normalização combinada do Firat superaria a isolada; nos dados, não
supera. O que se aproveita é a extensão do QCal ao multiclasse com divisão pela soma, que reduz o
erro, sobretudo com batches pequenos.

Gostaria da sua opinião sobre:

1. Se a "normalização combinada" que o senhor tinha em mente é a que testei (matriz estimada nos
   pares de validação). Se for outra, consigo testá-la sem refazer os classificadores.
2. Se vale seguir com essa linha até o fim de dezembro ou voltar às metacaracterísticas.
3. O que fazer com a referência FM da quali: trocar pelo FM correto e avisar o autor do mlquantify.

Página com gráficos, boxplots e todas as tabelas: https://claude.ai/artifact/V3ZcXzv5KYg8Mpy58CtmLN
