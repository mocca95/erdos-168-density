# Strong natural boundaries in both coordinates of the density series

This earlier, finite proof complements the more general [companion note](infinite.md).

Let $\alpha=\log_2 3$ and $\beta=1/\alpha$. Let $h(a,b)$ be the corrected colour increment at $(a,b)$ in the order of $2^a3^b$ as in Li, Li and Yang (arXiv:2612.11149v1, Theorems 1.1 and 1.2). Thus $h(a,b)\in\{0,1\}$. Define

$$H(x,y)=\sum_{a,b\ge0} h(a,b)x^ay^b,\qquad \rho=1-H(1/2,1/3)/3.$$

**Theorem.** For every complex $z$ with $0<|z|\le1/2$, both $x\mapsto H(x,z)$ and $y\mapsto H(z,y)$ have the unit circle as a strong natural boundary. In particular these functions are transcendental over the corresponding rational function field. This does not imply the irrationality of $\rho$.

The proof uses Theorems 2.3 and 3.1 of [Breuer and Simon, Natural Boundaries and Spectral Theory](https://arxiv.org/pdf/1002.0823). For a bounded sequence $(u_n)_{n\ge0}$ call $(v_j)_{j\in\mathbb Z}$ a right limit if $u_{n_i+j}\to v_j$ for every fixed $j$, with $n_i\to\infty$. If two right limits agree for all sufficiently large $j$ and differ somewhere, then the associated power series has a strong natural boundary. The discrepancy can be translated to index zero. Strong means that on each open arc the radial $L^1$ integrals are unbounded as the radius approaches 1. This implies the ordinary natural boundary, impossible for an algebraic function since its possible singularities in the plane form a finite set.

## Two returns in opposite orders

Let $\omega$ be a primitive cube root of unity. Write $E(c)=\omega^c$. In the ring $\mathbb Z[\omega]$, define $\lambda(u+v\omega)=u+v\bmod 3$. This is a homomorphism to $\mathbb Z/3\mathbb Z$, taking all $E(c)$ to 1. For an irrational $\theta$ put

$$f(t)=E(\lfloor3t\rfloor),\qquad S_n=\sum_{j=1}^n f(j\theta).$$

At every sufficiently late convergent $P/Q$ write $\delta=Q\theta-P$, so $0<|\delta|<1/Q$. The fractional parts $\{j\theta\}$ for $1\le j\le Q$ lie one in each open interval $(k/Q,(k+1)/Q)$, $0\le k<Q$. Indeed the corresponding grid points $\{jP/Q\}$ are displaced in the same direction by nonzero amounts below $1/Q$, with wraparound allowed. Thus the numbers below $1/3,2/3$ are the respective floors or ceilings of $Q/3,2Q/3$. With $r=Q\bmod 3$, $m=\lfloor2r/3\rfloor$, it follows that

$$S_Q\in\mathcal U=\{0\}\cup\{e+(m+f-e)\omega+(r-m-f)\omega^2:
  r\in\{1,2\},\ e,f\in\{0,1\},\ m=\lfloor2r/3\rfloor\}.$$

Here we formally subtract $\lfloor Q/3\rfloor$ from each sector count. For $r=0$ the three counts are equal.

Extract two infinite subsequences of convergents having signs $+$ and $-$ of $\delta$ respectively and constant sums $U_+,U_-$ respectively. For each increasing $Q$ in the positive subsequence take $Q'$ from the negative subsequence so large that $|\delta'|<|\delta|/2$ and translating $j\theta$ by $\delta'$ for $1\le j\le Q$ crosses no multiple of $1/3$. This is possible since the list is finite and $\theta$ is irrational. Put $n=Q'+Q$. The sum up to $Q'$ is $U_-$ and the following block contributes $U_+$ exactly. The angle $n\theta$ approaches zero from the positive side modulo one. Reversing the roles gives another sequence approaching from the negative side with the same sum $S_n=U_++U_-=S$. Both can be taken strictly increasing. There are only 27 possible values in $\mathcal U+\mathcal U$.

For each fixed $j\ge0$ the two values $S_{n+j}$ eventually coincide, namely $S+\sum_{t=1}^j f(t\theta)$. At offset $-1$ they are $S-1$ and $S-\omega^2$ respectively. For every fixed negative offset, values also stabilize along each branch since no nonzero integer multiple of $\theta$ lies in $\frac13\mathbb Z$.

## Recovering the colour increment

Let $V(a,b)=\sum E(i-j-a+b)$ over lattice points with $i+\alpha j\le a+\alpha b$ in the nonnegative quadrant. The incoming colour has been normalized to zero. For row lengths $L=(L_0,L_1,L_2,L_3)$ write $d_i=L_i-L_{i+1}$. The normalized correction is
$$
C(L,t)=
\begin{cases}
E(L_0-1+t)& d_0=2,\\
E(L_0+t)& (d_0,d_1,d_2)=(1,2,2),\\
0&\text{otherwise},
\end{cases}
\qquad t=b-a.
$$
Here $L_i=\max(0,a+1+\lfloor\alpha(b-i)\rfloor)$ after insertion, and before insertion subtract one from $L_b$ if $b\le3$. Write $C_+,C_-$ for the two values, after and before. Set $\mu(u+v\omega)=\min(u,v,0)$. Then

$$h(a,b)=\mu(V-C_+)-\mu(V-1-C_-)+{\bf1}_{C_-=\omega^2}-{\bf1}_{C_+=\omega^2}.$$

Indeed $\mu$ gives the minimum of the three corrected counts minus their third count. The two indicators restore the change of that count, since the incoming point has colour zero.

Translating the preceding staircase one step along the first coordinate and adding the new column gives
$$
(1-\omega)(V(a,b)-V(0,b))
 =A_a-\sum_{t=1}^a E(b+1-t),
\qquad A_a=\sum_{t=1}^a E(-t-\lfloor\beta t\rfloor).
$$
The new column at step $t$ has colours $b-t-j$ for $0\le j\le b+\lfloor\beta t\rfloor$. Similarly, translating along the second coordinate and adding the new row gives
$$
(1-\omega)(V(a,b)-V(a,0))
 =\sum_{t=1}^b E(t-a)-\omega B_b,
\qquad B_b=\sum_{t=1}^b E(t+\lfloor\alpha t\rfloor).
$$
Each finite geometric sum here only requires the upper limit modulo three. We have $a\equiv\lambda(A_a)$, $b\equiv\lambda(B_b)$.

## The two applications

**Horizontal.** Take $\theta=(1+\beta)/3$, so $A_n=\overline{S_n}$. For large $a$, subtracting $a$ from all four row lengths and adding $a$ to $t$ leaves both corrections unchanged. For each fixed $b$, $h(a,b)$ thus depends only on $A_a$. The two sequences of returns give right limits of the column coefficients $\sum_b h(a,b)z^b$ by dominated convergence. These limits agree at every offset $j\ge0$. At offset $-1$ compute the two columns using $A_a=\overline S-1$ and $\overline S-\omega$ respectively.

**Vertical.** Take $\theta=(1+\alpha)/3$, so $B_n=S_n$. For $b=n+k$ with $k\ge0$ fixed use $B_b=S+\sum_{t=1}^k E(t+\lfloor\alpha t\rfloor)$. For large $n$ we have $b>3$, so both corrections are equal. Write $n\theta=M+\epsilon$ with $M$ an integer and $\epsilon\to0$ from either side. Then $\alpha n=3M-n+3\epsilon$. For fixed $a,k$ the four positive row lengths, up to a common multiple of three, are
$$
 L_j=a+1-\lambda(S)+\lfloor\alpha(k-j)\rfloor-{\bf1}_{k=j,\ \epsilon<0}.
$$
In the reduced lengths $\lambda(S)$ is any integer representative. Reduced lengths may be negative because only differences and residues are used. Thus the two limits agree at offsets $k\ge4$. For each fixed negative offset the colour sums and corrections also stabilize on each branch. Dominated convergence again gives right limits of the coefficients $\sum_a h(a,b)z^a$. At offsets $k=1,3$ compute the two rows with the displayed formula.

**Finite witness.** For each $S\in\mathcal U+\mathcal U$ the two horizontal columns at offset $-1$ differ in some digit and agree in a later digit, both with indices at most 42. The same holds for the two vertical rows at one of offsets $1,3$. This finite assertion is checked with exact integers by check_boundary.py. To reproduce it, represent $u+v\omega$ by $(u,v)$ and divide by $1-\omega$ using $((2u-v)/3,(u+v)/3)$. For each of the 27 sums and each indicated offset, loop through the initial 43 digits in order and mark the first difference followed by a later equality. The base sums $V(0,b)$ and $V(a,0)$ are obtained by direct point counts. Floors at positive indices are computed by comparisons of powers of two and three, and at negative ones by irrationality. The exact witnesses are in boundary_checks.txt.

For any pair of binary sequences with a first difference at $d$ and a later equality at $e>d$, their weighted sums at $0<|z|\le1/2$ differ. The tail of the difference has modulus at most $|z|^{d+1}/(1-|z|)-|z|^e<|z|^d$. Thus the right limits are distinct in both applications and the cited theorem applies.
