.PHONY: all watch tex tex-pdf tex-zip clean-tex

all:
	typst compile --font-path fonts main.typ main.pdf

watch:
	typst watch --font-path fonts main.typ main.pdf

tex:
	@python3 scripts/typst_to_tex.py

tex-pdf: tex
	cd tex && latexmk -pdf -interaction=nonstopmode main.tex

tex-zip: tex
	@cd tex && zip -r ../tex_overleaf.zip main.tex sections fonts
	@echo "✔ 'tex_overleaf.zip' oluşturuldu. Overleaf'e doğrudan yükleyebilirsiniz!"

clean-tex:
	rm -rf tex/sections tex/fonts tex/*.aux tex/*.log tex/*.out tex/*.toc tex/*.fls tex/*.fdb_latexmk tex/*.pdf tex_overleaf.zip
