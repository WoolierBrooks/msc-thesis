# Reunião de orientação de 30/11/2026: resumo

Fonte: `11-30-2026.mp3` (39 min), transcrito em `transcricao.md` (passe 1) e conferido no
`passe2_audio_normalizado.txt` nos trechos-chave. O Whisper não separa falantes: quem disse cada
coisa foi inferido pelo conteúdo. Os horários abaixo remetem à transcrição.

## Ideia principal

A linha das metacaracterísticas fica de lado por enquanto. O orientador acha o caminho largo
demais: cada escolha abre outras, e cada uma gera uma pergunta da banca ou de um revisor. Ele propõe
um caminho mais estreito, com poucas variações possíveis: **calibrar quantificadores multiclasse**,
unindo duas ideias.

1. **QCal (Lorena, Maletzke e Zalewski)**: uma regressão isotônica aprende a corrigir a estimativa
   de prevalência do próprio quantificador, com pares (estimativa, prevalência real) tirados de
   batches de validação. O artigo é só binário.
2. **Firat (2016)**: todo quantificador vira uma regressão com restrições, y = Xπ, com π ≥ 0 e
   soma 1. A matriz X diz como cada classe real aparece na saída. É assim que métodos binários
   passam a valer no multiclasse.

No multiclasse, a regressão isotônica por classe é imediata: cada classe ganha a sua coluna e a
sua regressão. O problema está depois. O vetor calibrado não soma 1, e é preciso **normalizar**.
Esse é o ponto que o orientador destacou como "a grande sacada" do Firat:

- **normalização isolada**: cada classe é corrigida sozinha e o vetor é dividido pela soma
  ("linearmente"). Foi o que o aluno fez no SMQ ISO (regressão isotônica por classe e depois
  `safe_rows`);
- **normalização combinada**: a correção sai de uma minimização com a matriz X, que liga as
  classes. Mover massa de uma classe mexe mais nas classes "vizinhas" (as que o quantificador
  confunde com ela) e pouco nas distantes. "A massa vai junto."

O Firat aplicou essa ideia aos quantificadores. A proposta agora é aplicá-la às **predições** dos
quantificadores, como pós-processamento. As duas abordagens interessam.

## Cronologia

| Trecho | Assunto |
|---|---|
| 00:00–16:00 | Receio com as metacaracterísticas: atributos, escores, ensembles, parâmetros de outros quantificadores (DyS, Topsøe, Hellinger), *landmarking*, codificadores como a HistNetQ. Cada caminho exige comparar com RQ, HistNetQ e afins, e justificar cada escolha. |
| 15:30–16:05 | O aluno prefere o binário, mais rápido, porque os resultados se repetem no multiclasse. |
| 16:08–16:52 | O orientador: "mais seguro você caminhar pelo caminho do Firat e da calibração", com uma, duas ou três variações. O aluno aceita começar no feriado. |
| 17:50–19:30 | Explicação do Firat: uma matriz por quantificador, montada com o que ele usa (TPR e FPR no ACC, histogramas no DyS e no HDy), e uma minimização. Na calibração, cada linha e coluna é a prevalência estimada de uma classe. |
| 19:30–21:30 | A adaptação: "cada entrada dessa matriz seria a prevalência de validação do quantificador que você quer calibrar". A Isabella tem uma versão só com o regressor e outra com Venn-Abers no fim. O Venn-Abers só existe no binário e ficaria de fora. |
| 24:50–26:10 | O QCal é um regressor isotônico no fim. No multiclasse, a coluna da classe positiva vira uma coluna por classe; o aluno já fez isso no SMQ, "só umas partes de normalização". |
| 26:10–29:40 | Normalização isolada × combinada (acima). "A comparação imediata do seu baseline é fazer justamente isso que você já fez com a ideia do Firat." |
| 29:40–30:40 | Como o Firat sabe quais classes estão próximas? Pela minimização com a matriz (o orientador não lembrava os detalhes). |
| 30:40–31:45 | No mlquantify, os quantificadores com "G" na frente aplicam o Firat (no código instalado, a classe `MatrixAdjustment`, que cita Firat 2016 e é a base do AC e do PAC multiclasse). O orientador supõe que a normalização combinada já existia antes do Firat. |
| 33:20–34:15 | O aluno tem os resultados do SMQ e do SMQ ISO e pode aplicar a normalização sobre eles. O orientador: qualquer algoritmo, com normalização isolada e combinada. |
| 34:40–36:30 | Leitura da Tabela 1 do Firat: bins (HDy), probabilidades, taxas; mínimos quadrados, desvio absoluto, Hellinger. |
| 36:30–39:04 | Definir um prazo para testar a ideia e decidir; o retorno do orientador é entre meados de janeiro e o início de fevereiro. |

## Encaminhamentos

1. Linha das metacaracterísticas suspensa (confirmado pelo aluno em 02/12/2026).
2. Nova linha: calibração de quantificadores multiclasse (QCal + Firat), com normalização isolada
   × combinada, aplicada a vários quantificadores-base.
3. Venn-Abers fora, por só existir no binário.
4. Prazo para o teste: a definir com o orientador, na volta das férias.
5. Pendência de literatura: verificar se a normalização combinada é anterior ao Firat, como o
   orientador supõe. Nenhuma referência nova entra sem DOI conferido e marca "% VERIFICAR".

## Leitura da "normalização" (a confirmar com o aluno)

Seja p̂ a estimativa do quantificador num batch e φ_c a regressão isotônica da classe c. O vetor
z = (φ_1(p̂_1), …, φ_K(p̂_K)) não soma 1.

- Isolada: π̂ = z / Σ z.
- Combinada (Firat sobre as predições): π̂ = argmin ‖y − Xπ‖² com π ≥ 0 e Σ π = 1. A coluna k de X
  é a estimativa média do quantificador nos batches de validação formados só pela classe k
  (estimada por mínimos quadrados sobre todos os pares de validação). Os termos fora da diagonal
  medem quanto o quantificador confunde as classes; são eles que fazem "a massa ir junto".
