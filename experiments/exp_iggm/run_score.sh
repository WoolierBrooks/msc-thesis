#!/bin/bash
set -eo pipefail

source /var/new_homes/julio/miniconda3/etc/profile.d/conda.sh
conda activate IgGM
set -u
export PYTHONUNBUFFERED=1

cd /var/new_homes/julio/mestrado/mestrado-dyssyn/experiments/exp_iggm

# pontua o que chegou desde a última volta e regenera o ranking.
# o report roda sempre, mesmo sem nada novo a pontuar, para o ranking.csv
# refletir o estado atual a cada ciclo do serviço.
python iggm_sweep.py score --out ./sweep --so-unicos
python iggm_sweep.py report --out ./sweep --top 25
