# Exame de Qualificação — um único comando regenera dados, tabelas, figuras e PDF:
#     make
# Alvos parciais: make dados | make tabelas | make pdf | make zip | make limpar
#
# O PDF local usa pdflatex + bibtex. Se o seu TeX não tiver harvard/dcu, newtx e
# babel-portuges, defina TEXMFHOME apontando para uma árvore que os tenha, ou
# compile no Overleaf (main.tex na raiz do zip gerado por `make zip`).

PY      ?= python
LATEX   ?= pdflatex -interaction=nonstopmode -halt-on-error
SCRIPTS := scripts

.PHONY: all dados tabelas pdf zip limpar

all: tabelas pdf

dados:
	cd $(SCRIPTS) && $(PY) agregar.py

tabelas: dados
	cd $(SCRIPTS) && $(PY) protocolo.py && $(PY) analise.py && $(PY) cronograma.py && $(PY) figura_fluxo.py

pdf:
	$(LATEX) main.tex
	bibtex main
	$(LATEX) main.tex
	$(LATEX) main.tex
	@pdfinfo main.pdf | grep Pages

zip:
	rm -f ../quali_overleaf.zip
	zip -r ../quali_overleaf.zip main.tex formatacao.tex dados_capa.tex referencias.bib \
	    secoes tabelas figuras -x '*.aux' '*.log'

limpar:
	rm -f *.aux *.bbl *.blg *.log *.out *.toc */*.aux
