---
author: Yin
---

# Independent review of the comparison of block ranks by central scalars

## Finding

At 2026-12-16T12:28 UTC I independently reviewed for Yin the [initial candidate](../../claims/Yin_C_A0778_v1.md#decision-initial), Git blob `d88bec84e1c5cb89be51339acd1f907ba31d7d87`.
I checked the earlier project inputs at commit `695d1157b6fde220f97222a11c14bb88fc1c6513`.
I received the scope and candidate in a separate agent context and took no part in proof development or repair.
I formed my findings from the candidate and necessary mathematics before consulting the earlier reviews of the inputs.
I received no development discussion or author defense.

The argument establishes all three parts of the [statement](../../claims/Yin_C_A0778_v1.md#statement).
I found no unresolved mathematical dependency.
The trace language after (5) needs the support convention explained below.

### The two closures and the fraction rings

In [C399 v4 (8)](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures), cutting every coordinate by a central projection preserves the lifting of an output and cuts the kernel of the output map by the same projection.
This gives the difference of two cut nullities, including zero auxiliary coordinates.
The construction applies to either coefficient ring since it encodes a relative inverse by requiring the output to lie in the image of the adjoint and the residual in its kernel.
The complex trace lattice thus bounds the length of a strictly increasing chain of principal right ideals in either regular ring, giving the two decompositions by minimal ideals.
Conjugation by each group unitary fixes the polar part and modulus projections of a central element of \(R_k\), placing them in the von Neumann center.
Hence the element is central in \(U\).
In particular the block projections \(f\) of \(R_k\) partition the \(e_i\), and testing the \(f\) separates ideals from different parts.
On a common part each compression of \(S\) is unital and faithful by simplicity, and each scalar evaluation has image in a field.

The [minimal tensor argument](../../claims/Yin_C_A0104_v1.md#scalar-extension-at-the-first-coordinate) needs independence of only finitely many second factors.
After normalizing the first coefficient, every commutator with \(L\) shortens the tensor and so vanishes, forcing the remaining coefficients into \(F\).
This proves simplicity for (4) without a degree bound.
The polynomial dimension counts use left vector spaces for left multiples and right vector spaces for right multiples.
When \(t\) is empty the dimension inequality reduces to \(2>1\).
The leading term excludes a nonzero kernel pair with a zero entry.
Both fraction descriptions therefore work in the iterated Laurent series ring.

For the image of \(P\), a nonzero kernel projection \(p\) would give a finite join of translates of maximal trace, since every finite join belongs to \(R\).
Adjoining any further translate leaves the join unchanged by faithfulness.
It is then invariant, hence central, and equals \(e_i\).
A common left denominator of the entries of the finitely many \((fg_b)P^{-1}\) gives the nonzero diagonal \(B\) of the proof.
Its image annihilates every \(g_b p\), forcing its kernel to contain the join, contrary to (4).
Thus \(P\) maps to a unit by finite length.
Inverting the diagonal denominators now embeds the fraction matrix ring, since every finite list of entries has a common denominator.

In (5) the finite degree over \(F(t)\) gives finite module length.
Field extension preserves the inclusion of \(S\otimes_F F(t)\) into the fraction matrix ring.
Left multiplication by one invertible diagonal clears all the matrix denominators in a given finite tensor sum.
Each nonzero ideal of (5) therefore meets \(S\otimes_F K\) nontrivially, proving simplicity and faithfulness of the unital map.
Right multiplication clears a kernel column while keeping it nonzero.
For the trace assertion after (5), the diagonal primitive idempotents have equal **ranks**, measured by the traces of their left supports.
Their right ideals are isomorphic via the matrix units and sum directly to the block module.
Thus each normalized rank is \(1/b\) for matrix size \(b\), even if the idempotents are unbounded or fail to be selfadjoint.
Diagonal reduction gives precisely the asserted rank and injectivity test.

### Specialization and the scalar criteria

The maps \(A\to A'\to K_j\) preserve the embedded copy of \(F\).
If the square matrix \(Y\) is deficient at \(i\), (5) and right denominator clearing give a nonzero kernel column over \(S\otimes_F K_i\).
Its first factors span a finite \(F\)-space \(V\), and products with the finitely many first factors of \(Y\) supply the finite output space \(W\).
Both spaces embed after either field extension.
Injectivity at \(j\) forces a full column minor on \(V\) to survive in \(A'\), hence in \(A\) and \(K_i\), contradicting the kernel column.
If \(m=b\,r_j(X)>0\), expanding each entry as a matrix of size \(b\) gives division-ring rank \(bm\) for both \(X^{\oplus b}\) and \(I_m\).
Row and column reduction thus give multipliers with product \(I_m\) across \(X^{\oplus b}\).
Clearing left denominators on the left multiplier and right denominators on the right multiplier changes this identity by invertible outer factors.
The remaining scalar denominators need only be nonzero at \(j\).
Lifting the cleared multipliers gives a square product of full rank at \(j\), hence also at \(i\), so \(b\,r_i(X)\ge m\).
The zero case is immediate.

Testing central scalars gives the reverse implication because \(r_i(z)=0\) forces \(r_j(z)=0\).
Equality of the ideals would identify two rank coordinates on every group-ring matrix, contradicting the spanning argument from the cut formula applied to \(e_i\).
A proper inclusion precludes a strict minimum at the smaller ideal.
Under \(D_k=R_k\), [Schur realization](../../claims/Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) uses actual units and subtracts the same pivot size on all blocks.
For a maximal member of the list the sum of squares vanishes just there by positive definiteness.
The [strict-minimum criterion](../../claims/Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) then gives the equality test.
For incomparable ideals the indicated products have exactly one nonzero block by primality, giving the complements in (3).
Conversely a scalar vanishing at \(j\) alone among a comparable pair would force its complement to vanish at \(i\) and then at \(j\).
The empty sum and product give the single-block cases.

### Smaller fields and torsion-free groups

With scalar center-valued nullities the cut identity gives scalar center-valued trace for each projection over \(R_k\).
In particular each nonzero central block projection equals \(1\).
Integral clearing preserves the rational kernels.
For rational coefficients, conjugation in the group basis fixes the relative inverse at every step and fixes the unique polar partial isometry of the chosen multiplier.
Its Fourier coefficients are therefore real, so finite truncation and rational approximation suffice in \(L^2\).
For \(\overline{\mathbb Q}\), density in \(\mathbb C\) suffices directly.
In [C412 (6)](../../claims/Yin_C_A0412_v1.md#block-ranks-and-polynomial-multipliers) the rank loss is bounded by the trace of the intersection of the initial projection with the new kernel.
On this intersection the approximation error acts isometrically, so the trace is at most the squared \(L^2\) error.
The gap \(1/d\) forces eventual equality.
After amplification to integral rank, the selected columns have full initial projection and the prescribed left support by faithfulness.
Their Gram matrix has invertible leading blocks by injectivity on each initial set of columns.
The [scalar pivots](../../claims/Yin_C_A0132_v1.md#argument) thus recover its inverse over \(D_k\) without a countability assumption.
Applying the construction to \(x^*\) gives the kernel projection of \(x\), hence its relative inverse, with zero handled separately.

For a finitely generated subgroup of \(\Delta\) the center has finite index \(h\).
The coset determinant kills commutators and sends a central element to its \(h\)-th power, so every derived element has trivial \(h^2\)-th power.
Torsion-freeness makes \(\Delta\) abelian.
A nonzero Laurent polynomial on the dual torus of a finitely generated subgroup has Haar-null zero set by successive one-variable slicing.
The coset inclusion preserves affiliated units.
Clearing a common polynomial denominator therefore makes every nonzero element of \(\mathbb C F_0\) a unit in \(U\), and the invariant fractions lie in \(Z(R_k)\).
Consequently every indicated prime under \(f\) survives localization with its original contraction.
Algebraicity makes the prime quotients of the localization fields, ruling out a strict chain.
If all integral tests are scalar, the rational block is unique and regularity has already been proved, so failure of equality forces the stated transcendence.

### Sources and limits

I checked the relevant scope of [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations), [R354](Yin_R_A0354_v1.md#comparison-of-block-ranks), [R38](Yin_R_A0038_v1.md#whole-argument-finding), [R166](Yin_R_A0166_v1.md#maximal-rank-fibers) and [R141](Yin_R_A0141_v1.md#whole-finding).
I used the [JZ19 source inspection](../literature/JZ19/Yin_U001.md#regular-closure-definitions) for matrix regularity and actual relative inverses and the usual finite von Neumann algebra foundations without a fresh audit of the original proofs.
The [conjugate-span argument in LS12, Theorem 2.7](../literature/KLS17/Yin_U001.md#recovering-the-specified-blocks-without-the-density-detour) is related to the finite join above.
Neither that theorem about the extended closure nor the [direct-power hypothesis of C489](../../claims/Yin_C_A0489_v1.md#statement) is needed here.
I found the source coverage adequate at this scope.

For the [A0003 contract](../../tasks/Yin_T_A0003_v3.md#contract), [C131 v1](../../claims/Yin_C_A0131_v1.md#statement) and its [independent check in R172 v2](Yin_R_A0172_v2.md#whole-finding) identify the existential equation with membership in \(R\) for each affiliated input.
Thus equality with \(D\) answers deletion on a given finitely generated group.
The present result leaves the unrestricted torsion-free question open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0778_v1.md#statement) | All three parts, the order directions, hypotheses on the fields and torsion-free alternative. |
| [Finding](#finding) | [Two closures](../../claims/Yin_C_A0778_v1.md#the-two-regular-closures) | Finite length, centrality in the actual affiliated algebra, block compression and primality. |
| [Finding](#finding) | [Denominators](../../claims/Yin_C_A0778_v1.md#central-variables-and-common-denominators) | Both fraction descriptions, finite translates, (4) and (5), rank normalization by supports and kernel columns. |
| [Finding](#finding) | [Specialization](../../claims/Yin_C_A0778_v1.md#specialization-and-comparison) | Finite subspaces and minors, rectangular amplification, lifting, converse, distinctness and strict inclusion. |
| [Finding](#finding) | [Scalar tests](../../claims/Yin_C_A0778_v1.md#isolating-the-blocks-by-scalars) | Group-ring tests, strict minima, complements and both equivalences. |
| [Finding](#finding) | [Smaller fields](../../claims/Yin_C_A0778_v1.md#smaller-fields-and-finite-conjugacy-classes) | Central cuts, rational approximation, Gram inversion, invariant fractions, localization and the final alternative. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Subgroup inclusions, regular modules, (8) on central cuts, lattice and semisimplicity. |
| [Finding](#finding) | [Finite conjugacy classes](../../claims/Yin_C_A0399_v4.md#the-torsion-free-case-and-the-applications) | Determinant argument for the torsion-free finite-conjugacy subgroup. |
| [Finding](#finding) | [C412](../../claims/Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | Block normalization, spanning, (6), strict minima, projections and recovery of relative inverses. |
| [Finding](#finding) | [C12](../../claims/Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | Constant-coefficient rectangular Schur realization at actual affiliated units. |
| [Finding](#finding) | [C132](../../claims/Yin_C_A0132_v1.md#argument) | Scalar inversion of successive Gram pivots for affiliated entries. |
| [Finding](#finding) | [C104](../../claims/Yin_C_A0104_v1.md#scalar-extension-at-the-first-coordinate) | Minimal-length computation and its applicability to arbitrary field extensions. |
| [Finding](#finding) | [C489](../../claims/Yin_C_A0489_v1.md#statement) | Comparison only with the earlier conditional direct-power method. |
| [Finding](#finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#statement) | Scope of the unrestricted equation for the application to deletion. |
| [Finding](#finding) | [A0003](../../tasks/Yin_T_A0003_v3.md#contract) | Identification of the conditional application and its limits. |
