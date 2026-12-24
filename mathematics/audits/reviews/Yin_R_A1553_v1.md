---
author: Yin
---
# Finite rank tests and fixed logarithmic tests on arbitrary marked groups

## Finding

At 2026-12-24T06:12 UTC I independently checked the full statement and argument of [C1593 v1 as submitted](../../claims/Yin_C_A1593_v1.md#decision-initial) for Yin.
I had no role in developing the proof.
I used an isolated context with the fixed proposal, its mathematical prerequisites and the applicable rules, without development discussions, defenses or prior findings on this proposal.
I find the argument sufficient, with eventual exact agreement on the used rank lists for every fixed accuracy in **both** sequence assertions.

In the first space the scalar kernel alternatives detect zero after taking standard rank, since \(e\) is infinitesimal.
For a shortest dependence in that quotient, right translation leaves a nontrivial tuple containing the identity.
Its degrees split the relation into at least two classes.
Factoring a representative word on the right in each class leaves coefficients with lifts over kernel expressions and degree-zero tuple words.
The retained degree inequality survives standard parts and forces every such coefficient to have zero real rank.
This contradicts minimality by faithfulness in the quotient.
Thus the crossed product embeds where the compression argument needs it.
Normalized compression in a minimal corner still has positive denominator, and each stabilizer is locally indicable.
Consequently the subgroup maximality and uniqueness argument of C1588 applies there.
Reassembly gives the scalar gap in the standard quotient and makes the zero tests constant on each fiber of the retained data.

In the second space an expression has zero standard rank exactly when its rank is bounded by an integer multiple of \(h\), by the whole-group alternatives and infinitesimality of \(h\).
The ordered quotient therefore uses the same ring.
In particular degree independence over the division ring generated on the degree kernel survives, and the circle comparisons apply to projection lifts with zero inversion defects in this quotient.
This supplies the subring implication for the logarithmic estimate and the same rank formulas throughout a fiber.
Neither argument needs a quantitative estimate at distinct labels.

The finite extraction fixes the second-space requirements and hence the finite list of scalar expressions whose small ranks must be controlled.
The first-space selection determines a sublist by kernel comparisons and word equalities alone.
For this sublist the rank of the sum of squares is bounded above by the sum of ranks and below by their maximum, also for the empty choice with value zero.
One output row of its graph realizes this rank \(q\).
The maximum of \(e\) and those ranks supplies the required \(h\le e+q\).
Refining the first-space bounds to \(\xi/(1+|\mathcal E|)\) for the original list \(\mathcal E\) gives \(q<\xi\) without changing the possible pairs or logarithmic tests.
Dropping the label inequalities preserves the enumeration of finite forbidden patterns and the finite searches.

For all these finite checks together, stabilization in C1591 supplies \(j\le l\) from the flags.
Every valid word is included in \(L_j\subseteq L_l\).
The cyclic map for a nontrivial tuple kills \(P_j\), so the coefficient and projection lifts belong to its degree-zero algebra.
The original trace gives the degree separation, compression, graph and circle comparisons at every finite depth without a scalar gap on the whole group.
Trivial tuples require only zero degrees.
Restriction to \(P_l\) preserves the ranks and spectral laws of the used tests.

Under (2), a tested nonnegative rank difference below \(\delta\) is at most \(2\beta\), since \(2\beta\le2\alpha<1/D-\delta\).
This works also for \(D=1\) and \(\delta=3/4\).
The rank error from the grid is at most \((2C_0+M)\beta+C_0q<2\eta/3\), and the coefficient of the logarithmic loss is at most \(2C_0\beta+C_0q\).
Enlarging the valid sum only increases the bound.
The rearrangement identity allows a split atom and covers \(r(X)\le\eta\).
For \(\eta\le\sigma\) the selected increment must vanish because \(q<\xi<\sigma\).
This gives both \(C\beta\) bounds, including when no pair has positive increment.
At \(\beta=0\) the selections need only flags and exact comparisons, monotone convergence gives infinite depth, and for \(D=1\) zero defects give actual units and equality of the entry formulas by faithfulness.

In either sequence assertion a positive lower bound for \(\sigma\) along a subsequence permits one fixed rational accuracy there.
Eventual grid agreement then gives (4) at its computed radius and all depths, contradicting the respective failure.
Thus \(\sigma\to0\), and below one a fixed pair attains the positive minimum along a further subsequence by finiteness.
For its added row \(a\), the old right support is orthogonal to that of \(a(I-Y^\dagger Y)\).
The latter has the trace of the scalar left support, a fixed regular expression regardless of torsion.

I found no missing source at the invoked interfaces.
In particular the [Hughes-free condition](../literature/JZLA20/Yin_U001.md#hughes-free) and [Theorem 5.2 on pp. 29–30](../literature/JZLA20/Yin_U001.md#key-induction) apply to the generated division rings by the cyclic substitution argument of C1588 on every subgroup.
I used the existing source inspection and the cited project results at their indicated scopes, without a new audit of the original external proof or a Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1593_v1.md#statement) | All quantifiers, fixed lists and accuracy-dependent tests, trimming, exact bounds and formulas, and both sequence conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1593_v1.md#argument) | Both modified spaces, finite selection and realization, errors, exactness and the scalar projection. |
| [Finding](#finding) | [C1587](../../claims/Yin_C_A1587_v1.md#decision-reviewed-linear-loss) | Ordered rank and cost comparisons, projection lifts, finite selection, graph tests and trimming. |
| [Finding](#finding) | [C1588](../../claims/Yin_C_A1588_v1.md#decision-reviewed-fixed-logarithmic-tests) | Maximality and uniqueness, zero tests, the ordered quotient and one-row extraction with fixed choices. |
| [Finding](#finding) | [C1591](../../claims/Yin_C_A1591_v1.md#decision-reviewed-central-word-ball) | Flagged words, shortest dependence and simultaneous finite realization of labels and degrees. |
| [Finding](#finding) | [C1592](../../claims/Yin_C_A1592_v1.md#decision-reviewed-bounded-subgroups) | Realization of arithmetic, rank, graph, compression and circle comparisons on the identity summand. |
| [Finding](#finding) | [C1590](../../claims/Yin_C_A1590_v1.md#decision-reviewed-conditional-comparisons) | Support formula for one appended row with the ordinary trace. |
