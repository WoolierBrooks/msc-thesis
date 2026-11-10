# REVISÃO: Exame de Qualificação (Fase 4)

Documento revisado: `quali/main.pdf` (25 páginas: 15 de capa, texto e referências + 10 de apêndices;
com `\apendicesfalse` em main.tex, fica com as 15 da normativa). Revisão feita por um subagente no papel de membro da banca, seguida de
verificações automáticas.

## 1. Checklist da normativa

| Item da normativa | Situação | Como foi verificado |
|---|---|---|
| Máximo de 15 páginas (capa + texto + referências) | ok sem apêndices (15); com apêndices, 25 | `pdfinfo main.pdf`; apêndices a pedido do aluno |
| A4 retrato, uma face, margens de 2 cm | ok | `pdfinfo` (595 × 842 pt); `geometry` com margin=2cm |
| Times 12 | ok | `newtxtext`/`newtxmath`, classe 12pt; `pdffonts` mostra TeX Gyre Termes |
| Espaçamento 1,5; referências em espaçamento simples | ok* | `\onehalfspacing` (setspace); `singlespace` nas referências. *Ver pendência 4 |
| Recuo de 1 cm na primeira linha, 6 pt depois do parágrafo | ok | `\parindent=1cm`, `\parskip=6pt`; medido no PDF (24 pt entre linhas de parágrafos = 18 + 6) |
| Número de página no canto inferior direito, a 1,25 cm da borda | ok | linha de base do número a 35,5 pt (1,25 cm) da borda, medida no PDF |
| Capa não contada; página seguinte é a 1 | ok | `titlepage` + `\setcounter{page}{1}` |
| Seção "1" negrito 14 pt; subseção "1.1" negrito 12 pt; subsubseção sem número | ok | `titlesec`; não há subsubseções no texto |
| Títulos à esquerda, espaçamento simples, 12 pt antes e depois; primeiro sem espaço antes; parágrafo seguinte sem espaço extra | ok | medido no PDF: 12 pt antes (+ 6 pt do parágrafo anterior) e 12 pt depois; espaço no topo da página é descartado |
| Tabelas: legenda acima, centralizada, "Tabela N:", a 3 pt; "Fonte:" à esquerda; 12 pt até o parágrafo | ok | `caption` (position=top, skip=3pt) e macro `\fonte` |
| Figuras: figura → "Fonte:" à esquerda (6 pt) → legenda centralizada "Figura N:" → 12 pt | ok | `\fonte` antes de `\caption` (skip=6pt), `\intextsep`/`\textfloatsep` = 12 pt |
| Equações numeradas à direita, entre parênteses | ok | `amsmath`, equações (1) a (7) |
| Citações harvard/dcu: `\cite` → (Autor, ano); `\citeasnoun` → Autor (ano) | ok | `\usepackage{harvard}`, `\citationstyle{dcu}`, `\bibliographystyle{dcu}`; "e" no lugar de "and" |
| Capa com os campos da normativa | falta 1 dado | todos os campos presentes; o nome do aluno ainda é um marcador |
| Conteúdo obrigatório (introdução com problema, pertinência, objetivos; materiais e métodos; resultados alcançados; resultados esperados; cronograma; referências) | ok | Seções 1 a 6 e Referências |
| Compila sem erros nem citações indefinidas | ok | log local sem erros; zip testado em pasta limpa |
| Toda citação existe no .bib | ok | 35 chaves citadas, 35 entradas no .bbl, BibTeX sem avisos; "et al." desde a 1ª citação (`\citationmode{abbr}`) |
| Todo número bate com os arquivos de resultado | ok | números vêm de macros geradas por `scripts/`; Tabela 1 conferida por recálculo independente |

## 2. Mapa critério → seção

| Critério da banca | Onde o texto responde |
|---|---|
| (a) pertinência do problema | Seção 1, parágrafos 1 a 3 (viés do CC sob mudança na probabilidade a priori; nenhum método vence sempre) |
| (b) relevância científica do tema | Seção 1, parágrafos 3 a 5; Seção 2.3 (meta-aprendizado, aprendizado a partir de batches) |
| (c) objetivos | Seção 1.1 (objetivo geral e quatro específicos) |
| (d) método de pesquisa | Seção 3 (modelo, metacaracterísticas, bases, protocolo pareado, testes estatísticos) |
| (e) interpretação e discussão dos resultados parciais | Seção 4: comparação da configuração principal com as referências (4.1 e 4.2), ablação das nove configurações (4.3), metacaracterísticas (4.4) e discussão (4.5) |
| (f) resultados pretendidos | Seção 5 |
| (g) adequação da bibliografia | Referências: 35 obras citadas, todas conferidas por DOI ou página oficial |
| (h) cronograma | Seção 6, Tabela 2 (até 25/07/2027) |
| (i) português e linguagem acadêmica | texto inteiro, revisado com `guia-de-escrita.md` |
| (j) documento do projeto | checklist acima |

## 3. O que a revisão da banca encontrou e o que foi feito

A revisão (subagente no papel de banca, 10/11/2026) apontou, e o Claude confirmou com scripts próprios:

1. **Prevalências da calibração iguais às do teste no exp_055.** No binário, mesma grade de 21
   prevalências; no multiclasse, os dois UPP com a mesma semente (100% dos vetores iguais).
   O MRQ-SEN (RF) acertava a prevalência exata em mediana de 30,8% dos lotes (EMQ: 0,8%).
   Feito: Seção 4.4 nova; piloto exp_056 (1 repetição) com calibração independente; rodada
   completa do exp_056 em execução; Discussão reescrita (a hipótese fica em aberto).
2. **Configuração escolhida no próprio teste.** Declarado na Discussão; a nova rodada usará
   uma configuração fixada antes (decisão do aluno: a sugestão é MRQ-EMQ (GBR)).
3. **Conclusões além dos dados.** "Vantagem vem principalmente dos extremos" virou "a vantagem
   relativa é maior perto de 0 e de 1"; a tendência por número de classes ficou com a ressalva
   de confundimento; o eixo de dificuldade do suplementar passou a ser o AE do PCC, para evitar
   o viés de usar o EMQ no eixo e no denominador.
4. **Bases quase duplicadas.** Análise de sensibilidade sem as 9 duplicatas (31 bases) na Seção 4.2.
5. **Referências diferentes entre cenários e FM em último.** Declarado nas limitações.
6. **Formatação.** Tabela 2 não invade mais as referências (`\FloatBarrier`); vírgula decimal sem
   espaço em fórmulas (`icomma`); títulos de seção com maiúscula só na primeira palavra; autoria
   do mlquantify corrigida (mantenedor da versão 0.2.1); número do artigo de Moreo et al. (2025).

## 4. Perguntas prováveis da arguição, com respostas curtas

1. **O regressor não aprende a grade de prevalências do teste?** Aprendia, no exp_055 (Seção 4.4).
   Com calibração independente, o acerto exato some e, no binário, o MRQ empata com o EMQ
   (piloto, p = 0,87). A rodada completa do exp_056 está em execução.
2. **E o multiclasse, com as mesmas prevalências na calibração e no teste?** Foi um erro de semente.
   Nas 12 bases do piloto o AE do MRQ-EMQ (GBR) não mudou (0,0466); as bases com muitas classes
   serão medidas na rodada completa.
3. **Qual configuração você recomenda?** MRQ-EMQ (GBR): entre as melhores nos dois cenários, não
   depende do SEN. Na nova rodada ela será fixada antes da análise (a confirmar com o orientador).
4. **Onde está o "meta"? Com importância de 0,97 a 1,00 para a estimativa do EM, isso não é só uma
   recalibração do EM?** Em boa parte, é uma correção não linear do EM aprendida com lotes de
   calibração. O "meta" está na descrição do lote por metacaracterísticas; formalmente é regressão
   sobre distribuições (Szabó et al., 2016). Falta comparar com uma correção simples (isotônica).
5. **E se o tamanho do lote ou a distribuição de prevalências do teste mudarem?** Não foi avaliado;
   está nas análises de sensibilidade (Seção 5).
6. **Por que o FM ficou em último, se Schumacher et al. o põem entre os melhores?** Não se sabe;
   pode ser implementação ou configuração da mlquantify. Está nas limitações e precisa ser
   verificado.
7. **As bases são independentes?** Não totalmente: no multiclasse há versões de digits, letter,
   fashion-mnist e Amazon. Sem as 9 duplicatas, a conclusão do exp_055 se mantém (Seção 4.2), mas
   isso ainda não considera a coincidência da calibração.
8. **Por que manter o SEN com a perturbação nula?** Foi um defeito de implementação, descrito na
   Seção 3.1. Na prática o SEN é o EMQ mais a variação entre metades do lote; a correção está no
   cronograma.
9. **Por que só o AE?** É a medida mais usada e interpretável; RAE e NKLD podem entrar na dissertação.
10. **Qual é o custo computacional?** Não foi medido; está previsto (Seção 5 e cronograma).

## 5. Atualização com o exp_056 (10/11/2026)

O texto passou a usar o MRQ do exp_056 (calibração independente do teste) e as referências do
exp_055. Mudanças nas respostas acima: no binário, o MRQ empata com o EMQ (15 vitórias e 15
derrotas, p ajustado = 1,0); no multiclasse, MRQ-SEN (GBR) e MRQ-EMQ (GBR) têm AE
significativamente menor que o EMQ pelo Wilcoxon (p ajustado de 0,0005), mas não pelo Nemenyi e
não sem as 9 bases quase duplicadas (p = 0,105). Pergunta provável nova: "o resultado multiclasse
não depende das bases Amazon?" Resposta: depende em parte; está declarado na Seção 4.3 e na
Discussão, e a confirmação com configuração fixada está no cronograma.

## 6. Versão com configuração principal e ablação (10/11/2026, noite)

Pedidos do aluno atendidos: "batch" e "dataset" no lugar de "lote" e "base" (macros em itálico);
nenhuma menção ao exp_055 nem à coincidência de prevalências (a antiga Seção 4.1, o parágrafo de
abertura dos resultados e os apêndices antes/depois e de reprodutibilidade saíram); frase de
procedência gerada por `protocolo.py` (só diz "tudo no Linux" depois da reexecução confirmada);
uma única configuração do MRQ na comparação com as referências e as nove em uma ablação à parte;
cores distintas na figura de AE por prevalência.

Os itens 1 e 2 da Seção 3 continuam valendo como histórico, mas o texto agora só descreve o
protocolo correto: os batches de calibração são sorteados com gerador independente do teste
(binário: prevalência uniforme em [0, 1], fora da grade do APP; multiclasse: UPP com outra semente).

Perguntas prováveis novas, com respostas curtas:

1. **Como a configuração principal foi escolhida?** Menor rank médio entre as nove, na média dos
   dois cenários, nos mesmos batches de teste. É um viés a favor do MRQ, declarado na Discussão; a
   primeira atividade do cronograma é confirmar com a configuração fixada e novas sementes.
2. **Por que não pôr as nove configurações no mesmo ranking?** Variantes de um mesmo modelo
   empurram as referências para baixo e inflam o resultado; por isso a ablação fica à parte.
3. **O desempenho depende do número de classes?** Não há associação: Spearman entre o número de
   classes e a razão de AE MRQ-EMQ (GBR)/EMQ = −0,16 (p = 0,31). As curvas por k mínimo (Apêndice C)
   mudam sobretudo porque o conjunto de datasets muda de um ponto para o outro; com k ≥ 46, o PCC
   tem rank médio menor (Wilcoxon p = 0,938, 7 datasets, 6 da Amazon). O AE bruto cai com o número
   de classes para todos os métodos, porque é uma média sobre as classes.
4. **Os experimentos rodaram todos na mesma máquina?** Sim, depois da reexecução no servidor Linux
   das tarefas multiclasse que tinham rodado em outras máquinas (ver PROGRESSO.md).

## 7. Pendências com o aluno

1. Nome completo do aluno na capa (`dados_capa.tex`, ainda é um marcador).
2. Ler as entradas "% VERIFICAR" do `referencias.bib`.
3. Confirmar a regra de escolha da configuração principal (ou fixar outra antes da nova rodada).
4. Decidir se corrige o SEN antes da dissertação.
