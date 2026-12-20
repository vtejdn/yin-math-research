---
author: Yin
---

# Exactly commuting matrices with prescribed limits of their joint eigenvalues

A probability on a compact set of \(\mathbb C^d\) defines a commuting normal tuple by coordinate multiplication.
Even **exactly commuting** matrix approximations of this tuple can have a different limiting joint eigenvalue law.
The sharp criterion under moment convergence is the order of the logarithmic potentials of all holomorphic polynomial images.
We obtain the same range of limits when one also prescribes all holomorphic matrix norms and requires the commutators with adjoints to tend to zero in operator norm.

## Statement

### Preserving the holomorphic norms

Let \(\mu\) be a compactly supported probability on \(\mathbb C^d\), \(K=\operatorname{supp}\mu\), and \(n_j\to\infty\) any sequence of matrix sizes.
Use normalized matrix traces.
Let \(\lambda\) be a compactly supported probability.
The following are equivalent.

1. For every scalar holomorphic polynomial \(p\),
   \[
                         \int\log|p|\,d\lambda
                                  \le\int\log|p|\,d\mu .           \tag{1}
   \]
2. There are uniformly bounded, pairwise commuting \(d\)-tuples \(B_j\) of complex matrices of sizes \(n_j\), converging in joint star moments to the coordinate multiplication tuple of \(\mu\), whose joint eigenvalue probabilities tend weakly to \(\lambda\).
   Here commutation is required within each tuple and the eigenvalue list uses simultaneous triangularization and algebraic multiplicities.
3. There are such \(B_j\) together with commuting normal tuples \(C_j\) converging to the same coordinate tuple in star moments and in norms of all matrices of star polynomials, with
   \[
      \max_i\frac{\operatorname{rank}(B_{j,i}-C_{j,i})}{n_j}\to0,\qquad
                  \max_{i,l}\|[B_{j,i}^*,B_{j,l}]\|\to0,          \tag{2}
   \]
   and for every rectangular matrix \(P\) of holomorphic polynomials
   \[
                     \lim_j\|P(B_j)\|=\max_{z\in K}\|P(z)\|.        \tag{3}
   \]
   All norms here are operator norms.

### Local order and norms with adjoints

In fact let \(E\) be any compact set containing \(K\), and use \(\lambda\preceq_E\mu\) of [C954](Yin_C_A0954_v1.md#three-regions-of-testing).
For this order one can construct the tuples in condition 2 and the normal \(C_j\) of condition 3 with (2) and
\[
     \max_K\|Q(z,\bar z)\|\le\liminf_j\|Q(B_j,B_j^*)\|
          \le\limsup_j\|Q(B_j,B_j^*)\|\le\max_E\|Q(z,\bar z)\|       \tag{4}
\]
for every rectangular matrix \(Q\) of noncommutative star polynomials.
This gives (3) when \(E=\widehat K\), and the full norm convergence with adjoints when \(E=K\).
One may require \(\|B_{j,i}-A_{j,i}\|_2\to0\) in normalized Hilbert–Schmidt norm relative to **any prescribed** uniformly bounded commuting normal models \(A_j\) of \(\mu\) at the same sizes converging in star moments.
The relative rank comparison (2) concerns the constructed \(C_j\).

Conversely, if the tuples in condition 2 converge also in all star polynomial norms to the coordinate model, then \(\operatorname{supp}\lambda\subset K\) and \(\lambda\preceq_{K_r}\mu\) for the rational hull \(K_r\) in C954.
Thus if \(K_r=K\), the criterion for this stronger convergence is exactly \(\lambda\preceq_K\mu\).
In particular for \(d=1\) this last criterion applies to every compact support.
For general \(d\) we do not infer necessity of the local test on \(K\) from a test on a larger rational hull.

## Argument

### A disk realized by two shifts

On the standard basis of \(\mathbb C^m\) let \(U_m\) be the cyclic shift sending \(e_j\) to \(e_{j+1}\) and \(e_m\) to \(e_1\).
Set \(b_m=\lfloor\sqrt m\rfloor\) and
\[
        S_m e_j=w_j e_{j+1}\ (j<m),\qquad S_m e_m=0,\qquad
        w_j=\min(1,j/b_m,(m-j)/b_m).
\]
Then \(\|S_m\|\le1\), \(\operatorname{rank}(S_m-U_m)\le2 b_m+1\), and \(S_m\) is nilpotent.
The commutator \([S_m^*,S_m]\) is diagonal with entries \(w_j^2-w_{j-1}^2\), using \(w_0=w_m=0\).
Thus its norm is at most \(2/b_m\).

For a fixed polynomial disk \(F:\mathbb C\to\mathbb C^d\), take
\[
                            B=F(S_m),\qquad C=F(U_m).
\]
Each tuple commutes exactly.
All joint eigenvalues of \(B\) equal \(F(0)\), while \(C\) is normal with eigenvalues \(F\) at the roots of unity.
The rank differences divided by \(m\) tend to zero by telescoping each fixed polynomial.
The empirical laws for \(C\) tend to \(F_*\sigma\) by ordinary circular averages.
The same is true of its star moments interpreted as integrals of the scalar tests.
All mixed commutators of \(B\) with its adjoints tend to zero by the product rule and the commutator bound for \(S_m\).

For every rectangular star polynomial matrix \(Q\),
\[
         \limsup_{m\to\infty}\|Q(B,B^*)\|
                \le\max_{|\zeta|\le1}\|Q(F(\zeta),\overline{F(\zeta)})\|.
                                                                      \tag{5}
\]
For clarity, use the quotient of the bounded product of the matrix algebras by the sequences tending to zero in norm.
This is a unital \(C^*\)-algebra with quotient norm the upper limit of the norms, since finite initial segments can be removed and norm-null changes do not affect that upper limit.
The class of \(S_m\) is a normal contraction.
The commutative \(C^*\)-algebra it generates with the identity is thus the continuous functions on a compact subset of the closed unit disk, with this class as the coordinate.
This uses the [Gelfand representation and the quotient and isometry properties in AP18, Appendix A.1, pp. 311–312](../literature/pdf/AP18.pdf#page=317).
The same norm calculation applies at each fixed matrix size.
Indeed entrywise passage to the quotient identifies the finite square matrix amplification with the corresponding quotient of the amplified products, since boundedness and norm convergence to zero can be tested entrywise at fixed size.
The inclusion of the matrix algebra over the commutative subalgebra is an injective star homomorphism, hence isometric.
For rectangular matrices use the norm square of the column product \(Q^*Q\).
This gives (5) with no assumption that the norm of the unweighted nilpotent shift commutator tends to zero.

### Assembling the disks

Choose finite mixtures from [C954 (4)](Yin_C_A0954_v1.md#simultaneous-approximation-by-disks) for the pair \((\lambda,\mu)\), keeping the full disk images in the \(1/l\) neighborhood of \(E\) at step \(l\).
For a fixed mixture allocate a block of size \(m\) to each disk, proportional to its positive mixture weight up to integer rounding.
Round down and distribute the remaining positions, at most the number of blocks, among the same blocks.
At this fixed step every block size tends to infinity as the prescribed total size grows.
The tuples are direct sums of the two evaluations above.

At fixed \(l\) the rank and commutator bounds tend to zero and the two empirical laws approximate the two endpoint measures of the mixture.
Every fixed norm upper bound in (5) applies to the direct sum with the maximum over its finitely many disks.
Use increasing finite lists of star polynomials with rational real and imaginary coefficients, including all rectangular matrix sizes eventually and the coordinate functions from the start.
Require these upper estimates with error at most \(1/l\), as well as errors at most \(1/l\) for the rank, commutators and the first \(l\) weak tests on a countable dense list of continuous functions on a common compact ball.
This is possible for all sufficiently large prescribed sizes at the fixed step.
Advance \(l\) sufficiently slowly, allowing repeated sizes.
The resulting \(B_j\) have joint eigenvalue probabilities tending to \(\lambda\), the initial normal partners have laws tending to \(\mu\), and both sequences are uniformly bounded.
The upper bound in (4) follows from shrinking the neighborhoods and then uniform approximation of the coefficients at each fixed polynomial and size.

The original normal partners might have a small number of eigenvalues far from \(K\).
Choose distances \(\delta_j\downarrow0\) so slowly that only \(o(n_j)\) joint eigenvalues have distance greater than \(\delta_j\) from \(K\), by weak convergence.
Replace those joint diagonal entries by a fixed point of \(K\).
The resulting \(C_j\) still satisfy the rank comparison, and their empirical laws still converge to \(\mu\).
For each continuous scalar or matrix function on the ambient ball the maximum norm on their diagonal lists tends to the maximum over \(K\).
The upper bound follows from the distances and the lower bound follows since every neighborhood of a point in the support has positive mass.
In particular these \(C_j\) have the required full star norm convergence.

The rank differences in (2) and uniform bounds give \(\|B_{j,i}-C_{j,i}\|_2\to0\).
Telescoping each word shows convergence to the same star moments.
For a fixed matrix \(Q\) test \((Q^*Q)^a\) at increasing integer powers \(a\), using normalized input matrix trace.
The \(1/(2a)\) powers of the limiting traces tend to the maximum of the scalar matrix norms over \(K\), by faithfulness on the support.
Each such test bounds the operator norm from below, proving the lower bound in (4).

If \(A_j\) are given as in the statement, their joint diagonal probabilities also converge weakly to \(\mu\), by uniform polynomial approximation on a common compact ball in the real and imaginary coordinates.
Choose unitary diagonalizations and match the two lists as in [C950](Yin_C_A0950_v1.md#necessity-and-a-matching-observation), using finite small cells in \(\mathbb R^{2d}\) with boundaries null for \(\mu\).
Their matched mean squared distances tend to zero.
Jointly conjugate \(B_j,C_j\) into those coordinates and back into the original basis of \(A_j\) with the matching permutation.
This preserves all prior conclusions and gives the prescribed Hilbert–Schmidt approximation.

### Necessity and holomorphic norms

For the coordinate tuple on \(\mu\), the joint Brown probability is \(\mu\).
Indeed the coordinate spectral measures commute, giving the joint projection measure by intersection on rectangles by [C847](Yin_C_A0847_v1.md#classical-inversion-and-approximate-eigenvectors), [C869](Yin_C_A0869_v1.md#a-measure-with-values-in-the-affiliated-algebra) and [the joint Brown rectangle formula](../audits/literature/CDSZ20/Yin_U002.md#finite-trace-and-the-projection-lattice).
Equivalently apply the polynomial mapping theorem to each complex linear form on the normal tuple and use the mixed moment determination in C954.
Thus condition 2 implies (1) by [C954](Yin_C_A0954_v1.md#consequence-for-commuting-operators).

Conversely (1) gives the local order for \(E=\widehat K\).
For a matrix \(P\) of holomorphic polynomials the two maxima in (4) agree on \(K,\widehat K\).
Indeed for any two unit vectors \(x,y\) the function \(x^*P(z)y\) is a scalar holomorphic polynomial.
Apply the definition of the hull and then take the supremum over those unit vectors.
This proves condition 3 and the remaining implication to condition 2 is immediate.

### The extra test supplied by the involution

Suppose now that norms of all star polynomials converge to the scalar maxima on \(K\).
Let \(q\) be a holomorphic polynomial with \(\min_K|q|>0\).
The matrices \(q(B_j)\) are eventually invertible with uniformly bounded inverses.
In fact choose \(c>0\) so \(\max_K\big|1-c|q|^2\big|<1\).
Norm convergence applied to \(I-cq(B_j)^*q(B_j)\) gives a bound strictly below one, uniformly on the tail of the sequence.
The Neumann series then expresses \(q(B_j)^{-1}\) as a uniform norm limit of star polynomials using \(c q(B_j)^*\) on the right, with the same expansion for the normal target.
Hence \(p(B_j)q(B_j)^{-1}\) are uniformly bounded on the tail and converge in star moments to the rational coordinate test \(p/q\).

We also have \(\operatorname{supp}\lambda\subset K\).
For \(a\notin K\) consider the positive polynomial
\[
                        P_a(B)=\sum_i(B_i-a_i I)^*(B_i-a_i I).
\]
Its limiting function has a positive minimum on \(K\), so the preceding norm comparison applied to \(I-cP_a\) gives a uniform lower bound by a positive scalar on the tail.
Every joint eigenvalue in the triangular list of a commuting tuple has a common eigenvector.
To see this take a linear form separating its finitely many distinct joint values.
On the generalized eigenspace of the prescribed value of that form, the commuting coordinates have a common eigenvector.
The joint value of any such vector is among the diagonal tuples, as seen at the last nonzero coordinate in a simultaneous upper triangular basis, and is determined by the separating value.
Evaluating \(P_a\) on this unit vector therefore excludes a whole neighborhood of \(a\) from all sufficiently late lists.
This proves the support assertion.

Thus the eigenvalue lists of \(p(B_j)q(B_j)^{-1}\) converge weakly to the image of \(\lambda\) under \(p/q\).
Indeed the lower singular bound on \(q(B_j)\) excludes a fixed neighborhood of its zero set from the relevant joint lists in a common compact ball.
The pushforward can be tested using a continuous cutoff there.
Apply [C947](Yin_C_A0947_v1.md#decision-reviewed-scale-zero) to these rational matrices at the origin to obtain the logarithmic inequality (3) of C954.
This gives \(\lambda\preceq_{K_r}\mu\).
When \(K=K_r\) the construction with \(E=K\) proves sufficiency by (4).
For \(d=1\) every exterior point is separated from \(K\) by the coordinate polynomial itself, so \(K_r=K\).

## Current assessment

[Selected decision](#decision-reviewed-commuting-realization)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T13:45 |
| status | open |
| reason | Construct an exactly commuting realization of the ordered endpoint laws and determine which operator norms are preserved. Separate the rational constraints coming from adjoints. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All moment and holomorphic norm equivalences, norm estimates over each local test set, strong necessity and the case of rational convexity, arbitrary matrix sizes and the two comparisons with normal models. |
| argument | [Argument](#argument) | The two shifts, quotient calculus, diagonal assembly and replacement, matrix norm bounds, common eigenvectors, norm-controlled rational inversion and the pushforward comparison. |
| dependency | [C954](Yin_C_A0954_v1.md#statement) | Endpoint pairs, the hull criteria and the necessary comparison for joint Brown laws. |
| dependency | [C950](Yin_C_A0950_v1.md#necessity-and-a-matching-observation) | Matching on small continuity cells, applied in the finite real dimension of the tuple. |
| dependency | [C947](Yin_C_A0947_v1.md#decision-reviewed-scale-zero) | Scalar potential inequality for rational tests at bounded operators. |
| dependency | [AP18, Appendix A.1](../literature/pdf/AP18.pdf#page=317) | Gelfand representation for the single normal contraction in the quotient and isometric inclusion at matrix levels. |
| dependency | [CDSZ20 U002](../audits/literature/CDSZ20/Yin_U002.md#finite-trace-and-the-projection-lattice) | Joint Brown rectangle and projection formulas. |
| dependency | [C869](Yin_C_A0869_v1.md#decision-reviewed-rational-cuts) | Spectral mapping and the joint projection convention. |
| support | [C847](Yin_C_A0847_v1.md#classical-inversion-and-approximate-eigenvectors) | Spectral calculus of the normal tuple. |

### Decision reviewed-commuting-realization

| Field | Value |
| --- | --- |
| date | 2026-12-20T13:50 |
| status | proved |
| reason | The weighted shifts give exact commutation and a normal class in the norm quotient. The two endpoint approximations yield the stated norm bounds. Adjoints additionally test rational spectra. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All moment and holomorphic norm equivalences, norm estimates over each local test set, strong necessity and the case of rational convexity, arbitrary matrix sizes and the two comparisons with normal models. |
| argument | [Argument](#argument) | The two shifts, quotient calculus, diagonal assembly and replacement, matrix norm bounds, common eigenvectors, norm-controlled rational inversion and the pushforward comparison. |
| dependency | [C954](Yin_C_A0954_v1.md#statement) | Endpoint pairs, the hull criteria and the necessary comparison for joint Brown laws. |
| dependency | [C950](Yin_C_A0950_v1.md#necessity-and-a-matching-observation) | Matching on small continuity cells, applied in the finite real dimension of the tuple. |
| dependency | [C947](Yin_C_A0947_v1.md#decision-reviewed-scale-zero) | Scalar potential inequality for rational tests at bounded operators. |
| dependency | [AP18, Appendix A.1](../literature/pdf/AP18.pdf#page=317) | Gelfand representation for the single normal contraction in the quotient and isometric inclusion at matrix levels. |
| dependency | [CDSZ20 U002](../audits/literature/CDSZ20/Yin_U002.md#finite-trace-and-the-projection-lattice) | Joint Brown rectangle and projection formulas. |
| dependency | [C869](Yin_C_A0869_v1.md#decision-reviewed-rational-cuts) | Spectral mapping and the joint projection convention. |
| support | [C847](Yin_C_A0847_v1.md#classical-inversion-and-approximate-eigenvectors) | Spectral calculus of the normal tuple. |
| review | [R913](../audits/reviews/Yin_R_A0913_v1.md#finding) | The full equivalence, all rectangular tests, prescribed sizes and both support hypotheses. The diagonalization uses a growing finite initial segment of the weak tests at each stage as specified in the review. |
