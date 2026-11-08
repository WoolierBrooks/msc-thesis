#!/bin/bash
# exp_052: binário (os dois classificadores). Multiclasse depois do pré-treino dos MoSS.
cd "$(dirname "$0")"
setsid nohup python -u ablacao_binario.py --clf rf --workers 8 > run_binario_rf.log 2>&1 < /dev/null &
setsid nohup python -u ablacao_binario.py --clf lr --workers 8 > run_binario_lr.log 2>&1 < /dev/null &
