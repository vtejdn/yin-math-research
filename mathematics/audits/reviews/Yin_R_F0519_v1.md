---
author: Yin
---

# Sparse directions and the bottom singular values of the ordinary matrix

## Finding

At 2026-12-16T02:53 UTC an independent Codex reviewer checked the entire [candidate of 2026-12-16T02:50](../../claims/Yin_C_F0515_v1.md#decision-directions-candidate), including its examples.
The reviewer took no part in proof development and formed the findings from the fixed mathematics, necessary inputs, Task scope and applicable rules in a separate context, without proposer dialogue, defenses or prior review conclusions.
The supporting Claims' assessments were consulted afterwards.
The proof establishes (4), (5) and the bounded-cutoff variant under the stated hypotheses.

### Sampling and conditioning

Within each size the independent joint laws of entries, marks and units can be realized by drawing auxiliary data conditionally on the entries.
This leaves any coupling of the original arrays across sizes unchanged.
For the countable witnesses, slight contraction makes all failed tests strict while retaining the weakened density threshold, so approximation of the factors suffices even at equality.
For the first witness in this countable family, the second sample has mean count at least \(p_n c_0 c n^2/2=8\delta m_n\) and variance at most the mean.
Here \(e^{-3b^3}/2>e^{-4b^3}\) eventually.
Thus a first-sample failure gives a gap of at least \(3\delta m_n\) with conditional probability at least one half.
For the swap bound one takes the union over all pass patterns, so the witness need not stay fixed under swapping.
At most \(4m_n\) positions contribute signs outside the stated exponential tail.
The squared tests have degree at most four on \(4nqh\) real variables, and contraction again realizes every pass pattern by strict signs.
The logarithm of the pattern count is \(O_q(nb^2)=o(m_n)\), which leaves a summable bound.
For a fixed set of at most \(\theta n\) sites at most \(\theta n^2\) positions are incident, so the exponential bound at \(2\theta m_n\) absorbs all \(2^n\) choices for each fixed positive \(\theta\).
This permits random deletions of \(o(n)\) sites.

If neither endpoint lies in \(A\), exposure of the other entries within the size decides membership in \(T\).
On availability, every datum allowed in \(K\) is already fixed, leaving precisely the distinguished joint law on a mark.
Every minor involves at most \(2q\) varying rows.
Packing the coefficient span in real dimension at most \(2\binom{2q+2}{2}\) gives a bounded number of norming tests simultaneously controlling the derivative norm.
The scalar bound applies to each fixed conditional polynomial even when its direction depends on the tested entry.
Summing over the \(h\) indices and the positions costs at most \(O_q(m_n h n^{-1-\epsilon})\) in expected failures, including the mark probability.
Division by \(\delta m_n/2\) gives summability at a fixed point.
Integration on the compact chart and the additional factor \(n^{\epsilon/2}\) for the area threshold preserve summability on the finite collection of sheets.
Neither the visibility event nor the sampling estimate enters the conditional law.

### Reflected derivative and scales

The ordinary-site result gives both frame tests with no omitted sources and \(s_{h+1}\ge e^{-b^4}\) eventually on the retained sets.
One can exclude the finitely many exceptional base points for all active coefficients together, giving uniform positive lower bounds on their norms on each compact set.
The bilinear functional on the two singular frames factors through \(qk\) coordinates for \(k\le h\).
Its coefficient tensor has Hilbert–Schmidt norm \(\|B\|_{\rm HS}\) after normalization.
Two visibility tests therefore give modulus at least \(\|B\|e^{-2b^3}/\sqrt{qk}>e^{-3b^3}\) outside \(2\eta n^2\) pairs.
Zero extension costs \(o(n^2)\) more, leaving at least \(cn^2/2\) specified positions.

For nullity \(k>0\), the minor retaining index \(k\) and all positive singular indices has derivative equal to \(R\) times the reflected scalar in (6), while \(F_{k-1}(L)=0\).
For invertible \(L\) under the proposed violation, take \(k\) maximal with \(s_k\le e^{-b^4}\).
The two orientations share a determinant phase and a factor \(r=(\sum_{a\le k}(s_1/s_a)^2)^{1/2}\ge1\) from the normalized functional on the small indices.
The remaining terms after division by \(R\) are bounded by \(2N\|B\|e^{-3b^4-3a_n}=o(e^{-a_n-4b^3})\) under the proposed violation.
After the site deletions and derivative failures there is still a passing mark.
Its lower bound contradicts (8), whose right side divided by \(R\) is zero in the singular case and at most \(C_q e^{-4b^4-2a_n}\) otherwise.
This comparison holds for arbitrary nonnegative \(a_n\).
Summing (4) costs at most \(h(4b^4+3a_n)/n\) after normalization, giving the stated rates for logarithmic and bounded cutoffs.

### Examples and scope

The two direction rows have determinant of modulus at least \(2\rho_n\), so the inverse has maximum absolute row sum at most \(1/\rho_n\).
For each fixed pair at least one direction thus works, with the required probability under either mixing scheme.
For the parabola the sine between directions from opposite indicated intervals is at least \(2/5\), so failure at one point of one interval implies success throughout the other.
The restricted polynomial has degree at most \(2q\) times the parameterization degree.
The real part of each root centers an interval of radius \(\rho_n\) covering the real points of its disk.
The logarithmic derivative away from all disks costs at most the degree divided by \(\rho_n\).
Unit tangent normalization costs at most another \(1/\rho_n\), and identically zero restrictions have zero tangential derivative.
The Gaussian and uniform interval examples have interval probabilities \(O(n^{-4})\) at the chosen radii, and the separated grid has probability at most \(n^{-3}\).
These examples concern the distinguished component subject to the overall array hypotheses.

For source coverage, the sign bound uses the whole-space case of the established project estimate with its [recorded Barone–Basu input](../../claims/Yin_C_F0470_v1.md#bb12).
The earlier two-coordinate example supplies a comparison only.
I found no missing substantive source input in the new argument.
This review uses the established ordinary-site and sign results at their stated scopes without re-auditing the upstream chains or the external theorem's proof.
The conclusion concerns each permitted measurable correction and each fixed regular point separately, with vanishing exceptional area in the compact-set assertion.
No logarithmic loss bound follows at the excluded points or for discarded blocks.
This finding does not address completion of either Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Single-entry hypotheses and conclusions](../../claims/Yin_C_F0515_v1.md#statement) | Full statement, size-dependent active color, mixture, summability, point and area quantifiers and both cutoffs. |
| [Finding](#finding) | [Uniform sampling](../../claims/Yin_C_F0515_v1.md#sample) | Full argument beginning with the auxiliary laws, measurable witnesses, swaps, pattern count and site deletions. |
| [Finding](#finding) | [Marked derivative](../../claims/Yin_C_F0515_v1.md#conditional) | Availability, information, polynomial degree, norm control and exceptional probabilities. |
| [Finding](#finding) | [Combination](../../claims/Yin_C_F0515_v1.md#bottom) | Both derivative cases, reflected directions, common passing mark, error scales and summation. |
| [Finding](#finding) | [Examples](../../claims/Yin_C_F0515_v1.md#examples) | Direction probabilities, conditional concentration, lines, grids, Gaussian variables and polynomial curves. |
| [Finding](#finding) | [Ordinary matrix](../../claims/Yin_C_F0502_v1.md#statement) | Applicable tuple, site and correction restrictions, two orientations, tail cutoff and exceptions. |
| [Finding](#finding) | [Strict signs](../../claims/Yin_C_F0470_v1.md#count) | Formula (4) with no equations, quartic degree and factor coordinates. |
| [Finding](#finding) | [Single-edge derivative](../../claims/Yin_C_F0514_v1.md#derivative) | Singular minor, common determinant phase, normalization and remaining terms. |
| [Finding](#finding) | [Bilinear test](../../claims/Yin_C_F0514_v1.md#tensor) | Frames, rank, coefficient norm and density for the same scalar functional on both orientations. |
| [Finding](#finding) | [Two-coordinate perturbations](../../claims/Yin_C_F0398_v1.md#smoothing) | Comparison with the angular separation and conditional concentration in the first alternative. |
| [Finding](#finding) | [Almost-sure problem](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the application to heterogeneous arrays and coupling across sizes. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Normalization, independence within sizes, off-diagonal Lindeberg and diagonal truncation conditions. |
