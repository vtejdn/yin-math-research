---
author: Yin
---

# Independent review of inverse binomial differences for signed permutations

## Finding

On 2026-12-25T05:28 UTC an isolated agent for Yin independently checked the full statement and argument of [C1873 v1](../../claims/Yin_C_A1873_v1.md#decision-initial) as submitted at 05:26 UTC.
The reviewer had no part in developing the proof and received the fixed proposal, access to the necessary mathematical inputs, the invoked trace convention and the applicable rules.
No proposer dialogue, defense, development summary or prior finding on this submission entered the inspection.

**Mathematical conclusion.**
Equations (1) and (2), including the common kernel assertion, follow under their stated hypotheses.
The opening description should identify \(R\) as the matrix with at most two terms per row.
The Gram matrix need not have this property, as \(U=V=g\) with \(g\) of infinite order gives \(R^*R=2-g-g^{-1}\).
The argument itself uses the two terms of \(R\) correctly.

For a length \(m\) cycle with return \(\epsilon g\) of underlying order \(d<\infty\), the normalized moments vanish off multiples of \(md\) and equal \(\epsilon^{dq}\) at \(mdq\).
This yields the stated root law and the rational fixed projection by averaging over \(2md\) powers.
Infinite order gives Haar measure.
The chord bound counts at most \(bh\) nontrivial roots within distance \(h\) in either degree \(b\) root set, even if the endpoint \(-1\) is counted twice.
The Haar bound is \(h/2\).
The identity \(JX(I-V)U^*=I-W\) and equal nullities thus give \(f_X(h)\le4h\) by comparing the traces above the thresholds and subtracting the common atom at zero.
Commutation makes the cut \(|I-Z|\ge s\) reducing for \(X\), with equal nullities there for \(X,T\).
The omitted part has normalized trace at most \(s/2\), so \(s=2\sqrt h\) gives \(f_T(h)\le3\sqrt h\) for \(h>0\), sufficient for (1).
Both tails are integrable against \(dh/h\) at zero, and the positive parts are finite by logarithmic ring closure.

For the kernel correction, the compressed resolvent inequality in C1872 applies to \(JJ^*+\delta I\) without commutation with \(e\).
The Haar logarithm is integrable, so taking \(\delta\downarrow0\) gives a finite lower bound for \(\mathrm t_e\log C\).
Thus \(C^{-1/2}\) is a logarithmic unit in the corner.
Since \((I-f)J^*e=0\), the complementary map has dense range in \(I-f\), and equality of the complementary traces forces its polar initial projection to be \(I-e\).
For the resulting unitary \(S\), one has \(L^*Se=C^{-1/2}\) and \(MSe=-C^{-1/2}\), using \((I-V)^{-1}(I-V^*)=-V^*\) and \(UV^*e=e\).
Shears using the inverses of these first blocks leave invertible block diagonals in the logarithmic ring.
Each first block contributes \(-\mathrm t_e\log C/2\), so the remaining two blocks contribute \(\mathrm t_e\log C\) together.
Normality of \(I-W\) makes its first row and column of blocks zero, and its complementary restriction is injective with finite logarithm by the cycle estimate.
This proves (4), including both zero directions on \(f\), also when one corner is empty.
The bounded positive matrix \(C+I-e\) has rational group-ring entries and is an affiliated unit by injectivity.
The successive scalar Gram pivots of C132 therefore put the inverse entries in the division closure.
Restriction to the finitely generated subgroup of the labels preserves the calculation by the identical action on each right coset.

The Haar law of \(Z\) excludes a finite basis orbit since such a cycle contributes atoms of positive mass.
Commutation rules out any return by a positive power of \(Z\) to a finite \(W\)-orbit.
The diagonal of \(eZ^n\) thus vanishes for \(n>0\).
The polar isometry intertwines the restrictions to \(e,f\), so both \(f\) and its complement carry the corresponding Haar masses.
Multiplicativity on the complement gives the equality of omitted logarithms.

In the torsion-free case each positive return contributes one fixed copy and \(\log m\), each negative return contributes \(\log2\), and the other cycles contribute zero.
The isometry \(HD^{-1/2}\) preserves the summed trace and identifies the correction with \(\ell(R^*R)-\ell(D)\), cancelling exactly the positive return lengths.
The range of \(R\) has support \(f\).
On each tree the signed changes propagate uniquely from the root, and a component with all remaining rows zero on constants would give a kernel vector.
The extra row therefore leaves a unit label, a factor \(2\), or a Haar binomial up to a signed unit after elimination.
These have full logarithms \(0,\log2,0\), respectively.
This includes loops and singleton components.
Keeping the corresponding original rows gives the Gram inequality, which passes to the logarithms by positive regularization and decreasing limits.
The empty selection gives zero as stipulated.

**Source scope.**
The five cited arguments supply the required interfaces.
For C513 the [HS07 source record](../literature/HS07/Yin_U001.md#affiliated-logarithms) covers Definition 2.1, Lemmas 2.3–2.4 and Propositions 2.5–2.6 in the author edition, pp. 3–7.
Rescaling the faithful tracial state to a summed or restricted trace preserves the logarithmic identities.
This inspection relied on that recorded source check without a fresh audit of the original proofs.
No unresolved source input was found.
The [A0006 convention](../../tasks/Yin_T_A0006_v2.md#contract) agrees for integral \(T\), including zero.
This finding concerns the specified class of matrices and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1873_v1.md#statement) | All group, trace and Haar hypotheses, (1), the common kernel, and the torsion-free formula and bound (2). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1873_v1.md#argument) | Whole proof including unbounded triangular factors, commuting factor, cycle cancellation and square selection. |
| [Finding](#finding) | [C1872](../../claims/Yin_C_A1872_v1.md#decision-reviewed-return-subgroup) | Resolvent compression and the triangular calculation extended in C1873. |
| [Finding](#finding) | [C1491 v2](../../claims/Yin_C_A1491_v2.md#decision-reviewed-extreme-products) | Haar logarithmic integral including the radial limit. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring, inversion, multiplicativity and shears in finite corners. |
| [Finding](#finding) | [C1867](../../claims/Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Contraction estimates for affiliated operators and reducing cuts. |
| [Finding](#finding) | [C132](../../claims/Yin_C_A0132_v1.md#decision-maximal-fiber) | Matrix inversion by scalar Gram pivots in the division closure. |
