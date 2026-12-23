# Independent row and column values of the density series

**Tony Montero Canete · Companion note to First inversions · 23 December 2026**

Let $\alpha=\log_2 3$, $\beta=1/\alpha$. Let $h(a,b)$ denote the increment in the corrected minimum of the three colour counts as the lattice point $(a,b)$ enters the ordering by $a+\alpha b$ in the nonnegative quadrant, as given by Li, Li and Yang ([Theorems 1.1 and 1.2](https://arxiv.org/abs/2612.11149v1)). Thus $h(a,b)\in\{0,1\}$. Define

$$ H(x,y)=\sum_{a,b\ge0} h(a,b)x^ay^b,\qquad \rho=1-\tfrac13 H(1/2,1/3), $$
$$ X_b(C)=\sum_{a\ge0} h(a,b)C^{-a-1},\qquad
   Y_a(C)=\sum_{b\ge0} h(a,b)C^{-b-1}. $$

**Theorem.** There exist infinite sets of nonnegative integers $I,J$ such that for every integer $C\ge2$ the two families
$$ (1,(X_b(C))_{b\in I}), \qquad (1,(Y_a(C))_{a\in J}) $$
are each linearly independent over $\mathbb Q$.

**Corollary.** For any complex $z$ with $0<|z|\le1/2$ or real $0<z<1$, both $x\mapsto H(x,z)$ and $y\mapsto H(z,y)$ have the unit circle as a strong natural boundary.

Neither statement directly resolves irrationality of $\rho$, which requires the full infinite weighted sum.

## The colour sums

Write $\omega=\exp(2\pi i/3)$ and $E(t)=\omega^t$ for integers $t$. Use the coordinates $(u,v)$ of $u+v\omega\in\mathbb Z[\omega]$. The map $\lambda(u+v\omega)=u+v\bmod 3$ takes every $E(t)$ to 1. For the cutoff $a+\alpha b$ define
$$ V(a,b)=\sum_{i,j\ge0:\ i+\alpha j\le a+\alpha b} E(i-j-a+b). $$
The incoming point has normalized colour zero. Let $L_j=\max(0,a+1+\lfloor\alpha(b-j)\rfloor)$ for $0\le j\le3$ after insertion. Before insertion subtract one from $L_b$ if $b\le3$. With $d_j=L_j-L_{j+1}$ let
$$
K= \begin{cases}
E(L_0-1+b-a)&d_0=2,\\
E(L_0+b-a)&(d_0,d_1,d_2)=(1,2,2),\\
0&\text{otherwise}.
\end{cases}
$$
Call these two corrections $K_+$ and $K_-$, after and before respectively. If $\mu(u+v\omega)=\min(u,v,0)$ then
$$ h(a,b)=\mu(V-K_+)-\mu(V-1-K_-)+{\bf1}_{K_-=\omega^2}-{\bf1}_{K_+=\omega^2}. $$
Indeed $\mu$ gives the minimum of the corrected counts minus their third count. The indicators restore the change of that third count. In particular for $b\ge4$, $K_+=K_-=K$ and $h(a,b)=1$ precisely when the coordinates $(u,v)$ of $V-K$ satisfy $u\le \min(v,0)$. For all sufficiently large $a$, both corrections depend only on $b$ since the four lengths then change by a common additive shift as $a$ increases.

Put
$$ \theta=(1+\beta)/3,\qquad f(t)=E(\lfloor3t\rfloor),\qquad
S_n=\sum_{i=1}^{n} f(i\theta),\qquad B_b=\sum_{j=1}^b E(j+\lfloor\alpha j\rfloor). $$
Then
$$ V(a,b)=1+\frac{\overline{S_a}-\omega B_b+\sum_{j=1}^b E(j)-\sum_{i=1}^a E(b+1-i)}{1-\omega}.\tag{1} $$
To see this, translate the previous staircase by $(0,1)$ at each step from $(0,0)$ to $(0,b)$ and add the new row. Its colour sum at step $j$ is $(E(j)-\omega E(j+\lfloor\alpha j\rfloor))/(1-\omega)$. Next translate by $(1,0)$ at each step to $(a,b)$ and add the new column. Its colour sum at step $i$ is $(E(-i-\lfloor\beta i\rfloor)-E(b+1-i))/(1-\omega)$. The last two finite sums in (1) depend only on $a,b\bmod3$. Also $a\equiv\lambda(S_a)$ and $b\equiv\lambda(B_b)$.

## Returns from either side

For $\sigma\in\{+,-\}$ let $\mathcal L_\sigma$ consist of the values $U$ taken by $S_n$ along sequences $n\to\infty$ with $n\theta$ approaching an integer from side $\sigma$. Write $\mathcal L=\mathcal L_+\cap\mathcal L_-$. Every $U\in\mathcal L_\sigma$ yields returns for $B$ of value $-U$ on the opposite side. More precisely, write $n\theta=\ell+\delta$, $b=3\ell-n$ and $M=n$. Then
$$ \alpha b=M-3\alpha\delta,\qquad B_b=-S_n $$
for sufficiently small $|\delta|$. Indeed the sequences of floors of positive integer multiples of $1+\beta$ and $1+\alpha$ partition the positive integers. Their combined count up to an integer $t\ge0$ is $\lfloor(t+1)/(1+\beta)\rfloor+\lfloor(t+1)/(1+\alpha)\rfloor=t$ since the two reciprocals sum to one and are irrational. For $-\beta/3<\delta<1/3$ at $t=3\ell$ the two counts equal $n,b$ respectively, since $(1+\beta)n=3\ell+3\delta$ and $(1+\alpha)b=3\ell-3\alpha\delta$. Summing $E(j)$ up to $3\ell$ proves the formula. When $\lambda(U)=0$, both $b$ and $M$ are multiples of three.

We construct $S^{(m)},T^{(m)}\in\mathcal L$ for all sufficiently large integers $m$ such that
$$
\lambda(S^{(m)})=\lambda(T^{(m)})=0,\qquad
Z_m=\frac{\overline{S^{(m)}}+\omega T^{(m)}}{1-\omega}
       =y_m\omega,\quad y_m\ge0. \tag{2}
$$
Both $\overline{S^{(m)}}/(1-\omega)$ and $\omega T^{(m)}/(1-\omega)$ satisfy the following estimate, with $(u_m,v_m)$ denoting the coordinates of each summand separately.
$$ \min(|u_m|,|v_m|,|u_m-v_m|)\longrightarrow\infty.\tag{3} $$

Take the ordinary convergents $P/Q$ to $\theta$. Since $0<|Q\theta-P|<1/Q$, the points $\{j\theta\}$ for $1\le j\le Q$ lie one in each open interval $(k/Q,(k+1)/Q)$, $0\le k<Q$. Indeed the corresponding grid points $\{jP/Q\}$ have displacements of the same sign, all nonzero of modulus below $1/Q$. Thus the counts below $1/3$ and $2/3$ equal the respective floors or ceilings of $Q/3,2Q/3$. It follows that
$$ S_Q\in\{0,\pm1,\pm\omega,\pm\omega^2,\pm2\omega\}.$$
For example, after formally subtracting $\lfloor Q/3\rfloor$ from each of the three counts the residuals are $(e,d+f-e,r-d-f)$ with $r=Q\bmod3\ne0$, $d=\lfloor2r/3\rfloor$, $e,f\in\{0,1\}$, and for $r=0$ all counts cancel. Since signs alternate, extract values $U_\pm\in\mathcal L_\pm$ from this set, at least one of them nonzero. The latter is possible because adjacent denominators are coprime and $\lambda(S_Q)=Q\bmod3$.

There are two closure rules.
* If $U\in\mathcal L_\epsilon$ and $V\in\mathcal L_\sigma$ then $U+V\in\mathcal L_\sigma$. For each return $n$ realizing $V$, first place a much larger return $N$ realizing $U$ whose distance to an integer is below half that of $n\theta$ and small enough that translating each $j\theta$, $1\le j\le n$, by $N\theta$ modulo one preserves $f$. This is possible by irrationality. Then $S_{N+n}=U+V$ with return sign $\sigma$.
* If $U\in\mathcal L_{-\sigma}$ and $V\in\mathcal L_\sigma$ then $U-\omega^2\overline{V}\in\mathcal L_{-\sigma}$. Again choose $n,N$ as above with $N>2n$, preserving $f$ under translation by $N\theta$ for $-j\theta$, $1\le j<n$. The last $n$ terms of $S_N$ correspond to $(N-j)\theta$, $0\le j<n$. For $1\le j<n$ these give $f(-j\theta)=\omega^2\overline{f(j\theta)}$. For $j=0$ one has $f(N\theta)=\omega^2\overline{f(n\theta)}$ since the signs are opposite and the errors sufficiently small. Hence $S_{N-n}=U-\omega^2\overline V$ with sign $-\sigma$.

Put $U_0=6(U_++U_-)$. For every nonzero $D$ among $U_\pm$, both $U_0+kD$ and $U_0-k\omega^2\overline D$ lie in $\mathcal L$ for all integers $k\ge0$. For the latter apply the subtraction rule $k$ times to a single summand of $U_0$ of opposite sign to the chosen return $D$, then add the remaining summands. In both cases each sign is available as final summand.

If a $D$ is among $\{\pm1,\pm\omega^2\}$ there is a $d\in\{D,-\omega^2\overline D\}\cap\{1,\omega^2\}$. Write $U_0=3(a+b\omega)$ and $c=a-2b$. The coordinates of $(\overline U_0+\omega U_0)/(1-\omega)$ are $(c,2c)$. For $d=1$ take
$$ S^{(m)}=U_0+3md,\qquad T^{(m)}=U_0+3(2m+c)d. $$
For $d=\omega^2$ interchange these two values. In either case $Z_m=3(m+c)\omega$, as required for large $m$.

Otherwise $D=d\omega$ with $d\in\{\pm1,\pm2\}$ and $U_0$ an integral multiple of $3D$. Now $-\omega^2\overline D=-D$, so take
$$ S^{(m)}=3mD,\qquad T^{(m)}=-3mD,\qquad Z_m=0. $$
This proves (2). In both constructions (3) follows because $3E(j)/(1-\omega)$ has coordinates $(2,1)$, $(-1,1)$ or $(-1,-2)$.

## Differences immediately before matching futures

Fix $m$, writing $S=S^{(m)}$, $T=T^{(m)}$.

**Horizontal.** Take two sequences $n^\pm\to\infty$ realizing $S$ from either side. For each fixed $j\ge0$, $S_{n^\pm+j}=S+S_j$ eventually. Thus (1) and the correction formula give identical eventual values of $h(n^\pm+j,b)$ for every fixed $b\ge0$. At the preceding index define
$$ d_m(b)=\lim\big(h(n^+-1,b)-h(n^--1,b)\big). $$
This exists since $S_{n^+-1}=S-1$, $S_{n^--1}=S-\omega^2$ eventually. The two values of $V$ differ by $-1$, so for $b\ge4$ we have $d_m(b)\in\{0,1\}$. For every fixed $b$, $d_m(b)=0$ for all large $m$ by (3). Indeed, all four arguments of $\mu$ differ from $\overline S/(1-\omega)$ by bounded terms depending only on $b$, hence have the same strict minimizing coordinate among $(u,v,0)$. The changes in that coordinate and in the two indicators agree on the two branches.

Each $d_m$ is nonzero. Take a sufficiently large $b$ from the returns associated to $T$ with $B_b=-T$, $b\equiv0\bmod3$ and $\alpha b$ just below a multiple of three. Then $(d_0,d_1,d_2)$ for the row lengths is $(1,2,1)$, so $K=0$. At $a=n^\pm-1\equiv-1\bmod3$ one has $\sum_{i=1}^a E(b+1-i)=-\omega$. Thus the two values of $V$ are $Z_m,Z_m+1$. By (2) these give $h=1,0$ respectively, hence $d_m(b)=1$. For this fixed $m$ there are also arbitrarily large $b$ with $d_m(b)=0$, by taking returns associated to $T^{(l)}$ for $l\to\infty$ and using (3) on the other coordinate.

**Vertical.** Take two sequences $b^\pm\to\infty$ from the returns associated to $T$ with $B_{b^\pm}=-T$, $b^\pm\equiv0\bmod3$, $\alpha b^\pm$ just above or below a multiple of three respectively. For each fixed $k\ge0$ one has eventually $B_{b^\pm+k}=-T+B_k$. For $k\ge4$ the four positive row lengths up to a common multiple of three are $a+1+\lfloor\alpha(k-j)\rfloor$, $0\le j\le3$, on both branches. Thus $h(a,b^\pm+k)$ eventually coincide for each fixed $a\ge0$. Define
$$ e_m(a)=\lim\big(h(a,b^++3)-h(a,b^-+3)\big). $$
At $k=3$ we have $B_{b^\pm+3}=-T+2\omega^2+\omega$. The positive branch has $(d_0,d_1,d_2)=(1,2,1)$ and correction zero. The negative branch has $(1,2,2)$ and correction $\omega^2$ since $L_0\equiv a+5\bmod3$. Thus $e_m(a)\in\{0,1\}$, as subtracting $\omega^2$ adds $(1,1)$ in the coordinate pair and cannot improve the minimality of the first coordinate. For every fixed $a$ we have $e_m(a)=0$ eventually by (3) for $\omega T/(1-\omega)$.

Take $a$ realizing $S$ so that $a\equiv0\bmod3$. The finite sums in (1) vanish and $V=Z_m$ since $\omega(2\omega^2+\omega)=1-\omega$. By (2) the two values of $h$ are $1,0$ respectively. Hence $e_m(a)=1$. As before, for fixed $m$ there are arbitrarily large $a$ with $e_m(a)=0$, by taking $a$ realizing $S^{(l)}$ as $l\to\infty$.

## Arithmetic argument

For sufficiently large $m$ all $d_m(b)$ are in $\{0,1\}$. Their first nonzero coordinates tend to infinity. Select $m_i$ for which these first nonzero coordinates $b_i$ are strictly increasing. Every leading finite square matrix $(d_{m_i}(b_j))_{1\le i,j\le k}$ is upper triangular with diagonal 1.

Fix any integer $C\ge2$. Suppose a nonzero finite integer combination of the $X_{b_j}(C)$ is rational. Divide its coefficients $c_1,\ldots,c_k$ by their gcd so they are primitive. Write
$$ t_a=\sum_{j=1}^k c_jh(a,b_j),\qquad W_n=\sum_{a\ge0}t_{n+a}C^{-a-1}. $$
Then $W_0\in\mathbb Q$, $W_{n+1}=CW_n-t_n$, and $(W_n)$ is bounded. For large $n$ all $W_n$ have a common denominator coprime to $C$, since multiplying by powers of $C$ clears the factors of the original denominator supported on primes dividing $C$. Thus they take only finitely many values.

For each $i\le k$ use the two return sequences $n^\pm$ for $m_i$. The matching futures imply $W_{n^+}-W_{n^-}\to0$ by dominated convergence, hence this difference eventually vanishes. The recurrence gives
$$ C(W_{n^+-1}-W_{n^--1})=\sum_{j=1}^k c_j d_{m_i}(b_j). $$
The right hand side is integral and therefore divisible by $C$ since the denominators on the left are coprime to $C$. Upper triangularity with diagonal 1 implies that every $c_j$ is divisible by $C$, a contradiction. This proves the first assertion with $I=\{b_i\}$. Using $e_{m_i}$ and the matching futures starting at $b^\pm+4$ gives the second in exactly the same way, with $J$ consisting of a strictly increasing subsequence of first nonzero indices of $e_m$. The two subsequences can be chosen independently.

## Natural boundaries

A bounded sequence has a right limit along a subsequence of any increasing sequence of indices by diagonal compactness. Two right limits of the coefficients of a power series which agree at all sufficiently large offsets and differ somewhere imply a strong natural boundary by Theorems 2.3 and 3.1 of [Breuer and Simon, Natural Boundaries and Spectral Theory](https://arxiv.org/pdf/1002.0823). The discrepancy may be translated to index zero.

Take large $m$. For $x\mapsto H(x,z)$ the two horizontal return sequences yield matching future coefficient limits by dominated convergence and a preceding difference $\sum_b d_m(b)z^b$. This is nonzero for positive $z<1$ by nonnegativity. For $0<|z|\le1/2$ the first nonzero digit dominates the remaining series strictly since there is a later zero digit. The same holds for $y\mapsto H(z,y)$ by the vertical construction with difference $\sum_a e_m(a)z^a$. This proves the corollary.

## Why these properties alone do not decide the special value

Here is a counterexample to an inference from the two conclusions above. Define a different binary array on disjoint two-by-two blocks. For each $(a,b)$ let $t=h(a,b)$ and prescribe, with rows indexed by the second coordinate,

$$
\begin{pmatrix}
 g(2a,2b)&g(2a+1,2b)\\
 g(2a,2b+1)&g(2a+1,2b+1)
\end{pmatrix}
=
\begin{pmatrix}0&t\\1-t&1-t\end{pmatrix}.
$$

Its generating series is

$$
 G(x,y)=\frac{y(1+x)}{(1-x^2)(1-y^2)}+(x-y-xy)H(x^2,y^2).
$$

Thus $G(1/2,1/3)=3/4$, because $1/2=1/3+1/6$. For the even rows its values in base $C$ are $X_b(C^2)$, and for the even columns they are $1/(C^2-1)-Y_a(C^2)$. This preserves both independence statements. Both strong natural boundaries also persist for the same specializations. Indeed, on any arc one can choose a smaller closed subarc of positive length avoiding the finitely many zeros of the multiplier and the poles of the rational term. On it bounded radial integrals for $G$ would imply bounded radial integrals for the corresponding section of $H$ on an open subarc after doubling the angle and squaring the radius. This contradicts the corollary.

This example has different coefficients from the density series. To resolve the question by an argument based on the rows or columns, one needs additional information about their interaction.

**Provenance.** OpenAI Codex (GPT-6) developed and checked these arguments under the submitter’s direction. No formal proof or independent human verification is claimed.
