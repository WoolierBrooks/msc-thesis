#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
iggm_sweep.py — roda o IgGM em ciclo contínuo, deduplica e pontua os nanocorpos.

Por que não basta um `while true` em cima do design.py:

  1) design.py chama setup(True) -> seed_all_rng(seed=42). A seed é FIXA.
     Rodar o mesmo comando mil vezes devolve o MESMO conjunto de desenhos.
     Este script injeta uma seed diferente a cada iteração.

  2) design.py grava em {output}/{nome_do_fasta}_{i}.pdb e PULA arquivos que
     já existem. Repetindo com o mesmo --output, a partir da segunda rodada
     ele não produz nada. Aqui cada iteração ganha seu próprio diretório.

  3) O PDB do PnTx3-6 é um ensemble de RMN com 20 modelos, e o parser do IgGM
     não entende MODEL/ENDMDL. Use `prep` para separar os modelos e rode
     contra um conformer por vez — é mais seguro e vira um eixo de variação.

Uso:

    export IGGM_DIR=/caminho/para/IgGM

    # 1. preparar: separa os modelos do ensemble e escreve o worker
    python iggm_sweep.py prep --antigen PnTx3-6.pdb --out ./sweep

    # 2. rodar (pode ficar meses; Ctrl-C ou `touch ./sweep/STOP` encerra limpo)
    python iggm_sweep.py run --out ./sweep \
        --fasta Tx3-6_HNb.fasta \
        --epitope 7 11 14 19 42 49 51 53 54 55 \
        --num-samples 50 --steps 50 --relax

    # 3. pontuar (pode rodar em paralelo, em outra janela/nó)
    python iggm_sweep.py score --out ./sweep

    # 4. ver o ranking e a saturação
    python iggm_sweep.py report --out ./sweep --top 30
    python iggm_sweep.py status --out ./sweep
"""

import argparse
import hashlib
import json
import math
import os
import random
import signal
import shutil
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

AA3TO1 = {
    "ALA": "A", "ARG": "R", "ASN": "N", "ASP": "D", "CYS": "C", "GLN": "Q",
    "GLU": "E", "GLY": "G", "HIS": "H", "ILE": "I", "LEU": "L", "LYS": "K",
    "MET": "M", "PHE": "F", "PRO": "P", "SER": "S", "THR": "T", "TRP": "W",
    "TYR": "Y", "VAL": "V", "MSE": "M", "SEC": "U", "PYL": "O",
}

WORKER_SRC = '''#!/usr/bin/env python3
"""Worker: executa o design.py do IgGM com uma seed escolhida (o original fixa 42)."""
import argparse, os, sys

ap = argparse.ArgumentParser(add_help=False)
ap.add_argument("--seed", type=int, required=True)
known, rest = ap.parse_known_args()

iggm_dir = os.environ["IGGM_DIR"]
os.chdir(iggm_dir)
sys.path.insert(0, iggm_dir)

sys.argv = ["design.py"] + rest

import design
from IgGM.utils import setup, seed_all_rng

args = design.parse_args()
setup(True)              # o setup do IgGM semeia 42
seed_all_rng(known.seed) # sobrescrevemos aqui
design.predict(args)
'''

PARAR = False


def _sinal(signum, frame):
    global PARAR
    PARAR = True
    print(f"\n[{agora()}] sinal {signum} recebido — encerrando após a iteração atual.", flush=True)


def agora():
    return datetime.now(timezone.utc).astimezone().strftime("%Y-%m-%d %H:%M:%S")


def jsonl_append(path: Path, obj: dict):
    """Append atômico o suficiente: uma linha curta por write, com flush+fsync."""
    with open(path, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(obj, ensure_ascii=False) + "\n")
        fh.flush()
        os.fsync(fh.fileno())


def jsonl_read(path: Path):
    if not path.exists():
        return []
    out = []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            try:
                out.append(json.loads(line))
            except json.JSONDecodeError:
                continue  # linha truncada por crash: ignora
    return out


# --------------------------------------------------------------------------
# prep
# --------------------------------------------------------------------------

def split_models(pdb_path: Path, dest: Path):
    """Separa um ensemble de RMN em um PDB por modelo, preservando cabeçalhos."""
    dest.mkdir(parents=True, exist_ok=True)
    texto = pdb_path.read_text(errors="ignore").splitlines()

    cabecalho = [l for l in texto
                 if l.startswith(("SEQRES", "SSBOND", "HELIX", "SHEET", "CRYST1"))]

    modelos, atual, dentro, declarados = [], [], False, 0
    for l in texto:
        if l.startswith("MODEL"):
            dentro, atual = True, []
            declarados += 1
            continue
        if l.startswith("ENDMDL"):
            if atual:
                modelos.append(atual)
            dentro, atual = False, []
            continue
        if dentro and l.startswith(("ATOM", "TER")):
            atual.append(l)

    if not modelos:  # PDB de modelo único
        modelos = [[l for l in texto if l.startswith(("ATOM", "TER"))]]

    if declarados > len(modelos):
        print(f"  AVISO: o PDB declara {declarados} MODEL mas só {len(modelos)} "
              f"tem átomos — os demais estão vazios. Se quiser o ensemble "
              f"completo, baixe o original do RCSB.")

    saidas = []
    for i, m in enumerate(modelos, start=1):
        p = dest / f"{pdb_path.stem}_m{i:02d}.pdb"
        p.write_text("\n".join(cabecalho + m + ["END"]) + "\n")
        saidas.append(p)
    return saidas


def cmd_prep(args):
    out = Path(args.out).resolve()
    out.mkdir(parents=True, exist_ok=True)

    worker = out / "iggm_worker.py"
    worker.write_text(WORKER_SRC)
    worker.chmod(0o755)

    confs = split_models(Path(args.antigen).resolve(), out / "conformers")
    print(f"worker escrito em {worker}")
    print(f"{len(confs)} conformer(s) em {out / 'conformers'}")
    for c in confs[:3]:
        print(f"  {c.name}")
    if len(confs) > 3:
        print(f"  ... (+{len(confs) - 3})")
    print("\nConfira se IGGM_DIR está exportado e siga para `run`.")


# --------------------------------------------------------------------------
# run
# --------------------------------------------------------------------------

def chain_seq_from_pdb(pdb: Path, chain: str) -> str:
    """Sequência de uma cadeia a partir dos CA, na ordem dos resíduos."""
    seq, visto = [], set()
    for l in pdb.read_text(errors="ignore").splitlines():
        if not l.startswith("ATOM"):
            continue
        if l[21] != chain:
            continue
        if l[12:16].strip() != "CA":
            continue
        chave = (l[22:27])  # número + código de inserção
        if chave in visto:
            continue
        visto.add(chave)
        seq.append(AA3TO1.get(l[17:20].strip().upper(), "X"))
    return "".join(seq)


def extrair_cdrs(h_seq: str, blocos):
    """blocos = [(ini,fim), ...] 1-based inclusivo, vindos dos X do FASTA."""
    out = []
    for ini, fim in blocos:
        out.append(h_seq[ini - 1:fim] if len(h_seq) >= fim else "")
    return out


def blocos_de_X(fasta: Path, chain_id="H"):
    """Posições dos blocos de X na cadeia do nanocorpo."""
    seqs, cur = {}, None
    for l in fasta.read_text(errors="ignore").splitlines():
        l = l.strip()
        if not l:
            continue
        if l.startswith(">"):
            cur = l[1:].split()[0]
            seqs[cur] = ""
        elif cur:
            seqs[cur] += l
    h = seqs.get(chain_id, "")
    blocos, i = [], 0
    while i < len(h):
        if h[i] == "X":
            j = i
            while j < len(h) and h[j] == "X":
                j += 1
            blocos.append((i + 1, j))
            i = j
        else:
            i += 1
    return blocos, len(h)


def cmd_run(args):
    out = Path(args.out).resolve()
    runs_dir = out / "runs"
    runs_dir.mkdir(parents=True, exist_ok=True)
    designs_jsonl = out / "designs.jsonl"
    stop_file = out / "STOP"

    iggm_dir = os.environ.get("IGGM_DIR")
    if not iggm_dir or not Path(iggm_dir, "design.py").exists():
        sys.exit("IGGM_DIR não aponta para um diretório com design.py. Exporte-o antes.")

    worker = out / "iggm_worker.py"
    if not worker.exists():
        sys.exit(f"{worker} não existe — rode `prep` primeiro.")

    fasta = Path(args.fasta).resolve()
    blocos, h_len = blocos_de_X(fasta)
    print(f"[{agora()}] FASTA: {fasta.name} — cadeia H com {h_len} aa, "
          f"blocos de design: {blocos}")

    conformers = sorted((out / "conformers").glob("*.pdb"))
    if not conformers:
        sys.exit("Nenhum conformer em conformers/ — rode `prep`.")

    # retoma de onde parou
    anteriores = jsonl_read(designs_jsonl)
    vistos = {d["h_sha1"] for d in anteriores}
    iter_inicial = max([d["iter"] for d in anteriores], default=-1) + 1
    print(f"[{agora()}] retomando na iteração {iter_inicial}; "
          f"{len(anteriores)} desenhos, {len(vistos)} sequências únicas.")

    signal.signal(signal.SIGINT, _sinal)
    signal.signal(signal.SIGTERM, _sinal)

    t0 = time.time()
    it = iter_inicial
    novos_por_iter = []

    while not PARAR:
        if args.max_iters and (it - iter_inicial) >= args.max_iters:
            print(f"[{agora()}] limite de {args.max_iters} iterações atingido.")
            break
        if args.max_hours and (time.time() - t0) / 3600 >= args.max_hours:
            print(f"[{agora()}] limite de {args.max_hours} h atingido.")
            break
        if stop_file.exists():
            print(f"[{agora()}] arquivo STOP encontrado — encerrando.")
            break

        seed = random.SystemRandom().randrange(1, 2**31 - 1)
        temperatura = random.choice(args.temperatures)
        conf = conformers[it % len(conformers)]
        run_dir = runs_dir / f"it{it:06d}_seed{seed}"
        run_dir.mkdir(parents=True, exist_ok=True)

        cmd = [
            sys.executable, str(worker),
            "--seed", str(seed),
            "--fasta", str(fasta),
            "--antigen", str(conf),
            "--output", str(run_dir),
            "--num_samples", str(args.num_samples),
            "--steps", str(args.steps),
            "--temperature", str(temperatura),
        ]
        if args.epitope:
            cmd += ["--epitope"] + [str(e) for e in args.epitope]
        if args.relax:
            cmd += ["--relax"]

        print(f"[{agora()}] it={it} seed={seed} T={temperatura} conf={conf.name}", flush=True)
        inicio = time.time()
        log = run_dir / "iggm.log"
        try:
            with open(log, "w") as lf:
                proc = subprocess.run(
                    cmd, stdout=lf, stderr=subprocess.STDOUT,
                    timeout=args.timeout, env={**os.environ, "IGGM_DIR": iggm_dir},
                )
            rc = proc.returncode
        except subprocess.TimeoutExpired:
            rc = -9
            print(f"[{agora()}] it={it} estourou o timeout de {args.timeout}s", flush=True)
        except Exception as e:  # não derruba o loop por nada
            rc = -1
            print(f"[{agora()}] it={it} erro: {e}", flush=True)

        dur = time.time() - inicio
        # o scoring grava *_relaxado.pdb nestes mesmos diretórios; eles são
        # cópias dos designs, não designs novos, e não entram no inventário.
        pdbs = sorted(p for p in run_dir.glob("*.pdb")
                      if not p.name.endswith("_relaxado.pdb"))

        if rc != 0 and not pdbs:
            print(f"[{agora()}] it={it} falhou (rc={rc}); ver {log}", flush=True)
            if args.pausa_erro:
                time.sleep(args.pausa_erro)
            it += 1
            continue

        novos = 0
        for pdb in pdbs:
            h = chain_seq_from_pdb(pdb, args.chain_ab)
            if not h:
                continue
            sha = hashlib.sha1(h.encode()).hexdigest()
            duplicado = sha in vistos
            if duplicado and args.descartar_duplicados:
                pdb.unlink(missing_ok=True)
                continue
            if not duplicado:
                vistos.add(sha)
                novos += 1
            cdrs = extrair_cdrs(h, blocos)
            jsonl_append(designs_jsonl, {
                "ts": agora(),
                "iter": it,
                "seed": seed,
                "temperature": temperatura,
                "conformer": conf.name,
                "pdb": str(pdb.relative_to(out)),
                "h_seq": h,
                "h_sha1": sha,
                "cdrs": cdrs,
                "duplicado": duplicado,
                "segundos_iter": round(dur, 1),
            })

        novos_por_iter.append(novos)
        ultimos = novos_por_iter[-args.janela:]
        taxa = sum(ultimos) / max(1, len(ultimos) * args.num_samples)
        print(f"[{agora()}] it={it} -> {len(pdbs)} pdb, {novos} novos "
              f"({dur:.0f}s). Únicos: {len(vistos)}. "
              f"Novidade nas últimas {len(ultimos)} iters: {taxa:.1%}", flush=True)

        if args.parar_em_saturacao and len(ultimos) == args.janela and taxa < args.parar_em_saturacao:
            print(f"[{agora()}] saturou (novidade {taxa:.1%} < "
                  f"{args.parar_em_saturacao:.1%}) — encerrando.")
            break

        it += 1

    print(f"[{agora()}] fim. {len(vistos)} sequências únicas no total.")


# --------------------------------------------------------------------------
# score
# --------------------------------------------------------------------------

def init_pyrosetta():
    import pyrosetta
    pyrosetta.init("-mute all -ignore_unrecognized_res -ignore_zero_occupancy false")
    return pyrosetta


def relaxar_complexo(pyrosetta, pdb_path: str, destino: str) -> str:
    """FastRelax antes de pontuar. Devolve o caminho do PDB relaxado.

    A pose crua do IgGM costuma sair com cadeias laterais interpenetradas: o
    InterfaceAnalyzer então devolve dG de +500 a +2700 kcal/mol, que é o termo
    repulsivo saturado, não afinidade. Um ciclo de relax (~10 s) desfaz o clash
    e revela o dG real — nos testes +2750 virou -25, e justamente a pose de
    maior interface (dSASA 1152) era a que parecia pior sem relax. Sem esta
    etapa o ranking fica invertido.

    É também o que o protocolo do NanoBinder faz antes de extrair as features,
    então o PDB relaxado é o que deve ser submetido ao servidor deles.
    """
    from pyrosetta.rosetta.protocols.relax import FastRelax
    pose = pyrosetta.pose_from_pdb(pdb_path)
    FastRelax(pyrosetta.create_score_function("ref2015"), 1).apply(pose)
    pose.dump_pdb(destino)
    return destino


def score_interface(pyrosetta, pdb_path: str, interface: str) -> dict:
    """InterfaceAnalyzer: dG de ligação, área enterrada, complementaridade."""
    from pyrosetta.rosetta.protocols.analysis import InterfaceAnalyzerMover
    pose = pyrosetta.pose_from_pdb(pdb_path)
    iam = InterfaceAnalyzerMover(interface)
    iam.set_pack_separated(True)
    iam.set_compute_packstat(True)
    iam.apply(pose)
    d = iam.get_all_data()
    dG = float(iam.get_interface_dG())
    dsasa = float(iam.get_interface_delta_sasa())
    r = {
        "dG": round(dG, 3),
        "dSASA": round(dsasa, 1),
        "dG_por_1000A2": round(1000.0 * dG / dsasa, 3) if dsasa else None,
    }
    for campo, nome in (("sc_value", "sc"), ("packstat", "packstat"),
                        ("delta_unsat_hbonds", "unsat_hbonds")):
        try:
            r[nome] = round(float(getattr(d, campo)), 3)
        except Exception:
            r[nome] = None
    return r


def score_prodigy(pdb_path: str, cadeias) -> dict:
    """PRODIGY local (pacote prodigy-prot), se estiver instalado."""
    from prodigy_prot.predict_IC import Prodigy
    from prodigy_prot.modules.parsers import parse_structure
    est, _, _ = parse_structure(pdb_path)
    pr = Prodigy(est, cadeias, 25.0)
    pr.predict(distance_cutoff=5.5, acc_threshold=0.05)
    return {"prodigy_dG": round(float(pr.ba_val), 3),
            "prodigy_Kd": float(pr.kd_val)}


def cmd_score(args):
    out = Path(args.out).resolve()
    designs = jsonl_read(out / "designs.jsonl")
    scores_path = out / "scores.jsonl"
    # com o relax ligado, um registro antigo sem `relaxado` não vale: foi
    # pontuado sobre a pose crua e o dG dele não é comparável. Repontua.
    ja = {s["pdb"] for s in jsonl_read(scores_path)
          if args.sem_relax or s.get("relaxado")}

    pendentes = [d for d in designs if d["pdb"] not in ja
                 and not (args.so_unicos and d.get("duplicado"))]
    print(f"{len(pendentes)} desenhos a pontuar (de {len(designs)}).")
    if not pendentes:
        return

    pyr = None
    if not args.sem_rosetta:
        try:
            pyr = init_pyrosetta()
        except Exception as e:
            print(f"pyrosetta indisponível ({e}) — seguindo sem Rosetta.")

    usar_prodigy = not args.sem_prodigy
    if usar_prodigy:
        try:
            import prodigy_prot  # noqa: F401
        except Exception:
            print("prodigy-prot não instalado — seguindo sem PRODIGY "
                  "(pip install prodigy-prot).")
            usar_prodigy = False

    signal.signal(signal.SIGINT, _sinal)
    signal.signal(signal.SIGTERM, _sinal)

    interface = f"{args.chain_ab}_{args.chain_ag}"
    for n, d in enumerate(pendentes, 1):
        if PARAR:
            break
        caminho = str(out / d["pdb"])
        if not os.path.exists(caminho):
            continue
        reg = {"pdb": d["pdb"], "h_sha1": d["h_sha1"], "ts": agora()}

        # relaxa uma vez e pontua Rosetta e PRODIGY sobre a MESMA pose
        alvo = caminho
        if pyr is not None and not args.sem_relax:
            rel = caminho[:-4] + "_relaxado.pdb"
            try:
                if not os.path.exists(rel):
                    relaxar_complexo(pyr, caminho, rel)
                alvo = rel
                reg["pdb_relaxado"] = os.path.relpath(rel, out)
                reg["relaxado"] = True
            except Exception as e:
                reg["erro_relax"] = str(e)[:200]

        if pyr is not None:
            try:
                reg.update(score_interface(pyr, alvo, interface))
            except Exception as e:
                reg["erro_rosetta"] = str(e)[:200]
        if usar_prodigy:
            try:
                reg.update(score_prodigy(alvo, [args.chain_ab, args.chain_ag]))
            except Exception as e:
                reg["erro_prodigy"] = str(e)[:200]
        jsonl_append(scores_path, reg)
        if n % 10 == 0 or n == len(pendentes):
            print(f"[{agora()}] {n}/{len(pendentes)}", flush=True)


# --------------------------------------------------------------------------
# report / status
# --------------------------------------------------------------------------

def plausivel(l) -> bool:
    """Filtro de sanidade antes de levar o candidato ao NanoBinder.

    dG positivo não é ligação fraca, é clash estérico: a pose crua do IgGM às
    vezes enterra cadeias laterais uma na outra e o Rosetta devolve +500 ou
    +2000 kcal/mol. dSASA pequeno indica que mal há interface para avaliar.
    """
    dG = l.get("dG")
    dsasa = l.get("dSASA")
    return dG is not None and dG < 0 and (dsasa or 0) >= 300


def cmd_report(args):
    out = Path(args.out).resolve()
    designs = {d["pdb"]: d for d in jsonl_read(out / "designs.jsonl")}
    scores = jsonl_read(out / "scores.jsonl")
    if not scores:
        print("Nada pontuado ainda — rode `score`.")
        return
    # o mesmo pdb pode aparecer duas vezes (repontuado após o relax);
    # o registro mais recente é o que vale.
    scores = list({s["pdb"]: s for s in scores}.values())

    linhas = []
    for s in scores:
        d = designs.get(s["pdb"])
        if not d or s.get("dG") is None:
            continue
        linhas.append({**d, **s})

    chave = args.ordenar
    linhas = [l for l in linhas if l.get(chave) is not None]
    linhas.sort(key=lambda l: l[chave])  # mais negativo primeiro

    # um representante por sequência única
    melhor_por_seq, ordenadas = {}, []
    for l in linhas:
        if l["h_sha1"] in melhor_por_seq:
            continue
        melhor_por_seq[l["h_sha1"]] = l
        ordenadas.append(l)

    csv_path = out / "ranking.csv"
    campos = ["rank", "plausivel", "dG", "dG_por_1000A2", "dSASA", "sc", "packstat",
              "unsat_hbonds", "prodigy_dG", "prodigy_Kd", "pKd",
              "conformer", "temperature", "seed", "pdb", "pdb_relaxado",
              "cdr1", "cdr2", "cdr3", "h_seq"]
    import csv as _csv
    # escreve em temporário e renomeia: o CSV é lido enquanto o serviço roda,
    # e os.replace é atômico, então nunca se lê um arquivo pela metade.
    tmp_path = csv_path.with_suffix(".csv.tmp")
    with open(tmp_path, "w", newline="", encoding="utf-8") as fh:
        w = _csv.DictWriter(fh, fieldnames=campos, extrasaction="ignore")
        w.writeheader()
        for i, l in enumerate(ordenadas, 1):
            cdrs = l.get("cdrs", [])
            kd = l.get("prodigy_Kd")
            w.writerow({**l, "rank": i,
                        "plausivel": int(plausivel(l)),
                        "pKd": round(-math.log10(kd), 3) if kd else "",
                        "cdr1": cdrs[0] if len(cdrs) > 0 else "",
                        "cdr2": cdrs[1] if len(cdrs) > 1 else "",
                        "cdr3": cdrs[2] if len(cdrs) > 2 else ""})
    os.replace(tmp_path, csv_path)

    bons = [l for l in ordenadas if plausivel(l)]
    print(f"{len(ordenadas)} sequências únicas pontuadas, "
          f"{len(bons)} plausíveis ({len(ordenadas) - len(bons)} descartadas "
          f"por clash ou interface pequena). CSV: {csv_path}\n")
    print("melhores candidatos para levar ao NanoBinder:")
    print(f"{'#':>4} {'dG':>9} {'/1000Å²':>9} {'dSASA':>8} {'sc':>6} {'pKd':>6}  CDR3")
    for i, l in enumerate(bons[:args.top], 1):
        cdr3 = (l.get("cdrs") or ["", "", ""])[-1]
        kd = l.get("prodigy_Kd")
        pkd = f"{-math.log10(kd):.2f}" if kd else "-"
        print(f"{i:>4} {l['dG']:>9.2f} {str(l.get('dG_por_1000A2')):>9} "
              f"{l['dSASA']:>8.0f} {str(l.get('sc')):>6} {pkd:>6}  {cdr3}")
    if not bons:
        print("  (nenhum ainda — todos os pontuados têm clash)")


def cmd_status(args):
    out = Path(args.out).resolve()
    designs = jsonl_read(out / "designs.jsonl")
    scores = jsonl_read(out / "scores.jsonl")
    if not designs:
        sys.exit("Nenhum desenho ainda.")

    unicos = {d["h_sha1"] for d in designs}
    iters = sorted({d["iter"] for d in designs})
    tempos = [d.get("segundos_iter", 0) for d in designs if d.get("segundos_iter")]

    print(f"iterações concluídas : {len(iters)}")
    print(f"desenhos gerados     : {len(designs)}")
    print(f"sequências únicas    : {len(unicos)} ({len(unicos)/len(designs):.1%})")
    print(f"pontuados            : {len(scores)}")
    if tempos:
        print(f"tempo médio/iteração : {sum(tempos)/len(tempos)/60:.1f} min")

    # curva de saturação: novidade por bloco de iterações
    print("\nnovidade por bloco de iterações:")
    vistos, bloco, novos_bloco, tam = set(), 0, 0, max(1, len(iters) // 10)
    for it in iters:
        for d in [x for x in designs if x["iter"] == it]:
            if d["h_sha1"] not in vistos:
                vistos.add(d["h_sha1"])
                novos_bloco += 1
        bloco += 1
        if bloco == tam:
            print(f"  iters {it - tam + 1:>5}–{it:<5}: {novos_bloco:>5} novas")
            bloco, novos_bloco = 0, 0
    if bloco:
        print(f"  (bloco parcial)        : {novos_bloco:>5} novas")


# --------------------------------------------------------------------------

def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("prep", help="separa o ensemble e escreve o worker")
    p.add_argument("--antigen", required=True)
    p.add_argument("--out", default="./sweep")
    p.set_defaults(func=cmd_prep)

    p = sub.add_parser("run", help="loop de geração")
    p.add_argument("--out", default="./sweep")
    p.add_argument("--fasta", required=True)
    p.add_argument("--epitope", nargs="+", type=int)
    p.add_argument("--num-samples", type=int, default=50)
    p.add_argument("--steps", type=int, default=50)
    p.add_argument("--relax", action="store_true")
    p.add_argument("--temperatures", nargs="+", type=float, default=[1.0],
                   help="sorteia uma por iteração; ex: 0.8 1.0 1.2")
    p.add_argument("--chain-ab", default="H")
    p.add_argument("--timeout", type=int, default=24 * 3600,
                   help="segundos por iteração antes de matar o processo")
    p.add_argument("--max-iters", type=int, default=0, help="0 = sem limite")
    p.add_argument("--max-hours", type=float, default=0, help="0 = sem limite")
    p.add_argument("--janela", type=int, default=20,
                   help="iterações usadas na taxa de novidade")
    p.add_argument("--parar-em-saturacao", type=float, default=0.0,
                   help="ex: 0.02 encerra quando <2%% dos desenhos forem novos")
    p.add_argument("--descartar-duplicados", action="store_true",
                   help="apaga o PDB quando a sequência já apareceu")
    p.add_argument("--pausa-erro", type=int, default=60)
    p.set_defaults(func=cmd_run)

    p = sub.add_parser("score", help="pontua os desenhos pendentes")
    p.add_argument("--out", default="./sweep")
    p.add_argument("--chain-ab", default="H")
    p.add_argument("--chain-ag", default="A")
    p.add_argument("--sem-rosetta", action="store_true")
    p.add_argument("--sem-relax", action="store_true",
                   help="não relaxa antes de pontuar (dG vira lixo em pose "
                        "com clash; só use para depurar)")
    p.add_argument("--sem-prodigy", action="store_true")
    p.add_argument("--so-unicos", action="store_true", default=True)
    p.set_defaults(func=cmd_score)

    p = sub.add_parser("report", help="ranking dos candidatos")
    p.add_argument("--out", default="./sweep")
    p.add_argument("--top", type=int, default=25)
    p.add_argument("--ordenar", default="dG",
                   choices=["dG", "dG_por_1000A2", "prodigy_dG"])
    p.set_defaults(func=cmd_report)

    p = sub.add_parser("status", help="progresso e curva de saturação")
    p.add_argument("--out", default="./sweep")
    p.set_defaults(func=cmd_status)

    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
