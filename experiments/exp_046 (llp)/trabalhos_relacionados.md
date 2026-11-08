# Trabalhos relacionados: quantificação a partir de proporções de bags (LLP)

Varredura feita em 2026-10-20 com quatro frentes de busca, cada uma com citações
para frente e para trás e leitura de texto completo quando disponível: (1) linha
simétrica (Qi et al. / HistNetQ); (2) literatura de LLP; (3) literatura de
quantificação (livro, LQ 2021–2025, LeQua 2022/2024, surveys); (4) áreas
vizinhas (estimação de proporção de mistura, UU learning, dados agregados,
inferência ecológica, aplicações). Fontes: Semantic Scholar, OpenAlex, arXiv,
CEUR, anais do LQ, sites dos autores.

**Pergunta:** alguém já treinou um classificador LLP (como o EPRM) só com
proporções de bags e o usou dentro de quantificadores clássicos (EMQ, DyS, ACC,
CC/PCC), estimando também das bags o que esses quantificadores precisam (prior de
treino, distribuições por classe), e avaliou como quantificação sob mudança de
prevalência contra baselines de quantificação?

**Resposta:** nenhuma das quatro frentes encontrou esse trabalho. A própria
comunidade de quantificação afirma o contrário (ver §1).

Notas: **A** = faz essencialmente o mesmo; **B** = treina quantificadores com
proporções de bags, ou liga explicitamente LLP e quantificação, ou estima
proporções de grupos novos a partir de grupos com proporção conhecida;
**C** = adjacente.

## 1. A lacuna declarada pela própria área (citações para o posicionamento)

- **Pérez-Mon, Moreo, del Coz, González. Quantification using permutation-invariant
  networks based on histograms (HistNetQ).** Neural Computing and Applications
  37(5):3505–3520, 2025. arXiv:2403.15123.
  > "Current quantification algorithms can not be applied to problems in which labels
  > are provided at the aggregate level (i.e., datasets of 'type D′'). [...] the object
  > of study of research areas like multi-instance learning [...] and learning from
  > label proportions (LLP) [...]. Notice that the symmetric approach enables tackling
  > these problems directly."

  Na conclusão: "allows HistNetQ to be applied to scenarios in which traditional
  methods cannot". O pipeline *classificador LLP + quantificador clássico* do exp_046
  contradiz essa afirmação.
- **Pérez-Mon, del Coz, González. Quantification via Gaussian latent space
  representations (GMNet).** arXiv:2501.13638 (2025; uma das buscas lista *Neural
  Networks* 201:108886, 2026 — conferir).
  > "deep learning methods are able to exploit bags labeled by prevalence for training,
  > a capability that traditional methods lack (although, they use this data for
  > validation and hyperparameter tuning)."

  Para comparar com os métodos tradicionais, os autores pediram aos organizadores
  do LeQua 2024 os rótulos individuais das bags do T2. Nos trabalhos futuros citam
  LLP [Yu et al., 2014], mas na direção inversa: usar a arquitetura deles para LLP.
- **Esuli, Fabris, Moreo, Sebastiani. *Learning to Quantify*. Springer (IR Series
  47), 2023, acesso aberto. §6.4 "Related Tasks", pp. 118–120.**
  - §6.4.1: LLP é "the other way around with respect to quantification".
  - §6.4.2, "A Possible Variant of the Quantification Task", propõe como trabalho
    futuro treinar quantificadores com amostras rotuladas só no agregado. A proposta
    é feita apenas como regressão (abordagem simétrica):
    > "applications in which there is no access to the individual labels but a label
    > at the collective level is available, indeed exist (as in the 'learning with
    > label proportions' task) [...] it might be interesting to investigate whether
    > the advantages brought about by this formulation offset its disadvantages or not."

## 2. Precedentes mais próximos

| Trabalho | Nota | O que faz | O que falta em relação ao exp_046 |
|---|---|---|---|
| **Quadrianto, Smola, Caetano, Le. Estimating Labels from Label Proportions (MeanMap).** JMLR 10:2349–2374, 2009 | B+ (conceitualmente A) | Recupera as médias de embedding por classe a partir das bags por mínimos quadrados — a mesma desmistura que usamos no DyS, só que em embeddings de kernel. Na §6.2 ("Unknown Test Label Proportions") estima a proporção do teste casando distribuições. Diz que o maior ganho vem de "using both methods in conjunction". | No experimento: "we assume that we can compute µclass X[y] directly, i.e. the instances are labeled". A cadeia só-com-bags nunca foi testada. Usa um único nível de shift, nenhum baseline de quantificação e nenhum quantificador sobre scores. |
| **Ardehaly & Culotta. Mining the Demographics of Political Sentiment from Twitter Using LLP.** ICDM 2017, arXiv:1708.08000 | B | Treina classificadores LLP com proporções de censo e pesquisas e estima proporções populacionais por hard-voting (= CC) e soft-voting (= PCC), comparando com pesquisas de opinião. | Usa só CC/PCC, sem ACC/EMQ/DyS, sem citar a literatura de quantificação e sem protocolo de mudança de prevalência. |
| **Ørting, Petersen, Thomsen, Wille, de Bruijne. Learning to quantify emphysema extent: What labels do we need?** IEEE JBHI 2020, arXiv:1810.07433 | B | Compara 5 classificadores LLP e 4 de MIL em 600 tomografias, estimando a extensão (proporção) de bags de teste pela média = CC. | "Quantificação" no sentido médico; sem protocolo de shift e sem quantificadores corretivos. |
| **Bortsova et al. Deep Learning from Label Proportions for Emphysema Quantification.** MICCAI 2018, arXiv:1807.08601 | B/C | Rede LLP treinada com intervalos de proporção; prevê a fração de tecido doente. | Idem. |
| **Yu, Choromanski, Kumar, Jebara, Chang. On Learning from Label Proportions (EPRM).** arXiv:1402.5902 | B | Limite de VC para o erro de proporção em bags novas; o operador φ do paper é um CC sobre o classificador LLP. | Só teoria, com bags iid; sem mudança de prevalência e sem quantificadores. |
| **Sun, Sheldon, O'Connor. A Probabilistic Approach for LLP Applied to the US Presidential Election.** ICDM 2017 | B | Inferência ecológica como LLP: compara métodos LLP e regressão de distribuições na previsão de votos por subgrupo. | Sem métodos de quantificação. |

## 3. Linha simétrica: quantificadores treinados com bags

- **Qi, Khaleel, Tavanapong, Sukul, Peterson. A Framework for Deep Quantification
  Learning (DQN).** ECML PKDD 2020 (LNCS 12457, 2021). **C+.** Primeiro quantificador
  simétrico, mas as "tuplets" são geradas de dados rotulados individualmente; não
  fala de LLP. A tese de doutorado de Lei Qi (Iowa State, 2021) também não.
- **HistNetQ** (§1). **B.** O Bag Mixer (união de metades de 2 bags, com a
  prevalência média ponderada) é parente das uniões de bags do SMQ_LLP.
- **González, P. UniOviedo(Team1) at LeQua 2022.** CEUR Vol-3180, pp. 1881–1888.
  **B.** Treinou só com as bags de dev rotuladas por prevalência: "As example labels
  are not needed at all in this DNN architecture, dev samples were used as the base
  of the training process."
- **Esuli, Moreo, Sebastiani, Sperduti. Overviews do LeQua 2022 (CEUR Vol-3180) e do
  LeQua 2024 (LQ 2024).** **B.** As bags de dev vinham só com a prevalência, mas
  sempre havia também um treino rotulado individualmente, então nenhuma tarefa era
  só-LLP. Os métodos agregativos usaram as bags só para seleção de modelos; nenhum
  participante treinou um classificador LLP com elas.
- **Pérez-Mon & González. UniOviedo at LeQua2024 (GMNet).** LQ 2024, pp. 97–101.
  **B.** Metade das bags de treino geradas por APP, metade só com prevalência.
- **Bunse, Moreo, Sebastiani. A Tutorial on Quantification.** ECML/PKDD 2024.
  **B/C.** Os slides definem LLP como predição bag → prevalência ("Symmetric"),
  enquanto o livro define LLP como classificação de instâncias. Vale registrar essa
  inconsistência de terminologia na dissertação.
- **Adjacentes (C):** QuaNet (Esuli, Moreo, Sebastiani, CIKM 2018); KDEy (Moreo,
  González, del Coz, Machine Learning 2025); CC-GMNet-TS (Kabir et al., PAKDD 2026);
  quantificação em grafos (Damke & Hüllermeier 2025); Dussap (tese, Paris-Saclay
  2024, quantificadores de kernel mean). Nenhum usa LLP.

## 4. LLP de instância: avaliam acurácia, não prevalência

Todos **C**: avaliam classificação de instâncias, sem prevalência em batches com
shift e sem quantificadores.

- **Busa-Fekete et al. Easy LLP**, NeurIPS 2023. Precisa da marginal p, estimada
  como a média das proporções das bags — a mesma estimativa que usamos como prior de
  treino do EMQ. Diz que o casamento de médias por bag (que é o EPRM) é "hardly
  analyzed theoretically, or even considered as a baseline for experimental
  comparisons".
- **Applebaum et al. GeneralUPM**, arXiv:2509.15145, 2025. No Criteo online re-estima
  a marginal p por bloco para acompanhar a deriva do CTR; trata a deriva de prior pela
  marginal, não por um quantificador.
- **Ardehaly & Culotta. DLLP**, ICDMW 2017; **domain adaptation**, IJCAI 2016;
  **label regularization**, NAACL 2015; **noisy proportions**, SNAM 2018.
- **Scott & Zhang**, NeurIPS 2020: usa o BER por ser "immune to shifts in class
  prevalence". Também Zhang, Wang & Scott (LLPFC), NeurIPS 2022.
- **Patrini et al. (Almost) No Label No Cry**, NIPS 2014.
- **Tsai & Lin LLP-VAT**, ACML 2020: usa o erro de proporção em bags de validação só
  para selecionar modelos.
- **Brahmbhatt et al. LLP-Bench**, CIKM 2024.
- **Javanmard et al.**, 2024 (aggregate responses; PriorBoost).
- **MixBag**, ICCV 2023 — gêmeo do Bag Mixer do lado LLP; os dois trabalhos não se citam.
- **Kubo et al.**, ECAI 2024.
- **Singh et al. LLP + covariate shift**, arXiv:2411.12334 — shift de covariáveis,
  não de prior.
- **Ma et al. LLP-MM**, arXiv:2610.21262, 2026.
- **Kück & de Freitas**, UAI 2005.
- **Franco (UFV, 2021)**, dissertação sobre seleção de hiperparâmetros em LLP
  (validação por bags) — único trabalho brasileiro de LLP encontrado; sem
  quantificação.

## 5. Áreas vizinhas

- **Estimação de proporção de mistura / vários conjuntos não rotulados com priors
  conhecidos** (Lu, Niu, Menon, Sugiyama, ICLR 2019; Lu et al., ICML 2021 e
  AISTATS 2020; Wu et al., 2023). **C.** Assumem que o prior do teste é conhecido:
  "we assume all necessary class priors are also given". É uma lacuna citável que a
  quantificação preenche.
- **Desmistura de distribuições por classe** (Blanchard & Scott, AISTATS 2014;
  Katz-Samuels, Blanchard & Scott, JMLR 2019). **B no lado da desmistura.** É a forma
  geral do passo de desmistura dos histogramas do nosso DyS, mas não quantifica
  amostras novas. Os trabalhos de estimação de proporção de mistura (Scott 2015;
  Ramaswamy et al. 2016; DEDPUL; Garg et al. 2021; Zhu et al. 2023) são **C** —
  cenário PU / duas amostras.
- **Casamento de distribuições por MMD** (Iyer, Nath, Sarawagi, ICML 2014). **B−/C.**
  Teoria do passo de casamento, mas com treino rotulado.
- **Dados agregados / inferência ecológica / regressão de distribuições**
  (Flaxman et al., KDD 2015 e arXiv:1611.03787; Szabó et al., JMLR 2016; Law et al.,
  NeurIPS 2018; Zhang et al., NeurIPS 2020; Culotta et al., AAAI 2015). **B/C.**
  Preveem proporções de grupos novos por regressão (análogo do lado simétrico), sem
  baselines de quantificação.
- **Aplicações:** sensoriamento remoto (Ramos-Pollán & González, arXiv:2306.12461) e
  epidemiologia (Law et al.). **C.**

## 6. O que parece novo no exp_046 (redação sugerida: "até onde sabemos")

1. Usar classificadores LLP dentro de quantificadores clássicos, com as estatísticas
   de que eles dependem estimadas só das bags:
   - **EMQ:** prior de treino = média ponderada das proporções das bags.
   - **DyS:** histogramas de score por classe desmisturados das bags por NNLS, com
     scores out-of-fold por bag.

   A ideia de "LLP + casamento de distribuições" foi enunciada no MeanMap (2009, §6.2),
   mas nunca testada só com bags, nem com histogramas de score, nem com EMQ.
2. O SMQ_LLP: um regressor calibrado em uniões de bags como batches de prevalência
   conhecida.
3. A primeira comparação, nos mesmos batches APP, entre:
   - (i) classificador LLP + quantificador;
   - (ii) quantificadores simétricos (HistNetQ, DeepSets);
   - (iii) LLP de instância (DLLP, EasyLLP, GeneralUPM) como CC/PCC;
   - (iv) o oráculo supervisionado.

   Os métodos de LLP nunca tinham sido avaliados como quantificadores sob mudança de
   prevalência.
4. O resultado contradiz empiricamente a afirmação do HistNetQ e do GMNet de que
   quantificadores tradicionais não se aplicam a dados rotulados só no agregado.

## 7. Não verificado / limites da busca

- Google Scholar e DBLP não puderam ser consultados por automação; a cobertura de
  citações do Semantic Scholar/OpenAlex para 2025–2026 pode estar incompleta.
- Não lidos:
  - tese de doutorado de Pérez-Mon (2026, "Técnicas de Deep Learning para
    Cuantificación"), que pode discutir LLP;
  - texto de Flaxman et al. (KDD 2015, só fontes secundárias);
  - Sun, Sheldon & O'Connor (só resumo);
  - Hernández-González et al. (taxonomia, PRL 2016);
  - Musicant et al. (ICDM 2007);
  - González & del Coz (LQ 2021, só resumo);
  - Maletzke et al. (ICDM 2021).
- Antes de citar, conferir venue e ano de: HistNetQ (NCA 2025), GMNet (*Neural
  Networks* 2026?) e Scott & Zhang (NeurIPS 2020).
