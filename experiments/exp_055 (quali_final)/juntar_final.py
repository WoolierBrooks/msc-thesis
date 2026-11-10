"""Junta as três partes do multiclasse do exp_055 em results_multiclasse_lr_final.csv:
  servidor -> results_multiclasse_lr.csv         (17 datasets caros, do mais caro para o mais barato)
  local    -> results_multiclasse_lr_local.csv   (os outros 23, completos)
  local2   -> results_multiclasse_lr_local2.csv  (os 17 do servidor, do mais barato para o mais caro)
Uma (dataset, repetição) é aproveitada só se estiver completa (17 modelos x 1000 batches) e vem de
uma única fonte, na prioridade servidor > local2. Mesmo protocolo e sementes nas três máquinas."""
import os
import pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
SERVIDOR = ["poker_hand", "fashion-mnist.csv", "Walking.csv", "fashion-mnist_train.csv",
            "dataset_1457_amazon-commerce-reviews.csv", "letter", "letter.csv", "Chessgame.csv",
            "fashion-mnist_test.csv", "!dataset_372_internet_usage.csv", "connect-4", "chess",
            "isolet", "Avila.csv", "shuttle", "hand_digits", "dry-bean"]
KEY = ["dataset", "repetition", "modelo", "variante", "batch"]
FONTES = [("servidor", "results_multiclasse_lr.csv", True),
          ("local", "results_multiclasse_lr_local.csv", False),
          ("local2", "results_multiclasse_lr_local2.csv", True)]


def ler(arq, servidor):
    partes = []
    for ch in pd.read_csv(os.path.join(HERE, arq), chunksize=5_000_000, on_bad_lines="skip"):
        ch = ch.dropna(subset=["erro"])
        ch["repetition"] = ch["repetition"].astype(int)
        ch["batch"] = ch["batch"].astype(int)
        partes.append(ch[ch.dataset.isin(SERVIDOR) == servidor])
    d = pd.concat(partes).drop_duplicates(KEY)
    n = d.groupby(["dataset", "repetition"]).size()
    nb = d.groupby(["dataset", "repetition"]).batch.nunique()
    nm = d.groupby(["dataset", "repetition"]).apply(lambda g: (g.modelo + "|" + g.variante).nunique())
    ok = n.index[(nm == 17) & (n == 17 * nb) & (nb >= 1000)]
    print(f"{arq}: {len(n)} (dataset, rep) lidos, {len(ok)} completos")
    return d.set_index(["dataset", "repetition"]).loc[ok].reset_index()


tem = set()
final = []
for nome, arq, servidor in FONTES:
    if not os.path.exists(os.path.join(HERE, arq)):
        print(f"⚠️  {arq} ausente, pulando")
        continue
    d = ler(arq, servidor)
    pares = set(zip(d.dataset, d.repetition)) - tem
    if not pares:
        continue
    idx = pd.MultiIndex.from_tuples(sorted(pares), names=["dataset", "repetition"])
    d = d.set_index(["dataset", "repetition"]).loc[idx].reset_index()
    print(f"   -> {nome}: {len(pares)} (dataset, rep) usados")
    tem |= pares
    final.append(d)
d = pd.concat(final)
chk = d.groupby("dataset").agg(reps=("repetition", "nunique"), linhas=("erro", "size"))
print(chk.to_string())
print(f"datasets: {len(chk)} | incompletos: {(chk.reps < 30).sum()}")
d.to_csv(os.path.join(HERE, "results_multiclasse_lr_final.csv"), index=False)
print("salvo results_multiclasse_lr_final.csv")
