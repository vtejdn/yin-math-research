---
author: Yin
---

# Large diagonals in a complex Wigner sum and the scalar correction to its potential

<a id="finding"></a>
## Independent finding

At 2026-12-15T13:29 an independent Codex reviewer checked the full [candidate of 2026-12-15T13:26](../../claims/Yin_C_F0398_v2.md#statement) for Yin.
The reviewer worked in a separate context, had no role in the argument's development and received the candidate, relevant Task scope, rules and mathematical inputs without prior verdicts, development discussion or defenses.
The reviewer formed the initial findings from these inputs and then checked the source interfaces below.
The argument establishes (4) with the stated edge hypotheses.
Without them it establishes (5) and the equivalence of (4) and (6).
This covers the two diagonal regimes for a fixed linear combination.
It leaves open the general atomic residual and the wider [planar Task](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

### The diagonal and the positive logarithms

For each active color the empirical truncated square changes by at most \(1/n\) on replacing one diagonal variable.
The fixed-tolerance failure probabilities about the mean are exponentially small, so (D-trunc) gives almost-sure convergence for any coupling.
The truncated modulus of the combination is at most the sum of the individual truncated moduli since \(|c_j|\le1\).
Squaring costs only a fixed factor.
Rotating one unrestricted color onto the real axis removes it from the perpendicular component.
For the other colors together the sum of expected squared normalized diagonal moduli is bounded by the average raw second-moment hypothesis and Cauchy–Schwarz.
The independent site truncation below therefore applies even with nonzero means.
The qualification about eventual boundedness is needed.
For example, for \(n\ge2\) a single normalized diagonal site can have squared modulus \(n\log n\) with probability \(1/(n\log n)\) and be zero otherwise.
With all other sites zero the average raw second moment is one, yet independent sizes give infinitely many such spikes almost surely.

The zero-diagonal inputs satisfy the half-power estimate by the bounded small-entry square sum and the large-entry truncation with exponent \(a=1/2\).
The singular-value sum inequality passes it to \(A-zI\) uniformly on a fixed disk.
Hence a fraction \(\rho\) at the top contributes \(o(1)\) to the normalized sum of \(\log(1+s)\) as \(\rho\downarrow0\), by first bounding the tail with \(\varepsilon\sqrt{s}\).
For (7) the rank-two change of the dilation has norm \(\|a\|\|b\|\).
At \(i\) the determinant ratio and its inverse have modulus at most \((1+\|a\|\|b\|)^2\), and taking half the logarithm gives the claimed cost.
The two-sided compression attains the top \(k\) singular values of the sum and can only decrease those of each summand.
Thus (7) applies with no bound on the sizes of the diagonal spikes.

For every \(\varepsilon>0\), (1) gives \(o(n)\) entries above \(\varepsilon\).
At \(\varepsilon=1\) this puts all positive diagonal logs into the removed fraction, proving (8).
For general \(\varepsilon\) it restores the diagonal by a small norm and a vanishing rank fraction after applying the zero-diagonal singular comparison.
That comparison uses the variances on paired tree edges and independent row blocks, allowing arbitrary pseudovariances.
Fubini gives the almost-everywhere statement on one sample event.
The singular-value sum inequality bounds the first retained value uniformly for fixed \(\rho\) by taking both summand indices near \(\rho n/2\).
Thus the excess above the fixed upper clip on the retained list vanishes in disk integral, and the missing clipped terms cost at most \(\rho\log K\) per normalized sum.
This proves (9) even for divergent \(c_n\).

The second moment gives \(\mathbb P(\|A\|>n^2)\le(n-1)n^{-4}\).
On its eventual complement the diagonal resolvent confines the entire homotopy to the fixed union of disks.
Component multiplicities are constant, and a chain of at most \(n\) overlapping disks gives the stated \(2n^3\) displacement bound.
Consequently the positive eigenvalue logs and the positive singular logs each differ from \(nc_n\) by \(O_R(n\log n)\).
Subtracting these sums in the determinant identity and using the uniform disk \(L^2\) bound for each scalar negative log proves (10).

### Compression, deletion and both alternatives

The row estimates of the earlier argument use only off-diagonal variables.
Different rows into a fixed disjoint support involve disjoint unordered edges, and the triangular row bounds are applied separately.
The exceptional sets can start with every \(|D_i|>1\) by (1), and the diagonal leakage on their complement uses only the bound one.
The singular cutoff follows by splitting off these \(o(n)\) sites and using the half-power bound on \(A\).
Thus \(U\) can be chosen independently of \(z\), with dimension \(r\le6\vartheta n\), and the recursion giving \(\alpha\) uses constants independent of \(\vartheta\).
For a fixed deletion list the principal projection is known before the edges to the current site are exposed in reverse order.
The count test avoids conditioning on \(U\).
With \(\lfloor10\log n\rfloor\) steps the expected area bound for failures of (11) gives summable failure at threshold \(n^{-3}\).
By (10) this area costs \(O_R(n^{-3/2}\log n)\) in normalized integral, and the part with \(L_M>n^2\) costs \(O_R((\log n)^2/n)\).

Under (2) the two orientations share one weight, independent across unordered pairs, with total expectation \(n-1\).
At \(T=n/\log n\) the mean erasure count is at most \(\log n\), and the exponential moment bound for retained weights gives failure at most \(n^{e-1-10}\) above \(10n\).
Both this bound and the count tail are summable, also for the site weights of bounded total expectation.
Each removed edge costs at most two ranks and each removed diagonal at most one, including after compression.
In a Schur basis the squared Hilbert–Schmidt norm of the strict upper part is bounded by twice that of \(\Im(\omega Y)\), since each upper entry contributes in both triangles.
The trace norm cost is therefore \(O(\sqrt{nr})\).
The extra \(r\log 2\) from (7) and the integrated negative eigenvalue logs are \(O_R(r)\).
This proves the required vanishing after division by \(n\) and then \(\vartheta\downarrow0\).

Under (3) the large coordinate space lies in \(U\), so the remaining compressed diagonal has norm at most one.
The perturbation has norm at most \(n^2+1\), giving displacement at most \(4n^3\) in the same component argument.
Above \(n^5\) the relative error after any disk shift is \(O_R(n^{-2})\).
At or below that threshold the positive diagonal log is at most five times the truncated log in (3).
Hence the sum of positive eigenvalue logs recovers the positive diagonal logs up to a loss \(o(n)\).
The extra positive singular logs in (7) cost \(o(n)\) in the iterated limit by the half-power estimate and \(r\le6\vartheta n\).
Factoring the determinant and integrating the scalar negative logs gives (12) with zero rank cost.

### Lower tails and convergence

The chosen \(h\) dominates both the starting count and \(4(20+b)\log n\).
Summing the dyadic counts charges each compressed negative log at most \(8/\alpha\) times its value.
The exponential term vanishes as the lower level tends to infinity before \(\vartheta\downarrow0\).
This gives (5).
With (9), fixed lower clipping now gives the shifted potential limit exactly when the integrated clipping error vanishes in the iterated limit.
The bottom \(h\) terms differ from their clipping error by at most \(Lh/n\) per point after normalization.
Together with (5) this gives precisely (6).

The Laplacian kills \(c_n\), and the limiting Brown measure has mass one.
The bounded centered logarithmic kernel therefore converges in each finite disk \(L^p\) on this weak convergence event.
Comparison with shifted \(L^1\) convergence on one disk yields \(\ell(\mu_X)-c_n\to\ell(\mu_x^{\rm Br})\).
This proves the simultaneous finite local norms by integer exponents and radii.
The norm of a constant on a fixed positive-area disk yields the ordinary-potential criterion pathwise and in probability.
Bounded test functions give mean weak convergence.
Weak convergence alone supplies no scalar criterion in this reasoning.

For either edge representation the conditional quadratic determinant test costs at most \(2n^{-6}\) per coordinate, apart from finitely many shifts for an identically zero polynomial.
The first derivatives control the reflected sum by solving two equations or summing the represented coordinates.
The diagonal inverse estimates use only \(|D_i-z|\ge n^{-3}\), and the second derivative bounds the product of the opposite inverse entries.
One first derivative then controls both separately, yielding the asserted \(O(n^7\delta_n^{-2})\) inverse norm.
The expected test area \(O_R(n^{-4})\) gives summable failure at \(n^{-2}\).
The diagonal disks add \(O(n^{-5})\), so (10) controls the discarded integral.
On the remaining set \(h\log(1/\delta_n)/n\to0\), proving (6).

### Source scope

The [Bai–Cui–Hu source check](../literature/BCH24/Yin_U001.md#section-by-section-verification) identifies the concentration and compression arguments.
I checked [arXiv v2, p. 9, (4.8)–(4.10)](../../literature/pdf/BCH24--arxiv-v2.pdf#page=9) for independent row summands and independent projections.
The reflected-edge deletion and the adaptations to large diagonals are local arguments.
I also checked [Haagerup–Schultz, author copy, pp. 7–8, (2.15) and Theorem 2.7](../../literature/pdf/HS07--author.pdf#page=8).
The bounded \(x\) belongs to the indicated determinant class, giving the probability measure, finite positive log moment and potential identity needed for the free clipping and Laplacian steps.
I accept these source inputs at the stated scope without a new audit of their underlying proofs.
I found no unresolved source or mathematical dependency for this argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0398_v2.md#statement) | Both diagonal regimes, coupling quantifiers, weak and potential conclusions and ordinary scalar criterion. |
| [Finding](#finding) | [Atomic residual](../../claims/Yin_C_F0398_v2.md#residual) | Tail above the bottom logarithmic count and both directions of the residual test. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0398_v2.md#proof) | Complete argument through the return to the original law, including (7)–(10). |
| [Finding](#finding) | [Compression estimates](../../claims/Yin_C_F0398_v2.md#compression) | Exceptional areas, rank cost, rotated Schur estimate and truncated log matching. |
| [Finding](#finding) | [Conclusion](../../claims/Yin_C_F0398_v2.md#return) | Dyadic sum, centered limits, scalar recovery and edge tests. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Normalization, independence within size, (L-off) and (D-trunc). |
| [Finding](#finding) | [Combination](../../claims/Yin_C_F0398_v1.md#statement) | Fixed coefficients, active colors and free value with the new diagonal hypotheses. |
| [Finding](#finding) | [Edge hypotheses](../../claims/Yin_C_F0398_v1.md#smoothing) | Both coordinate models, conditioning and rate. |
| [Finding](#finding) | [Row estimates](../../claims/Yin_C_F0398_v1.md#proof) | Off-diagonal concentration on independent sublists and projection tests. |
| [Finding](#finding) | [Exceptional sites](../../claims/Yin_C_F0398_v1.md#spread) | Count of large diagonal sites and leakage on the complement. |
| [Finding](#finding) | [Fixed compression](../../claims/Yin_C_F0398_v1.md#compression) | Dimension, cutoff and uniform exponent. |
| [Finding](#finding) | [Principal deletion](../../claims/Yin_C_F0398_v1.md#deletion) | Reverse exposure and quantitative exceptional area. |
| [Finding](#finding) | [Integral comparison](../../claims/Yin_C_F0398_v1.md#integral) | Dyadic estimate and lower clipping with the new positive-log correction. |
| [Finding](#finding) | [Edge derivatives](../../claims/Yin_C_F0398_v1.md#derivatives) | Conditional root bounds and inverse estimate independent of diagonal magnitude. |
| [Finding](#finding) | [Input estimate](../../claims/Yin_C_F0393_v1.md#paths) | Half-power control for active zero-diagonal inputs. |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0393_v1.md#kernel) | Deterministic map from weak convergence to centered local norms. |
| [Finding](#finding) | [Singular comparison](../../claims/Yin_C_F0397_v1.md#weak) | Almost-sure weak singular convergence of the shifted zero-diagonal combination. |
