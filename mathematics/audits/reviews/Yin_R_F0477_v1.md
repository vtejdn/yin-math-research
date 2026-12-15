---
author: Yin
---

# Ordered response tests with no upper bound on the score

<a id="finding"></a>
## Independent finding on the two response tests

At 2026-12-15T23:07 UTC an isolated Codex reviewer outside proof development independently checked the [candidate of 2026-12-15T23:00](../../claims/Yin_C_F0473_v1.md#decision-outer-candidate).
The initial inspection used the fixed argument, its mathematical inputs, the relevant Task scope and the applicable rules, without earlier review conclusions, development dialogue or defenses.
I checked the input decisions after forming my findings.
The proof establishes the full binary label assertion, including both response bounds with common exceptions and uniformity for fixed \(m\) and common quantitative bounds.

### Matching and the choice of scale

The first column and row of the scaled adjugate recover \(df,dg\) off the central entry, including at \(s=0\) by continuation in \(A\).
Corner differences therefore supply polynomial coefficients of degree \(O(n)\).
For each ordered pair only the two members and the chosen maximal member need simultaneous lower bounds for \(d,df_i^0,dg_i^0\).
The annulus estimate loses \(n/\log n\) in their logarithms outside probability \(o(1)\), uniformly in the disk.
Meromorphic singularities contribute zero area.

Deleting \(i\) gives the same cofactor for every \(Y\), and likewise for every full matrix at common \(x\).
Consequently the product difference against the reference is \(dD_i(s_{\rm ref}-s)\) for the member being compared.
All three Schur complements at corners have modulus at most \(e^{-t+o(n)}\), since the first score \(t\) is the smallest.
Using the first member's bound on the common \(D_*=|dD_i|\) gives \(\epsilon=e^{-t}D_*\le e^{-(t+an)/2+o(n)}\), even for a much larger reference score.

For corner error \(E\) the off-diagonal entries of the positive-index symmetric matrix are at most \(2E\) in modulus by mixed differences.
On five indices with diagonal moduli above \(20E\), a nonzero kernel vector would violate the equation at its largest coordinate, since the other four entries in that row sum in modulus to at most \(8E\).
Rank at most four excludes this, and single differences control the remaining terms involving \(x_0\).
This also handles \(E=0\).
After normalization by \(df_i^0g_i^0\), whose modulus and reciprocal are at most \(e^{o(n)}\), the product and sum errors are both at most \(\epsilon e^{o(n)}\).
Indeed the sum is read from the mixed terms with \(x_0\) and the common coefficient of \(x_0\) in each normalized form is one.
The identity
\[
 (P-P_{\rm ref})(P-Q_{\rm ref})
 =P(P+Q-P_{\rm ref}-Q_{\rm ref})-(PQ-P_{\rm ref}Q_{\rm ref})
\]
gives the claimed square root error.
For two linear forms, each cross product has modulus at most twice the largest product coefficient by the quadratic equation for the two cross products.
Thus one difference is small, and the sum controls its partner.
For a nonempty ordered family the reference, deletions and minimizing orientation are Borel by finite comparisons with fixed ties and defaults at singular points.
Each orientation uses only the given member and the common reference at the same draw.
Agreement hence costs at most eight axes on their common restriction, including a comparison to the reference itself.

### Change of the row and column

The matrix \(I_2+\binom{u}{e_i^{\mathsf T}}H[e_i,v]\) has rows \((A_1,uHv)\), \((D_i,B_1)\) and determinant \(\Delta=d'/d\).
Multiplying its adjugate on the left by \((g_i,q_v)\) and on the right by \((p_u,f_i)^{\mathsf T}\) gives exactly \(\Delta(s'-s)\).
Its second row and column after taking the adjugate give the two linear identities in (5).
This verification uses no growth bound on the full inverse.
For \(D_*\ge e^{-2\delta n}\) the two substitutions leave errors at most \(\sqrt{\epsilon}e^{o(n)}\) before division by \(|D_i|=D_*/|d|\), yielding the stated \(e^{-t/2+\delta n+o(n)}\).
The first usability test ensures this case outside probability \(o(1)\) by the central lower bound on \(|dD_i|\).

When the first usability test fails and \(D_*<e^{-2\delta n}\), the thirteen polynomial wedges transfer separately with log loss \(o(n)\) independent of \(t\).
Dividing by \((df_i^0)(dg_i^0)\) leaves separation at least \(e^{-t/2+\delta n-o(n)}\) on those axes.
The last quadratic in (5) depends on four forms and has corner bound \(e^{-t+o(n)}\), so four further deletions suffice before either substitution.
On one surviving separated axis the error \(\sqrt{\epsilon}e^{o(n)}\le e^{-t/2-\delta n+o(n)}\) is negligible for both \(Q'-P\) and \(P'-Q\).
The products after substitution therefore bound \(p_u|_P,q_v|_Q\) by \(e^{-t/2-\delta n+o(n)}\), including \(D_*=0\).
Multiplication by the indicated \(d^2 f_i^0,d^2 g_i^0\) recovers the pointwise expressions in (3).
For \(m\le12\) all axes may be exceptional.

### Uniformity and source scope

A fixed positive collision probability along a subsequence leaves positive mass for a common exception set by the fixed finite number of choices.
Since \(u,v\) are independent of \(z\), both tests are polynomial of degree \(O(n)\).
Their suprema on \(D_1\) can be taken on a countable dense set, so permission is measurable for Borel data.
In the annulus proof the outer log deficit is \(O(\deg P)\) by factoring, and a fixed fraction of the radii gives \(\Omega(\log n)\) contractions independent of the test height.
Thus the additive error \(O(n^{1-c})\) for some fixed \(c>0\) fits inside the remaining \(\delta n\) margin.
This rules out such a subsequence uniformly without taking a union over the family.
Self-comparisons have zero changes, and the resulting labels meet the ordered star collision hypothesis with alphabet size two.

The cited local inputs suffice for the algebra and polynomial estimates.
I found no missing external proof input or attribution in the new argument.
The graph conclusion and the convergence problem lie outside this review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Binary labels](../../claims/Yin_C_F0473_v1.md#statement) | Entire statement, scores, measurability, common exceptions and uniform collision probability. |
| [Finding](#finding) | [Maximal member](../../claims/Yin_C_F0473_v1.md#proof) | Common cofactor, pointwise bounds, deletions and orientation. |
| [Finding](#finding) | [Both responses](../../claims/Yin_C_F0473_v1.md#responses) | Change equations, two usability tests, exponents and exceptional indices. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_F0473_v1.md#transfer) | Fixed exception set and uniform contradiction at unrestricted heights. |
| [Finding](#finding) | [Central cubes](../../claims/Yin_C_F0453_v1.md#statement) | Model and notation only, with the new size and growth assumptions. |
| [Finding](#finding) | [Annulus law](../../claims/Yin_C_F0469_v1.md#statement) | Scalar upper and lower transfers (1) and (2) with degree \(O(n)\). |
| [Finding](#finding) | [Logarithmic iteration](../../claims/Yin_C_F0469_v1.md#proof) | Independence of height and uniformity in disk and coefficients. |
| [Finding](#finding) | [Polynomial deficit](../../claims/Yin_C_F0449_v1.md#transfer) | Area mean bound by factorization used in the outermost estimate. |
| [Finding](#finding) | [Ordered stars](../../claims/Yin_C_F0471_v1.md#statement) | Compatibility with the label hypothesis (1) only. |
| [Finding](#finding) | [Ordering proposal](../../ledger/Yin_L_F0080_v11.md#ordered) | Contextual locator only, checked after initial findings. No reasoning from this proposal was used. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the application only. |
| [Finding](#finding) | [Corner differences](../../claims/Yin_C_F0437_v1.md#corners) | Exact mixed and single differences. |
| [Finding](#finding) | [Cofactor](../../claims/Yin_C_F0437_v1.md#classes) | Exact identity after deleting the changing site. |
| [Finding](#finding) | [Two changes](../../claims/Yin_C_F0453_v1.md#row) | Exact formulas and both substitutions. |
| [Finding](#finding) | [Rank-two update](../../claims/Yin_C_F0437_v1.md#row) | Signs and scalar factors in the inverse correction. |
