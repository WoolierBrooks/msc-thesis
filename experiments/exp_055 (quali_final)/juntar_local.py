"""Junta a parte do servidor e a parte local do multiclasse do exp_055 em
results_multiclasse_lr_final.csv. Cada dataset vem INTEIRO de uma máquina só
(servidor: os 17 abaixo; local: os outros 23). Confere 30 reps x 17 modelos por dataset."""
import os
import pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
SERVIDOR = ["poker_hand", "fashion-mnist.csv", "Walking.csv", "fashion-mnist_train.csv",
            "dataset_1457_amazon-commerce-reviews.csv", "letter", "letter.csv", "Chessgame.csv",
            "fashion-mnist_test.csv", "!dataset_372_internet_usage.csv", "connect-4", "chess",
            "isolet", "Avila.csv", "shuttle", "hand_digits", "dry-bean"]
partes = []
for arq, servidor in [("results_multiclasse_lr.csv", True), ("results_multiclasse_lr_local.csv", False)]:
    for ch in pd.read_csv(os.path.join(HERE, arq), chunksize=5_000_000):
        partes.append(ch[ch.dataset.isin(SERVIDOR) == servidor])
d = pd.concat(partes).drop_duplicates(["dataset", "repetition", "modelo", "variante", "batch"])
chk = d.groupby("dataset").agg(reps=("repetition", "nunique"),
                               modelos=("modelo", lambda s: s.nunique()))
print(chk.to_string())
print(f"datasets: {len(chk)} | incompletos: {(chk.reps < 30).sum()}")
d.to_csv(os.path.join(HERE, "results_multiclasse_lr_final.csv"), index=False)
print("salvo results_multiclasse_lr_final.csv")
