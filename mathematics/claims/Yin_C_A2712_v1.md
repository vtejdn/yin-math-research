---
author: Yin
---

# Approximating one smooth coefficient on shrinking sets and the cost of sparse elimination

For A0006 v2 on S49, consider a scalar Schur complement of an integral matrix on a torsion-free overgroup of the six lamps in [C2622](Yin_C_A2622_v1.md#operations-on-the-lamps).
It would suffice to approximate the smooth coefficient on two possibly shrinking portions of its torus.
We give an obstruction allowing unbounded inverses of pivots, infinite Fourier supports and a bounded number of terms separately in each of arbitrarily many cosets.

## Statement

### A sufficient test for negative uniformity

Use \(L=\mathbb Z^6\) and \(D=d F/F'\) as in [C2709](Yin_C_A2709_v1.md#scalar-tests).
Write \(\iota\) for the reflection inverting the first generator and fixing the others.
Use the angles \(\theta,\phi\) of the first pair and the sets
\[
          B_0=\{\cos\theta<\cos\phi\},\qquad
          B_1=\{\cos\theta>\cos\phi\}
\]
in \(\widehat L\) with Haar probability \(\mu\).
For a measurable set \(E\) let \(P_E\) be multiplication by its indicator in \(M_L=\mathcal N(L)\).
Use the regular trace \(\tau\), left convolution, trace Hilbert norm \(\|\cdot\|_2\), and \(U_G\) for the algebra of affiliated operators of a group \(G\).

Suppose that along a sequence with \(T\to\infty\) one has torsion-free groups \(G\) containing \(L\) and square matrices
\[
                  W=\begin{pmatrix}a&c\\b&K\end{pmatrix},
                     \qquad R=a-c K^{-1}b
\]
over \(\mathbb ZG\) with scalar \(a\), pivot \(K\) invertible in affiliated matrices, bounded order and bounded total absolute coefficient sum.
One may also take an empty pivot.
Suppose there are \(\iota\)-invariant \(E\subset\widehat L\) with
\[
            \|(R-D)P_E\|_2\le e^{-T}\sqrt{\mu(E)},\qquad
           T\min\{\mu(E\cap B_0),\mu(E\cap B_1)\}\longrightarrow\infty .
                                                                         \tag{1}
\]
Then the uniform lower bound of A0006 fails on torsion-free groups.
The alternatives are an individual divergence as in [C2710](Yin_C_A2710_v1.md#quantitative-comparisons) or integral matrices of bounded costs with omitted-zero logarithms tending to minus infinity.
A single formal integral word template on the fixed torsion-free group of [C2590 (2)](Yin_C_A2590_v1.md#consequences-for-the-logarithm) then has infimum minus infinity.
This is a sufficient test, with no assertion that (1) is realizable.

### A bound on the measure for sparse rows

For the estimates below take any torsion-free abelian \(A\) containing \(L\) and any group \(G\) containing \(A\).
Now allow \(E\subset\widehat A\) arbitrary of Haar probability \(\rho>0\), with no symmetry or two-region condition.
Use the same notation \(\mu\) for Haar probability on this dual.
Let \(R\in U_G\) satisfy
\[
                      \|(R-D)P_E\|_2\le\epsilon\sqrt{\rho}.
\]
Suppose \(u\in M_G\) and \(h=uR\) is in trace \(L^2\).
Use representatives \(g\) for the left cosets \(gA\), writing the Fourier functions of \(u,h\) there as \(u_g,h_g\in L^2(\widehat A)\).
Fix any collection of these cosets on which each of \(u_g,h_g\) has at most \(m\) nonzero Fourier coefficients.
Define \(M^2\) to be the sum of \(\|u_g\|_2^2+\|h_g\|_2^2\) on this collection.
Then for constants \(C,\alpha>0\) depending only on \(m,D\),
\[
                             \rho^\alpha M\le C\|u\|\epsilon .          \tag{2}
\]
There is no bound on the number of cosets, and no restriction on the remaining coefficients.
If instead \(\|(R-D)P_E\|\le\epsilon\) in operator norm, one can take \(u\) merely in trace \(L^2\) with \(h=uR\) in trace \(L^2\), obtaining
\[
                         \rho^{\alpha+1/2} M\le C\|u\|_2\epsilon .     \tag{3}
\]

Here are three consequences.

1. With \(U=(1+R R^*)^{-1}\), apply (2) to the two pairs forming the rows of
   \[
                         \begin{pmatrix}U&U R\\R^*U&R^*U R\end{pmatrix}. \tag{4}
   \]
   Their total squared Hilbert mass over all cosets is one.
   The mass on cosets with at most \(m\) terms per entry of the corresponding row, chosen separately for the two rows, is at most \(2 C^2\rho^{-2\alpha}\epsilon^2\).
   Thus (1) would require this mass to vanish exponentially in \(T\) for every fixed \(m\), taking \(A=L\).
2. In (1) there cannot be nonzero group-ring rows \((u,v)\) of bounded term count satisfying \(u c+vK=0\) along an infinite subsequence.
   More generally a uniform obstruction holds if the set \(S\) of positions in \(c,K\) and some finite nonempty set \(\mathcal F\subset A\backslash G\) of right cosets with bounded cardinality satisfy
   \[
                  r|\mathcal F S|<(r+1)|\mathcal F|,\qquad
                  r=\text{order of }K,                                \tag{5}
   \]
   taking \(A=L\) in (1).
   No frequency bound on the row is required.
3. Suppose
   \[
                    R=\sum_{x\in X} Y_x x,\qquad Y_x\in U_B
   \]
   for a subgroup \(B\le G\) with \(B\cap A=\{1\}\) and \(B\cap x A x^{-1}=\{1\}\) for each member of a finite set \(X\subset G\).
   Then \(\rho^\alpha\le C'\epsilon\) with constants depending only on \(|X|\) and \(D\).
   In particular (1) is impossible for uniformly bounded \(|X|\).
   This applies when \(c,K\) are over \(B\) and \(X\) contains the group positions in \(a,b\), subject to those intersections.
   There is no bound required on the norms of the \(Y_x\).

## Argument

### Reading the two portions

Write \(\rho_i=\mu(E\cap B_i)\).
By [C2621 (2)](Yin_C_A2621_v1.md#statement) and [C2622 (6)](Yin_C_A2622_v1.md#operations-on-the-lamps),
\[
                       D-D^\iota=V\mathbf1_{B_1},
                   \qquad \log |V|\in L^1(\widehat L).
\]
Here \(V=d\,a_f/F'\) with \(a_f\) the sum of the two reflected differences in C2621, \(F'\) bounded away from zero and \(d\) a product of two binomials of integrable logarithm.

If \(R\in U_L^\iota\), reflecting the error on the invariant set gives
\[
                     \|V\mathbf1_{E\cap B_1}\|_2\le2e^{-T}\sqrt{\mu(E)}.
\]
Thus \(\rho_1\le4e^{-T}+\mu\{|V|\le e^{-T/2}\}\).
Multiplication by \(T\) makes the right side tend to zero by integrability of \(\log^-|V|\), since the integral on that tail tends to zero.
This contradicts (1) along any such subsequence.

For all sufficiently large indices apply (1) of C2710 with subgroup \(L\) and automorphism \(\iota\).
The projection \(P_{E\cap B_0}\) and the function \(Y=D\mathbf1_{B_0}\) are invariant.
The error on this projection is at most \(e^{-T}\), hence at most \(e^{-T/2}\sqrt{\rho_0}\) eventually since \(T\rho_0\to\infty\).
Therefore the integral of the supremum there is at least \(T\rho_0/2\).
By (3) of C2710 we have either the stated rank alternative or integral matrices of bounded costs whose negative log integrals tend to infinity.
The positive logarithmic parts are uniformly bounded by the order and coefficient sums.
In either case a single integral word template suffices, by passing to one of the finitely many templates at bounded sizes and costs, using one letter per group position.
C2590 (2) then gives the infimum on the fixed group.
This reasoning alone does not force an individual divergence in the injective sequence case.

### Estimating each Fourier pair

Use the orthogonal sum over the spaces \(\ell^2(gA)\) in \(\ell^2(G)=L^2(M_G,\tau)\).
Right multiplication by a bounded element of \(M_A\) preserves each space and, after identification with \(L^2(\widehat A)\), acts as multiplication by the same function.
This follows first on group elements and then by the regular representation of \(A\) in each space.
Consequently
\[
             \|(uD-h)P_E\|_2^2
                  =\sum_g\int_E|u_g D-h_g|^2\,d\mu .                   \tag{6}
\]
The right multiplication here explains the use of left cosets.
In any one of the specified cosets put \(m_g=(\|u_g\|_2^2+\|h_g\|_2^2)^{1/2}\).
If \(m_g>0\), the largest coefficient of \(u_g t-h_g\) has modulus at least \(m_g/\sqrt{2m}\) by Parseval, for \(m\ge1\).
By (1) of C2709 with at most \(2m\) terms, the subset where
\[
                       |u_g D-h_g|\le c\rho^{1/\gamma}m_g
\]
has measure at most \(\rho/2\) by choosing \(c>0\) small enough.
Thus on summing (6) we obtain
\[
                    \|(uD-h)P_E\|_2\ge c'\rho^{1/2+1/\gamma}M .         \tag{7}
\]
This holds also with zero mass.
All sums of squared norms are ordinary Hilbert sums.

The product on the left equals \(u(D-R)P_E\) in the affiliated algebra.
For bounded \(u\) its norm in trace \(L^2\) is at most \(\|u\|\epsilon\sqrt{\rho}\) under the first error assumption.
Under the operator norm assumption it is at most \(\|u\|_2\epsilon\) by bounded right multiplication.
Use \(\alpha=1/\gamma\) to obtain (2) and (3).

### The projection and the finite row tests

The matrix (4) is the orthogonal projection onto the graph of \(R^*\).
Indeed the column with entries \(U^{1/2},R^*U^{1/2}\) is an isometry by polar calculus and has this graph as range, since the range of \(U^{1/2}\) is the domain of \(R^*\).
Multiplication by its adjoint gives (4), with affiliated products interpreted by closure.
The matrix trace of this projection and its squared trace Hilbert norm are both one, and its entries are contractions.
Both rows have the form \((u,uR)\).
This proves the first assertion by (2), since \(\rho T\to\infty\) in (1).

If \(u c+vK=0\) for a nonzero group-ring row, then \(u\ne0\) by invertibility of \(K\), and
\[
                         h=u a+v b=uR.
\]
At bounded term count the pair \(u,h\) has bounded total term count by the bounds on the data, hence all cosets qualify for (2).
Also \(\|u\|\le\sqrt m\|u\|_2\) when \(u\) has at most \(m\) terms, by the coefficient sum bound.
Since \(M\ge\|u\|_2\), (2) contradicts (1).

For (5) give each of the \(r+1\) row components one unknown left coefficient in \(\mathbb C A\) per representative of \(\mathcal F\).
Right multiplication by the \((r+1)\)-by-\(r\) column of blocks \(c,K\) gives at most \(r|\mathcal F S|\) scalar equations, using representatives of \(\mathcal F S\).
Indeed if \(y s=d y'\) with \(d\in A\), a term at \(y\) with left coefficient \(p\) contributes \(p d\) times the given scalar at \(y'\).
The system is linear over the commutative domain \(\mathbb C A\).
Each entry of this system has term count bounded by the data.
Work first over its fraction field.
By (5) a nonzero solution exists.
Choose independent columns and an invertible minor on them, and use one more column to form a dependence by Cramer's rule, multiplying through by the minor.
For rank zero just use one column.
This gives a nonzero solution over \(\mathbb C A\) with bounded term count since all dimensions of the minor and all input term counts are bounded.
The representative expansion is injective, so this is a nonzero group-ring row as required.
This argument includes an empty pivot, where a constant row already suffices.

### Unbounded coefficients on the other side

For the last assertion choose a projection \(u\in M_B\) with \(\tau(u)\ge1/2\) making all \(u Y_x\) bounded.
Indeed take the intersection of sufficiently large spectral cuts for \(|Y_x^*|\), using subadditivity of the codimensions.
On these cuts \(Y_x^* u\) is bounded, so the same holds for its adjoint in the affiliated algebra.
Then \(h=uR\) is bounded with Fourier support in \(\bigcup_{x\in X} B x\).
Each \(B x\) meets any \(gA\) in at most one element.
For if \(b_1 x,b_2 x\) are in that left coset, then \(x^{-1}b_1^{-1}b_2 x\in A\), giving equality by the assumed intersection.
The same reasoning applies to \(B\) itself.
Thus all cosets qualify with \(m=\max(1,|X|)\), and \(M\ge\|u\|_2\ge1/\sqrt2\) while \(\|u\|=1\).
Apply (2).
For the indicated pivot case \(K^{-1}\) is affiliated over \(B\) by subgroup compatibility and reflection of affiliated invertibility, so the expansion over \(X\) follows by distributing \(a-cK^{-1}b\).

This last argument applies for example to \(G=L\times F(a_0,b_0)\), \(A=L\), with \(c=1-a_0,\ K=2-b_0\) and bounded term counts in the other two entries.
Take \(B=F(a_0,b_0)\), noting that \(K\) is invertible by a geometric series.
Here there is no nonzero finite group-ring row \((u,v)\) with \(u c+vK=0\).
Within each fixed \(L\)-position the contributions from a nonzero coefficient at a free group element run along one positive generator edge in its Cayley tree, with nonzero weights at both endpoints.
The first row component uses the \(a_0\)-edges and the second uses the \(b_0\)-edges.
A nonempty finite set of such edges has a leaf, at which the coefficient cannot cancel.
Thus the exclusion by left spectral cuts also covers a case inaccessible to finite elimination.

## Current assessment

[Selected decision](#decision-reviewed-reflected-approximation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T09:00 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sufficient approximation on two regions and quantitative exclusions by Fourier support per coset, with infinite rows and unbounded inverses allowed. |
| argument | [Argument](#argument) | Reflection, trace norm at the two regions, uniform scalar sublevels in the coset decomposition, graph rows, finite elimination and spectral cuts. |
| dependency | [C2621](Yin_C_A2621_v1.md#decision-reviewed-simultaneous-rounding) | The regions of reflection agreement and the integrable logarithm of the normalized difference. |
| dependency | [C2622](Yin_C_A2622_v1.md#decision-reviewed-single-dyadic-coefficient) | The fixed coefficient and the reflected difference with its denominator. |
| dependency | [C2709](Yin_C_A2709_v1.md#decision-reviewed-minor-scales) | Uniform small-value bound for the linear polynomial with arbitrary frequency positions. |
| dependency | [C2710](Yin_C_A2710_v1.md#decision-reviewed-projection-accuracy) | Integral of local approximation errors on invariant projections, alternatives and fixed costs. |
| dependency | [C2590](Yin_C_A2590_v1.md#decision-reviewed-two-letters) | Transfer of a template infimum to the indicated fixed torsion-free group. |
| dependency | [C158 v3](Yin_C_A0158_v3.md#decision-reviewed-locally-indicable-quotients) | Compatibility of affiliated inverses with subgroup inclusions. |

### Decision reviewed-reflected-approximation

| Field | Value |
| --- | --- |
| date | 2026-12-31T09:04 |
| status | proved |
| reason | The active region rules out invariance of the complement and the other region supplies a test in C2710 at each required scale. Each sparse Fourier pair has its own integral lower bound on the same set, so summation and the two different norm estimates give the stated exclusions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sufficient approximation on two regions and quantitative exclusions by Fourier support per coset, with infinite rows and unbounded inverses allowed. |
| argument | [Argument](#argument) | Reflection, trace norm at the two regions, uniform scalar sublevels in the coset decomposition, graph rows, finite elimination and spectral cuts. |
| dependency | [C2621](Yin_C_A2621_v1.md#decision-reviewed-simultaneous-rounding) | The regions of reflection agreement and the integrable logarithm of the normalized difference. |
| dependency | [C2622](Yin_C_A2622_v1.md#decision-reviewed-single-dyadic-coefficient) | The fixed coefficient and the reflected difference with its denominator. |
| dependency | [C2709](Yin_C_A2709_v1.md#decision-reviewed-minor-scales) | Uniform small-value bound for the linear polynomial with arbitrary frequency positions. |
| dependency | [C2710](Yin_C_A2710_v1.md#decision-reviewed-projection-accuracy) | Integral of local approximation errors on invariant projections, alternatives and fixed costs. |
| dependency | [C2590](Yin_C_A2590_v1.md#decision-reviewed-two-letters) | Transfer of a template infimum to the indicated fixed torsion-free group. |
| dependency | [C158 v3](Yin_C_A0158_v3.md#decision-reviewed-locally-indicable-quotients) | Compatibility of affiliated inverses with subgroup inclusions. |
| review | [R2696](../audits/reviews/Yin_R_A2696_v1.md#finding) | Independent check of the whole statement and argument, including the reflection, coset orientations, unbounded products, all three consequences and the free group example. |
