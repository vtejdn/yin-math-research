---
author: Yin
---

# Scalar obstructions and uniform comparison of size with height

## Finding

On 2026-12-24T22:14 UTC I independently checked the full statement and argument of [C1784 v1 through its initial decision](../../claims/Yin_C_A1784_v1.md#decision-initial).
I find all five equivalences and the quantitative comparison proved.
I was the isolated reviewing agent, with no role in developing the proof.
I read the fixed submission and its mathematical prerequisites without proposer discussions, defenses or prior findings on the submission.

### The minor and the common factor

Writing \(\lambda=3/\sqrt2\), the squared excess is \(2\lambda\delta+\delta^2\) at norm \(\lambda+\delta\).
The proposed shifts in \(t\) absorb this quantity at both scales.
In each case \(6t-2N\) tends to infinity and \(m=t-511\ge N/4\) eventually.
The regular bound therefore applies even when the hypothesis uses the full norm.

C1777 leaves a single noncyclic component on which either the rank is nonintegral or the logarithm is negative.
Thus alternative (2) of C1776 fails there.
The chosen commuting minor has generic rank \(r\) and its coefficient determinant is nonzero since both central tables are invertible and all four factors are nonzero.
The square case of C1776 applies to this minor even if its own logarithm has yet to be determined.
Both regular ranks equal \(r-1+\rho(T)\), so compression compares the positive singular distributions at equal mass.
Truncating the logarithm below and then removing the truncation gives the required direction even at negative divergence.

For the second pairing, left multiplication of the internal rows of \(Y\) by \(b\) and right multiplication of its internal columns by \(b^{-1}\) cancel the label at \(R_2\) and put \(b\) at \(C_2\).
They preserve all internal signs and restrict to the minor.
The two incidences occur together or neither occurs, so the commuting coefficients agree and the cross pivot still orders the product as \(ab\).
Both matching states persist in the minor at every port.
Alternation retains the initial paths through the neighbor beyond the \(m\)-th vertex, so the first \(m\) vertices retain degree two.

C1782 therefore applies with coefficient length product \(gL\).
The extra terms from \(g\) sum to \((\rho(T)+\nu(T))\log g=\log g\).
This gives (2) with an absolute constant, even if the normalized table itself has a common divisor.

### Witnesses and infima

The four distinct support elements imply positive scalar rank by faithfulness.
A nonzero scalar kernel thus gives strictly fractional nullity, which C1783 preserves in every sufficiently large size.
For injective witnesses the forward implication uses C1781 and the reverse construction has zero logarithmic correction.
In general (2) and the finite upper correction of C1783 give the respective directions for negative divergence.

At any one sufficiently large size the forward height bound leaves finitely many tables, so an infimum of \(-\infty\) forces that value for at least one table.
Conversely one can fix a presentation of that table for all groups and labels.
The upper correction is then bounded independently of these choices at each fixed size.
The full norm estimate works eventually for the stated \(\alpha\), or with \(K=C_1L^{C_1}\) for the realization constant \(C_1\).
This proves the quantifiers for arbitrarily large and all sufficiently large sizes.
At prescribed \(K\), \(2N-4t=O_K(1)\) explains the finite forward list.

For the left inequality of (1), the forward estimates give \(\log L\le CN\) and the kernel term with \(cN\) after decreasing \(c\).
For the right inequality the two strict restrictions on \(C_1c\) ensure admissible size and absorb the fixed norm prefactor uniformly for \(\log L\le cN\).
Taking \(C\ge e^{C_1}\) absorbs the upper logarithmic correction.
The identity supplies zero, including when there are no eligible scalars.

The scalar bound is uniform over all presentations, including bounded heights.
It gives the matrix bound since \(cN\ge1\) eventually.
Conversely the least admissible \(N\) above the fixed threshold with \(cN\ge\log L\) is \(O(\log L)\) since \(L\ge2\).
The correction is at most \(\log(CNL)=O(\log L)\).
The maximum coefficient lies between \(L/2\) and \(2L\), so \(1+\log\max(|u|,|v|,|w|,|z|)\) is comparable with \(\log L\) even at unit coefficients.

### Sources and limits

The five cited decisions supply the required inputs at the scopes below.
I also checked the [disjoint stretches](../../claims/Yin_C_A1775_v1.md#statement) and [cyclic logarithm calculation](../../claims/Yin_C_A1762_v1.md#logarithm-of-a-symbol), including its [recorded polynomial mean formula](../literature/Den09/Yin_U001.md#mahler-measure).
I found no missing source for the new deductions.
I used accepted prerequisites at their invoked scope without a fresh recursive audit of their proofs or original sources.
This finding concerns the reduction and comparison only and leaves existence of the obstructions open.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1784_v1.md#statement) | Both norm conventions, all five equivalences at both scales, the infima and the uniform height bound. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1784_v1.md#argument) | Whole proof from the maximal minor through the kernel correction, realizations, quantifiers and comparison constants. |
| [Finding](#finding) | [C1781](../../claims/Yin_C_A1781_v1.md#decision-reviewed-prime-factors) | Normalization, retained paths, heights and passage of injectivity to the scalar. |
| [Finding](#finding) | [C1782](../../claims/Yin_C_A1782_v1.md#decision-reviewed-kernel-price) | Both incidence arrangements and the lower bound with unreduced factors. |
| [Finding](#finding) | [C1783](../../claims/Yin_C_A1783_v1.md#decision-reviewed-realization) | Realization size, full norm, nullity and uniform logarithmic correction. |
| [Finding](#finding) | [C1777](../../claims/Yin_C_A1777_v1.md#decision-reviewed-two-ratios) | Component selection, maximal minor and the two matching tables. |
| [Finding](#finding) | [C1776](../../claims/Yin_C_A1776_v1.md#decision-reviewed-two-terms) | Rank alternatives, ordered scalar and comparison of positive singular values at equal rank. |
