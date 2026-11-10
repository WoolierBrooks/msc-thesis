"""Substitui o vigia_servidor.py a partir do local2. Encerra o multiclasse do SERVIDOR
quando servidor + local2 cobrirem as 30 reps dos 17 datasets do servidor.
O local2 roda esses datasets do mais barato para o mais caro; o servidor, do mais caro
para o mais barato. Basta subir run_multiclasse_lr_local2.log (UTF-16 do PowerShell
ou UTF-8) para esta pasta de tempos em tempos.
Lê os logs a cada 2 min. uso: setsid nohup python -u vigia_encontro.py <pgid> >> vigia_servidor.log 2>&1 &"""
import os, re, signal, sys, time
PGID = int(sys.argv[1])
HERE = os.path.dirname(os.path.abspath(__file__))
LOG_SERV = os.path.join(HERE, "run_multiclasse_lr.log")
LOG_LOCAL = os.path.join(HERE, "run_multiclasse_lr_local2.log")
SERVIDOR = ["poker_hand", "fashion-mnist.csv", "Walking.csv", "fashion-mnist_train.csv",
            "dataset_1457_amazon-commerce-reviews.csv", "letter", "letter.csv", "Chessgame.csv",
            "fashion-mnist_test.csv", "!dataset_372_internet_usage.csv", "connect-4", "chess",
            "isolet", "Avila.csv", "shuttle", "hand_digits", "dry-bean"]
alvo = {(d, r) for d in SERVIDOR for r in range(1, 31)}
# sem o emoji: o Tee-Object do PowerShell estraga o "✅"; "(C=" só aparece em tarefa concluída
PAT = re.compile(r"\[\d+/\d+\] (\S+) rep (\d+) \(C=")


def ler(path):
    if not os.path.exists(path):
        return ""
    b = open(path, "rb").read()
    if b[:2] in (b"\xff\xfe", b"\xfe\xff") or b[1:200:2].count(0) > 50:
        return b.decode("utf-16", errors="ignore")
    return b.decode("utf-8", errors="ignore")


def feitos(path):
    return {(m.group(1), int(m.group(2))) for m in PAT.finditer(ler(path))} & alvo


while True:
    s, l = feitos(LOG_SERV), feitos(LOG_LOCAL)
    falta = alvo - s - l
    print(time.strftime("%d/%m %H:%M"),
          f"servidor: {len(s)} | local2: {len(l)} | juntos: {len(alvo) - len(falta)}/{len(alvo)}"
          + (f" | sobreposição: {len(s & l)}" if s & l else ""), flush=True)
    if not falta:
        os.killpg(PGID, signal.SIGTERM)
        time.sleep(10)
        try:
            os.killpg(PGID, signal.SIGKILL)
        except ProcessLookupError:
            pass
        print("✔ encontro: servidor + local2 completos; multiclasse do servidor encerrado. "
              "Pare o local2 (Ctrl+C), suba results_multiclasse_lr_local2.csv e rode juntar_final.py",
              flush=True)
        break
    time.sleep(120)
