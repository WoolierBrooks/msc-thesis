#!/bin/bash
# inicia (ou retoma) o exp_048 em background, desacoplado do terminal
cd "$(dirname "$0")"
setsid nohup python -u exp.py --workers 32 --mem-gb 100 "$@" > run.log 2>&1 < /dev/null &
echo $! > run.pid
echo "pid $(cat run.pid)"
