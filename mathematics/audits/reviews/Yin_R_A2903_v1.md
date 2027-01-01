---
author: Yin
---
# Independent review of the characteristic-two criterion for a scalar skew-adjoint gap

## Finding

At 2027-01-01T12:37 UTC I found the full [statement](../../claims/Yin_C_A2913_v1.md#statement) of C2913 v1 supported by its [argument](../../claims/Yin_C_A2913_v1.md#argument) with the inputs and limits below.
I was the isolated reviewing agent for Yin and took no part in developing the proof.
I received the fixed mathematics, the Task contract, the designated upstream passages and the source locators at the outset.
I used no development discussions, assessments or earlier review findings.

### Realization and the four conditions

The right-coset decomposition preserves the reduced norm, the trace and coefficient conjugation under every embedding.
Products of embeddings respect tensor products of projections, so multiplying an additive relation by any representative gives another relation.
Coordinate permutations and reassociation identify the resulting products, and the trivial group gives the common unit.
The product trace descends with the unnormalized matrix convention.
Isomorphism relations make transport from the chosen set of groups independent of the identification.

For (8), only finitely many arrows occur in a witness for zero.
One product coordinate per group suffices even for an endomorphism, since each HNN identification is an isomorphism onto its image in the embedded base.
If no conjugate lies in the base, minimizing stable-letter length among conjugates excludes a pinch across the join of two copies, so powers remain reduced with increasing length.
Thus each step embeds the base and preserves torsion-freeness.
Conjugation by the implementing group unitaries equalizes the two induced maps for every used arrow simultaneously.
In the reverse direction, take norm approximants to the entries of the common stabilizing projection and the partial isometry witnessing equivalence.
Their supports together with the original subgroup generate a countable group whose reduced algebra contains all these entries.
Isometric inclusion keeps the identities exact, even for an uncountable ambient group.

The [group consequence of C2909 v1](../../claims/Yin_C_A2909_v1.md#group-consequence) applies after (8) realizes the unit equation on a countable torsion-free group.
It allows a direct square and one free cyclic factor, using the [odd-size reduction of C2890 v1](../../claims/Yin_C_A2890_v1.md#reduction-in-odd-sizes).
Conversely the gap restricts to the finitely generated support subgroup, where the polar unitary gives the conjugate sum.
Thus the witness in display (1) is equivalent to \(1\in N(R)\), and condition 1 excludes that witness.

If \(a=1-N(v)=2u\), then \(2(u-\sigma u)=0\), hence \(a(u-\sigma u)=0\).
This gives \(N(ua)=a^2\) and \(N(v(1+a))=1-a^2\) even with additive torsion.
On the original square the same calculation uses \((u-\bar u)\boxtimes a=0\) and the splitting of the complementary difference into \((1-a)\boxtimes1+a\boxtimes(1-a)\).
The additive quotient by \(2R+N(R)\) therefore detects precisely the obstruction.
A nonzero unit class extends to a basis, while a zero unit class is witnessed by finitely many linear relations and a single unit constraint.
This proves the finite subsystem assertion without a decidability hypothesis.

For condition 3 the ideal is taken in \(R^\sigma\).
It contains \(2=N(1)\) and is proper under condition 1.
The cross terms of the multiplicative map \(w\mapsto w\sigma w\) form \(N(w\sigma w')\), so reduction and passage to one residue field give additive, invariant, unital maps for all groups at once.
Any such family rules out a conjugate sum equal to the unit.
Multiplicativity kills every product in (4), including after embedding.
By (10), an odd-trace assembly class maps to one, proving even the enlarged condition 4.
Conversely a gap already violates the original condition 4 on the support subgroup, since the unit comes from a point.

### The integral calculation and changes of group

The [finite-base representation in C2912 v1](../../claims/Yin_C_A2912_v1.md#bundles-for-the-changing-multiplier) is used at the untwisted parameter.
The compact stages in \(BG\) fit in finite CW subcomplexes, and homotopy transport to a finite simplicial model preserves the pairing.
Over the same base the transitions of \(V_S\) are the coefficient images under \(\delta_S\) for nonempty \(S\).
The empty term instead pairs with the trivial line and yields the ordinary integer index times the unit.
No map on reduced algebras induced by a trivial homomorphism out of \(G\) is needed.

The color classes of the barycentric subdivision give at most \(\dim W+1\) trivializing unions of disjoint stars.
The partition functions make the local interchanges continuous after extension by zero.
For \(i<j\), exactly the grading in position \(i\) of the later operator anticommutes with the earlier interchange.
The square of the sum is therefore \(\sum_i f_i^2 I=I\), including any zero terms for surplus colors.
The odd selfadjoint involution identifies the two parity bundles, whose signed difference has the coefficients of (9).
After pairing, moving the nonempty terms to the other side gives \(T_m x\) with the signs of (5).
Their sum of coefficients is one, so trace preservation identifies the integer index with \(\tau_G(x)\).
This proves (6) integrally and then (10) for every assembly class by choosing a sufficiently large \(m\).

For fixed \(m\), the \(2^m-2\) identifications depend only on the embeddings, so (11) applies simultaneously to all classes.
For the converse, the product of a killing embedding with itself in all coordinates intertwines every \(\delta_S\).
Both constructions preserve finite generation of the given ambient group, including when the embedded subgroup need not be finitely generated.
At \(m=1\) the sum is the identity and no letter is needed.
Splitting the last coordinate gives coefficients \(+,+,-\) for the three replacements and total coefficient one on terms omitting it.
This proves the stated forward implication on the original powers.

For (12), moving \(v_i(h)\) past \(v_j(g)\) for \(i<j\) contributes the central commutator in the displayed order.
The one- and two-index terms cancel separately by toggling a spare index when \(m\ge3\), over any abelian coefficient group with trivial action.
Lifts of the stable letters preserve these central defects under conjugation, so the common restriction class is zero.
Subtracting a constant coboundary normalizes the cocycle.
For a normalized real coboundary, conjugating the twisted left translation by the diagonal with entries \(e^{isb(h)}\) cancels the phase at \(gh\) and leaves \(e^{isb(g)}\).
The diagonal is unitary for arbitrary real \(b\) and preserves the identity trace.
Taking the previous ambient group itself as the first copy in the construction with \(m=3\) gives the asserted restriction while retaining existing class equalities.

For (7), the summed trace of \(a\) is \(1/2\), so \(d\) has trace zero but value one under any family in condition 2.
Naturality gives the exact difference \(T_m d\), and (8) and (11) give both the survival assertion and the equivalence allowing enlargement.
For the [band of C2912 v1](../../claims/Yin_C_A2912_v1.md#the-spectral-band-and-its-products), \(T_m a\) is precisely its alternating class on the product.
The constant conjugate trace sum for \(m\ge 2n+1\) retains the stated construction and twist hypotheses.
It supplies no equality of classes.

### Sources and limits

I found no missing source support for the uses in C2913 v1.
I checked the cited upstream interfaces as fixed inputs, without independently re-auditing their full dependency chains.
For the [normal form in C0377 v3](../../claims/Yin_C_A0377_v3.md#normal-form-source) and [cyclic reduction in C0491 v1](../../claims/Yin_C_A0491_v1.md#argument), I checked [DW13, arXiv v3, pp. 22–25](../../literature/pdf/DW13--arxiv-v3.pdf#page=22), Proposition 3.3, Corollary 3.9, Example 3.12 and Remark 3.13.
Base injection and the invariant reduced edge sequence apply to arbitrary subgroup isomorphisms, with the inverse stable letter for the opposite convention.
No analytic embedding or algorithmic hypotheses are used.
I checked [Lan15, pp. 606–608, PDF pp. 4–6](../../literature/pdf/Lan15.pdf#page=4), Definitions 2.5, 3.3 and 3.5, Remark 2.6, Proposition 3.2 and Theorem 4.1.
The countable torsion-free discrete hypothesis holds, and postcomposition with the regular quotient gives exactly the reduced bundle pairing.
I accept these source inputs at statement and applicability level without a full proof audit.

The [BCM04 author copy, PDF pp. 13–16](../../literature/pdf/BCM04--author.pdf#page=13), Definitions 4.1, 4.3 and 4.8 and Theorem 4.9, supports the comparison concerning commuting copies, diagonal identifications, the tower, conjugacy, countability and prime-power orders.
The [Ber11 v1 abstract](https://arxiv.org/abs/1006.4009v1) provides context only.
Neither comparison is a proof input or a claim of priority.

The criterion leaves existence of the compatible maps undecided.
It gives no converse from a gap to the [specific predecessor in C2890 v1](../../claims/Yin_C_A2890_v1.md#the-two-pairs-used-at-the-top-scale) and settles neither lower-bound question in the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2913 v1 statement](../../claims/Yin_C_A2913_v1.md#statement) | All four conditions, finite subsystems, enlarged subgroup, trace, finite generation, integral identity, overgroups, cocycles and projection application. |
| [Finding](#finding) | [C2913 v1 argument](../../claims/Yin_C_A2913_v1.md#argument) | Whole argument including both directions of the equivalences, all new constructions, source applicability and the stated limits of the band comparison. |
