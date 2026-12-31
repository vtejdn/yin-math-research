---
author: Yin
---

# Ordered rank comparison on covers and exact ranks in moving corners

## Finding

At 2026-12-31T23:15 UTC an isolated agent for Yin independently checked the full statement and argument of C2842 v1.
The reviewer took no part in developing the proof and received the fixed mathematics, the indicated inputs below and the Task contract without prior findings or development discussion.
The argument establishes the ordered upper bound and both applications with the stated hypotheses.
Equality in the ordered space is obtained separately in the extension and moving group arguments.

For a bounded value \(x\) with real cut \(t\), any rationals \(a<t<b\) give \(a\theta\le x<b\theta\).
Adding such brackets gives additivity of the cut, and inclusion of the lower sets gives monotonicity.
For each fixed product the finite list of label pairs suffices to preserve it eventually, since the pullback also preserves the action and twists.
The other block operations commute with the lifts.
Thus each free ultrafilter on the cover sequence gives a single normalized real rank on all matrices, dominating \(r\) by (2).
Maximality forces equality for every such ultrafilter.
For a fixed matrix the range of possible lifted ranks is a finite set of integers, so the common limit belongs to that set and an infinite exceptional set could support a free ultrafilter contradicting equality.
Intersecting the resulting tail with the tail in (2) gives the ordered inequality in (3), including when the rank is zero.

For a rational expression successful in both rings, the block presentation \(A+UK^{-1}V\) in C814 works with a common pivot \(K\) invertible in both.
In particular, at an inverse step the new pivot
\[
                \begin{pmatrix} K&V\\-U&A\end{pmatrix}
\]
is invertible in both rings by elimination, and the lower right block of its inverse represents the inverse expression.
This verifies the use of the presentation without any inference that full rank in the target implies invertibility.
If the expression vanishes in \(D\), the bordered rank in \(D\) is the pivot size \(k\), whereas the ordered rank is \(k\theta\) plus the rank of the target value.
The bound and faithfulness force that value to vanish.
Subtraction therefore compares two successful evaluations before the existence of all evaluations has been proved.

In the induction of C1586 the proper inverse operands first give success of the original expression.
Translation and restriction preserve the tree bound, and the translated labels contain the identity and generate the restricted subgroup.
For a nontrivial subgroup its nonzero degree map therefore sees two degrees, so the center has a strictly smaller representative.
At each inversion in the calculation both nonzero inputs have smaller representatives, and equality of successful evaluations identifies the values already computed with their unit images.
This also identifies the final center with a unit.
The assumed implication gives a unit boundary, and undoing the translation preserves invertibility.
For the trivial subgroup a nonzero coefficient suffices.
This uses only the induction in C1586 after preservation of rational zeros has been established.
Evaluation on the generated division ring is now well defined and unique, with nonzero identity, and elimination gives the asserted equality of ranks.
Composition with the stipulated quotient map agrees with the inclusion on the generators and hence throughout \(D\).

For each fixed matrix, restricting to \(F*P\) preserves the site ranks and their real limit, with maximality supplied by C1579 on that restriction.
Rational numbers strictly below and above this limit bound the site ranks on sets in \(\omega\), so the real cut of the ultrapower rank is precisely the rank in the quotient.
The word representatives give genuine sections by surjectivity on the marks, and each required product follows from a single eventual word identity.
At fixed \(j\) the enlarged kernel is \(G_i\times\{1\}\), so every original corner coefficient is allowed there, whatever its original quotient label.
Tensoring it with the regular unitary of \(v\) gives precisely the new quotient label \(v\).
The pullback multiplication and equality on sets in \(\omega\) give the ring map, and \(p_i\otimes 1\) preserves the trace and its positive limiting value.
The normalized corner trace on the enlarged algebra is the product of the original normalized corner trace and the regular trace.
Thus C2836 and C1579 apply to the constant copy of \(V_j\), giving integral rank and exact site equality for each lifted matrix.
Erasing the second coordinate by C2840 (1) bounds the original site rank from above by this lifted rank, with the same matrix trace convention.
Only finitely many site equalities are needed at fixed \(j,X\).
The ordered comparison therefore holds in the ultrapower without a common set of sites for different covers.
Applying (3) gives C1579 condition 1 for each original matrix, and its equivalence and conditional logarithmic conclusion apply.

The finite systems in C2838 meet both cover hypotheses by C2840 and C2836.
Taking words for subgroup generators restricts the cover maps onto that subgroup and transports each fixed identity test.
Subgroup closure of \(\mathcal C\) and trace restriction for C2840 (1) suffice.

The cited project inputs cover the uses checked here, including the block calculation above.
Their underlying proofs and external source histories were taken as given.
This finding concerns C2842 alone and establishes no general lower bound or completion of A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2842 statement](../../claims/Yin_C_A2842_v1.md#statement) | All ordered, extension and moving group assertions with their hypotheses. |
| [Finding](#finding) | [C2842 argument](../../claims/Yin_C_A2842_v1.md#argument) | Entire proof and all applications of the given inputs. |
| [Finding](#finding) | [C814 statement](../../claims/Yin_C_A0814_v1.md#statement) | Rank convention and comparison on all rectangular matrices. |
| [Finding](#finding) | [C814 block presentation](../../claims/Yin_C_A0814_v1.md#realizing-full-matrices-by-units) | Common bordered presentations and elimination. |
| [Finding](#finding) | [C1586 statement](../../claims/Yin_C_A1586_v1.md#statement) | Degree assumptions, smaller representatives and calculation implication. |
| [Finding](#finding) | [C1586 induction](../../claims/Yin_C_A1586_v1.md#obtaining-inverses) | Passage from preserved rational zeros to unit values. |
| [Finding](#finding) | [C1579 statement](../../claims/Yin_C_A1579_v1.md#statement) | Moving corners, maximality, four equivalent conditions and logarithm hypotheses. |
| [Finding](#finding) | [C2836 statement](../../claims/Yin_C_A2836_v1.md#statement) | Class inclusions, subgroup closure and moving group consequence. |
| [Finding](#finding) | [C2840 comparison](../../claims/Yin_C_A2840_v1.md#comparing-with-an-independent-group-coordinate) | Affiliated coefficients and finite systems of embeddings. |
| [Finding](#finding) | [C2840 restriction](../../claims/Yin_C_A2840_v1.md#erasing-a-coordinate-with-arbitrary-coefficients) | Subgroup inheritance of (1) alone. |
| [Finding](#finding) | [C2838 limits](../../claims/Yin_C_A2838_v1.md#products-and-marked-limits) | Marked covers by finite systems ending in the trivial group. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Scope comparison only. |
