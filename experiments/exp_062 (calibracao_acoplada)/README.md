# exp_062: a correção que liga as classes, regularizada e não linear

**Pergunta.** A correção que liga as classes (a ideia do Firat nas reuniões de 30/11 e 16/12, na
forma da mensagem de 17/12: p_real ≈ A·p̂ + b) passa a superar a isotônica por classe + soma
quando (a) a ligação é regularizada, com a força escolhida pelos dados de validação, ou (b) o
modelo deixa de ser linear?

**Por que estas variantes.** Do exp_058 ao exp_061, ligar as classes no máximo empatou com a
isotônica por classe. Ganhou só no PCC, cujo viés é justamente de mistura entre classes. Três
suspeitas, cada uma com uma variante que a ataca (detalhes em `acoplada.py`):

1. **Sobreajuste.** A matriz cheia tem K² parâmetros. Com a isotônica antes (exp_060), ela piorou
   com batch 500. A ligação penalizada só fora da diagonal vai de "sem ligação" a "ligação livre",
   e a força é escolhida por validação cruzada entre as 3 divisões de validação.
2. **Linearidade.** Uma reta não acompanha a curvatura perto de 0. Por isso entram:
   - um log-linear com softmax, cuja saída já fica no simplex, penalizado fora da diagonal no
     estilo ODIR da calibração de Dirichlet de classificadores (Kull et al., NeurIPS 2019; a
     referência não está no .bib e precisa ser conferida antes de citar);
   - a regressão de núcleo nas estimativas;
   - o gradient boosting por classe, crescente na própria estimativa como a isotônica do QCal.
3. **Mistura.** A matriz de transição só mistura (exp_061). Nenhuma variante aqui exige
   coeficientes não negativos.

Cada família tem o seu **controle sem ligação**, para separar o efeito de ligar as classes do efeito
de trocar de modelo:
- `lin_odir` × `lin_classe`;
- `dir_odir` × `dir_diag`;
- `hgb` × `hgb_own`;
- `iso_lin_odir` × `iso_l1_soma`.

**Extensão: ligar também os quantificadores.** As variantes `stack_*` usam as estimativas dos 10
quantificadores juntas. São comparadas com `sel_val`, a isotônica do quantificador de menor erro
na validação, escolhido sem olhar o teste. Responde à pergunta do ICML: um modelo que aprende a
verdade a partir das estimativas de vários quantificadores.

Nenhum classificador é refeito. As estimativas de validação e de teste vêm do exp_058, como nos
exp_059 a 061. Os hiperparâmetros saem só da validação; o teste só é usado na avaliação final.

## Variantes (`rodar.py`)

| variante | o que faz | liga classes? |
|---|---|---|
| `bruto` | estimativa do quantificador | — |
| `iso_l1_soma` | isotônica L1 por classe + soma (a melhor até aqui, exp_059) | não |
| `lin_classe` | uma reta por classe (exp_060) | não |
| `lin_conj` | A·p̂ + b, ligação livre (exp_060) | sim |
| `lin_odir` | A·p̂ + b com penalidade fora da diagonal, força por validação cruzada | sim, na medida escolhida |
| `iso_lin_odir` | isotônica e depois a ligação penalizada | sim, na medida escolhida |
| `dir_diag` | softmax(w ⊙ log p̂ + b) | não |
| `dir_odir` | softmax(W·log p̂ + b), penalidade ODIR fora da diagonal | sim |
| `nw` | média das prevalências de validação com estimativas parecidas (núcleo gaussiano em √p̂) | sim |
| `hgb_own` | boosting por classe só com a própria estimativa, crescente | não |
| `hgb` | boosting por classe com todas as estimativas, crescente na própria | sim |
| `media_ovr` | média das 10 isotônicas + soma | — |
| `sel_val` | isotônica do quantificador de menor erro na validação | — |
| `stack_own` | regressão nas estimativas da própria classe pelos 10 quantificadores | não |
| `stack_lin` | o mesmo com as estimativas de todas as classes (penalidade fora da própria) | sim |

## Acompanhar e ver os resultados

- Progresso: `tail -f run.log` (uma linha a cada 25 tarefas, com o tempo decorrido).
- Relatório parcial, atualizado a cada 30 min durante a rodada: `resultados/relatorio.md`,
  `resultados/por_quantificador.md` e `figuras/ligacao.png`. No fim, a versão completa.
- Erros da análise: `analise.log`. Testes unitários: `testes.log`.

Para rodar de novo: `setsid nohup bash acompanhar.sh > /dev/null 2>&1 &`. O script tem resume:
pula as tarefas já gravadas.

## Conferências

As referências `bruto`, `lin_conj` e `lin_classe` são comparadas batch a batch com o exp_060, e
`iso_l1_soma` com o exp_059. No piloto (cmc), a diferença foi 0. O relatório traz a diferença
máxima da rodada. Os testes unitários (`testes_unitarios.py`) cobrem:
- o gradiente do log-linear;
- os limites da ligação penalizada;
- a saída no simplex;
- a monotonicidade do boosting.

## Resultados (21/12/2026)

Arquivos: `resultados/relatorio.md` (seções 1 a 5), `resultados/por_quantificador.md`,
`figuras/ligacao.png` (todas as variantes em relação ao sem calibração) e
`figuras/melhor_vs_isotonica.png` (só a melhor, a linear com ligação penalizada, contra a
isotônica; `gerar_figura_melhor.py` escolhe a melhor pelos resultados).

Vitórias, empates e derrotas com a resolução do batch (pedido do orientador, 21/12): empate
quando a diferença de erro de um batch é menor que 1/(2n), decidido batch a batch; ver
`resultados/vde.md` (`analisar_vde.py`). A rodada fez 1200 tarefas em 452 min com 32 processos; o log-linear
consumiu 154 das 241 h de CPU. As referências bateram exatamente com o exp_059 e o exp_060.

1. **Linear com ligação penalizada (`lin_odir`): a única que supera a isotônica por classe.**
   - Melhor em 8 de 10 quantificadores com os dois tamanhos (Holm entre os 10), nunca pior. As
     diferenças significativas vão de −1,4% a −7,7% com batch 100 e de −0,7% a −13,7% com batch
     500; os maiores ganhos são no PCC e no CC.
   - Com o Holm entre as 60 comparações das 6 variantes que ligam as classes (seção 4b),
     continua melhor em 3 com batch 100 (CC, PCC, FM) e em 5 com batch 500 (CC, PCC, EMQ, PACC,
     FM). Nunca é pior.
   - Contra o controle sem ligação (uma reta por classe), é melhor nos 10 quantificadores com
     batch 100 e em 4 com batch 500.
   - A validação cruzada escolheu ligação intermediária em 72% e 65% dos casos (batch 100 e 500),
     nenhuma em 21% e 30%, e livre em 7% e 5%.
2. **Isotônica e depois ligação penalizada:** melhor só no CC e no PCC; pior no MS com batch 500.
3. **Modelos não lineares:**
   - o log-linear com softmax é pior que a isotônica em 8 de 10;
   - o núcleo nas estimativas é pior em 8 de 10, de +11% a +25%;
   - o boosting com todas as classes é melhor no CC e no PCC e, com batch 500, pior em 4.
4. **Empilhamento dos 10 quantificadores: o menor erro do experimento.**
   - Só com a própria classe, erra 3,0% (batch 100) e 3,2% (batch 500) menos que a isotônica
     do quantificador escolhido na validação, com diferença significativa nos dois tamanhos.
   - Ligar também as classes no empilhamento não acrescenta: a diferença não é significativa.

**Resposta.** Ligar as classes supera a isotônica por classe quando a ligação é regularizada, com
a força escolhida na validação. Sem regularização (exp_060), ou com estes modelos não lineares,
não supera. O ganho é grande no PCC e no CC e pequeno, de 1% a 3%, nos quantificadores já
ajustados.
