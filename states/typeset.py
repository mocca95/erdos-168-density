"""Typeset the Markdown notes using the strip paper's LaTeX preamble."""
from pathlib import Path
import re
import sys

base = "https://github.com/mocca95/erdos-168-density/blob/main/states/"
preamble = Path("strips/strips.tex").read_text().split(r"\noindent{\LARGE")[0]
preamble = preamble.replace("24 December 2026","26 December 2026").replace(r"\begin{document}", r"""
\setlength{\emergencystretch}{2em}
\begin{document}""")
titles = {"states":"Signed relations", "two":"Two families of inversions", "flow":"Integer carries", "mixed":"The mixed case"}


def render(name):
    source = Path("states",name+".md").read_text()
    heading, remainder = source.split("\n",1)
    body = remainder.strip()
    if body.startswith("**Tony "):
        body = body.split("\n",1)[1].strip()
    body = re.sub(r"^## (.+)$", r"\\section{\1}", body, flags=re.MULTILINE)
    body = re.sub(r"\*\*([^*]*)\*\*", r"\\textbf{\1}", body)
    body = re.sub(r"\*First inversions\*", r"\\emph{First inversions}", body)
    body = re.sub(r"(^\* .+\n)+",lambda m: "\\begin{itemize}\n"+m[0].replace("* ",r"\item ")+"\\end{itemize}\n",body,flags=re.MULTILINE)
    body = re.sub(r"\[([^]]+)\]\(([^)]+\.py)\)",lambda m: r"\href{"+base+m[2]+"}{"+m[1].replace("_",r"\_")+"}",body)
    body = re.sub(r"\[([^]]+)\]\((https:[^)]+)\)", r"\\href{\2}{\1}", body)
    body = re.sub(r"\$\$(.*?)\$\$", r"\\[\1\\]", body, flags=re.DOTALL)
    body = body.replace("’", "'").replace("−","-").replace("→",r"$\to$")
    title = heading[2:]
    title = title.replace("in the density series",r"\\[2pt]in the density series").replace("for carries in Erdős problem 168",r"for carries\\[2pt]in Erd\H os problem 168")
    header = preamble.replace("Transcendental strips",titles[name])
    header += r"\noindent{\LARGE\bfseries\color{ink} "+title+r"""\par}
\medskip
\noindent Tony Montero Canete
\par\bigskip
"""
    Path("build",name+".tex").write_text(header+body+"\n\\end{document}\n")


for name in sys.argv[1:] or titles:
    render(name)
