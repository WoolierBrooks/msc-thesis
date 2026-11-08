#!/bin/bash
# Espera cada multiclasse LR (07/11) terminar e gera os boxplots de rank.
cd "$(dirname "$0")"
declare -A CSV=( ["exp_052.2 (metafeatures_pymfe_sem_sparsity)"]=results_metafeats_multiclasse_lr.csv
                 ["exp_053 (metafeatures2)"]=results_mf2_multiclasse_lr.csv )
pend=("${!CSV[@]}")
while [ ${#pend[@]} -gt 0 ]; do
  rest=()
  for d in "${pend[@]}"; do
    if grep -q "Concluído" "$d/run_multiclasse_lr.log" 2>/dev/null; then
      echo "[$(date '+%d/%m %H:%M')] ✔ $d — $(grep Concluído "$d/run_multiclasse_lr.log" | tail -1)"
      ( cd "$d" && nice -n 10 python -u gerar_boxplots.py --csv "${CSV[$d]}" --out boxplots_multiclasse_lr \
          --titulo "Multiclass, LR base classifier" > log_boxplots_multiclasse_lr.txt 2>&1 )
      echo "[$(date '+%d/%m %H:%M')]   📊 boxplots: $d/boxplots_multiclasse_lr (rc=$?)"
    else rest+=("$d"); fi
  done
  pend=("${rest[@]}"); [ ${#pend[@]} -gt 0 ] && sleep 120
done
echo "[$(date '+%d/%m %H:%M')] === multiclasse LR completo ==="
