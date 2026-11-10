# Exame de Qualificação — um único comando regenera tabelas, figuras e os dois PDFs:
#     make
# Alvos parciais:
#     make dados       agrega os resultados brutos do exp_055 (cache em dados/)
#     make tabelas     macros, tabelas e figuras a partir de dados/
#     make pdf         main.pdf (qualificação) e suplementar.pdf (material suplementar)
#     make zip         ../quali_overleaf.zip, com main.tex na raiz
# Análises custosas, refeitas só sob demanda (os resultados ficam em dados/):
#     make features    metacaracterísticas x prevalência (cerca de 3 min)
#     make repro       reexecuta 2 tarefas multiclasse para checar a reprodutibilidade (cerca de 10 min)
#
# O PDF local usa pdflatex + bibtex. Se o seu TeX não tiver harvard/dcu, newtx e
# babel-portuges, defina TEXMFHOME apontando para uma árvore que os tenha, ou
# compile no Overleaf (main.tex na raiz do zip gerado por `make zip`).

PY      ?= python
LATEX   ?= pdflatex -interaction=nonstopmode -halt-on-error
SCRIPTS := scripts

.PHONY: all dados tabelas pdf zip features repro limpar

all: tabelas pdf

dados:
	cd $(SCRIPTS) && $(PY) agregar.py

tabelas: dados
	cd $(SCRIPTS) && $(PY) protocolo.py && $(PY) analise.py && $(PY) figuras_extra.py \
	    && $(PY) figuras_features.py && $(PY) reprodutibilidade.py --so-macros \
	    && $(PY) cronograma.py && $(PY) figura_fluxo.py

features:
	cd $(SCRIPTS) && $(PY) features_prevalencia.py --workers 8

repro:
	cd $(SCRIPTS) && $(PY) reprodutibilidade.py

pdf:
	$(LATEX) main.tex
	bibtex main
	$(LATEX) main.tex
	$(LATEX) main.tex
	$(LATEX) suplementar.tex
	$(LATEX) suplementar.tex
	@pdfinfo main.pdf | grep Pages
	@pdfinfo suplementar.pdf | grep Pages

zip:
	rm -f ../quali_overleaf.zip
	zip -r ../quali_overleaf.zip main.tex suplementar.tex formatacao.tex dados_capa.tex \
	    referencias.bib secoes tabelas figuras -x '*.aux' '*.log'

limpar:
	rm -f *.aux *.bbl *.blg *.log *.out *.toc */*.aux
