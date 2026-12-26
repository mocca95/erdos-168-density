# A finite sign theorem in the mixed case

**Tony Montero Canete · Erdős problem 168 · 26 December 2026**

## Statement

Use the notation of the accompanying [Two families of inversions](https://github.com/mocca95/erdos-168-density/blob/main/states/two.md), including the correction of [Li, Li and Yang](https://arxiv.org/abs/2612.11149v1). Here we consider the case $z_V\ne0$, $z_F=1$, where $V=(p,q)$ is a convergent of $\alpha=\log_2 3$, $W$ its successor and $F=V+W=(P,Q)$. In this case $J=G_F$ is a rational integer by reflection and $P\equiv1-J\bmod3$. It can be computed without enumerating the $Q$ points by the addition rule there.

**Theorem.** For all sufficiently late such indices with $-154\le J\le99$, the sign of $\rho-R$ is negative if $J\le0$ and positive if $J\ge1$. Infinitely many of these indices with next partial quotient $k\ge5$ would imply transcendence of $\rho$.

The proof is computer assisted. The file [mixed.py](mixed.py) uses integers and rational numbers only. The finite interval refers to $J$, independently of the size of the convergent. There is no claim that $J$ stays in this interval or that the recurrence holds.

## Reduction to first crossings

Keep only swaps belonging to $F$ with offsets $a,b\ge0$ and $a+\alpha b<p$. The rest have $L\ge P+p$ by the unimodular basis argument of the companion paper. The swap sum (1) and the tail estimate there give
$$
 \rho-R=c_P S+O((1+P)^4 2^{-P-p}),\qquad
 S=\sum_{a+\alpha b<p}2^{-a}3^{-b}\Delta(a,b).
$$
Here $c_P\gg 2^{-P}q^{-C'}$ for a fixed $C'>0$ and $P$ is polynomially bounded in $q$. It suffices to separate $S$ from zero by a fixed positive amount for each of the finitely many $J$. Then the same arithmetic argument as in that paper applies, including the upgrade to transcendence since $k=5$ forces $z_{V_{i-1}}=z_F=1$.

For these swaps the mixed formulas (4) to (6) of that paper apply with $l=P$ and $J=G_F$. Those formulas for residue 1 use only the strict prefix polynomial, $P\equiv1-J$ and the correction. The later substitution $J=\eta-K$ there is not used. All fixed offsets of the certificate eventually lie below the cutoff. Write $i=\lfloor a/\alpha\rfloor$, $z=P+a\bmod3$, $R_i=x_i+y_i\omega$ as there, and use $d_t,e_t$ for the components of a unit of colour $t$.

At row 1 let $d',e'$ be the two differences from count zero. Thus
$$
 3d'=2J+2y_i-x_i-2+d_{1-z}-d_{1-a-i},\quad
 3e'=J+x_i+y_i+2+e_{1-z}-e_{1-a-i}.
$$
At row 3 add $(0,0),(1,1),(0,1)$ for $z=0,1,2$ respectively. All negative terms are on these two rows. A negative in the column occurs exactly when
$$
 (d'=-1,\ e'\ge0),\quad (d'\le-1,\ e'=d'+1),\quad
 \text{or}\quad (z=2,\ d'\le-1,\ e'=d').
$$
The first two alternatives give a negative at row 1. At row 3 the condition on the adjusted pair $(d,e)$ is $d\le-1,e=d+1$. The positive terms have $b=2$ or $b\ge4$. For each such $b$ compute $(u,t)=(d-d',e-e')$ by (5) there, which uses only $z$ and the row data. A positive occurs precisely when $d'+u=0$ and $e'+t\ge1$. Each nonzero term has absolute digit one.

## Exact compression of the rotation

Use the fixed coprime integers
$$
 A=516953297105243726377334761586514,\qquad
 B=326161216350563845551964374972875 .
$$
The logarithm bounds of [certificate.py](https://github.com/mocca95/erdos-168-density/blob/main/certificate.py) with scale $2^{512}$ give $A/B<\alpha<A/B+1/B^2$. Thus $\lfloor i\alpha\rfloor=\lfloor iA/B\rfloor$ for $0\le i\le B$ by the grid spacing. Put $s_i=\lfloor iA/B\rfloor-\lfloor(i-1)A/B\rfloor$. We need the word $s_1,\ldots,s_B$.

For any ordered Farey neighbours $p_1/q_1<p_2/q_2$ in $[1,2]$, the word of their mediant is the concatenation of their two words. Through $q_1$ the floor arguments increase from those on the first grid by at most $1/(q_1+q_2)<1/q_1$. At $q_1+j$, subtracting $p_1$ gives the second grid argument increased by $(q_2-j)/(q_2(q_1+q_2))$ for $0\le j\le q_2$. Thus all the required floors agree. Starting at $1/1,2/1$, use mediants toward $A/B$. The positive coefficients of the target in this basis evolve by subtractive Euclid until both are one. The script groups identical steps and powers words by repeated squaring.

Store for each word its length, sum of letters, first four and last three letters (or all if shorter), and total walk value. For an interior position $4\le i<\text{length}$ store the least $i$ for each record
$$
 (x_i,y_i,w_i\bmod3,s_{i-2},s_{i-1},s_i,s_{i+1}),\qquad
 w_i=i+\sum_{j=1}^i s_j,\qquad R_i=\sum_{j=1}^i\omega^{-w_j}.
$$
In a concatenation the left records are unchanged. Shift the right indices by the left length $l$, add $w_l$ to the right phases and replace a right walk value $Z$ by $R_l+\omega^{-w_l} Z$. This transformation is injective on the keys. Compute the missing interior positions $l,\ldots,l+3$ that are in range directly from the endpoints and total walk. Keeping minima after merging is therefore exact. This gives 172521 records in the final word. The first four positions are handled separately.

The exact rectangle used below is $0\le a\le A$, $0\le b<B$. Each record knows $i\bmod3$ because $x_i+y_i\equiv i\bmod3$. For the column calculation use every $a$ from $1+\lfloor\alpha i\rfloor$ through $\lfloor\alpha(i+1)\rfloor$, also including zero at $i=0$. These give exactly the indices through $A$ and determine $a\bmod3$ from the record and position in that range. For the row calculation use $b=i$, with $b=2$ handled separately and the first correction there determined by $s_2=2$. All required data depend only on the record. Earlier duplicate records give earlier row and column indices for every such choice.

## The finite inequalities

Write $J=j+3k'$ with $j=0,1,2$. Compute $(d',e')$ at $j$, say $(d_0,e_0)$, so the pair at $J$ is $(d_0+2k',e_0+k')$. Store the least column for each $(z,d_0,e_0)$. For the negative tests the only possible $k'$ are
$$
 \lfloor(-1-d_0)/2\rfloor,\quad e_0-d_0-1,\quad e_0-d_0.
$$
Test the actual conditions and keep the first column $n$ with a negative, using $n=A$ as a lower bound if none has been found. For positives keep the least row per $(z,u,t)$, and combine a column and row at the same $z$ only when $2k'=-(d_0+u)$ and $e_0+k'+t\ge1$. At fixed $z,d_0$ earlier columns with at least as large $e_0$ dominate later ones. At fixed $z,u$ the same holds for $t$ and rows. Hence the running maxima in the program preserve the minimum $Ba+Ab$ over positive locations in the rectangle.

For $1\le J\le99$ the minimizing pair satisfies
$$
 (Ba+Ab)B+b\le(n-1)B^2.
$$
Thus a positive has weight at least $2^{1-n}$ while all negatives have weight at most $2^{1-n}(1/3+1/27)$ in total.

For $-154\le J\le-4$ a negative occurs at $(n,1)$. Put $g=\lfloor\log_2(n+1)\rfloor+11$. The check gives $n+g\le A$ and no positive with $Ba+Ab<B(n+g)$. Outside the rectangle $Ba+Ab\ge AB\ge B(n+g)$, so the same exclusion holds. Thus all positive terms have $a+\alpha b\ge n+g$. For integer $T=n+g$, their total weight is at most $(2(T+1)+3)2^{-T}$ by summing each row through $b=T$, then bounding the remaining rows geometrically. The script checks $4(2(T+1)+3)<2^g$. This leaves negative mass of at least $2^{-n}/12$.

Finally for $J=-3,-2,-1,0$ the sum on $0\le a<16$, $0\le b<13$ plus the tail bound $3(2^{-16}+3^{-13})$ is less than $-1/64$ in all four cases. This finishes the finite sign proof.

## What a recurrence proof must address

For the actual $\alpha$, [scan.py](scan.py) finds 3062 indices in the range 1 through 46458 with $z_V\ne0$, $z_F=1$ and $k\ge5$. Just 16 have $-154\le J\le99$, all at indices at most 226. The extrema were $-51199$ and $14827$. This experiment computes each $G$ by concatenation, starting with $G_{(1,1)}=1$ and $G_{(1,0)}=0$. The observed counts do not give a recurrence theorem.

There is also a rigorous limitation on inferences from a finite prefix. After any fixed initial segment of the continued fraction one can choose a different irrational slope whose partial quotients are unbounded, yet every sufficiently late digit $k\ge5$ has
$$
 z_V=2,\qquad z_F=1,\qquad J<-154 .
$$
Here $G$ and the residues are evaluated on the convergents of that other slope. This illustrates the arithmetic obstacle. It makes no claim about the density associated to another slope.

Indeed use $U,V$ for consecutive convergents with $V$ current. Reach an even current index with $(z_U,z_V)=(1,2)$ using digits at most three. The two residues cannot both be zero by the determinant. Each new digit $a$ sends $(u,v)$ to $(v,u+av)$ modulo three. If the current index is odd, first take a single step. From an even index with $v\ne0$ take two steps setting the new second residues to 1 and then 2, which is possible using $a\in\{1,2,3\}$. If $v=0$, take two steps first to make the second residue nonzero, for example with digits 1 and 1, then use the preceding two-step choice.

At the chosen index $V$ is below $U$. Put $G_U=t\in\mathbb Z$. The neighbour identity in [First inversions, Section 4](https://github.com/mocca95/erdos-168-density/blob/d0b5b7a8d91f56b090f140ccc462be7ec8531185/output/pdf/swaps.pdf) gives $G_V=1-t\omega^2$. Append the block
$$
 (k,1,2,1),\qquad k\ge5,\qquad k\equiv2\pmod3.
$$
Write $D(t)=1-t\omega^2$. Using the addition rule for the ordered neighbours, the four successive new current residues and sums are
$$
 (2,D(t-1)),\quad (1,t),\quad (1,t-1),\quad (2,D(t-1)).
$$
The first step depends only on $k\bmod3$ because $Z\mapsto G_V+\omega^2Z$ has order three. At this step $F=(k+1)V+U$ gives $G_F=t$ by the same rule. Thus the original parity and residues are restored with $t$ reduced by one. Repeating with increasing $k$, choosing the first one to differ from the original continuation, proves the assertion. Consequently even an unbounded sequence of next digits at nonzero residues, by itself, would not force recurrence in any of the sign ranges proved here.

**Provenance.** OpenAI Codex (GPT-6) developed and wrote the argument and code under the submitter's direction. No human or formal verification is claimed.
