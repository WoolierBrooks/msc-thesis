#!/bin/bash
# rodada completa do exp_056: binário e depois multiclasse (resume automático)
cd "$(dirname "$0")"
python -u mrq.py --cenario binario --reps 30 --workers 24 --output results_mrq_binario.csv
python -u mrq.py --cenario multiclasse --reps 30 --workers 14 --output results_mrq_multiclasse.csv
