"""Por que o FM do mlquantify (referência multiclasse da quali) erra mais que o FM do Firat?

Para cada dataset do piloto (repetição 1, batches de 500 do exp_055/056):
  1. ajusta o FM do mlquantify como na quali (FM(learner=regressão logística da repetição)) e
     confere que ele reproduz o erro da referência batch a batch;
  2. mostra o vetor do batch de teste que o FM monta: CC().aggregate(escores > prevalências de
     treino). O CC trata a matriz booleana achatada como rótulos 0 e 1: devolve a fração de
     entradas falsas na classe 0, a de verdadeiras na classe 1 e zero nas demais. O vetor
     correto (Friedman) é a fração de instâncias acima da prevalência de treino, classe a classe;
  3. troca só esse vetor pelo de Friedman (fração acima da prevalência, por classe), mantendo a
     matriz do mlquantify, que é montada com outra regra: uma classe por instância (a de maior
     escore entre as que passam da prevalência);
  4. aplica no batch de teste a mesma regra da matriz (uma classe por instância), deixando os
     dois lados da equação coerentes;
  5. compara com o FM do Firat do exp_058 (indicador de Friedman nos dois lados).

Uso: python conferir_fm.py   (grava conferencia_fm.md)
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

import rodar
from mlquantify import config_context
from mlquantify.adjust_counting import CC, FM

P = rodar.P
HERE = os.path.dirname(os.path.abspath(__file__))
DATASETS = ["cmc", "mhr", "wine-quality", "page_block", "digits", "Mfeat.csv", "yeast", "letter"]
REF = pd.read_csv(os.path.join(HERE, "piloto_b500", "referencias_conferidas.csv"))
ENTRADAS = {ds: (src, meta) for ds, src, meta in P.ALL_ENTRIES}

linhas = ["# Conferência do FM do mlquantify (referência multiclasse da quali)", "",
          "Repetição 1, batches de 500 (os do exp_055/056). AE médio nos 1000 batches de teste.", "",
          "| dataset | C | FM mlquantify (refeito) | FM da quali | dif. máx. por batch | vetor do batch = [frac. falsos, frac. verdadeiros, 0, ...] | só o vetor trocado (Friedman) | vetor com a regra da matriz | FM do Firat (exp_058) |",
          "|---|---|---|---|---|---|---|---|---|"]
for ds in DATASETS:
    src, meta = ENTRADAS[ds]
    rep_seed = P.SEED
    X, y = P.load_full_dataset(ds, src, meta)
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.3, random_state=rep_seed, stratify=y)
    C = len(np.unique(ytr))
    sc = StandardScaler()
    Xtr, Xte = sc.fit_transform(Xtr), sc.transform(Xte)
    lotes = list(P.UPP(batch_size=500, n_prevalences=1000, repeats=1,
                       random_state=rep_seed).split(Xte, yte))
    Pr = np.array([P.safe_prevalence_vector(P.get_prev_from_labels(yte[i], classes=np.arange(C)), C)
                   for i in lotes])
    fm = FM(learner=P.make_clf(rep_seed)).fit(Xtr, ytr)
    S = fm.learner.predict_proba(Xte)
    priors = np.bincount(ytr, minlength=C) / len(ytr)
    e_ml, e_fix, e_coer, bug_ok = [], [], [], True
    for i, p in zip(lotes, Pr):
        e_ml.append(np.abs(P.safe_prevalence_vector(fm.predict(Xte[i]), C) - p).mean())
        Bm = S[i] > priors
        with config_context(prevalence_return_type="array"):
            v = np.asarray(CC().aggregate(Bm, ytr))
        esperado = np.zeros(C)
        esperado[0], esperado[1] = 1 - Bm.mean(), Bm.mean()
        bug_ok &= np.allclose(v, esperado)
        correto = Bm.mean(axis=0)                          # fração acima da prevalência, por classe
        est = fm._solve_adjustment(fm.CM.copy(), correto)
        e_fix.append(np.abs(P.safe_prevalence_vector(est, C) - p).mean())
        melhor = np.argmax(np.where(Bm, S[i], -np.inf), axis=1)    # regra da matriz do mlquantify
        coer = np.bincount(melhor, minlength=C) / len(melhor)
        est = fm._solve_adjustment(fm.CM.copy(), coer)
        e_coer.append(np.abs(P.safe_prevalence_vector(est, C) - p).mean())
    ref = REF[(REF.dataset == ds) & (REF.repetition == 1) & (REF.modelo == "FM")].sort_values("batch")["erro"].to_numpy()
    z = np.load(os.path.join(HERE, "piloto_b500", "tarefas", f"{rodar.nome_arquivo(ds, 0, 'x').split('/')[-1]}"))
    firat = z["erros"][list(z["bases"]).index("FM"), 0].mean()
    linhas.append(f"| {ds} | {C} | {np.mean(e_ml):.4f} | {ref.mean():.4f} | {np.abs(np.array(e_ml) - ref).max():.1e} | "
                  f"{'sim' if bug_ok else 'não'} | {np.mean(e_fix):.4f} | {np.mean(e_coer):.4f} | {firat:.4f} |")
    print(linhas[-1], flush=True)

linhas += ["", "Leitura: se a coluna do vetor do batch diz \"sim\" em todos, o FM multiclasse do "
           "mlquantify 0.2.1 usa como vetor de teste a fração de falsos e verdadeiros da matriz "
           "inteira, atribuída às classes 0 e 1, e não a fração por classe. Compare as duas "
           "últimas colunas antes de concluir se a regra coerente basta."]
with open(os.path.join(HERE, "conferencia_fm.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(linhas) + "\n")
