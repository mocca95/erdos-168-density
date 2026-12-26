# Signed relations and state weights in the density series

**Tony Montero Canete · Erdős problem 168 · 26 December 2026**

## The four families

In [problem 168](https://erdosproblemaday.com/problem/168), let $h(a,b)$ be the increment of the minimum corner cover on inserting $(a,b)$ in increasing order of $2^a3^b$ in the nonnegative lattice. The corners are translates of $\{(0,0),(1,0),(0,1)\}$. Put $H=\sum_{a,b\ge0} h(a,b)2^{-a}3^{-b}$. By [Li, Li and Yang](https://arxiv.org/abs/2612.11149v1), the limiting maximum density for sets avoiding $\{n,2n,3n\}$ is $\rho=1-H/3$. Its irrationality remains open.

Here is a way to group the entire sum, including arbitrarily distant rows or columns, and distinguish the arithmetic of the resulting classes. We use the strict test of [Transcendental strips, Section 5](https://github.com/mocca95/erdos-168-density/blob/73184bd55ed52634b97882eb51c610504407e052/output/pdf/strips.pdf). Write $\alpha=\log_2 3$, $\beta=1/\alpha$, $\theta=(1+\beta)/3$, $\eta=(1+\alpha)/3$, $\omega=\exp(2\pi i/3)$ and
$$
 f(t)=\omega^{\lfloor3t\rfloor},\quad F_n(\phi)=\sum_{j=1}^n f(j\phi),\quad
 S_a=F_a(\theta),\quad B_b=F_b(\eta).
$$
Use coordinates $Z=A-B\omega^2$, so $A,B$ for an orbit sum count first minus middle and middle minus last symbols. Define
$$
 L(Z)=(2A+B,A+2B),\quad \Lambda=L(\mathbb Z[\omega])=\{(x,y)\in\mathbb Z^2:x+y\equiv0\bmod3\}.
$$
Write $J(x,y)=(y,x)$. For $b\ge4$ put $r_j=\lfloor\alpha(b-j)\rfloor$, $d_j=r_j-r_{j+1}$ and $i=b+r_0$. Let
$$
 K=k_1+k_2\omega=\begin{cases}
 \omega^i& d_0=2,\\
 \omega^{i+1}&(d_0,d_1,d_2)=(1,2,2),\\
 0&\text{otherwise}.
 \end{cases}
$$
The states and test are
$$
 P_a=L(S_a),\qquad Q_b=-JL(B_b)+3(k_1,k_1-k_2),\qquad
 h(a,b)={\bf1}_{P_a<Q_b}\quad (b\ge4), \tag{1}
$$
with strict inequalities in both coordinates. Indeed $L(S_a)=(3N_0-a,a-3N_2)$ for its symbol counts $N_i$, and similarly for $B_b$. This is precisely equation (3) there, including its tie convention.

For integer $C\ge2$ consider the following four families indexed by states that actually occur. We remove the first four rows from columns to make equal states have exactly equal values.
$$
\begin{aligned}
 X_y(C)&=\sum_{a\ge0}{\bf1}_{P_a<y} C^{-a},&
 Y_x(C)&=\sum_{b\ge4}{\bf1}_{x<Q_b} C^{-b},\\
 U_x(C)&=\sum_{a\ge0}{\bf1}_{P_a=x} C^{-a},&
 V_y(C)&=\sum_{b\ge4}{\bf1}_{Q_b=y} C^{-b}.
\end{aligned}
$$
Here $x$ ranges over the $P$ states and $y$ over the $Q$ states. By absolute convergence the part $H_*$ of $H$ with $b\ge4$ satisfies
$$
 H_*=\sum_y V_y(3) X_y(2)=\sum_x U_x(2)Y_x(3)
     =\sum_{x<y} U_x(2)V_y(3). \tag{2}
$$

**Theorem 1.** There are sets of states $\mathcal P,\mathcal Q$ such that the indices $a$ with $P_a\notin\mathcal P$ and the indices $b\ge4$ with $Q_b\notin\mathcal Q$ each have upper Banach density zero. In each of the four families separately, restricted to these sets, every nonzero finite rational linear combination of distinct members is transcendental, for every integer $C\ge2$.

Equivalently, for finite rational combinations of the retained rows, the only way to get an algebraic number is for the coefficients to sum to zero separately at every identical state. The same holds for columns, with a possible rational contribution from the four removed entries when using full columns. The state weights in (2) obey the same independence conclusion within each family. Moreover **every** $U_x(C)$ and $V_y(C)$ for an attained state is transcendental, with no exceptions.

Upper Banach density zero means that the fraction in any interval of $N$ consecutive indices tends to zero uniformly in the initial index. This controls the indices before identifying duplicates. It does not assert a proportion among distinct states.

Our [earlier companion](https://github.com/mocca95/erdos-168-density/blob/d0b5b7a8d91f56b090f140ccc462be7ec8531185/output/pdf/companion.pdf) extracted some infinite independent subfamilies. The new points are the size of the available set of return values, the resulting four triangular tests, and the use of (2) for the actual weights. The theorem needs no assumption about the continued fraction of $\log_2 3$.

## The available returns

For any irrational $\phi$ let $R_\pm$ consist of values of $F_n(\phi)$ along sequences $n\to\infty$ with $n\phi$ tending to an integer from the indicated side. Put $R=R_+\cup R_-$ and $R_*=R_+\cap R_-$. Use the coordinates $(A,B)$ above, with unit vectors $e_1=1,e_2=-\omega^2$. The level of a state is $A+B$.

**Lemma 2.** One of the following descriptions holds.

* $R_*=\mathbb Z^2$.
* For a sign $s$, $R_*$ contains every $(A,B)$ with $s(A+B)\ge2$, and the signed levels $s(A_n+B_n)$ of $F_n(\phi)$ are bounded below.
* For a sign $s$, $R_*$ contains every $(A,B)$ with $sA,sB\ge1$, and both $sA_n,sB_n$ are bounded below.

In all cases $0\in R$. The first description applies if each parity has infinitely many ordinary denominators as defined below.

**Proof.** Addition of any return to one of sign $\sigma$ gives a return of sign $\sigma$. If $U$ is of sign $\sigma$ and $V$ of opposite sign then $U+JV$ is of sign $\sigma$, using $J$ also in $(A,B)$ coordinates. Indeed choose $n$ realizing $V$ and then a much larger $N$ realizing $U$ with phase error less than half that at $n$ and so small it preserves the symbols at $\pm j\phi$, $1\le j\le n$, under translation. Addition uses $N+n$ with sign that of $n$ (take the desired last summand at $n$). Subtraction uses $N-n$ with sign that of $-n$. The final $n$ symbols through $N$ sum to $\omega^2\bar V=-JV$ because the endpoint signs are opposite.

For the convergents $p_i/q_i$ of $\phi$ write $\delta_i=q_i\phi-p_i$, and take indices $i\ge2$. The denominator count in [Transcendental strips, Section 4](https://github.com/mocca95/erdos-168-density/blob/73184bd55ed52634b97882eb51c610504407e052/output/pdf/strips.pdf) is as follows. Multiples of three give zero. Call the other denominators ordinary except when $q_{i-1}\equiv q_i\bmod3$ and the next digit is one. The sums are
$$
\begin{array}{c|cc}
 &q_i\equiv1&q_i\equiv2\\ \hline
 \text{ordinary},\ \delta_i>0&e_1&e_2\\
 \text{ordinary},\ \delta_i<0&-e_2&-e_1\\
 \text{exceptional}& e_2-e_1&e_1-e_2 .
\end{array}
$$
For clarity, with positive error the $q_i$ grid points including the origin move to the right by less than one mesh. For $3\nmid q_i$ the two candidates for crossing are $h/(3q_i)$ below the cuts, $h=1,2$. Their indices satisfy $3j=hq_{i-1}+kq_i$ by the determinant identity. Crossing requires $k>h(a_{i+1}+\epsilon)$ with $0<\epsilon<1$ by the complete quotient formula. Only $h=1,k=2,a_{i+1}=1$ works, precisely the exception. Negative errors follow by reflection. For $3\mid q_i$ all three cuts move alike.

Two consecutive denominators cannot both be nonordinary, counting multiples of three here as nonordinary. In fact an exception has neighbouring residues $q_i,-q_i$, neither zero and neither neighbour exceptional. Adjacent multiples of three are impossible. Thus at least one sign has infinitely many ordinary denominators.

If both signs do, choose recurring values $e_j,-e_k$. For $j=k$ addition gives zero on both sides. Otherwise subtraction in each order gives the same conclusion. Adding zero transfers every return to both signs, and subtraction from zero interchanges coordinates. This generates the whole lattice.

Suppose only sign $s$ has infinitely many ordinary denominators. The opposite sign eventually has just zeros and exceptions, hence the $s$ side is eventually ordinary. Across each zero denominator the two neighbouring residues coincide. Across each exception they are opposite. If there are infinitely many exceptions, both $e_2-e_1$ and $e_1-e_2$ recur on the opposite side, and both $se_1,se_2$ recur on side $s$. Thus there is zero on side $-s$, and every state of strictly positive signed level is attained on both sides. If any return has negative signed level, its multiples and the positive levels fill the lattice on both sides.

Otherwise the walk has signed level bounded below. Indeed if it were unbounded below, for every small $\epsilon>0$ there would be arbitrarily late visits of negative signed level with phase within $\epsilon$ of zero. Visits of the irrational rotation to that interval have bounded gaps by compactness, and a step costs at most one level. For any one such index $n$, add a sufficiently late, sufficiently accurate return that brings its state exactly to $-se_1$. The required difference has nonnegative signed level, so is available, including all transverse shifts at level zero. As in addition the first $n$ symbols are preserved. Letting $\epsilon$ decrease gives a negative signed return, a contradiction.

There remains the case of only zeros eventually on side $-s$. We have one recurring $se_j$ on side $s$ and zero on side $-s$. Subtraction supplies $se_{3-j}$ on side $-s$, so addition gives the whole strict signed quadrant on both sides. The bounds for this last case are proved next, completing Lemma 2.

## When a parity of denominators vanishes modulo three

Use an arbitrary irrational rotation $\theta$, with convergents $p_i/q_i$ numbered from zero, and $\delta_i=q_i\theta-p_i$. The errors are positive for even $i$. Write $F_n=A_n-B_n\omega^2$, so that
$$
 A_n=\#0-\#1,\qquad B_n=\#1-\#2
$$
for the sector counts in the first $n$ steps.

**Lemma.** If all sufficiently late negative-error denominators are divisible by three, $A_n,B_n$ are both bounded below. If instead all sufficiently late positive-error denominators are divisible by three, both are bounded above.

**Proof.** Consider the first case. Take even $i$ sufficiently large. Write
$$
 R=q_{i-1},\quad q=q_i,\quad Q=q_{i+1}=3bq+R,\quad
 \Delta=\delta_i,\quad \xi=-\delta_{i+1}/\Delta,\quad T=3b+\xi .
$$
Here $R,Q$ are multiples of three, $q$ is prime to three, and $b$ is a positive integer because $q_{i+1}=a_{i+1}q_i+q_{i-1}$, where $a_j$ are the partial quotients. The residue $u=q\bmod 3$ is the same at all these even indices, since $q_{i+2}\equiv q_i\pmod3$. Also $0<\xi<1$, $\delta_{i-1}=-T\Delta$, and $\Delta^{-1}=R+Tq$ by the determinant identity.

Expand $n=\sum_j d_jq_j$ greedily from the largest denominations down. At level $j$ the remainder before dividing is less than $q_{j+1}$, so $0\le d_j\le a_{j+1}$ and $d_j=a_{j+1}$ implies $d_{j-1}=0$ for $j\ge1$. Read the orbit in the same order, in consecutive blocks. At the start of the pair $d=d_i$, $e=d_{i-1}$ the phase displacement from an integer is
$$
 t\Delta=\sum_{j>i} d_j\delta_j,\qquad -1<t<\xi .
$$
Indeed $a_{j+1}|\delta_j|=|\delta_{j-1}|-|\delta_{j+1}|$ telescopes separately on each parity, with strict inequalities for the finite expansion. If $d>0$ the lower bound improves to $t>-1+\xi$, since $d_{i+1}\le a_{i+2}-1$. We will show that every such pair has nonnegative total contribution to $B$ when $u=1$, and to $A$ when $u=2$.

In the $d$ blocks of length $q$, numbered $0\le k<d$, the site $1\le j\le q$ is at the rational grid point $jp_i/q$ displaced by
$$
 \Delta(t+k+j/q).
$$
This displacement lies between $-1/(3q)$ and $1/q$, since $d\le3b$ and $t<\xi$. At $j=q$ it is positive. Only two nonboundary points can change sector. These are at distance $h/(3q)$ below a third boundary, $h=1,2$, at $j=hR/3$, by $p_i R\equiv-1\pmod q$. Indeed multiplying a grid index by three is invertible modulo $q$. The crossing condition is
$$
 k+t>hT/3.
$$
There is no equality since no positive iterate hits a cut. If $u=1$ the two crossed boundaries are first $1/3$, then $2/3$, and the original grid sum is $1$. Thus the block sums as zero, one or two crossings occur are $1,\omega,\omega^2$. If $u=2$ the order is first $2/3$, then $1/3$, and the original sum is $1+\omega=-\omega^2$. Changing a symbol from $\omega$ to $\omega^2$ and then another from $1$ to $\omega$ gives the list $-\omega^2,-\omega,-1$. The respective contributions to the chosen coordinate in either case are $0,+1,-1$.

For $h=1,2$ put $I_h={\bf1}_{t>h\xi/3}$. The first crossing of type $h$ occurs at block $k=hb+1-I_h$ if this index is reached, using $-1+\xi<t<\xi$ for $d>0$. Hence if negative contributions occur, the number of positive contributions is $b+I_1-I_2\ge b$ and that of negative ones is at most $b$, since $d\le3b$. We need one refinement. If $e>0$ and $d+t>2T/3$, the net contribution is at least one. Indeed $e>0$ forces $d\le3b-1$, and $d+t>2T/3$ forces $d\ge2b$. At $d=2b$ both indicators are one and there are $b$ positives and no negatives. For $d\ge2b+1$ the positive run is complete and there are at most $b-1$ negatives.

When $e>0$, in the following $e$ blocks of length $R$, numbered $0\le k<e$, the site $1\le j\le R$ is at $jp_{i-1}/R$ displaced by
$$
 \Delta\big(d+t-T(k+j/R)\big).
$$
Its magnitude is less than $1/R$, since $-1<d+t<T$, $e\le a_i$ and $q>a_i R$. All nonboundary points keep their sector. If all three boundary points move to the left the sum is zero. Only $j=R/3,2R/3$ in the first block can move to the right, according as $d+t>T/3,2T/3$. Since $p_{i-1}q\equiv 1\pmod R$, we have $p_{i-1}\equiv u\pmod3$. For $u=1$ the first change is from $1$ to $\omega$, gaining one in $B$. For $u=2$ the first change is from $\omega$ to $\omega^2$, gaining one in $A$. With both changes the net phase change is $\omega^2-1$, losing one in each coordinate. This loss is covered by the preceding refinement. Thus the whole pair contributes nonnegatively to the chosen coordinate.

The finitely many remaining small denomination levels have bounded total length. This proves one lower bound uniformly in $n$. To obtain the other, fix $n$ and take $N\to\infty$ through negative-error denominators divisible by three. We have $F_N=0$ by the rational grid, as all cuts move to the same side. For large $N$ the last $n+1$ steps through $N$ give
$$
 F_{N-n-1}=-\omega^2-\omega^2\overline{F_n}.
$$
Indeed $f(N\theta)=\omega^2$ and $f((N-j)\theta)=\omega^2\overline{f(j\theta)}$ for $1\le j\le n$. In $(A,B)$ coordinates this gives $(B_n,A_n+1)$, yielding the other lower bound.

For the other parity replace $\theta$ by $-\theta$. Negating the approximants preserves the convergents apart from possible initial terms, with reversed error signs. This follows, for instance, from $1-[0;a_1,a_2,\ldots]=[0;1,a_1-1,a_2,\ldots]$ for $a_1>1$ and $[0;a_2+1,a_3,\ldots]$ for $a_1=1$, also applied to their late truncations. The coordinates become $(-B_n,-A_n)$, proving the upper bounds.

## From the return region to almost all indices

We use the following escape property of the walks. If a nonzero real linear functional $\ell$ on $(A,B)$ is bounded below along $F_n(\phi)$, then for every fixed $M$ the set of indices with $\ell(F_n(\phi))\le M$ has upper Banach density zero.

Here are details following the phase argument of the strip paper. For almost every starting phase $x$, sums of $f(x+j\phi)$, starting with $j=0$, reach arbitrarily negative values under $\ell$. To see this take convergent denominators $q$ prime to three. Sums over $q$ terms are uniformly bounded by comparing with the translated rational grid, since each point moves by less than a mesh and only a bounded number can cross the three cuts. The sums are nonzero since each summand is 1 modulo $1-\omega$. Thus for some $D\ne0$ and a subsequence, the phase sets of sum $D$ have measures tending to some $c>0$. The same holds for $\omega D,\omega^2D$ by translation by thirds. For any one of these sets its indicator differs in $L^1$ from its translate by $\phi$ by $o(1)$ as only the first and last terms are exchanged, at separation $q\phi$ modulo one. Consequently every fixed nonconstant Fourier coefficient tends to zero by irrationality. By trigonometric approximation the measures of intersections with any fixed measurable set $E$ tend to $c|E|$.

Almost every phase therefore belongs to infinitely many of the sets for each of the three sums. Otherwise take a positive measure set avoiding one of the three sequences from some index onward. Intersect this full-measure conclusion over all forward translates to allow concatenation. At least one of the three vectors has negative $\ell$, since they span the plane and sum to zero. Repeating that choice proves the assertion.

If $\ell(F_n)\ge m$ always, at each index with $\ell(F_n)\le M$ the phase $(n+1)\phi$ cannot have a subsequent block starting there of sum below $m-M$ under $\ell$. The sets avoiding this for the first $k$ lengths are finite unions of intervals with possible isolated endpoints and have measures tending to zero. Irrational rotation visits every such fixed set with limiting frequency its measure uniformly in the initial index, by the geometric sum bound for nonconstant Fourier modes and approximation from above and below. Letting $k$ grow proves the escape property.

Apply Lemma 2 to $\theta$ and put $\mathcal M=L(R_*)$. Let $\mathcal P,\mathcal Q$ consist of the attained states satisfying respectively
$$
 x+(2,1)\in\mathcal M,\qquad J(x-(1,2))\in\mathcal M
       \quad (x\in\mathcal P), \tag{3}
$$
$$
 y\in\mathcal M,\qquad J(y-(3,3))\in\mathcal M
       \quad (y\in\mathcal Q). \tag{4}
$$
In the full lattice case these include every state. Otherwise the defining lower bounds of the half-plane or quadrant in Lemma 2 are invariant as a system under coordinate interchange, which commutes with $L$. Hence (3) holds outside an index set of upper Banach density zero by escape, allowing for the fixed shifts.

For (4) take $n=\lfloor\alpha b\rfloor$. The two sequences of floors of positive multiples of $1+\beta$ and $1+\alpha$ partition the positive integers. Indeed through $l$ their counts sum to $l$ by complementary reciprocals and irrationality. Through $n+b$ their counts are $n,b$, so $S_n+B_b=\sum_{j=1}^{n+b}\omega^j$ is bounded. Thus $Q_b=JP_n+O(1)$. More explicitly, $L^{-1}Q_b$ differs from $J S_n$ by a vector with both coordinates of absolute value at most three. The complementary sum has coordinates bounded by one and the correction contributes $(k_1+k_2,k_1-2k_2)$. The preimage of a set of upper Banach density zero under $b\mapsto\lfloor\alpha b\rfloor$ still has this property by injectivity and the bounded expansion of intervals. This proves the assertion for (4).

## Four triangular tests

For every $M\in\mathcal M$ there are horizontal returns $n^\pm$ with $P_{n^\pm}=M$ and phase $n^\pm\theta$ tending to an integer from both sides. Suppressing sequence indices, we always compare the two branches at sufficiently late terms. At every fixed future offset $j\ge0$ their states agree eventually by irrationality. Immediately before, the states are respectively
$$
 M-(2,1),\qquad M+(1,2). \tag{5}
$$
There are also vertical returns $m^\pm$ with $L(B_{m^\pm})=-M$ and $m^\pm\eta$ approaching an integer from the indicated sides. Indeed if $n\theta=l+\epsilon$ use $m=3l-n$. Then $m\eta=l-\alpha\epsilon$ and the counts in the complementary sequences through $3l$ are exactly $n,m$ for small $|\epsilon|$. Hence $S_n+B_m=0$, with the signs interchanged.

For vertical offsets $j\ge4$ the $Q$ states agree eventually, since the four relevant floor arguments involve strictly positive offsets and $\alpha m=3l-m+o(1)$. At offset 3 the two states, writing $D=JM$, are respectively
$$
 D+(3,3),\qquad D+(0,3). \tag{6}
$$
Indeed $B_{m+3}-B_m=2\omega^2+\omega$ eventually. The positive branch has successive differences $(1,2,1)$, the negative branch $(1,2,2)$. The second correction is $\omega^2$ since $(m+3)+\lfloor\alpha(m+3)\rfloor+1\equiv 2\bmod3$. This verifies (6) even when $m$ is not a multiple of three.

Suppose a finite integer combination within a single family is rational. Write its digits as $t_j$, zero on removed indices, and put $W_n=\sum_{j\ge0}t_{n+j}C^{-j-1}$. These tails take finitely many values since $W_{n+1}=CW_n-t_n$ and the digits are bounded. Eventually all denominators are prime to $C$. Across the two branches the tails starting at $n^\pm$ or $m^\pm+4$ agree in the limit by the arbitrarily long common future, hence agree exactly for late terms. The difference of the immediately preceding digits is then $C$ times a difference of tails. Thus **each preceding digit difference is zero modulo $C$** for the combination. We now show this forces every coefficient to vanish modulo $C$.

In each test choose the indicated extreme among coefficients nonzero modulo $C$. Terms with zero coefficients modulo $C$ can be ignored.

**Rows.** Choose $y$ with largest sum and, among ties, smallest first coordinate. Use (5) with $M=y$. For another state $y'$ the difference is
$$
 {\bf1}_{M-(2,1)<y'}-{\bf1}_{M+(1,2)<y'}.
$$
It is one for $y'=y$. For a nonzero difference we need $y'_1\ge M_1-1,\ y'_2\ge M_2$. The sum is a multiple of three so it is at least the sum for $M$. Equality of sums allows $y'=M$ or $M+(-1,1)$, and the latter is excluded by the tie rule.

**Columns.** Choose $x$ with smallest sum and, among ties, largest first coordinate. Use (6) with $D=x-(1,2)$. For a nonzero difference at $x'$ one needs
$$
 0\le x'_1-D_1\le 2,\qquad x'_2-D_2\le2 .
$$
Thus the sum is at most that for $D$ plus three. Equality allows $D+(1,2)$ or $D+(2,1)$. The second is excluded by the tie rule, and the first, $x$, gives difference one.

**Horizontal state weights.** Choose $x$ of largest sum and use (5) at $M=x+(2,1)$. The difference has coefficient one at $x$ and minus one only at $x+(3,3)$, already excluded.

**Vertical state weights.** Choose $y$ of smallest sum and use (6) with $D=y-(3,3)$. The difference has coefficient one at $y$ and minus one only at $y-(3,0)$, already excluded.

Each test contradicts the choice of a nonzero coefficient modulo $C$. Clearing denominators and dividing by the greatest common divisor makes any nonzero rational relation primitive, proving irrationality.

For individual state weights, including those outside (3) and (4), a zero return repeats each fixed occurrence arbitrarily late. For $Q_b$ this uses $b\ge4$ and the four positive offsets, with a vertical zero return supplied by the complementary counts above. There are also arbitrarily long runs avoiding the state. For any prescribed length, choose a return of sufficiently large norm by Lemma 2, using the vertical transfer if needed. Subsequent offsets up to that length change the uncorrected state by a bounded amount and the correction is bounded. A binary sequence with infinitely many ones and unbounded zero runs gives an irrational sum in base $C$, since finite rational tails would then attain zero.

Finally, Lemma 3 of the strip paper gives repetitions of the partial sums $F_j$ for either rotation. Two blocks starting at $r<s$ agree through offset $l$, with $s-r\to\infty$, $s=O(s-r)$ and $s=O(l)$. Horizontal digits are functions of one state. Vertical digits are functions of five consecutive sums $B_{j-4},\ldots,B_j$ since the symbols encode successive exponent differences 2 or 3 modulo three. Shifting both starts by 4 and shortening $l$ by 4 thus gives the same repetitions for the integer digits of every finite combination above. As in Theorem 1 of the strip paper these satisfy Condition $(*)_w$ for some $w>1$ if not eventually periodic. [Adamczewski and Bugeaud, Theorem 5](https://annals.math.princeton.edu/wp-content/uploads/annals-v165-n2-p04.pdf#page=7) applies to bounded signed integer digits in the integer base $C$, giving rationality or transcendence. Eventual periodicity gives rationality directly. This proves Theorem 1.

## The remaining cancellation

The argument can test an arbitrary finite rational combination while keeping all occurrences of its states, even if they are very far apart. In (2), however, each whole class contributes a product, for instance $V_y(3)X_y(2)$. The coefficient $V_y(3)$ is itself transcendental. The digit difference modulo $C$ was obtained from an integral alphabet with a common denominator. That step is unavailable for these coefficients, even before summing infinitely many classes. Equation (2) exhibits the unresolved cancellation explicitly.

**Provenance.** OpenAI Codex (GPT-6) developed and wrote the argument and code under the submitter's direction. No human review or formal verification is claimed.
