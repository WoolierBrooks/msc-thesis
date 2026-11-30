# Estrutura proposta da dissertação (PARADA: depende do aluno)

Proposta de 30/11/2026. Título, pergunta condutora, objetivos e contribuições são decisões do
aluno (regra 5 do CLAUDE.md). Nada aqui foi escrito no LaTeX ainda.

## Pergunta condutora

> O que um regressor precisa ver de um batch para estimar a sua prevalência?

Ela organiza o texto como um percurso (B9): começa sem classificador nenhum, passa pelo resumo
mais simples dos escores e sobe, degrau por degrau, até as metacaracterísticas de quantificação.
Cada capítulo de resultados responde a um trecho dessa pergunta.

## Título

O título da quali era "MRQ: quantificação por regressão sobre metacaracterísticas da distribuição
de escores". Ele continua correto se o exp_057 confirmar que os escores são a melhor entrada. Se a
versão sem classificador (atributos) entrar como contribuição, um título mais amplo cabe melhor,
por exemplo "MRQ: quantificação por regressão sobre metacaracterísticas de batches". Recomendação:
decidir depois dos resultados do exp_057.

## Objetivos (proposta)

Geral: propor e avaliar o MRQ, um quantificador que estima a prevalência de um batch por regressão
sobre metacaracterísticas do próprio batch, e identificar quais metacaracterísticas sustentam o seu
desempenho e a que custo.

Específicos:
1. formalizar o MRQ: batches de treinamento amostrados do conjunto de treinamento, extração das
   metacaracterísticas e treinamento do regressor;
2. comparar as entradas possíveis do regressor (atributos do batch, escores sem resumo,
   metacaracterísticas descritivas e metacaracterísticas de quantificação), do modelo mais
   simples ao mais completo, considerando o custo computacional;
3. analisar a sensibilidade do MRQ ao tamanho do batch e ao número de batches de treinamento;
4. comparar o MRQ com quantificadores agregativos e não agregativos em cenários binários e
   multiclasse, com protocolo pareado e testes estatísticos.

## Capítulos

| Cap. | Título provisório | Pergunta que abre | Conteúdo | Origem |
|---|---|---|---|---|
| 1 | Introdução | Por que contar não basta? | exemplos concretos; constatações (i)–(iii); lacuna; hipótese; pergunta condutora; objetivos; contribuições; organização do texto | quali, Seção 1, encurtada frase a frase |
| 2 | Classificação e quantificação | O que muda quando o interesse é a proporção, não o rótulo? | classificação (classificador, escore, probabilidade a posteriori, calibração, matriz de confusão, tpr e fpr, avaliação); quantificação; tabela comparando as duas; exemplo numérico do viés do CC sob mudança na probabilidade a priori; tipos de mudança de distribuição; protocolos APP e UPP; medidas de erro | quali 2.1, muito expandida (B3) |
| 3 | Como os quantificadores leem um batch | O que cada método recebe e o que supõe? | taxonomia (agregativos × não agregativos, expandida: O15, O46); por família, a entrada no treinamento e na aplicação: predições rígidas (CC, ACC, MS), escores (PCC, PACC, EMQ, EMQ-BCTS), distribuição dos escores (HDy, DyS, KDEy-ML), atributos (HDx, DMx, ReadMe, HistNetQ), batches de treinamento (QuaNet, RQ, MLQ, SMQ); tabela de entradas | quali 2.2, expandida (B4) |
| 4 | Meta-aprendizado e metacaracterísticas | O que a literatura sabe sobre descrever uma tarefa por números? | problema de seleção de algoritmos; níveis base e meta; metacaracterísticas (simples, estatísticas, teoria da informação, baseadas em modelo, *landmarking*, complexidade); PyMFE; meta-aprendizado na quantificação (Gomes; MLQ no nível do batch); regressão sobre distribuições; *stacking* e RQ; a lacuna | quali 2.3, expandida com revisão nova (referências a verificar) |
| 5 | O MRQ | Como transformar um batch em um exemplo de regressão? | formalização; geração dos batches de treinamento; as três famílias de metacaracterísticas (descritivas, de quantificação, de atributos) com fórmulas e custo assintótico; regressores; o caso mais simples (média + regressor linear ≈ PACC) | quali 3.1, expandida |
| 6 | Protocolo experimental | Como comparar de forma justa? | datasets; divisão; classificador base; batches de teste e de treinamento e a independência entre eles; referências; medidas; testes estatísticos; máquina e medição de tempo | quali 3.2 |
| 7 | O que o regressor precisa ver | Sem classificador funciona? E com só a média? O que cada degrau acrescenta, e a que custo? | exp_057: atributos (resposta à banca); escores sem resumo; escada descritiva; escada de quantificação; combinações; custo × erro; regressores; tamanho do batch; número de batches de treinamento; escolha da configuração | novo |
| 8 | O MRQ frente aos quantificadores | O MRQ escolhido erra menos que os métodos existentes? | binário (exp_056/057 × exp_055); multiclasse (exp_056); não agregativos (próximo experimento); onde o MRQ ganha e onde perde (prevalências extremas, dificuldade do dataset) | quali 4.1–4.2 + novo |
| 9 | Discussão | O que as metacaracterísticas capturam? | importância e η² das metacaracterísticas; relação com as hipóteses dos métodos; limitações | quali 4.4–4.5 e apêndices |
| 10 | Conclusão | Qual a resposta à pergunta condutora? | resposta; contribuições; trabalhos futuros | novo |
| A–D | Apêndices | | tabelas por dataset, hiperparâmetros, figuras complementares | quali, apêndices |

## O que depende do aluno

1. Pergunta condutora e título (este arquivo).
2. Objetivos geral e específicos e contribuições.
3. Modelo LaTeX oficial de dissertação do PGEEC: se houver, colocar em `dissertacao/modelo_pgeec/`.
   Sem ele, o texto é escrito em capítulos independentes do preâmbulo, para trocar depois.
4. Branch: continuar na `quali` (regra 7 do CLAUDE.md) ou abrir uma branch `dissertacao`.
5. Regra para escolher a configuração do MRQ sem usar o teste (validação interna nos batches de
   treinamento ou confirmação com sementes novas).
6. O que contar dos becos sem saída (seção 2 do guia), em particular o vazamento do exp_055 e as
   ablações exp_051–054, que tinham o mesmo problema de grade de prevalências.
