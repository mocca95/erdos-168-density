"""Generate TeX in build/ from this note's small Markdown subset."""
import re
from pathlib import Path

preamble = Path("followup/swaps.tex").read_text().split(r"\noindent{\LARGE")[0]
preamble = preamble.replace("First inversions and the density", "Independent rows and columns")
preamble = preamble.replace("First inversions", "Independent rows and columns")
preamble = preamble.replace("FOLLOW-UP", "COMPANION NOTE")
body = Path("followup/infinite.md").read_text().split("\n", 4)[-1]
body = re.sub(r"^## (.+)$", r"\\section{\1}", body, flags=re.MULTILINE)
body = re.sub(r"\*\*([^*]*)\*\*", r"\\noindent\\textbf{\1}", body)
body = re.sub(r"\[([^]]+)\]\((https:[^)]+)\)", r"\\href{\2}{\1}", body)
body = re.sub(r"\$\$(.*?)\$\$", r"\\[\1\\]", body, flags=re.DOTALL)
body = body.replace("* If ", "\n\\noindent$\\bullet$ If ")
body = body.replace("’", "'")
title = r"""\noindent{\LARGE\bfseries\color{ink} Independent row and column values\\[3pt] of the density series\par}
\medskip
\noindent Tony Montero Canete
\par\bigskip
"""
Path("build/companion.tex").write_text(preamble+title+body+"\n\\end{document}\n")
