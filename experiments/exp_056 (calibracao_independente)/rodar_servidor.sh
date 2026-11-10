#!/bin/bash
# exp_056 no servidor: binário e multiclasse em paralelo, potência máxima (resume automático).
# O multiclasse vai do dataset MAIS CARO para o mais barato; a máquina local (exp056_local.zip)
# vai do mais barato para o mais caro, com as reps de trás pra frente. Junção: juntar_056.py.
cd "$(dirname "$0")"
setsid nohup python -u mrq.py --cenario binario --reps 30 --workers 16 \
    --output results_mrq_binario.csv >> run_mrq_binario.log 2>&1 < /dev/null &
setsid nohup python -u multiclasse_mrq.py --workers 32 --mem-gb 70 \
    --output results_mrq_multiclasse.csv >> run_mrq_multiclasse.log 2>&1 < /dev/null &
