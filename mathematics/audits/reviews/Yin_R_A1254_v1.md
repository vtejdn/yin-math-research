---
author: Yin
---

# Conditional orthogonality and cancellation for the diagonals in C1303

## Finding

At 2026-12-22T19:46 UTC I independently reviewed for Yin the full [statement](../../claims/Yin_C_A1303_v1.md#statement) and [argument](../../claims/Yin_C_A1303_v1.md#argument) of C1303 v1 as registered at 2026-12-22T19:43 UTC.
I was a separate agent outside proof development.
For this initial review I received the fixed claim, its mathematical dependencies, the applicable rules and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope.
I saw no development dialogue, defense or earlier review of this claim.
I checked the required implication of C1302 directly while its review was being conducted separately.

**I find the argument complete for the specified successive amalgamated free products, at every fixed \(h\ge1\).**
The argument uses the actual construction of C1299 beyond the agreement of its embeddings.
It establishes the two assertions about affiliated sums without a moment hypothesis.
This finding addresses no determinant bound or Task completion.

### Projection after the earlier choices

I checked [C1299](../../claims/Yin_C_A1299_v1.md#argument) with the two sequences \(\mathcal N(K)\) and \(\mathcal N(H_j)\) and the given extra sequence.
Marked convergence gives the group traces of every fixed word, and the quotient maps preserve the marks.
The common diagonal therefore agrees on generators and hence on \(\mathcal N\) by normality.
The group maps into the products are injective by a moving coordinate for \(S\ne\varnothing\) and by any coordinate for \(S=\varnothing\).
The [tracial inclusions in C1279](../../claims/Yin_C_A1279_v1.md#inclusions-and-a-repeated-diagonal) apply since the maps preserve trace and the disjoint tensor positions have product trace.
The free product trace restricts to each prescribed trace by the factor expectations, which also put both generating factors in its centralizer.

For the induction in (3), the [expectation square](../../claims/Yin_C_A1299_v1.md#expectation-when-fixed-positions-are-added) applies with the new label \(k_b\) distinguished and the fixed lists \(R\subset R\cup\{i\}\).
Both types still have infinitely many unused labels, so the permutation in that argument can fix all labels used by the first approximant.
Consequently a centered letter from a smaller factor remains centered over the larger base.
Testing a smaller reduced word containing the opposite factor against a member of the selected larger factor gives zero.
If multiplication combines the first two letters, the base part multiplies a centered opposite letter and leaves it centered by bimodularity.
The centered part still gives an alternating word.
Thus the factor expectation sends the smaller product into the selected smaller factor.

Write \(F\) for the selected larger factor, \(B=\mathcal W_{p+1}(R)\bar\otimes\mathcal N_i\) and \(C=\mathcal W_p(R\cup\{k_b\})\bar\otimes\mathcal N_i\).
Since \(\mathcal N_i\) belongs to the larger base, \(E_F(B)\subseteq C\subseteq F\cap B\).
For \(x\in F\) and \(z\in B\) this gives
\[
  \langle x-E_Cx,z\rangle=\langle x-E_Cx,E_Fz\rangle=0 .
\]
This verifies the projection step.
The finite subsets containing \(k_b\) are cofinal in the enlarged fixed list, so the induction hypothesis there gives precisely the selected original assignment.
At \(p=0\) the two targets coincide.

### The last differing position

For every distinct pair, conjugate symmetry allows \(i=\max(S\triangle T)\) to belong to \(S\).
All later labels are common, so both elements embed together from the product at \(i\) through trace-preserving factor inclusions.
Earlier assignments can differ arbitrarily by (3).
After subtracting \(d_S E_{\mathcal N}x\), the remaining input \(x^\circ\) has every fixed marked Fourier coefficient zero in the ultralimit.
At index \(j\) a test with word \(w_j\) on \(i\) and arbitrary bounded \(z_j\) on the other positions pairs with at most one group element of the moving diagonal, namely \(w_j\).
The modulus is at most \(|\widehat{x^\circ_j}(w_j)|\,\|z_j\|_2\), since the remaining coordinates give a unitary, including the unit on the extra sequence.
The estimate extends by the trace isometry from Fourier polynomials.
The finite lists of other positions form a directed union and the standard words span a dense subspace on \(i\), so these tests suffice for the entire target of (3).

The removed term lies in \(\mathcal D\) and is exactly the projection there by the trace isometry.
Thus the base expectation of \(X\) is \(E_{\mathcal D}X\).
The opposite factor contains \(Y\), so freeness over the base kills the mixed centered product and projection onto \(\mathcal D\) gives (1).
Only the moving side needs an injective coordinate at \(i\).
This covers nested and incomparable subsets, the full ultrapower on the empty side, and \(h=1\).

### The affiliated sum

I checked [C1302 (4)](../../claims/Yin_C_A1302_v1.md#statement) with \(\mathcal W,\mathcal D,(\mathcal A_S)_S\) and \(r=2^h\).
These are unital inclusions with a faithful normal tracial state, and (1) is exactly its pairwise hypothesis.
In the [multiplier argument](../../claims/Yin_C_A1302_v1.md#argument), inverse order twice makes the bounded iteration increasing with the stated scalar upper bound.
The resolvent difference for truncation at \(\epsilon L/4\) has support trace bounded by the discarded tail by polar decomposition.
The resulting bound on the relative open interval \([0,L^{-1/2})\) excludes a kernel in the limit.
The low spectral cuts control products in measure, and the bounded resolvents then converge in \(L^2\), so the conditional estimate passes to this same multiplier \(b\).

For zero sum, \(H(t)=0\) in C1302.
The bound \(\tau(P_iP_j)\le2\epsilon\tau(P_j)\) replaces the finite subgroup intersection estimate in [C581 (9)](../../claims/Yin_C_A0581_v1.md#traces-of-intersections-of-large-spectral-subspaces).
The [polar restriction in (10)](../../claims/Yin_C_A0581_v1.md#two-bounds-on-one-singular-subspace) gives \(\|R_i(1-Q_i)\|\le1/2\), hence \(\tau(R_iQ_i)\ge3\tau(R_i)/4\).
The coefficient after rescaling the integral of \(tT(t)\) is \((2r)^2\,2r(4+2r)\epsilon<1/2\) by choice, so each \(X_Sb\) is square integrable.
Projection of their zero sum onto each \(L^2(\mathcal A_S)\) puts \(X_S b\) in \(L^2(\mathcal D)\), and \(b^{-1}\in L^0(\mathcal D)\) recovers the conclusion.

In (2) the empty summand may be set to zero.
The normal isomorphism \(d_S:\mathcal N\to\mathcal D\) extends onto the affiliated algebra by polar and spectral calculus, and the full map on affiliated operators remains injective by preservation of support traces.
Thus \(a\in L^0(\mathcal N)\) and the common image has coefficient \((-1)^{h+1}\), which never vanishes.

### Source coverage

I found the source support sufficient at these uses.
I checked the [AP18 draft](../literature/AP18/readme.md#yin-edition), printed pp. 75–76, 102–105 and 139–140, for [bounded representatives](../literature/AP18/readme.md#tracial-ultraproducts), [affiliated operations](../literature/AP18/readme.md#central-spectral-variables) and [tracial projections](../literature/AP18/readme.md#expectation-as-orthogonal-projection).
Proposition 5.4.1, Proposition 7.2.3, Lemma 7.2.7, Theorem 7.2.8, Theorem 9.1.2 and Remark 9.1.3 apply to the tracial algebras here.
I also checked [GY19, arXiv v1](../literature/GY19/readme.md#the-two-factors-and-the-common-algebra), Appendix A, Definition A.1, the conclusion following Proposition A.2 and Proposition A.3 on pp. 30 and 32.
The required faithful normal expectations exist on the unital inclusions, and the construction allows nonseparable algebras.
I accept these external results at statement and applicability level without a full review of their proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1303 v1 statement](../../claims/Yin_C_A1303_v1.md#statement) | All fixed sizes, all pairs of full diagonal images, unchanged sequence, arbitrary affiliated sums and (2). |
| [Finding](#finding) | [C1303 v1 argument](../../claims/Yin_C_A1303_v1.md#argument) | Entire projection induction, Fourier test, conditional orthogonality and affiliated deduction. |
| [Finding](#finding) | [C1299 v1 argument](../../claims/Yin_C_A1299_v1.md#argument) | Successive products, expectation square, tensor inclusions, common labels and affiliated embeddings. |
| [Finding](#finding) | [AP18](../literature/AP18/readme.md#expectation-as-orthogonal-projection) | Theorem 9.1.2 and Remark 9.1.3 for all tracial projections used here. |
| [Finding](#finding) | [C1302 v1 statement](../../claims/Yin_C_A1302_v1.md#statement) | Part 2, implication (4) from (3) for this finite family. |
| [Finding](#finding) | [C1302 v1 argument](../../claims/Yin_C_A1302_v1.md#argument) | Conditional multiplier, join estimate, square integrability and recovery for zero sum. |
