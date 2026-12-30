---
author: Yin
---

# Finite restrictions of lattice minimizers and the comparison of logarithms

## Finding

At 2026-12-30T07:53 UTC an isolated agent who had no part in developing the argument independently checked the full [statement](../../claims/Yin_C_A2521_v1.md#statement) and [argument](../../claims/Yin_C_A2521_v1.md#argument) of C2521 v1 in the working tree.
The reviewer received the candidate and the review instructions, then inspected its mathematical inputs without prior findings on the candidate, development discussions or author responses.
The proof establishes all three parts, including the coupled rank inequality.
The identification with the height minimizer is almost everywhere in the parameter, and the common exceptional set in part 3 is for fixed \(A,B,R\).

### Finite restrictions

Bounded objective in each dimension bounds the nonzero integral exterior vector, giving attainment even though the rational trials form an infinite set.
The intersection lattice is primitive in both lattices.
After quotienting by it, the combined basis spans a sublattice of the sum lattice, so its covolume bounds the covolume of the sum from above.
The volume inequality in the quotient gives submodularity with the sign in [C730 (5)](../../claims/Yin_C_A0730_v1.md#changing-the-inner-product).
This gives a unique largest minimizer and nesting by the strict penalty on the dimension outside the earlier minimizer.
Block sign changes preserve this largest space, so it splits and the objectives add.
The squared norm of any nonzero integral exterior vector is at least one, giving the stated vanishing threshold.

For an integral contraction \(T\), the map \(V/(V\cap T^{-1}U)\to TV/U\) preserves dimension and sends the source quotient lattice into the target quotient lattice with finite index.
The latter covolume is therefore at most the source covolume, including when both quotients have dimension zero.
The penalty terms agree on the quotients.
Taking \(U\) to be the intersection with the largest target minimizer shows that adjoining \(TV\) to it cannot raise its objective.
For restriction the identity \(T R_F T^*=R_E\) gives precisely this contraction in the inverse metrics.
The identity map gives monotonicity in \(R\).

For fixed \(t\) the projections with identity off each set decrease under inclusion of sets and converge strongly to the intersection projection.
Right translations carry the finite problems to one another.
Splitting over right cosets proves compatibility with inclusion, while retaining just the restrictions inside right subgroup cosets gives (3).
At \(g\in F\) with \(Eg\subseteq F\), the squared error on a basis vector is the diagonal entry of the difference of the nested projections.
The bound at the identity tends to zero as \(E\) exhausts \(A\).
For fixed \(E\) each failed site contributes at most \(n\), and their fraction tends to zero by the left Følner condition.
This proves (4) and convergence of the normalized dimensions.
The finite minimum is Lipschitz and zero at \(L\), including equality in the spectral bound.
Its integrated slope is at least \(\log\det R_F\), which is at least \(|F|\ell R\) by scalar concavity on the compressed eigenvectors.
The normalized slopes lie in \([0,n]\), giving (5).

### Identification with the height minimizer

A sufficiently large modulus separates the finitely many nonidentity labels in each free abelian test subgroup.
The regular permutations thus satisfy [C695 (4)](../../claims/Yin_C_A0695_v1.md#permutation-matrices-with-group-entries) exactly with trivial labels.
Its ordinary sign argument applies because the product of nonzero Gram eigenvalues of an integer matrix is the absolute value of a nonzero integer coefficient, with empty product one.
This supplies the determinant hypothesis of [C1286](../../claims/Yin_C_A1286_v1.md#statement).
Its centralizer and orbit conditions hold for every subgroup of the torsion-free abelian ambient group.
At the trivial subgroup the primitive exterior vector of a lattice basis has norm equal to the Euclidean covolume, so twice the height plus the compressed logarithm gives exactly (1).

In (9) every interior column has trivial residual label.
The boundary fraction vanishes for each fixed translation by the choice of boxes, also allowing the singleton in the trivial group.
The twist preserves square norm with the summed trace divided by \(m_k\), and compression is contractive in that normalization by the column bound.
Thus finite Fourier approximation works for each fixed bounded input.
It also bounds the discarded part of \(Z1_{F_k}\) by the same approximation error and the boundary contribution.

All three [comparisons in C2519](../../claims/Yin_C_A2519_v1.md#transferring-the-minimizing-projections) apply.
Subgroup transfer puts \(D_k\) and \(R^{-1}\) over the same group.
Their difference tends to zero in square norm by expectation convergence and the common inverse bounds.
The trace norm estimate follows by Cauchy–Schwarz, so the infima converge pointwise and the projections converge in rank at common differentiability points.
For the amplified pair the normalized trace still has mass \(n\).
Inversion costs at most \(a^{-2}\) in the difference estimate for (9) on \(R\).
Twisting and diagonal conjugation transport the projection and preserve the normalized infimum, so both amplified infima have the same pointwise limit.
The rank comparison now gives \(o(m_k)\) rank error, hence vanishing normalized square norm error for projections.
Only countably many concave functions require differentiability.
Applying (9) to the fixed limiting projection at such a parameter is legitimate because replacing its expectation by the varying minimizer costs vanishing square norm.
Combining the discarded columns with (4) forces the translation invariant square norm of the difference in (8) to vanish.

### Logarithms, ranks and cosets

Complementation preserves the height in C1286 (1) by the signed conjugate complementary exterior coordinates.
The Schur identity and integration of the slopes give
\[
  \ell D+\int_0^L\mathrm t\Pi_t^A(R)\,dt
      =\ell D-j_D(0)=-j_R(0).
\]
The same calculation on \(H\) gives \(-j_{E_H R}(0)\).
For a trial over \(H\), expectation preserves its corner and sends \(X\) to \(Y\) there.
The trace of \(Y^{-1/2}XY^{-1/2}\) equals the corner dimension, so the trace logarithm is nonpositive.
Pointwise determinants give \(\ell_V(R)\le\ell_V(E_H R)\), hence \(j_R(0)\le j_{E_H R}(0)\) as needed.
For the two block projections \(P\le Q\) from (3), the correction subtracted from the first dimension to obtain rank is \(d(P\wedge\ker T)\le d(Q\wedge\ker T)\).
This works in the common tracial algebra even if \(T\) mixes all blocks.

For a finite union of left \(B\)-cosets, right \(B\)-translations preserve the compression.
Using the same finite set of \(B\)-coordinates on every copy gives a cofinal collection of finite restrictions inside the union.
Thus (8) on \(B\) identifies the intersection there, and the nested projection estimate gives (7) at the representative.
If \(E\) omits the identity the upper projection acts as identity at that site, still giving the bound.
Countability of the finite representative lists gives the asserted simultaneous choice of parameters.

### Sources and limits

The direct mathematical inputs cover the uses above.
[C727](../../claims/Yin_C_A0727_v1.md#statement), [C751](../../claims/Yin_C_A0751_v1.md#amenable-subgroups-and-a-free-letter) and the [LT14 overview](../literature/LT14/readme.md) give background only.
The review checked those distinctions and the cited interfaces without repeating the literature search, independently reproving the upstream results or assessing Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2521 statement](../../claims/Yin_C_A2521_v1.md#statement) | All three parts, including the group hypotheses, parameter ranges, coupled ranks and simultaneous coset estimates. |
| [Finding](#finding) | [C2521 argument](../../claims/Yin_C_A2521_v1.md#argument) | Full proof of (1)–(9), including the use of the direct dependencies. |
| [Finding](#finding) | [C2519 comparisons](../../claims/Yin_C_A2519_v1.md#transferring-the-minimizing-projections) | Subgroup transfer, finite twists, diagonal labels and both applications of normalized rank stability. |
| [Finding](#finding) | [C1286 statement](../../claims/Yin_C_A1286_v1.md#statement) | Height formula, minimizer domain, subgroup hypotheses, parameter dependence and integration. |
| [Finding](#finding) | [C695 finite tests](../../claims/Yin_C_A0695_v1.md#permutation-matrices-with-group-entries) | Ordinary sign implication with trivial coefficient group. |
| [Finding](#finding) | [C730 submodularity](../../claims/Yin_C_A0730_v1.md#changing-the-inner-product) | Comparison of (5) with the direct rational lattice calculation. |
