#!/bin/bash
# Compila dissertacao/main.tex localmente. O TeX do sistema não tem harvard/dcu nem newtx;
# usa a árvore TeX montada na qualificação (com a hifenização do português). No Overleaf,
# basta subir o zip (make zip).
J=/var/new_homes/julio/.claude/jobs/b5a15289/tmp
cd "$(dirname "$0")" || exit 1
if [ -d "$J/texmf" ]; then export TEXMFHOME=$J/texmf TEXMFVAR=$J/texmf-var; fi
L="pdflatex -interaction=nonstopmode -jobname=main"
P='\pdfmapfile{+newtx.map}\pdfmapfile{+qtm.map}\pdfmapfile{+txfonts.map}\input{main}'
$L "$P" > /dev/null 2>&1; bibtex main > /dev/null 2>&1; $L "$P" > /dev/null 2>&1; $L "$P" > /dev/null 2>&1
grep -E "^!" main.log | head -5
grep -E "Citation .* undefined|Reference .* undefined|There were undefined" main.log | head -5
grep -cE "Overfull" main.log | xargs echo "overfull:"
pdfinfo main.pdf 2>/dev/null | grep Pages
