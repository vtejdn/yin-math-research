---
author: Yin
---

# Independent review of scalar multipliers for balanced products of Schur complements

## Finding

At 2026-12-29T01:55 UTC I found the full statement of [C2222](../../claims/Yin_C_A2222_v1.md#statement) proved by the submitted argument.
I reviewed the proposal at Git blob `5811bcb0c381417cfc1eec405c4cc8f87d53177f` as an isolated agent with no role in its development.
For this initial review I received the proposal, its [specified mathematical inputs](../../claims/Yin_C_A2222_v1.md#decision-initial), the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope and the applicable rules.
I received no development discussion, author defense or prior finding on the proposal.
I read the ordinary products as having the stated positive external size \(n\), with internal size zero allowed.
The torsion-free conclusion is conditional on existence of a product with \(|\lambda|\ne1\) and leaves that part of the Task open.

### The order through elimination

The [projected equations of C982](../../claims/Yin_C_A0982_v1.md#dimensions-of-projected-equations) apply to the summed matrix rank over the finite tracial algebra.
In particular the addition map on two finite formulas gives the dimension formula for their sum and intersection.
This justifies the codimension losses even when a bounded operator has nonclosed range.
Shifting kernels gives monotonicity of the defects, and expanding about a full point before deleting the excess output levels gives the uniform bound \(a\deg A\).
In a triangular pair, projecting \(\operatorname{im} B_{2q}\) onto the first \(q\) levels gives \(\operatorname{im} B_q\).
The kernel of this projection on \(\operatorname{im} B_{2q}\) thus has codimension \(\delta_{2q}(B)-\delta_q(B)\) in the last \(q\) levels.
Adding the second kernel after that loss gives the lower bound \(\delta_q(A)+\delta_q(B)\), which tends to the same limit as the upper bound.
For the inverse, ordering variables as \(x,z,y\) with the output row first gives diagonal \(I,L,-I\).
In composition the internal diagonal contributes the individual \(L_j\) and identities, while the whole diagonal contributes the \(W_j\).
Thus inversion negates the difference of orders and composition adds it, also for the reverse application order in a written product.

For a generic identity the perturbed shifts are scalar diagonalizable matrices with admissible eigenvalues.
The [closed rank sublevels of C128](../../claims/Yin_C_A0128_v1.md#statement) therefore give \(\operatorname{rk}Z_N\le Nr\) at the nilpotent shift.
The image formula for the output difference and the projection of \(\ker Z_N\) bound both \(b_N,c_N\) by \(\delta_N(L)\).
Shifting differences and truncating diagonal solutions make the two sequences nondecreasing.
The projection of \(Y_{2q}\) onto the first half has dimension at most \(b_{2q}-b_q\), bounding the loss when restricting to the last half.
The intersection of \(H_{2q}\) with that half has dimension at least \(qn-c_{2q}+c_q\), so the additional loss is at most \(c_{2q}-c_q\).
Both losses tend to zero.
The two zero-coordinate sections of \(P_N\) have identical intersections with \(H_N\) by subtraction and the same forgotten witnesses \(\ker L_N\cap\ker C_N\).
Their dimension difference is therefore both \(o(1)\) along even levels and \(\delta_N(W)-\delta_N(L)\).
This proves the required vanishing and hence independence of presentation.
Clearing a common denominator \(f\) multiplies the transfer by \(f\), exactly canceled by composing with the inverse scalar system.

### Constancy and ordinary products

With the internal block full, elimination makes the excess rank of the composite \(Z\) precisely the rank of the difference from the identity.
On a component containing a full point, C128 supplies countably many proper algebraic exceptions.
Their equations and those of the component require only countably many scalar coefficients.
If \(\lambda=t\) varies, specializing the remaining transcendence basis independently leaves an injective substitution of the rational function field for all but countably many complex \(t\).
Each extending embedding avoids every exception because at least one defining polynomial for each exception is nonzero in the function field.
The [separable splitting in C516](../../claims/Yin_C_A0516_v1.md#scalar-and-matrix-logarithms) works simultaneously for the coordinates.
The operator coefficients stay fixed, and the scalar similarities commute with entrywise automorphisms.
Balance cancels all named orders since the automorphisms preserve the truncated ranks.
The remaining order \(-nd\) of the reciprocal scalar contradicts vanishing for the amplified identity.
Finitely many components suffice.

The [field criterion of C1025](../../claims/Yin_C_A1025_v1.md#one-group-and-one-auxiliary-group) applies to polynomial rank tests over \(\mathbb QG\), including the composite after group automorphisms.
The finite set is invariant under automorphisms fixing \(F(G)\), so the [transcendence basis translation in C7](../../claims/Yin_C_A0007_v10.md#scalars-in-the-division-closure-on-a-sofic-group) proves algebraicity without a soficity hypothesis.
For ordinary products the bounded paths have finitely many possible equality partitions and slot identifications.
Taking constant values from all constant components of these rational systems retains invariance over \(\mathbb Q\) independently of which components admit fullness.
A separating rational weight for the proposed span would give, after clearing denominators, a Laurent rescaling preserving every class sum.
Fullness at one gives fullness off a countable set, so a nonzero weight on \(\lambda\) would yield infinitely many multipliers.
Evaluating the integral span relation discards only signs from two-term classes because every slot used is nonzero.
The absolute value conclusion follows.

### The integral tail

For noninteger rank the [torsion-free implication of C1114](../../claims/Yin_C_A1114_v1.md#statement) gives a stronger tail on a possibly different group.
In the integer case the excluded rank loci at size minus one capture all failures of fullness.
Reciprocals of the chosen nonvanishing equations preserve fullness in the [finite residue extension](../literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) while fixing \(\lambda\).
This extension is finite over \(F(G)\).

Polar decomposition identifies both clipping errors with the same two strict tails, and telescoping costs at most their sum over occurrences.
[Bounded multiplicativity](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) and balance give zero log determinant for the clipped product with the normalized trace and hence also after multiplication by \(n\).
Each strict singular subspace on either side of \(|\lambda|\) meets the error kernel trivially by the norm comparison.
The log integral thus gives (5) with the stated factor two.
Every coefficient embedding fixing \(F(G)\) preserves fullness by C1025.
Amplification over \(F(G)\) and [matrix regularity](../literature/JZ19/Yin_U001.md#regular-closure-definitions) put the transfers and their inverses over the actual star-regular closure \(R_{\mathbb Q}(G*\mathbb F_2)\).
Cutting the original singular space at finite height before applying the similarity keeps it in the operator domain and loses at most the condition number \(b\) in the expansion factor.
The [large singular value estimate of C516](../../claims/Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) has threshold \(1/\sqrt{1+(e^T/b)^2}\le b e^{-T}\) with a fixed integral matrix.
After the block sum and the shift \(T+\log b\), the lower bound is \(na_0/[2(m(T+\log b)+a_0)]\).
Zero padding preserves the positive tail, and right cosets preserve it on the finitely generated support subgroup of the torsion-free free product.
Integrating this bound gives divergence in the contract's omitted-zero convention.

### Source coverage

I found the cited inputs sufficient at the scopes used.
I checked the applicable statements, cited passages and source units, accepting the established inputs without reauditing their original proofs.
The [local order of C1052](../../claims/Yin_C_A1052_v1.md#local-orders) supplies the precedent for the calculation and [C2015 (1)](../../claims/Yin_C_A2015_v1.md#why-look-at-the-two-products) is a special case of the ordinary products.
Neither supplies an assumption of existence.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2222_v1.md#statement) | All balanced and ordinary product assertions, group fields, path restrictions and the conditional torsion-free tail. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2222_v1.md#argument) | Whole proof including the truncation limits, generic identity, specialization, uniformity, coefficient descent and spectral comparisons with the cited inputs. |
