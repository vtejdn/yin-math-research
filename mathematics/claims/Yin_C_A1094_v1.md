---
author: Yin
---

# Central specialization of a stably finite completed group algebra

For [A0008](../tasks/Yin_T_A0008_v2.md#contract) on 21 December 2026 UTC, I tested which exact points of [the spectrum](Yin_C_A1078_v1.md#definition) can coexist with a non-Archimedean norm.
An infinite central direction allows sharply different answers before specialization, at one, and at every other unit.
Even a faithful isometric map into a domain can lose the entire exact spectrum after adjoining one central inverse and completing.
The finite order question arose in the delegated investigation [C1090](Yin_C_A1090_v1.md#the-examples-with-central-torsion).

## Statement

For a prime \(p\) and a discrete group \(J\), use
\[
  \mathcal B_p(J)=\varprojlim_s(\mathbb Z/p^s)J,\qquad
  D_p(J)=\mathcal B_p(J)[1/p]=c_0(J,\mathbb Q_p)
\]
with convolution and the maximum coefficient norm, as in [C761](Yin_C_A0761_v1.md#separated-powers-in-the-completed-ring).
The last space consists of families having finitely many entries above every positive norm threshold.
An exact point here means a normalized Sylvester matrix rank.
We use its algebraic axioms over these coefficient rings, with no topological condition unless specified.
Use \(H,Q,L_0,P\) from [C1091](Yin_C_A1091_v1.md#statement), including the [restricted product with the identified center](Yin_C_A1091_v1.md#one-central-element-for-all-moduli) denoted there by \(L_0\).
For \(J=H,L_0,P\) put \(Z=\langle z\rangle\), \(t=1-z\), \(D=J/Z\).

1. For **every** prime \(p\), \(D_p\) of each finite mixed product of the \(H,Q,L_0,L_0/Z\) is stably finite.
   This holds also on subgroups and finite index overgroups, and one may include the unextended punctured groups of [C755](Yin_C_A0755_v1.md#statement) in the product.
   All \(D_p(J)\) for \(J=H,L_0,P\) are domains.
   Each has at least the point given by augmentation.
   We make no stable finiteness assertion for \(D_p(P)\) here.

2. Let \(K\) be a complete valued extension of \(\mathbb Q_p\), with non-Archimedean absolute value and associated real valuation \(v(p)=1\), \(v(0)=+\infty\).
   For a unit \(\lambda\in K\) of absolute value one, specialize \(z\) to \(\lambda\).
   The resulting completed twisted algebra
   \[
                         B_\lambda=c_0(D,K;\lambda)
   \]
   defined below is a domain with multiplicative norm.
   For \(J=L_0,P\), **every** \(\lambda\ne1\) gives a factorization of some identity through fewer columns, so there is no exact point.
   For \(J=H\) the same holds at its construction prime when \(v(1-\lambda)<r\) and \(M<N\) in [C1091 (1)](Yin_C_A1091_v1.md#statement).
   At \(\lambda=1\) there is always the augmentation point, and the algebra is stably finite for \(J=H,L_0\).

3. For each real \(w\ge0\) there is such a specialization with \(v(1-\lambda)=w\) giving an **injective** homomorphism \(D_p(J)\rightarrow B_\lambda\), isometric when \(w=0\).
   The norm closure of the image of \(D_p(J)[t^{-1}]\) in \(B_\lambda\) already has no exact point and fails stable finiteness whenever the obstruction in part 2 applies.
   This failure for the closure makes no assertion about the algebraic localization itself.
   In particular the single group \(L_0\) works at every prime and every finite \(w\), with stable finiteness before localization even on powers.
   Also each nonzero element of \(D_p(J)\) is nonzero at all but finitely many unit specializations in any fixed \(K\).

4. Suppose instead \(J_l=J/\langle z^l\rangle\), \(l\ge1\).
   On every finite power \(D_p(J_l^j)\) is directly finite.
   Its idempotents all belong to \(\mathbb Q_p[(Z/lZ)^j]\).
   For \(J=L_0,P\) and \(l>1\), it fails stable finiteness at **every** prime.
   For \(J=H\) with the original grid at its construction prime, stable finiteness holds exactly at \(l=1\).
   These failures already hold in the rational subring \(R_p(J_l^j)[1/p]\) of [A0008](../tasks/Yin_T_A0008_v2.md#original-question).
   For instance at \(p=2\), \(J=H\) with original grid, \(l=2\), every \(\mathcal B_2(J_l^j)\) is stably finite, and inverting two destroys this property.

## Argument

### Passing to the completion and inverting the prime

The coefficient description follows by taking the compatible coefficients at all precisions and allowing a common denominator.
Finite sums are dense and multiplication is contractive in the two factors, by the ultrametric inequality.
The same calculations define \(c_0(J,K)\), with \(K\) as in part 2.
In each case a group homomorphism induces a contraction by summing on fibers.
Subgroups give isometric inclusions.
If \(J'\le J\) has finite index \(d\), the regular matrix representation on the right \(K[J']\)-module \(K[J]\) in a coset basis embeds \(c_0(J,K)\) into \(M_d(c_0(J',K))\).
Indeed the entries are sums on distinct basis labels in each column, with no identifications within a column, and one column already recovers all coefficients.

Stable finiteness passes from all members of a directed family of subgroups to the completed ring of the union.
For a square pair \(X Y=I\) approximate both simultaneously by \(X_i,Y_i\) in such subgroups.
Then \(X_iY_i\rightarrow I\), so eventually these products have inverses in the respective completed rings by a geometric series, with inverses tending to \(I\).
Stable finiteness there gives
\[
                        Y_i(X_iY_i)^{-1} X_i=I.
\]
Take the limit to get \(YX=I\).
Also for a residually finite group \(B\), the maps to \(K[B/B']\) for normal finite index \(B'\) separate \(c_0(B,K)\).
Scale a nonzero family to norm one by one of its coefficients, and separate the finitely many labels of norm one.
No other coefficient can cancel a unit in the resulting residue calculation.
Thus this completed algebra is stably finite by embedding into a product of finite matrix algebras.

We give a kernel argument allowing nonsplit extensions.
Suppose \(N\lhd U\) is free abelian, free, or a finite direct product of such groups.
Then the ideal
\[
             I=\ker(c_0(U,K)\longrightarrow c_0(U/N,K))
\]
has separated powers.
Take representatives of the cosets \(N x\) and apply the expansion of [C744 v2](Yin_C_A0744_v2.md#separated-powers) on each coefficient family indexed by \(N\).
A basis letter goes to \(1+X_i\).
In a product, use successive blocks of variables, commuting between the direct factors.
Injectivity on finite sums over a residue field follows one factor at a time by fixing the monomials in the other blocks and using the single factor assertion.
Each individual expansion coefficient is a continuous linear functional of norm at most one, since its weights are integers.
These coefficients still separate the completed space.
As above, scale a nonzero family to norm one and use the nonzero finite reduction on some coset.

The ideal \(I\) is the closure of its finite sums.
Approximate by a finite sum and subtract the lift of its coset sums at the representatives, whose norm is at most the initial error.
Finite products of \(h\) such elements expand with all terms of degree less than \(h\) zero on every coset.
In fact the augmentation ideal of \(K[N]\) is invariant under conjugation by \(U\), so the coefficient on each coset belongs to its \(h\)-th power.
This uses no condition on products of the representatives.
By continuity the same vanishing holds on \(I^h\).
Separation follows.
If the quotient algebra is stably finite, the idempotent defect of a square inverse pair over \(c_0(U,K)\) therefore vanishes, being a matrix over every \(I^h\).

For a finite product of the indicated \(Q\)'s and punctured groups the kernel of the map onto the product of their residually finite label groups is a product of free groups, by [C755](Yin_C_A0755_v1.md#statement) and [C1091](Yin_C_A1091_v1.md#statement).
A finite central product of the \(H\)'s, identifying their specified generators as in \(L_0\), has infinite cyclic kernel over the corresponding product of \(Q\)'s.
Ordinary products of these central products add only a free abelian kernel.
Apply the kernel calculation twice and then directed unions to include \(L_0\) and \(L_0/Z\).
This proves all the asserted stable finiteness results for these groups over \(K\).

### Scalar products and matrix factorizations

Choose representatives \(s(x)\) of the quotient \(D\) with \(s(1)=1\) and write
\(s(x)s(y)=z^{c(x,y)}s(xy)\).
In \(B_\lambda\) the product of the basis vectors at \(x,y\) is \(\lambda^{c(x,y)}\) times the basis vector at \(xy\).
This gives an associative contractive product on finite sums, hence on the completion.
The specialization is the contractive ring map
\[
   \Phi_\lambda(f)(x)=\sum_{n\in\mathbb Z} f(z^n s(x))\lambda^n .
                                                                    \tag{1}
\]
It is defined first on finite sums, then by continuity.
Choosing a different section multiplies the coordinates by units of absolute value one, giving an isometric identification.

For two norm one elements the reductions are nonzero finite sums over the residue field in the corresponding twisted algebra.
Their product is nonzero by [the extremal product argument of C756](Yin_C_A0756_v1.md#scalar-tests-with-a-central-subgroup).
Here \(D\) is diffuse, including for the restricted product by the finite product argument and finite supports.
This proves multiplicativity of the norm by scaling, also in the untwisted algebra of each diffuse \(J\).
In particular all these rings are domains.
At \(\lambda=1\) the twisted algebra is just \(c_0(D,K)\).

Take a congruence of [C1091](Yin_C_A1091_v1.md#statement) with \(M<N\) at \(p^r\) where \(v(1-\lambda)<r\), and lift the factors integrally.
After specialization,
\[
   \Phi_\lambda(U)\Phi_\lambda(V)=(1-\lambda)
               \left(I_N+\frac{p^r}{1-\lambda}\Phi_\lambda(B)\right)
\]
for an integral matrix \(B\).
Use the maximum entry norm on matrices.
The perturbation of \(I_N\) has norm less than one, giving an inverse by a geometric series.
Both the inverse of \(1-\lambda\) and the series lie in the stated closure of the localized image.
Thus \(I_N\) factors through \(M\) columns there and in the whole algebra.
This contradicts \(N\le M\) required by any normalized Sylvester rank.
It also gives a one-sided inverse failure in size \(M\).
Restrict the first factor to the first \(M\) rows and the second to the first \(M\) columns.
The next column of the second factor is nonzero and killed by the restricted first factor.
For \(L_0,P\), one can take \(r\) arbitrarily large, so only \(\lambda=1\) is excluded.

### Faithful specializations and exceptional values

For a real \(w\ge0\), on \(\mathbb Q_p[T]\) take the valuation
\[
               v_w\left(\sum_i a_i T^i\right)=
                              \min_i\{v_p(a_i)+i w\}.
\]
It is multiplicative in additive notation.
The coefficient at the sum of the **first** two minimizing indices has a unique term of least weighted valuation.
Extend to the rational function field by subtracting valuations and take its completion \(K\).
Let \(\lambda=1+T\), so \(|\lambda|=1\) and \(v_w(1-\lambda)=w\).

When \(w=0\) the residue of \(T\) is transcendental over the prime field by the formula for \(v_w\).
In (1) a nonzero finite reduction of a normalized family stays nonzero as a Laurent polynomial in \(1+T\) at some \(x\).
Thus the map is isometric.
For \(w>0\), take a nonzero coefficient family on one coset, scaled to norm one and written \((a_n)_{n\in\mathbb Z}\).
Then in \(K\)
\[
      \sum_n a_n(1+T)^n=\sum_{i\ge0} b_i T^i,\qquad
                   b_i=\sum_n a_n\binom ni\in\mathbb Z_p .
\]
This holds by binomial expansion on finite Laurent sums, also for negative exponents since \(|T|<1\).
The tails in \(n\) have uniformly small coefficients at all \(i\), giving the formula by continuity.
Some \(b_i\) is a unit.
Indeed reduction modulo \(p\) expands a nonzero finite Laurent polynomial at one, injectively by clearing its monomial denominator.
Since the \(b_i\) are bounded and \(w>0\), the minimum of \(v_p(b_i)+i w\) is finite and achieved within a finite initial segment with the later terms strictly above it.
Hence the series has this finite valuation.
This proves injectivity.

For a fixed field \(K\), a nonzero family in (1) on one coset gives a nonzero restricted Laurent series \(f(X)\in c_0(\mathbb Z,K)\).
It has only finitely many distinct unit zeros.
Normalize it to norm one.
If \(f(\mu)=0\), divide by \(X-\mu\) by summing
\((X^n-\mu^n)/(X-\mu)\) with the original coefficients.
For every integer \(n\) these Laurent polynomials have norm at most one, so the quotient belongs to the same ring and has norm one by the product formula for the norm.
The reduction is a nonzero Laurent polynomial.
Its largest exponent minus smallest decreases by one on division, since the divisor reduces to \(X-\bar\mu\) with nonzero constant term.
All other distinct unit zeros remain zeros of the quotient.
This proves the assertion even for zeros with the same residue.

### Finite central quotients

Extend \(\mathbb Q_p\) to a complete splitting field for the finite cyclic kernel, as in [C686](Yin_C_A0686_v1.md#finite-coefficients-and-a-test-at-a-prescribed-precision).
On a power \(J_l^j\), evaluate on all characters of the product of these kernels.
Each twisted target is a domain by the same norm argument since \(D^j\) is diffuse.
The maps together are injective by Fourier inversion on the finitely many coefficients at each quotient site, with no need for an integral inverse.
In a domain \(xy=1\) gives \(yx=1\) and an idempotent is zero or one.
Thus direct finiteness passes back, and the coefficients of an idempotent at every nonidentity quotient site vanish.
This gives the assertion on idempotents over the original coefficient field.

For \(P_l\) and \(l>1\), [C1091](Yin_C_A1091_v1.md#consequences-at-finite-orders) gives a factorization on the nontrivial character summand.
The same proof uses only the congruence present already in \(L_0\).
For \(H_l\) at \(p=2\) it applies with the original grid.
For the original \(H_l\) at \(p>2\), use [C1090 (6)](Yin_C_A1090_v1.md#the-examples-with-central-torsion) on all nontrivial characters.
Each factorization is in \(R_p[1/p]\) on the indicated group and passes to powers by inclusion in one coordinate.
The square pair constructed above in this summand, extended by the identity on the complement, disproves stable finiteness.
Finally at \(p=l=2\) the residue group ring on each power of the original \(H_l\) is stably finite by [C756 (2)](Yin_C_A0756_v1.md#statement).
A square one-sided inverse in the integral completion has idempotent defect divisible by two, hence divisible by all powers of two and zero.
This finishes the proof.

## Current assessment

[Selected decision](#decision-reviewed-valued-specializations)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T13:39 |
| status | open |
| reason | The separation argument, the completed specializations and the distinction between scalar and matrix tests await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Stable finiteness before localization, specializations, faithful norms, zeros and finite central quotients. |
| argument | [Argument](#argument) | Completion, separated kernel powers, twist, lifted congruences, valuations and Fourier separation. |
| dependency | [C744 v2](Yin_C_A0744_v2.md#decision-reviewed-power-tests) | Injective expansions for the indicated free kernels over a residue field. |
| dependency | [C755](Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples) | Free kernel and residual quotient of the punctured groups. |
| dependency | [C756](Yin_C_A0756_v1.md#decision-reviewed-cyclic-separation) | Twisted products on diffuse groups, finite powers and stable finiteness over the residue field. |
| dependency | [C686](Yin_C_A0686_v1.md#decision-reviewed-character-selection) | Complete finite extension with the roots of unity of the given orders. |
| dependency | [C1090](Yin_C_A1090_v1.md#decision-reviewed-prescribed-kernels) | Factorization in the rational subring for finite orders in the original groups at odd primes. |
| dependency | [C1091](Yin_C_A1091_v1.md#decision-reviewed-line-precision) | Groups, powers, precision, common presentation and rational factorizations on the cyclic quotient. |
| support | [C761](Yin_C_A0761_v1.md#decision-reviewed-congruences-and-cuts) | Notation and earlier separated powers argument in the free abelian split case. |
| support | [C1078](Yin_C_A1078_v1.md#decision-reviewed-intrinsic-spectrum) | Exact points as ranks, with the rank axioms used here over other coefficient fields. |

### Decision reviewed-valued-specializations

| Field | Value |
| --- | --- |
| date | 2026-12-21T13:53 |
| status | proved |
| reason | The separated powers work after completion and division by the prime. Every nontrivial unit value in the simultaneous construction admits a thin factorization after specialization, including the faithful choices of the central parameter. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Stable finiteness before localization, specializations, faithful norms, zeros and finite central quotients. |
| argument | [Argument](#argument) | Completion, separated kernel powers, twist, lifted congruences, valuations and Fourier separation. |
| dependency | [C744 v2](Yin_C_A0744_v2.md#decision-reviewed-power-tests) | Injective expansions for the indicated free kernels over a residue field. |
| dependency | [C755](Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples) | Free kernel and residual quotient of the punctured groups. |
| dependency | [C756](Yin_C_A0756_v1.md#decision-reviewed-cyclic-separation) | Twisted products on diffuse groups, finite powers and stable finiteness over the residue field. |
| dependency | [C686](Yin_C_A0686_v1.md#decision-reviewed-character-selection) | Complete finite extension with the roots of unity of the given orders. |
| dependency | [C1090](Yin_C_A1090_v1.md#decision-reviewed-prescribed-kernels) | Factorization in the rational subring for finite orders in the original groups at odd primes. |
| dependency | [C1091](Yin_C_A1091_v1.md#decision-reviewed-line-precision) | Groups, powers, precision, common presentation and rational factorizations on the cyclic quotient. |
| support | [C761](Yin_C_A0761_v1.md#decision-reviewed-congruences-and-cuts) | Notation and earlier separated powers argument in the free abelian split case. |
| support | [C1078](Yin_C_A1078_v1.md#decision-reviewed-intrinsic-spectrum) | Exact points as ranks, with the rank axioms used here over other coefficient fields. |
| review | [R1051](../audits/reviews/Yin_R_A1051_v1.md#finding) | Independent inspection of the four assertions, all eight declared inputs and the rational subring convention. |
