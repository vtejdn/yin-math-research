---
author: Yin
---

# Kernel projections for free quotients with a conjugation gap

## Finding

At 2026-12-27T12:08 UTC I independently reviewed for Yin the entire statement and argument of [C2079 v1 as proposed at 2026-12-27T12:03 UTC](../../claims/Yin_C_A2079_v1.md#decision-initial).
I worked in a separate agent context and took no part in development or repair.
I received the fixed proposal, its scope and the applicable rules without proposer discussion, drafts, defenses or prior findings on this Claim.
I formed my mathematical judgment from the fixed text, the [A0003 v3 contract](../../tasks/Yin_T_A0003_v3.md#contract) and the required mathematical inputs before consulting their selected assessments and review coverage.

**The argument proves (2) and (3) with the stated quantifiers, including the wreath product assertion and the criterion for complete deletion in this class.**
The subgroup can serve a finite list with separate comparison matrices.
The proof descends the kernel projection and makes no assertion of descent of those comparison matrices.
Whether every rank residue has an opposite remains a separate question, as does unrestricted deletion in A0003.

### Free generators and conjugation estimates

For the interval of heights, the reverse triangle inequality at each nonidentity element of \(N\) bounds the squared displacement of the new vector under \(a_i\), \(i\ge2\), by the mean squared displacement of \(\xi_D\) under \(a_1^{-l}a_i a_1^l\).
For \(a_1\) only the two endpoints survive in the difference of the mean squares, with total absolute sum at most \(2/(2D+1)\).
Failure of every finite gap therefore contradicts (1).
The zero Hilbert space needs no unit vector argument.
In the free quotient a reduced product of the new letters groups into nonempty reduced words at constant height separated by nonzero powers of the height generator.
This proves freeness, and projection to height gives infinite index already inside the original free subgroup.

The finite union of loops has a missing signed edge because the full connected coset graph is infinite.
The attached path and its two transverse loops preserve uniqueness of each outgoing signed edge, with the transverse label different from the path label up to inversion.
Each positive label thus defines an injective partial permutation, extendible without identifying vertices.
A spanning tree extending the old tree by the new path exhibits the old loop group as a free factor and gives the two extra letters.
One can use the prescribed basis on that factor.
Replacing \(b_i\) by \(b_i z\) is invertible with \(z\) retained.
Factoring the common right action of \(z\) bounds the squared norm of the mean by \(1-(\gamma')^2/(v+1)^2\) on the nonzero space.
The cycle cover gives \(D'\) conjugate lists with this same bound, so their combined average satisfies (4) by the triangle inequality.
Each nonzero coset entry for a fixed label has quotient word \(y^{-l'}w y^l\) with \(w\) from a fixed finite set.
Recording edges outside the cycle tree costs at most this word length, and the lift discrepancy is one left coefficient in \(N\).
There are \(O(D')\) such entries per label, so even one variable per letter gives polynomial size.

The conjugation character of \(P^aQ^b\) has exponent \(b_i'a-a_i'b\) modulo \(d\).
It is nontrivial off \((0,0)\), including for composite \(d\).
In the moment of order \(2k\), centering excludes every singleton sample index, leaving at most \(k\) distinct indices.
The probability that any nontrivial character average exceeds \(1/2\) in modulus is at most \(C_k 2^{2k}d^2s^{-k}\), tending to zero for \(k\) fixed sufficiently large after the polynomial size bound.
The collision probability for both signs of the shifts is at most \(s^2n/d=1/s\), since negation preserves cyclic distance.
No conditioning on distinct shifts is used.
The identity Fourier coefficient is traceless, and the Hilbert–Schmidt norms of the other coefficients are bounded after averaging by the permutation average of their norms.
Parseval with the summed matrix trace proves (5), and the reverse average is its Hilbert space adjoint on the trace-zero subspace.

For the projection \(q\) in (6), \(qP_i=(I-D_0)P_i\) because \(q\le I-D_0\) contains each indicated range.
The sum of the lost traces is at most \(t\) by orthogonality of the translated omissions.
If \(\mathrm t(q)<t\), the mean squared distance to \(q\) is at most \(2t/s\).
The variance around \(\bar P\) is at least \((1-\lambda^2)(t-t^2/d)\) by separating the scalar part in (5).
Here \(t>0\), so \(2/s<(1-\lambda^2)/4\) forces \(t>3d/4\).
The other orthogonality condition gives the same implication for the adjoints.

### The two kernel inequalities

The left action in left coset coordinates multiplies the summed trace by \(e\), since each diagonal trace vector is a right translate of the original one.
This unitary identification preserves support and affiliated operations.
The inverse of an invertible rational matrix has rational entries by Gram elimination, since every initial set of columns is independent on affiliated columns and its Gram matrix is a unit.
A Schur border therefore reduces rational inputs to group-ring matrices up to invertible rational operations and identity summands.
For the subsequent linearization, the inverse-letter equation \(gy-x=0\) has pivot \(g\), so even these equations split off invertible blocks using only positive letters in the pencil.
Adding identities to reach the common size \(n\) leaves the row minus column differences fixed, allowing \(a,b\le 2n\) within the polynomial bound.

The lifts generate \(J\) together with \(N\), and each reduced nonempty quotient word has zero expectation onto \(M_N\) even after moving all vertex coefficients to the left.
Consequently [C1003 (1)–(3)](../../claims/Yin_C_A1003_v1.md#several-transport-relations) applies with both edge algebras equal to \(M_N\) and transport by each lift.
For the adjoint one uses the inverse basis and conjugates the coefficients back to the left.
In particular \(W=\operatorname{lp}(Yp)\) is over the vertex and \(I-W\) dominates the actual adjoint kernel.
Minimality gives \(q\le I-W\) for the vertex projection of that kernel.
An estimate on the dimensions of the two kernels alone would not give this orthogonality.

Let \(E\) select the first \(d\) input coordinates and \(L\) select the last \(l\) output coordinates.
On the module of \(p\), \(E\) has kernel \(p_0\) and image projection \(f\), giving \(\mathrm t(p)=\mathrm t(p_0)+t\).
The image of \(Yp_0\) lies in \(W\cap\ker L\) and has dimension at least \(\mathrm t(p_0)-\nu B_0\).
Thus
\[
  \operatorname{rk}(LW)\le t-\nu Y+\nu B_0.
\]
For the coefficient \(Y_{g_i}\) one has \(LY_{g_i}=(I-D_0)W_i E\) after identifying the trailing rows with their coordinate subspace.
The top rows of \(Y\) are discarded and the trailing rows of \(\widehat B\) vanish, even when both input pencils use \(g_i\).
The range of \(E g_i p g_i^{-1}\) is the module of \(g_i f g_i^{-1}\).
Hence the range of \(LW\) contains all the ranges of \((I-D_0)U_i f U_i^*\), without a block-diagonal restriction on \(p\).
If \(\nu Y>\nu B_0\), (6) forces \(t>3d/4\), and one such range has dimension at least \(t-n\).

Interchanging the blocks of \(Y^*\) gives the same argument with the list \(U_i^*\) and lower diagonal pencil \(C_0^*\).
The second strict inequality would give \(\mathrm t(q)>3d/4\).
Together the strict inequalities would require \(a+d>3d/2-n\), contradicting \(a\le2n\) and \(d=s^3 n\) for large \(s\).
The pure last input and pure first output give the respective weak lower bounds, proving (12).

### Elimination and descent

The affine line changing \(V_{22}\) has bounded coefficients.
The [Vandermonde estimate in C22](../../claims/Yin_C_A0022_v1.md#simultaneous-generic-rank-and-degeneration) bounds the sum of rank deficits on any finite parameter set by the supremum rank for each affine pencil.
Both maxima therefore hold outside a countable union of exceptional points.
The block reaches full rank at the identity endpoint, and the two persistent nullity bounds cap the whole rank at its initial value by (12).
Eliminating the resulting unit leaves both nullities unchanged.

Write \(H\) for the matrix in (13) and \(T\) for the map induced by its lower left block from \(\ker C_0\) to \(U_J^n/\operatorname{im}B_0\).
Projection to the first input gives an exact sequence
\[
  0\longrightarrow\ker B_0\longrightarrow\ker H
    \longrightarrow\ker T\longrightarrow0.
\]
Projection of \(\operatorname{im}H\) to its first output has image \(\operatorname{im}C_0\), with kernel of dimension \(\operatorname{rk}B_0+\operatorname{rk}T\).
Thus the other excess \(\nu H^*-\nu C_0^*\) equals \(\nu B_0^*-\operatorname{rk}T\).
All images here are exact on affiliated columns, so one of these two excesses vanishing gives maximal comparison.
Transporting the source by the input change and the quotient by the output change, then deleting the identity coordinates, preserves rational realizability of the map.
The trace factor is \(e\) on both dimensions.
Every size and gap requirement holds eventually along the same sequence of subgroups for a fixed pair, proving the finite-list quantifier in (3).

For integer nullity \(h>0\), taking \(B=0\) with \(h\) rows makes the two dimensions \(eh\).
Faithfulness and the support description of images turn full rank into an isomorphism.
The stack \(Z\) is injective and contains the second output summand in its image, so \(ZF=(0,I_{eh})^{\mathsf T}\) and \(F\) parametrizes precisely the kernel.
Both Gram inverses are rational.
When \(h=0\) the kernel projection is zero.
For each bounded entry of the projection the identity coset column reconstructs its action on the separating trace vector.
The subgroup algebra acts on the right cosets by copies of its regular representation, preserving its actual inverses under inclusion.
This proves descent without normality of \(J\).

Direct sum with a matrix of the opposite residue gives integer nullity.
Conversely the rational kernel projection itself realizes that residue after bordering, since the rank shift is an integer.
For denominator \(d_1\) the opposite uses \(d_1-1\) copies, including the zero residue at \(d_1=1\).
The relative inverse formula then gives regularity when the monoid is a group.
In the reverse direction matrix regularity in \(R_G\) gives the kernel projections, hence all opposites if \(R_G=D_G\).

### Applications and scope of the inputs

The nonempty finite support of a nonidentity lamp configuration has trivial stabilizer under translation by the free group.
On each four-regular tree the induced forest of a finite set has at most its cardinality in internal edges, giving the factor two in the boundary estimate.
Integration and Cauchy–Schwarz give total squared edge difference at least \(\|\xi\|_2^2/2\), counting each edge once across the two generators.
Their maximum displacement is at least \(\|\xi\|_2/2\), also on the disjoint union by summing energies first.
The trivial lamp group gives the zero representation space.
Translations of one lamp position generate the base from generators of \(B\), and finite order forces trivial quotient and then trivial entries for torsion-free \(B\).

I checked the applied scopes of [R961](Yin_R_A0961_v1.md#finding), [R53](Yin_R_A0053_v1.md#whole-argument-finding) and [R1952](Yin_R_A1952_v1.md#finding), all independent.
[C131 v1](../../claims/Yin_C_A0131_v1.md#statement) selects [a self-review](Yin_R_A0165_v1.md#group-algebra-criterion).
I checked its deletion interface against the [regular ring](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and [epimorphism](../literature/JZ19/Yin_U001.md#epic-rank-linearization) source inspection.
Epicity gives the tensor equality for the regular closure, and the dominion property for its inclusion in \(U_G\) gives the converse.
Balancing on generators suffices by telescoping and inversion.
Clearing both outer tensor factors and using the negative of the finite-rank tensor map gives exactly the sign in the Task equation.
A solution gives the tensor equality back after cancelling those same outer units.
Thus unrestricted existence detects \(R_G\) for each affiliated element, and complete deletion is equivalent to \(D_G=R_G\).
I used established input results at these scopes without a new audit of the original external proofs.
The two background comparisons below supply no premise for (2) or (3).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2079 v1 statement](../../claims/Yin_C_A2079_v1.md#statement) | All hypotheses, (2) and (3), finite lists, rational numerical ranks, regularity, deletion and the wreath products. |
| [Finding](#finding) | [C2079 v1 argument](../../claims/Yin_C_A2079_v1.md#argument) | Whole proof, including both covers, (4)–(13), shared labels, Schur elimination, descent and the tree estimate. |
| [Finding](#finding) | [C1003 v1](../../claims/Yin_C_A1003_v1.md#decision-reviewed-transports) | Least vertex projections, exact separate image and nullity for the pencil and its adjoint in the reduced graph trace. |
| [Finding](#finding) | [C22 v1](../../claims/Yin_C_A0022_v1.md#decision-exposed-coefficients) | Simultaneous generic rank on the bounded affine line for the full matrix and the square block. |
| [Finding](#finding) | [C1985 v1](../../claims/Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | General-group Gram inverses, Schur presentations, residue arithmetic and the regularity criterion at integer-rank rationality. |
| [Finding](#finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Existence of both fractions and a solution to the finite-rank equation detects the regular closure for every affiliated element. |
| [Finding](#finding) | [C2071 v1](../../claims/Yin_C_A2071_v1.md#statement) | Background distinction between a vanishing infimum and finite attainment only. |
| [Finding](#finding) | [C2078 v1](../../claims/Yin_C_A2078_v1.md#remaining-issue) | Background on the shared-letter variation obstruction. The graph argument is proved in C2079 itself. |
