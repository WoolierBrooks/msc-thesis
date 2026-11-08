#!/bin/bash
# inicia (ou retoma) os 4 experimentos do exp_050 em background, desacoplados do terminal
cd "$(dirname "$0")"
start() { setsid nohup python -u "$@" < /dev/null & }
start multiclasse.py --clf rf --workers 32 --mem-gb 60 > run_multiclasse_rf.log 2>&1
start multiclasse.py --clf lr --workers 16 --mem-gb 25 > run_multiclasse_lr.log 2>&1
start binario.py --clf rf --workers 12 > run_binario_rf.log 2>&1
start binario.py --clf lr --workers 8  > run_binario_lr.log 2>&1
sleep 1; pgrep -f "exp_050|multiclasse.py --clf|binario.py --clf" -a | grep -v pgrep | awk '$3 ~ /py$/' | head
