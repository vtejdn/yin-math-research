---
author: Yin
---

# Spectral tests for amenable product tables and equality

## Finding

At 2026-12-16T14:38 UTC an independent agent for Yin found the full statement and argument of [C795 v1](../../claims/Yin_C_A0795_v1.md#decision-initial) valid at blob `64c7dc8234821688f734a486d6ef9362a8569f7e`.
The reviewer took no part in developing the proof and received the fixed mathematics and its scope without development discussions or author defenses.
The reviewer formed and reported the initial findings before reading the assessment and checking the earlier [review of C103](Yin_R_A0139_v1.md#whole-finding).
The conclusions are necessary conditions on tables and zero products.
They leave the general [domain question](../../tasks/Yin_T_A0002_v2.md#contract) open.

### Conditional means and multiplicities

The identity labels and generation reduce the kernel of \(\mathcal L\) in the regular representation to invariant vectors, hence to zero by infinitude.
Normalized Følner indicators yield approximate kernel vectors.
Thus the positive spectral subspaces near zero are nonzero, and \(t^2\le st\) there gives the stated adjoint error after normalization.
Positive weights bound every entry separately.
Countability gives a common subsequence for all translated inner products, so the quotient by the null space preserves the list norm, translation action and all relations in (6).
The three finite Gram conditions follow by the indicated unitary changes of coordinates, and all their constraints survive taking real parts.

The cross term in \(S\) is \(2\|w\|^2\).
The conditional variances sum to at least \(S+2\|w\|^2\) and at most \((u+v)S\), since the centered second moments of \(Z,W\) are each at most \(S\).
Equality therefore forces \(w=0\), and the two positive defects of the squared norm bounds annihilate the respective vectors, giving (8).
In the torsion-free case a zero norm would make all row laws or all column laws identical, impossible by finite support and infinite order.
The finite group example correctly shows why infinitude matters in (1).

For three rows the double counts solve the three degree equations with common degree \(n-t\).
The resulting centered row eigenvalue is \((n-t)/(4n)\).
With no triples equality would give the nonintegral rational eigenvalue \(3/2\) of \(3R_B\).
With triples, \(t=n\) contradicts torsion-freeness and (8) makes every triple vector zero.
A double missing a row of maximal squared norm \(M\) gives a column norm at least \((1/(2u)-1)\sqrt M>\sqrt M\).
Each row sees the same column norms and at most three values, yet the triples supply all row norms and the double supplies a larger value.
Thus the three row norms cannot be distinct.
If exactly two row norms coincide, the third row sees at most two values by the zero sum, again too few.
If all coincide, the columns of squared norm \(M\) contain only triples and their labels form a nonempty finite set invariant under each row translation.

### Pair fibers and the kernel obstruction

Averaging over mates gives both matrices in (3).
Minimality over complex coefficients excludes the projective boundary in C103, so its finite grading kills every normalized real additive labeling.
The two coset decompositions there give separate generation, preserved under the normalization and under reversing the adjoint product.
Applying the grading to log moduli and to the conserved weighted squared norms in (9) gives unit moduli and (10).
At equality, if either centered maximum is negative, take it on the row side.
Strict negativity on coordinate differences forces every edge.
Taking squared norms in (9) and using (10) forces \(\operatorname{Re}\langle X_i,U_iY_j\rangle=0\), so the off-diagonal real inner products of the row list all equal \(\mu_A uS\).
The zero sum of the row list forces \(\mu_A=-1/(m-1)\), contradicting integrality of the rational eigenvalue \(m/(m-1)\) of \(mR_B\) since two rows would make \(B\) translation invariant.

At zero centered maxima, (9) identifies the real Gram entries for the two lists after normalization.
For the second construction, \(\alpha Q=0\) puts the nonzero range of \(Q\) in a proper closed subspace, so self-adjointness gives a nonzero kernel.
An isolated zero would give a nontrivial scalar projection in the reduced algebra.
The spectral vectors in (11) thus exist and yield (7) even without pair fibers, since \(a_i^{-1}a_h=b_jb_l^{-1}\) at a collision.
For pairs, \(\overline c_i c_{i'}=-d_j\overline d_{j'}\) gives the opposite sign.
Averaging over all \(mn\) cells cancels the two walk terms in (12), leaving exactly the two squared sums with the displayed coefficients.
The fixed positive eigenvalues off the kernels give distances \(O(r_s)\), proving the range conditions in the Gram limits.

The unit vectors for \(m(J_m-R_A)\) coincide precisely within parts, and similarly for columns.
For \(m<n\), positive entries of \(mR_B\) are integers strictly below two, giving the claimed part sizes and divisibility.
Singleton parts throughout would force strict negativity on the centered space.
Simultaneous Gram uniqueness would force zero cross entries and hence zero sums in each part.
Identifying one unit vector across two parts changes a cross entry while preserving these sums, which suffice for the kernel condition.

In a one-dimensional row kernel the unit diagonal forces a balanced sign vector.
The estimate (13) extends to each fixed word and its inverse, so every relator has phase one.
After twisting, the differences divided by \(r_s\) are bounded for each group element and retain a cocycle in their Gram limit.
The norm of \(\beta^*\xi_s/r_s\) is one while \(\|Q\xi_s/r_s\|\le\sqrt s\), giving precisely the annihilation and nonvanishing in (14).
The map on column lists sends the cocycle to \(v_0\) and the closure of the coboundaries into \(v_0^\perp\).
After projection the row list must be \(\sigma_i z\) with \(z\ne0\) by equality.
The row functional kills both the original list by (14) and every coboundary by balance and \(\sum_i\sigma_iU_i^*z=0\), contradicting its value \(m\|z\|^2\) on the projected list.
Reversal gives the column result.

### Source checks

The reviewer checked the cited original statements and their applicability, accepting the external theorems without auditing their proofs.
The discrete subgroup is closed, its generating sets are finite, and both operators used for spectral localization are bounded positive operators.
For the countable amenable subgroup, reduced assembly is onto and the trace image lies in \(\mathbb Z\) by torsion-freeness.
A scalar projection has trace in \([0,1]\), so faithfulness excludes every nontrivial one.
Only the countable scope of [L94](../../ledger/Yin_L_A0094_v2.md#scope-of-the-correction) is involved.

The uniform link comparison also checks out.
The discrete action preserves types and has trivial simplex stabilizers and finite quotient.
Connected links give gallery connectivity by passing through stars along a path in the connected one-skeleton.
The degree-weighted walks have the indicated singular values, giving determinant \(1-u-v\) for the link matrix.
A disconnected link already gives norm one.
This confirms the attribution independently of the direct weighted argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0795_v1.md#statement) | All hypotheses, weighted and uniform tests, arbitrary multiplicities in (7), minimality, equality constraints and reduction from a hypothetical counterexample. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0795_v1.md#argument) | Entire proof through (14) and the final projection contradiction on both sides, including the graph and uniqueness arguments. |
| [Finding](#finding) | [C103 v1](../../claims/Yin_C_A0103_v1.md#decision-minimal-support-degree) | Finiteness of the normalized grading and the two generating sets under complex inclusion-minimality. |
| [Finding](#finding) | [BHV08](../../literature/pdf/BHV08--draft-2007.pdf#page=472) | Draft of 23 February 2007, Corollary G.3.4 and Theorem G.5.1, pp. 457 and 466–467, for closed subgroups and the left Følner estimate. |
| [Finding](#finding) | [AP18](../../literature/pdf/AP18.pdf#page=37) | Section 2.2, pp. 31–32, continuous and bounded Borel calculi. |
| [Finding](#finding) | [HK97](../literature/HK97/Yin_U001.md#amenable-assembly) | Publisher TeX, Section 1, Theorem 1.2 and Corollary 1.3 for the countable amenable case. |
| [Finding](#finding) | [BCM04](../literature/BCM04/Yin_U001.md#assembly-trace) | Author PDF, Definition 3.5 and Section 6 through Theorem 6.3, pp. 9 and 18–19, for the reduced trace. |
| [Finding](#finding) | [Opp25](../../literature/pdf/Opp25--arxiv-v1.pdf#page=7) | arXiv v1, pp. 3–7, link eigenvalues, matrix and Theorem 3.6 for the uniform comparison. |
| [Finding](#finding) | [C765 v1](../../claims/Yin_C_A0765_v1.md#the-hilbert-space-estimate) | Three edge types and the historical attribution in BHV08, Chapter 5, p. 229. |
| [Finding](#finding) | [L94 v2](../../ledger/Yin_L_A0094_v2.md#scope-of-the-correction) | Countable scope of the scalar projection argument in L94 v1. |
