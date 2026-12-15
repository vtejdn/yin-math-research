---
author: Yin
---

# Independent review of the rank condition and Sylvester matrix ranks on a single ring

## Finding

At 2026-12-15T17:59 UTC a separate agent for Yin independently checked the full [statement](../../claims/Yin_C_A0662_v1.md#statement) and [argument](../../claims/Yin_C_A0662_v1.md#argument) of C662 v1 at Git blob `6eaf7e089dafb6c0e9361bbd26fa008e8e83c871`.
The reviewer had no part in development and used an isolated context with the fixed claim, the [A0008 v2 contract](../../tasks/Yin_T_A0008_v2.md#contract) for scope, the relevant portions of C650 v1, the cited originals and applicable rules.
The reviewer formed initial findings before consulting [R601](Yin_R_A0601_v1.md#finding) and then checked the overlap and the additional attribution for subadditivity.
No development discussions, drafts, strategy records or author defenses entered the review.

All three numbered assertions hold, including attainment in (1), and the answers to both questions in the specified edition of Hung and Li are affirmative.
The remark about augmentation is valid for the group rings over fields and the integers in A0008.
More precisely, augmentation pulls a rank back from the coefficient ring, using the ordinary field rank or the map from the integers to the rationals in these cases.
An unrestricted reading over arbitrary coefficient rings would be false even for the trivial group.
For example, the endomorphism ring of a vector space with a countably infinite basis admits \(I_2=UV\) through one column by an isomorphism of the direct sum of two copies of the space with the space itself.
This qualification affects no step of the three proofs.
The result gives neither a comparison with the regular group rank nor the determinant implications in A0008.
This review makes no Task completion or priority assessment.

### Triangular factorization and idempotents

The chain runs from \(Y\) to \(X\).
At a multiplication step the two direct sums preserve every zero block between copies, even when both outside dimensions change.
At an erasure with old gap \(2q\), the two row selections are disjoint and so are the two column selections.
The new diagonal uses old indices \(i+q,i\), whose distance is less than the old gap, so both off-diagonal pieces in that new diagonal are zero.
The retained part of \(Z\) moves to distance \(q\) above the diagonal.
Each pre-existing off-diagonal block breaks into pieces at distances at least \(2q-q=q\).
Thus the induction loses exactly \(q\) blocks and multiplication on either side keeps the original middle factor.
The total loss is \(2^h-1\), also correct for \(h=0\), with no dependence on \(n\), on squareness or on commutation of entries.
The selections work at \(n=1\) and empty row or column ranges require no entries.

For identities the strictly upper triangular part is nilpotent, so an inverse on the left gives the ordinary factorization of \(I_{na}\) through \(b(n+2^h-1)\) columns.
The rank condition forces \(a\le b\) on letting \(n\) grow with that chain fixed.
Padding a shorter factorization to square size contradicts stable finiteness, and the rank axioms themselves give \(a\le b\) for any such factorization.

Write \(H=P^{\oplus n}\), \(D=Q^{\oplus(n+2^h-1)}\) and \(W=U'DV'\).
On the two images the maps \(DV'\) and \(HU'\) compose in that order to \(HWH|_{\operatorname{im}H}\), with identity diagonal on the copies of \(\operatorname{im}P\).
The inverse exists by the same finite series, including the zero module case.
This gives a split injection with finitely generated projective complement, proving (4) by positivity and division by \(n\).
Every finitely generated projective has such a matrix presentation by splitting a surjection from a finite free module.
An isomorphism of two images and its inverse, extended by the two projections, factor each idempotent through the other, so restriction of a rank to projectives is unambiguous.

### Completion and extension

Direct sums preserve both comparisons, permutations give mutual comparison, and all zero matrices represent the additive identity.
Clearing denominators in the rational cone and multiplying through by the order of the possible torsion difference gives the asserted integral equality.
For its common summand \(W\) in the monoid one has
\[
  a[X]+[S]+[W]\le a[X]+[T]+[W]=a[Y]+[S]+[W].
\]
The same \(S\oplus W\) remains available after each application, so the cost \(l\) in (5) is independent of \(t\).
Taking \(X=1,Y=0\) would force \(at\le l\) for every \(t\) if \(u\le0\), since a zero summand can be discarded on either side.
A projective state also rules out a short factorization by the split inclusion of the corresponding free modules.

For idempotent block sums (4) applies at each fixed \(t\) of (5), even though the number of erasures can vary with \(t\).
The error \(l/(at)\) tends to zero.
Clearing denominators and applying the comparison both ways on equality gives a well-defined positive rational-linear functional on the whole indicated span.
A matrix is bounded above by the identity on its columns and below by zero, giving two-sided order-unit bounds for all rational differences.
They make the extension interval finite and nonempty.
For \(v+bx\ge0\), the lower endpoint gives the needed inequality when \(b>0\) and the upper endpoint does so when \(b<0\).
The partially ordered set of extensions by inclusion is nonempty and unions of chains preserve linearity and positivity.
I accept [Zorn's lemma in Hungerford, printed p. 13](../../literature/pdf/Hun74.pdf#page=39) as a foundational input at this scope without re-auditing its equivalence with choice.
The one-element extension forces the maximal domain to be all of \(L\).
The two generating comparisons give precisely product monotonicity and the triangular bound for an additive normalized positive functional.
Conversely a rank is constant on mutual comparison classes and extends additively to the group and rationally to \(L\).

### Extremal formula

The upper endpoint for \(x=[X]-[Y]\) over \(\mathbb Q u\) gives a maximizing state, including when that endpoint is irrational.
When \(x\) already belongs to that line the normalization forces its value, since \(u\not\le0\).
Every rational strictly above the endpoint is an upper bound by upward closure.
A triangular matrix witnessing the minimum \(d_n\) has rank at least \(nr(X)\) and at most \(nr(Y)+d_n\).
With \(w\) the column count of \(X\), taking the direct sum of \(X\) itself gives \(0\le d_n\le nw\).

For \(c=s/t>\max(0,\alpha)\), (5) applies to \(X^{\oplus t}\) and \(Y^{\oplus t}\oplus I_s\).
The \(N\) large diagonal blocks from (3) refine to \(Natj\) copies of \(X\).
Each surplus \(Y\) factors through \(I_v\) for its own column count \(v\).
After division the bound becomes
\[
  \frac{d_{Natj}}{Natj}
  \le \left(1+\frac eN\right)\left(\frac st+\frac{l}{atj}\right)+\frac{ev}{N}.
\]
This bounds the infimum first by \(s/t+l/(atj)\) at fixed \(j\), then by \(s/t\), with no uniform bound on \(e\) needed.
Decreasing \(c\) proves equality even if the maximizing difference is negative.
Direct sums give subadditivity and \(d_{kn+b}\le k d_n+d_b\) for \(0\le b<n\), setting \(d_0=0\).
This gives the claimed limit and for \(Y=0\) the minimum inner rank interpretation follows by dropping the zero factor.

### Source coverage

[Hung and Li, arXiv:2201.01432v4](../../literature/pdf/HL23--arxiv-v4.pdf#page=4) exclude the zero ring and give exactly these rank axioms in [Definition 2.7](../../literature/pdf/HL23--arxiv-v4.pdf#page=7).
Their [Definition 3.1](../../literature/pdf/HL23--arxiv-v4.pdf#page=8) has the orientation of (2).
For [Propositions 3.2–3.3 and Questions 3.4–3.5](../../literature/pdf/HL23--arxiv-v4.pdf#page=9), the rows of \(V\) generate the free left module of rank \(a\) exactly when coefficients for its standard rows give \(UV=I_a\).
One can pad any shorter list to \(a-1\) generators.
Thus the right-module convention for images changes neither question.
The identity comparison rules out \(I_{n+1}\preceq I_n\) as required in Proposition 3.2, and the direct argument proves sufficiency independently.

[Lemmas 2.1–2.2](../../literature/pdf/HL23--arxiv-v4.pdf#page=4) cover stabilization and the group order unit.
[Theorem A.2](../../literature/pdf/HL23--arxiv-v4.pdf#page=33) applies to the ordered subsemigroup of idempotent classes containing the unit after (4).
For a difference of classes the group interval is also explicit in their [Theorem 2.3](../../literature/pdf/HL23--arxiv-v4.pdf#page=5).
[Goodearl and Handelman, Lemma 3.1 and Theorem 3.2](../../literature/pdf/GH76.pdf#page=7) treat a positive element and extension in a directed ordered group with strong unit, respectively.
The local proof covers the signed difference and only requires a preorder on \(L\).
The convergence step is Fekete's lemma, as stated for nonnegative superadditive sequences in [Zuiddam, arXiv:1807.00169v2, §1.1](../../literature/pdf/Zui19--arxiv-v2.pdf#page=1) applied to \(nw-d_n\).
This supplies the attribution omitted in the reviewed text.
These comparisons check statements and applicability without relying on general source proofs or verifying the reported search history.

The [C650 tensor comparison](../../claims/Yin_C_A0650_v1.md#the-matrix-comparison) selects one binary weight per copy and has the stated polynomial cost for a fixed chain.
Its [completion argument](../../claims/Yin_C_A0650_v1.md#extending-through-the-group-completion) already reuses one stabilizer.
Omitting the later assessment and restoring the initial selector in memory reproduced the C650 v1 blob `f752ef694ee41e3ebe6bda52d0d55ad8ac4fa37d` inspected by R601.
That independent coverage applies to those unchanged steps.
The single-ring shift, compression and extremal formula were checked here independently, with no assumption of tensor multiplicativity.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C662 v1 statement](../../claims/Yin_C_A0662_v1.md#statement) | All three assertions, hypotheses, quantifiers and normalization, with the coefficient qualification for the augmentation remark. |
| [Finding](#finding) | [C662 v1 argument](../../claims/Yin_C_A0662_v1.md#argument) | Whole proof, including the shift, projective splitting, completion, endpoints, limiting steps and source comparison. |
| [Finding](#finding) | [Hungerford, p. 13](../../literature/pdf/Hun74.pdf#page=39) | Zorn's lemma for the poset of partial positive extensions. |
| [Finding](#finding) | [Hung and Li, §3](../../literature/pdf/HL23--arxiv-v4.pdf#page=8) | Definition 3.1, Propositions 3.2–3.3 and Questions 3.4–3.5 with Definition 2.7 and the nonzero convention. |
| [Finding](#finding) | [Hung and Li, §2.1](../../literature/pdf/HL23--arxiv-v4.pdf#page=4) | Lemmas 2.1–2.2 and Theorem 2.3 for the group formulation. |
| [Finding](#finding) | [Hung and Li, Theorem A.2](../../literature/pdf/HL23--arxiv-v4.pdf#page=33) | Extension from idempotent classes in the matrix monoid. |
| [Finding](#finding) | [Goodearl and Handelman, Theorem 3.2](../../literature/pdf/GH76.pdf#page=8) | Ordered group extension and the interval in Lemma 3.1. |
| [Finding](#finding) | [Zuiddam, §1.1](../../literature/pdf/Zui19--arxiv-v2.pdf#page=1) | Fekete's lemma for the nonnegative superadditive sequence obtained by subtracting the costs from a linear bound. |
| [Finding](#finding) | [C650 v1, group completion](../../claims/Yin_C_A0650_v1.md#extending-through-the-group-completion) | Repeated use of one stabilizer. |
| [Finding](#finding) | [C650 v1, matrix comparison](../../claims/Yin_C_A0650_v1.md#the-matrix-comparison) | Interpretation of (12) and the distinction from the present shift. |
