# Two families of inversions in the full density series

**Tony Montero Canete · Erdős problem 168 · 26 December 2026**

## Statement

Write $\alpha=\log_2 3$, let $V=(p,q)$ and $W=(r,s)$ be consecutive convergents of $\alpha$ in numerator-denominator notation, and let $k$ be the partial quotient taking $V$ to $W$. Write $F=V+W=(P,Q)$ and $z_{(x,y)}=(x+y)\bmod 3$. For the density $\rho$ of [problem 168](https://erdosproblemaday.com/problem/168), let $R$ be the approximation associated with $V$ in [First inversions](https://github.com/mocca95/erdos-168-density/blob/d0b5b7a8d91f56b090f140ccc462be7ec8531185/output/pdf/swaps.pdf), with ties broken in the direction of $\alpha$.

**Theorem.** For all sufficiently late indices satisfying
$$
 z_V=z_F=2,
$$
one has $\rho-R>0$. Thus for $k\ge 5$ the positive sign in part 2 of Theorem 1 of *First inversions* extends to every $z_F=2$ with $z_V\ne0$. Infinitely many such indices with $k\ge5$ would imply **transcendence** of $\rho$.

The old theorem already covered $z_V=1$ and some of the cases with $z_V=2$. Here the contribution of the first family can be too small to separate it using the old error bound. We keep a second family and show how to compensate its negative terms. We use [Li, Li and Yang](https://arxiv.org/abs/2612.11149v1) throughout. The required recurrence remains open.

## Ordering the swaps

Order the nonnegative lattice by increasing $a+\alpha b$ and write $N_j$ for the number of points of colour $a-b\equiv j\bmod3$ in a prefix, $\ell_j$ for its row lengths and $s_j=\ell_j-\ell_{j+1}$. Subtract one from the count of colour $\ell_0-1$ when $s_0=2$, or of colour $\ell_0$ when $(s_0,s_1,s_2)=(1,2,2)$. Otherwise make no correction. Denote the corrected minimum by $g$ and its successive increments by $h(a,b)$. By Li, Li and Yang,
$$
 \rho=1-\tfrac13\sum_{a,b\ge0}2^{-a}3^{-b}h(a,b).
$$
Use the same definition in the order $(qa+pb,\operatorname{sgn}(\alpha-p/q)b)$ to obtain $R$. By Lemmas 3 and 4 of [Rational approximations](https://github.com/mocca95/erdos-168-density/blob/bef51385a332d090de3b5e8b29583c0d475e3524/output/pdf/paper.pdf),
$$
 D R\in\mathbb Z,\qquad D|\rho-R|<2^{17+5p-r},\qquad D=2^5 3^5(8^p-1)(27^q-1).
$$
When $k\ge5$ the exponent tends to minus infinity since $r=kp+p_{\rm prev}$. Once strict sign is proved, multiplying by a hypothetical fixed denominator gives irrationality under the recurrence hypothesis.

In fact assume infinitely many indices have $z_V\ne0$, $z_F=2$, $k\ge5$. If $\rho$ were algebraic irrational, the individual digit restriction in [Rational approximations, Section 4](https://github.com/mocca95/erdos-168-density/blob/bef51385a332d090de3b5e8b29583c0d475e3524/output/pdf/paper.pdf) would force $k=5$ eventually on this subsequence and $a_i\to\infty$, where $V$ is the convergent of index $i$. To recall why, when $k\ge6$ or $k=5$ with bounded $a_i$, the displayed error after multiplication by $D$ decays exponentially in $p$. With $X=8^p$, $Y=27^q$, $Z=DR$, apply the [Subspace Theorem, Bilu 2.3](https://arxiv.org/pdf/0907.2098) to $(XY,X,Y,1,Z)$ with the coordinate forms at $2,3$ and at infinity, replacing the last form at infinity by $Z-2^5 3^5\rho(XY-X-Y+1)$. The first four coordinates are units away from $2,3$ and the norm is $2^{O(p)}$, so the product bound gives a nontrivial rational linear relation on an infinite subsequence. Division by $XY$ and irrationality force the coefficients of $XY,Z$ to vanish. Then $X/Y\to1$ and $|X-Y|\to\infty$ by factoring the difference of cubes, excluding the remaining relation.

But when $k=5$, $F=6V+V_{i-1}$, so $z_{V_{i-1}}=2$. Infinitely many of these preceding convergents would thus be nonzero in residue with next digit $a_i\ge6$, contradicting the same restriction. This proves the claimed upgrade to transcendence subject to the sign proof below.

Vary the slope from $p/q$ to $\alpha$. For a reversing pair write
$$
 X=(l+a,b),\qquad Y=(a,m'+b),\qquad L=l+a+\alpha b.
$$
Here $(l,m')$ is a positive integral combination of $V,W$ by unimodularity. At each intermediate slope reverse each group of ties by adjacent swaps, keeping different crossing slopes in their order of traversal. For a swap let $g(A)$ denote the corrected minimum of the preceding set with $A\subseteq\{X,Y\}$ adjoined. Its contribution to $\rho-R$ is
$$
 \frac13 |2^{-l}-3^{-m'}|2^{-a}3^{-b}\Delta,\qquad
 \Delta=g(X,Y)-g(X)-g(Y)+g(\varnothing). \tag{1}
$$
This follows by subtracting the increments, as the larger weight comes first in true order. Each point has finitely many crossing partners. Each increment is between $-1$ and $2$ by the rule for the correction. The number of pairs with $n\le L<n+1$ is $O((n+2)^4)$, and $|\alpha m'-l|\le m'/(qs)\le L/(qs)$ by convergence. Thus one may telescope at each point and sum absolutely over swaps. In particular swaps with $L\ge P+2p$ contribute in total
$$
 O((1+P)^4 2^{-P-2p}),
$$
by summing a geometric majorant with exponent $-L(1-1/(qs))$ and using $P=O(s)$.

Below this cutoff the only possible vectors are $F$, $F'=F+V$, and possibly $V+2W$ when $k=1$, since $r>p$. The first two do reverse, because $\alpha$ is the slope of $V+\xi W$ for a complete quotient $\xi>1$. All three vectors are primitive. At a crossing in this range there cannot be a third tied point. It would require $a\ge l$ or $b\ge m'$, whereas $a+\alpha b<2p$ and $l,\alpha m'>2p$. Consequently even when a point participates in both families its swap at each crossing uses exactly the strict prefix at that crossing slope. Here $P>2p$ and $\alpha Q>2p$ eventually even if $k=1$, since $r-p\ge p_{\rm prev}\to\infty$. No assumption of disjoint endpoints between the families is needed.

We use the consequence of [Matveev's theorem quoted in First inversions, Section 2](https://www.numdam.org/item/10.5802/jtnb.642.pdf#page=17) that $|n\alpha-l|\gg n^{-C}$ for integers $n>0,l$, with fixed $C>1$. Hence $s\ll q^C$, $P\ll q^C$, and for either family
$$
 c_l=\tfrac13 |2^{-l}-3^{-m'}|,\qquad 2^{-l}q^{-C'}\ll c_l\ll 2^{-l} \tag{2}
$$
for a fixed $C'>0$.

## Calculating the two strict prefixes

Let $\omega=\exp(2\pi i/3)$ and put
$$
 G_{(x,y)}=\sum_{t=0}^{y-1}\omega^{\lfloor t(x+y)/y\rfloor},\qquad
 R_j=x_j+y_j\omega=\sum_{t=1}^j\omega^{-\lfloor(1+\alpha)t\rfloor}.
$$
Use $R_j$ only for these walk values and $R$ without a subscript for the approximation. Set $\eta=[p/q<\alpha]$. There is an integer $K$ with
$$
 G_F=1+K\omega^2,\quad G_V=1+(K+1-2\eta)\omega^2,\quad
 G_{F'}=J=\eta-K .
$$
Indeed pairing $t$ with $y-t$ gives the indicated forms for residues 2 and 1, respectively. For ordered Farey neighbours $A<B$ one has $G_{A+B}=G_A+\omega^{z_A}G_B$ by the grid calculation in Section 4 of *First inversions*. Apply this to $V,F$, in that order if $\eta=1$ and in reverse order otherwise, and equate the nonreal part to zero. Reducing the sums modulo $1-\omega$ gives $P\equiv1-K$ and $P+p\equiv1-J$ modulo three.

Use the coordinates relative to the colour $c=l+a-b$ of $X$. Call the corrected counts $C_0,C_1,C_2$ in colours $c,c+1,c+2$ and set $d=C_2-C_0$, $e=C_1-C_0$. An added unit of colour $c+j$ changes these by
$$
 d_j=(-1,0,1)_j,\qquad e_j=(-1,1,0)_j
$$
with cyclic indices. Write $g_*$ for the relative colour removed by the correction, and interpret the two entries with subscript $g_*$ as zero if absent. For $b\ge4$, set $f_t=\lfloor\alpha t\rfloor$, $w_t=t+f_t$ and use the three differences $f_{b-j}-f_{b-j-1}$, $0\le j\le2$. The removed colour is $w_b$ if the first difference is two, $1+w_b$ for the word $(1,2,2)$, absent otherwise.

Let $i=\lfloor a/\alpha\rfloor$, $z=l+a$ and $T=z_{(l,m')}$. Before correction the colour polynomial in these relative coordinates is
$$
 \frac{\omega^{b-z}-\omega^{-T-a-i-1}}3
 -\frac{\overline{G_{(l,m')}}+\omega^{-T}(1+R_i)+\omega\overline{R_b}}{1-\omega}.
$$
Indeed at slope $\lambda=l/m'$ the strict lengths of rows $b+t$ are $l+a-\lfloor t\lambda\rfloor$ for $-b\le t\le m'+i$, including a possible final zero. Sum their finite geometric series. The starting phases telescope geometrically and the end phases split at $0,m'$ in $t$, giving the three numerator terms. Floors used for $1\le t\le b,i$ agree at $\lambda$ and $\alpha$ since $b,i<2p/\alpha<q+s$ and every fraction between $p/q$ and $\alpha$ strictly beyond $p/q$ has denominator at least $q+s$. Likewise $\lfloor a/\lambda\rfloor=i$ since $a<2p<P$. These arguments also apply to the bounded shifts used below for large indices.

Write
$$
 A_i=2y_i-x_i,\quad B_i=x_i+y_i,\quad C_i^*=y_i-2x_i=A_i-B_i .
$$
The contribution of $-(u+v\omega)/(1-\omega)$ to $(3d,3e)$ is $(2u-v,u-2v)$. Thus for $F$, at $b\ge4$,
$$
 \begin{aligned}
 3d&=1-K-B_i+A_b+d_{b-z}-d_{-a-i}-3d_{g_*},\\
 3e&=-1-2K+C_i^*+C_b^*+e_{b-z}-e_{-a-i}-3e_{g_*}.
 \end{aligned} \tag{3}
$$
The insertion of $Y$ adds only a unit of relative colour $-T$. In rows $b=0,1,2,3,\ge4$ the changes of the corrected triple on inserting $X$ are respectively $0,u_2,u_0,u_0+u_2,u_0$ for coordinate vectors $u_j$. To see this use strict lengths $l+a+\lceil (b-j)\lambda\rceil$ for $j=0,1,2,3$, then add one to length $b$ if $b\le3$. Hence $\Delta$ is the change in the indicator that relative colour $-T$ is the unique minimum before adding $Y$. The possible extra vector $V+2W$ also has $T=2$ since $z_W=0$. Every swap for it below the cutoff is nonnegative by this insertion rule and can be dropped in a lower bound. For $F$ every $\Delta$ is nonnegative, and for $b\ge4$ one gets $\Delta=1$ exactly at $d>0,e=0$.

For $F'$, call the differences at row 1 $d',e'$. The same polynomial gives
$$
 3d'=2J+A_i-2+d_{1-z}-d_{1-a-i},\qquad
 3e'=J+B_i+2+e_{1-z}-e_{1-a-i}. \tag{4}
$$
At row 3 add $(0,0),(1,1),(0,1)$ to $(d',e')$ according as $z=0,1,2$ modulo three. At $b=2$ or $b\ge4$ one has
$$
 \begin{aligned}
 3(d-d')&= A_b+1+d_{b-z}-d_{1-z}-3d_{g_*},\\
 3(e-e')&= C_b^*-1+e_{b-z}-e_{1-z}-3e_{g_*}.
 \end{aligned} \tag{5}
$$
At $b=2$ the first correction applies with $g_*=w_2$. In rows $2$ and $\ge4$, $\Delta=1$ precisely when $d=0,e\ge1$, otherwise zero. Negative terms have $\Delta=-1$ and occur only at rows 1 and 3. There is such a term in the column exactly when
$$
 \begin{aligned}
 &d'=-1,\ e'\ge0,\quad\text{or}\\
 &d'\le-1,\ e'-d'=1,\quad\text{or}\\
 &d'\le-1,\ e'=d',\ z\equiv2\pmod3.
 \end{aligned} \tag{6}
$$
Indeed at row 1 the unique minimum of colour 2 can tie colour 0 or 1 on adding $X$. At row 3 it can tie only colour 1.

## A return before the end of the block

For some $\delta>0$ we can choose $m$ with $q^\delta\le m=o(q)$ such that $R_m=0$ and $m(1+\alpha)$ tends to a multiple of three with signed error tending to zero. Here and below a sign may depend on the index. To verify the scale use the construction of the first zero in [A reflected pair, Section 3](https://github.com/mocca95/erdos-168-density/blob/76ecb037848dc08fd60943a113ef8e318b2927a1/tails/returns.md) with rotation $(1+\alpha)/3$ and take conjugates. For every sufficiently large $h$, if $D_h$ denotes its convergent denominator, that construction gives $D_h/2\le m\le D_{h+57}$ with phase distance less than $2/D_h$. It uses only an irrational rotation by thirds. By clearing three, the logarithm bound used for (2) implies $D_{h+1}\le D_h^{C_1}$ eventually for some fixed $C_1>1$. Take the last $h$ with $D_{h+57}\le q^{1/(2C)}$, where $C$ is the exponent in the logarithm bound. Then $D_h>q^{1/(2C C_1^{58})}$, giving the required scale. Moreover $\|t\alpha\|\gg m^{-C}\gg q^{-1/2}$ for every positive integer $t\le m$.

Write $m(1+\alpha)=3l_0+o(1)$ with $l_0$ integral and put $j_0=q-m$, $a_0=p+m-3l_0$. Then $\alpha j_0=a_0+o(1)$, $a_0+j_0\equiv2\bmod3$. For $1\le t\le m$,
$$
 \lfloor(q-t)(1+\alpha)\rfloor=p+q-1-\lfloor t(1+\alpha)\rfloor
$$
by the above lower bound. Also $R_{q-1}=\overline{G_V}-1$ by the rational grid at $V$. Reflection gives
$$
 R_{j_0-1}=R_{q-1}-\omega^2\overline{R_m}=(K+1-2\eta)\omega . \tag{7}
$$
This avoids any dependence on the sign of the return.

To compute (3) write
$$
 H_i=C_i^*-K,\quad U_i=B_i-K,\quad L_i=a+i\pmod3,\quad
 V_b=A_b-2K.
$$
Since $C_i^*\equiv i\pmod3$, $b-z\equiv H_b-1+H_i-L_i$ for $F$. Thus with $t=H_b-1+H_i-L_i$,
$$
 \begin{aligned}
 3d&=1-U_i+V_b+d_t-d_{-L_i}-3d_{g_*},\\
 3e&=-1+H_i+H_b+e_t-e_{-L_i}-3e_{g_*}.
 \end{aligned} \tag{8}
$$
For fixed $j<0$ the floor of $\alpha(j_0+j)$ is eventually $a_0+\lfloor\alpha j\rfloor$. Hence the walk step at $j_0+j$ is $\omega^{-2-j-\lfloor\alpha j\rfloor}$. Starting from (7), step backwards to compute $R_b-K\omega$ for $b=j_0+j$. For the correction use the differences of these same floors and $w_b\equiv2+j+\lfloor\alpha j\rfloor$.

**First use of the return.** Take $a=a_0-1$, so $i=j_0-1$, $L_i=0$ and $H_i=U_i=1-2\eta$. The first two lines of the table give $d=1,e=0$ by (8). This term of $F$ has $a+\alpha b=2p-2\alpha m+O(1)$.

**Second use of the return.** Suppose a column $a$ of $F'$ satisfies the second or third test in (6). Keep that same $a$ in $F$. Put $h=e'-d'\in\{0,1\}$, $u=\eta+H_i-L_i$, $v=1-L_i$. For $F'$ these are the two subscripts $1-z$ and $1-a-i$ modulo three. If $h=0$ then $u\equiv2$. Equations (4) and (8) give
$$
\begin{aligned}
 3e&=3-3h-\eta+H_b-3e_{g_*}+e_t-e_{u-1},\\
 3(d+d')&=3-3h+\eta+V_b-3d_{g_*}+d_t-d_{u-1}.
\end{aligned}\tag{9}
$$
Indeed $t=u-1+H_b-\eta$, $e_{u-1}=d_u-e_u$ and $d_{u-1}=-e_u$. The last four lines give $e=0$ and $d+d'\ge0$ by (9). For $h=1$ the last differences vanish as $t\equiv u-1$. Since $d'\le-1$, this gives $d>0$.
$$
\begin{array}{c|c|r|rrc|c}
 \eta&\text{use}&j&H_b&V_b&g_*& (d,e)\ \text{or}\ (d+d',e)\\ \hline
 0&\text{first}&-6&2&1&1&(1,0)\\
 1&\text{first}&-9&-3&-3&0&(1,0)\\ \hline
 0&h=0&-4&1&-1&1&(1,0)\\
 0&h=1&-2&0&0&\varnothing&(0,0)\\
 1&h=0&-1&-1&-2&2&(0,0)\\
 1&h=1&-11&-2&-4&0&(0,0)
\end{array}
$$
Thus the second use gives a positive in $F$ with $a+\alpha b=a+p-\alpha m+O(1)$ whenever this is below the cutoff.

## A local test for the remaining negative terms

Take the least column $n$ with any negative of $F'$ among $0\le a\le p-\alpha m/2$, if one exists. Both short rows are inside the cutoff here. It remains to handle $d'=-1,e'\ge0$. If $n<52$, (4) gives $-1\le K\le4$ by direct enumeration of $n$ and $J$ (it suffices to try $|J|\le100$ since $i\le51$ and $|A_i|\le2i$). In increasing order of $K$ the following $(a,b)$ in $F$ give $d>0,e=0$ by (3).
$$
 (0,11),\ (0,4),\ (0,4),\ (0,6),\ (0,35),\ (2,129).
$$

For $n\ge52$ there is a positive term of $F'$ at $(a,b)=(n-j,b)$, $0\le j\le52$, $2\le b\le52$, $b\ne3$, with
$$
                    27\cdot 2^j>20\cdot 3^b . \tag{10}
$$
Here are full details of the finite test. Let $i_a=\lfloor a/\alpha\rfloor$ and begin with $d'=-1$, $e'=M\ge0$, residues $z=P+p+n$ and $L=n+i_n$. The list
$$
 t_j=i_n-i_{n-j}=\lceil j/\alpha-\{n/\alpha\}\rceil,\quad 0\le j\le52
$$
takes at most 53 values as a list, obtained by substituting the 53 left endpoints $\{j/\alpha\}$ for the phase. To go from column $a+1$ to $a=n-j$ subtract the following changes in $(3d',3e')$. Put $r=1-(P+p+a)$, $s=1-a-i_a$, $I=t_j-t_{j-1}$.
$$
 \begin{aligned}
 &d_{r-1}-d_r-d_{s-1-I}+d_s+I(2,-1,-1)_s,\\
 &e_{r-1}-e_r-e_{s-1-I}+e_s+I(1,-2,1)_s .
 \end{aligned}
$$
This is (4), since for $I=1$ one has $\lfloor\alpha(i_a+1)\rfloor=a$ and the new walk step is $\omega^{s+1}$. Each unscaled change has absolute value at most one by the same finite test.

For every pair of residues, list, and $0\le M\le108$, inspect $j=0,\ldots,52$ in order. If $j>0$ and (6) holds, stop with an earlier negative. Otherwise test all allowed $b$ using (5) for $d=0,e\ge1$ and (10), stopping at a success. The 51993 inputs stop with 46444 earlier negatives and 5549 positive witnesses. A success at $M=108$ persists for larger $M$, since $e'$ stays at least 56 throughout while $d'\le51$. Thus an earlier negative then uses the first test alone, or a positive remains positive. Minimality of $n$ excludes an earlier negative. This proves (10).

All finite tests are reproduced in [two.py](two.py) by integer arithmetic. For the needed floors use $50508/31867<\alpha<125743/79335$ (integer powers) with determinant one. Both denominators and numerators exceed the absolute indices used in these bounded tests, including their pairwise differences. Therefore the needed floors, ceilings and the ordering of the breakpoints for $1/\alpha$ are unchanged at the lower endpoint, with exact ties treated as specified.

## Comparing the contributions

In addition to the swaps at $L\ge P+2p$, discard the negatives of $F'$ below that cutoff with $a>p-\alpha m/2$. By summing geometric series and using (2), the total possible loss from both discards is
$$
 O((1+P)^4\,2^{-P-2p+\alpha m/2}).
$$
The first use of the return alone gives a positive in $F$ of size $\gg q^{-C'}2^{-P-2p+2\alpha m}$, dominating this loss since $m\ge q^\delta$.

If the least column $n$ exists, the remaining negative mass is at most
$$
 c_{P+p}\,2^{1-n}(1/3+1/27)
          = c_{P+p}\,2^{-n}\,20/27 .
$$
In the local case (10) a positive of $F'$ exceeds this amount. In the bounded-column case the given fixed witness of $F$ exceeds twice this amount by (2). In the second use of the return the positive of $F$ has size $\gg q^{-C'}2^{-P-p-n+\alpha m}$, again more than twice the amount for large indices. Its exponent is strictly below the cutoff because $n\le p-\alpha m/2$. Hence in every case at least half the total positive mass of $F$ remains after accounting for these negatives, even if its two witnesses coincide. This proves the theorem.

## How often does the condition appear in a finite prefix?

The separate experiment [scan.py](scan.py) compares the congruence conditions for indices 1 through 46458, with the continued fraction digits enclosed by integer logarithm bounds. Among 9101 indices with $z_V\ne0$ and $k\ge5$, there are 3061, 3062 and 2978 with $z_F=0,1,2$ respectively. Of the 2978, the earlier part 2 included 2231 and the extension adds 747. These are counts of patterns. The sign statement is asymptotic and this computation does not certify its sign at these particular indices or prove that any pattern recurs infinitely often.

**Provenance.** OpenAI Codex (GPT-6) developed and wrote the argument and code under the submitter’s direction. No human or formal verification is claimed.
