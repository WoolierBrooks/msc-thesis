# Exame de Qualificação — um único comando regenera tabelas, figuras e o PDF (texto + apêndices):
#     make
# Alvos parciais:
#     make dados       agrega os resultados brutos dos experimentos (cache em dados/)
#     make tabelas     macros, tabelas e figuras a partir de dados/
#     make pdf         main.pdf (qualificação; os apêndices saem com \apendicesfalse em main.tex)
#     make zip         ../quali_overleaf.zip, com main.tex na raiz
# Análises custosas, refeitas só sob demanda (os resultados ficam em dados/):
#     make features    metacaracterísticas x prevalência (cerca de 3 min)
#
# O PDF local usa pdflatex + bibtex. Se o seu TeX não tiver harvard/dcu, newtx e
# babel-portuges, defina TEXMFHOME apontando para uma árvore que os tenha, ou
# compile no Overleaf (main.tex na raiz do zip gerado por `make zip`).

PY      ?= python
LATEX   ?= pdflatex -interaction=nonstopmode -halt-on-error
SCRIPTS := scripts

.PHONY: all dados tabelas pdf zip features limpar

all: tabelas pdf

dados:
	cd $(SCRIPTS) && $(PY) agregar.py

tabelas: dados
	cd $(SCRIPTS) && $(PY) protocolo.py && $(PY) analise.py && $(PY) figuras_extra.py \
	    && $(PY) figuras_features.py && $(PY) cronograma.py && $(PY) figura_fluxo.py

features:
	cd $(SCRIPTS) && $(PY) features_prevalencia.py --workers 8

pdf:
	$(LATEX) main.tex
	bibtex main
	$(LATEX) main.tex
	$(LATEX) main.tex
	@pdfinfo main.pdf | grep Pages

zip:
	rm -f ../quali_overleaf.zip
	zip -r ../quali_overleaf.zip main.tex formatacao.tex dados_capa.tex \
	    referencias.bib secoes tabelas figuras -x '*.aux' '*.log'

limpar:
	rm -f *.aux *.bbl *.blg *.log *.out *.toc */*.aux
