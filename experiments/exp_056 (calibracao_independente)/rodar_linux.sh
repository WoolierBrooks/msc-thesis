#!/bin/bash
# Refaz no servidor Linux o que tinha vindo de máquinas Windows (pedido do aluno, 10/11/2026):
#  - MRQ multiclasse: retoma results_mrq_multiclasse.csv (faltam as tarefas feitas na máquina local);
#  - referências multiclasse: as 832 tarefas que não rodaram no servidor (pula ref_servidor_feitos.csv).
cd "$(dirname "$0")"
setsid nohup python -u multiclasse_mrq.py --workers 8 --mem-gb 20 \
    --output results_mrq_multiclasse.csv >> run_mrq_multiclasse.log 2>&1 < /dev/null &
setsid nohup python -u multiclasse_mrq.py --modo referencias --workers 28 --mem-gb 60 \
    --pular ref_servidor_feitos.csv --output results_ref_multiclasse_linux.csv \
    >> run_ref_multiclasse_linux.log 2>&1 < /dev/null &
