---
author: Yin
---

# Independent review of partial leading coefficients and uniqueness of the division ring

## Finding

At 2026-12-24T05:06 UTC I independently checked the full statement and argument of [C1581 v1 at its initial decision](../../claims/Yin_C_A1581_v1.md#decision-initial) for Yin.
I had no role in developing the proof.
I read the fixed proposal and then its mathematical inputs in isolation, without development discussions, defenses or prior findings on the proposal.
The proof establishes the circle action examples, the extension criterion under the stated local hypotheses and uniqueness under subgroup maximality alone.
I found no gap requiring correction.

### Realization and change of scale

For the circle action the difference of two formally successful expressions is still formally successful.
The rank identity and faithfulness in C1578 therefore identify the two equality tests, so the Laurent series depends only on the actual value.
An invertible initial coefficient permits the extra formal inversion, which C1578 transfers back to the subring of actual values.
The fixed corner has its own identity and faithful finite trace.
Under a unital tracial inclusion the support projections of an affiliated operator are preserved, so invertibility in the larger ring suffices for the inverse in the smaller one.

For the local data the product rule on homogeneous units forces additivity of their degrees.
The largest absolute generator \(q\) bounds every element of \(\Gamma\) up to an integer multiple.
For each \(n\), bracketing \(n\gamma\) between successive multiples of \(q\) bounds the supremum within an interval of length \(1/n\), by cross multiplication.
Adding the bounds proves additivity, and \(\lambda(q)=1\) ensures strict rank descent.
Restriction can leave an infinitely generated subgroup, but its degree image remains finitely generated and the coefficient division ring for independence can only shrink.
At rank zero the threshold equality is excluded, so all cancellations needed there are covered by the smaller trees.

### The finite calculation

In C1578 the passage to real degrees clears left denominators over the kernel of the real scale.
The dimension count needs only a free abelian degree group of finite rank and an embedded crossed product, both supplied here by the ordered image and independence.
After a shift to the kernel, C1431 preserves the written tree and translates the label set.
Restoring the unit translates the first coefficient expression back as well, so for a single real degree \(s\) its order \(\gamma\) satisfies \(\lambda(\gamma)=s\).

I checked that the strict tree estimates precede every deletion of a zero coefficient.
For an inverse with several real degrees the first term of its operand has a strictly smaller tree, giving the strict bound after two tree logarithms.
For a word the decrease in a factor with one child strictly decreases the largest child of the product, even after summing contributions at a degree.
An unchanged sum would require all its words to contribute intact at that degree.
Thus each needed zero test is below the threshold, and the single-degree case for new coefficients uses the smaller abelian rank regardless of inverse nesting.

In the notation of the proof \(b_0(V)=c_0(V)(1+x)\), so the remainder has the stated order of factors \((-x)^j b_0(V)^{-1}\).
If \(v(x)\ge\delta\in\Gamma\) with \(\lambda(\delta)>0\), the order of the remainder is at least \(j\delta-v(c_0(V))\).
These lower bounds suffice even for zero products and for actual orders outside \(\Gamma\).
Only the bounds are compared on the real scale, and a finite minimum keeps the strict margin.
Consequently higher terms cannot alter the first coefficient, with no inference of exact zero at the threshold from arbitrarily high order bounds.

### Extension and uniqueness

After shifting the support to contain the identity, its image generates the nonzero degree group whenever the support has more than one label.
Every nonempty partial sum of the least-degree terms is a unit by induction on support, excluding cancellation of its first coefficient.
For the second hypothesis of C1580, smaller inverse operands first give successful evaluation, so the conditional zero test applies exactly when needed.
Restriction stays inside the chosen subgroup, and the shifted label set either reduces the calculation to \(F\) or supplies the two degrees required by (1).
This verifies both hypotheses without requiring agreement of leading data across subgroups.

The Ore base applies since each subgroup crossed product embeds in a division ring, and finite expressions pass through directed unions.
At each incidence the vertex identification commutes with transport from the edge division ring because the two compositions agree on its generating crossed product.
The common semifir of C1580 thus maps compatibly to both division rings.
Every factorization there bounds both matrix ranks from above, and maximality makes each equal to the pulled back inner rank.
For an operand with an invertible pivot of size \(k\), its border has rank \(k\) or \(k+1\) according as the operand is zero or nonzero.
Successive application in both directions and then to differences identifies the generated division rings uniquely.
This comparison uses no leading data.

### Source scope

I checked the cited interfaces below, including the recorded [tree rules](../literature/JZLA20/Yin_U001.md#rational-complexity), [amenable domain hypothesis](../literature/Lin06/Yin_U001.md#amenable-domain-localization) and [semifir permanence](../literature/FSP26/Yin_U001.md#normal-form-and-semifir-chain).
I found no missing source input in the adaptation.
I used the established prerequisite results at those scopes without a fresh audit of their underlying publications or any Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1581 statement](../../claims/Yin_C_A1581_v1.md#statement) | All leading rules, action and corner examples, larger ambient ring, local degree hypotheses, extension and uniqueness. |
| [Finding](#finding) | [C1581 argument](../../claims/Yin_C_A1581_v1.md#argument) | Entire proof including the two inductions, finite remainder estimates, application of the extension criterion and comparison without leading data. |
| [Finding](#finding) | [C1578](../../claims/Yin_C_A1578_v1.md#decision-reviewed-moving-leading-terms) | Actual and formal equality via (1), real expansion, single-degree reduction and pre-cancellation tree bounds in (4). |
| [Finding](#finding) | [C1431](../../claims/Yin_C_A1431_v1.md#trees-and-finite-sets-of-labels) | Tree operations, label sets and restriction with homogeneous factors. |
| [Finding](#finding) | [C1579](../../claims/Yin_C_A1579_v1.md#decision-reviewed-upper-bound-transfer) | Tree induction from exact zeros and the shift to a subgroup generated by labels. |
| [Finding](#finding) | [C1580](../../claims/Yin_C_A1580_v1.md#decision-reviewed-tree-evaluations) | Hierarchy, extension hypotheses, compatible maps through the graph ring and normalized inner rank. |
| [Finding](#finding) | [C814](../../claims/Yin_C_A0814_v1.md#realizing-full-matrices-by-units) | Pivot presentations and bordered rank test for a scalar expression. |
