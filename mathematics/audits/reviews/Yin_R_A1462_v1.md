---
author: Yin
---
# Three terms under local hypotheses on two-generator subgroups

## Finding

At 2026-12-23T23:30 UTC I independently checked the full statement and argument of [C1503 at its initial decision](../../claims/Yin_C_A1503_v1.md#decision-initial) for Yin.
I had no role in developing the proof.
I read the submission first and then its mathematical prerequisites at the invoked scope, without development discussions, defenses or prior findings on the submission.
The argument passes conditional on [C1502 as stated](../../claims/Yin_C_A1502_v1.md#statement).
Its initial decision is open, and I did not review its proof.

For the locally indicable example, put \(P=G\cap J\).
The injection \(P\backslash G\to J\backslash Q\) bounds the index by five, and \(G\) is infinite by torsion-freeness.
Choose representatives for \(P\backslash G\), with \(\overline{1}=1\), and write \(\bar g\) for the representative of \(Pg\).
As \(u\) ranges over the representatives and \(a\) over generators of \(G\) and their inverses, the finitely many \(u a\overline{ua}^{-1}\) generate \(P\) by telescoping along words representing elements of \(P\).
Thus local indicability applies to a nontrivial finitely generated subgroup.
Subgroups and directed unions preserve each two-generator test.
In an extension a finite-order element projects trivially and then vanishes in the kernel.
For a nontrivial image of the tested subgroup, the inverse image of the witnessing subgroup gives the same coset action or the same index with a nonzero pulled-back character.
The trivial image is covered by the kernel hypothesis.

Writing \(S F=(S a^{-1})(aF)\) for \(a\in S\) preserves multiplicities.
The normalized degrees preserve each right coset of their generated subgroup under left multiplication, so a failed finite witness restricts to any nonempty piece.
The corresponding unitary right translation and subgroup restriction preserve the regular singular laws, including the mass at zero.
With at least two distinct cosets among three labels, one extreme has a single label \(q\).
Even at tied maximal columns the \(q\) edges have distinct targets by cancellation, while every other edge ends below that level.
On the lifted sites the comparison is unchanged by simultaneous right translation or by varying a displacement within its \(K\)-coset.
Thus (5) of C1425 retains the entire invertible \(q\) block.
Its regularized inequality gives the required comparison since \(L_t(X)=r\log t+\Phi_X(t^{-2})/2\) for square blocks of size \(r\).

The exclusions in C1501 are exactly the inputs allowed by C1502 after the specified renumbering and right normalization.
This second normalization preserves the generated subgroup since one original label is \(1\).
The replacement has distinct degrees, so the local hypothesis applies again after restriction.
Each failure of uniqueness would yield another nonempty witness of at most a quarter of the size.
Inverting both sets exchanges sides, and a single contributing pair has nonzero coefficient in a crossed product over a division ring in every characteristic.
A positive kernel dimension \(\delta\) would grow to at least \(5^j\delta\) while bounded by \(r\), since neither terminal comparison permits a kernel.
For a square affiliated operator the polar isometry at zero kernel is unitary by finiteness, giving affiliated invertibility.

Normality of \(K\) preserves the coefficient algebra under conjugation, and conjugation preserves its trace.
Products of the given logarithmic units and their inverses therefore remain logarithmic units at every stage.
Dividing each comparison by the accumulated cover degree gives (2) with the same \(t\) throughout.
A terminal comparison has \(L_t\ge\ell\ge m_j\).
Otherwise \(L_t(T_j)\ge r\log t\) and \(m_j\le 3^j s_0\).
For \(0<t\le1\) the resulting numerator bound is nonpositive, so replacing \(D_j\) by \(5^j\) gives a lower bound tending to zero.
Only after this limit does \(t\) decrease to zero, with the integrable upper bound at \(t=1\) supplied by logarithmic ring closure under addition.
This counts the whole spectrum and gives the scalar example since every nonzero Gaussian integer has modulus at least one.
The proof allows an infinite sequence without needing to exhibit one.
The introductory phrase “need not terminate” would require separate evidence if intended to assert existence of such a sequence.

The cited project inputs cover the invoked comparisons and logarithmic ring properties at the stated scope.
I found no further source dependency in the deduction.
This finding covers their application only and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1503 statement](../../claims/Yin_C_A1503_v1.md#statement) | Both hypotheses, inclusion and closure, both product orders, annihilators, block assertions and scalar specializations. |
| [Finding](#finding) | [C1503 argument](../../claims/Yin_C_A1503_v1.md#argument) | Whole deduction including finite witnesses, rank growth and both limits conditional on the C1502 statement. |
| [Finding](#finding) | [C1501](../../claims/Yin_C_A1501_v1.md#decision-reviewed-small-covers) | Terminal conclusions and the four exceptional inputs with their normalization. |
| [Finding](#finding) | [C1502](../../claims/Yin_C_A1502_v1.md#decision-initial) | Statement only as premise, including distinct degrees, restriction, (1) and (2). |
| [Finding](#finding) | [C1425](../../claims/Yin_C_A1425_v1.md#decision-reviewed-ordered-cosets) | Applicability of the affiliated level comparison (5) to the lifted block sites. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Units in the logarithmic matrix ring, ring closure and subgroup trace convention. |
