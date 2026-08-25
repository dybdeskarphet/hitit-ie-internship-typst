.PHONY: all watch tex tex-pdf clean-tex

all:
	typst compile --font-path fonts main.typ main.pdf

watch:
	typst watch --font-path fonts main.typ main.pdf

tex:
	@python3 scripts/typst_to_tex.py

tex-pdf: tex
	cd tex && latexmk -pdf -interaction=nonstopmode main.tex

clean-tex:
	rm -rf tex/sections tex/*.aux tex/*.log tex/*.out tex/*.toc tex/*.fls tex/*.fdb_latexmk tex/*.pdf
