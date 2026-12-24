---
author: Yin
---
# The Smith factor bound for a polynomial matrix in one operator

## Finding

At 2026-12-24T03:38 UTC an independent agent for Yin checked the entire [C1566 proposal](../../claims/Yin_C_A1566_v1.md#decision-initial) dated 2026-12-24T03:35 UTC.
I had no part in developing the proof.
I read the fixed statement and argument, then the mathematical inputs at their invoked scope and the relevant algebra references.
I received no proposer discussion, defense or earlier review of this proposal.

The rank and finiteness assertions pass unconditionally.
The lower bound and sharpness argument pass with [C1565 (4)](../../claims/Yin_C_A1565_v1.md#statement) as an input under its stated scalar hypothesis.
My review checks the use of that result for both operators and takes it as a premise at the [initial decision](../../claims/Yin_C_A1565_v1.md#decision-initial).
It supplies no separate verdict on the proof of C1565 or on Task completion.

### Rank and logarithms

The pivot reductions decrease degree whenever a remainder survives, including after adding a row containing an entry outside the pivot ideal.
Once the pivot divides the entire array, operations on the remaining rectangle preserve that divisibility.
The changes over \(K[z]\) and their inverses evaluate in the matrix logarithmic rings, since coefficients are scalar and there is only one indeterminate.
For a unit \(S\) the restriction from \(P\) to \(Q=\operatorname{im}SP\) has inverse \(PS^{-1}Q\) in the opposite rectangular corner.
Polar identification therefore gives a finite \(h_P(S)\).
The same identification for a matrix \(B\) of image \(P\) puts the product \(SB\) in a single corner for logarithmic multiplicativity, preserving the summed trace and allowing \(\mathcal P(B)=-\infty\).
Right multiplication by \(V(X)\) leaves the image of \(D(X)\) unchanged, and the adjoint calculation for \(V(X)^*D(X)^*\) uses exactly \(P'\).
This proves (3) and both directions of (1), including zero supports and the empty diagonal.

### Paired layers

For \(S=\{s_1<\cdots<s_i\}\), multilinearity and alternation give the coefficient \(\det U_{I,S}\det V_{S,J}\) of the corresponding diagonal product in the minor expansion.
After division by \(\Delta_i\) the product becomes \(\prod_{k=1}^i (d_{s_k}/d_k)\), with each ratio polynomial.
If \(S\ne[i]\), then \(s_i>i\), so the last ratio vanishes at every root in (4), even if \(\Delta_i\) vanishes there too.
Primitivity and Gauss's lemma put the entire quotient in \(A[z]\).
The leading columns of \(U\) and leading rows of \(V\) retain their ranks at every evaluation, so a nonzero pair exists and its nonvanishing persists throughout a \(K\)-orbit.
For \(i=q\) there is only one summand, giving the integral nonzero polynomial \(p=uv\) for the residual step.

In the affiliated module the preimage of \(W(gh)\) under \(g(X)\) is \(\ker g(X)+\operatorname{im}h(X)\).
Inserting a linear factor \(z-\lambda\) induces the scalar \(\lambda\) on the resulting quotient.
By the polynomial Bézout identity the kernels for distinct primary factors split as a direct sum, with additive trace by polar decomposition.
Thus each insertion changes just the corresponding power kernel, and the telescoped trace is (5).
The primary idempotents act on these factors by zero or one, which also verifies the primary interpretation for repeated roots.
The paired adjoint step has the same drop since every product and its adjoint have equal rank.

Positive drop forces a nonzero first kernel, since a product of injective affiliated maps is injective.
The multiplicities of \(g,h\) at conjugates agree at the ends of each step, and the kernel hypothesis gives equal total weights by (5).
On each layer exactly the first \(i\) input copies occur, with \(i=q\) below \(W_q\).
Identifying the chosen output copies by coordinate isometries preserves the trace.
Invariance forces the off-diagonal entries to run in just one direction even when the chosen coordinates depend on the layer and an intermediate layer is omitted.
The adjoint determinant contributes the modulus of the second minor.
An integral eigenvalue has monic minimal polynomial over \(A\) by primitive factorization of a monic annihilator.
Evaluation at its distinct roots diagonalizes multiplication by the quotient in (4), whose power-basis matrix has entries in \(A\).
Its nonzero determinant has modulus at least one, proving the required sign after summing with the common weight.

### Residual corners and the limit

The inclusions \(W(f^{m+1})\subseteq W(d_q f^m)\subseteq W(f^m)\) identify the intersection and imply vanishing omitted trace by normality, also for the adjoint.
Coefficient conjugation preserves \(A[z]\) and turns evaluation at \(X^*\) into the adjoint of evaluation at \(X\).
This transfers the scalar power test, and the full logarithms of shifts give conjugate Brown measures by uniqueness.
Polynomial diagonalization in each residual corner expresses the full block logarithm as that of its determinant polynomial, since elementary shears have zero cost and constant changes contribute the corner trace times the logarithm of the determinant modulus.
The measure identity in C1565 (4) and factorization into scalar shifts apply to \(u,v\) individually, even though only their product must be integral.
Both positive parts are integrable by polynomial growth.
On \(f\ne0\) the sum is the integral of \(\log|p|\), nonnegative by C1565 (4) with \(g=d_q\), so neither individual negative part diverges.
Thus the residual diagonal blocks are units, justifying elimination by shears throughout the finite compression.

The compressed maps have full input rank.
Contraction of the output bounds every positive singular tail from above by the original tail, and equal ranks give equal total masses on the positive axis.
This yields the asserted comparison of the integrals omitting zero by truncating the logarithm on both ends.
For \(Z_m=E_m S^*S E_m+I-E_m\), one has \(\ell(Z_m)=2h_{E_m}(S)\).
The omitted rank tends to zero, giving convergence in measure, and the tail of \(Z_m\) above one is bounded by that of \(S^*S\in L\).
The upper semicontinuity in C1504 (2) consequently bounds the limsup of the sum by the sum of the two finite limiting costs.
This proves the sign in (3) without assuming stabilization.

For \(H=D\) the integral is additive, including zero padding.
A common finite scalar bound applies to \(p^k\) and implies the power test upon division by \(k\).
If \(C>0\), scalar values approaching \(-C\) can be taken from nonzero polynomials, whose \(q\)-fold diagonal repetitions have generic rank \(q\).
When \(C=0\) a padded identity suffices, and rank zero gives the zero matrix.

### Source scope

I checked the Gaussian example and Theorems III.3.9 and III.3.11 in [Hun74, pp. 139–140](../../literature/pdf/Hun74.pdf#page=165) and [Lemmas III.6.11–12, pp. 162–163](../../literature/pdf/Hun74.pdf#page=188) in the [retained printing](../literature/Hun74/readme.md#yin-edition).
Rounding both coordinates gives squared remainder norm at most half the squared divisor norm.
The resulting unique factorization and multiplicativity of content give integral quotients on clearing denominators against a primitive divisor.
The Smith reduction proved locally also has a precise attribution in [Hun74, Proposition VII.2.11, pp. 339–342](../../literature/pdf/Hun74.pdf#page=365).
I checked the statement and reduction there for rectangular matrices of positive rank over a principal ideal domain, applicable to the Euclidean ring \(K[z]\).
The initial proposal lacks this attribution and should cite it as a known result proved locally.
The Brown potential and uniqueness used for the adjoint are covered by [HS07, Theorem 2.7](../literature/HS07/Yin_U002.md#hs07-u002), also used by C1565, and should be identified directly in the dependency list.
These are source clarifications only.
I accepted the HS07 results at the recorded statement and applicability scope without reauditing the original proofs.
The shear argument from C513 uses sign conjugation and HS07 multiplicativity, and the singular tail argument from C1311 uses finite trace, polar decomposition and spectral projections.
Both apply in the indicated corners without a group hypothesis.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1566 statement](../../claims/Yin_C_A1566_v1.md#statement) | All quantifiers, both tests, (1) and (2), equality, zero cases and sharpness. |
| [Finding](#finding) | [C1566 argument](../../claims/Yin_C_A1566_v1.md#argument) | Whole argument through restoration of the omitted layer, with C1565 (4) taken as a premise. |
| [Finding](#finding) | [C1565](../../claims/Yin_C_A1565_v1.md#decision-initial) | Primary splitting and applicability of the intersection, Brown measure and integral assertions to both flags. |
| [Finding](#finding) | [C1550](../../claims/Yin_C_A1550_v1.md#decision-reviewed-ordered-rank-two) | Gaussian arithmetic and Gauss's lemma for primitive division. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring, matrix and support conventions, full logarithmic multiplicativity and inverse criterion. |
| [Finding](#finding) | [HS07 U002](../literature/HS07/Yin_U002.md#hs07-u002) | Full logarithms of shifts, finite positive logarithm and Brown uniqueness for the adjoint and corners. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Shears and units in the logarithmic ring. |
| [Finding](#finding) | [C1311](../../claims/Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Singular tail comparison for contractions and its equal-rank use. |
| [Finding](#finding) | [C1504](../../claims/Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Equation (2) for the positive operators extended by identity. |
