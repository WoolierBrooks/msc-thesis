"""Encerra o multiclasse do SERVIDOR quando os 17 datasets dele estiverem completos
(30 reps cada). Os outros 23 rodam na máquina local (ver exp055_local.zip).
Lê o log do servidor a cada 2 min. uso: nohup python vigia_servidor.py <pgid> &"""
import os, re, signal, sys, time
PGID = int(sys.argv[1])
LOG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "run_multiclasse_lr.log")
SERVIDOR = ["poker_hand", "fashion-mnist.csv", "Walking.csv", "fashion-mnist_train.csv",
            "dataset_1457_amazon-commerce-reviews.csv", "letter", "letter.csv", "Chessgame.csv",
            "fashion-mnist_test.csv", "!dataset_372_internet_usage.csv", "connect-4", "chess",
            "isolet", "Avila.csv", "shuttle", "hand_digits", "dry-bean"]
alvo = {(d, r) for d in SERVIDOR for r in range(1, 31)}
while True:
    feitos = set()
    for l in open(LOG, encoding="utf-8", errors="ignore"):
        m = re.search(r"✅ \[\d+/\d+\] (\S+) rep (\d+) ", l)
        if m:
            feitos.add((m.group(1), int(m.group(2))))
    falta = alvo - feitos
    print(time.strftime("%d/%m %H:%M"), f"servidor: {len(alvo) - len(falta)}/{len(alvo)}", flush=True)
    if not falta:
        os.killpg(PGID, signal.SIGTERM)
        time.sleep(10)
        try:
            os.killpg(PGID, signal.SIGKILL)
        except ProcessLookupError:
            pass
        print("✔ parte do servidor completa; multiclasse do servidor encerrado", flush=True)
        break
    time.sleep(120)
