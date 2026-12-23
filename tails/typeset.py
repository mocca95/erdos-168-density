"""Build the three research notes in build/ with the strip paper's house style."""
from pathlib import Path
import re
import sys

base = "https://github.com/mocca95/erdos-168-density/blob/main/tails/"
preamble = Path("strips/strips.tex").read_text().split(r"\noindent{\LARGE")[0]
preamble = preamble.replace(r"\begin{document}", r"""
\setlength{\emergencystretch}{2em}
\begin{document}""")
titles = {"returns":"Reflected pairs", "groups":"Grouped tails", "lower":"Lower convergents"}

def render(name):
    source = Path("tails",name+".md").read_text()
    heading, remainder = source.split("\n",1)
    body = remainder.strip()
    if body.startswith("**Tony "):
        body = body.split("\n",1)[1].strip()
    body = re.sub(r"^## (.+)$", r"\\section{\1}", body, flags=re.MULTILINE)
    body = re.sub(r"\*\*([^*]*)\*\*", r"\\textbf{\1}", body)
    body = re.sub(r"\[([^]]+)\]\(([^)]+\.py)\)",lambda m: r"\href{"+base+m[2]+"}{"+m[1].replace("_",r"\_")+"}",body)
    body = re.sub(r"\[([^]]+)\]\((https:[^)]+)\)", r"\\href{\2}{\1}", body)
    body = re.sub(r"\$\$(.*?)\$\$", r"\\[\1\\]", body, flags=re.DOTALL)
    body = body.replace("’", "'").replace("−","-").replace("→",r"$\to$")
    title = heading[2:]
    title = title.replace("for finite and infinite selections","for finite and infinite\\\\[2pt]selections")
    title = title.replace("to cancelling the tails","to cancelling\\\\[2pt]the tails")
    title = title.replace("coordinate sum divisible", "coordinate sum\\\\[2pt]divisible")
    header = preamble.replace("Transcendental strips",titles[name])
    if name == "groups":
        header = header.replace("margin=26mm", "margin=24mm")
    header += r"\noindent{\LARGE\bfseries\color{ink} "+title+r"""\par}
\medskip
\noindent Tony Montero Canete
\par\bigskip
"""
    Path("build",name+".tex").write_text(header+body+"\n\\end{document}\n")

for name in sys.argv[1:] or titles:
    render(name)
