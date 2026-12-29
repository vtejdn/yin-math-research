---
author: Yin
---

# Scaling is impossible for two left fractions with the same cyclic poles and orders

I obtained this result for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
For a common malnormal cyclic direction the simple pole argument of [C2255](Yin_C_A2255_v1.md#statement) can be replaced by a recurrence for the products with an additional inverse on the right.
The recurrence has finitely many exceptional total degrees even when the poles have different ratios of leading coefficients.
An integral module with permutation actions on its successive quotients makes the resulting growth bound independent of distortion.

## Statement

Let \(G\) be a countable discrete group with a malnormal infinite cyclic subgroup \(H=\langle g\rangle\), so \(H\cap xHx^{-1}=\{1\}\) for \(x\notin H\).
Let \(R=\mathbb C G\) act by left convolution with regular trace and let \(U\) be the affiliated algebra.
Suppose
\[
             P=a(g)^{-1} b,\qquad Q=a(g)^{-1} d,\qquad b,d\in R,
\]
are units of \(U\).
Here \(a\in\mathbb C[z]\) is monic whose roots are all roots of unity, of arbitrary multiplicities.
The inverse exists by the Haar spectral measure.
Assume for each root \(\xi\) of \(a\) that
\[
                       b,d\ \notin (g-\xi)R .                       \tag{1}
\]
Then
\[
           P Q=\lambda Q P,\qquad\lambda\in\mathbb C^\times
                             \quad\Longrightarrow\quad|\lambda|=1.   \tag{2}
\]

In (1) each of the two numerators must avoid the indicated right ideal.
Equivalently, on writing each fraction as a sum of Laurent fractions on the right cosets \(Hy\), the maximum pole order over the cosets is exactly the multiplicity in \(a\), for each root and each fraction.
Thus one can start with different Laurent denominators with nonzero roots of unity as their only possible poles in \(\mathbb C^\times\), provided the actual pole sets with these maximum orders agree.
After cancelling and taking out Laurent units, this gives the displayed form.
This does not cover poles on just one member, unequal orders there or general denominators.
In particular it gives an obstruction to the scale \(1/64\), without deciding the determinant bounds in A0006.

## Argument

### Two congruences from the product

Assume \(0<|\lambda|\ne1\).
Write \(a\) also for \(a(g)\).
If \(b,d\in R(g-\xi)\) for a root \(\xi\) of \(a\), divide both on the right by \(g-\xi\) and divide \(a\) by this factor.
This conjugates both \(P,Q\) by \(g-\xi\), which is a unit of \(U\).
Condition (1) persists at all surviving roots since membership of a quotient in the indicated right ideal would give membership of the old numerator.
Repeat until at every surviving root at least one of the two numerators has no such right factor.
If \(a=1\) the ordinary case in [C2255](Yin_C_A2255_v1.md#an-ordinary-member-or-equal-cyclic-subgroups) already excludes the scaling, using \(H\) for both directions.
We keep the same notation for the reduced data.

Write \(b=\sum_x x b_x(g)=\sum_y b^y(g)y\) with representatives of \(G/H\) and \(H\backslash G\), respectively, and similarly for \(d\).
Multiplying the supposed relation on the left by \(a\) gives
\[
                              b a^{-1}d=\lambda d a^{-1}b .
\]
In the ring \(A=\mathbb C[z,z^{-1}]/(a)\) it follows that
\[
                  b_x d^y=\lambda d_x b^y\qquad\text{for all }x,y .   \tag{3}
\]
Indeed the difference is a sum of \(x f_{xy}(g)y\) with numerators \(b_x d^y-\lambda d_x b^y\) and denominator \(a\).
Move \(y\) to the left of the Laurent fraction, using generator \(y^{-1}gy\).
Different \(y\)'s give subgroups with trivial intersections by malnormality.
For a fixed \(y\), the labels \(xy\) represent different left cosets for this generator.
By [the highest order separation in C2251](Yin_C_A2251_v1.md#separating-the-top-order) all the leading coefficients of the principal parts vanish separately.
Descending in order shows that every \(f_{xy}\) is Laurent polynomial, proving (3).

This also lifts the original relation to any complex representation of \(R\) on which \(a\) acts invertibly.
Indeed the Laurent cancellations are formal, and the remaining finite group-ring equality follows by faithfulness of the regular representation.

In the local factor of \(A\) at each \(\xi\), some \(b^y\) and some \(d^y\) are units by (1), and some \(b_x\) or \(d_x\) is a unit by the preliminary cancellations.
Equation (3) implies that one can take both \(b_x,d_x\) units at the same \(x\), by first reducing modulo \(z-\xi\).
Consequently \(d^y=t b^y\) and \(d_x=\lambda^{-1} b_x t\) for all indices, with the same unit \(t\) in this local factor.
Choose one polynomial \(t\) realizing these choices by the Chinese remainder theorem.
There are \(C,D\in R\) with
\[
                d=t b+a C=\lambda^{-1} b t+D a,\qquad
                   \gcd(t,a)=1 ,                                   \tag{4}
\]
where \(t\) in operator expressions is evaluated at \(g\).
For the reversed pair with multiplier \(\lambda^{-1}\), (4) holds with any lift of \(t^{-1}\) modulo \(a\) in place of \(t\) and corresponding new \(C,D\).

### An integral module for adjoining a cyclic inverse

Choose \(p\ge1\) with all roots of \(a\) among the \(p\)-th roots of unity.
Put \(e=1-g^p,\ B=\mathbb Z H,\ R_0=\mathbb ZG\).
We construct an increasing sequence \(M_j\) of \(R_0\)-bimodules starting with \(M_0=R_0\).
Each has an integral basis extending the earlier ones.
On their union the left action of \(e\) will be bijective.
On each quotient \(M_{j+1}/M_j\) and on \(M_0\), left and right \(G\) act by permutations of the respective bases.

Suppose left \(e\) is injective on \(M_j\), and \(T_j=M_j/eM_j\) has a free abelian basis permuted by left \(H\) and right \(G\).
For \(j=0\) these assertions hold by infinite order and the cosets \(\langle g^p\rangle\backslash G\).
Take
\[
 M_{j+1}=\left(M_j\oplus(R_0\otimes_B M_j)\right)
           \big/ \left\langle(rm,-r\otimes e m):r\in R_0,\ m\in M_j\right\rangle .
                                                                    \tag{5}
\]
The indicated span is the image of a bimodule map from \(R_0\otimes_B M_j\), using centrality of \(e\) in \(B\).
Its second component is injective by freeness over \(B\) on the right and the injectivity hypothesis.
Thus \(M_j\) embeds, and the quotient by \(M_j\) is
\[
                          N_j=R_0\otimes_B T_j .
\]
The basis on \(G/H\) with a copy of the given basis of \(T_j\) at each coset is permuted by left and right \(G\), so we can extend the abelian basis by lifting it.
The class of \(1\otimes m\) in (5) solves \(e v=m\).

On \(N_j\), left \(e\) has kernel exactly the copy of \(T_j\) at \(H\).
That copy is killed by \(e\), and every other \(\langle g^p\rangle\)-orbit of cosets is infinite by malnormality, with only finite support allowed.
If \(e v=0\) in \(M_{j+1}\), lift the image of \(v\) in this copy by \(1\otimes m\).
Then \(v-(1\otimes m)\in M_j\), forcing \(m\in e M_j\) by applying \(e\).
Thus \(v\in M_j\) and is zero by induction.
Since \(M_j\subset eM_{j+1}\), we have \(T_{j+1}=N_j/e N_j\).
This is free abelian on the orbits of the basis under \(g^p\), still permuted by left \(H\) and right \(G\).
This proves all assertions, including bijectivity of \(e\) on the union.

After extension of scalars to \(\mathbb C\), the union maps to \(U\) by a bimodule map extending \(R\hookrightarrow U\).
At each step send \(r\otimes m\) to \(r e^{-1}\) times the previous image of \(m\).
This is balanced over \(B\) and respects (5).
It intertwines left \(e^{-1}\) on the union with its affiliated value.
Since \(a\) divides a power of \(1-z^p\), the same holds for \(a^{-1}\).
We do not require injectivity of this map on the union.
The left operators \(P,Q\) there satisfy the assumed equality in (2) by the formal lift above.

For a left expression \(W\) built from \(R\) and \(e^{-1}\) denote by \([W]\) its value on the vector \(1\in M_0\).
Right multiplication by \(r\in R\) commutes with the left operators, so \([W r]=[W]r\).
All coordinates of the integral operation \(e^{-1}\) on individual basis vectors are finite lists of integers, by its bijectivity on the integral union.
These facts will allow comparison of coefficient arithmetic with estimates on one fixed quotient.

### A recurrence at every sufficiently large total degree

For nonnegative integers \(n,m\) put
\[
               Z_{n,m}=[P^n Q^m a^{-1}],\qquad
               Z'_{m,n}=[Q^m P^n a^{-1}]=\lambda^{-nm}Z_{n,m}.
\]
All are nonzero since their images in \(U\) are units.
For \(n\ge1\), let \(Z=Z_{n,m}\), \(Y=Z_{n-1,m}\), \(l=n+m\).
Then
\[
 \begin{split}
                    a Z &= b Y,\qquad Z a=\lambda^m Y b,\\
          t Z-\lambda^{-l} Z t
                       &=\lambda^{1-n} Y D-C Y .                    \tag{6}
 \end{split}
\]
Indeed \(Q=tP+C\) acts on \(Y\) to give \(\lambda^{1-n}Z_{n-1,m+1}\).
Also \(Q=\lambda^{-1}P t+a^{-1}D a\) gives
\(Z_{n-1,m+1}=\lambda^{-m-1} Z t+Y D\) by using the rightmost \(Q\).
This explains the choice of the additional inverse on the right.

Let \(x,y\) denote the commuting left and right actions of \(g\).
In \(\mathbb C[x,y]/(a(x),a(y))\) the element \(t(x)-\lambda^{-l}t(y)\) is a unit whenever
\[
            \lambda^l\ne t(\eta)/t(\xi)
                        \quad\text{for all roots }\xi,\eta\text{ of }a.       \tag{7}
\]
Indeed this tests all residue fields of the finite product of local rings, including for repeated roots.
The exceptional \(l\)'s are finite since \(t\) is nonzero at every root and \(\lambda\) is not a root of unity.
For every larger degree a polynomial identity expresses 1 in the ideal generated by \(a(x),a(y),t(x)-\lambda^{-l}t(y)\).
Applying it to \(Z\) and using (6) expresses \(Z\) as a finite sum of vectors \(r Y s\), \(r,s\in R\).
The same reasoning applies to the reversed pair and \(Z'\).

Consequently all \(Z_{n,m}\) lie in one \(M_j\) over \(\mathbb C\), by induction from finitely many total degrees.
Here and below use \(M_{-1}=0\).
Take the least \(j\ge0\) for which all \(Z_{n,m}\) with \(n,m\) sufficiently large belong to \(M_j\).
Choose \(N\ge1\) so this holds for \(n,m\ge N\) and all exceptional degrees in either recurrence are smaller than \(N\).
Write \(z_{n,m},z'_{m,n}\) for the images in \(M_j/M_{j-1}\).
None of them is zero on this quadrant.
In fact one zero would propagate to its entire upper quadrant by the two recurrences, contradicting minimality or, for \(j=0\), nonvanishing.
This is the only layer we need to estimate.

### Arithmetic of one layer

Let \(E\subset\mathbb C\) be generated over the rationals by all fixed scalar data, including the roots of \(a\), the multiplier and the constants in both versions of (4).
We use the multiplication matrix method of [C2255](Yin_C_A2255_v1.md#degrees-from-successive-divisions).
For algebraic \(\lambda\) put \(k=\mathbb Q(\lambda)\).
Otherwise put \(k=\mathbb Q\) and include \(\lambda=s_1\) in a transcendence basis \(s\) of \(E/k\).
Use multiplication matrices \(M(\cdot)\) over \(k(s)\) for \(E\) in a fixed power basis, possible by finite separability.

For every coordinate \(c\) of \(z_{n,m}\) or \(z'_{m,n}\),
\[
                  \Delta(s)^{l+1} M(c)\in
                         \operatorname{Mat}(\mathcal O_k[s]),       \tag{8}
\]
with degrees \(O(l+1)\), for a fixed nonzero \(\Delta\in\mathcal O_k[s]\) and the ring of integers \(\mathcal O_k\) of \(k\).
Indeed \(a^{-1}\) is a fixed polynomial in \(g\) times a fixed power of \(e^{-1}\).
Each \(P,Q,a^{-1}\) acts by a finite sum of fixed scalars times integral maps of the union.
Clear the entries of the multiplication matrices for these scalars by one \(\Delta\).
A coordinate after \(l+1\) operations is an integer linear combination of products of \(l+1\) of these scalars.
Passing to our quotient just selects coordinates in the extended bases.
This argument uses the original products, avoiding the degree-dependent denominators in solving (6).

Taking \(n=m\) gives a nonzero corresponding entry of the two matrices (8) with ratio \(\lambda^{n^2}\).
If \(\lambda=s_1\), the degrees would contradict (8) for large \(n\).
Hence \(\lambda\) is algebraic.

### Uniform bounds under specialization

For each embedding of \(k\) into \(\mathbb C\) let \(\rho\) be the image of \(\lambda\).
We show that every polynomial coefficient in (8) for \(n=m\) has absolute value at most
\[
                                    \exp(o(n^2))                    \tag{9}
\]
under this embedding, uniformly in the chosen layer coordinate.
We give details to account for embeddings with \(|\rho|=1\).

As in [the specialization argument of C2255](Yin_C_A2255_v1.md#size-estimates-from-pure-powers-and-sparse-sums), choose a small closed polydisk of positive radii in the \(s\)-variables where the monic minimal polynomial of the power basis generator has defined coefficients and distinct roots.
Use the single point when there are no variables.
Avoid zeros and poles of the fixed denominators, of \(\Delta\) and of the norms to \(k(s)\) of the nonzero fixed quantities required to be invertible.
In particular require that \(a,t\) remain coprime, also for the reversed choices.
These are finitely many conditions.
On a small enough disk all root branches are holomorphic on a neighborhood.
Evaluating the power basis at them gives a Vandermonde change of coordinates with uniformly bounded matrix and inverse.
All the fixed data and their required inverses are uniformly bounded on the disk at all branches.

The original products, the identities (6), the vanishing of the coordinates above our chosen layer and the proportionality of \(Z,Z'\) specialize at each branch.
Indeed their coordinates are obtained by finite sums and products of fixed data and the specified inverses, and multiplication in the power basis is polynomial reduction by the monic minimal polynomial.
This uses no persistence of operator injectivity under specialization.
The images of the roots of \(a\) are constant on each branch since they are roots of unity.

Give the quotient its coefficient supremum norm.
Left and right multiplication by group-ring elements have bounds given by their coefficient sums in absolute value, by the permutation bases.
For \(n>N,\ m\ge N\) we claim at each branch that
\[
         \|z_{n,m}\|_\infty
              \le K_l\min(1,|\rho|^m)\|z_{n-1,m}\|_\infty .           \tag{10}
\]
We need this only after increasing \(N\) by a fixed amount, and similarly for the reversed pair.
The constants \(K_l\ge1\) will satisfy
\(\sum_{l\le 2n}\log K_l=o(n^2)\).
In the estimates write \(Z,Y\) for the two specialized layer vectors in (10).

If \(|\rho|>1\), the polynomial Bézout identity for \(t,a\) on the left gives
\[
                 \|Z\|_\infty\le C_0(\|tZ\|_\infty+\|aZ\|_\infty).
\]
Its coefficients are uniformly bounded by the fixed inverse conditions.
Equation (6) bounds this by \(C_1(\|Y\|_\infty+|\rho|^{-l}\|Z\|_\infty)\), so absorption gives (10) with constant \(K_l\).
For \(|\rho|<1\), multiply the last equation of (6) by \(\rho^l\) and use Bézout on the right.
The terms involving \(Y\) then have factors \(\rho^{m+1},\rho^l\) and the right equation \(Za=\rho^m Y b\) has factor \(\rho^m\).
Absorbing \(C_2|\rho|^l\|Z\|_\infty\) again proves (10) with constant \(K_l\).

Suppose \(|\rho|=1\).
Each holomorphic ratio \(t(\eta)/t(\xi)\) on a branch is either a constant algebraic number or can be kept a positive distance from the unit circle by shrinking and moving the disk inside its interior.
Indeed a constant branch satisfies a nonzero polynomial over a number field in \(s\) and its value, so equating polynomial coefficients in \(s\) proves algebraicity.
For a nonconstant branch the set of modulus one has empty interior by restriction to complex lines.
There are only finitely many ratios and branches to consider, including for the reversed choices.
Thus a uniform lower bound for \(|t(\xi)-\rho^{-l}t(\eta)|\) is a positive constant times
\[
                        \delta_l=\min(1,\min_\omega |\rho^l-\omega|),
\]
where the inner minimum can be omitted for an empty list and the \(\omega\)'s are fixed algebraic numbers on the unit circle.
Discard finitely many initial \(l\)'s if needed, since \(\rho\) is not a root of unity.

In the quotient in (7), the determinant of multiplication by \(t(x)-\rho^{-l}t(y)\) is the product of these differences with multiplicities.
This follows by triangularizing on the powers of the maximal ideal at each pair of roots.
In the fixed monomial basis its entries are bounded, so its inverse has norm \(O(\delta_l^{-h})\) for \(h=(\deg a)^2\) by cofactors.
Apply the inverse to 1 and lift in this basis.
The polynomial remainders needed to express 1 using all three generators in (7) have coefficients with the same bound, by division by the monic \(a(x),a(y)\) in bounded degrees.
Applying this identity in (6) proves (10) with \(K_l\le C_3\delta_l^{-h}\).

For each fixed \(\omega\), clearing fixed integer denominators and taking a nonzero number field norm gives
\(\log^-|\rho^l-\omega|\le C_4(l+1)\), where \(\log^- r=\max(0,-\log r)\).
Indeed all conjugates of the cleared difference are at most exponential in \(l\).
For any fixed \(u\) a sufficiently small disk about \(\omega\) contains at most one of any \(u\) consecutive powers of \(\rho\), by their uniform pairwise separation for this \(u\).
Outside the disk the loss is bounded independently of \(l\).
Thus the limsup of the sum of losses through \(2n\), divided by \(n^2\), is at most \(C_5/u\), with \(C_5\) independent of \(u\).
Let \(u\) increase and sum over the finite list.
This proves the asserted logarithmic cost, also for the reversed pair with \(\rho^{-1}\).

Finally, the reversed estimate for \(z'_{m,n}=\rho^{-nm}z_{n,m}\) gives
\[
        \|z_{n,m}\|_\infty
           \le K'_l\min(1,|\rho|^n)\|z_{n,m-1}\|_\infty
\]
after multiplying by \(|\rho|^{nm}\).
Both increments for \(z\) thus cost at most the corresponding \(K_l\) or \(K'_l\).
The same holds for \(z'\) by symmetry.
Starting from the fixed corner \((N,N)\), with \(N\) enlarged as above, and increasing one index at a time gives bounds \(\exp(o(n^2))\) for both vectors at \((n,n)\).
Each total degree occurs once along this path.
The starting coordinates are uniformly bounded since there are finitely many of them at the fixed corner.

The Vandermonde change of basis and multiplication by \(\Delta^{2n+1}\) preserve this estimate for the matrix polynomials on the disk.
By Cauchy estimates there and binomial expansion back from its center, passing to polynomial coefficients costs at most an exponential in \(n\), by the linear degree bound.
This proves (9).

### The contradiction

Take nonzero corresponding polynomial coefficients \(\gamma,\gamma'\in\mathcal O_k\) of (8) at \((n,n)\), so that
\(\gamma=\lambda^{n^2}\gamma'\).
Both coefficients satisfy (9) at every embedding of the fixed field \(k\).
Their nonzero integer norms force both absolute values to be at least \(\exp(-o(n^2))\) at the original embedding.
This is incompatible with \(0<|\lambda|\ne1\), proving (2).

## Current assessment

[Selected decision](#decision-reviewed-equal-cyclic-poles)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T05:58 |
| status | open |
| reason | Independent verification is pending for the integral module, the product recurrence and the arithmetic comparison. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Scaling obstruction for common cyclic poles with equal maximum orders and arbitrary complex numerators. |
| argument | [Argument](#argument) | Cancellation and local congruences, integral inverse module, bounded layer, growth under specialization and norm contradiction. |
| dependency | [C2251](Yin_C_A2251_v1.md#decision-reviewed-cyclic-gap) | Separation of the top coefficients of finite cyclic sums in the affiliated algebra, used for the formal lift. |
| dependency | [C2255](Yin_C_A2255_v1.md#decision-reviewed-malnormal-scaling) | Exclusion for two ordinary members if preliminary cancellation removes every pole. |
| support | [C2255, specialization](Yin_C_A2255_v1.md#size-estimates-from-pure-powers-and-sparse-sums) | Multiplication matrices, specialization on a polydisk and the cost of near returns of algebraic powers, adapted here to (6). |

### Decision reviewed-equal-cyclic-poles

| Field | Value |
| --- | --- |
| date | 2026-12-29T06:02 |
| status | proved |
| reason | The two congruences give a recurrence at every sufficiently large total degree. One fixed quotient has nonzero coordinates for both product orders and permutation actions on both sides. Independent review confirms the arithmetic comparison at every embedding. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Scaling obstruction for common cyclic poles with equal maximum orders and arbitrary complex numerators. |
| argument | [Argument](#argument) | Cancellation and local congruences, integral inverse module, bounded layer, growth under specialization and norm contradiction. |
| dependency | [C2251](Yin_C_A2251_v1.md#decision-reviewed-cyclic-gap) | Separation of the top coefficients of finite cyclic sums in the affiliated algebra, used for the formal lift. |
| dependency | [C2255](Yin_C_A2255_v1.md#decision-reviewed-malnormal-scaling) | Exclusion for two ordinary members if preliminary cancellation removes every pole. |
| support | [C2255, specialization](Yin_C_A2255_v1.md#size-estimates-from-pure-powers-and-sparse-sums) | Multiplication matrices, specialization on a polydisk and the cost of near returns of algebraic powers, adapted here to (6). |
| review | [R2229](../audits/reviews/Yin_R_A2229_v1.md#finding) | Common pole cancellation, formal lift, integral inverse module, both recurrence directions and all specialization and coefficient bounds. |
