# Lower convergents with coordinate sum divisible by three

**Tony Montero Canete · Erdős problem 168 · 24 December 2026**

This note gives an approximation criterion for the full density in [Erdős problem 168](https://www.erdosproblems.com/168). In the case complementary to [Upper convergents](https://github.com/mocca95/erdos-168-density/blob/73184bd55ed52634b97882eb51c610504407e052/output/pdf/upper.pdf), the first possible change in the series occurs much later than the first reversal of lattice points. We show that each negative contribution before a cutoff can be replaced by a larger positive contribution earlier in the series. A separate positive contribution controls the rest of the series. We do not establish the recurrence required for irrationality.

## Statement and notation

Let $\alpha=\log_2 3=[a_0;a_1,\ldots]$. Order the nonnegative lattice points $(a,b)$ by increasing $a+\alpha b$. For any finite prefix let $N_j$ count the points of colour $a-b\equiv j\pmod 3$, $\ell_i$ be the length of row $i$, and $s_i=\ell_i-\ell_{i+1}$. With $e_j$ the unit vector of colour $j$, let
$$
 \gamma=
 \begin{cases}
 e_{\ell_0-1}&s_0=2,\\
 e_{\ell_0}&(s_0,s_1,s_2)=(1,2,2),\\
 0&\text{otherwise},
 \end{cases}
 \qquad C_j=N_j-\gamma_j,\qquad g=\min_j C_j.
$$
Only colour indices are reduced modulo three. If $h(a,b)$ is the increment of $g$ on inserting $(a,b)$, [Li, Li and Yang, Theorems 1.1 and 1.2](https://arxiv.org/abs/2612.11149v1) give
$$
 \rho=1-\frac13\sum_{a,b\ge0} h(a,b)2^{-a}3^{-b}.
$$

Let $U=(u,v)=(p_i,q_i)$ be a lower convergent of $\alpha$ with $3\mid u+v$, let $U_0=(u_0,v_0)$ be its predecessor and put $V=(p,q)=tU+U_0$ for the successor, where $t=a_{i+1}$. Thus $pv-uq=1$. Assume $3/2<u/v<5/3$, $v>21$. Let $T=u\bmod 3\in\{1,2\}$, so $p+q\equiv-T\pmod 3$. Write $R_U$ for the value obtained by using increments in the lexicographic order $(va+ub,b)$ instead. The same corrected minimum defines the increments in every comparison order.

For a point of colour $c$ use the prefix strictly before the point to define
$$
 d_h=3(C_{c+h}-C_c)+[c=0]-[c+h=0],\qquad (A,B)=(d_T,d_{-T}),
$$
where brackets are indicators. Let $M$ be the maximum of $1,|A|,|B|,|A-B|$ in the comparison order on the two rectangles
$$
 0\le a<u,\quad 4\le b<v+4,\qquad
 5\le a<u+5,\quad 0\le b<4.
$$

**Theorem.** For all sufficiently late such indices with $t\ge M+9$,
$$
 0<\rho-R_U\ll (1+p)^4 2^{-(3t-M-14)u}.
$$
Infinitely many such indices imply irrationality. Infinitely many with $t\ge(1+\eta)M+9$ for some fixed $\eta>0$ imply transcendence.

## Drift and denominator

Omit the correction temporarily. For $\omega=\exp(2\pi i/3)$ the two integers satisfy
$$
 d_1\omega+d_2\omega^2
  =3\omega^{-c}\left(\sum_j N_j\omega^j-1/3\right).
$$
A horizontal step to column $a\ge1$ changes this expression by $-(1-\omega)\omega^{-a+2H_a}$ with $H_a=\lceil va/u\rceil$. A vertical step to row $b\ge1$ changes it by $-(1-\omega^2)\omega^{K_b-2b}$ with $K_b=1+\lfloor ub/v\rfloor$. Indeed translating the strict prefix adds a column of height $b+H_a$ or a row of length $a+K_b$. Sum its phases geometrically. The constant term cancels the effect of rotating the subtracted $1/3$.

The changes have periods $u,v$ in the respective variables. The horizontal sum of phases over one period before multiplication by $-(1-\omega)$ is
$$
 \sum_{r=0}^{u-1}\omega^{-\lceil 3r/u\rceil}
 =\begin{cases}1&T=1,\\-\omega^2&T=2.\end{cases}
$$
This follows by permuting residues by $(u+v)/3$ and counting thirds. It gives drift $(2,1)$ for $(A,B)$ over $u$ columns. In rows $b\ge4$ the vertical drift over $v$ rows is $(-1,-2)$. Indeed $(a+u,b)$ and $(a,b+v)$ are consecutive among ties, with the same colour, so the vector at the latter is smaller by $(3,3)$. For these rows the correction relative to $c$ depends only on $b$ and is periodic of period $v$. The four lengths are $a+1+\lfloor (b-i)u/v\rfloor$, $0\le i\le3$, and grow by $u$ when $b$ grows by $v$.

In the first four rows with $a\ge5$, the strict lengths minus $a$ and the changes of the corrected vector $C$ on inserting the point are
$$
\begin{array}{c|c|c}
 b& (\ell_i-a)_{i=0}^3 & \text{change of } C\\ \hline
 0&(0,-1,-3,-4)&0\\
 1&(2,0,-1,-3)&e_{c-1}\\
 2&(4,2,0,-1)&e_c\\
 3&(5,4,2,0)&e_c+e_{c-1}.
\end{array}
$$
These follow by substitution into $\gamma$. The relative correction is constant along each row, and after $M+2$ steps of size $u$ the inserted colour is the unique minimum before insertion. The increment is then constant on each of the four rows.

For a base in the first rectangle, the corrected vector $(A,B)$ becomes $(A+2i-j,B+i-2j)$ after $i$ horizontal steps of size $u$ and $j$ vertical steps of size $v$. In these rows the increment is one exactly when both entries are at least two. Equivalently,
$$
 i\ge N(j)=\max(0,\lceil(j+2-A)/2\rceil,2j+2-B).
$$
The last term attains the maximum for $j\ge J$ with
$$
 J=\max(0,\lceil(B-2)/2\rceil,\lceil(2B-A-2)/3\rceil).
$$
Here $J\le M$ and $N(j)\le N(J)\le M+2$ for $j\le J$. For the latter bound substitute each candidate for $J$ and use $B-2A\le2M$. Put $z=2^{-u}$ and $w=3^{-v}$. Removing the base weight, the contribution to the series is
$$
 \frac1{1-z}\left(\sum_{0\le j<J} z^{N(j)}w^j+
 \frac{z^{N(J)}w^J}{1-z^2w}\right).
$$
Including the first four rows and the factor $1/3$ gives
$$
 D R_U\in\mathbb Z,\qquad D=D_0(2^u-1)(2^{2u}3^v-1),
 \qquad D_0=2^{(M+3)u+5} 3^{(M+3)v+5}.
$$
For late indices with $t\ge M+9$ we have $\log_2 D\le (2M+10)u+13$, since $0<\alpha v-u<1/q$ and $(M+4)/q\le1/v$.

## Inversions before the cutoff

Increase the slope from $u/v$ to $\alpha$. Each pair that reverses order has the form
$$
 X=(x,b),\quad Y=(x-l,b+m),\qquad
 (l,m)=kV+jU,\qquad k,j\ge1.
$$
Indeed $u/v<l/m<\alpha<p/q$, and the basis $V,U$ has determinant one. Put $\delta=\alpha v-u$ and $\epsilon=p-\alpha q$, so $0<\epsilon<\delta$ by consecutive convergence. A positive combination gives an inversion precisely when $j\delta>k\epsilon$.

Just before the crossing at slope $l/m$, tied points are ordered by decreasing second coordinate. Reverse each such group by moving its point of largest first coordinate to the front by adjacent swaps, then doing the same for the remaining points. For a triple $(Y_2,Y_1,X)$ swap $X$ first with $Y_1$, then with $Y_2$, then swap $Y_1$ with $Y_2$. The starting order at $u/v$ uses increasing second coordinate to match the side just above that rational slope.

For the common prefix before the two points in an adjacent swap, write $g(Z)$ for its corrected minimum with $Z$ added. Put
$$
 \Delta=g(\{X,Y\})-g(\{X\})-g(\{Y\})+g(\varnothing).
$$
Only these two increments change. With $L=x+\alpha b$, the contribution to $\rho-R_U$ is
$$
 \frac13 (w_X-w_Y)\Delta,\qquad
 w_X-w_Y=2^{-L}(1-2^{-(j\delta-k\epsilon)}).
$$
A single insertion changes each corrected count by an integer between $-1$ and $2$, whence $|\Delta|\le3$. There are at most $(n+2)^4$ quadruples $(x,b,l,m)$ with $n\le L<n+1$ since $m<l\le x$. Thus these contributions sum absolutely. Each point has finitely many crossing partners and the swap computation at each fixed point is finite. We may therefore sum the changes termwise. For any integer $N\ge100$ the absolute sum from $L\ge N$ is at most $8(N+2)^4 2^{-N}$ by a geometric comparison.

Cut at $H=3p-4u$. For $L<H$ only $k=1,2$ are possible and $b<2q$, since $x\ge p+u$ and $p-\alpha q<1$. Write $c=x-b\pmod3$. The colour of $Y$ is $c+kT$. Define $A,B$ for this paragraph and the next sections using the prefix before the adjacent pair, relative to $X$. Since $b+m\ge4$, adding $Y$ increments only its own count. Its increment of $g$ is the indicator that its colour is the unique minimum beforehand. The table for $X$ applies when $b<4$ because the crossing slope is between $3/2$ and $5/3$, and there are no other ties in the first four rows. Otherwise $X$ adds $e_c$. If the count of $Y$ were strictly larger than that of $c$, it could not be a unique minimum either before or after $X$. Thus a nonzero swap needs $A\le1$ for $k=1$, or $B\le1$ for $k=2$. Only $b=1,3$ can give negative $\Delta$, and then only if $Y$ has colour $c-1$, which must be the unique minimum before $X$.

Compared with the $U$ prefix at $X$, only points on the side of larger second coordinate can have been lost. The number lost of colour $c+hT$ for $h=1,2$ is at most
$$
 n_h=\max(0,\lfloor(x-hp)/u\rfloor-\lceil hj/k\rceil+1).
$$
Indeed the candidate vectors are $hV+iU$ with $i/h\ge j/k$ and $hp+iu\le x$, since larger ratios cross earlier. Taking the prefix before the pair can exclude the tied partner itself, which explains the weak inequality. Gains come from the side of smaller second coordinate and have colour $c-T$ because $b<2q$. No point of colour $c$ can cross $X$ here. A change of correction costs at most six in either component.

In the bulk put $d=\lfloor x/u\rfloor$, $e=\lfloor(b-4)/v\rfloor$. On the first four rows put $d=\lfloor(x-5)/u\rfloor$, $e=0$. In both cases the starting $U$ vector is $(A_0+2d-e,B_0+d-2e)$ with $|A_0|,|B_0|\le M$. Therefore
$$
 A\ge -M+2d-e-3n_1-6,\qquad B\ge -M+d-2e-3n_2-6 .
$$
For $h=k$ one has $n_h\ge1$, so $n_h\le d-ht-\lceil hj/k\rceil+2$. Substituting into the relevant inequality, a nonzero $\Delta$ requires $d+e\ge3t-M-13$ in both cases. Since $L\ge(d+e)u$, the tail estimate with $N=(3t-M-14)u$ proves the upper bound in the theorem.

## Moving a negative term earlier

For fixed $b\le21$ and late $U$ there are no gains and no change of the relative correction at $X$. Indeed the first four lengths use only floors at bounded multiples of slopes tending to $\alpha$. For the strict cut excluding the entire tie at the crossing slope, the losses are exactly $n_h$ and
$$
 (A_*,B_*)=(A_U-3n_1,B_U-3n_2),
$$
where $(A_U,B_U)$ is the $U$ vector at $(x,b)$. The adjacent-swap prefix uses this exact vector for $k=2$. This includes even $j$, when $X$ has already passed the nearer partner by our convention. For $k=1$ the swap prefix adds $3$ to $B_*$ if $x\ge2(p+ju)$, retaining the second partner in the prefix. There are at most three tied points.

For either low row $b=1,3$, replacing it by $b'=16,21$ respectively, with the same $x$, preserves both components. The vertical step formula and the correction show that the differences from row $1$ in the order $(d_1,d_2)$ at rows $1,3,16,21$ are respectively
$$
 (0,0),\quad(2,1),\quad(0,0),\quad(2,1).
$$
They are independent of $x\ge5$, since the horizontal changes are independent of the row and the correction relative to $c$ depends only on the row. The values can therefore be checked at $x=5$. The script [check_lower.py](check_lower.py) sums the rows of the strict prefix, counting a row of length $s$ by just its first $s\bmod3$ points since common additions cancel. For these fixed inputs the two fractions $50508/31867<\alpha<125743/79335$ preserve all floors needed, by determinant one and the denominators exceeding every floor index in these checks. The inequalities follow by integer powers. The loss and tie counts are unchanged by this replacement of the row.

If $n_2$ stays positive, replacing $x$ by $x-ru$ lowers both $n_h$ by $r$. The $U$ vector decreases by $(2r,r)$, so the strict vector changes by $(r,2r)$. We now use this operation on each negative term. In comparing counts we use that $-1\le d_h\le1$ means equality and $d_h\ge2$ means a strict inequality. The same test applies to a difference of two components, since the offset in that difference is still at most one in absolute value.

**Case $T=2$.** A negative requires $k=1$ and $A\le-2$, $B\ge A+2$ by uniqueness of the minimum of colour $c+T$. Take $r=-A$ and keep the vector $V+jU$. Then
$$
 d-r=d+A\ge 3t+3j-M-6 >2t+2j+2
$$
by the exact low-row formula for $A$ and $t\ge M+9$. Thus both old and new $x$ exceed $2(p+ju)$, $n_2$ stays positive and the same tie convention applies. In row $b'$ the new vector is $(0,B+2r)$, with second component at least four. The counts of $X$ and $Y$ tie strictly below the third colour. Since $X$ now adds only $e_c$, this gives $\Delta=1$.

**Case $T=1$.** A negative requires $k=2$ and $B\le-2$, $A\ge B+2$. Put $r=\lceil-B/2\rceil$. If $A+r\ge2$, keep the same vector. Indeed
$$
 d-r\ge 3t+(3j-M-7)/2 > 2t+j+2
$$
by the exact low-row formula for $B$. Thus the new first coordinate exceeds $2p+ju$. Now $B+2r$ is zero or one, giving $\Delta=1$ in row $b'$.

Otherwise $A+r\le1$, so $r'=1-A\ge r$. Use $x-r'u$ and change to $k'=1$, $j'=\lceil j/2\rceil$. This is still an inversion since $j'\delta-\epsilon\ge(j\delta-2\epsilon)/2>0$. We have
$$
 d-r'=d+A-1\ge 3t+3j'-M-7 > 2t+2j'+2 .
$$
Consequently $n_1$ changes only by $-r'$, $n_2$ by $-r'-(2j'-j)$, and the additional tie correction to $B$ is now $+3$. The new vector is $(1,B+2r'+3(2j'-j)+3)$, with second component at least three. Again $\Delta=1$.

Every negative term with $L<H$ thus yields a positive one in that range with $L$ reduced by at least $u-21\alpha$. For the size of a positive term use [Matveev's estimate in Bugeaud, Luca, Mignotte and Siksek, Theorem 3](https://www.numdam.org/item/10.5802/jtnb.642.pdf#page=17) with the fixed bases $2,3$. It gives $|m\alpha-l|\gg m^{-C}$ for positive integers $l,m$ with $|m\alpha-l|\le1$ and an absolute $C$, by applying it to $3^m2^{-l}-1$. The same lower bound for $\delta$ and $\delta<1/q$ give $p\ll u^{C}$ after increasing the constant. Thus a positive swap below $H$ has size at least a constant times $2^{-L}p^{-C}$, using $m<l\le x<3p$ and $1-2^{-z}\ge\min(1,z)/2$ for positive $z$.

If there are negative terms before $H$, transfer just the one with least $L$. As there are at most $(H+2)^4$ quadruples below $H$, the total negative magnitude there is little-oh of the positive sum. No injectivity of the transfer is needed.

## A positive term separated from the cutoff

Take $k=j=1$ and put $l=p+u$, $m=q+v$. Use $b=13$ and $x=3l-9u+a$, with $a=50$ for $T=1$ and $a=201$ for $T=2$. For sufficiently late $U$ we have $2l<x<3l$ and $L<H-u$.

First consider the strict prefix at $(x_0,13)$ for the slope $l/m$, with $x_0=3l+a$. Its relative vector equals that at $(a,13)$. To see this, translate the latter strict prefix by $3l$ horizontally. The new strip of columns $0\le i<3l$ has heights $s_i$ satisfying $s_{i+l}=s_i-m$ for $i<2l$. Its colour sum is
$$
 \sum_{i=0}^{3l-1}\omega^i\frac{1-\omega^{2s_i}}{1-\omega^2}=0,
$$
by grouping columns $i,i+l,i+2l$ in the second term with ratio $\omega^{l-2m}\ne1$, since $l+m\equiv -T\pmod3$. Thus all counts increase equally, and the correction is unchanged. This is the period calculation of [Rational approximations, Lemma 3](https://github.com/mocca95/erdos-168-density/blob/bef51385a332d090de3b5e8b29583c0d475e3524/output/pdf/paper.pdf).

At the fixed point $(a,13)$ the vector in the order $(A,B)$ is $(-6,-4)$ or $(-6,-7)$ respectively by direct row summation in [check_lower.py](check_lower.py), using the same two enclosing fractions. To pass to $x_0-9u$, use the previous loss calculation for the strict prefix. At $x_0$ there is exactly one additional loss of colour $c$ from $3V+3U$ and none from a higher multiple, since $a<u$ and $p>3u+a$. That loss increases both entries by three, and disappears at $x$. Meanwhile $n_1,n_2$ each decrease by nine and the $U$ vector decreases by $(18,9)$. The strict vector therefore changes by $(6,15)$. The actual swap adds three to the second entry, giving $(0,14)$ or $(0,11)$. Hence $\Delta=1$. Since $L<H-u$ and $p\ll u^C$, this single contribution dominates the entire tail beyond $H$. Together with the preceding section it proves strict positivity.

## Arithmetic consequences

Multiplying the upper bound by $D$ saves at least $(3t-3M-24)u-13$ in the exponent, apart from the polynomial factor. This is at least $3u-13$. If $\rho$ were rational with denominator $Q$, the positive integers $QD(\rho-R_U)$ would tend to zero along any infinite sequence of such indices.

If $t\ge(1+\eta)M+9$, the saving is a fixed positive fraction of $tu$ for large $u$. Assume that $\rho$ is algebraic irrational. Put $X=2^u$, $Y=2^{2u}3^v$ and consider the integer vector
$$
 (D_0XY,D_0X,D_0Y,D_0,DR_U).
$$
Use [Schlickewei's Subspace Theorem as stated in Bilu, Theorem 2.3](https://arxiv.org/pdf/0907.2098) with the coordinate forms at the primes $2,3$. At infinity keep the first four and use $x_5-\rho(x_1-x_2-x_3+x_4)$ for the last. These forms are linearly independent at each place. The first four coordinates have no prime factors outside $\{2,3\}$, so their contributions to the product of absolute values cancel. The resulting product is at most $D|\rho-R_U|$, exponentially small in $tu$, while the maximum norm is $2^{O(tu)}$. Thus infinitely many of the vectors would lie in one proper rational subspace. Dividing a fixed nontrivial rational relation there by $D_0XY$ and passing to the limit forces the coefficients of the first and last coordinates to vanish by irrationality. Then $Y/X\to\infty$ and $X\to\infty$ force the remaining coefficients to vanish as well. This proves the theorem.

In particular, unbounded ratios
$$
 \frac{a_{i+1}}{1+i+\sum_{0\le h<i,\ 3\mid p_h+q_h}a_{h+1}}
$$
over even $i$ with $3\mid p_i+q_i$ suffice for transcendence. Indeed the prefix estimate in [Upper convergents](https://github.com/mocca95/erdos-168-density/blob/73184bd55ed52634b97882eb51c610504407e052/output/pdf/upper.pdf) bounds $M$ by a constant times the denominator of this ratio. Its mechanical words through indices $u-1$ and $v-1$ are unchanged here because the two conventions agree off multiples of $u,v$. Only a bounded number of additional steps and the bounded correction are needed. Neither this condition nor recurrence in the theorem has been established for $\alpha$.

## A finite example

The enclosing fractions $176251/111202<\alpha<125743/79335$ have a common continued fraction prefix through index $9$, starting at zero. At index $8$ we have $U=(1054,665)$, $V=(24727,15601)$, $t=23$, $T=1$. The script [check_lower.py](check_lower.py) computes the relative vectors from the two single-step formulas, starting at $(1,1)$ before correction at $(0,0)$. It takes the indicated maximum over both rectangles and gets $M=13$ (edge $9$, bulk $13$), so $t\ge M+9$. An independent ordered enumeration in [direct8.py](direct8.py) verifies both maxima on 4216 edge and 700910 bulk points. The low-row replacements are checked at this $U$. The strict prefix at slope $(p+u)/(q+v)$ and point $(67907,13)$ is checked directly by summing rows to give the swap vector $(0,14)$ after adding the second partner. This positive term lies below $H-u$, with $H=69965$.

For every inversion below $H$ we have
$$
 j\delta-k\epsilon\ge \delta-2\epsilon=31867\alpha-50508>1/111202,
$$
using $176251/111202<\alpha$, checked by integer powers. Thus each positive swap contributes at least $2^{-L-20}$. If a negative occurs before $H$, take the one with least $L$. Its transferred positive saves at least $u-42$ in the weight exponent. As $8(H+2)^4<2^{72}$ and $u-42-20-72>1$, the positive sum exceeds twice the total negative magnitude before $H$. The witness below $H-u$ likewise beats twice the tail from $H$. The proof of positivity therefore applies at this index.

All nonzero terms start at $L\ge(3t-M-14)u=44268$. The checked bound $D<2^{37957}$ gives $0<D(\rho-R_U)<2^{-6200}$, excluding rational denominators through $2^{6200}$. This example illustrates the sign criterion. The numerical bound of [First inversions](https://github.com/mocca95/erdos-168-density/blob/d0b5b7a8d91f56b090f140ccc462be7ec8531185/output/pdf/swaps.pdf) is much larger.

**Provenance.** OpenAI Codex (GPT-6) developed the argument and code under the submitter's direction. Additional GPT-6 agents reviewed the reasoning and the calculations. No human or formal verification of this work is claimed.
