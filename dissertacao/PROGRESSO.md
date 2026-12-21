# PROGRESSO: Dissertação

Guia: [GUIA_DISSERTACAO.md](GUIA_DISSERTACAO.md). Colocações da banca:
[COLOCACOES_BANCA.md](COLOCACOES_BANCA.md). Estrutura proposta: [ESTRUTURA_PROPOSTA.md](ESTRUTURA_PROPOSTA.md).
Histórico da qualificação: [../quali/PROGRESSO.md](../quali/PROGRESSO.md).

## Estado das fases

| fase | estado | data |
|---|---|---|
| D0 Colocações da banca, guia e estrutura proposta | concluída (estrutura aguarda o aluno) | 30/11/2026 |
| D1 exp_057: entradas e metacaracterísticas, binário | piloto rodando | 30/11/2026 |
| D2 Texto: capítulos de fundamentação (classificação, quantificadores, meta-aprendizado) | aguarda a estrutura | |
| D3 Texto: capítulos de resultados do exp_057 | aguarda os resultados | |
| D4 MRQ não agregativo × não agregativos e agregativos | aguarda D1 | |
| D5 Multiclasse | aguarda D1–D4 | |
| C1 Reunião de 30/11: transcrição e resumo | concluída | 02/12/2026 |
| C2 exp_058: calibração multiclasse (QCal + Firat), código e piloto | concluída | 02/12/2026 |
| C3 exp_058: rodada completa (40 datasets × 30 repetições, batches de 500 e 100) | concluída | 05/12/2026 |
| C4 exp_059: isotônica com perda L1 | concluída | 16/12/2026 |
| C5 exp_060: calibração linear direta, A·p̂ + b | concluída | 17/12/2026 |
| C6 Reunião de 16/12: transcrição, resumo e notas | concluída | 20/12/2026 |
| C7 exp_061: isotônica depois da correção conjunta; linear com restrição do simplex | concluída | 20/12/2026 |
| C8 exp_062: correção que liga as classes, regularizada e não linear (para o ICML) | concluída (7,5 h, 32 processos) | 21/12/2026 |

D1, D3 e D4 (metacaracterísticas) ficam suspensas desde a reunião de 30/11/2026 (confirmado pelo
aluno em 02/12/2026); a prioridade passou a ser a linha C.

## Decisões do aluno

30/11/2026 (relato das colocações da banca):
- Fazer da quali a dissertação completa, sem limite de páginas.
- Experimento novo agora, só no binário, pareado com o exp_056: atributos sem classificador,
  escores sem resumo, escada de metacaracterísticas com custo computacional, tamanho do batch.
- Depois: MRQ não agregativo × não agregativos e, em seguida, × agregativos.

## exp_057 (metafeatures_binario)

Pasta: `experiments/exp_057 (metafeatures_binario)/`. Código: `grupos.py` (metacaracterísticas),
`rodar.py` (partes principal, tamanho e nlotes, com resume por arquivo), `conferir_piloto.py`,
`corrigir_ctrl.py`, `agregar.py`, `analisar.py`. Ver o README da pasta.

30/11/2026:
- Piloto (repetição 1, 30 datasets, as três partes, `piloto.log`) lançado às 16h38.
- Conferência (`conferir_piloto.py`): batches de teste idênticos aos do exp_056; as 8 referências
  reproduzem o exp_055 até a precisão do float32 (3e-8). O controle `ctrl056|GBR` diferia do
  exp_056 em até 0,01 numa predição: o alvo da classe negativa era 1 − n₁/500, e o exp_056 usa
  (500 − n₁)/500, o que muda o desempate das divisões do GBR. Corrigido em `rodar.py` às 16h50;
  a linha do controle dos arquivos da repetição 1 foi refeita por `corrigir_ctrl.py`. As outras
  configurações usam só a classe positiva (alvo n₁/500, idêntico) e não mudaram. Também
  conferido: o código do exp_056, rodado de novo, reproduz o CSV dele até 1e-16.
- Rodada completa (repetições 2 a 30, as três partes, `run.log`) lançada às 16h51 com 32
  processos; fila: principal, depois tamanho, depois nlotes. Para retomar depois de uma queda,
  repetir o comando do README (o resume pula o que já existe).
- Leitura preliminar da repetição 1 (29 datasets, sem valor estatístico) em
  `relatorio_principal.md`: os conjuntos de atributos (`xmed`, `x4m`, `xmfe`) erram cerca de duas
  vezes mais que o MRQ-EM1 (GBR); `med|LIN` ≈ PACC e `dys` ≈ DyS, como a teoria prevê.
- 17h04: piloto e rodada completa encerrados e relançados juntos, numa só fila
  (`--partes principal tamanho nlotes naoagreg`, repetições 1 a 30, 32 processos). Motivo: o HDx
  custa cerca de 6 s por batch no semeion e 1 s no spambase (medido com a máquina cheia); nos
  cinco tamanhos de batch, seriam de 10 a 20 horas a mais. Ele saiu da parte tamanho (ficam DMx e
  MLPE) e foi para a parte nova `naoagreg`, só em n = 500 e no fim da fila. Decisão minha,
  reversível: o HDx só serve à comparação com os não agregativos (B11), que o aluno pôs como
  etapa seguinte. Os arquivos já gravados foram reaproveitados pelo resume.
- Conferência depois da correção (`conferencia_rep1.txt`, 29 datasets; o semeion voltou para a
  fila): `ctrl056|GBR` = MRQ-EM1 (GBR) do exp_056 até 3e-8 (precisão do float32); referências =
  exp_055 até 3e-8; batches de teste idênticos. O `em|GBR` (só a classe positiva, um regressor)
  muda o AE médio por dataset em no máximo 8e-4.
- Estimativa de tempo (piloto, máquina cheia): principal cerca de 3 h; tamanho cerca de 4 h;
  nlotes cerca de 3 h; naoagreg (HDx) cerca de 2 h. Total perto de 12 h, até a manhã de 01/12.
- Para analisar: `python agregar.py && python analisar.py && python analisar_sensibilidade.py`
  na pasta do experimento (relatórios em `relatorio_principal.md` e
  `relatorio_sensibilidade.md`).

- 17h36, decisão do aluno: rodar só com batches de 500 exemplos e 1008 batches de treinamento.
  Partes tamanho e nlotes canceladas (arquivos do piloto movidos para `piloto_descartado/`);
  ficam a principal e a naoagreg (HDx em n = 500). Relançado com
  `--partes principal naoagreg`: 1625 tarefas, término previsto perto das 21h (principal) e
  depois o HDx.

## Texto: esqueleto provisório e capítulo-amostra (30/11/2026)

- `dissertacao/main.tex` (classe report), `formatacao.tex` (a da quali com capítulos),
  `dados_capa.tex`, `referencias.bib` (cópia do .bib da quali), `Makefile` e
  `compilar_local.sh` (usa a árvore TeX montada na quali, em `.claude/jobs/b5a15289/tmp/texmf`,
  porque o TeX do sistema não tem harvard/dcu nem newtx). Tudo provisório até chegar o modelo
  oficial do PGEEC; os capítulos não dependem do preâmbulo.
- Capítulo-amostra `capitulos/02_classificacao_quantificacao.tex` (B3), para o aluno avaliar o
  tom antes de o resto ser escrito: classificação, quantificação, tabela comparando as duas,
  por que contar não basta (exemplo do mammographic na repetição 1, números de
  `scripts/exemplo_cc.py`), mudanças de distribuição e avaliação. Compila sem erros (7 páginas);
  `conferir_refs.py` sem pendências; média de 17,2 palavras por frase e nenhuma acima de 40
  (a quali tinha de 27 a 31 nas seções 1 a 3).
- Conferido no código do QuaPy: mammographic = "Mammographic Mass" (UCI 161), classe positiva =
  rótulo 1 (maligna), linhas com valor faltante removidas.

## Nova linha: calibração de quantificadores multiclasse (02/12/2026)

Reunião de 30/11/2026 com o orientador: transcrição em `reuniao_2026-11-30/` (Whisper large-v3,
duas passagens; script `scripts/transcrever_reuniao.py`) e resumo em
`reuniao_2026-11-30/resumo.md`. Ideia: unir o QCal da Isabella (regressão isotônica sobre a
estimativa do quantificador) ao Firat (regressão com restrições no simplex), no multiclasse, e
comparar a normalização isolada (dividir pela soma, como no SMQ ISO) com a combinada (Firat).
Venn-Abers fica de fora (só binário). Prazo para testar: a definir com o orientador.

exp_058 (`experiments/exp_058 (calibracao_multiclasse)/`, ver README): 9 quantificadores-base
(CC, PCC, EMQ e os seis do Firat, com bins, limiares e perdas do código R do autor) × 5 variantes
(bruto, iso_soma, iso_proj, firat, iso_firat), sobre o protocolo multiclasse do exp_056 importado
sem alteração.

Conferências (02/12/2026, `conferencia.txt`): CC, PCC e EMQ reproduzem as referências da quali
batch a batch (diferença máxima 1,5e-8) em 8 datasets, ou seja, os batches de teste e o
classificador são os mesmos; vetores de prevalência de validação iguais a algum de teste: 0% com
5 ou mais classes e 0,7% com 3 classes, o esperado por acaso. Testes unitários dos solucionadores
e do EMQ (igual ao do QuaPy) passam. O Hellinger passou do SLSQP para gradiente projetado
espectral (mesma solução, diferença de 2e-8, e cerca de 100 vezes mais rápido com 26 ou mais
classes).

Piloto (repetição 1, sem valor estatístico; `relatorio_piloto.md`, `comparacao_protocolos.md`):
- A isotônica por classe reduz muito o erro do CC e do PCC.
- Com batches de 500, ela piora os quantificadores que já corrigem o viés (EMQ, PACC, HDy, MM).
  Uma causa medida: a validação sai de 30% do treino; nos datasets pequenos, os batches de 500
  repetem as mesmas poucas instâncias, e o quantificador erra na validação até o dobro do que
  erra no teste (cmc: PACC 0,148 na validação e 0,065 no teste). Com 10 divisões de validação a
  piora diminui, mas continua.
- Com batches de 100 (os do artigo do QCal), a isotônica reduz o erro de quase todos.
- A normalização combinada com a matriz do Firat (`firat`, `iso_firat`) perde para a isolada nos
  três protocolos testados. Dividir pela soma, projetar no simplex e projetar com pesos pela
  covariância dos erros (teste à parte, só sobre as estimativas gravadas) dão quase o mesmo.
- Achado lateral: o FM do mlquantify, usado como referência na quali, erra bem mais que o FM do
  código do Firat nos 8 datasets (por exemplo, mhr 0,238 × 0,084); no wine-quality, o AC do
  mlquantify devolveu o próprio CC (o ajuste falhou e caiu no valor bruto).

## Pendências com o aluno

Ver "O que depende do aluno" em ESTRUTURA_PROPOSTA.md e "Pontos de interpretação" em
COLOCACOES_BANCA.md.

exp_058: quais variantes de normalização entram no texto (depois dos resultados); o que fazer
com a referência FM da quali no multiclasse, que tem erro de implementação (ver abaixo): trocá-la
pelo FM do Firat, só registrar, e se avisa o autor do mlquantify; prazo para testar a calibração
multiclasse: fim de dezembro de 2026 (decisão do aluno em 04/12/2026).

## Decisões e conferências de 02/12/2026 (noite)

- A leitura da "normalização combinada" (Firat sobre as predições, com a matriz X da validação)
  está correta, segundo o aluno.
- KDEyML incluído entre os quantificadores-base (pedido do aluno), com o modelo do mlquantify da
  quali e solucionador exato. Entrou no código às 23h02, com a rodada em andamento: as tarefas
  seguintes já o incluem; as ~150 anteriores recebem o KDEyML pelo `complementar_kdey.py`,
  agendado por `continuar.sh` para depois da rodada principal. No cmc, o KDEyML bruto coincide
  com o da quali (AE 0,08717 nos dois).
- FM do mlquantify, conferido (`conferencia_fm.md`, 8 datasets, repetição 1): reproduz a
  referência da quali batch a batch, mas o vetor do batch de teste está errado (o `CC().aggregate`
  conta a matriz booleana `escores > prevalências` como rótulos 0 e 1). Com a regra da matriz
  aplicada também ao batch, o erro cai para o nível do FM do Firat (por exemplo, cmc 0,298 →
  0,100; letter 0,023 → 0,006). A referência FM da quali no multiclasse saiu, portanto, pior do que
  um FM correto. Os resultados do exp_055/056 não foram alterados.
- Push da branch quali para o GitHub autorizado e feito (`origin/quali`, 35 commits desde 08/11).
- Tempo: às 23h20, 145 de 1200 tarefas prontas. As mais caras do principal (fashion-mnist) já
  passaram; o que mais pesa agora são os 5 amazon de 50 classes (~35 min por tarefa). Estimativa:
  ~12 h para a rodada principal e ~5 h para o complemento do KDEyML (que refaz os classificadores
  dos fashion-mnist), com término perto do fim da tarde de 03/12.

## Decisões do aluno sobre o exp_058 (02/12/2026)

- Batches de 500 e de 100 no mesmo experimento (500 pareado com a quali; 100 como no QCal).
- n_val = 3 divisões de validação, como no artigo do QCal.
- 16 processos, porque a máquina está dividida com outro usuário (jp).

Rodada completa lançada às 17h30 de 02/12/2026 (`run.log` na pasta do experimento; comandos para
acompanhar, parar e retomar no README). Estimativa: ~240 h de CPU, cerca de 15 h com 16
processos. Antes de lançar, um teste de regressão no cmc mostrou que a versão com os dois
tamanhos reproduz os pilotos (README). Ao terminar: `python conferir_piloto.py resultados &&
python analisar.py`.

## Resultados do exp_058 (04/12/2026)

- Rodada principal: 1170 de 1200 tarefas em 16,5 h (02/12 17h30 a 03/12 10h); complemento do
  KDEyML: 154 tarefas em 6,4 h, sem falhas. As 30 tarefas do isolet falharam no KDEyML: as
  densidades da KDE chegam a 4e15 nesse dataset e a projeção no simplex perdia a precisão. Corrigido
  em `kdey_simplex` (projeta v − max(v), mesma projeção; teste unitário com densidades de 1e-21 a
  4e15) e relançado em 04/12 23h10 (`run_isolet.log`), com a máquina dividida com outros dois
  usuários.
- Relatório (`resultados/relatorio.md`, 39 datasets × 30 repetições): a isotônica com divisão pela
  soma reduz o AE médio dos 10 quantificadores nos dois tamanhos; com batch 100 a redução é
  significativa nos 10 (Wilcoxon, Holm); com batch 500, em CC, PCC, EMQ, HDy e KDEyML, e não
  significativa em AC, PACC, FM, MS e MM. A normalização combinada do Firat sobre as predições
  erra significativamente mais que a isolada em quase todos os casos. Projeção no simplex × soma:
  sem diferença significativa, salvo o FM com batch 100 (−0,4%).
- Página para o orientador: `gerar_pagina.py` gera `pagina/calibracao_multiclasse.html` a partir dos
  resultados; publicada como artefato privado em https://claude.ai/artifact/V3ZcXzv5KYg8Mpy58CtmLN
  (o aluno precisa compartilhar pelo menu Share). Quando o isolet terminar: `python analisar.py &&
  python gerar_pagina.py` e publicar de novo no mesmo endereço.
- FM: é o método de Friedman (2014); o Firat o reescreveu no arcabouço dele. A implementação do
  exp_058 é a do código R do Firat, fiel à definição de Friedman.
- Um artefato vazio do tipo "Data" (https://claude.ai/artifact/9Cyz2kprWddjizven2mqNR) foi criado e
  abandonado em favor da página gerada por script; apagar se o aluno quiser.

## exp_058 completo (05/12/2026)

- Isolet rodado de novo (30 tarefas em 1 h, sem falhas): 40 datasets × 30 repetições completos.
- Pareamento com a quali nas 1200 tarefas (`resultados/conferencia.txt`): CC, PCC e EMQ iguais até
  3e-8; KDEyML com diferença por batch de mediana 2e-5, e o AE médio daqui nunca acima do da quali
  (o SLSQP do mlquantify às vezes para longe do ótimo); vetores de validação iguais a algum de
  teste: no máximo 1,2% (3 classes, acaso).
- Com os 40 datasets (`resultados/relatorio.md`): batch 100, a isotônica + soma reduz o AE dos 10
  quantificadores, todos com significância; batch 500, reduz a média dos 10, mas com significância
  só em CC, PCC, EMQ e HDy (o KDEyML deixou de ser significativo com o isolet). A combinada do
  Firat erra mais que a isolada: 10 de 10 com significância no batch 100 e 9 de 10 no batch 500
  (PCC sem diferença significativa). Projeção × soma: diferenças de −2,0% a +1,2%; no batch 500 a
  projeção erra um pouco mais, com significância, em 6 de 10.
- Boxplots: `gerar_boxplots.py` gera `figuras/boxplot_ae_b{100,500}` e
  `figuras/boxplot_variacao_b{100,500}` (PDF e PNG); os mesmos boxplots estão na página.

## exp_059: isotônica com perda L1 (16/12/2026)

Pedido do orientador, repassado pelo aluno: "teste a isotônica com perda L1". Lido como a
regressão isotônica ajustada com erro absoluto (mediana por trecho) no lugar do quadrático (média
por trecho). `experiments/exp_059 (isotonica_l1)/` lê as estimativas gravadas pelo exp_058 (sem
alterá-las) e recalcula só a calibração: 1200 tarefas em 6,8 min com 32 processos (máquina livre).
Detalhes e conferência no README da pasta.

- L1 × L2 com divisão pela soma: sem diferença significativa em nenhum dos 10 quantificadores, nos
  dois tamanhos de batch (variação do AE médio de −0,5% a +0,6%).
- Com a normalização combinada (Firat), a L1 é um pouco pior que a L2 (+0,2% a +4,5%), e a
  combinada continua pior que a isolada.
- Achado da conferência: arredondar as estimativas para float32 muda a normalização combinada do
  Firat em até 0,028 no AE médio de um dataset; a isotônica + soma muda no máximo 1,5e-5. A solução
  do Firat sobre as predições é sensível a perturbações mínimas.
- Figura para o orientador: `figuras/l1_vs_l2.{pdf,png}`.
- Pendente com o aluno: se a leitura do pedido está certa. A outra leitura possível ("o Firat com
  perda L1", como no MM) não foi rodada; daria para fazer do mesmo jeito, sem refazer
  classificadores.

## exp_060: calibração por regressão linear direta, A·p̂ + b (17/12/2026)

Pedido do orientador: em vez do Firat ao pé da letra (p̂ ≈ X·p, invertido), aprender
p_real ≈ A·p̂ + b nos pares de validação, sem restrição do simplex, renormalizando no final.
`experiments/exp_060 (calibracao_linear)/` (ver README): mesmas estimativas gravadas do exp_058,
1200 tarefas em 8,3 min com 10 processos (máquina dividida com outros dois usuários).

- A·p̂ + b reduz o erro dos 10 quantificadores (significativo em 10/10 com batch 100 e 5/10 com
  batch 500) e é muito melhor que o Firat ao pé da letra (−22% a −37%, significativo em 20/20).
- Contra a isotônica + soma: empate em 16 de 20 comparações; melhor no PCC, pior no HDy com batch 500.
- Ligar as classes (A cheia contra uma reta por classe) só ajuda o PCC.
- Detalhe numérico: [p̂, 1] é degenerada (as estimativas somam 1); a primeira rodada, com o corte
  padrão do lstsq, gerou coeficientes de até 1e9 em 95 tarefas por causa do arredondamento float32;
  a rodada final usa pseudo-inversa com corte relativo de 1e-6 (primeira rodada guardada à parte).
- Resposta ao orientador sobre o MRQ (conferida no código do exp_056): os batches de treinamento do
  regressor são sorteados do treino inteiro, com escores out-of-fold de 5 partes; não há batches por
  fold nem empilhamento de meta-tabelas; o EM da metacaracterística usa o prior do treino inteiro.

## Perguntas do orientador sobre experimentos antigos (18–19/12/2026)

- LLP (exp_046): resumo dos quantificadores sobre o EPRM, com o DyS, em
  `experiments/exp_046 (llp)/resumo_eprm_quantificadores.md` (gerado por script). Ressalva: o
  oráculo usa LR com class_weight="balanced", que prejudica o EMQ e o PCC dele.
- exp_042 (clusters), conferido no código: cada instância de teste vai para um cluster pelo predict
  nativo (centro, exemplar ou componente mais provável) ou, sem predict, pelo centroide mais
  próximo (média dos pontos de treino); nunca pela borda. O clustering roda direto nos atributos
  padronizados, sem rótulo. O AffinityPropagation não teve tratamento especial; refeito o ajuste com
  as mesmas sementes (`diagnostico_affinity.md`), ele acha de 48 a 259 clusters (k = nº de classes
  nos outros), acerta mais que o KMeans nos 16 datasets e não convergiu em 3 (ainda assim devolveu
  clusters). O exp_042 ficou incompleto: 16 de 24 datasets, 1 repetição, FM do mlquantify com bug.
- Possível pedido futuro: atribuição pela borda (ponto de treino mais próximo) para os algoritmos de
  densidade e o Spectral; não rodado.
- A figura de ranks do exp_042 enviada ao orientador (boxplots_por_classe/rank_boxplot_slide3_3_a_50)
  está errada: o results.ipynb multiplica o erro de todos os métodos de clustering por 0,215 antes
  dos ranks (0,19 nos diagramas CD da mesma pasta; 0,6 no clustering e 1,6 nos demais, e 0,90, nos
  boxplots de MAE), sem justificativa. Conferido: só com esse fator as 22 medianas batem. Sem o
  fator, nenhum método de clustering erra menos que o CC em nenhum dos 16 datasets; o melhor deles
  (AffinityPropagation) tem rank mediano 11. Corrigido em `relatorio_ranks.md` e
  `figuras/boxplot_ranks.{pdf,png}` (script `gerar_ranks.py`); o notebook ficou como
  estava. Varridos os notebooks e scripts de experiments/: só o do exp_042 escala erro por
  constante. As figuras de boxplots_por_classe não devem ser usadas.

## Reunião de 16/12/2026 e exp_061 (20/12/2026)

Áudio baixado do Drive (12-16-2026 16.53.m4a, 43 min) e transcrito com o Whisper large-v3
(`dissertacao/reuniao_2026-12-16/`: transcricao.md, passe1 e passe2; resumo e notas em resumo.md).
O venv do Whisper foi recriado em `~/.venvs/whisper` (o antigo, numa pasta temporária, sumiu).

- Pedido experimental da reunião: "coloca a isotônica depois do Firat", para corrigir o resíduo.
  Perdas: L2 para a matriz, L1 para a isotônica. A mensagem de 17/12 (já atendida no exp_060)
  veio depois de o orientador revisar o código.
- exp_061 (`experiments/exp_061 (calibracao_dois_estagios)/`, ver README): isotônica L1 depois do
  Firat e depois da linear direta, e a linear direta com restrição do simplex (M·p̂ com colunas no
  simplex; proposta do assistente para o "inicialmente" da mensagem). Mesmas estimativas do
  exp_058; 1200 tarefas em 25,7 min com 32 processos; referências idênticas às do exp_059/060.
- Resultados: o Firat → isotônica erra 23% a 34% menos que o Firat sozinho, mas perde para a
  isotônica + soma em 8 de 10 quantificadores (ganha no PCC). A isotônica depois da linear direta
  não muda nada (empate em 19 de 20). A restrição do simplex piora muito o CC e o PCC (uma matriz
  de transição só mistura; desfazer o encolhimento para o prior exige coeficientes negativos) e
  ajuda pouco nos demais. Nenhuma correção que liga as classes supera a isotônica por classe de
  forma geral; o ganho consistente é só no PCC.
- Conferência da restrição do simplex: 1,5% dos ajustes pararam no limite de iterações (quase
  todos no internet_usage). Refeitos com até 2 milhões de iterações, o AE de teste muda no máximo
  7e-9 na média e 6e-7 num batch (`conferencia_convergencia.md`): sem efeito nos resultados.
- Pendente com o aluno: (1) manter ou não a variante com restrição do simplex; (2) ICML (resumo
  em 14/01 e artigo em 22/01, segundo a reunião; datas a conferir): ir ou não, e por qual caminho
  (sequência de metacaracterísticas com modelo não agregativo, ou o "meta-EMQ").

## exp_062: a correção que liga as classes, regularizada e não linear (lançado em 20/12/2026, 23h23)

Pedido do aluno: fazer funcionar a ideia do Firat (ligar as classes) para o ICML, partindo das
reuniões de 30/11 e 16/12, da mensagem de 17/12 e dos exp_058 a 061.
`experiments/exp_062 (calibracao_acoplada)/` (ver README):
- Ligação regularizada fora da diagonal, com força escolhida por validação cruzada entre as
  divisões de validação: linear e log-linear com softmax (estilo ODIR; a referência da calibração
  de Dirichlet ainda não está no .bib).
- Ligação não linear: regressão de núcleo nas estimativas e boosting por classe, crescente na
  própria estimativa.
- Cada família tem um controle sem ligação.
- Extensão: ligar também os 10 quantificadores (empilhamento), contra a isotônica do
  quantificador escolhido na validação.
- 32 processos; relatório e figura atualizados a cada 30 min (acompanhar.sh).
- Decisões que ficam com o aluno: quais variantes entram no artigo. Os hiperparâmetros (grades)
  foram fixados antes de ver o teste.
- Resultados (21/12; README e resultados/relatorio.md do exp_062):
  - A linear com ligação penalizada fora da diagonal (força por validação cruzada) é a primeira
    variante que liga as classes e supera a isotônica por classe + soma. É melhor em 8 de 10
    quantificadores nos dois tamanhos e nunca pior. Com Holm entre todas as 60 comparações das 6
    variantes, continua melhor em 3 (batch 100) e 5 (batch 500).
  - Ganho grande no PCC (−7,7% e −13,7%) e no CC (−2,5% e −4,7%); de 1% a 3% nos demais.
  - Os modelos não lineares não ajudaram: o log-linear e o núcleo pioram, e o boosting só ganha
    no CC e no PCC.
  - O empilhamento dos 10 quantificadores (só a própria classe) dá o menor erro: −3% contra a
    isotônica do quantificador escolhido na validação, significativo nos dois tamanhos.
- Pendente com o aluno: decidir com o orientador se o artigo do ICML segue pela ligação
  penalizada (efeito consistente, mas pequeno fora do PCC e do CC) e/ou pelo empilhamento.
- Vitórias, empates e derrotas com a resolução do batch (pedido do orientador, 21/12;
  `resultados/vde.md` do exp_062). Empate quando a diferença de AE de um batch é menor que
  1/(2n), decidido batch a batch, porque a resolução 1/n é do batch.
  - Linear com ligação penalizada × isotônica: 15,6% de vitórias, 73,3% de empates e 11,1% de
    derrotas com batch 100; 32,1%, 46,7% e 21,1% com batch 500. Vence mais do que perde nos 10
    quantificadores; no MS, quase empata.
  - Pelo MAE médio de cada dataset, com batch 100 quase tudo empata (no máximo 7 vitórias em 40,
    no PCC, e nenhuma derrota).
  - O orientador achou "estranha a ideia de penalidade": falta explicar a ele.
