#!/bin/bash
# exp_058: espera a rodada principal terminar, refaz o que tiver falhado (resume) e roda o
# complemento do KDEyML. Lançado em 02/12/2026 com:
#   setsid nohup bash continuar.sh <PID do python rodar.py> > continuar.log 2>&1 < /dev/null &
cd "$(dirname "$0")" || exit 1
PID_PRINCIPAL="$1"
while kill -0 "$PID_PRINCIPAL" 2>/dev/null; do sleep 60; done
echo "$(date): rodada principal terminou; resume da principal"
python rodar.py --workers 16 --mem-gb 70 >> run.log 2>&1
echo "$(date): complemento do KDEyML"
python complementar_kdey.py --workers 16 --mem-gb 70 > complemento.log 2>&1
echo "$(date): fim"
