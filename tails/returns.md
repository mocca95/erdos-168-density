# A reflected pair for finite and infinite selections of rows

**Tony Montero Canete · Erdős problem 168 · 24 December 2026**

## Statements

Let $h(a,b)$ be the increase in the minimum size of a set meeting all lattice corners $\{(x,y),(x+1,y),(x,y+1)\}$ when $(a,b)$ enters the nonnegative lattice in order of $2^a3^b$. For $I\subseteq\mathbb Z_{\ge0}$ define
$$
 H_I=\sum_{a\ge0,\ b\in I} h(a,b)2^{-a}3^{-b}.
$$
By [Li, Li and Yang](https://arxiv.org/abs/2612.11149v1) the limiting density in [problem 168](https://erdosproblemaday.com/problem/168) is $\rho=1-H_{\mathbb Z_{\ge0}}/3$. Our earlier [strip paper](https://github.com/mocca95/erdos-168-density/blob/73184bd55ed52634b97882eb51c610504407e052/output/pdf/strips.pdf) treated all initial columns, but its positive row theorem starts at row 4. The rows below that have a different insertion rule.

Set $\alpha=\log_2 3$, $\beta=1/\alpha$, $\theta=(1+\beta)/3$. Let $D_i$ be the convergent denominators of $\theta$, numbered from zero. Call $I$ admissible if it contains at least one of the indices $1,2,\ldots,8$.

**Theorem 1.** If $I$ is finite and admissible, $H_I$ is transcendental. In particular for every $B\ge1$ the initial row truncation $1-H_{\{0,\ldots,B\}}/3$ is transcendental and differs from $\rho$ by at most $3^{-B-1}$. For $B=0$ the value is rational.

More precisely, for $B=\max I$, integers $d\ge1$ and $z$, put
$$
 L=2B+\lceil\log_2 d\rceil+24,\qquad i=\min\{k:D_k>3L\}.
$$
Then
$$
 |H_I-z/d|> 2^{-4D_{i+240}-12}. \tag{1}
$$

**Theorem 2.** There is an absolute constant $K>1$ such that $H_I$ is transcendental for every infinite admissible $I$ having infinitely many successive elements $B,B'$ with $B'>B^K$. More explicitly, it suffices to have infinitely many such pairs satisfying
$$
 B'>D_{j+500},\qquad j=\min\{k:D_k>B^2\}. \tag{2}
$$
This allows sets of upper asymptotic density one. For example, take longer and longer complete intervals ending at $B$, beginning the next interval past $D_{j+500}$ and choosing its end so the omitted proportion through that end tends to zero. The full set of rows has no such gaps. Its irrationality question remains open.

## A finite difference independent of the last row

Put $\omega=\exp(2\pi i/3)$, $f(t)=\omega^{\lfloor 3t\rfloor}$,
$F_n=\sum_{k=1}^n f(k\theta)$, and $E=1-\omega^2=2+\omega$.

For each row there is a function $g_b$ on $\mathbb Z[\omega]$ taking values in $\{0,1\}$ with $h(a,b)=g_b(F_a)$ for $a\ge5$. Here is its precise definition, including the convention at the lower edge. Use $e(j)=\omega^j$, $G(k)=\sum_{j=1}^k e(j)$ extended with period three, $B_b=\sum_{j=1}^b e(j+\lfloor j\alpha\rfloor)$, and $\lambda(x+y\omega)=(x+y)\bmod 3$. For $Z\in\mathbb Z[\omega]$ form
$$
 V=1+\frac{\bar Z-\omega B_b+G(b-\lambda(Z))}{1-\omega}.
$$
The numerator vanishes modulo $1-\omega$ since $\omega\equiv1$ there. Represent $V$ by a triple of integer counts whose sum against $1,\omega,\omega^2$ is $V$, unique up to common addition. These are counts after insertion relative to the colour of the new point. To obtain the before triple subtract one at colour zero. Put $l_j=1+\lfloor\alpha(b-j)\rfloor$ for $0\le j\le3$. Before insertion also subtract one from $l_b$ if $b\le3$. In each triple apply the following correction with its own lengths. If $l_0-l_1=2$ subtract one at colour $l_0-1+b$. Otherwise if the successive differences are $(1,2,2)$ subtract one at colour $l_0+b$. Colours are taken modulo three. Define $g_b(Z)$ as the corrected minimum after insertion minus that before it.

Indeed equation (1) of the strip paper identifies the uncorrected phase at $Z=F_a$ for every $a$. For $a\ge5$ all four lengths after insertion are $a+l_j$ and removing $a$ cancels the colour shift by $-a$. The correction remains valid for $b\ge4$ even if $a<5$. For $b=0,1,2,3$ the changes to the corrected triple are respectively $0,e_{-1},e_0,e_0+e_{-1}$ in coordinate-vector notation, by substitution of the four lengths. For $b\ge4$ the change is $e_0$. This proves the binary assertion even for an arbitrary state. Checking $a<5,b<4$ gives just one discrepancy, $h(0,1)-g_1(F_0)=1$. Thus row zero is identically zero. Since $\lambda(E)=0$ and $\bar E/(1-\omega)=1$, replacing $F_a$ by $F_a+\delta E$ adds $\delta$ to count zero while preserving the corrections.

For $\delta=\pm1$ the following separation holds for every admissible $I$, finite or infinite.
$$
 \left|\sum_{a\ge0,\ b\in I}2^{-a}3^{-b}
 (g_b(F_a+\delta E)-g_b(F_a))\right|>2^{-19}. \tag{3}
$$
For each $0\le b<14$ the difference sum restricted to $0\le a<20$, multiplied by $2^{19}$, is listed in increasing order of $b$.
$$
\begin{aligned}
 -1:\ &0,-12289,260149,98320,490109,260149,106512,\\
 &490109,256052,941807,490109,792523,941807,525698,\\
 +1:\ &0,525314,-788426,-262888,-525698,-788426,-941807,\\
 &-525698,-792523,-256,-525698,0,-256,0 .
\end{aligned}
$$
Call these entries $v_b$. Among the $8160$ subsets of $1,\ldots,13$ meeting $1,\ldots,8$, the minimum of $|\sum_{b\in I,\ 1\le b<14}3^{13-b}v_b|$ is respectively $3557439$ and $192583089$. Divide by $2^{19}3^{13}$ and subtract at most $2^{-20}+3^{-13}$ for the omitted columns and rows, since row zero vanishes. This proves (3). The certificate [gapcheck.py](gapcheck.py) counts points on the actual staircase in relative colours, makes the change at count zero, uses the reduced lengths above and tests the subsets by integer arithmetic. The tail estimate of Theorem 1 follows from the same geometric sums.

## Constructing the pair

Write $\tau Z=\omega^2\bar Z$, $z_+=1$, $z_-=\omega^2$. If $n\theta$ is close to an integer, its sign means the sign of the error from that integer. For $1\le k<D_i/3$ the distance of $k\theta$ to a third boundary is
$$
 \|3k\theta\|/3>1/(6D_i)
$$
by best approximation, with $\|\cdot\|$ denoting distance to an integer. Also $D_{i+12}\ge233D_i$ by Fibonacci growth.

We record the short denominator computation used in Section 4 of the strip paper. Among two consecutive convergent denominators $q$ with indices at least 2, at least one is divisible by three or satisfies
$$
 F_q-\tau F_q=z_\sigma-z_{-\sigma}, \tag{4}
$$
where $\sigma$ is its sign. A multiple of three has $F_q=0$. Indeed the first $q$ phases move from a rational grid in a common direction by less than $1/q$. For positive displacement and $q$ not divisible by three the grid including the origin has sum $1$ or $-\omega^2$, both satisfying (4). A crossing can occur only if $q$ equals its preceding denominator $r$ modulo three and the next partial quotient is one. To see this, write $P/q$ for the convergent. Then $Pr\equiv-1\pmod q$ and $1/|q\theta-P|=r+(a+\epsilon)q$, with next digit $a$ and $0<\epsilon<1$. A point at distance $h/(3q)$ below a third, $h=1,2$, has index $l$ satisfying $3l=hr+kq$. Crossing requires $3l>h(r+(a+\epsilon)q)$. For $h=2$ this is impossible since $k\le2$. For $h=1$ it requires $k=2,a=1$, hence $r\equiv q$. For negative displacement apply the positive argument to $-\theta$ and use $f(-x)=\tau f(x)$ away from the cuts. Consecutive exceptions are impossible since the next denominator is then $q+r\equiv-q\not\equiv q$. For multiples of three all three boundary points move alike and the counts remain equal.

For integers $n,N$ with $N>2n$, suppose translation by $N\theta$ preserves the sectors at $-k\theta$ for $1\le k\le n$ and the phase error at $N$ is less than half that at $n$. Reflection of the final $n$ terms gives, with signs $s,t$ at $n,N$ and both phase errors below $1/3$,
$$
 F_{N-n}=F_N-\tau F_n-z_t+z_{-s}. \tag{5}
$$
Indeed the final symbol is $z_t$ and the other terms are $\tau f(k\theta)$ for $1\le k<n$.

Take three windows starting at $h=i+12,i+96,i+180$. In each use the five pairs of indices $h+14l,h+14l+1$ for $0\le l\le4$. We obtain a positive integer $u$ with
$$
 D_h/2\le u\le D_{h+57},\qquad F_u=0,\qquad \|u\theta\|<2/D_h.
$$
Use a multiple of three if present. Otherwise pick one ordinary denominator satisfying (4) per pair. Among the five, two with equal sign and equal sum exist since there are at most four ordinary sign and sum pairs. Call them $n<N$. Their indices differ by at least 13. For $n=D_l$, the distances for $1\le k\le n$ exceed $1/(6D_{l+4})$ because $D_{l+4}>3n$. The phase error at $N$ is below $1/D_{l+13}$, less than both this bound and half the error at $n$. Formula (5) now gives $u=N-n$ with the required properties.

Two of the three resulting integers have the same sign $s$. Denote them by $n<N$ in increasing order. Formula (5) again applies. In fact if the first window starts at $h$ then $n\le D_{h+57}$, the sector distances for indices through $n$ exceed $1/(6D_{h+61})$, and the error at $N$ is below $2/D_{h+84}$. This also ensures $N>2n$ and the error comparison. Set $m=N-n$. We have
$$
 F_n=0,\quad F_m=-sE,\quad
 \|n\theta\|,\|m\theta\|<4/D_{i+12},
 \quad L+5<n<m\le D_{i+240}.
$$
The signs at $n,m$ are opposite. For $1\le j\le L$ the sums $F_{n-j},F_{m-j}$ agree, since $F_n-z_s=F_m-z_{-s}$ and all earlier symbols used in going backwards agree. For $0\le j\le L$ the sums $F_{n+j},F_{m+j}$ are $F_j,F_j-sE$ respectively. All these assertions use $3L<D_i$ and the sector bound above.

As an illustration, [pairs.py](pairs.py) checks the prefix through 50507 using a Farey bracket. At indices 252 and 447 it finds 46 matching preceding states, followed by 14 states equal to $F_j$ and $F_j+E$ respectively, starting with $j=0$. Requiring 20 future states gives no pair for that sign in this search. These observations are separate from the construction with a guaranteed length, which can use either sign.

## Separation and arithmetic

Put $W_k=\sum_{a\ge0,b\in I}h(k+a,b)2^{-a}3^{-b}$. For admissible $I$, the constructed pair satisfies
$$
 |W_n-W_m|>2^{-20},\qquad W_{n-L}-W_{m-L}=2^{-L}(W_n-W_m).
$$
Indeed (3) applies up to an error at most $2^{-L}$ from the unmatched part, and the preceding $L$ columns coincide on every row. Now let $I$ be finite. Subtracting the prefix from $2^k H_I$ leaves $W_k$ and the prefix lies in $3^{-B}\mathbb Z$. If (1) fails, the difference at $n-L,m-L$ lies within $2^{-L-22}$ of $(d3^B)^{-1}\mathbb Z$ by replacing $H_I$ with $z/d$, since $m\le D_{i+240}$ and $3D_{i+240}+12>22$. Its absolute value is at most $2^{-L}$ since $0\le W_k\le1$. The lattice spacing is at least $2^{24-L}$, so the approximating lattice point must be zero. This contradicts the strict lower bound $2^{-L-20}$. Thus $H_I$ is irrational. The rational-or-transcendental dichotomy of Theorem 1 of the strip paper, applied in base two to this finite combination, proves Theorem 1 here.

Suppose (2) holds. With $d$ fixed and $B$ large, $3L<B^2$ so $i\le j$. The error from discarding all rows above $B$ is at most $3^{1-B'}$, smaller than (1), by Fibonacci growth. Thus $H_I$ cannot equal any fixed rational $z/d$.

For transcendence we also need the scale of the repetitions in Lemma 3 of the strip paper. For each large $j$ there are integers $0\le r<s$ and $l>0$ with
$$
 D_j\le s\le D_{j+150},\quad s-r\gg s,\quad l\gg s,\qquad
 F_{r+k}=F_{s+k}\quad(0\le k\le l).
$$
Here are the choices in that lemma. Inspect the 100 ratios $D_{i+1}/D_i$ beginning at $i=j$. If a run of 50 ratios is at most 100 termwise, use the twenty spaced denominators starting 12 places into that run as in the bounded-runs proof. The subset sums are at most twice the last denominator and separated by at least the first chosen denominator. Otherwise there are two successive ratios exceeding 100 at indices $i_1<i_2$ in the range, with $i_2-i_1\le50$. Use the large-ratios argument with $q=D_{i_1}$, $D=D_{i_1+1}$ and $Q=D_{i_2}$. Its starts are $0,q$ or $0,Q$ in the zero cases, $q,Q$ or $0,Q+q$ in the parallel cases, and in the reflected cases the larger start lies between $Q$ and $2Q$. These bounds give the stated scales, with absolute implied constants. The calculations there only use the ratios in the indicated windows.

Shift both starts by 5 to make the column rule valid, keeping the names $r,s$ and shortening $l$ by 5. For $I\cap[0,B]$ the columns starting at $r$ now repeat with period $s-r$ through $s+l$. Extend those digits periodically. The resulting rational has denominator dividing $3^B(2^s-2^r)$ by geometric summation. Its error for $H_I$ is $O(2^{-s-l}+3^{-B'})$. Thus for some integer $M$,
$$
 |H_I 3^B(2^s-2^r)-M|\ll 3^B(2^{-l}+2^s3^{-B'})<2^{-c s}
$$
for a constant $c>0$, since $B=o(s)$ and $B'/s$ is bounded below by a sufficiently large constant by (2).

If $H_I$ were algebraic, apply the Subspace Theorem in [Bilu, Theorem 2.3](https://arxiv.org/pdf/0907.2098) to $(3^B2^s,3^B2^r,M)$ at infinity and primes 2 and 3. Use the first two coordinate forms and $H_I(X_1-X_2)-X_3$ at infinity, all coordinate forms at the finite places. Their product in absolute value is $O(2^{-cs})$ since the first two coordinates are units away from 2 and 3 and the last is integral. The norm is at most $2^{O(s)}$. A rational linear relation on an infinite subsequence follows. Dividing by $3^B2^s$ gives a rational relation between 1 and $H_I$ since $s-r\to\infty$. The two coefficients cannot both be zero as the second coordinate is nonzero. This contradicts irrationality.

Finally $D_{i+1}\le D_i^C$ for some fixed $C>1$ and all large indices. Indeed the lower bound for $|m\alpha-l|$ by a negative power of $m$ from [Matveev's theorem as given by Bugeaud, Luca, Mignotte and Siksek, Theorem 3](https://www.numdam.org/item/10.5802/jtnb.642.pdf#page=17) transfers to $\theta$ by $3\alpha(m\theta-l)=m+(m-3l)\alpha$ with $l$ nearest to $m\theta$. Hence $D_{j+500}\le B^{2C^{501}}$, proving the first formulation of Theorem 2.

## Removing the condition on the first rows

**Corollary.** For any finite $I$, or any infinite $I$ satisfying the gap condition (2), $H_I$ is either zero or transcendental.

For admissible $I$ we already know transcendence. Otherwise we may discard row zero and assume $b\ge9$ throughout. For a fixed $b$ the correction before and after is the same. Adding $tE$ to $Z$ adds $t$ to count zero, so $g_b(Z+tE)$ is nonincreasing from 1 to 0 as the integer $t$ increases. Also $h(a,b)=g_b(F_a)$ even at $a<5$.

Suppose some selected row $b$ takes both values. For each sign $\delta$ occurring for arbitrarily large $L$ in the construction $F_m=\delta E$, the value $F_k+\delta E$ is attained as $F_{m+k}$ for every fixed $k$ once $L\ge k$. This holds separately for each such sign and can be iterated any finite number of times, taking a new and sufficiently large pair each time. Start at an index with bit 1 if $\delta=1$, or bit 0 if $\delta=-1$. Eventually the bit must change along the successive shifts. Thus there is some fixed $a$ with $g_b(F_a+\delta E)\ne g_b(F_a)$. All differences in (3) have the same weak sign. Its left side is at least $2^{-a}3^{-b}$ for every selection of these rows containing $b$. There are at most two signs, and those occurring only for bounded $L$ can be discarded. This gives a fixed positive lower bound independent of large truncations.

For finite $I$ and a putative denominator $d$, take $L$ arbitrarily large subject to $2^L\ge 4d3^{\max I}$ and $D_i>3L$ with $i$ minimal. The difference at $n-L,m-L$ is nonzero and smaller than the lattice spacing, an impossibility. For infinite $I$ use $L,i$ as in (1) on cuts containing $b$. The same lower bound proves (1) for all sufficiently large cuts and fixed $d$, since the approximation error after multiplying by $2^L$ is at most $2^{-3D_{i+240}-12}$, tending to zero. The transcendence arguments now apply unchanged.

It remains to exclude constant rows of ones. If the sign $\delta=1$ occurs for arbitrarily large $L$, iteration of the shift $E$ as above forces a zero in every fixed row $b\ge9$. Otherwise for all sufficiently large $L$ the construction has $s=+$, since $\delta=-s$. Thus there are arbitrarily large $n$ with $F_n=0$ and $n\theta$ tending to an integer from above. The horizontal case of the positive zero return test in Section 4 of the strip paper then gives both bits infinitely often in every row $b\ge4$. In detail, for any fixed row its parameters $c,t$ are covered by the horizontal reflection table, with a pair of offsets of absolute value at most 805, and the bits at those offsets recur along the positive returns. The test only requires this one sign of return. Consequently if every selected row is constant then $H_I=0$, proving the corollary.

## What breaks down with all rows

The pair above gives separated futures for the full array itself. The issue is the lattice spacing in the past. With infinitely many rows the cleared prefixes run over unbounded powers of three. To put the difference below the lattice spacing by this estimate one needs $L>\alpha B+\log_2 d$. To discard all rows after $B$ by the geometric estimate at scale $2^m$ one would need $\alpha B>m$ up to an additive constant. Yet $m>n>3L$. We cannot infer irrationality of the full density from (3).


**Provenance.** OpenAI Codex (GPT-6) developed and wrote the argument and code under the submitter’s direction. Additional GPT-6 agents reviewed the reasoning and computations. No human or formal verification is claimed.
