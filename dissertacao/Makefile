# Dissertação — um único comando regenera tabelas, figuras e o PDF:
#     make
# Alvos: tabelas (scripts -> tabelas/ e figuras/), pdf (local), conferir (frases e
# referências cruzadas), zip (../dissertacao_overleaf.zip, main.tex na raiz).
PY ?= python

.PHONY: all tabelas pdf conferir zip limpar

all: tabelas pdf conferir

tabelas:
	cd scripts && $(PY) exemplo_cc.py

pdf:
	./compilar_local.sh

conferir:
	$(PY) scripts/conferir_refs.py main.tex
	$(PY) scripts/legibilidade.py capitulos/*.tex --mostrar 5

zip:
	rm -f ../dissertacao_overleaf.zip
	zip -r ../dissertacao_overleaf.zip main.tex formatacao.tex dados_capa.tex referencias.bib \
	    capitulos tabelas figuras -x '*.aux' '*.log'

limpar:
	rm -f *.aux *.bbl *.blg *.log *.out *.toc capitulos/*.aux
