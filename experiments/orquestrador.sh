#!/bin/bash
# Fila dos experimentos da qualificação.
# Prioridade total para o exp_053; depois exp_052, exp_050, exp_051.
#
#   exp_053 (metafeatures2) — 12 variantes, prazo: amanhã ao meio-dia
#     1. binário LR         (32 workers)
#     2. binário RF         (32 workers)
#     3. multiclasse RF     (32 workers, 10 repetições — cabe no prazo)
#   exp_052 (metafeatures)
#     4. multiclasse RF     (resume: 2/1200)
#     5. multiclasse LR
#   exp_050 (quali)
#     6. binário RF         (pausado com SIGSTOP, pgid 3878150: retoma; 240/900)
#     7. multiclasse RF     (resume: 38/1200)
#     8. multiclasse LR     (resume: 10/1200)
#   exp_051 (ablacao_pymfe)
#     9. multiclasse RF
#    10. multiclasse LR     (resume: 4/1200)
#
# Concluídos (fora da fila): exp_050 binário LR; exp_051 binário RF e LR;
# exp_052 binário RF e LR.
#
# Cada etapa roda sozinha com os 32 núcleos, tudo tem resume por
# (dataset, repetição), e os boxplots de rank saem ao fim de cada etapa.

cd "$(dirname "$0")" || exit 1

E50="exp_050 (quali)"
E51="exp_051 (ablacao_pymfe)"
E52="exp_052 (metafeatures)"
E53="exp_053 (metafeatures2)"
PGID_50_BIN_RF=3878150

log() { echo "[$(date '+%d/%m %H:%M')] $*"; }

espera() {
  local f="$1"
  while ! grep -q "Concluído" "$f" 2>/dev/null; do sleep 120; done
  log "   ✔ $f"
}

roda() {   # dir script clf workers extra logfile
  local dir="$1" script="$2" clf="$3" workers="$4" extra="$5" logf="$6"
  if pgrep -f "$script --clf $clf" > /dev/null 2>&1; then
    log "⏳ $script --clf $clf já está rodando; apenas aguardo"
  else
    log "▶️  $dir / $script --clf $clf --workers $workers $extra"
    ( cd "$dir" && setsid nohup python -u "$script" --clf "$clf" --workers "$workers" $extra \
        >> "$logf" 2>&1 < /dev/null & )
    sleep 20
  fi
  espera "$dir/$logf"
}

boxplots() {   # dir csv out titulo
  local dir="$1" csv="$2" out="$3" titulo="$4"
  if [ -f "$dir/$csv" ]; then
    log "   📊 boxplots: $dir/$out"
    ( cd "$dir" && nice -n 15 python -u gerar_boxplots.py --csv "$csv" --out "$out" \
        --titulo "$titulo" > "log_$out.txt" 2>&1 )
  fi
}

log "=== fila iniciada — exp_053 primeiro, depois 052, 050, 051 ==="

# ---------------------------------------------------------------- exp_053
log "1/10 exp_053 binário LR"
roda "$E53" ablacao_binario.py lr 32 "--reps 15" run_binario_lr.log
boxplots "$E53" results_mf2_binario_lr.csv boxplots_binario_lr "Binary, LR base classifier"

log "2/10 exp_053 binário RF"
roda "$E53" ablacao_binario.py rf 32 "--reps 15" run_binario_rf.log
boxplots "$E53" results_mf2_binario_rf.csv boxplots_binario_rf "Binary, RF base classifier"

log "3/10 exp_053 multiclasse RF (10 repetições)"
roda "$E53" ablacao_multiclasse.py rf 32 "--mem-gb 90 --reps 10" run_multiclasse_rf.log
boxplots "$E53" results_mf2_multiclasse_rf.csv boxplots_multiclasse_rf "Multiclass, RF base classifier"

log "=== exp_053 completo ==="

# ---------------------------------------------------------------- exp_052
log "4/10 exp_052 multiclasse RF"
roda "$E52" ablacao_multiclasse.py rf 32 "--mem-gb 90" run_multiclasse_rf.log
boxplots "$E52" results_metafeats_multiclasse_rf.csv boxplots_multiclasse_rf "Multiclass, RF base classifier"

log "5/10 exp_052 multiclasse LR"
roda "$E52" ablacao_multiclasse.py lr 32 "--mem-gb 90" run_multiclasse_lr.log
boxplots "$E52" results_metafeats_multiclasse_lr.csv boxplots_multiclasse_lr "Multiclass, LR base classifier"

# ---------------------------------------------------------------- exp_050
log "6/10 exp_050 binário RF"
if kill -0 "-$PGID_50_BIN_RF" 2>/dev/null; then
  log "▶️  retomando exp_050 binário RF (pgid $PGID_50_BIN_RF)"
  kill -CONT "-$PGID_50_BIN_RF"
  espera "$E50/run_binario_rf.log"
else
  roda "$E50" binario.py rf 32 "" run_binario_rf.log
fi
boxplots "$E50" results_binario_rf.csv boxplots_binario_rf "Binary, RF base classifier"

log "7/10 exp_050 multiclasse RF"
roda "$E50" multiclasse.py rf 32 "--mem-gb 90" run_multiclasse_rf.log
boxplots "$E50" results_multiclasse_rf.csv boxplots_multiclasse_rf "Multiclass, RF base classifier"

log "8/10 exp_050 multiclasse LR"
roda "$E50" multiclasse.py lr 32 "--mem-gb 90" run_multiclasse_lr.log
boxplots "$E50" results_multiclasse_lr.csv boxplots_multiclasse_lr "Multiclass, LR base classifier"

# ---------------------------------------------------------------- exp_051
log "9/10 exp_051 multiclasse RF"
roda "$E51" ablacao_multiclasse.py rf 32 "--mem-gb 90" run_multiclasse_rf.log
boxplots "$E51" results_ablacao_multiclasse_rf.csv boxplots_multiclasse_rf "Multiclass, RF base classifier"

log "10/10 exp_051 multiclasse LR"
roda "$E51" ablacao_multiclasse.py lr 32 "--mem-gb 90" run_multiclasse_lr.log
boxplots "$E51" results_ablacao_multiclasse_lr.csv boxplots_multiclasse_lr "Multiclass, LR base classifier"

log "=== fila concluída ==="
