#!/usr/bin/env python3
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
