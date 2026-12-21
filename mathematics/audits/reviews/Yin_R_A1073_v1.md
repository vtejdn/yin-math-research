---
author: Yin
---
# Extension of graded maps and a graph law detecting group polynomials

## Finding

At 2026-12-21T17:02 UTC I found that each argument establishes its full statement.
I checked [C1118](../../claims/Yin_C_A1118_v1.md#statement) at Git blob `e6900f6bf0560a5ce97de5e068c10a66cf0ed791` and [C1119](../../claims/Yin_C_A1119_v1.md#statement) at `6419c9be91e93f220169de27408d59eb56ff0327`.
I worked for Yin as a separate reviewing agent with no role in developing or repairing either argument.
I received the fixed candidates, human objective, review scope and applicable rules without proposer discussion or defenses.
I formed the initial findings from the statements, proofs and mathematical inputs before consulting assessment decisions and earlier project reviews.

C1118 requires the small growth hypothesis on the actual quotient and leaves the five-variable syzygy bound open.
C1119 gives a single simultaneous test on the specified algebra over the free group.
It asserts existence of the boundary law and uniqueness only for the ordinary law over the given group trace.
This review makes no Task completion judgment.

### Extension of graded maps

Truncation preserves both dimensions being compared and gives a finite module generated in degree zero.
Positivity in C1116 forces every contributing pure table to begin at zero.
For a shift \(k\), the weighted difference of the two free functions equals \(-k(h^{(r)}_{t+1-k}-h^{(r)}_{t-k})=-k h^{(r-1)}_{t+1-k}\), also when \(t+1=k\).
In \(e_j b_j(e)\) the factor for \(e_0=0\) cancels, leaving the same ratio to \(e_1 b_1(e)\) as \(b_{j-1}(e')\).
The one-variable indicator starts the induction, and the moment identities give eventual vanishing at each stage.
Thus each normalized quotient function decreases weakly and the complementary submodule ratios increase weakly to limits bounded by the ambient rank.

Intersections cost at most the sum of the defects, and taking a preimage adds at most the shifted target defect.
An image arising from a map zero on a large submodule has limit zero, hence is zero by monotonicity in every degree.
This gives faithful restriction for the partial maps.
For degree \(-b<0\), rank and nullity give complementary limits \(a,p-a\) for the image and kernel.
Their degreewise upper bounds force the defect to be at least \(a(h_n-h_{n-b})\).
Dividing by \(h_n/(n+1)\) gives limiting lower bound \(ab(r-1)\), so (1) forces \(a=0\).
For the ideal of a variable the defect instead has limiting ratio \(r-1\), and the degree \(-1\) map cannot extend since \(S_{-1}=0\).
In one variable this defect is eventually zero.

Tensoring over \(D\) is exact and multiplies each right dimension by \(\dim W\).
The scalar left basis lets one absorb the left coefficients of every appended vector into \(x\) in (2).
The scalar flip intertwines the two twists on group elements and through inversion, giving the asserted action on polynomial matrices.
Right multiplication by a variable then preserves (2), and evaluation on appended dual factors intertwines the maps even after restriction.

Extraction of one letter is equivariant, giving the twisted second term of (3) when a right coefficient crosses the next polynomial.
The columns of \(\Phi_V(x)\) lie in the twisted domain, so the derivative condition cuts out a submodule and costs at most \(r\) times the preceding defect.
The two right multiplier derivatives cancel on it.
In (4) the additional condition on \(\partial x\) for the composite puts both successive twisted maps in their domains.
Flipping the derivative and appended positions puts the derivatives of (2) in the required iterated twist.
Contraction by the row of variables intertwines the twisted map with the original on that domain, giving the Euler difference \((n+d)-n=d\).

For degree zero the derivative and all its twists vanish.
Applying (4) to the composite with multiplication by \(x\) gives (6) as an identity of partial maps.
Distinct monomials have disjoint tensor supports in the ordered derivative, with nonzero multiplicities in characteristic zero.
Writing \(c=\sum_j d_j e_j\) with coefficients on the left, evaluation of \(c\otimes e_k^*\) gives \(d_k\) by bimodule linearity.
Thus one entry of the contracted row is a unit, including for the trivial tensor power, and composition with its inverse identifies the map with constant multiplication.
The Euler identity yields the positive degrees by induction, and faithful restriction gives equality throughout the original ideal.

For homogeneous \(y\) the embedding into the shifted quotient makes \(I_y\) large even for modules without finite generation.
Uniqueness on intersections and on the preimage under multiplication by \(b\) gives additivity and right linearity of the multipliers of degree \(d+\deg y\).
Coordinates with shifts give the free target, and composing with the next map gives the unique extension of zero for a kernel target.
The inverse on \(X(F)\) therefore extends to the preimage of a small submodule of the cokernel, where composing with \(X\) must give inclusion.
The zero right annihilator of \(F_0\) gives the required injection, and the displayed quotient is the degree \(n+b\) component of the cyclic submodule generated by the class of \(y\).
Multiplication by \(z\) in the overring restricts to a homogeneous right module map on \(I\), giving the unique \(a\).
In a division ring one can cancel any nonzero member of \(I\).
In the unitary sphere case C1112 applied to \(Y\) on constant inputs gives \(\dim_D I_n\le h_n\operatorname{rk}_N Y\) by independence over \(D\).
Its range lies in the kernel of \(z-a\), forcing full kernel trace in the limit.

### The free group algebra and its division closure

Iteration of (1) leaves a remainder with tail probability at \(\epsilon>0\) equal to that of \(|x|\) above \(2^n\epsilon\), tending to zero.
The geometric series has norm at most one, so it fixes the ordinary joint law.
The inverse shift sends \(x\) to \((x-b_{-1})/2\).
In the maximal degree word test every fresh letter must come from a different occurrence of \(x\), leaving no room for cancellation or for any other intervening words.
The \(u\)-exponent separates the Laurent terms.
On the finite ball the partial permutations follow each reduced word of the selected radius from the identity.
The regular trace of their finite image thus agrees with the group trace on those words.
Uniform series tails give convergence on \(a^*a\) for each \(a\in A\), proving separation by exact finite representations.

The scalar edge in C1008 has zero conditional atoms for a diffuse unitary.
This gives equality with the free Haar rank and domination of every scalar phase substitution.
Avoiding the countably many atoms of the remaining selfadjoint term works for every nonzero real scale of a fresh cosine.
The \(b_L\) term is free from the remaining tail and \(h_j\), and the whole new tail is free from the finitely many old letters and the initial segment.
The Cayley transform preserves diffuseness and generates the selfadjoint variable using a full denominator.
For each fixed expression only finitely many letters occur after the Haar replacement, so C977 with scalar coefficients gives integral ranks.

I checked the elimination in C347 v3 directly.
Each product introduces an intermediate coordinate with identity pivot, and each actual inversion makes the previous output equation part of the pivot, invertible by its Schur complement.
Block shears then give the rank of the expression as the whole rank less the pivot size, also for rectangular outputs with affiliated entries.
This algebraic argument requires none of the Brown measure hypotheses.
It preserves integrality through successive inversions and detects equality by rank zero on differences, giving the asserted embeddings on \(D_B\) and the division property for \(D_G\).

Degree characters fix \(D_B\), so positive nullity of a nonconstant skew polynomial would give positive nullity at every phase.
Stacking the powers of the phase times a kernel vector injects this kernel into the companion eigenspace since the first coordinate recovers the vector.
Finite interpolation as in C491 bounds the sum of the dimensions of distinct eigenspaces by the matrix size even without orthogonality.
Thus all nonzero evaluations are units, including monomials.
The dimensions of two right translates sum to \(2(n+1)\) in a common exponent interval of dimension \(n+O(1)\), forcing nonzero intersection for large \(n\).
The same holds on the left since the twist is an automorphism.
Common denominators give the division ring of fractions, contained in the actual division closure and containing the presentation, hence equal to \(E\).

### The simultaneous graph law

On row \(j<N-1\), conjugating the next row gives \(2x+b_0+2^{j+1}h_j\), the required image of \(\sigma(x)\).
Equality on the generators persists at each matching row through inverses.
After shifting the exponents to \(0,\ldots,l\), the last coefficient gives the diagonal of the triangular submatrix on \(N-l\) rows.
The missing supports of its full matrix have normalized trace at most \(l/N\), so coordinatewise relative inverses give a unit modulo vanishing rank.
This verifies the extension on fractions.

The bounded graph entries admit a joint moment subnet over all matrices.
The ordinary graph formula factors each required compressed relation through a matrix of vanishing rank, and the bound \(\|K\|\) gives vanishing squared \(L^2\)-norm.
Changing representatives by a matrix of rank \(\eta\) leaves a common graph of codimension at most \(\eta\) in each graph, so the projection difference has rank at most \(2\eta\).
These checks justify the graph axioms and independence of representatives without a common norm bound on the operators.
Each nonidentity group word has zero trace even when the row permutation fixes sites.
The unitaries are tight, and the coordinate exchange for inverses forces the original graph law throughout \(D_G=R_G\).

The remaining terms after the row scaling in (6) are \(O(2^{-j})\) in norm per row, giving vanishing averaged squared error.
Only all-positive choices of the new letter can attain exponent \(d\), so the intervening words recover each top term and C977 gives injectivity for each nonzero leading coefficient.
The automorphism sending \(w\) to \(u^{-s}wu^s\) and fixing \(u,v\) identifies the laws of all full blocks.
Cutting costs at most \(l/L+L/N\) in normalized rank and each full block has nullity at most \(l/L\).
The subspace comparison in C448 applies to the bounded sections with all dimensions divided by \(N\).
Taking the upper limit in \(N\) and then decreasing the spectral threshold to zero gives the bound \(2l/L\) for every \(L>l\), including \(l=0\).
For \(Z_N\) the extra loss at fixed threshold \(\delta\) is bounded by the squared error divided by \(\delta^2\), with threshold \(2\delta\) for \(T_N\).
Imposing the first \(k\) zero output rows costs at most \(k/N\), so taking \(N\) first and then \(k\) sends the mass through any fixed \(R\) to zero since \(d>0\).
The graph input compression consequently has trace zero in the limit.
Each polynomial satisfies its estimate along the full sequence, so the same subnet gives all the asserted vertical dimensions.

For fixed \(N\) finite group images approximate every finite tuple of observations by the norm tail bound and polynomial approximation of the bounded resolvents.
The last block row costs at most \(1/N\) in rank and a fixed combination of the defining relations still costs vanishing rank.
This gives the finite matrix approximation on \(A\).
In every ordinary law the input compression for \(x\) has trace at least \(1/2\), a closed constraint violated by this law on both algebras.
Tightness on \(D_G\) gives the stated intersection and the division property of \(E\) gives full rank for every indicated difference.

In C131 the tensor equalizer gives \(R_G\) by epicity and the dominion property of a regular ring.
Clearing the two outer denominators and applying the finite-rank tensor identification gives the sign \(sP_e b-aP_e t\) with the negative of the balancing tensors.
Conversely the finite-rank tensors have \(L^2\) factors in the affiliated ring, so balancing and cancellation recover the equalizer.
This is precisely the existential equation of [A0003](../../tasks/Yin_T_A0003_v3.md#contract) with the same witnesses and the two free generators.

### Evidence and source limits

For C1116, C1112, C1111 and C1115 I recovered the input hashes of [R1071](Yin_R_A1071_v1.md#finding), [R1069](Yin_R_A1069_v1.md#finding), [R1067](Yin_R_A1067_v1.md#finding) and [R1070](Yin_R_A1070_v1.md#finding) by restoring the initial selectors and omitting the later decisions in memory.
I used those findings for the unchanged inputs at the scopes below.
In particular the [ES09 source note](../literature/ES09/Yin_U001.md#es09-u001) distinguishes the applicable cohomology formula from the misprint in the proof of Theorem 6.2.
I checked [Boij and Smith, arXiv v1, pp. 1 and 4](../../literature/pdf/BS15b--arxiv-v1.pdf#page=4) for the ordinary comparison.
Theorem 2.1 with \(n=r-1\) gives the normalized quotient inequality for a finitely generated module generated in degree zero.
C1118 derives the twisted inequality from the pure tables.

I checked the relevant argument passages with [R935](Yin_R_A0935_v1.md#finding), [R966](Yin_R_A0966_v1.md#finding), [R433](Yin_R_A0433_v1.md#finding) and [R390](Yin_R_A0390_v1.md#injective-determinants).
For C131 I checked the criterion directly with the [JZ19 inspection of Propositions 4.2 and 6.1](../literature/JZ19/Yin_U001.md#epic-rank-linearization) and consulted [R165](Yin_R_A0165_v1.md#group-algebra-criterion), a self-review.
I accept the [Anantharaman–Popa spectral and affiliated operations](../literature/AP18/readme.md#central-spectral-variables) at the recorded statement and applicability depth for finite tracial algebras and their matrix amplifications.
I found no unresolved source use in these arguments and did not re-audit the external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1118 statement](../../claims/Yin_C_A1118_v1.md#statement) | All three assertions, including shifts, sharp growth scale, rank and sphere conclusions. |
| [Finding](#finding) | [C1118 argument](../../claims/Yin_C_A1118_v1.md#argument) | Whole proof from the pure functions through the partial maps, differentiation, dual contraction, extension and consequences. |
| [Finding](#finding) | [C1116](../../claims/Yin_C_A1116_v1.md#decision-reviewed-equivariant-tables) | Compatible tensor and dual twists, bases on either side, pure decomposition in arbitrary dimension and the moment identities. |
| [Finding](#finding) | [C1112](../../claims/Yin_C_A1112_v1.md#decision-reviewed-sphere-sections) | Sphere embedding with group division coefficients and the homogeneous upper rank bound at constant input degree. |
| [Finding](#finding) | [Boij and Smith](../literature/BS15b/readme.md) | Theorem 2.1 in arXiv v1 as attribution for the ordinary quotient inequality. |
| [Finding](#finding) | [C1119 statement](../../claims/Yin_C_A1119_v1.md#statement) | Presentation, ordinary laws, finite representations, both closures, simultaneous graph test, finite approximations and rationality. |
| [Finding](#finding) | [C1119 argument](../../claims/Yin_C_A1119_v1.md#argument) | Whole proof from the series and free words through the fraction embeddings, graph limit, escape estimates and membership equivalences. |
| [Finding](#finding) | [C1111](../../claims/Yin_C_A1111_v1.md#decision-reviewed-graphs) | Graph equations, compactness of moments, generator test, vertical dimension and inversion. |
| [Finding](#finding) | [C977](../../claims/Yin_C_A0977_v1.md#decision-reviewed-internal-free-ranks) | Integral matrix ranks of finitely many free Haar letters over the scalars. |
| [Finding](#finding) | [C1008](../../claims/Yin_C_A1008_v1.md#decision-reviewed-atom-order) | Scalar edge, diffuse free unitary, Haar replacement and comparison with scalar phases. |
| [Finding](#finding) | [C347 v3](../../claims/Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Direct inspection of the Schur system and elimination for actual inverses. |
| [Finding](#finding) | [C491](../../claims/Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Interpolation on affiliated columns bounding positive-dimensional eigenspaces. |
| [Finding](#finding) | [C448](../../claims/Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | The subspace inequality (4) at closed singular thresholds with rescaled trace. |
| [Finding](#finding) | [C1115](../../claims/Yin_C_A1115_v1.md#decision-reviewed-vertical-excess) | Fixed graph restriction to the actual division closure of the group algebra. |
| [Finding](#finding) | [C131](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Regular closure equivalence with the unrestricted finite-rank equation for the chosen generating pair. |
