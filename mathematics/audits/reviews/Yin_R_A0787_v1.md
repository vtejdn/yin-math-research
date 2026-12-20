---
author: Yin
---

# Uniform rank tests and a fractional extreme rank on a free pair

## Finding

At 2026-12-20T01:35 UTC an isolated agent for Yin independently checked the entire statement and argument of [C833 v1 as registered at 2026-12-20T01:28 UTC](../../claims/Yin_C_A0833_v1.md#decision-initial).
The reviewer took no part in proof development and received the fixed claim, its mathematical inputs, applicable rules and review scope without development discussion, defenses or prior findings on this claim.
After forming the initial findings the reviewer compared the localization step with [R767](Yin_R_A0767_v1.md#finding) on C814 and checked the local Hall reference.

The argument establishes the uniform convergence assertion and all four properties of a single embedding for each allowed choice of the parameters.
Here \(k,q,N\) are integers, \(q\ge2\), and joint moments of unitaries include words in their adjoints.
This convention matters because commuting independent Haar unitaries have the same positive-word moments as a free pair while their commutator equals the identity.
The regular and constructed fractional ranks on \(\mathbb C F_2\) agree on the specified bounded tests.
This result leaves the [A0009 completion criteria](../../tasks/Yin_T_A0009_v1.md#completion-criteria) open, including the scope of admissible spectral frameworks and the regular group trace question.

### Free ranks and uniformity

I verified the cited external statements and their applicability in the indicated editions, including the Hall reference below.
I accept those inputs at this scope without a new audit of the complete source proofs.
For the positive free bases, left translation \(U_i\) and terminal deletion \(V_j\) satisfy \([U_i,V_j]=-\delta_{ij}P_e\).
Negating deletion gives the required dual, as in [MSY23, pp. 47–48](../literature/MSY23/Yin_U005.md#proposition-63-the-haar-example-and-its-sign).
Thus Proposition 6.2 and [Theorem 3.1](../literature/MSY23/Yin_U002.md#theorem-31-all-four-implications-reconstructed) give injectivity for full linear matrices.
Finite trace turns this into affiliated invertibility, so [Theorem 5.6](../literature/MSY23/Yin_U004.md#theorem-56-exact-equivalences) and Corollary 6.4 apply at every auxiliary group size.
Zero padding preserves rank, and a polynomial factorization through \(r\) columns bounds substituted rank by \(r\).
The block systems for sums and products have triangular pivots.
Given an invertible old pivot, the enlarged pivot for an inversion is invertible exactly when the expression to be inverted is.
Subtracting the common pivot size from both border ranks therefore preserves the comparison even for repeated or scalar substitutions.

In [GGOW20, Theorems 1.4 and 1.17](../literature/GGOW20/Yin_U001.md#exact-interface-and-definitions), the homogeneous pencil includes the coefficient \(A_0\).
The nonsingular substitution persists under a small perturbation of its zeroth variable to a unit, so right division gives the affine test.
A shrunk space forces a deficit already on its columns.
In any limiting pair of unitary bases, the row supports of any \(m\) columns together have size at least \(m\) by (2).
[Hal35, Theorem 1, p. 27](../../literature/pdf/Hal35.pdf#page=2) applies to these indexed supports, even if some coincide.
The matched entry product stays bounded away from zero before diagonal scaling and is preserved in modulus by the two determinant constraints.
This excludes zero from the orbit closure.
Differentiation at a norm minimizer forces both Gram sums to be scalar with equal positive trace.
Conversely the trace and range of \(\sum A_j\pi_L A_j^*\le I\) prove (2) for every balanced limit.

At both passages to a limit, continuous approximation of \(\mathbf 1_{(0,\infty)}(A^*A)\) from below gives \(\operatorname{rk}(A)\le\liminf_n\operatorname{rk}(A_n)\).
The first passage keeps any deficit at the fixed tuple.
The second uses compact balanced coefficients and unitarity to give convergence of all evaluated moments on a bounded norm interval, contradicting fullness at the free tuple.
For a rectangular pencil the full submatrix of size equal to the free rank supplies the lower estimate, with zero immediate.
The finitely many possible words and input columns bound the size of the affine systems independently of coefficient magnitude.
A discrete rank subgroup contains one and hence every regular rank, so uniform convergence gives simultaneous equality.

### Quantifiers, spectral measures and alternation

Fourier conjugation averages the diagonal moments, and distinct outside letters kill every off-diagonal expectation.
The nonzero total exponent of \(t\) kills every entry expectation of a nonzero power of \(V\).
Entrywise centering in disjoint free factors thus gives scalar freeness in both sizes.
At scalar assignments independent phases can make each successive two-coordinate pivot real and realize the two opposite eigenphases of a planar rotation.
This allows the full elimination and final diagonal, while identity letters give the identity.
All denominators stay invertible under the required unitary substitutions since \(0<a<1\) and \(1/3<1\).

In a cyclically reduced mixed word of length at most \(N\), opposite signs leave a nonzero power of \(V\), and equal signs shift the frequencies of \(f(V)^{\pm N}\) by strictly less than \(N\).
Repeating the word preserves these separations, proving the Haar assertion together with the pure powers.
The normalized trace in size four divides the auxiliary division-ring rank by four.
Thus one threshold \(N\ge k\) works for the entire coefficient family in size four.
In size \(4q\) the repeated-letter specialization has rank equal to the average of the ranks at the \(q\) phase twists.
Each twist preserves complexity and regular rank.
Specialization bounds the original rank from below by this average, and substitution from the marked free pair bounds it from above by the regular rank.
This order of comparison keeps the threshold independent of \(q\).

For diffuseness the scalar substitutions exhaust the required fixed-eigenvalue condition up to simultaneous conjugation because \(r\) permutes the circle.
A nonzero first exponent gives a zero or pole at \(-a\), and a nonzero second exponent alone gives a nonconstant monomial.
For zero exponents the identity pair excludes all \(z\ne1\).
At \(z=1\) the two projective transformations move a point of modulus one under every nonempty reduced product by strict alternation of the two regions.
An identity on the real slice in exponential coordinates would extend holomorphically to the connected product \(SL_2(\mathbb C)^2\), contradicting that action.
This gives a pair in \(SU(2)\) with nonidentity word value, whose determinant and unitarity rule out eigenvalue one.
Duplication and the first phase adjustment preserve that value.
Full rank of each \(w-z\) passes from these substitutions to size four and then through the rotated direct sum to size \(4q\).

With \(s<q\), a surviving separator allows at most one run of length at least \(q\), since each such run consumes \(q-1\) or more scalar junctions.
Its scalar term leaves an alternating product of centered elements, possibly a single centered factor, which also handles \(q=2\).
With no separator the exponent is \(\pm s\).
Cyclic endpoint reduction and separate normality give the odd lengths and bounded von Neumann algebra factors.
At \(s=q\), the mean of \(f(V_q)^N V_q^{-N}\) is \(a^N\), and all terms except the all-mean term still vanish.
Averaging the rotated laws kills moments of orders \(1,\ldots,q-1\) and preserves the \(q\)-th moment because each rotation has order dividing \(q\).
The constant term of \(r^q\) is \((-1/3)^q\), so the two moments in (1) are \(c_q>0\) and \(a^{Nq}c_q\).
The \(q\) atoms each have mass \(1/(4q)\), and the continuous part gives no extra kernel.

### Transport, closure and extremality

In Haar absorption, contractions can only join like signs.
The opposite-sign factors stay centered under conjugation by \(W\).
Each sector has source and target mass \(1/q\) and null boundary, so reflected quantiles agree almost everywhere even on sectors fixed by reflection.
The sector width gives the norm estimate, and inversion carries \(h_*\) to \(W^{-1}h_*^{-1}W\), yielding the claimed action on \(U\).
The tracial polynomial isometry intertwines the generated algebras.
Affiliated inverses agree in the larger ambient algebras by polar decomposition and spectral calculus.
Infinite support and the faithful inner products on reduced tensors justify the free-product embedding and its invertible change of generator.
The same Schur border adds its pivot size to both dimension and rank, preserving the nullities zero and \(1/4\).

Over the auxiliary division ring only the unrotated distinguished entry contributes to \(L\).
The cyclic scalar specialization makes \(M\) injective, so the \(d\) translates of this line span directly.
The inverse of \(M^*M\) exists in the affiliated algebra and hence has entries in the rational closure.
The coordinate maps give algebraic matrix units, with no orthogonality of the translated lines required.
A nonzero corner element acts invertibly on \(L\) and its extension by the identity on the complementary kernel of \(e_{00}\) has inverse in the rational closure.
This proves the matrix-ring description.

I rechecked the [C814 block presentations](../../claims/Yin_C_A0814_v1.md#realizing-full-matrices-by-units).
A square fraction invertible in the affiliated algebra has a full original border, so the localization image is already rationally closed.
The Schur difference fixes the rank of every localized matrix.
In a proper convex decomposition each component attains the size bound on every inverted matrix.
Under [Li21, arXiv v2, Theorem 2.4](../../literature/pdf/Li21--arxiv-v2.pdf#page=4) these equalities give both identity ranks required by [Theorem 8.4](../../literature/pdf/Li21--arxiv-v2.pdf#page=28).
Faithfulness of the trace identifies the kernel of the localization map to the affiliated algebra with the rank-zero ideal.
Both component extensions vanish on it by positivity and uniqueness of their weighted sum.
Subadditivity permits descent through this ideal.
Mutual factorizations give orthogonal additivity, so each primitive diagonal idempotent has rank \(1/d\).
Division-ring elimination then forces the same normalized rank on every rectangular matrix, proving extremality among all normalized Sylvester ranks.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0833_v1.md#statement) | Uniformity for joint \(*\)-moments and arbitrary coefficients, simultaneous embedding properties, exact alternation, fixed nullity and extremality. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0833_v1.md#argument) | Whole proof including free substitutions, balancing, both realizations, scalar witnesses, transport, closure and rank descent. |
| [Finding](#finding) | [MSY23 dual](../literature/MSY23/Yin_U005.md#proposition-63-the-haar-example-and-its-sign) | Corrected sign, maximal Delta and free group division closure. |
| [Finding](#finding) | [MSY23 linear matrices](../literature/MSY23/Yin_U002.md#theorem-31-all-four-implications-reconstructed) | Full linear matrices at each positive free basis. |
| [Finding](#finding) | [MSY23 ranks](../literature/MSY23/Yin_U004.md#theorem-56-exact-equivalences) | Affiliated invertibility, polynomial inner rank and free-field rank. |
| [Finding](#finding) | [GGOW20](../literature/GGOW20/Yin_U001.md#exact-interface-and-definitions) | Complex homogeneous pencils, shrunk subspaces and finite substitutions. |
| [Finding](#finding) | [Hal35](../../literature/pdf/Hal35.pdf#page=2) | Theorem 1 for the limiting support pattern. |
| [Finding](#finding) | [C814](../../claims/Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) | Only the full-matrix localization, rank extension and Schur presentations, including Li21 Theorems 2.4 and 8.4. |
