---
author: Yin
---
# Interval restrictions and leading terms for Conradian orders

## Finding

At 2026-12-23T17:39 UTC I independently checked the full [C1451 proposal](../../claims/Yin_C_A1451_v1.md#decision-initial) for Yin.
I find the statement proved, including the assertions for arbitrary cuts, all input labels and the variation of the order.
I worked in isolation from proof development, with the fixed proposal, its invoked mathematical inputs and the governing rules.
I saw no proposer discussion, defense or earlier review of this argument.
I flagged a reversed placement of a unit in the restatement of the cited subgroup restriction lemma and verified the corrected formula against that lemma.

### Orders and representation

The largest proper convex subgroup exists in the nontrivial finitely generated case because a chain whose union contained every generator would contain them all at one stage.
The archimedean quotient gives the required character after negation.
In the converse direction the two positive generators have nonnegative images, at least one positive, so the image of \(ab\) is strictly less than that of \((ba)^2\).
These steps use [Gräter, arXiv:1910.07021v1, p. 3](../../literature/pdf/Gra20.pdf#page=3), Theorem 2.3, Definition 2.5 and Proposition 2.6.
The finitely generated nonzero image has a cyclic quotient of infinite order.
This supplies local indicability for both Gräter and [JZLA20, Corollaries 6.2–6.3](../literature/JZLA20/Yin_U001.md#atiyah-proof), including the actual division closure for subfields of \(\mathbb C\) without a conjugation hypothesis.

I checked [Gra20 U001](../literature/Gra20/Yin_U001.md#gra20-u001) against the original at the level of statements, conventions and applicability.
Normality allows a lift to move a coefficient across it by conjugation, so the independence in [Definition 5.1](../../literature/pdf/Gra20.pdf#page=13) passes to the opposite ring.
With the ordinary group basis, [Corollary 8.3](../../literature/pdf/Gra20.pdf#page=30) gives the order freeness required by [Theorem 8.1](../../literature/pdf/Gra20.pdf#page=29), including the resulting independence for distinct cosets in [Definition 5.3](../../literature/pdf/Gra20.pdf#page=14).
The [left action](../../literature/pdf/Gra20.pdf#page=27) becomes right translation, and the [identification on p. 40](../../literature/pdf/Gra20.pdf#page=40) uses the automorphisms in [Lemma 8.6(5)](../../literature/pdf/Gra20.pdf#page=32).
By [Definition 7.2](../../literature/pdf/Gra20.pdf#page=24), equal leading labels have equal output labels and strict comparisons are preserved in both directions.
Reversing the order converts minima to maxima, and surjectivity gives a bijection of labels.
The cited sources support all these uses.
I accept the external inputs at their stated scopes without re-auditing the source proofs.

The transported order on \(H\) compares \(xgx^{-1}\) and \(xhx^{-1}\) by right invariance.
Thus it inherits the character condition.
Translation intertwines the polynomial actions, and uniqueness of solutions for invertible operators extends this to rational expressions on each coset.
The projections commute with rational operations, which justifies taking degree slices even for an input meeting infinitely many cosets.

### Expansion and descent

In the crossed product the two unknown right factors give \(2|F|\) right coordinates over \(D_K\).
For the union \(S\) of the two supports there are at most \(|F+S|\) equations, and \(|F+S|/|F|\) tends to one as the box grows.
This verifies the right version of the [fraction argument in C1439](../../claims/Yin_C_A1439_v1.md#fractions-and-formal-identities-on-a-finite-list).
The domain property and generation give the full division ring of fractions.
The support condition in (5) gives a strict negative gap after normalizing the leading term, even for dense \(\Gamma\).
For an input with degrees bounded by \(M\), output degrees at least \(b\) use only shifts at least \(b-M\).
Only finitely many such shifts occur, so the output degrees above this bound lie in finitely many translates of the reverse well-ordered input degrees.
For two operators the upper bound on either shift bounds the other from below at each output degree.
This justifies composition, agreement on fractions and (6), since the top homogeneous operator is invertible.

The tree rules of [C1431](../../claims/Yin_C_A1431_v1.md#trees-and-finite-sets-of-labels) apply to the given expressions with all formal labels retained.
After distribution every factor of a word has one child, so a strict decrease in a factor strictly lowers its largest child.
The finite sum at a fixed degree preserves this strict bound.
For the inverse of an operand with several formal degrees, the inverse of its top term has twice iterated largest child strictly below the operand tree.
The same bound for the other factors survives all products and sums by the maximum rule.
The gap in (5) ensures finiteness at each degree, which is the extra point needed to apply [the coefficient descent](../../claims/Yin_C_A1431_v1.md#complexity-of-a-homogeneous-term) beyond cyclic degrees.

In (7) the shifted threshold on each factor makes every product containing a remainder have degree strictly below \(b\).
When the threshold exceeds the top degree one keeps the entire factor, so cancellations cannot invalidate the upper bounds used for the other factors.
For \(u=h+W\), writing \(z=-h^{-1}W\) gives \(u^{-1}=h^{-1}+zu^{-1}\) with the indicated order of multiplication.
The finite decomposition of \(W\) at \(\deg h\) makes every word in \(z\) have uniformly negative degree.
Thus the last term \(z^k u^{-1}\) uses the inverse itself only as an allowed smaller factor.
For the earlier terms the identity \(W=u-h\) uses only decompositions already available.
This separates induction on operations for (7) from induction on the tree for (2) and (3).

### Cuts and finite expressions

With \(w\in F(B)\), the corrected decomposition \((Aw)(w^{-1}B)\) has labels in \(H\) since \(aw\in H\) and \(w^{-1}b=(aw)^{-1}(ab)\in H\) for \(a\in F(A)\), \(b\in F(B)\).
Normalization preserves the tree and puts \(1\) among the generators.
The scalar case is immediate, and otherwise every nonzero homogeneous term has smaller tree because some generator has nonzero degree.
A proper upper segment has a lower degree bound even without a least point.
Its upward closure in the ambient group restricts back to it, so induction applies to the finitely many relevant terms.
Differences of nested upper segments give all intervals, and invertibility of a nonzero difference gives uniqueness.

The finite rules induce the claimed scalar maps on the quotients by strictly lower supports.
The inverse rule uses the inverse label bijection and the reciprocal scalar on these quotients.
A single inverse between monomials reduces to its operand at the preimage label.
In the remaining nonmonomial cases all distributed factors have smaller trees.
At the top threshold (7) retains one nonzero homogeneous term, and every remaining word ends strictly below its leading label by (6).
Widening therefore adds only zero coefficients.
The zero element and strict bounds follow directly from the rules.

Each expression uses finitely many inequalities, and its identity in \(D\) persists across orders.
The exponent two criterion makes the allowed orders closed in the compact comparison space.
Local constancy therefore gives finite range, and transport by \(g\mapsto xg\) gives exactly the label \(x^{-1}m_d(x)\) with unchanged coefficient in (4).
The earlier bi-order result is comparative only.
This review covers the Claim and its cited interfaces, with no conclusion about an algorithm for equality or completion of a broader Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1451_v1.md#statement) | All field and order hypotheses, the actual complex subfield case, cuts, finite rules and both finiteness conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1451_v1.md#argument) | Whole argument through (7), the subgroup restriction, both inductions and compactness. |
| [Finding](#finding) | [Gra20 U001](../literature/Gra20/Yin_U001.md#gra20-u001) | Conradian criterion, opposite action, strong Hughes-freeness and leading labels checked against arXiv v1. |
| [Finding](#finding) | [JZLA20 U001](../literature/JZLA20/Yin_U001.md#atiyah-proof) | Applicability of the actual Hughes-free division closure for every complex subfield. |
| [Finding](#finding) | [C1431](../../claims/Yin_C_A1431_v1.md#decision-reviewed-positive-tor) | Formal trees, subgroup restriction and homogeneous descent at the invoked scope. |
| [Finding](#finding) | [C1439](../../claims/Yin_C_A1439_v1.md#decision-reviewed-corner-tables) | Finite box dimension count and passage to right fractions. |
| [Finding](#finding) | [C521](../../claims/Yin_C_A0521_v1.md#decision-reviewed-ordered-tables) | Comparison with the earlier bi-order statement on truncations and leading terms. |
