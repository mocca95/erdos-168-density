# Rational approximations to the density in Erdős problem 168

**Tony Montero Canete · 23 December 2026 · Partial result**

[Paper (PDF)](output/pdf/paper.pdf) · [LaTeX source](paper.tex) · [Finite certificate](certificate.py) · [Research log in Spanish](RESEARCH.md)

How many integers can one keep in $[1,N]$ while avoiding every triple $n,2n,3n$? Write $\rho$ for the limiting maximum proportion. [Li, Li and Yang](https://arxiv.org/abs/2612.11149v1) gave an explicit formula for this limit. The second part of [Erdős problem 168](https://erdosproblemaday.com/problem/168) asks if $\rho$ is irrational. **That question remains open.**

## Results

Let $B_t=2^{2^t}$. Theorem 1 proves that every nonzero integer polynomial $P$ of degree at most 3302 with coefficients of absolute value at most $B_{79000}$ satisfies

$$|P(\rho)|>1/B_{79400}.$$

In particular, a rational value of $\rho$ would require a reduced denominator larger than $B_{79000}$. The proof uses four continued fraction convergents of $\log_2 3$. The first three exclude small rational denominators. The fourth, whose next digit is 19813, then excludes polynomial relations within the stated bounds.

For Theorem 2, take the convergents $p_i/q_i$ with $3\nmid(p_i+q_i)$ and next digit at least 5. If three such denominators lie in $[Q,2^{78990}Q]$ for arbitrarily large $Q$, then $\rho$ is transcendental. The recurrence assumption has not been proved. A finite list of convergents cannot establish it.

## Reproduction

The scripts require only Python 3 and its standard library. Run without optimization so assertions are enabled. Tested on Python 3.10.

| Command | What it checks |
| --- | --- |
| `python3 -B certificate.py` | All finite inputs to the proof, by integer interval bounds and a truncated series with a proved tail bound |
| `python3 -B experiments.py` | Periods, denominators, the agreement rectangle, reversed tie orders and two failures of relaxed hypotheses |
| `python3 -B crosscheck.py` | Independent logarithm series, final continued fraction interval, and summation by parts using row lengths |
| `make check` | Compares the first two outputs to [checks.txt](checks.txt) |
| `make independent` | Compares the third output to [crosscheck.txt](crosscheck.txt) |
| `make pdf` | Rebuilds the paper with pdfLaTeX and the packages in its preamble |

The independent script uses decimal formatting only to display the two endpoints. Its inequalities use rational arithmetic. The experiments illustrate the lemmas. Only the finite data from the certificate enter the proof. Neither implementation needs to store $B_{79000}$ or enumerate polynomials.

The proof depends on [Li, Li and Yang, Theorems 1.1 and 1.2](https://arxiv.org/pdf/2612.11149#page=3). The algebraic irrational case of Theorem 2 also uses [Schlickewei's theorem as stated by Bilu, Theorem 2.3](https://arxiv.org/pdf/0907.2098#page=4).

Tony Montero Canete directed this work. OpenAI Codex (GPT-6) developed the arguments, drafted the paper and code, and ran the checks. Two additional GPT-6 agents reviewed the arguments adversarially. The result awaits external assessment. No human or formal verification is claimed.
