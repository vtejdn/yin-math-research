---
author: Yin
---

# Independent review of the finite word models and product bound in C2695

## Finding

On 2026-12-31T07:21 UTC an isolated agent for Yin independently checked the entire statement and argument of C2695 v1.
The reviewer had no part in developing the proof and received the fixed mathematics, the indicated dependency passages and the A0006 v2 contract without development discussion or previous review conclusions.
The argument establishes both assertions and the stated examples.
The finite word models need no determinant hypothesis.
The determinant conclusion uses the joint hypothesis on lists with repetitions and supplies the bound zero on the resulting class, leaving both unrestricted questions of A0006 v2 open here.

### Paths and measurable matching

The path normal form recorded in C377 v4 and the right-to-left convention in C695 give precisely the needed test.
In order of application a crossing \(e\) followed by its reverse with intervening label \(b\) gives \(e^{-1}b e\), which shortens for \(b=j_e(a)\) to \(i_e(a)\).
The reverse order exchanges the two incidences.
These rules distinguish the incidences even on a loop.
Each shortening removes two crossings, and a reduced positive crossing count excludes the identity.
Only finitely many based representative paths and reductions are needed, regardless of the generating list.
No tree edge has to act as the identity in this path model.

The finite product action is essentially free and ergodic.
For each infinite factor the cylinder approximation and a disjoint translate give independence up to arbitrarily small approximation error for an invariant event and itself.
For finite factors transitivity suffices, and invariance under the separate actions removes dependence on each coordinate in turn.
In the enumeration used to match two sets the pieces are measurable restrictions of translations with disjoint domains and disjoint images.
Their remainders have equal measure, and the saturation of the first misses the second, so both are null.
This also works on the entirely finite space.

For finite \(A\), freeness makes the translates of a measurable transversal disjoint and exhaustive.
For infinite \(A\), at the incidence \(\iota\) the identity label at \(\iota(g^{-1}f)z\) is the original label at \(\iota(f^{-1}g)\).
Consequently the comparisons defining the entire shape, including the possibility \(I=F\), have the same joint law at the two ends even when their labels are dependent across ends.
Each point chooses one center and has a unique index there by freeness.
This proves disjointness and coverage by the translates of the nonempty shape sets without requiring a center to lie in its own part.
The mismatch probability for \(x,ax\) is
\[
 \frac{|F^{-1}\triangle F^{-1}a|}{|F^{-1}\cup F^{-1}a|}
 \le \frac{|aF\triangle F|}{|F|}<\delta .
\]
Transport on each translated piece is a composition of inverse translation, the matching of centers and final translation.
It preserves measure inside the product relation and has the prescribed inverse.
On a common part the index changes from \(f\) to \(af\) at both ends, which verifies the edge relation in the stated direction.

### Separating reduced loops

After an \(e\) crossing, the current base point \(y\) has the original distribution.
For \(b\notin j_e(A)\), each equality \(by=j_e(a)y\) is null by freeness, and there are only countably many \(a\).
Thus a following inverse crossing uses a different part at that end almost surely.
The reverse case uses \(i_e(A)\).
Pulling the initial center code through the measurable matching gives the same code in both directions.
The base transformations are fixed before truncating the codes, so bounded convergence controls all such pairs in the finite tests at once.

Distinct unoriented edges have separate alphabets, including parallel edges.
The code separation rules out the only possible first cancellation.
Completing the partial left translations on the finite ball also extends their inverse translations by taking inverse permutations.
The successive suffixes of a tested reduced word stay in the ball, so the resulting permutation moves the empty word.
Its left regular action in the generated finite group moves every index.
The fiber permutations preserve uniform probability, reverse exactly and agree across each successful edge relation since the code is constant on a matched part.
With no reduced crossings a singleton index suffices.
For at most \(N\) edge relation uses per reduction and joint code error below \(\eta\), the fixed point error is at most \(N\delta+\eta\) by bi-invariance of disagreement probability.
One can first choose \(\delta\) and then the code length to make this less than any prescribed tolerance.

### Product trace and examples

For each list the infinite vertex factors and all unchanged entries give exactly the separate Bernoulli factors of C2586 (1).
Every additional finite factor is a full relation with uniform measure.
Combining them into a set of size \(m\) turns a rectangular kernel matrix into a block matrix over the remaining relation with both dimensions multiplied by \(m\).
The entries retain the integral kernel bounds, composition sums over the extra index and adjoints transpose it.
The Gram spectral trace is therefore the summed block trace divided by \(m\), including at zero.
This division preserves the sign with zero omitted.
With no remaining factors the product of positive Gram eigenvalues is the absolute value of a nonzero characteristic coefficient, including the empty product one.

These are standard probability spaces and the transformations belong to the full groups required in C2694 (2).
Its test permits the choices to depend on the words and uses actual inverses, so the models meet it simultaneously, including repeated entries.
The criterion transfers the measured sign by matching endpoints within each block and averaging independent label tables across blocks.
Only bounded Gram moments are needed since the logarithm assigned zero at zero is upper semicontinuous and bounded above on the common bounded spectral interval.
The resulting list hypothesis is available again for each allowed C2694 operation, and each finite list at a union of increasing stages occurs at an earlier stage.
Constant coefficients on an essentially free Bernoulli orbit have the regular left convolution trace of C2535 with the original matrix trace summed.

Cyclic shortening by conjugation either reaches a vertex or leaves a positive length loop whose powers stay reduced.
Hence torsion-free vertices suffice.
The stipulated infinite cyclic identifications have injective amenable edge maps.
The amalgams are generated by the two vertex images, and a regular restricted wreath product is generated by its positions and identity lamp.
This proves the assertion about maps to sofic groups for these examples.
Projection places any torsion in the restricted direct sum of the torsion-free lamps, where it is trivial.

The normal form and measured conventions were checked against the statements and source locators recorded in C377 v4, C695 and C2535.
The matching and finite permutation arguments were checked directly.
This review uses the C2694 closure and starting examples at their stated scopes and does not independently audit the original external editions, the construction of the starting family or the full Task chain.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2695 v1 statement](../../claims/Yin_C_A2695_v1.md#statement) | Both conclusions, quantifiers and examples. |
| [Finding](#finding) | [C2695 v1 argument](../../claims/Yin_C_A2695_v1.md#argument) | Whole proof, including measurable matching, both orientations, finite indices, errors and determinant transfer. |
| [Finding](#finding) | [C377 v4 reduced loops](../../claims/Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) | Path normal form, vertex inclusions and nonempty reduced edge sequences. |
| [Finding](#finding) | [C695 v1 path convention](../../claims/Yin_C_A0695_v1.md#models-at-the-vertices) | Incidence directions and finite reductions. |
| [Finding](#finding) | [C695 v1 edge labels](../../claims/Yin_C_A0695_v1.md#the-two-labelled-actions-on-an-edge) | Comparison of first cancellations only. |
| [Finding](#finding) | [C2535 v1 measured condition](../../claims/Yin_C_A2535_v1.md#definition-of-the-measured-determinant-condition) | Integral kernels, rectangular matrices and omitted zero. |
| [Finding](#finding) | [C2535 v1 action rings](../../claims/Yin_C_A2535_v1.md#action-rings-and-moments) | Constant coefficients and regular trace. |
| [Finding](#finding) | [C2536 v1 orbit parts](../../claims/Yin_C_A2536_v1.md#parts-of-an-orbit) | Minimum partition and center convention. |
| [Finding](#finding) | [C2536 v1 torsion](../../claims/Yin_C_A2536_v1.md#returning-to-the-original-action) | Cyclic shortening and powers. |
| [Finding](#finding) | [C2586 v1 statement](../../claims/Yin_C_A2586_v1.md#statement) | Product hypothesis (1) with separate coordinates. |
| [Finding](#finding) | [C2694 v1 statement](../../claims/Yin_C_A2694_v1.md#statement) | Finite model criterion, closure hypotheses and cited examples. |
| [Finding](#finding) | [C2694 v1 argument](../../claims/Yin_C_A2694_v1.md#argument) | Sufficiency of the product test and applicability of iteration and wreath products. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace normalization and extent of the class bound only. |
