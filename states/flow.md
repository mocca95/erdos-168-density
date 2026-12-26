# A sharp propagation constraint for carries in Erdős problem 168

**Tony Montero Canete · 26 December 2026**

## The full series and its integer carries

Let $h(a,b)$ be the increase in the minimum number of points meeting every lattice corner $\{(x,y),(x+1,y),(x,y+1)\}$ when $(a,b)$ enters the nonnegative lattice in order of $2^a3^b$. By [Li, Li and Yang](https://arxiv.org/abs/2612.11149v1) the density in [problem 168](https://erdosproblemaday.com/problem/168) is $1-H/3$, where
$$
 H=\sum_{a,b\ge0} h(a,b)2^{-a}3^{-b}.
$$
For either orientation write $(c,e,w)=(2,3,h)$ or $(3,2,h^\top)$, put $\lambda=\log_c e$, and call $w(i,\cdot)$ a column in that orientation. Extend arrays by zero at negative indices. A carry representation with integers $d\ge1,m$ consists of bounded integer arrays $A,B$ satisfying
$$
 d w(i,j)-m {\bf1}_{i=j=0}
 =cA(i-1,j)-A(i,j)+eB(i,j-1)-B(i,j). \tag{1}
$$
This allows signed cancellation between both directions, with no restriction on the sizes of the bounds. Reversing orientation just transposes the arrays and exchanges their roles.

**Theorem.** A representation exists precisely when $dH=m$. For every representation, in each orientation, there is an integer $C>0$ with the following property. For every $j>C$ and every integer $R\ge0$ there are arbitrarily late pairs $i<i'$ such that
$$
 \begin{aligned}
 w(i+u,\cdot)&=w(i'+u,\cdot) &&(-R\le u\le \lfloor\lambda j\rfloor),\\
 A(i,v)&\ne A(i',v) &&\text{for some } j-C\le v\le j+C .
 \end{aligned} \tag{2}
$$
Consider a rule determining $A(i,v)$ from full input columns at offsets $-r(v),\ldots,s(v)$. In every band $[j-C,j+C]$ with $j>C$, some $v$ must have $s(v)>\lfloor\lambda j\rfloor$, hence $s(v)\ge\lambda v-O(1)$. Indeed take $R$ equal to the maximum of the past radii on the band. Here the rule may depend on $v$, and the past radius $r(v)$ is arbitrary. The leading constant is sharp. If $dH=m$, for either chosen orientation there is a representation with $r(v)=0$ and $s(v)=\lfloor\lambda v\rfloor$. This sharpness statement concerns the chosen direction separately.

Moreover, for every fixed radius $r$ there is a single input pattern of $2r+1$ entire columns whose occurrences have infinitely many different central carry columns $A(i,\cdot)$. In fact this holds for every pattern in the backward ray described below. Even a machine with finitely many internal states, allowed an arbitrary past to choose its state and a fixed finite window of full columns to emit its output column, cannot give such a representation. The theorem leaves open whether $H$ is rational.

## Representation and the upper bound

Summing (1) with weights $c^{-i}e^{-j}$ gives $dH=m$ by absolute convergence. Write
$$
 T_n=\sum_{a,b\ge0} c^{-a}e^{-b} w(n+a,b),\qquad
 q_i=\sum_{j\ge0} e^{-j}A(i,j).
$$
Summing first over $j$, then over columns strictly after $i$, gives
$$
 q_i=d T_{i+1}/c. \tag{3}
$$
Conversely suppose $dH=m$ and prescribe $q_i$ by (3). For $j\ge0$ round to the nearest integer, with a fixed rule for ties,
$$
 p_{ij}=\operatorname{round}\left(
 d e^j\sum_{1\le a\le \lfloor\lambda j\rfloor,\ 0\le b\le j}
 c^{-a} e^{-b}w(i+a,b)\right).
$$
Then $p_{ij}=e^jq_i+O(d)$ uniformly by the two geometric tails and $e^jc^{-\lfloor\lambda j\rfloor}<c$. Put $A(i,j)=p_{ij}-e p_{i,j-1}$ with $p_{i,-1}=0$. This bounded integer array has the required window and its weighted sum is $q_i$ by telescoping. Set
$$
 D(i,j)=d w(i,j)-m{\bf1}_{i=j=0}-cA(i-1,j)+A(i,j).
$$
For each $i$, $\sum_{j\ge0}e^{-j}D(i,j)=0$ by (3) and $dH=m$ at the origin. Hence
$$
 B(i,j)=-\sum_{k=0}^j e^{j-k}D(i,k)
       =\sum_{k>j} e^{j-k}D(i,k)
$$
is integral by the first expression, bounded by the second and solves (1).

## Matching columns and a separation in both directions

Use the construction in [A reflected pair, section 3](https://github.com/mocca95/erdos-168-density/blob/76ecb037848dc08fd60943a113ef8e318b2927a1/tails/returns.md), which works for any irrational angle. Put $\omega=\exp(2\pi i/3)$, $E=1-\omega^2$, $\theta=(1+1/\lambda)/3$, $F_k=\sum_{l=1}^k\omega^{\lfloor3l\theta\rfloor}$ and $F_0=0$. Along unbounded lengths $L$ one gets $L+5<n<m'$ with
$$
 F_{n-u}=F_{m'-u}\quad(1\le u\le L),\qquad
 F_{n+u}=F_u,\quad F_{m'+u}=F_u-sE\quad(0\le u\le L).
$$
Here $n\theta$ and $m'\theta$ approach integers from sides $s$ and $-s$, respectively, on a subsequence with fixed $s\in\{1,-1\}$. By the [strip formula, section 3](https://github.com/mocca95/erdos-168-density/blob/73184bd55ed52634b97882eb51c610504407e052/strips/strips.tex), $F_{k-4},\ldots,F_k$ determine the entire column at $k\ge5$ in either orientation. Thus
$$
 w(n-u,\cdot)=w(m'-u,\cdot)\quad(1\le u\le L-4).
$$

For all sufficiently late pairs in either orientation,
$$
 T_{m'}-T_n>1/32. \tag{4}
$$
Here is a short check including the low rows. Always use the original coordinates $0\le a<8$, $0\le b<5$ as offsets from the two starts, shifting just the moving coordinate. For $(a,b)$ count the staircase through that point in the three relative colours $x-y-a+b\pmod3$, obtaining a triple $v$. At the second start add $-s$ to coordinate zero, at the first make no change. This follows from equation (1) of the strip paper, since $E$ has residue zero modulo $1-\omega$ and $\bar E/(1-\omega)=-\omega E/(1-\omega)=1$. For the four reduced lengths use
$$
 l_i=1+\lfloor\alpha(b-i)\rfloor,\qquad \alpha=\log_2 3,
$$
with one adjustment in the transposed orientation. At $b=i$ subtract one if the sign of that start is negative, since $\alpha n$ and $\alpha m'$ approach multiples of three from their indicated sides, using $F_n,F_{m'}\equiv0\pmod{1-\omega}$. Apply the following correction to the triple. If $l_0-l_1=2$ subtract one at colour $l_0-1+b$. Otherwise if successive differences are $(1,2,2)$ subtract one at colour $l_0+b$. The digit is the corrected minimum minus the corresponding minimum before insertion, where before correcting the latter triple one subtracts one from $v_0$ and, only in the original orientation with $b<4$, also one from $l_b$.

For each sign the eight differences on row $b$, weighted by $2^{7-a}$ and summed, give the same five entries in both orientations. In order $b=0,\ldots,4$ they are
$$
 \begin{aligned}
 s=+1:&\quad 0,-3,63,24,119,\\
 s=-1:&\quad 0,128,-192,-64,-128.
 \end{aligned}
$$
Thus the two sums on the box are $677/10368$ and $1408/10368$. The discarded absolute error is at most $3\cdot2^{-8}+3^{-4}$, proving (4). The finite calculation uses only fixed offsets once the starts approach their limits, and is reproduced by [flowcheck.py](flowcheck.py).

## Forcing disagreements in every band

Given $j$ and $R$ take $t=\lfloor\lambda j\rfloor$ and any late pair with $L\ge t+R+5$. Set $i=n-t-1$, $i'=m'-t-1$. The stated columns agree. By (3), the matching $t$ columns after $i,i'$ and (4),
$$
 q_{i'}-q_i=d c^{-t-1}(T_{m'}-T_n),\qquad
 \frac{d}{32c}<e^j(q_{i'}-q_i)\le3d .
$$
Here $0\le T_k\le3$. If $|A|\le M$ choose $C$ so that
$$
 \frac{2M e^{-C}}{e-1}<\frac{d}{32c},\qquad e^{C+1}>4d.
$$
Agreement on the indicated band would place the scaled difference within $2M e^{-C}/(e-1)$ of a multiple of $e^{C+1}$, by summing the earlier integer digits and bounding the later ones. This is impossible and proves (2).

## One pattern with arbitrarily many outputs

Write $z_+=1,z_-=\omega^2$, $\tau Z=\omega^2\overline Z$. For fixed $t\ge0$ the state at $n-1-t$ eventually equals
$$
 U_t=-z_s-\tau F_t .
$$
This is reflection of the last $t+1$ symbols at $n$. Thus the limiting columns indexed backwards by $t\ge0$ are determined by $U_t,\ldots,U_{t+4}$. Fix any radius $r$ and centre $t_0\ge r$ on this ray. Its pattern recurs at infinitely many offsets $t=t_0+u$, since arbitrarily large $u$ have $F_u=0$ and $u\theta$ arbitrarily close to an integer. Indeed $F_{u+l}=F_l$ then holds simultaneously for $0\le l\le t_0+r+4$.

Choose $k$ distinct such offsets $t$ and one sufficiently late pair so all $2k$ windows at $n-1-t,m'-1-t$ have that same pattern. By (3) the corresponding differences of $q$ are $C_0 c^{-t}$ for the same nonzero $C_0=d(T_{m'}-T_n)/c$. They require at least $k+1$ distinct $q$ values. Form a graph with these values as vertices and the $k$ pairs as edges. There are no loops or parallel edges, and any cycle would give a signed sum of distinct powers $c^{-t}$ equal to zero. The largest term exceeds the sum of all the smaller terms in any finite collection. Thus the graph is a forest. By (3) the values distinguish whole carry columns, proving the last assertion.

**Provenance.** OpenAI Codex (GPT-6) developed and wrote this argument and code under the submitter’s direction.
