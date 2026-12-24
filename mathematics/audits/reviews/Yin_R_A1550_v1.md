---
author: Yin
---

# Conditional logarithmic comparisons and transfer of the rank gap

## Finding

At 2026-12-24T05:56 UTC I independently checked the full statement and argument of [C1590 through its initial decision](../../claims/Yin_C_A1590_v1.md#decision-initial) for Yin.
I had no role in developing the proof.
I worked in a separate context with the fixed proposal, its mathematical prerequisites and the applicable rules, without development discussions, defenses or prior findings on the proposal.
I find the argument valid for both choices of tests and all the stated consequences.

On a nonzero central cut \(b\), the four equations for relative inverses respect restriction, and the zero convention for the clipped functions gives the normalized trace pairing \(\tau(b\,\cdot)/\tau(b)\) on the conditional data.
I checked the use of C1589 before imposing any gap against the [table requirements](../../claims/Yin_C_A1582_v1.md#tables-retaining-exact-comparisons).
Since \(b\in M_N\), the normalized summands retain distinct labels or degrees.
In the [compression estimate](../../claims/Yin_C_A1438_v1.md#a-finite-compression-in-a-cyclic-quotient) each omitted coordinate costs at most \(\tau(b)\), and the multiplier for affiliated coefficients is invertible in the cut.
Normalization therefore preserves the boundary term.
The [graph equations](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) restrict to identity \(b\), and the [circle estimate](../../claims/Yin_C_A1585_v1.md#two-evaluations-of-an-expression) uses a fixed corner of normalized trace at most one.

Refining by the alternatives of (1) and the finite comparisons ensures that all required signs persist under averaging on every nonzero subcut, including strict signs by faithfulness.
The same branch thus supplies fixed coefficients, a fixed auxiliary pair in case 2 and, when applicable, fixed entry formulas.
Testing the two linear rank inequalities separately avoids interchanging absolute value and averaging.
The projection where \(q\ge\xi\) would contradict the strict scalar bound on its own average.
Rational depths increasing to any finite depth suffice by normality.

The right support gained by adjoining \(L\) is the right support of \(L(I-D^\dagger D)\).
Its conditional dimension dominates each entry rank and is bounded by their sum.
Their left supports belong to \(R_N\), so (3) supplies every enlarged test at zero error.
The selected \(q\) is unchanged as \(\xi\) decreases, giving (4) by nonnegativity and monotone convergence.

For \(p\ne0\), each character of \(pZ\) preserves the non-strict inequalities on fixed expressions.
The zero-rank ideal respects adjoints, and the entry bounds, Gram inequality, relative inverse equations and cost difference bound give a faithful real table on the quotient.
Corner projections in the kernel image can always be represented by \(aa^\dagger\), so the circle inequalities with defects still apply.
The closed spectral gap survives evaluation, and C1588 (5) transfers it because the real ranks equal their standard parts.
Character separation proves the assertion for each finite expression without any common choice of pointwise representatives or passage of a character through a limit.

The complementary rank costs at most \(\min(m,n)\tau(1-p)\) in mass, so the trimming identity applies even for \(p=0\) or zero target rank.
At \(p=1\) the finite signed placements give integral tests of bounded sizes and norms, making the positive parts uniformly bounded.
The lower bounds thus control the negative parts, and subgroup inclusion preserves the laws for the converse.
For complex coefficients \(M_N\cap Z(M_G)=Z(M_N)^G\).
On a common support, \(j\) orthogonal projections under the gap give \(j/B\le1\).
C409 gives the reverse gap from \(b_G(N)\le B\), and C822 identifies this bound with (6) for the stated quotient.
The introductory distinction also holds for an infinite direct sum of groups of order two with \(N=G\) and \(Z=M_G\), where finite subgroup averages have arbitrarily small trace but are their own conditional ranks.

The five fixed references below supply the stated interfaces.
I found no missing source for a substantive step and used the cited results at their indicated scopes without reauditing their entire dependency chains.
This finding concerns the Claim alone.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1590_v1.md#statement) | Both conditional comparisons, auxiliary rank and entry formulas, exact gap, trimming, both transfers and the complex index criterion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1590_v1.md#argument) | Whole proof including normalized cuts, branch selection, all depths, character quotients and (1)–(6). |
| [Finding](#finding) | [C1587](../../claims/Yin_C_A1587_v1.md#decision-reviewed-linear-loss) | Unrestricted conditions, finite implications with a neighborhood and trimming. |
| [Finding](#finding) | [C1588](../../claims/Yin_C_A1588_v1.md#decision-reviewed-fixed-logarithmic-tests) | First space at real ranks, scalar gap (5), fixed auxiliary pair and refinements (3). |
| [Finding](#finding) | [C1589](../../claims/Yin_C_A1589_v1.md#decision-reviewed-projection-traces) | Normalized cut conditions before the gap and signed placements for integral tests. |
| [Finding](#finding) | [C409](../../claims/Yin_C_A0409_v1.md#decision-reviewed-nilpotence-index) | Conditional gap on the central support and detection of spectra by characters. |
| [Finding](#finding) | [C822](../../claims/Yin_C_A0822_v1.md#decision-reviewed-central-descent) | Equation (1) for the complex regular closure and locally indicable quotient. |
