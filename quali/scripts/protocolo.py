"""Macros com o protocolo do exp_055 e as características das bases.

Os valores são lidos do próprio código do exp_055 (constantes) e dos dados,
para que o texto não tenha números digitados à mão.

Saída: quali/tabelas/protocolo.tex
"""
import json
import os
import re

import config as C


def constante(src, nome):
    m = re.search(rf"^{nome}\s*=\s*([0-9_.]+)", src, re.M)
    if not m:
        raise ValueError(f"constante {nome} não encontrada")
    return m.group(1).replace("_", "")


def busca(src, padrao):
    m = re.search(padrao, src, re.S)
    if not m:
        raise ValueError(f"padrão não encontrado: {padrao}")
    return m.group(1)


def bases_binarias(src):
    import numpy as np
    import quapy as qp
    nomes = re.findall(r'"([^"]+)"', busca(src, r"UCI_BINARY_DATASETS = \[(.*?)\]"))
    n, f = [], []
    for ds in nomes:
        d = qp.datasets.fetch_UCIBinaryDataset(ds, verbose=False)
        tr, te = d.train_test
        n.append(len(tr) + len(te))
        f.append(np.asarray(tr.instances).shape[1])
    return len(nomes), min(n), max(n), min(f), max(f)


def bases_multiclasse():
    log = os.path.join(C.EXP, "run_multiclasse_lr.log")
    linhas = re.findall(r"📐 (.+?): (\d+) amostras, (\d+) atributos, (\d+) classes", open(log).read())
    vistos = {}
    for nome, n, f, c in linhas:
        vistos[nome] = (int(n), int(f), int(c))
    v = list(vistos.values())
    locais = [n for n in vistos if n.endswith(".csv")]
    openml = [n for n in locais if re.match(r"!?dataset_\d+_", n)]
    return (len(v), min(x[0] for x in v), max(x[0] for x in v), min(x[1] for x in v),
            max(x[1] for x in v), min(x[2] for x in v), max(x[2] for x in v), len(locais), len(openml))


def descrever_maquina():
    """Processador, núcleos e memória do servidor, lidos do próprio sistema (item 26 do orientador)."""
    import subprocess
    lscpu = subprocess.run(["lscpu"], capture_output=True, text=True).stdout
    campo = lambda nome: re.search(rf"^{nome}:\s*(.+)$", lscpu, re.M).group(1).strip()
    modelo = campo("Model name").replace("(R)", "").replace("(TM)", "").replace("  ", " ")
    nucleos = int(campo("Core\\(s\\) per socket")) * int(campo("Socket\\(s\\)"))
    threads = int(campo("CPU\\(s\\)"))
    mem_kb = int(re.search(r"MemTotal:\s*(\d+)", open("/proc/meminfo").read()).group(1))
    return (f"processador {modelo} ({nucleos} núcleos e {threads} \\textit{{threads}}) e "
            f"{round(mem_kb / 1024 ** 2)} GiB de memória RAM")


def milhar(x):
    s = f"{int(x):,}".replace(",", ".")
    return s


def main():
    b = open(os.path.join(C.EXP, "binario.py")).read()
    m = open(os.path.join(C.EXP, "multiclasse.py")).read()
    mac = {
        "Semente": constante(b, "SEED"),
        "NRep": constante(b, "N_REPETITIONS"),
        "TamLote": constante(b, "BATCH_SIZE"),
        "NArvores": constante(b, "N_TREES"),
        "NEstGBR": busca(b, r"GradientBoostingRegressor\(n_estimators=(\d+)"),
        "MinFolha": busca(b, r"min_samples_leaf=(\d+)"),
        "MaxIterLR": busca(b, r"LogisticRegression\(max_iter=(\d+)"),
        "PropTeste": busca(b, r"test_size=([0-9.]+)").replace("0.", "").ljust(2, "0"),
        "NLotesCalMc": constante(m, "N_PREV_CALIB"),
        "NLotesTesteMc": constante(m, "N_PREV_TEST"),
        "LarguraKDE": busca(m, r"KDEyML\(learner=lr\(\), bandwidth=([0-9.]+)").replace(".", ","),
        "VizinhosPWK": busca(m, r"PWK\(n_neighbors=(\d+)"),
        "MaxTreino": milhar(constante(m, "MAX_TRAIN_SAMPLES")),
    }
    # grade APP binária: n_prevalences pontos x round(N/n_prevalences) lotes
    n_prev = int(busca(b, r"n_prevalences=(\d+)"))
    n_cal = int(constante(b, "N_CALIB_BATCHES"))
    mac["NPrevAPP"] = str(n_prev)
    mac["PassoAPP"] = f"{1 / (n_prev - 1):.2f}".replace(".", ",")
    mac["NLotesBin"] = str(n_prev * round(n_cal / n_prev))
    mac["RepPorPontoBin"] = str(round(n_cal / n_prev))
    mac["KFolds"] = busca(m, r"cross_val_predict\(make_clf\(rep_seed\), Xtr, ytr, cv=(\d+)")
    teste = float(busca(b, r"test_size=([0-9.]+)"))
    mac["PropTreino"] = str(round(100 * (1 - teste)))
    mac["McBasesQuapy"] = str(len(re.findall(r"'([^']+)'", busca(m, r"QUAPY_MULTICLASS_DATASETS = \[(.*?)\]"))))
    mf = open(os.path.join(C.EXP, "metafeats.py")).read()
    mac["EMIter"] = constante(mf, "EMQ_ITERS")
    deltas = [float(x) for x in busca(mf, r"SENS_DELTAS = \(([^)]*)\)").split(",")]
    pos = sorted({abs(d) for d in deltas})
    mac["SensDeltas"] = " e ".join(f"$\\pm{round(100 * d)}\\%$" for d in pos)
    mac["Nucleos"] = str(os.cpu_count())
    nb, nmin, nmax, fmin, fmax = bases_binarias(b)
    mac.update({"BinBases": str(nb), "BinNMin": milhar(nmin), "BinNMax": milhar(nmax),
                "BinFMin": str(fmin), "BinFMax": str(fmax)})
    nm, nmin, nmax, fmin, fmax, cmin, cmax, nloc, nopenml = bases_multiclasse()
    mac.update({"McBases": str(nm), "McNMin": milhar(nmin), "McNMax": milhar(nmax),
                "McFMin": str(fmin), "McFMax": milhar(fmax), "McCMin": str(cmin), "McCMax": str(cmax),
                "McBasesLocais": str(nloc), "McBasesOpenML": str(nopenml)})
    # procedência: só afirma "tudo no Linux" se a junção do experimento confirmar
    proc = os.path.join(C.EXP056, "procedencia.json")
    todos_linux = os.path.exists(proc) and json.load(open(proc)).get("todos_linux", False)
    maquina = descrever_maquina()
    mac["Procedencia"] = (
        f"Todos foram executados em um servidor Linux com {maquina}." if todos_linux else
        f"O cenário binário foi executado em um servidor Linux com {maquina}; parte das tarefas do "
        f"multiclasse rodou em outra máquina, com o mesmo código e as mesmas sementes.")
    os.makedirs(C.TABELAS, exist_ok=True)
    with open(os.path.join(C.TABELAS, "protocolo.tex"), "w") as f:
        f.write("% gerado por scripts/protocolo.py — não editar à mão\n")
        for k, v in mac.items():
            f.write(f"\\newcommand{{\\{k}}}{{{v}}}\n")
    print(mac)


if __name__ == "__main__":
    main()
