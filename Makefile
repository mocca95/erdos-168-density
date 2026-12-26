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

.PHONY: strips strips-pdf
strips:
	@mkdir -p build
	@python3 -B strips/witness.py > build/witness.txt
	@diff -u strips/witness.txt build/witness.txt
	@python3 -B strips/reflection.py > build/reflection.txt
	@diff -u strips/reflection.txt build/reflection.txt
	@python3 -B strips/crosscheck.py > build/strips-crosscheck.txt
	@diff -u strips/crosscheck.txt build/strips-crosscheck.txt
	@python3 -B strips/check229.py > build/check229.txt
	@diff -u strips/check229.txt build/check229.txt
	@cat build/witness.txt build/reflection.txt build/strips-crosscheck.txt build/check229.txt

strips-pdf:
	@mkdir -p build output/pdf
	@pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build strips/strips.tex > build/first-strips.log
	@pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build strips/strips.tex > build/second-strips.log
	@cp build/strips.pdf output/pdf/strips.pdf
	@python3 -B strips/typeset.py
	@pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build build/upper.tex > build/first-upper.log
	@pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build build/upper.tex > build/second-upper.log
	@cp build/upper.pdf output/pdf/upper.pdf

.PHONY: tails tails-pdf
tails:
	@mkdir -p build
	@set -e; for job in gapcheck pairs groupcheck check_lower direct8; do \
		python3 -B tails/$$job.py > build/$$job.txt; \
		diff -u tails/$$job.txt build/$$job.txt; \
		cat build/$$job.txt; \
	done

tails-pdf:
	@mkdir -p build output/pdf
	@python3 -B tails/typeset.py
	@set -e; for job in returns groups lower; do \
		pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build build/$$job.tex > build/first-$$job.log; \
		pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build build/$$job.tex > build/second-$$job.log; \
		cp build/$$job.pdf output/pdf/$$job.pdf; \
	done

.PHONY: states states-pdf
states:
	@mkdir -p build
	@set -e; for job in two mixed scan check flowcheck; do \
		python3 -B states/$$job.py > build/states-$$job.txt; \
		diff -u states/$$job.txt build/states-$$job.txt; \
		cat build/states-$$job.txt; \
	done

states-pdf:
	@mkdir -p build output/pdf
	@python3 -B states/typeset.py
	@set -e; for job in two mixed states flow; do \
		pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build build/$$job.tex > build/first-$$job.log; \
		pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build build/$$job.tex > build/second-$$job.log; \
		cp build/$$job.pdf output/pdf/$$job.pdf; \
	done
