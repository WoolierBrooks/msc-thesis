#!/bin/bash
# Roda o exp_062 inteiro e atualiza o relatório e a figura a cada 30 min e no fim.
# Uso: setsid nohup bash acompanhar.sh > /dev/null 2>&1 &     (WORKERS=32 por padrão)
cd "$(dirname "$0")" || exit 1
echo "início: $(date)" >> run.log
python testes_unitarios.py > testes.log 2>&1 || { echo "testes unitários falharam (ver testes.log)" >> run.log; exit 1; }
python rodar.py --workers "${WORKERS:-32}" >> run.log 2>&1 &
PID=$!
n=0
while kill -0 "$PID" 2>/dev/null; do
  sleep 60
  n=$((n + 1))
  if [ $((n % 30)) -eq 0 ]; then
    { python analisar.py && python gerar_figura.py; } >> analise.log 2>&1
  fi
done
{ python analisar.py && python gerar_figura.py; } >> analise.log 2>&1
echo "fim: $(date)" >> run.log
