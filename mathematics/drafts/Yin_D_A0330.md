---
author: Yin
---

# DoS on disjoint intervals of finite integral Gram determinants

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S110](../strategies/Yin_S_A0110.md#next-discriminating-step-and-decision-conditions) and [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I tested whether one can pay for the dyadic losses of a single pencil by using disjoint intervals of its finite Gram determinants.
For coordinate windows there is an obstruction even if one chooses the columns anew at each depth and uses the full sum over primes.
A change of the equations preserves the whole kernel projection and makes the losses on every finite set of row coordinates decay at the fastest possible geometric rate.
The same estimate holds for general finite blocks of columns with a factor measuring their support per independent column.

## What would suffice

Use left convolution over a torsion-free discrete group \(H\), group probability trace \(\tau\) and its sum \(\mathrm t\) on matrix diagonals.
Let \(L=[T\ \ E]\) have \(m\) rows and \(m+1\) columns over \(\mathbb ZH\), with \(T\) square injective, \(Z=LL^*\ge\delta I\) for some \(\delta>0\), and \(\|L\|_{\ell^1}\le K\) for an integer \(K\ge1\).
Write
\[
 D=1-E^*Z^{-1}E,\qquad M(c)=Z+cTT^*,\qquad
 f_j(t)=\log\frac{2(1+2^jt)}{1+2^{j+1}t},\qquad j\ge0.
\]
The regular loss over one interval of the pencil in [L169, Proposition 1](../ledger/Yin_L_A0169_v1.md#subordination-collapse-to-g) is
\[
 b_j=m\log 2+\mathrm t\log M(2^j)-\mathrm t\log M(2^{j+1})
     =\tau f_j(D)+(m-1)f_j(1).                                      \tag{1}
\]
Indeed, writing \(W=Z^{-1/2}E\), the congruence by \(Z^{1/2}\) in \(M(c)=Z^{1/2}(I+c(I-WW^*))Z^{1/2}\) contributes the same \(\mathrm t\log Z\) at both endpoints by determinant multiplicativity.
The traces of positive powers of \(WW^*\) and \(W^*W\) agree by cyclicity, so continuous functional calculus gives the stated correction at \(1\).
Here \(T^*\) is injective by polar decomposition and equality of the two support traces, hence so is \(I-WW^*=Z^{-1/2}TT^*Z^{-1/2}\).
The eigenspaces of \(WW^*\) and \(W^*W\) at \(1\) correspond under \(W^*\) and \(W\), giving injectivity of \(D\).

For \(0<t\le1\) put \(u=(1+2^jt)^{-1}\).
Then \(u/2\le f_j(t)=-\log(1-u/2)\le u\), so (1) measures the dyadic resolvent in [C2167 v2](../claims/Yin_C_A2167_v2.md#decision-reviewed-resolvent-conductance) up to constants and the displayed summable correction.
Telescoping and monotone convergence give
\[
 \sum_{j\ge0}b_j=\tau\log(1+D^{-1})+(m-1)\log 2                         \tag{2}
\]
in the extended reals.
The first term lies between \(-\tau\log D\) and \(-\tau\log D+\log 2\).
As in the [delay sum of C2269](../claims/Yin_C_A2269_v1.md#decision-reviewed-delay-sum), one needs the whole sum including the initial cost for uniformity.
Thus a summable bound for (1) would meet the individual test, and a bound depending only on \(m,K\) would meet the uniform test by [C1697](../claims/Yin_C_A1697_v1.md#decision-reviewed-surjective-coordinate).
For this last implication the bound must allow the output gap to vary, as distinguished from the fixed-gap condition in [C2731](../claims/Yin_C_A2731_v1.md#decision-reviewed-single-coordinate).

## The finite costs

For any such system write \(V\) for a block of \(r>0\) integral columns of height \(m\), independent as coefficient vectors.
Let \(F\) be the union of their group supports.
Set
\[
 X_V=[V^*TT^*V]_e,\quad Z_V=[V^*ZV]_e,\quad
 Q_{V,j}=Z_V+2^j X_V,\qquad
 b_{V,j}=\log\frac{\det(2Q_{V,j})}{\det Q_{V,j+1}}.                    \tag{3}
\]
The coefficient at \(e\) gives the ordinary Gram matrix of columns on the actual group.
In particular \(Q_{V,j}\) uses \(L^*V\) and \(2^j\) copies of \(T^*V\).
It is positive definite, as is \(X_V\).
For an integral positive definite matrix \(Q\), its logarithmic determinant is \(\sum_p\log p\sum_{a\ge1}\ell_{p,a}(Q)\) with [the rank losses of C1203](../claims/Yin_C_A1203_v1.md#the-rank-losses-at-the-primes), since each Smith factor contributes once for each prime power dividing it.
Thus (3) uses the complete signed difference of these finite sums.

With \(t_i\) the generalized eigenvalues of \(X_V\) relative to \(Z_V\), one has \(0<t_i\le1\) and \(b_{V,j}=\sum_i f_j(t_i)\).
Thus \(b_{V,j}\ge r/(2(1+2^j))\), explaining the fastest rate mentioned above.
For a full coordinate window \(V=(e_i g)_{1\le i\le m,\,g\in F}\), the translates give \(VV^*=|F|I\) in the group ring.
The sum over any disjoint intervals is at most
\[
 \sum_{j\ge0}b_{V,j}=\log\frac{\det(Z_V+X_V)}{\det X_V}
             \le m|F|\log(2K^2),                                     \tag{4}
\]
because \(\det X_V\) is a positive integer and the coordinate inclusion is isometric.
This supplies a finite total cost per site.
The question is whether such costs recover the regular losses across scales.

## Changing the equations while fixing the full regular test

Fix any modulus \(q\ge2\).
There is a torsion-free overgroup \(G\) and a system \(L'=P^* L\) of the same dimensions, with
\[
 L'L'^*\ge\delta I,\qquad
 \varepsilon(P)=1,\qquad P\equiv1\pmod q,\qquad
 \pi_{\ker L'}=\pi_{\ker L},
\]
where \(P\) acts on each row and \(\varepsilon\) is augmentation.
Its coefficient sum is bounded in terms of \(m,K,q\) alone.
For **every** block \(V\) over \(G\) as in (3), the costs for \(L'\) satisfy
\[
             b'_{V,j}\le C_0 |F|\,2^{-j} \qquad (j\ge0),              \tag{5}
\]
with \(C_0\) depending only on \(m,K\).
The global \(b_j\) are exactly unchanged, including at the first interval.
The modulus here can preserve any one prescribed congruence already imposed on \(L\), as relevant to [C2013](../claims/Yin_C_A2013_v1.md#decision-reviewed-congruence-graph).

To construct \(P\), set \(C=1+6\sqrt2 K^m\) and take \(d\) the square of an even integer with \(d>8C^2\).
Use the least such \(d\).
Let \(G=H*\mathbb F(a_1,\ldots,a_d)\).
This group is torsion-free since a cyclically reduced word of free product length at least two has powers of unbounded length and both factors are torsion-free.
Choose signs with \(\sum_i\epsilon_i=3\sqrt d\), possible by parity and size, and take
\[
             P=1+3q\sqrt d-q\sum_{i=1}^d\epsilon_i a_i.
\]
The norm of the signed sum is at most \(2\sqrt d\).
For each \(i\) split the input according to whether its reduced word begins with \(a_i^{-1}\).
The first parts belong to mutually orthogonal input spaces, so the sum of their translated norms is at most \(\sqrt d\) times the input norm.
The other parts have mutually orthogonal translated ranges, among the words beginning with \(a_i\), giving the same bound on the norm of their translated sum.
Consequently \(P\) is invertible by a geometric series, \(\|P^{-1}\|\le(1+q\sqrt d)^{-1}\), and \(\|P\|\le6q\sqrt d\).
Passing from \(H\) to \(G\) preserves the regular laws of the original matrices by decomposition into right cosets.
On this space \(P^*ZP\ge\delta P^*P\ge\delta I\), \(\ker(P^*L)=\ker L\), and \(P^*T\) stays injective.
The signs give the stated augmentation, all nonconstant coefficients are multiples of \(q\), and \(\|L'\|_{\ell^1}\le (1+3q\sqrt d+qd)K\).
Thus (1) gives equality of the losses for \(M'(c)=P^*M(c)P\) and \(M(c)\).

## Finite sets of rows

Write \(B=T^*P\), \(R=6q\sqrt d K\), and \(A=\sqrt2 K^{m-1}/(q\sqrt d)\), so that
\(\|B\|\le\|L^*P\|\le R\) and \(1+RA=C\).
At a single site \(g\) the map \(v\mapsto T^*(v\delta_g)\) has least singular value at least \(K^{1-m}\).
Its ordinary Gram matrix is integral and positive definite by injectivity, with determinant at least one and all eigenvalues at most \(K^2\).

For a finite nonempty set \(S\subset G\), join each site \(g\in S\) to the \(d+1\) right cosets
\[
                      Hg,\ Ha_1g,\ldots,Ha_dg .
\]
This bipartite graph is a forest.
Indeed, contract each edge from \(g\) to \(Hg\).
In the resulting graph the edge labelled \((i,g)\) runs from \(Hg\) to \(Ha_i g\).
Along a closed path each step multiplies a representative on the left first by an element of \(H\) and then by \(a_i^{\pm1}\).
For the product to lie in \(H\), free product reduction must start with cancellation of consecutive inverse free letters separated by the identity of \(H\).
This retraces the very same edge, excluding a reduced cycle.
The contracted edges themselves form disjoint stars, so a cycle before contraction would give a closed trail of distinct remaining edges.

For \(N=|S|\) and \(s\) components, there are \(dN+s\) coset vertices, counting just those incident to \(S\).
Hence the sum of the degrees of the cosets of degree at least two is at most \(2(N-s)\), since each such degree is at most twice its excess over one.
Delete the sites incident to at least \(d/2\) leaf cosets and call the remaining set \(S'\).
Then \(|S'|\le 4N/d\).
For \(y\) supported on \(S\), each leaf coset of a deleted site \(g\) receives in \(By\) just one term, a multiple of \(T^*(y(g)\delta_h)\) with \(h=g\) or \(a_i g\) and coefficient of modulus at least \(q\).
These output cosets are disjoint, giving \(\|By\|^2\ge(d/2)q^2 K^{2-2m}\sum_{g\in S\setminus S'}\|y(g)\|^2\).
Writing \(\chi\) for coordinate restriction extended by zero and using the triangle inequality for \(By-B\chi_{S\setminus S'}y\), we obtain
\[
       \|\chi_{S\setminus S'}y\|\le A\|By\|,\qquad
       \|B\chi_{S'}y\|\le C\|By\|.                                    \tag{6}
\]

Iterate with \(F_0=F\) and \(F_{n+1}=F_n'\), keeping the empty set empty.
For \(y\) supported in \(F\) and vanishing on \(F_n\), \(n\ge1\), (6) gives
\[
 \|y\|\le A\sum_{i=0}^{n-1} C^i\|By\|\le C^n R^{-1}\|By\|.
\]
It follows that \(\|By\|^2/\|L^*Py\|^2\ge C^{-2n}\) for nonzero such \(y\).
Inside the span of \(V\), vanishing on \(F_n\) imposes at most \(m|F_n|\) linear conditions.
The generalized eigenvalues \(t'_i\) in (3) for \(L'\) therefore satisfy
\[
 \#\{i:t'_i<C^{-2n}\}\le m|F|(4/d)^n\qquad(n\ge0),
\]
by intersecting the strict lower spectral subspace with these conditions, with \(n=0\) immediate.
Summing on successive intervals gives
\[
 \sum_i(t'_i)^{-1}
 \le r + m|F|\sum_{n\ge0} C^{2(n+1)}(4/d)^n
 \le m(1+2C^2)|F|.
\]
This proves (5) with \(C_0=m(1+2C^2)\), since \(f_j(t)\le 2^{-j}/t\).
The proof uses the actual translates of every coefficient and works for any common right translate of a block.
It also applies after sending each group element to its diagonal copy in any finite direct power of \(G\), since the distinct right cosets of that copy contribute disjoint forests and orthogonal output spaces.

## Failure of disjoint charging

At each local depth \(l\) allow an arbitrary finite list of blocks \(V_i\) for \(L'\), even without requiring the translated frame identity of C1203.
Normalize the sum of (3) by \(\sum_i r_i/m\), the frame constant when that identity holds, and denote the resulting cost by \(a_l\).
By (5),
\[
 a_l\le m C_0\,2^{-l}\,\frac{\sum_i |F_i|}{\sum_i r_i}.                \tag{7}
\]
Full coordinate windows have ratio \(1/m\), regardless of the window sizes.
Even allowing the ratio to grow as \(C_1 2^{(1-\eta)l}\) with any fixed \(0<\eta\le1\) gives a common bound \(a_l\le C_2 2^{-\eta l}\).

Start with \(H=\mathbb Z\wr\mathbb Z\), \(L=[1-(1-x_0)U\ \ 1]\) of [C2170 v2 (4)](../claims/Yin_C_A2170_v2.md#decision-reviewed-markov-wreath-profiles), with lamp \(x_0\) and shift \(U\).
Its square part is injective and its row gap is at least one.
After the above change, the same \(D\) gives \(b_j\asymp (j+1)^{-2}\) by (1) and the resolvent estimate there at \(s=j\log 2\).
In particular \(\sum_{J\le j<2J}b_j\asymp 1/J\).
No bounded multiple of the **entire** local tail starting at \(\lfloor\theta J\rfloor\) covers this interval for any fixed \(\theta>0\), even using different allowed blocks at every local depth.
For a comparison on the same interval one would need the maximum of the support ratios in (7) there to be at least a constant times \(2^J/J\).

There is also no transfer
\[
                   b_j\le K_1\sum_{l\in I_j}a_l
\]
for all large \(j\) with any finite \(K_1\) and any sets \(I_j\) of bounded overlap \(h\ge1\), even if the local depths can be reordered arbitrarily.
Among \(J\le j<2J\), at most \(J/2\) sets meet the first \(\lfloor J/(2h)\rfloor\) local depths.
The other indices require in total at least a constant times \(1/J\), while their available sum is at most \(K_1h C_2 2^{-\eta\lfloor J/(2h)\rfloor}/(1-2^{-\eta})\).
This contradiction also applies if each occurrence chooses its own blocks under the same growth bound.
Even for a comparison designed only for this one finite interval, with \(h,K_1\) fixed, (7) forces the supremum of the ratios used there to be at least a constant times \(2^{\lfloor J/(2h)\rfloor}/J\).
Indeed, replacing every ratio by that supremum in (7) leaves a geometric sum starting at \(\lfloor J/(2h)\rfloor\) to cover the same lower bound of order \(1/J\).

The obstruction concerns determinants formed **after restricting the row variables**.
Compression of the full inverse, unrestricted frames with much larger support per column, and separate redistribution of the individual prime terms are outside the comparison.
The wreath example has finite total loss.
In fact every input can be put in the form (5) without changing (1), so obtaining only the finite estimates leaves the original regular sum entirely open.
A return to this test needs an estimate that recovers the missing part of the full inverse or pays for the required large supports while retaining a finite total bound.
