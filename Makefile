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

.PHONY: followup followup-pdf
followup:
	@mkdir -p build
	@python3 -B followup/shift.py > build/shift.txt
	@diff -u followup/shift.txt build/shift.txt
	@python3 -B followup/record.py > build/record.txt
	@diff -u followup/record.txt build/record.txt
	@python3 -B followup/scan.py > build/scan.txt
	@diff -u followup/scan.txt build/scan.txt
	@python3 -B followup/check_boundary.py > build/boundary_checks.txt
	@diff -u followup/boundary_checks.txt build/boundary_checks.txt
	@cat build/record.txt
	@tail -6 build/scan.txt

followup-pdf:
	@mkdir -p build output/pdf
	@pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build followup/swaps.tex > build/first-swaps.log
	@pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build followup/swaps.tex > build/second-swaps.log
	@cp build/swaps.pdf output/pdf/swaps.pdf
	@python3 -B followup/companion.py
	@pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build build/companion.tex > build/first-companion.log
	@pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build build/companion.tex > build/second-companion.log
	@cp build/companion.pdf output/pdf/companion.pdf
