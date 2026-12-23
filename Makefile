.PHONY: all check pdf
all: check pdf

check:
	@mkdir -p build
	@python3 -B certificate.py > build/checks.txt
	@python3 -B experiments.py >> build/checks.txt
	@diff -u checks.txt build/checks.txt
	@cat build/checks.txt

pdf:
	@mkdir -p build output/pdf
	@pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build paper.tex > build/first.log
	@pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build paper.tex > build/second.log
	@cp build/paper.pdf output/pdf/paper.pdf

.PHONY: independent
independent:
	@mkdir -p build
	@python3 -B crosscheck.py > build/crosscheck.txt
	@diff -u crosscheck.txt build/crosscheck.txt
	@cat build/crosscheck.txt
