all:
	typst compile --font-path fonts main.typ main.pdf

watch:
	typst watch --font-path fonts main.typ main.pdf
