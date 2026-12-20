---
author: Yin
---

# Spectral inversion and two couplings of factorial laws

## Finding

At 2026-12-20T03:09 UTC an isolated agent acting for Yin independently reviewed the entire [statement](../../claims/Yin_C_A0849_v1.md#statement) and [argument](../../claims/Yin_C_A0849_v1.md#argument) of C849 v1 as registered in the [initial decision](../../claims/Yin_C_A0849_v1.md#decision-initial) at 2026-12-20T03:05 UTC.
The reviewer had no part in proof development and received the fixed claim, the necessary inputs and the [classical test](../../tasks/Yin_T_A0009_v1.md#flexible-milestones) for scope, without proposer discussion, defenses or prior findings on C849.
After checking the arguments and forming initial findings, the reviewer consulted [R798](Yin_R_A0798_v1.md#finding), [R802](Yin_R_A0802_v1.md#finding) and [R803](Yin_R_A0803_v1.md#finding) at the uses of C844, C847 and C848 respectively, then checked the additional attribution to ISV25.

The argument proves the stated conclusions.
This finding covers C849, with no conclusion on completion of A0009.

### Central measure and inversion

The closed moment conditions give a compact metrizable convex set even when imposed for every polynomial.
The bounds in C844 make left multiplication by each self-adjoint letter contractive on the polynomial quotient, and the commuting right action makes the trace vector separating.
Equality of the pairings gives a unitary on the cyclic spaces preserving each generator.
For the original germ, the cyclic starts in [C832](../../claims/Yin_C_A0832_v1.md#finite-coefficients-at-the-zero-pencil) cancel the length denominator and leave the coefficient \((-1)^{l+1}/2\) times the word trace.
Identity insertions and real and imaginary parts therefore allow the stated change of marking with a common positive bound.

Projection of the dense linear span of the words onto \(L^2(Z)\) gives dense span of the \(z_w\).
Projection onto \(L^2(W^*(z_w:w))\) consequently fixes every bounded central element.
The center expectation kills commutators by trace pairing against the center.
Each character thus gives positive tracial moments satisfying the same contraction bounds.
The generating coordinates distinguish the characters, and faithfulness on the abelian \(C^*\)-algebra gives positive measure to every nonempty open subset of its spectrum.
This verifies the support assertion and the joint law, including the three inversions of C847 on each finite commuting list.

In C848 the one-coordinate multiplier is \(\exp(-s_i(L_i-R_i)^2/4)\) for the left and right actions.
Strict positivity of all weights and scales gives exactly the common commutant as the bounded fixed elements, hence the center in the generated algebra.
The weighted column is isometric by scalar Gaussian integration, so every iterated word has norm at most one.
The \(L^2\) error of the product is at most the sum of the individual \(L^2\) errors.
At fixed iteration depth the stated tail bound and uniform polynomial approximation on the truncated product of intervals give a single approximation for all laws.
This works for the adjoint product computing the squared norm as well.
Thus the finite traced products integrate at the barycenter and their limits are affine and Borel.
The word coordinates separate points, include the constant and are closed under conjugation by reversal.
Stone–Weierstrass and metrizability therefore give both determination of measures and Borel dependence in the weak topology.

In (5) both limiting integrals equal \(\|z_w\|_2^2\).
Bounded convergence and nonnegativity give a conull zero set for each word, and the intersection of these countably many zero sets is exactly the factorial locus by central generation.
This criterion is intrinsic to the center for every choice of positive parameters.
The same product bound gives uniqueness for every representing probability concentrated there.
Affineness then forces extremality of point resolutions, while cutting a nonconstant real coordinate separates the two conditional barycenters.
The displayed matrices generate \(M_2\) for each finite index, yet the limiting second matrix is zero and the first has two equally weighted eigenvalues.
Every neighborhood of the limit receives positive mass from the series, verifying the distinction between concentration and support.

### Transport

For input width \(k\), continuous tests of \(|L|\) reduce to uniform approximation of \(t\mapsto f(\sqrt t)\) on a common compact interval for \(L^*L\).
This gives a Borel kernel of mass \(k\), so its atom at zero and the remaining mass give nullity and rank even for rectangular or zero matrices.
The regularized logarithm \(\tfrac12\log(t^2+\epsilon^2)\) is continuous for each \(\epsilon>0\).
For \(P\), the positive part is bounded and the negative part truncated on \(t>0\) with zero value at zero increases to the required Borel function, allowing infinite integral.

Each relation holds at every support point by continuity of its squared norm and faithfulness there.
This argument permits arbitrary families without intersecting uncountably many conull sets.
Commuting factorial images are scalar, and their joint moments determine the measure.
A common rescaling makes polynomial substitution continuous on laws.
The composed probability kernel has the pushed barycenter and full factorial mass.
An inverse on the input holds throughout its support and preserves each generated algebra there.
Keeping only the diagonal matrix instead splits the matrix law into the two scalar laws.

### Tensor test

The Hilbert–Schmidt inner product for the tensors \(a\otimes c^{\rm op}\) and \(a'\otimes(c')^{\rm op}\) is \(\eta(a^*a')\xi(c'c^*)\), and bounded vectors give dense rank-one span.
The opposite action changes \(c\) to \(cx\), giving right composition by left multiplication.
The sum of squares therefore has precisely the intertwiner kernel.
Faithfulness detects a nonzero projection even for infinite factors.

For a nonzero Hilbert–Schmidt intertwiner \(U\), the compact positive operator \(U^*U\) commutes with the second tuple and has a positive eigenvalue.
The eigenspace and its image under the normalized restriction of \(U\) reduce the marked actions by self-adjointness.
Restriction to either subspace has weakly closed kernel and is unital, hence faithful for a factor.
The finite matrix images coincide after unitary identification of the tuples, and their unique normalized traces give equal laws.
Conversely the right multiplications have dimension \(n^2\) inside dimension \(n^4\).
The normalized trace of the regular left representation agrees with the tensor trace, giving \(n^{-2}\), including one for scalars.

Since \(0\le q\le 4d\), polynomial approximation at fixed heat time and bounded convergence give Borel measurability and justify integrating the product of the two laws.
On each Borel size class the product measure of the diagonal is the integral of the singleton masses, hence the sum of their squares.
The shared draw counts the whole class with weight \(n^{-2}\), using first the iteration limit, then the approximation limit for the exponential, and finally the heat limit.
The simultaneous heat mass in C847 is bounded by one and tends on factors to the scalar indicator.
Its Gaussian bound at each fixed scale permits integration over the laws, giving the stated largest abelian trace in the limit.
The diagonal spectral projections and nonzero matrix entries produce all matrix units in the last example.
The diffuse coordinate distinguishes the laws by its first moment, so the two masses are \(n^{-2}\) and zero.

### Source scope

I accept the tracial projection description in [AP18, Theorem 9.1.2 and Remark 9.1.3](../../literature/pdf/AP18.pdf#page=146) for the unital subalgebras above.
I also checked [the ideal criterion](../../literature/pdf/AP18.pdf#page=46), [GNS conventions](../../literature/pdf/AP18.pdf#page=51) and [Appendix A.1](../../literature/pdf/AP18.pdf#page=317) for the general abelian Gelfand representation.
[BR26, Theorem 1.1](../../literature/pdf/BR26--arxiv-v2.pdf#page=1) and [(3.1)](../../literature/pdf/BR26--arxiv-v2.pdf#page=9) give the simplex and finite bidual comparison.
[ISV25, just before Theorem A](../../literature/pdf/ISV25--arxiv-v2.pdf#page=2) identifies extreme traces with factorial GNS representations, applicable to the universal unital \(C^*\)-algebra of self-adjoint contractions with the given marking.
[CS05, (1.1)–(1.2)](../../literature/pdf/CS05--arxiv-v1.pdf#page=3) and [Proposition 2.7 through Proposition 2.9](../../literature/pdf/CS05--arxiv-v1.pdf#page=12) confirm the single-algebra identification, the vanishing for type \(\mathrm{II}_1\) factors and the finite-dimensional product weights.
These comparisons identify established results, with the marked inversion and two-law argument checked directly above.
I found no unresolved source use and did not audit the external proofs in full.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0849_v1.md#statement) | All quantifiers, (1)–(4), extreme points, support, transport, fiber sizes and both couplings. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0849_v1.md#argument) | Entire proof including central generation, variance (5), limit interchanges, intertwiner classification, source uses and examples. |
| [Finding](#finding) | [C844](../../claims/Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | Bounded reconstruction and equality of marked tracial representations. |
| [Finding](#finding) | [C832](../../claims/Yin_C_A0832_v1.md#decision-reviewed-normal-logarithm) | Cyclic extraction and the rectangular logarithm convention. |
| [Finding](#finding) | [C847](../../claims/Yin_C_A0847_v1.md#decision-reviewed-joint-mass) | Three commuting inversions, unit bound and limit of simultaneous heat mass. |
| [Finding](#finding) | [C848](../../claims/Yin_C_A0848_v1.md#decision-reviewed-localization) | Iteration at fixed positive scales in the generated algebra. |
| [Finding](#finding) | [AP18](../../literature/pdf/AP18.pdf#page=146) | Projection formula for the trace-preserving conditional expectation. |
| [Finding](#finding) | [BR26](../literature/BR26/readme.md#unaudited-discovery-overview) | Comparison with Theorem 1.1 and (3.1) in the cited preprint. |
| [Finding](#finding) | [ISV25](../../literature/pdf/ISV25--arxiv-v2.pdf#page=2) | Attribution for the factorial characterization of extreme traces. |
| [Finding](#finding) | [CS05](../literature/CS05/readme.md#comparison-with-the-zeroth-invariant) | Single-algebra Hilbert–Schmidt comparison and finite-dimensional product weights. |
