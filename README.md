# Rational approximations to the density in Erdős problem 168

**Tony Montero Canete · 23–26 December 2026 · Partial results**

[Paper (PDF)](output/pdf/paper.pdf) · [LaTeX source](paper.tex) · [Finite certificate](certificate.py) · [Research log in Spanish](RESEARCH.md)

How many integers can one keep in $[1,N]$ while avoiding every triple $n,2n,3n$? Write $\rho$ for the limiting maximum proportion. [Li, Li and Yang](https://arxiv.org/abs/2612.11149v1) gave an explicit formula for this limit. The second part of [Erdős problem 168](https://erdosproblemaday.com/problem/168) asks if $\rho$ is irrational. **That question remains open.**

## Two families of inversions and signed relations · 26 December 2026

**Main result for the full series.** [Two families of inversions (PDF)](output/pdf/two.pdf) · [Source](states/two.md) · [Certificate](states/two.py)

Let $V=(p,q)$ and $W=(r,s)$ be successive convergents of $\log_2 3$, put $F=V+W$ and let $z$ denote the sum of the two coordinates modulo three. If $z_V\ne0$, $z_F=2$ and the next partial quotient is at least five infinitely often, then $\rho$ is transcendental. The sign proof now covers every sufficiently late index with $z_V=z_F=2$, using two successive families of reversing pairs. It completes the missing cases of part 2 of the first-inversion theorem below. The recurrence hypothesis remains unproved.

- [Mixed case (PDF)](output/pdf/mixed.pdf) · [Source](states/mixed.md) · [Compressed certificate](states/mixed.py). When $z_V\ne0$ and $z_F=1$, the sign is determined for the 254 integer colour sums $-154\le G_F\le99$. The same recurrence implication holds in this range. The last section constructs continued-fraction extensions with unbounded digits that ultimately miss all the sufficient sign patterns. They are different slopes.
- [Finite scan](states/scan.py) · [Output](states/scan.txt). Of 9101 eligible patterns through index 46458, the $z_F=2$ criterion covers 2978, adding 747 to the previous 2231. Of 3062 mixed patterns, just 16 meet the certified bound on $G_F$. These counts do not test the asymptotic threshold or establish recurrence.
- [Signed relations (PDF)](output/pdf/states.pdf) · [Source](states/states.md) · [Tests](states/check.py). After grouping identical states and excluding indices of upper Banach density zero, every nonzero finite rational combination of distinct rows is transcendental. This holds separately for columns and for the sums of visit weights of each walk. Every attained state has transcendental visit weight, even among the excluded indices. The grouped series involves products of these numbers. The rectangle computation also reproduces [David Balsa's 170 decimal places](https://erdosproblemaday.com/submission/rxf6d0) using (1) and (2) of the note.
- [Integer carries (PDF)](output/pdf/flow.pdf) · [Source](states/flow.md) · [Certificate](states/flowcheck.py). Rationality is equivalent to a bounded integer carry representation on the lattice. In either orientation we prove a sharp bound on how far a rule computing the carries must look ahead. The existence of such a representation remains undecided.

Run `make states` with Python 3 to compare all five computations against the committed outputs. Run `make states-pdf` with pdfLaTeX to rebuild the four notes. The proof of the mixed case uses the formulas in the main note. Sections 3 and 4 of the signed relations note give the return analysis independently of the sign results.

## Reflected pairs and the full series · 24 December 2026

[Main paper (PDF)](output/pdf/returns.pdf) · [Source](tails/returns.md) · [Finite certificate](tails/gapcheck.py) · [Pair search](tails/pairs.py)

**Every truncation to the initial rows from 0 through $B\ge1$ is transcendental**, retaining all columns and the original weights. This includes the corrected edge rows. Theorem 1 gives an explicit separation from rationals. Theorem 2 extends the argument to some infinite selections, including examples of upper density one.

Write $H_I=\sum_{a\ge0,b\in I} h(a,b)2^{-a}3^{-b}$. For any finite $I$, or an infinite $I$ meeting the gap condition (2) of the main paper, $H_I$ is zero or transcendental. It is transcendental whenever $I$ also contains any index from 1 through 8. The set of all rows does not meet the gap condition.

Two complementary notes address the full array.

- [Grouped tails (PDF)](output/pdf/groups.pdf) · [Source](tails/groups.md) · [Tests](tails/groupcheck.py). The weighted approximation errors cannot be small simultaneously even if rows and columns are first combined in groups whose span grows slowly. The theorem estimates the distance to a rational grid before applying the outer weight. It leaves cancellation between groups open.
- [Lower convergents (PDF)](output/pdf/lower.pdf) · [Source](tails/lower.md) · [Certificate](tails/check_lower.py) · [Independent count](tails/direct8.py). For lower convergents with coordinate sum divisible by three, a condition on the next partial quotient gives a strictly positive approximation error. Infinitely many such indices would imply irrationality. We verify the effective example at index 8. Recurrence remains unproved.

## Transcendental strips · 24 December 2026

[Paper (PDF)](output/pdf/strips.pdf) · [LaTeX source](strips/strips.tex) · [Two-digit witnesses](strips/witness.py) · [Reflection certificate](strips/reflection.py) · [Direct comparison](strips/crosscheck.py)

Let $h(a,b)$ be the increase in the minimum corner cover when the point with weight $2^a3^b$ enters the staircase. For every integer $A\ge0$ the number

$$
1-\frac13\sum_{a=0}^A 2^{-a}\sum_{b\ge0} h(a,b)3^{-b}
$$

is transcendental. These numbers converge to $\rho$. The proof uses repetitions of partial sums of rotations, the [Adamczewski–Bugeaud criterion](https://annals.math.princeton.edu/wp-content/uploads/annals-v165-n2-p04.pdf#page=7), and the constant-block method of [Juan Rusakiewicz Serna](https://erdosproblemaday.com/submission/6y9w2q).

- Theorem 1 gives a rational-or-transcendental dichotomy for arbitrary finite rational combinations in each direction and every integer base.
- Theorem 2 gives the result above and its version for nonnegative rational combinations of rows starting with positive weight at row 4.
- Theorem 4 shows that the exceptional indices have upper Banach density zero in each direction. At least one of the two exceptional sets is empty.
- Theorem 5 proves an obstruction to approximating the individual tails on both sides of a rectangle by rationals of bounded denominator. It leaves open cancellation between tails.

[Supplement on upper convergents (PDF)](output/pdf/upper.pdf) · [Source](strips/upper.md) · [Index 229 certificate](strips/check229.py)

The supplement treats a class excluded by the periodicity argument in our earlier work, namely upper convergents $u/v$ with $3\mid u+v$. It gives a sufficient condition for irrationality via the two low rows that control the sign. We establish its refined estimates at one index. Its recurrence remains open. See also [Rusakiewicz Serna's related denominator argument](https://erdosproblemaday.com/submission/fj3h84).

## Follow-up results

[First inversions (PDF)](output/pdf/swaps.pdf) · [Source](followup/swaps.tex) · [Single-index certificate](followup/record.py) · [Witness tables](followup/shift.py)

Write $B_t=2^{2^t}$. The follow-up proves that **if $\rho$ is rational, its denominator exceeds $B_{79392}$**. It also proves $|A(\rho)|>1/B_{79405}$ for every nonzero integer polynomial of degree at most $3302$ and height at most $B_{79379}$. The proof makes the sign of the error effective at the single convergent of index 46458, counting from zero. The first paper's separation estimate remains stronger for its smaller height range.

Theorem 1 of the follow-up gives an irrationality criterion using individual indices, with no bound on gaps. One example would be infinitely many indices $i$ with $a_{i+1}=5$ and $3\mid(p_{i-1}+q_{i-1})$. The conditional transcendence criterion needs an additional hypothesis stated in the paper. Neither recurrence is established. The [scan](followup/scan.txt) only reports a finite prefix.

[Companion note (PDF)](output/pdf/companion.pdf) · [Source](followup/infinite.md) · [Alternative finite proof of the boundary property](followup/boundary.md)

The companion proves rational linear independence for infinite subfamilies of row values and of column values of the density series, separately. It also proves strong natural boundaries for the corresponding sections. A binary array built from disjoint two-by-two blocks has these same properties and a rational value at $(1/2,1/3)$. This identifies a limitation of that route to irrationality.

## Original results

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
| `make tails` | Tests the 8160 masks per sign, searches for small pairs, checks shells and verifies index 8 by two methods |
| `make tails-pdf` | Builds the three new papers from the Markdown sources with Python 3 and pdfLaTeX |
| `make strips` | Tests the witnesses, all reflection cases, a direct comparison below 2^1024 and index 229 |
| `make strips-pdf` | Builds the strip paper and supplement with Python 3 and pdfLaTeX |
| `make followup` | Reproduces the 30 table checks, the single-index certificate, the finite scan and the alternative boundary check |
| `make followup-pdf` | Rebuilds the follow-up and companion PDFs using Python 3 and pdfLaTeX |
| `make pdf` | Rebuilds the paper with pdfLaTeX and the packages in its preamble |

The independent script uses decimal formatting only to display the two endpoints. Its inequalities use rational arithmetic. The experiments illustrate the lemmas. For the first paper only the finite data from the certificate enter the proof. The follow-up uses the new witness tables and the single-index certificate. The companion proof is independent of the programs. Neither implementation needs to store $B_{79000}$ or enumerate polynomials.

The proof depends on [Li, Li and Yang, Theorems 1.1 and 1.2](https://arxiv.org/pdf/2612.11149#page=3). The algebraic irrational case of Theorem 2 also uses [Schlickewei's theorem as stated by Bilu, Theorem 2.3](https://arxiv.org/pdf/0907.2098#page=4).

Tony Montero Canete directed this work. OpenAI Codex (GPT-6) developed the arguments, drafted the paper and code, and ran the checks. Additional GPT-6 agents reviewed the arguments adversarially. The result awaits external assessment. No human or formal verification is claimed.
