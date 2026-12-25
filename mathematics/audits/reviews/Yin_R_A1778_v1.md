---
author: Yin
---

# Sharp capacity bounds for free Haar pencils

## Finding

At 2026-12-25T00:48 UTC I independently checked the full [C1815 v1 proposal](../../claims/Yin_C_A1815_v1.md#decision-initial), including both sharpness assertions.
I worked in a separate agent context and took no part in developing the proof.
I received the fixed proposal, access to the mathematical inputs at their invoked scope and the review instructions, without development dialogue, defenses or prior findings on the proposal.
I found no mathematical gap.
The [initial decision on C1814](../../claims/Yin_C_A1814_v1.md#decision-initial) was open in the inspected input.
I checked the argument for the comparisons used here, and adoption of C1815 should select proved support for those same comparisons.

### Comparisons and limits

In C1814 the derivative of the single-letter difference with respect to \(\log x\) has the sign of \(x/(1+x)-p\), so the minimum is \(p+\log(1-p)\).
The off-diagonal blocks are free over the matrix base from the remaining sum by centering in the separate factor.
Negation invariance and conjugation by the block sign preserve imaginary diagonal shifts in the contraction of C1808.
At such a shift the common congruence term cancels, the sum of the two traces gives one copy of the regularized logarithm, and the two invertible multipliers preserve the support trace \(r(a_i)\).
Thus the minimum is charged only on that support.
For the other direction orthonormality identifies the mixed trace for trials in the base.
Enlarging the trial algebra in C874 cannot increase the minimum, and the scalar bound \(h(x)-\psi(x)\le x/(1+x)\) gives the error \(m_t(T)\).
Taking \(T=H\) and dividing both comparisons with zero enlargement by \(\log t\) gives equal free ranks.

For common \(p\) the change in \(\log t\) is \(-\log(1-p)\).
Writing \(m=m_t(C)\), the tangent gives \(Rp+(R-m)\log(1-p)\), with derivative \((m-Rp)/(1-p)\).
For \(R>0\), \(m<R\) by the strict scalar inequality on positive singular values and \(r\le R\), also when \(m=r=0\).
The maximum is \(A_R(m)\).
For \(R=0\) faithfulness forces all coefficients to vanish.

Centering each logarithm by its own rank times \(\log t\) leaves a decreasing integral bounded above for \(t\ge1\).
At equal ranks the centering terms cancel at finite \(t\), and the upper error for \(T\) tends to \(r-A_R(r)=B_R(r)\), including \(r=R\).
This argument never subtracts two infinite limits.
Distinct group elements are orthonormal for the group trace, and the summed matrix trace multiplies the cost in (2) by \(n/2\) when passing to single logarithms.

The equal weights in C874 cancel the coefficient rescaling in both the pencil and its map.
At full rank this gives the lower multiplier \(\exp(A_R(1)-1)=\exp(-B_R(1))\), even when the determinant vanishes.
Below full rank both full determinants vanish.
For \(R>1\), \(\partial_R B_R(1)=-\log(1-1/R)-1/R>0\), and \(B_R(1)\) increases from zero to the limit one.
This proves the claims for \(R\le d\) and the strict bound at positive capacity.

### Sharpness and sources

On the doubled free graph each adjacent inverse pair of labels retraces an edge, so a nonbacktracking closed walk would give a nonempty reduced word equal to the identity.
The branch and full resolvents therefore use respectively \(d-1\) and \(d\) branches of squared weight \(1/d\).
I checked that the proposed logarithm has \(q\)-derivative \(d q\,(\log t)'(q)\) and vanishes at zero.
Subtracting \(\log t\) leaves \((d-1)\log(1-q)-\log(dq)\), giving the claimed value as \(q\uparrow1/d\).
The scalar map is the identity.
In the matrix example the \(k^2\) supports each have trace \(1/k\), and every doubled vertex has \(k\) incident edges with different labels.
Backtracking cancels every phase in the moments, so all diagonal laws give the same degree-\(k\) value.
The abelian substitution gives a unitary Fourier matrix between diagonal unitaries.
Both groups are torsion-free, and the degree-one cases give equality directly.

The source comparisons agree with the recorded passages.
For \(d\ge3\), removing the first free letter by unitary multiplication and scaling Ben Aribi's squared determinant by \(1/d\) gives \((1-1/d)^{d-1}\).
The degree-two calculation stands on its own.
For matrix size \(m\), the normalized capacity here takes the \(m\)-th root of the ordinary determinant ratio in Mai and Speicher's semicircular formula.
I used the existing source inspections for attribution and comparison and did not re-audit the original papers or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1815 statement](../../claims/Yin_C_A1815_v1.md#statement) | All three estimates, rank and determinant conventions, group application and sharpness ranges. |
| [Finding](#finding) | [C1815 argument](../../claims/Yin_C_A1815_v1.md#argument) | Common enlargement, extended limits, normalized capacity, scalar tree and matrix Fourier examples. |
| [Finding](#finding) | [C1814 statement](../../claims/Yin_C_A1814_v1.md#statement) | Both positive-scale comparisons and equality of the free ranks. |
| [Finding](#finding) | [C1814 argument](../../claims/Yin_C_A1814_v1.md#argument) | Scalar minimum, shifts, rank cost, trial enlargement and free rank limit. |
| [Finding](#finding) | [C1808](../../claims/Yin_C_A1808_v1.md#decision-reviewed-free-interpolation) | Interpolation (1), contraction and imaginary congruence as used by C1814. |
| [Finding](#finding) | [C874 v2](../../claims/Yin_C_A0874_v2.md#decision-reviewed-free-mixtures) | Trials and scalar specialization in (1)–(2), and the first capacity ratio in (5) with zeros included. |
| [Finding](#finding) | [MS24 Theorem 1.2](../literature/MS24/Yin_U003.md#exact-statement) | Finite matrix semicircular comparison with normalized trace. |
| [Finding](#finding) | [Ben22 Theorem 2.3](../literature/Ben22/readme.md#yin) | Unit-modulus scalar value for at least three terms after normalization. |
