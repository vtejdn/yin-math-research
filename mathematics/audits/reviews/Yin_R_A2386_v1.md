---
author: Yin
---

# Independent review of the entropy estimate and the determinant sign with two shared inputs

## Finding

At 2026-12-29T18:56 UTC an isolated Codex reviewer for Yin found the full [statement](../../claims/Yin_C_A2415_v1.md#statement) proved by the [argument](../../claims/Yin_C_A2415_v1.md#argument) through the [initial decision](../../claims/Yin_C_A2415_v1.md#decision-initial), Git blob `f9e89cfc8a236134938a89c83594bb03a217929e`.
The reviewer had no part in proof development and received the fixed proposal, its specified inputs and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) without proposer discussion, defenses or prior findings on this proposal.

### The entropy constant

C399 v4, (8) at the identity, expresses each projection trace over the larger regular closure as a difference of integral nullities.
This gives a division ring in one coordinate and forces any nonzero compression in (4) to have both supports equal to \(P\).
In the map on \(P\oplus P^\perp\) a bounded shear cancels the \(P^\perp\) component of \(Mu\).
The identity block costs zero, so the two equal height terms bound the full corner logarithm below by \(-2h(P)\).
The reduced integer basis gives the three coefficients \(a-c,b-c,c\), all nonnegative even at \(c=0\).
The squared pair determinants are one, so the sum of pair products is \(\det B\).
Each compressed form is nonzero since its vanishing would force equality with a rational line.
When all differences are nonzero, the six determinants in C2414 (2) are therefore at least \(e^{-2h(P)}\) under the corner trace of mass one.
This gives precisely the factor \(2\sqrt{\det B}\) multiplying that bound.

For an equal pair, the unimodular change preserves \(\det B\) and \(2h+\ell\) by applying the height inequality in both directions and composing the metric isometries.
Equality of the coordinate norms on the transformed space makes both coordinate maps scaled isometries onto the full one-coordinate space by trace dimension.
Their quotient \(U\) belongs to the rational regular closure by relative inversion.
Conjugation fixes it, so a scalar unitary would have to be \(1\) or \(-1\), making both its graph and its unimodular preimage rational lines.
The algebraic coefficient hypothesis now ensures that every factor \(U-\lambda I\) for algebraic \(\lambda\) is a unit in the larger ring.
Thus the spectral law of \(U\) assigns zero mass to the roots of every nonzero integer polynomial.

Elimination along the shift rows gives determinant \(\pm f\) for the pencil, including lower degrees and \(l=1\).
In the isometric graph coordinates its summed logarithm is \(\int\log|f|\,d\mu-(l/2)\log 2\).
The positive parts are bounded for each pencil and the negative parts admit monotone truncation.
Full rank and the height inequality bound this expression below by \(-l h(W)\), which also proves integrability.
In the same graph coordinates the compressed metric is \(aI+c(U+U^*)/2\), with spectral function \(\eta|\alpha+\beta z|^2\) since \(\eta(\alpha^2+\beta^2)=a\) and \(2\eta\alpha\beta=c\).
The product of the polynomial transformation's eigenvalues is \((\alpha^2-\beta^2)^{l(l+1)/2}=1\).
A cube of side two has volume greater than this covolume, giving a nonzero transformed lattice vector with coefficient moduli at most two.
The inverse circle substitution gives \((\alpha-\beta w)(\alpha+\beta z)=1\).
Consequently (5) yields
\[
  2h(W)+\ell_W(B')\ge \log2+\log\eta-\frac{2\log(2(l+1))}{l}.
\]
Only the last error needs to tend to zero, even though \(f\) can vary with \(l\).
Since \(\eta^2-\det B'=(B'_{11}-B'_{22})^2/4\), this proves (1).
In C692 (3) the entropy term at dimension one in two coordinates is exactly \(\log 2\).
Rational lines violate C692 (2) on their own span, and the zero and full dimensions give equality in the test.

### Singular stacks

The height inequalities for \(X_i\) and for the addition of \(Y_iD\) to \(R_i\) give (6) by nonnegativity of the discarded terms.
Subgroup inclusion preserves the resulting logarithms and ranks.
On the restricted private and shared inputs in (7), the \(Z\) component detects the shared input, after which the private components detect all remaining inputs.
The private outputs are dense in \(\bigoplus_i R_i\), so subtracting the components there in the closure leaves precisely the closed image of \(Z\) in the orthogonal complement.
Thus restriction decreases the output Gram operator on the same support, even for nonclosed ranges.
With finite diagonal logarithms, polar identifications and the logarithmic ring put the diagonal inverses and triangular factor in the required corners.
The shear has zero logarithm by sign conjugacy to its inverse.
This uses no determinant hypothesis on the free product.
A diagonal logarithm of \(-\infty\) makes (7) immediate.

On shared inputs, a substack with unchanged kernel gives the corresponding comparison of input Grams.
The zero stack has logarithm zero, including at width zero.
An injective row suffices by (6), and at width one every nonzero row is injective by integrality.
After discarding zero maps, a single remaining map or a common kernel is handled by (6).
For a rational kernel \(\mathbb Cv\) with \(v\) primitive, an integral left inverse gives \(h_j(\mathbb Cv)=\log\|v\|\) together with the column inequality.
A different rank-one kernel cannot contain this line, so \(Z_i v\) has rank one over its factor and retains it in the product.
Projecting onto the two stated closed images keeps the triangular map injective.
Its normalization cost \(\log\|v\|\) cancels the height from \(Z_j\).

For two remaining nonrational kernels, entrywise centering and the free product word rule give freeness over \(M_2(\mathbb C)\).
Coefficient conjugation fixes both positive summands and preserves the trace on selfadjoint elements, allowing the real infimum in C691 (5).
The identity trial costs \(\tfrac12\operatorname{tr}\log(2I_2)=\log 2\).
Pivoting on \(P_i\) adds the positive Schur complement of \(B\) to \(A_i\) on its support, where the traced logarithm of \(A_i\) is \(2\mathcal P(Z_i)\).
Regularization gives the comparison even without a bounded inverse on that support.
Equations (6) and (1) now give \(\Psi_{A_i}(B)\ge\tfrac12\log\det B-2c_i\) for every real positive definite \(B\).
The two metric terms cancel the variational penalty.
The finite lower bound excludes a kernel in the full logarithmic limit, and halving gives the pair bound \(-c_1-c_2\).
All omitted costs \(c_i\) are nonnegative, so (7) proves (3) for the full stack.

### Scope and sources

The review accepts the fixed results below at the stated interfaces.
The recorded Haagerup–Schultz logarithmic ring results apply after normalizing each nonzero finite corner and scaling the logarithm back.
The lattice step uses the volume argument identified in C475 with Blichfeldt's principle.
The reviewer checked these source identifications and applications in the supplied materials without a fresh audit of the original publications or of every upstream proof.
C730 (9) concerns the Gram operator and hence twice the stack logarithm.
The comparison applies at shared width at most two under the present factor hypotheses.
This finding gives no sign for arbitrary free product matrices and does not resolve the full A0006 v2 contract.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2415_v1.md#statement) | Every indicated height, two-coordinate entropy, and all finite rectangular stacks of shared width at most two under the two factor hypotheses. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2415_v1.md#argument) | Whole proof, including the six forms, equal pair, polynomial and metric estimates, singular eliminations, rank cases and free sum. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Integral projection traces and ranks for both regular closures, including invertibility of nonzero elements in one coordinate. |
| [Finding](#finding) | [C475](../../claims/Yin_C_A0475_v1.md#a-multiplier-balanced-at-the-embeddings) | Lattice difference argument for the transformed coefficient lattice. |
| [Finding](#finding) | [C675](../../claims/Yin_C_A0675_v1.md#maps-between-subspaces) | Polar identifications, support traces and triangular additivity with finite diagonal logarithms. |
| [Finding](#finding) | [Haagerup and Schultz](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring, inverses and multiplicativity on finite corners, including in the free product. |
| [Finding](#finding) | [C676](../../claims/Yin_C_A0676_v1.md#decision-reviewed-heights) | Existence, complement symmetry, direct sums, subgroup restriction and inequalities (1) and (5). |
| [Finding](#finding) | [C691](../../claims/Yin_C_A0691_v1.md#decision-reviewed-free-sum-formula) | Identity trial in (4) and real variational formula (5) for two possibly singular summands over the matrix base. |
| [Finding](#finding) | [C692](../../claims/Yin_C_A0692_v1.md#decision-reviewed-entropy-bound) | Scalar intersection condition, entropy normalization and metric change in (7). |
| [Finding](#finding) | [C2414](../../claims/Yin_C_A2414_v1.md#decision-reviewed-weighted-differences) | Three-operator bound (2) for the trace-one corner, including zero coefficients. |
| [Finding](#finding) | [C730](../../claims/Yin_C_A0730_v1.md#decision-reviewed-scalar-minimum) | Comparison only with the common-coordinate loss for two factors in (9). |
