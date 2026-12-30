---
author: Yin
---

# Independent review of the regular coefficient algebra and the obstruction to extending group rank

## Finding

At 2026-12-30T00:18 UTC I independently checked the whole statement and proof of [C2489 v1 as proposed](../../claims/Yin_C_A2489_v1.md#decision-initial).
I was the isolated reviewing agent and took no part in development.
I received the fixed proposal and checked the inputs it uses, without development dialogue, author defenses or prior review findings.
The proof establishes all the stated conclusions.

### The rank and the underlying ring

Integral elimination in both directions preserves the valuation bound on the error.
At the pivots strictly below \(tm\), division of each row by its pivot reduces the corresponding square minor of any approximant to the identity modulo the maximal ideal.
This proves the exact count, including the convention of discarding equality.
The uniform entry bound in (4) controls every summand of each matrix product, regardless of the growing inner dimension.
An error of valuation at least \(2tm\) times the other factor thus has valuation at least \(tm\) on a large set.
Taking the ultralimit before decreasing \(t\) gives the product bounds, and the block counts and subadditivity give a faithful rank after passing to the quotient entrywise.
Errors in integral lifts have valuation at least \(m\), so disappear for every \(0<t\le1\).
The coordinate counts give the asserted projection ranks, including both endpoints.

In (6) every fixed finite list of conditions holds on a large set, so the selected index tends to infinity along \(\omega\).
At each fixed \(t>0\), all the selected pivots have valuation below \(tm\) on a large set.
The normalized count of these pivots has ultralimit \(r(A)\), so the discarded count has outer limit zero.
Both signs of the valuations of the kept pivots satisfy the required bounds for scaling.
The resulting normal form gives unit-regularity, and the shear using the first block's pivot columns clears the retained rows before compression even for rectangular blocks.
Orthogonal complementary idempotents have ranks adding to the full size, hence faithfulness excludes a proper one-sided inverse.
A positive limiting pivot fraction allows a bounded number of permuted subprojections to partition the coordinates on a large set, proving simplicity.

The strict bounds on the successive differences yield representatives with the stated ordinary rank bounds on large sets.
For each fixed \(k\) the simultaneous constraints through \(k\) hold on a large set.
The common valuation bound for all terms of the selected partial sum ensures admissibility, and the ordinary ranks bound its distance to \(X_l\) by the geometric tail after cancellation in the quotient.
This proves completeness without interchanging an infinite sum and the ultralimit.

### Scalars, center and tensor powers

The scalar kernel consists exactly of sequences with strictly positive limiting normalized valuation.
At limit zero the inverses are admissible, and every nonzero constant survives.
When the coefficients of a monic polynomial of positive degree have valuation at least \(-\epsilon m\), a root of smaller valuation would make the leading term uniquely least in valuation.
This proves algebraic closedness.
The first differing digit in the binary construction fixes the valuation of all subsequent differences, also for \(p=2\).
Thus \(k_*\) and \(\mathbb C\) both have transcendence degree continuum over \(\mathbb Q\) by the counting argument of C717.

In (7) the replacement \(e_i+e_j\) exposes the diagonal difference because the off-diagonal corrections have strictly larger valuation in that case.
Integral basis changes preserve the lower bound after subtracting a scalar.
Changes confined to the remaining block keep the earlier selected columns zero below their pairs, yielding the upper triangular commutator minor.
In particular the projection and the last diagonal scalar are chosen independently of \(t\).
For \(l>0\), if \(k\) of the minor's elimination pivots lie below \(2tm\), its determinant valuation is at least \((2l-3k)tm\) and strictly below \(ltm\).
Thus \(k>l/3\).
The union of the first \(2l\) rows and columns costs at most \(4l\) in rank and leaves an error of valuation at least \(tm\), including when the residual block is empty.
For \(l=0\) the full block already meets the error bound.
This verifies the constant \(12\) and the identification of the center.

Kronecker insertion repeats each pivot and multiplies the denominator by the same \(n_m^{j-1}\), with a common scalar identification.
In the shortest tensor sum, simplicity allows normalization by a finite sum of two-sided multiples and independence keeps the normalized sum nonzero.
Commutators then force all first coefficients to be scalars.
This gives simplicity and, by commuting in both factors, the center at every power.
The unital maps are injective, so stable finiteness passes from the ambient ring.

### Group rings and central quotients

C2487 supplies fixed finite supports for both factors at sizes \(n_m=e m^{399}\).
Thus each coefficient convolution uses one finite list at all precisions, and passage to \(R\) preserves the product in the indicated order.
The stable finiteness assertion of C2487 applies to the tensor powers of the coefficients and the corresponding direct powers of the groups.
The factorizations bound the diagonal rank sums by \(b\), whereas an invariant square-summable vector on infinite cyclic orbits vanishes.
This excludes extension of the regular rank.
In the iteration the inner sum gives \(t^j\delta_{I,L}\) between the two outer factors.
Only that central element needs to move, giving the width \(b^{j+1}\) and the claimed power bound.

The section basis over Laurent coefficients shows that \(1-\zeta\) is a non-zero-divisor and gives nonzero specializations at all nonzero scalars.
When \(1-\zeta\) is invertible, \(a\ge2b\) supplies two disjoint \(b\)-blocks with the required four products.
At one, C2487 applies to \(M_b(R)[Q]\).
For the field specialization the twists are nonzero and the diffuse quotient supplies the extremal products of C756, giving the domain and unit conclusions.
At minus one the central idempotent selects precisely the negative eigenspace on each section fiber.
Its tensor powers therefore give direct factors of the complex group algebras of \(L^j\), stably finite by the finite trace argument of C755.
This verifies the separate powers and the properly infinite mixed product.

### Sources and limits

I checked [Temkin, Theorem 1.8.2](../../literature/pdf/Tem19--notes.pdf#page=20) for the real absolute value on \(\mathbb Q\) and its algebraic extension to \(\overline{\mathbb Q}\).
I checked [Hungerford, Theorem V.3.8](../../literature/pdf/Hun74.pdf#page=286) for the splitting fields of all positive-degree polynomials over the matched rational function fields and [Zorn's lemma](../../literature/pdf/Hun74.pdf#page=39) for the filter extension in C650.
I accept these statements at their indicated uses without auditing their proofs.
I found no missing source needed for these inferences.
I checked the cited project inputs at their uses and the stated comparison passages, without re-auditing the upstream constructions, repeating the literature search or assessing priority or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2489 v1 proposal](../../claims/Yin_C_A2489_v1.md#decision-initial) | Fixed selection of the statement, argument and inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2489_v1.md#statement) | All assertions for the general size sequence and the specified group examples. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2489_v1.md#argument) | Whole proof from valuation counts through the central quotients and mixed tensor product. |
| [Finding](#finding) | [Tem19](../literature/Tem19/readme.md#yin) | Existence of an extension of the absolute value, checked against Theorem 1.8.2. |
| [Finding](#finding) | [C717](../../claims/Yin_C_A0717_v1.md#extension-of-embeddings-and-the-rational-matrix) | Counting transcendence bases and extending the isomorphism to algebraic closures. |
| [Finding](#finding) | [C2487](../../claims/Yin_C_A2487_v1.md#decision-reviewed-diffuse-rank) | Parameters, fixed supports, central extension, infinite orders, diffuseness and stable finiteness over the chosen coefficients. |
| [Finding](#finding) | [C756](../../claims/Yin_C_A0756_v1.md#scalar-tests-with-a-central-subgroup) | Twisted section basis and extremal products over a field. |
| [Finding](#finding) | [C755](../../claims/Yin_C_A0755_v1.md#simultaneous-tests) | Faithful convolution and stable finiteness for complex group algebras. |
| [Finding](#finding) | [C650](../../claims/Yin_C_A0650_v1.md#statement) | Matrix rank and stable finiteness conventions. |
| [Finding](#finding) | [Choice](../../claims/Yin_C_A0650_v1.md#choice-and-compactness) | Extension of the cofinite filter and bounded ultralimits. |
| [Finding](#finding) | [C778](../../claims/Yin_C_A0778_v1.md#argument) | Shortest tensor argument with the normalization used in C2489. |
| [Finding](#finding) | [Sources](../../claims/Yin_C_A2489_v1.md#sources-and-comparison) | Source applicability and the comparison roles of C1137, C650 and C758. |
