---
author: Yin
---
# Extreme cosets for a product of binomials and the cyclic trinomial bound

## Finding

At 2026-12-23T22:28 UTC a separate agent for Yin independently checked the full [C1491 v2 proposal](../../claims/Yin_C_A1491_v2.md#decision-initial) dated 2026-12-23T22:26 UTC.
The reviewer took part in neither the proof nor its repair.
The supplied v2 text itself identified the earlier issue, cited R1449 and gave the counterexample.
The reviewer read v2, compared the v1 statement and argument, and checked the mathematical prerequisites at the scopes below without consulting a separate review, development discussion or author defense.

**The corrected statement and proof pass, including the counterexample to the stronger choice in v1.**
In the infinite cyclic example the order is \(1<t<t^2\).
The minimum of the two product labels would give \(\log 2\), yet \((1+t)^2\) has logarithm zero.
Reversing the order to put \(t\) above \(t^2\) puts it below the constant.
Including \(K\) leaves \(t^2\) as the sole eligible extreme, with bound zero.

For general products, a common suffix \(s\) puts all prefixes of its complementary length in \(Hs^{-1}\).
Replacing a fiber representative \(g\) by \(h_0g\) changes the coordinate \(Kh\) to \(Khh_0^{-1}\), preserving order.
Using \(gz\) in the next fiber shows that appending the same letter \(z\) preserves strict inequalities and ties.
Every losing prefix therefore loses after either extension against a maximizing prefix with that extension.
All maximizing prefixes have precisely the same winning letters, which proves the Cartesian product assertion by induction.
Reversal preserves these comparisons in the reversed orders.
The chosen maximum now lies strictly above \(K\), so the retained product excludes the constant even when some other words represent the identity.
The choice also works for \(\alpha=0\).

For a binomial the relative unitary has Haar law since torsion freedom makes every nonconstant Fourier coefficient vanish.
After removal of the larger modulus and a phase rotation, the power series has zero real mean for \(r<1\).
For \(1/2\le r\le 1\) the modulus \(|1+r e^{it}|\) lies between \(|1+e^{it}|/\sqrt{2}\) and \(2\), and the logarithm of the lower bound is integrable near \(\pi\).
This verifies the equal-modulus case as well.
The retained product thus has finite ordinary logarithm equal to the sum of the logarithms of the largest retained moduli, even if some word coefficients cancel.
Right multiplication by a group unit conjugates the squared modulus, and the subgroup representation on right cosets gives identical trace laws.
Consequently the translated product is a logarithmic unit over \(K\).
The scalar comparison applies inside \(H\) with complex coefficients, including parallel occurrences, and requires no normality of \(K\).
It proves the improved bound and hence (1).

For the cyclic quotient the stabilizer of a moved point is proper and the orbit gives \(K\backslash H\) a right invariant total order.
Inserting the residue representatives gives the identity or \(x^d\) at forward \(x\)-steps and the stated \(y\)-generators at forward \(y\)-steps.
Backward steps invert the corresponding forward factors.
For \(i<d-1\) the positive word \(x^iyx^{d-1-i}\) needs the right factor \(x^{-d}\), and for \(i=d-1\) it already gives the generator.
This proves generation even for \(d=1\), so at least one product escapes \(K\).
Conjugation by the character unitary multiplies both left shifts by \(\omega\) and preserves the trace law.
The polynomial product has constant \(a^d\) and term \((-1)^{d+1}L^d\).
Its logarithm is bounded below by \(d\log\min(|b|,|c|)\) and equals \(d\) times the common factor logarithm.
This proves (2), including finiteness, and the same unitary and subgroup invariances justify normalization of the labels.
Faithfulness of the trace excludes a nonzero kernel, and nonzero integral coefficients have modulus at least one.

**Source scope.**
The two cited interfaces suffice.
In [C1425](../../claims/Yin_C_A1425_v1.md#levels-and-ordered-cosets) the scalar levels \(Ku\) and \(Kg_0u\) select exactly the largest coset by [equal-level deletion](../../claims/Yin_C_A1418_v1.md#keeping-only-terms-at-equal-levels).
The retained unit has rank one, forcing equal ranks and allowing comparison of ordinary logarithms.
The [C513 logarithmic ring](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) uses [HS07, Lemma 2.3 and Propositions 2.5–2.6](../literature/HS07/Yin_U001.md#affiliated-logarithms) with the kernel counted and the finite tracial state required here.
All polynomial factors are bounded and multiplicativity allows zero determinant before finiteness is deduced.
No further source obligation was identified for this argument.
This inspection uses those established inputs without a fresh audit of the original external proofs or a review of Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1491_v2.md#statement) | Both bounds, corrected extreme choice, normalization, injectivity and integral consequence. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1491_v2.md#argument) | Whole proof, including ties, reversed orders, the cyclic quotient and the v1 counterexample. |
| [Finding](#finding) | [Earlier statement](../../claims/Yin_C_A1491_v1.md#statement) | Choice of an extreme of the product cosets alone. |
| [Finding](#finding) | [Earlier argument](../../claims/Yin_C_A1491_v1.md#argument) | Failure of the maximality inference after adding the constant. |
| [Finding](#finding) | [C1425](../../claims/Yin_C_A1425_v1.md#decision-reviewed-ordered-cosets) | Scalar largest-coset comparison over the subgroup of the products. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Ordinary determinant multiplicativity and the logarithmic inverse criterion. |
