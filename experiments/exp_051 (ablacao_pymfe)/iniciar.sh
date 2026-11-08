#!/bin/bash
# exp_051: binário (os dois classificadores). Multiclasse: ver ablacao_multiclasse.py
cd "$(dirname "$0")"
setsid nohup python -u ablacao_binario.py --clf rf --workers 6 > run_binario_rf.log 2>&1 < /dev/null &
setsid nohup python -u ablacao_binario.py --clf lr --workers 6 > run_binario_lr.log 2>&1 < /dev/null &
