# Upper convergents with coordinate sum divisible by three

**Tony Montero Canete · Supplement on Erdős problem 168 · 24 December 2026**

This supplement concerns the full density. It extends the comparison-order approach to a congruence class excluded by the periodicity argument in [Rational approximations](../output/pdf/paper.pdf) and [First inversions](../output/pdf/swaps.pdf). A related separation argument for nonzero residue of the approximating pair and zero residue of the first inversion appears in [Rusakiewicz Serna, FJ3H84](https://erdosproblemaday.com/submission/fj3h84).

Throughout, $N_j$ counts points of colour $a-b\equiv j$ modulo three in the prefix in question, $\gamma$ is the correction vector in Section 2 of [First inversions](../output/pdf/swaps.pdf), and $g=\min_j(N_j-\gamma_j)$. Use $h$ for the increments of $g$ in the true order, so $\rho=1-\frac13\sum_{a,b\ge0} h(a,b)2^{-a}3^{-b}$ by [Li, Li and Yang](https://arxiv.org/abs/2612.11149v1). The comparison value substitutes the corresponding increments in the rational order. The subscript $i$ denotes the convergent index starting at zero, with partial quotients $a_i$.

Let $U=(u,v)$ be an upper convergent of $\alpha=\log_2 3$, $u+v=0\pmod3$, and let $V=(p,q)=tU+U_0$ be its successor, where $U_0=(u_0,v_0)$ is its predecessor. Let $R_U$ be the comparison value using the order $(va+ub,-b)$ and the same corrected minimum as in Li, Li and Yang. Write $T=(p+q)\bmod3=u\bmod3\in\{1,2\}$, by $uq-pv=1$. Assume $3/2<u/v<5/3$, $v\ge5$.

At the strict cut before $(a,b)$ in this order let $c=a-b$, $C_j=N_j-\gamma_j$, and put
$$
 d_h=3(C_{c+h}-C_c)+[c=0]-[c+h=0],\qquad (A,B)=(d_T,d_{-T}),
$$
reducing colour subscripts and bracketed tests modulo three. Let $M$ be the maximum of $1,|A|,|B|,|A-B|$ over the two rectangles
$$
 0\le a<u,\quad 4\le b<v+4,\qquad
 5\le a<u+5,\quad 0\le b<4.
$$

**Claim.** If $t\ge 5M/3+20$, then for all sufficiently late such convergents
$$
 \operatorname{sgn}(\rho-R_U)=(-1)^T,\qquad
 |\rho-R_U|\ll (1+p)^4 2^{-(3t-M-2)u/2}.
$$
Infinitely many such convergents imply irrationality. For any fixed $\epsilon>0$, infinitely many with $t\ge(5/3+\epsilon)M+20$ imply transcendence. In particular it suffices to have unbounded ratios
$$
 \frac{a_{i+1}}{1+i+\sum_{0\le j<i,\ 3\mid p_j+q_j}a_{j+1}}
$$
at odd indices $i$ with $3\mid p_i+q_i$. This last assertion also follows by the elementary Liouville argument.

## Drift and denominator

Let $\omega=\exp(2\pi i/3)$. Omit the correction temporarily. The complex number
$$
 d_1\omega+d_2\omega^2=3\omega^{-c}\left(\sum_j C_j\omega^j-1/3\right)
$$
records the two integers in a basis. For a unit step to column $a\ge1$ it changes by $-(1-\omega)\omega^{-a+2H}$ with $H=1+\lfloor va/u\rfloor$. For a unit step to row $b\ge1$ it changes by $-(1-\omega^2)\omega^{K-2b}$ with $K=\lceil ub/v\rceil$. Indeed translate the preceding strict prefix and add the new column or row, summing its colours by a geometric series. The constant $-1/3$ cancels the phase change of the constant term from that series.

The changes are periodic with periods $u,v$. Summing the phases over each period amounts to summing $\omega^2\omega^{-\lfloor3r/u\rfloor}$ and $\omega^{\lceil3r/v\rceil}$ over $0\le r<u$, respectively $0\le r<v$, since $(u+v)/3$ is coprime to both. Counting thirds gives the following drifts for $(d_1,d_2)$.

|$u\bmod3$|step $u$ horizontally|step $v$ vertically|
|---|---|---|
|1|$(-1,-2)$|$(2,1)$|
|2|$(-2,-1)$|$(1,2)$|

For $b\ge4$ the correction relative to $c$ depends only on $b$ and is periodic in $b$ with period $v$. For $b<4$, $a\ge5$ it is constant on each row. This proves that a base $(A,B)$ in the bulk rectangle becomes
$$
 (A+2i-j,B+i-2j)
$$
after $j$ horizontal steps of $u$ and $i$ vertical steps of $v$.

An increment in the bulk equals one precisely when both entries are at least 2. Thus for each $j\ge0$ it is the indicator of
$$
 i\ge N(j)=\max(0,\lceil(j+2-A)/2\rceil,2j+2-B).
$$
For $j\ge J=\max(0,\lceil(B-2)/2\rceil,\lceil(2B-A-2)/3\rceil)$ the last term attains the maximum. Here $J\le M$ and $N(j)\le N(J)\le M+2$ for $j\le J$. For the last bound substitute each candidate for $J$ and use $B-2A\le2M$.

With $x=3^{-v}$, $y=2^{-u}$, the sum on this residue class, apart from its base weight, is
$$
 \frac1{1-x}\left(\sum_{0\le j<J} x^{N(j)} y^j+
 \frac{x^{N(J)} y^J}{1-x^2y}\right).
$$
On the edge rows $0\le b<4$, $a\ge5$ the point changes the corrected vector by $0,e_{c-1},e_c,e_c+e_{c-1}$ respectively, as follows by inserting it in the four lengths. After $M+2$ horizontal steps both $B$ and $B-A$ are at most $-2$, since each decreases by at least one per step. Hence the unique minimum is at $c-T$ and the increment is constant per row independently of the starting residue. Hence
$$
 D R_U\in\mathbb Z,\quad
 D=2^{(M+3)u+5}3^{(M+3)v+5}(3^v-1)(2^u3^{2v}-1),
 \qquad \log_2 D\le(2M+10)u+13.
$$

## Strict separation by the low rows

Decrease the slope from $u/v$ towards $\alpha$. Each inversion has vector $(l,-m)$ where
$$
 (l,m)=kV+jU,\qquad k,j\ge1
$$
by unimodularity. At a crossing resolve simultaneous ties by adjacent swaps. In a swap of $X=(l+a,b)$ and $Y=(a,m+b)$ the change of the comparison value is
$$
 \frac13 (w_Y-w_X)\Delta,\quad
 w_{(a,b)}=2^{-a}3^{-b},\qquad
 \Delta=g(X,Y)-g(X)-g(Y)+g(\varnothing)
$$
with the same preceding set for the four evaluations. Here $w_Y>w_X$. A single insertion changes the corrected minimum by an integer between $-1$ and $2$, so $|\Delta|\le3$. These manipulations are justified termwise since each point changes positions with only finitely many others and the sum of absolute contributions converges. In fact for $L=l+a+\alpha b$ one has $0<l-\alpha m\le m(u/v-\alpha)<L/(vq)$, and the number of ordered pairs in $n\le L<n+1$ is $O((1+n)^4)$. Therefore the total cost of $L\ge H$ is $O((1+p)^4 2^{-H})$ for $0\le H\le2p$, by summing a geometric tail and using $p/q<2$.

Now restrict to $L<2p$. Then $k=1$, $a<p$ and $b<q$, so the vector is primitive and the pair is an isolated tie at its crossing. All such vectors $V+jU$ do invert because $V+U$ is above $\alpha$. Their slopes increase with $j$. For clarity use $c$ for the colour of $Y$, so $X$ has colour $c+T$.

Before this pair crosses, the strict prefix at $Y$ has lost exactly $n=\lfloor b/v\rfloor$ points from the prefix for the order $U$. Indeed $Y$ cannot be a horizontal endpoint since $a<p$, and its second coordinate $q+jv+b$ is below $2q$ since $ju+\alpha b<p<\alpha q$. The earlier crossings at $Y$ are precisely with vectors $V+hU$ for $j<h\le j+n$. Each removes a point of colour $c+T$. Changing the correction alters $A$ by at most 6. Write
$$
 i=t+j+\lfloor(v_0+b-4)/v\rfloor,\qquad d=\lfloor a/u\rfloor .
$$
Thus the strict prefix just before $Y$, including $X$, has
$$
 A\ge -M+2i-d-3n-6\ge t-M+3j-9.
$$
Here $i\ge t+j+n-1$ and $d+n\le t+1-j$, the latter from $a/u+\alpha b/u<p/u-j$ and $b/v-\alpha b/u<1/(uv)$. Hence the competitor of colour $c+T$ remains strictly above the count of $c$ both with and without $X$.

The $Y$-increment is the indicator that $c$ is the unique minimum. Only $b=1,3$ can change it, by the low-row insertion table. In both of those rows $X$ adds one to the count of $c-T$ if $T=2$, or to the count of $c$ if $T=1$, with a possible additional increase of the irrelevant count of $c+T$. Thus all nonzero contributions in this range have sign $(-1)^T$.

Moreover $n=0$ on these two rows. With $B_0$ the base value for $Y$, the value after $X$ is $B=B_0+i-2d$. A nonzero change requires $2\le B\le4$ if $T=2$ or $-1\le B\le1$ if $T=1$. Since $i\ge t$, we get $d\ge(t-M-4)/2$, hence $L\ge (3t-M-2)u/2$. This proves the claimed upper bound.

For an actual nonzero change choose $b=1$, $j=2$, $a=du$ with $d$ to be selected. Now $t+1\le i\le t+2$. The base value $B_0$ is independent of $d$. Choose $d$ so $B_0+i-2d$ belongs to $\{2,3\}$ for $T=2$ or $\{-1,0\}$ for $T=1$. This is possible with $0\le d\le(t+M+3)/2$ by parity. These tests are sufficient, as the bracket offsets have magnitude at most one. For this choice
$$
 L\le(3t+M+10)u/2,\qquad 2p-L\ge(t-M-10)u/2\ge tu/5.
$$
Also $l-\alpha m=2(u-\alpha v)-(\alpha q-p)>u-\alpha v>1/(q+v)$ by consecutive convergent estimates. Thus the contribution has absolute value at least $(\log 2)2^{-L}/(3(q+v))$, dominating the entire tail $L\ge2p$. This proves the sign without a lower bound theorem for logarithms.

## Arithmetic and a simpler sufficient condition

The error times $D$ tends to zero since the exponential saving is at least $(3t-5M-22)u/2\ge19u$. If $t\le4M+40$ then $p=O(u^2)$ as the unit changes give $M=O(u)$, and otherwise the saving is a positive fraction of $tu$. This proves irrationality under the stated recurrence.

If $t\ge(5/3+\epsilon)M+20$ then the saving is a fixed positive fraction of $tu$. To invoke the Subspace Theorem argument of [Section 4 of the original paper](../output/pdf/paper.pdf), using [Bilu, Theorem 2.3](https://arxiv.org/pdf/0907.2098), put $D=D_0(X-1)(Y-1)$ with $X=3^v$, $Y=2^u3^{2v}$, and use the five integer coordinates $D_0XY,D_0X,D_0Y,D_0,DR_U$. The first four are $\{2,3\}$-units. A rational relation on an infinite subsequence, divided by $D_0XY$, first forces the leading and last coefficients to vanish if $\rho$ is algebraic irrational. Then $Y/X\to\infty$ and $X\to\infty$ force the rest to vanish. The norm is at most $2^{O(tu)}$, giving the required contradiction.

Finally $M\ll1+i+\sum_{j<i,\ z_j=0} a_{j+1}$, where $z_j=p_j+q_j\bmod3$. Here is a proof to avoid a dependence on large nonresonant digits. For $L=(h,k)$ put
$$
 G_L=\sum_{n=0}^{k-1}\omega^{\lfloor n(h+k)/k\rfloor},\qquad
 f_L(z)=G_L+\omega^{h+k}z.
$$
Let $P_L$ contain all the prefix sums, including zero and $G_L$, and take $G_{(1,0)}=0$. For ordered neighbours $L<H$, concatenation gives $P_{L+H}=P_L\cup f_L(P_H)$ and $f_{L+H}=f_L\circ f_H$. The Bézout identity in [First inversions, Section 4](../output/pdf/swaps.pdf) gives
$$
 |(1-\omega^{z_H})G_L-(1-\omega^{z_L})G_H|=\sqrt3.
$$
Thus nonresonant neighbours have rotation centres at distance $1/\sqrt3$. If one is resonant, its map is translation by a unit. For a nonresonant neighbour with centre $c$, the other map moves $c$ by exactly one.

In a run of $a_{j+1}$ mediants keeping the pivot $L_j$ fixed, centre the two prefix sets at the pivot's centre if nonresonant, otherwise at the other neighbour's centre. In the first case $f_{L_j}$ is a rotation fixing this centre, and the new prefix sets are copies of old ones acted on by powers of this rotation and at most one outside application of the other isometry. The radius increases by at most one, uniformly in the length of the run. The next chosen centre differs by at most one. In the second case the pivot is a unit translation and the other map fixes the centre. The radius increases by at most $a_{j+1}$, and the new nonresonant centre has moved by at most $a_{j+1}/\sqrt3$ by the affine composition formula. Starting with $(0,1),(1,0)$ and including zero among the prefixes proves the asserted bound on all prefix norms. Apply it both to $u/v$ and to $v/u$ by interchanging coordinates and inserting an initial zero digit. The phase sums of the unit changes above are conjugated or rotated prefixes, up to a bounded number of endpoint terms. The correction stays bounded. This proves the estimate for $M$. If the displayed ratios are unbounded, a subsequence has $t/M\to\infty$ and the strict, nonzero approximation contradicts Liouville's rational approximation lower bound for every fixed algebraic degree.

No such recurrence is established here.

## A concrete index and sharper tests

The checks can be decoupled. For the proof of strict separation it suffices to have $t\ge M+20$ and $(t-M-10)u/2\gg\log p$ with the ratio to $\log p$ going to infinity. In the upper bound replace $M$ by $E$ if the bulk $B_0$ is at least $-E$ on the two rows with $b\equiv v_0+1,v_0+3\pmod v$. This is because $n=0$ on every relevant crossing. In the denominator, replace the horizontal $(M+3)$ by $\max(J_{\max}+1,M_{\rm edge}+3)$ and the vertical $(M+3)$ by $\max N(J)+1$, where $M_{\rm edge}$ is the maximum over the edge rectangle alone.

At **index 229** the script [check229.py](check229.py) obtains $t=964$, $u\equiv1$, $2^{380}<u<2^{381}$, and the following enclosures:
$$
 M\le753,\quad M_{\rm edge}\le425,\quad E\le378,\quad -750\le B\le752,\quad 2B-A\le1126,\quad 2A-B\ge-1124.
$$
Hence $J\le375$ and $N(J)\le752$. The denominator has $\log_2D\le1185u+13$ and all nonzero terms have $L\ge1256u$. The witness has $L\le1827.5u$ and the uncontrolled tail starts at $2p\ge1928u$. To make the constants explicit use at most $(n+2)^4$ quadruples for $n\le L<n+1$ and bound each term by $2^{-n(1-1/(vq))}$. For $n_0=1256u$ or $2p$ the consecutive ratio of this majorant is below $3/4$, and $n_0/(vq)<1$, so the bound is $8(n_0+2)^4 2^{-n_0}$. It follows that $\rho<R_U$ and that this single convergent forces a rational denominator above $2^{70u}$. This example demonstrates the method in the formerly excluded class, and does not improve the magnitude of the existing record.

For the script, each linear form $x d_1+y d_2$ on the strict uncorrected vector starts at $x+y$. The horizontal step to $a$ is the form applied to $(-1,-2),(-1,1),(2,1)$ according to $\lfloor a(u+v)/u\rfloor\bmod3$. The vertical step to $b$ is the same form on $(-2,-1),(1,-1),(1,2)$ according to $(\lceil b(u+v)/v\rceil-1)\bmod3$, agreeing with the floor at nonmultiples of $v$. Each list of extrema is obtained by concatenation of the lower mechanical words as above. Track the sum, minimum and maximum of prefix sums for three cyclically rotated versions of the form's values. To use the prefix starting at 1 rather than 0 subtract the term at 0. For the two relevant rows use the prefix at the predecessor $U_0$ through $v_0-1$, valid by the determinant-one grid, and append the required individual terms. The correction contributes one of $0,3(x+y),-3x,-3y$.

The stored extrema give enclosures. Subtracting the initial term while keeping the empty prefix may widen those intervals. The example uses the separate bounds for the edge and the two relevant rows. The coarser sufficient condition involving only $M$ is not invoked for index 229.

**Provenance.** OpenAI Codex (GPT-6) developed and checked the argument and code under the submitter’s direction. An additional GPT-6 agent reviewed the argument and independently checked the numerical bounds. No human or formal verification is claimed.
