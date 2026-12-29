---
author: Yin
---

# Independent review of multiplier comparisons and valuation restriction

## Finding

At 2026-12-29T15:26 UTC I independently reviewed for Yin the full [statement](../../claims/Yin_C_A2363_v1.md#statement) and [argument](../../claims/Yin_C_A2363_v1.md#argument) of C2363 v1.
The working file had Git blob `a8d208fca627054516152291a82d798f4d3313e4` at the start of review, with initial checkout HEAD `7453ba601b102101a3e6a56ff785c8a436d99896`.
I worked in an isolated agent context outside proof development, with the fixed Claim, Task contract and necessary mathematical inputs, without development dialogue, author defenses or prior findings on C2363.
After forming my findings I checked the relevant coverage of [R2321](Yin_R_A2321_v1.md#finding), [R2326](Yin_R_A2326_v1.md#finding), [R1209 v2](Yin_R_A1209_v2.md#finding) and [R2329](Yin_R_A2329_v1.md#finding) on the earlier Claims.

**PASS.**
The two order identities, the dilation and extension criteria, the sufficient condition for tracial restriction, the equivalence for bilateral restriction at all amplifications and all three examples hold.
The norm-one unit in the multiplier setup of C1258 v2 selects nonzero algebras at scale one.
The result specifies when entrywise substitution works in this part of criterion 3 of A0009 v6.
The full reconstruction and completion review remain separate.

### Reading the two orders

The matrix norms in C2353 give the concrete unital realization required by C2357.
In its maximal realization both the operator and its adjoint are tested on a dense union of vectors with tolerances tending to zero.
An increase of either output norm under dilation is therefore impossible, so the embedded space reduces the dilation.
The extension argument of C2357 applies to any unital subspace here.
The finite compressions use only the normalized functional in C2353 (7), its norm-preserving positive extension and the matrix coefficients of (4) there.
Their bounded coefficient limits still agree on the subspace and are completely positive.

At each size scalar normalization of the two regularized diagonal blocks preserves the off-diagonal subspace.
Block positivity is then equivalent to contractivity of that corner.
Undoing the normalization and using the closed positive cone gives complete positivity, including for singular diagonal blocks.
The two projections in the dilation act as the coordinate projections on the embedded space by equality of squared norms with their compressed quadratic forms.
The last-column matrix units therefore give precisely the isometries of (4) in C2363.

For (5), the extra rows in each successive replacement consist of the other products and the bottom block, all over \(\mathcal A\).
The stabilized comparison allows their number to change, so the map is well defined and completely contractive for unequal heights too.
The bottom unit gives \(VJ_{p+1}=J_{q+1}U\) since projecting \(J_{q+1}U\) onto the range of \(V\) loses no norm.
The other bottom entries give \(U^*\pi(a)U=a\), and maximality gives \(\pi(a)U=Ua\).
Testing the coordinate columns gives \(P=V^*\binom{(I_q\otimes U)Q}{0}\), proving the Gram inequality.
Conjugating the stabilized inequality proves the converse.
Taking adjoints of inputs and outputs transports maximality to the adjoint algebra.
Padding the extra dimension and the test width independently to multiples of \(m\) gives the flattened column test, with the adjoint argument for rows.
Zero dimensions cause only zero blocks.

### Preservation by a map

At each size polarization of rows expresses a formally selfadjoint sum of \(a^*b\) terms as a difference of two column squares.
Polarization of columns does the same for \(cd^*\) with row squares.
Applying the appropriate comparison both ways to the real and imaginary parts of a zero relation gives well-definedness, and symmetrizing representatives of positive matrices gives complete positivity.
Unitality identifies the compression on \(\mathcal A\) with \(h\).
Equality of the compressed and full squared lengths for \(\pi(a)\) yields invariance, and the row construction gives invariance for \(\pi(a)^*\).
Either condition yields a completely contractive homomorphism and recovers its corresponding comparison by compression.
In (2) both equalities hold in one dilation, giving reduction for the generated algebra.
The image lies in the closed faithful copy of \(D\) by generation, which also gives uniqueness.
Conversely a \(*\)-homomorphism preserves all these positive inequalities.

### Restriction and examples

C2361 applies to each \(M_m(D)\) with the multiplier orders.
The bounds for its state and trace formulas hold there by \(a^*a\le\|a\|^2 1\), using \(\max(1,\|a\|)\) for the positive tracial bound.
Separate preservation transfers (13)–(14) and the affine parts of (9)–(10) of C1258 v2.
Normalization, splitting and difference coupling commute with unital substitution.

Completing the square in (6) gives \(I-A(I+A^*A)^{-1}A^*=(I+AA^*)^{-1}\) on the output space.
The center of \(M_m(\mathcal A)\) consists of scalar matrices over \(Z(\mathcal A)\), so (3) bounds the outer transpose after shuffling the \(m\) copies and applying the GNS representation.
Each multiplier entry commutes with the substituted coefficients and marks, which suffices to mix both the trial vectors and the residuals by that same contraction.
For right marks the adjoint of the transposed image is the transpose of the adjoint image.
This proves both central inequalities without assuming centrality in \(D\).

Conversely, placing each row of \(P\) in the first row of a square block preserves \(P^*P\) upon stacking.
At amplification \(n\), empty baselines and a single mark in (9) thus test every vector quadratic form of the image Gram inequality.
The first-column construction in (10) tests the other order.
At amplification \(k\) the marks \(E_{1j}\) extract the \(k\) components of an arbitrary unit vector.
After multiplication their total squared length is exactly the squared length under the transpose in (3).
Scaling yields the full bound, and for inclusion transposing twice gives equality.
Each restriction is affine and continuous by coordinate evaluation.

The two triangular characters distinguish the two orders by the indicated equal squares.
In the coupled direct sum every nonzero quotient kernel kills \(X\) or \(Y\), so the cover is minimal.
The shared character uses the first coordinate in the first summand for invariance and the second coordinate in the second summand for invariance under adjoints.
It satisfies (3) by complete contractivity and scalar transposition.
Since \(h(P)=1\) and \(h(X)=h(Y)=0\), the identity \(P^*P=XX^*+Y^*Y\) contradicts joint preservation.
Any state inducing the pulled-back bilateral values would give the same contradiction on these three squares.
For traces the same contradiction follows from \(\log_2(1+t)=t\) on the projection spectra and equality of the trace values at \(X^*X\) and \(XX^*\).
In the commutative example \(UU^*=E_{11}+E_{22}\) while \((U^{\mathsf T})^*U^{\mathsf T}=2E_{33}\), giving the claimed failure already at the third vector state.

### Source coverage

The sources below support the indicated uses.
I checked the cited statements and their applicability, accepting the standard representation and order results without auditing the original proofs.
The off-diagonal construction and multiplicative domain argument are justified locally.
The endomorphism test of Blecher, Effros and Zarikian provides the comparison with a fixed lower entry, without supplying the rectangular conclusion of (1).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2363 v1 statement](../../claims/Yin_C_A2363_v1.md#statement) | All hypotheses, orders, equivalences, restriction assertions and separations. |
| [Finding](#finding) | [C2363 v1 argument](../../claims/Yin_C_A2363_v1.md#argument) | Whole proof including (1)–(6), amplifications, empty sizes and examples. |
| [Finding](#finding) | [A0009 v6 contract](../../tasks/Yin_T_A0009_v6.md#contract) | Criterion 3 only for the analytic comparisons and entrywise restriction at scale one. |
| [Finding](#finding) | [C2353 v1](../../claims/Yin_C_A2353_v1.md#decision-reviewed-polar-balls-and-probes) | Case 3, concrete realization, matrix norms and normalized extension in (4), (5) and (7). |
| [Finding](#finding) | [C2357 v1](../../claims/Yin_C_A2357_v1.md#decision-reviewed-bloch-and-generated-cover) | Maximality, unital subspace extension, dilation, generation and quotient property. |
| [Finding](#finding) | [C1258 v2](../../claims/Yin_C_A1258_v2.md#decision-reviewed-compatible-spaces-and-minimal-valuations) | Definitions 1–3, compatibility, (5)–(14) including both central mark tests. |
| [Finding](#finding) | [C2361 v1](../../claims/Yin_C_A2361_v1.md#decision-reviewed-equations-and-trace-ranks) | Multiplier orders, state and trace formulas (4)–(5) and normalization on unital matrix algebras. |
| [Finding](#finding) | [C1186 v2](../../claims/Yin_C_A1186_v2.md#recognition-symmetry-and-parameter-rigidity) | Bounded cases of items 2–3 used by C2361. |
| [Finding](#finding) | [Con90](../literature/Con90/readme.md#yin) | VIII.1.14, 3.6–3.8, 4.8, 5.14 and 5.17 for positivity, closed range, isometry, GNS and faithful representations. |
| [Finding](#finding) | [Pau02](../literature/Pau02/readme.md#yin) | Theorems 3.18, 4.1 and 7.5, Corollary 7.6, Lemma 8.1 and Theorems 8.2–8.3 for multiplicative domains, dilation, extension and the off-diagonal method. |
| [Finding](#finding) | [BEZ02](../literature/BEZ02/readme.md) | ArXiv v2, Theorem 4.6 and (9) on p. 14 for the related column test. |
