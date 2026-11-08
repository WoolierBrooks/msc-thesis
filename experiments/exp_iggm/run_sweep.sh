#!/bin/bash
set -eo pipefail

source /var/new_homes/julio/miniconda3/etc/profile.d/conda.sh
conda activate IgGM
set -u
export PYTHONUNBUFFERED=1
export IGGM_DIR=/var/new_homes/julio/IgGM

cd /var/new_homes/julio/mestrado/mestrado-dyssyn/experiments/exp_iggm

exec python iggm_sweep.py run \
  --out ./sweep \
  --fasta Tx3-6_HNb.fasta \
  --epitope 7 11 14 19 42 49 51 53 54 55 \
  --num-samples 50 \
  --steps 50 \
  --temperatures 0.8 1.0 1.2 \
  --timeout 7200 \
  --pausa-erro 60
