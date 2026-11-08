#!/bin/bash
# Mantém a CPU cheia: se sobra núcleo, retoma os jobs RF pausados (nice 19);
# se não sobra, pausa de novo. Termina quando os 3 multiclasse LR acabarem.
FILL="734542 1021258"
estado=parado
idle() { read -r _ u n s i w q sq st _ < /proc/stat; t1=$((u+n+s+i+w+q+sq+st)); i1=$((i+w)); sleep 60
         read -r _ u n s i w q sq st _ < /proc/stat; t2=$((u+n+s+i+w+q+sq+st)); i2=$((i+w)); echo $(( 100*(i2-i1)/(t2-t1) )); }
while pgrep -f "multiclasse.py --clf lr" >/dev/null; do
  id=$(idle)
  if [ "$estado" = parado ] && [ "$id" -ge 8 ]; then
    for g in $FILL; do kill -CONT -$g 2>/dev/null; done; estado=rodando; echo "$(date +%H:%M) ocioso ${id}% -> RF retomados"
  elif [ "$estado" = rodando ] && [ "$id" -le 1 ] && [ $(awk '{print int($1)}' /proc/loadavg) -ge 44 ]; then
    for g in $FILL; do kill -STOP -$g 2>/dev/null; done; estado=parado; echo "$(date +%H:%M) carga alta -> RF pausados"
  fi
done
echo "$(date +%H:%M) os 3 multiclasse LR terminaram"
