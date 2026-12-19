"""Diagnóstico do CLUST_AffinityPropagation do exp_042 (grava diagnostico_affinity.md).

O exp_042 não guardou quantos clusters cada algoritmo achou e silenciou os avisos
(warnings.filterwarnings("ignore")), então não dá para saber pelo log se o AffinityPropagation
convergiu. Aqui o ajuste é refeito exatamente como na repetição 1 do exp.py (lido sem alteração,
importado daqui): mesmo carregamento, split 70/30 estratificado com semente 42, StandardScaler no
treino, subamostra estratificada de até 3000 instâncias e AffinityPropagation(random_state=42) com
os demais parâmetros padrão do sklearn. Para comparar, o MiniBatchKMeans com k = número de classes,
como no exp.py (ajustado no treino inteiro).

Para cada dataset: número de clusters, se houve aviso de não convergência, número de iterações e a
acurácia no teste do ClusterQuantifier usado como classificador (cada instância recebe a classe
majoritária do cluster atribuído), que é o que o CC sobre clustering conta.

Uso: python diagnostico_affinity.py
"""
import os
import time
import warnings

import numpy as np
import pandas as pd
from sklearn.cluster import AffinityPropagation, MiniBatchKMeans
from sklearn.exceptions import ConvergenceWarning
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

import exp as E

HERE = os.path.dirname(os.path.abspath(__file__))


def acuracia(cq, X, y):
    ids = cq._assign_clusters(X)
    pred = np.array([cq.cluster_to_class_.get(c, cq.default_class_) for c in ids])
    return float((pred == y).mean()), int((ids == -1).sum())


def main():
    datasets = pd.read_csv(os.path.join(HERE, "results.csv"))["dataset"].unique().tolist()
    erros = pd.read_csv(os.path.join(HERE, "tabela_erros_medios.csv")).set_index("dataset")
    linhas = []
    for ds in datasets:
        t0 = time.perf_counter()
        X_all, y_all = E.load_full_dataset(ds, "quapy", None)
        rep_seed = E.SEED
        Xtr, Xte, ytr, yte = train_test_split(X_all, y_all, test_size=0.3, random_state=rep_seed,
                                              stratify=y_all)
        k = len(np.unique(ytr))
        yte = np.array([y if y < k else 0 for y in yte])
        sc = StandardScaler()
        Xtr, Xte = sc.fit_transform(Xtr), sc.transform(Xte)

        ap = E.ClusterQuantifier(lambda: AffinityPropagation(random_state=rep_seed), n_classes=k,
                                 max_train_size=E.CLUSTER_SUBSAMPLE_CAP, random_state=rep_seed)
        with warnings.catch_warnings(record=True) as avisos:
            warnings.simplefilter("always")
            ap.fit(Xtr, ytr)
        nao_conv = any(issubclass(a.category, ConvergenceWarning) for a in avisos)
        n_ap = len(ap.model.cluster_centers_indices_)
        tam = np.bincount(ap.model.labels_[ap.model.labels_ >= 0]) if n_ap else np.array([0])
        acc_ap, sem_cluster = acuracia(ap, Xte, yte)

        km = E.ClusterQuantifier(lambda: MiniBatchKMeans(n_clusters=k, random_state=rep_seed, n_init=10),
                                 n_classes=k, max_train_size=None, random_state=rep_seed)
        km.fit(Xtr, ytr)
        acc_km, _ = acuracia(km, Xte, yte)

        linhas.append(dict(dataset=ds, classes=k, n_treino=len(Xtr),
                           n_ajuste=min(len(Xtr), E.CLUSTER_SUBSAMPLE_CAP), clusters_ap=n_ap,
                           tam_mediano=float(np.median(tam)), aviso_nao_convergiu=nao_conv,
                           iteracoes=int(ap.model.n_iter_), teste_sem_cluster=sem_cluster,
                           acc_ap=acc_ap, acc_kmeans=acc_km,
                           ae_ap=float(erros.loc[ds, "CLUST_AffinityPropagation"]),
                           ae_kmeans=float(erros.loc[ds, "CLUST_MiniBatchKMeans"]),
                           seg=time.perf_counter() - t0))
        print(f"{ds}: {n_ap} clusters, aviso={nao_conv}, acc AP {acc_ap:.3f} × KMeans {acc_km:.3f} "
              f"({time.perf_counter() - t0:.0f} s)", flush=True)

    d = pd.DataFrame(linhas)
    d.to_csv(os.path.join(HERE, "diagnostico_affinity.csv"), index=False)

    def f(x, n=3):
        return f"{x:.{n}f}".replace(".", ",")

    out = ["# exp_042: o que o AffinityPropagation achou (diagnóstico)", "",
           "Ajuste refeito com o mesmo código e as mesmas sementes da repetição 1 do exp.py "
           "(ver diagnostico_affinity.py). AffinityPropagation com os parâmetros padrão do sklearn "
           "(similaridade = −distância euclidiana ao quadrado, preference = mediana das "
           "similaridades, damping 0,5, até 200 iterações), ajustado numa subamostra estratificada "
           "de até 3000 instâncias do treino; o número de clusters é decidido pelo algoritmo. "
           "O MiniBatchKMeans usa k = número de classes, como no exp.py. Acurácia: no teste "
           "(30%), com cada instância recebendo a classe majoritária do seu cluster. AE: erro "
           "médio do exp_042 (tabela_erros_medios.csv), sem recálculo.", "",
           "| dataset | classes | instâncias no ajuste | clusters do AP | tamanho mediano | "
           "aviso de não convergência | acurácia AP | acurácia KMeans | AE AP | AE KMeans |",
           "|---|---|---|---|---|---|---|---|---|---|"]
    for r in d.itertuples():
        out.append(f"| {r.dataset} | {r.classes} | {r.n_ajuste} | {r.clusters_ap} | "
                   f"{f(r.tam_mediano, 0)} | {'sim' if r.aviso_nao_convergiu else 'não'} | "
                   f"{f(r.acc_ap)} | {f(r.acc_kmeans)} | {f(r.ae_ap)} | {f(r.ae_kmeans)} |")
    out += ["", f"Clusters do AP: de {d.clusters_ap.min()} a {d.clusters_ap.max()} (mediana "
            f"{f(d.clusters_ap.median(), 0)}); avisos de não convergência: "
            f"{int(d.aviso_nao_convergiu.sum())} de {len(d)}; instâncias de teste sem cluster: "
            f"{int(d.teste_sem_cluster.sum())}. Acurácia do AP maior que a do KMeans em "
            f"{int((d.acc_ap > d.acc_kmeans).sum())} de {len(d)} datasets."]
    with open(os.path.join(HERE, "diagnostico_affinity.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
