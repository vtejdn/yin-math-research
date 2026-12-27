---
author: Yin
---

# Planar limits for nested Moore–Penrose expressions

## Finding

At 2026-12-27T18:50 UTC an isolated agent for Yin independently reviewed the full statement and argument of [the 2026-12-27 candidate](../../claims/Yin_C_F0799_v1.md#decision-nested-triangular-candidate), including the example.
I had no part in development and received the fixed candidate, its mathematical inputs and the applicable rules without proposer discussion or prior review findings.

**Verdict.** The proof establishes the stated conclusions for each fixed expression and coupling.
No mathematical gap remains in this transfer.
Under the qualitative assumptions alone, the full sequence conclusion is in probability, with an almost sure assertion restricted to the indicated sizes.
The result leaves open a general almost sure conclusion through all sizes under those assumptions and the other feasibility questions of Axis B.

### The two evaluations and the probability space

The division ring argument covers rectangular nodes of rank zero as well as positive rank and gives integrability of \(\log^+|F_\infty|\) for the normalized output trace.
The polynomial vector isometry on the old variables takes the tracial vector to the tracial vector and intertwines left multiplication by the bounded generators.
The generated algebras act faithfully there by faithfulness of the traces.
The resulting normal identification therefore carries spectral projections and polar decompositions to their counterparts, also after matrix amplification.
It preserves each affiliated evaluation and the shifted logarithmic integrals defining its Brown probability.

At finite size the completion uses separate independent Hermitian letters for each pair entering the sum \(G_1+{\rm i}G_2\).
The two orders of an entry of that sum can be dependent.
The affine theorems impose independence on the strict upper entries and diagonals of the individual letters, which the product construction gives together with the original arrays.
Both auxiliary choices have centered strict upper entries of second absolute moment \(1/n\), bounded raw variables and zero diagonal.
Thus (L-off) and (D-trunc) persist.

For each sufficiently large size and each fixed original tuple at that size, the completion gives the output identity and nullity \(rn-\operatorname{rank}A(W)\) off an auxiliary null set.
Finite pseudoinversion is Borel, for instance by taking the limit of \((H^*H+tI)^{-1}H^*\) as \(t\downarrow0\).
Integration at each size and countable intersection suffice even when the null sets vary with the tuple.
The free denominator is injective, so the full affine comparison applies with \(D=0\).
Equality of the finite outputs transfers all the one-size laws used for convergence in probability, the means and the centered norm moments, with the original normalization.

On the same event, rank equality is precisely invertibility of the completed denominator.
The exact evaluation theorem therefore applies on every such size of the sample, with a vacuous limit if there are finitely many.
Subtracting the unit disk mean from its kernel (2) removes the scalar \(\int\log^+|y|\,d\nu(y)\) subtracted in that kernel.
This centering is continuous on local \(L^v\) by Hölder's inequality on a disk containing the unit disk and the test disk.
A weak metric for planar probabilities and the local norms at integer radii and exponents express the conclusions on a measurable event, taking zero errors outside the selected sizes.
Weak convergence gives all bounded continuous tests there, and restriction and Hölder give every stated disk and exponent.
After substitution of the identity this event depends only on the original arrays, hence has probability one on their given coupling.
No conditioning on successful ranks or independence across sizes enters.

### Additional almost sure conclusions

For site conjugation the two amplified unitaries at a rectangular node exchange roles at its inverse by the Penrose equations.
Interior factors cancel and the output is unitarily conjugate.
Adding independent auxiliaries afterwards retains their signed or square laws.

Under either the [scalar](../../claims/Yin_C_F0724_v1.md#statement) or the [vector](../../claims/Yin_C_F0727_v1.md#statement) record assumption at power scales, each old coordinate satisfies \(1=\mathbb E b^2+\eta_n^2\mathbb E Z^2\), so \(\eta_n\le c^{-1/2}\).
Conditional on a bin the added centered residual divided by \(\eta_n\) is uniform with half-length \(\sqrt3/(k\eta_n)\).
Its variance lies between \((1+c^{-1/2})^{-2}\) and one.
Taking independent new records preserves conditional centering given the combined record and makes both raw and fluctuation covariance matrices block diagonal across the old and new coordinates.
This preserves the required lower bounds, including the permitted exceptional pairs in the rotating power model, without assuming independent components inside an old letter.
In the [rotating parametrization](../../claims/Yin_C_F0731_v1.md#statement) one takes \(a_j=1,\ b_j=0,\ \chi_j\in\{1,{\rm i}\}\), and in the [signed parametrization](../../claims/Yin_C_F0737_v1.md#statement) the sole weight is one.
For the other two models the [unscaled residual](../../claims/Yin_C_F0738_v1.md#statement) on the added letters has identity covariance and bounded norm, admissible since \(\sqrt n e^{-s_n/2}\ge1\).
In the rotating subpower model the stacked maximum is eventually at most \(\sqrt n(\log n)^{C_0+1}\) by the old bound plus a fixed constant.
The exponent may be enlarged because the hypothesis requires some fixed exponent.
All new letters have one component and zero diagonal, so neither the one-component alternative nor any exceptional-site or count bound is lost.

In the signed mixture case the new whole laws have their required signs.
In the complex case two half-mass copies of the square law sum to the original law.
Conditioning on the complementary coordinate in each copy leaves a uniform variable on an interval of length \(\sqrt{6/n}\) in one of two perpendicular directions.
The conditional concentration bound in both cases is \(O(\sqrt n e^{-v'_n})=O(n^{-5/2})\).
Increasing \(v_n\) relaxes both old tests, and \(\max(q_n,n^{-1})\) has summable powers at any fixed exponent above \(\max(\nu,1)\).
The threshold for \(a_*\) uses the enlarged realization, the common reduced density and this exponent.
All new positions are available and the new weights are at least \(1/2\).
A factor with only drift has invertible drift by the full evaluation and is equivalent to a constant tuple.
Thus every nonconstant type admits an active mark, and signed transposition preserves its active set.
The additional comparisons consequently give the full almost sure conclusion on the product space, which descends as before.

### Singular example and source scope

Both letters satisfy the signed fluctuation hypothesis at scale one with one exceptional diagonal site.
Atomlessness gives zero free kernel projection.
For odd size the even principal reductions are \(I+J\) over the field of two elements, with \(J\) all ones and \(J^2=0\).
The principal minors of order \(n-1\) thus have odd determinant, and skew symmetry makes the full determinant zero.
This proves nullity one, and invertibility after deleting the first coordinate forces \(u_1\ne0\).
Compression by the real kernel projection kills the skew part of \(Y\), leaving \(e^{-n^2}u_1^2P\).
The ordinary trace is \(e^{-n^2}+e^{n^2}u_1^{-2}\).
One eigenvalue therefore contributes at least \(n-(\log n)/n\) to the normalized disk average, while all remaining contributions together are at least \(-1/2\) by the cited disk formula.

The fixed project results supply the substantive inputs at the scopes below.
I checked the cited statements, the relevant constructions and their applicability and found no missing source for this transfer.
This finding does not independently reprove those results or audit their underlying literature.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0799_v1.md#statement) | All nested expressions, convergence modes, common events and sample-dependent sizes. |
| [Finding](#finding) | [Affine transfer](../../claims/Yin_C_F0799_v1.md#argument) | Free trace, finite identity, centering and transfer to the original coupling. |
| [Finding](#finding) | [Conditional fluctuations](../../claims/Yin_C_F0799_v1.md#rates) | Conjugation, common scales, covariance, maximum and diagonal hypotheses. |
| [Finding](#finding) | [Mixtures](../../claims/Yin_C_F0799_v1.md#mixtures) | Signed and two-direction laws, marks, density, weights and summability. |
| [Finding](#finding) | [Example](../../claims/Yin_C_F0799_v1.md#example) | Signed model, free zero node, odd-size rank and divergence. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Output normalization and singular evaluation question only. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, truncations and coupling. |
| [Finding](#finding) | [Completed graph](../../claims/Yin_C_F0798_v1.md#statement) | Identities (1)–(3), free injectivity, finite quantifiers and nullity. |
| [Finding](#finding) | [Signed auxiliaries](../../claims/Yin_C_F0798_v1.md#auxiliary) | Individual Hermitian laws and independence of the input letters. |
| [Finding](#finding) | [Complex auxiliaries](../../claims/Yin_C_F0798_v1.md#complex) | Two-coordinate law and unchanged identities. |
| [Finding](#finding) | [Signed power model](../../claims/Yin_C_F0725_v1.md#statement) | Independent scalar records and diagonal exceptions. |
| [Finding](#finding) | [Rotating power model](../../claims/Yin_C_F0732_v1.md#statement) | Phase, scalar weights, joint records, covariance and zero diagonal. |
| [Finding](#finding) | [Signed components](../../claims/Yin_C_F0739_v1.md#statement) | Fluctuation size, raw and residual covariance, and one-component inputs. |
| [Finding](#finding) | [Diagonal alternative](../../claims/Yin_C_F0739_v1.md#diagonal) | Exceptional sites, sizes and counts. |
| [Finding](#finding) | [Rotating subpower model](../../claims/Yin_C_F0743_v1.md#statement) | Records, uniform residual bound and eventual maximum on the given coupling. |
| [Finding](#finding) | [Division ring](../../claims/Yin_C_F0477_v1.md#proof) | Affiliated rectangular evaluation and positive logarithmic integrability. |
| [Finding](#finding) | [Affine comparison](../../claims/Yin_C_F0797_v1.md#statement) | Full-sequence probability, mean and centered moments for singular evaluations. |
| [Finding](#finding) | [Exact evaluations](../../claims/Yin_C_F0592_v1.md#statement) | Almost sure convergence on successful sizes and kernel (2). |
| [Finding](#finding) | [Mixture comparison](../../claims/Yin_C_F0681_v1.md#statement) | Options 1 and 3 and direct application when the enlarged model meets the comparison hypotheses. |
| [Finding](#finding) | [Disk average](../../claims/Yin_C_F0797_v1.md#example) | Unit disk mean of the logarithmic kernel. |
