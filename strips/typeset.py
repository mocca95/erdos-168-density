"""Typeset the short Markdown supplement with the main note's preamble."""
import re
from pathlib import Path

preamble = Path("strips/strips.tex").read_text().split(r"\noindent{\LARGE")[0]
preamble = preamble.replace("Transcendental strips", "Upper convergents")
preamble = preamble.replace("RESEARCH NOTE", "SUPPLEMENT")
body = Path("strips/upper.md").read_text().split("\n", 4)[-1]
body = re.sub(r"^## (.+)$", r"\\section{\1}", body, flags=re.MULTILINE)
body = re.sub(r"\*\*([^*]*)\*\*", r"\\textbf{\1}", body)
base = "https://github.com/mocca95/erdos-168-density/blob/"
body = body.replace("../output/pdf/", base+"d0b5b7a8d91f56b090f140ccc462be7ec8531185/output/pdf/")
body = body.replace("(check229.py)", "("+base+"main/strips/check229.py)")
body = re.sub(r"\[([^]]+)\]\((https:[^)]+)\)", r"\\href{\2}{\1}", body)
body = re.sub(r"\$\$(.*?)\$\$", r"\\[\1\\]", body, flags=re.DOTALL)
body = body.replace("’", "'")
table = [line for line in body.splitlines() if line.startswith("|")]
rows = [" & ".join(line[1:-1].split("|")) + r"\\" for line in table if "---" not in line]
body = body.replace("\n".join(table), r"\begin{center}\begin{tabular}{ccc}\toprule"
                    + rows[0]+r"\midrule"+"".join(rows[1:])+r"\bottomrule\end{tabular}\end{center}")
body = body.replace(r"\qquad \log_2 D", r"\]\[\log_2 D")
body = body.replace(r"\quad -750\le B", r"\]\[-750\le B")
body = body.replace(r"\qquad"+"\n"+r" \Delta=g", r"\]\["+"\n"+r" \Delta=g")
title = r"""\noindent{\LARGE\bfseries\color{ink} Upper convergents with coordinate sum\\[3pt] divisible by three\par}
\medskip
\noindent Tony Montero Canete
\par\bigskip
"""
Path("build/upper.tex").write_text(preamble+title+body+"\n\\end{document}\n")
