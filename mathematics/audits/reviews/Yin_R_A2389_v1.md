---
author: Yin
---

# Rank costs for matrix atoms and approximation by factors

## Finding

At 2026-12-29T19:09 UTC a separate agent for Yin independently reviewed the entire [statement](../../claims/Yin_C_A2419_v1.md#statement) and [argument](../../claims/Yin_C_A2419_v1.md#argument) of C2419 v1, Git blob 94822c344af49b837919a12fd8b2c05bce5f68c1.
The reviewer had no role in development and received the fixed proposal, mathematical inputs, rules and [Task contract](../../tasks/Yin_T_A0009_v6.md#contract) for scope, without prior verdicts on C2419, development discussion or author defenses.
After forming initial findings, the reviewer checked [R793](Yin_R_A0793_v1.md#finding), [R804](Yin_R_A0804_v1.md#finding) and [R949](Yin_R_A0949_v1.md#finding) for the unchanged inputs from C839, C849 and C991 respectively.
The Task and these three Claim versions agree with commit 6411814e2f82751ff50d06e71d236f55d9de9aac.

**The argument proves (1)–(3) and all three parts of the statement.**
Removing the specified weights costs the largest scaled loss, even with arbitrary allocation of that cost among the coordinates.
The factor conclusion gives infima and a closed set of limiting budgets, leaving boundary attainment open.
This finding covers the analytic and tracial comparison for these marked laws only and leaves completion of A0009 v6 outside its scope.

### Detection and simultaneous removal

Word pairings identify the cyclic tracial representations and hence the generated algebras and matrix ranks.
A central cut of a minimal projection is either zero or the whole projection, so its central support is an atom.
Finiteness forces the corresponding type I factor to be a matrix algebra.
Equivalent marked summands would agree under a fixed isomorphism on the generators and hence throughout the generated algebra, contradicting their distinct central projections.
Since the positive weights sum to at most one, only finitely many scaled weights exceed any positive threshold, giving attainment of a positive supremum.

Under vectorization the \(i\)-th tensor action is \(T\mapsto X_iT\pi_i^*\).
A nonzero fixed intertwiner has \(T^*T\) scalar by irreducibility and has reducing range by unitarity.
Compression onto that range has weakly closed kernel and full matrix image, identifying the marked central summand.
There the scalar commutant gives a rank-one kernel in the defining tensor representation.
With the matrix diagonal sum its trace is \(w_\pi/n_\pi\), so subtracting the range rank from the input width and dividing by \(n_\pi\) gives (1).
Each difference block has rank \(n_\pi c_i\), giving (2) by subadditivity.

For \(0<s<t\), the fiber dimension is positive and at most \(1/s\).
The active sets change only at countably many thresholds accumulating at most at zero.
Integrating ordinary matrix traces assigns the block for \(\pi\) mass \(n_\pi^2\ell_\pi\), with its normalized law.
The commutant has no entries between inequivalent irreducibles, so the first matrix factors act independently by the bicommutant theorem.
Acting on the indicated vector gives all matrix columns in each block, proving cyclicity.

At \(z=0\) the contraction can preserve the norm of an eigenvector at a circle eigenvalue only if the removed component vanishes.
The resulting eigenspace persists for every \(z\), and a maximal minor nonzero at zero bounds the exceptional phases by a finite set.
For each fixed \(\theta\) take the finite union over the eigenvalues of \(\theta_i\) in each fiber.
Outside it a copy would lie in \(\ker P\), where the inverse phase multiplier acts identically.
The copy would therefore reduce the original tuple, contradicting cyclicity.
Integrating the kernel projection for this one \(\theta\) gives zero contribution from the changed part.
This argument works separately for every \(\theta\).
The rank-one changes integrate to the prescribed lengths even on arbitrarily short phase arcs, and \(t=0\) permits the unchanged coupling.

### Factor and budget estimates

C839 applies over the scalar edge to \(B\) and \(\mathbb C^2\) with weights \(\eta,1-\eta\).
An atom of a maximal abelian subalgebra would have its entire corner commuting with that subalgebra, forcing a scalar corner by maximality and contradicting diffuseness.
Normality and arbitrarily small nonzero subprojections give exact dyadic cuts, hence a uniform variable on \([0,1]\) by binary expansion and a Haar unitary by exponentiation.
On the reduced words with \(k\ge1\) centered projection letters the outside \(L^2(M)\) factors absorb the conjugating powers.
For bounded outside vectors the first coefficient is a trace against \(u^j\) and tends to zero by orthogonality.
The remaining coefficients are bounded, so density and unitarity give weak convergence to zero on the full complement.
Thus any central element lies in \(M\) by trace projection.
For its centered part \(x\), the two products with \(p-\eta\) are equal and orthogonal, each of norm \(\sqrt{\eta(1-\eta)}\|x\|_2\), forcing \(x=0\).
The factor is infinite dimensional since it contains \(M\).

The second copy of \(B\) makes the two diagonal contributions to each original moment proportional to \(1,\eta\).
Choosing \(\lambda\) outside the countable set of atoms of the spectral measure of \(Y_1\) isolates the added corner in (5).
The upper compression of \(Z_2\) has invertible left modulus \(1-p+cp\), recovering \(p\) and \(Y_2\).
The off-diagonal entry \(-sp\) then links the entire added corner to \(p\), giving the full factor corner even for \(d=2\).
The rotation is unitary on the two copies of \(p\) and fixes the complement.
Before normalization the three changes cost at most \(c_i,\eta,2\eta\).

Given (3), take \(\sum_i c_i=a(X)\) with \(c_i\le\delta_i\).
For every \(\epsilon>0\) the fixed budgets \(\min(1,\delta_i+\epsilon)\) work for every sufficiently small \(\eta\).
Thus one may still let \(\eta\) and the phase arc width tend to zero within those budgets.
The added weight vanishes and telescoping controls each moment by trace norm errors, including inverse letters.
Together with (2) this gives the closure even with the moment requirement, and equal allocation gives the maximum-error infimum.

### Topologies, extremality and sources

For diffuse \(X\) the total error tends to zero with \(Y=X\).
Each monomial occurrence contributes at most its length times that total to the rank difference, since multiplication cannot increase rank and inversion preserves the error rank for unitaries.
One sequence therefore suffices for every fixed finite matrix, with arbitrary complex coefficients.
Conversely (1) gives continuous tests vanishing on \(\mathrm{II}_1\) laws in both topologies, including on the quotient by equality of ranks.

Taking real and imaginary parts embeds unitary laws affinely into the contraction laws of C849 and preserves the generated algebra, so factoriality gives trace extremality.
C991 applies to the complex unital star image of \(\mathbb C F_d\) generating the factor.
In a proper convex decomposition of the pullback, both ranks vanish on every matrix in the evaluation kernel by nonnegativity.
Subadditivity then makes each rank independent of the chosen lift, and the Sylvester axioms descend by lifting the matrices.
Extremality on the image therefore gives extremality on the original group algebra.

The reviewer checked the cited statements and their applicability in the undated Anantharaman–Popa draft.
Its [Lemma 5.3.6 and Corollary 5.3.8](../../literature/pdf/AP18.pdf#page=80) also give the classical free product result used here with a diffuse first algebra and nontrivial second algebra, proved directly in C2419.
The [Ioana–Spaas–Vigdorovich comparison](../../literature/pdf/ISV25--arxiv-v2.pdf#page=3) concerns tracial \(L^2\) costs and supplies no rank estimate.
The reviewer found no unresolved source dependency at these uses and did not re-audit the external proofs in full.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2419_v1.md#statement) | All hypotheses, scaled weights, exact partial removal, norm control, budget closure, infima, both law topologies and both extremality assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2419_v1.md#argument) | Entire argument including (1)–(5), fiber integration, exceptional phases, free product, corner generation, estimates, limit quantifiers and pullback. |
| [Finding](#finding) | [A0009 v6](../../tasks/Yin_T_A0009_v6.md#contract) | Scope of the tracial comparison between marked laws and matrix ranks only. |
| [Finding](#finding) | [C839](../../claims/Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Tracial free product over scalars and orthogonal reduced tensors. |
| [Finding](#finding) | [C849](../../claims/Yin_C_A0849_v1.md#decision-reviewed-factorial-resolution) | Real and imaginary marking, factorial trace extremality and finite matrix diagonal normalization. |
| [Finding](#finding) | [C991](../../claims/Yin_C_A0991_v1.md#decision-reviewed-tracial-interval) | Extremality among all normalized Sylvester ranks on the generating image. |
| [Finding](#finding) | [AP18](../../literature/pdf/AP18.pdf#page=45) | Theorem 2.1.3, Proposition 2.4.13, Corollary 2.4.14, Proposition 2.4.15 and Theorem 9.1.2 with Remark 9.1.3 on PDF pages 36, 45–46 and 146. |
| [Finding](#finding) | [AP18 free products](../../literature/pdf/AP18.pdf#page=80) | Lemma 5.3.6 and Corollary 5.3.8 on PDF pages 80–81 for attribution of the locally proved factoriality step. |
| [Finding](#finding) | [ISV25](../../literature/pdf/ISV25--arxiv-v2.pdf#page=3) | Definition 1.1 and Corollary D in arXiv v2 for the Wasserstein comparison only. |
