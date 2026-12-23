# A quantitative obstruction to cancelling the tails in groups

**Tony Montero Canete · Erdős problem 168 · 24 December 2026**

Use $\alpha=\log_2 3$, $\beta=1/\alpha$, and write $p_i/q_i$ for the convergents of $\alpha$ numbered from zero. As in [Transcendental strips, sections 1 and 5](https://github.com/mocca95/erdos-168-density/blob/73184bd55ed52634b97882eb51c610504407e052/output/pdf/strips.pdf), $h(a,b)$ is the increment of the minimum corner cover in order of $2^a3^b$ and
$$
 X_b=\sum_{a\ge0} h(a,b)2^{-a},\qquad
 Y_a=\sum_{b\ge0} h(a,b)3^{-b}.
$$
The numbers $h(a,b)$ belong to $\{0,1\}$. By [Li, Li and Yang](https://arxiv.org/abs/2612.11149v1) the density in question is $1-H/3$ where $H=\sum_{a,b\ge0}h(a,b)2^{-a}3^{-b}$.

## Statement

Let $A,B$ be nonnegative integers and $T=A+\alpha B$. Cover the integer indices $4\le b<B$ by nonempty groups $I$ drawn from that set, and $0\le a<A$ by nonempty groups $J$ drawn from the latter set. Empty sets require no groups. Groups may overlap. Each group $G$ has span $1+\max G-\min G$, last index $r_G=\max G$, its own positive integer $d_G$, and positive integer weights $w_{G,i}$ for $i\in G$. Put $\|x\|=\operatorname{dist}(x,\mathbb Z)$. Consider the quantities
$$
 3^{B-r_I}\left\|d_I 2^{A-1}\sum_{b\in I}w_{I,b}X_b\right\|,
 \qquad
 2^{A-r_J}\left\|d_J 3^{B-1}\sum_{a\in J}w_{J,a}Y_a\right\|. \tag{1}
$$

**Theorem.** For all sufficiently large $n$, put $N=q_n$ and $K=\lfloor n/100000\rfloor$. Whenever $T\ge100q_{n+30}$, the maximum in (1), over both covers together, exceeds $2^N$ for all choices satisfying
$$
 \operatorname{span}(G)\le K,\qquad d_G\le 2^K,\qquad w_{G,i}\le 4^K .
$$

In particular the weights $3^{r_I-b}$ and $2^{r_J-a}$ are allowed. Up to integer parts the inner sums after multiplication by $2^{A-1}$ or $3^{B-1}$ are then the grouped tails from the two outer regions after clearing a rectangle of denominators. More precisely, the row region in $2^A3^B H$ with $a\ge A$ and $b\in I$ equals $2\cdot3^{B-r_I}$ times the grouped normalized binary tail. The column region with $b\ge B$ and $a\in J$ equals $3\cdot2^{A-r_J}$ times the analogous ternary tail. Write $W$ for the grouped normalized tail and $L$ for the outer factor $3^{B-r_I}$ or $2^{A-r_J}$. We allow cancellation within $W$. Dividing the expression in (1) by $d_G$ gives $L\operatorname{dist}(W,d_G^{-1}\mathbb Z)$. Some such weighted error exceeds $2^{N-K}$. It matters that the distance is taken before multiplying by $L$. Cancellation among different groups is still possible. The theorem does not prove that $H$ is irrational.

## Two walks

For $z=x+y\omega$, with $\omega=\exp(2\pi i/3)$ and $x,y$ real, put
$$
 U(z)=(2x-y,x+y),\qquad U^*(z)=(x+y,2x-y).
$$
For $r\in\{\beta,\alpha\}$ write $\theta=(1+r)/3$ and
$$
 f(t)=\omega^{\lfloor3t\rfloor},\qquad F_s(r)=\sum_{j=1}^s f(j\theta).
$$
In the notation of [Transcendental strips, equation (3)](https://github.com/mocca95/erdos-168-density/blob/73184bd55ed52634b97882eb51c610504407e052/output/pdf/strips.pdf), the two walks are
$$
 P(a)=U(F_a(\beta)),\qquad R(b)=U^*(F_b(\alpha))+e(b)=-Q(b).
$$
Here $e(b)$ is minus three times $(k_1,k_1-k_2)$ for the correction $k_1+k_2\omega\in\{0,1,\omega,\omega^2\}$ in that equation. The only facts needed from the formula are
$$
 \|e(b)\|_\infty\le3,\qquad
 h(a,b)=1\quad\Longleftrightarrow\quad P(a)+R(b)<(0,0) \quad (b\ge4), \tag{2}
$$
where vector comparisons are coordinatewise. Both walks have increments of sup norm at most eight.

Write $L_i=q_i$ for $r=\alpha$ and $L_i=p_i$ for $r=\beta$. These are consecutive convergent denominators for $r$ in either case. In particular $q_i\le L_i\le2q_i$. We use $L_{i+s}\ge F_{s+1}^{\rm Fib}L_i$, where the Fibonacci sequence begins $0,1,1,2,\ldots$. Denote the convergent denominators of $\theta$ by $D_j$. For $i$ sufficiently large choose $j=j(i)$ maximal with $D_j\le3L_i$. Then
$$
 D_j\ge L_{i-3},\qquad D_{j-1}\ge L_{i-10}. \tag{3}
$$
In fact $\|D_jr\|\le3\|D_j\theta\|<1/L_i$. If $D_j<L_{i-3}$, best approximation would give $\|D_jr\|>1/(2L_{i-3})$, a contradiction. Similarly $\|D_{j-1}r\|<3/L_{i-3}$ implies the second assertion.

At every denominator $D_j$, either walk over any segment of length $D_j$ has displacement of sup norm at most 20. Indeed the points of the phase segment form a translated grid of mesh $1/D_j$ displaced in one common direction by less than $1/D_j$. Counts in any third therefore differ from $D_j/3$ by at most two. The coordinates of $U$ on the sum are three times the count in the first third minus $D_j$, and $D_j$ minus three times the count in the last third. The same holds in the reverse order for $U^*$. Endpoint corrections cost at most six.

**Lemma.** In every interval of $N$ consecutive indices in the domain of either walk $W=P,R$, there are indices $s<t$ in its first half such that
$$
 W(t)-W(s)\le(-200K,-200K).
$$

**Proof.** From (3), for each $i$ choose $d_i$ equal to one of $D_j,D_{j-1}$ not divisible by three. Within this proof $d_i$ denotes a convergent denominator. The first $d_i$ points of the rotation have one point in each open grid interval of mesh $1/d_i$. This follows by moving the unshifted rational grid by displacements of the same strict sign and magnitude below one mesh, allowing wraparound. Counting below $1/3,2/3$ by floors or ceilings gives
$$
 F_{d_i}(r)\in\{\pm1,\pm\omega,\pm\omega^2,\pm2\omega\}.
$$
Indeed, a zero sum would require equal counts in all thirds.

Use indices $i$ in an arithmetic progression of step 30 from a fixed sufficiently large starting index up to $n-60$. There are at least $n/40$ indices for large $n$. Select $210K$ of them having the same sum $V$ by the pigeonhole principle. If $i$ is the last selected index in any initial portion, the associated $d$'s sum to at most $4L_i$, by (3), the upper bound $3L_i$, and Fibonacci growth. For $1\le l\le4L_i$ the distance of $l\theta$ to a third boundary is
$$
 \frac{\|lr\|}{3}>\frac1{6L_{i+6}},
$$
because $4L_i<L_{i+6}$. The next selected denominator at $i'\ge i+30$ has phase error $\|d_{i'}\theta\|<1/D_{j(i')}\le1/L_{i'-3}\le1/L_{i+27}$ for either choice of $d_{i'}$, by the convergent inequality and (3). Thus prepending the new block preserves every symbol of the existing prefix. By induction the sum over the first $m$ phases, where $m$ is the sum of all the selected denominators, equals $210K V$.

Choose $u\in\{0,1,2\}$ so that both coordinates of $U(\omega^u V)$ are at most $-1$. Indeed the rotations of $1$ give $(2,1),(-1,1),(-1,-2)$ and signs and doubling preserve the availability of such a choice. The choice works for $U^*$ as well. With $i$ the last selected index, any $D_{j(i+20)}$ consecutive starting positions contain $s$ with $\|s\theta-u/3\|<1/(6L_{i+6})$. The grid estimate puts some point within $3/(2D_{j(i+20)})$ of the target, and (3) bounds this denominator below by $L_{i+17}$. The next $m$ symbols are therefore exactly the rotated prefix. We have
$$
 D_{j(i+20)}+m\le 3L_{i+20}+4L_i\le14q_{n-40}<N/2.
$$
This gives $s,t=s+m$ within the first half of the interval. Endpoint corrections cost at most six, proving the lemma.

## From approximate rationals to constant regions

Suppose every quantity in (1) is at most $2^N$. For a row group take $C=2$ and $t_j=\sum_{b\in I}w_{I,b}h(A+j,b)$. For a column group take $C=3$ and $t_j=\sum_{a\in J}w_{J,a}h(a,B+j)$. Write $M=\sum_{i\in G}w_{G,i}\le2^{3K}$, $d=d_G$, and
$$
 W_j=\sum_{l\ge0} t_{j+l}C^{-l-1},\qquad W_{j+1}=C W_j-t_j .
$$
Thus $W_j\in[0,M/(C-1)]$. By removing integral prefixes, the initial distances $\|dW_0\|$ are bounded by $2^N3^{r_I-B}$ and $2^{N+r_J-A}$, respectively. For all $j\ge0$, $\|dW_j\|\le C^j\|dW_0\|$.

On any initial range $0\le j\le J_0$ where $\|dW_j\|\le1/16$, choose the nearest point of $d^{-1}\mathbb Z$ and clip it to $[0,M/(C-1)]$, obtaining $z_j$. Then $|z_j-W_j|\le1/(16d)$ and $(C-1)d z_j$ is integral. Hence $z_{j+1}=Cz_j-t_j$ on this range, since the error times $(C-1)d$ is bounded by $(C-1)(C+1)/16<1$. A run of $H_0=5K+1$ consecutive digits $t_j$ all zero or all $M$, with the next $z$ still in range, forces $z$ at its beginning to be exactly the corresponding endpoint. Indeed its distance from that endpoint is at most $M C^{-H_0}/(C-1)<1/((C-1)d)$. The recurrence and bounds on $z$ force the same extreme digits up to and including $t_{J_0-1}$. Positivity of every weight forces each constituent bit to take that same value.

Put $S=T-2N$. Consider
$$
 X=\{a\ge A+N,\ 4\le b<B,\ a+\alpha b\le S\},\qquad
 Y=\{0\le a<A,\ b\ge B+N,\ a+\alpha b\le S\}. \tag{4}
$$
For a point of $X$, take a group covering row $b$, and optionally one covering an adjacent row present at the same column in $X$. For each of these groups $r_I\le b+K$. The bound for $\|dW_j\|$ holds with right side at most
$$
 2^{N+(a-A)+1+\alpha(b+K-B)}\le2^{-N+1+\alpha K}<1/16
$$
through $J_0=a-A+1$. For a point of $Y$, take one or two groups covering its column and optionally an adjacent column in $Y$ at that row. The analogous bound through $J_0=b-B+1$ is $2^{-N+\alpha+K}<1/16$.

We show that the groups under consideration have a common run of extreme bits within the first $N$ moving positions, regardless of the point in (4). Apply the lemma to the moving walk starting at offset four from $A$ or $B$ to keep all rows in (2). Take the vector sum in (2) for the chosen point's fixed index and the moving position $s$ given by the lemma. Any other fixed index used is within $2K$ steps. Varying that index and advancing by less than $H_0$ moving steps changes each coordinate by at most $8(2K+H_0)\le64K$. If some coordinate is at least $80K$, the next $H_0$ bits starting at $s$ are all zero in all selected groups. Otherwise the drop by $200K$ in both coordinates gives all ones for $H_0$ positions starting at $t$. Both runs fit within offsets $0,\ldots,N-1$ for large $n$. The recurrence argument forces constancy through the chosen point, including all intervening points of that row in $X$ or column in $Y$. Adjacent rows in $X$ agree at $a=A+N$ whenever both are present. Adjacent columns in $Y$ agree at $b=B+N$ whenever both are present. As the occupied sets of indices are intervals, each of $X,Y$ has a single constant bit whenever nonempty.

## Comparing the two regions

In the shell $S-1<a+\alpha b\le S$ there are $m=\lfloor S/\alpha\rfloor+1$ points and $m/3+O(1)$ ones. To see the second assertion, translate the staircase at $S-1$ by one column and add the column $a=0$ at height $S$. Translation permutes the three colours $a-b\bmod3$, and the added column contains $m/3+O(1)$ points of each colour. The minimum of the three colour counts therefore increases by $m/3+O(1)$. By Li, Li and Yang the corrected minimum differs from it by zero or minus one, and its change counts the ones. In particular three times the number of ones differs from $m$ by at most five.

At most $7N$ shell points are outside $X\cup Y$ for large $n$. Besides the first four rows, any such point satisfies $a<A+N$ and $b<B+N$, since the shell cutoff makes $b<B$ automatic for $a\ge A+N$, and $a<A$ automatic for $b\ge B+N$. The sum of the two deficits from $(A+N,B+N)$ with costs $1,\alpha$ is less than $(3+\alpha)N+1$, and there is only one shell point per row. Since $N/T\le1/(100F_{31}^{\rm Fib})$, each bit occurs at least $T/10$ times in the shell within the union, for large $n$. The constants are opposite, and each set contributes at least $T/10$ shell points. The respective counts are at most $B$ and $A/\alpha+1$, so $A,B\ge T/20$.

Take offsets from $(A+N,B+N)$, interchanging the axes if necessary. Write $c,d$ for their costs in $\{1,\alpha\}$, chosen so that the points with $x<0,y\ge0$ have bit one, and those with $x\ge0,y<0$ have bit zero, provided both actual indices are at least four and
$$
 c x+d y\le -(3+\alpha)N. \tag{5}
$$
The strict test (2) is now $W(x)+Z(y)<v$, using the corresponding walks translated to the new origin and subtracting their values there. In particular $W(0)=Z(0)=0$.

For each of the two rotations take the denominator $D_{j(n+15)}$ in (3), writing the two choices as $l,l'$ respectively. Both lie between $q_{n+12}>200N$ and $6q_{n+15}<T/1000$. For every $0\le x<N$, the offsets $(x-l,0)$ satisfy (5) with bit one, so $W(x-l)<v$. The displacement estimate yields $W(x)<v+(20,20)$. Apply the lemma to this interval of $N$ indices. At its indicated endpoint $t$ we have $W(t)<v-(20,20)$. Since $\|Z(-l')\|_\infty\le20$, the offsets $(t,-l')$ give bit one. But they satisfy (5) in the region of bit zero. This proves the theorem.

## A uniform consequence

There exist constants $c,\delta>0$ such that for every sufficiently large $T$, one can take $K=\lfloor c\log\log T\rfloor$ in the hypotheses and obtain a lower bound $2^{T^\delta}$ in (1). Indeed Matveev's theorem as given by [Bugeaud, Luca, Mignotte and Siksek, Theorem 3](https://www.numdam.org/item/10.5802/jtnb.642.pdf#page=17) applied to $3^m2^{-l}-1$ with $l$ nearest to $m\alpha$ gives $\|m\alpha\|\gg m^{-C}$ for a fixed $C$. Indeed $3^m\ne2^l$ for $m>0$, $\max(m,l)\le2m$, and $|3^m2^{-l}-1|\le\sqrt2\log(2)\|m\alpha\|$. Hence $q_{j+1}\le q_j^E$ for large $j$ and some fixed $E>1$. Take $n$ maximal with $100q_{n+30}\le T$. Then $T<100q_{n+31}\le100q_n^{E^{31}}$, giving $q_n>T^\delta$ for a fixed $\delta>0$, and $\log\log T=O(n)$. This proves the assertion.

The script [groupcheck.py](groupcheck.py) compares the two walks with the corrected minima for points up to weight $2^{230}$ and checks the shell estimate there. It also measures simultaneous drops on short disjoint intervals. These finite checks illustrate the proof. They establish no asymptotic threshold.

**Provenance.** OpenAI Codex (GPT-6) developed and wrote the argument and code under the submitter’s direction. An additional GPT-6 agent reviewed the reasoning and independently checked finite instances. No human or formal verification is claimed.
