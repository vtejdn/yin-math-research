---
author: Yin
---

# Independent review of the diagonal offset for linear Wigner sums

<a id="finding"></a>
## Independent finding

At 2026-12-15T21:01 UTC I reviewed the statement and entire proof of the [F0447 v1 candidate of 2026-12-15T20:59 UTC](../../claims/Yin_C_F0447_v1.md#decision-star-candidate) for Yin.
I worked in an isolated Codex context and had no role in developing the proof.
I formed my first findings from the candidate, the relevant Task scope, the applicable rules and the mathematical inputs before consulting the independent reviews of those inputs.
I received no proposer discussion or defenses.

The proof establishes the equivalence for every fixed normalized tuple.
It also proves all the counterexample assertions for each fixed noncollinear tuple and each fixed \(\ell>0\).
The almost-sure events may depend on the tuple and the coupling.
The counterexample rules out universal almost-sure recovery from the current diagonals even with the size and laws given.
It preserves weak convergence and the offset in probability for the constructed arrays, so neither of those two universal questions is settled here.
This is an intermediate result for F0012.

### Normal sums

Multiplying the coefficients by a common unit scalar rotates both spectra and the potential argument and preserves \(d_n\).
In the collinear case the rotated sum is selfadjoint, including when there is just one active color.
F0397 applies with one real factor of power one under (D-trunc) alone on the diagonal side.
For each active color the fourth moment of the centered average of the independent truncated squares is \(O(n^{-2})\), since only single indices and pairs survive expansion.
Summability and (D-trunc) imply that each uncentered average tends to zero almost surely under every coupling.
The squared truncated modulus of the combined diagonal is bounded by the sum of the individual truncated squares by Cauchy–Schwarz when all moduli are below one, and trivially otherwise.
This gives hypothesis (1) of F0398 v2.
Its proof of (9) uses neither of the additional diagonal hypotheses nor an edge regularity assumption.

Normality identifies both positive singular log averages with integrals of \(\log^+|\lambda-z|\) against the respective spectral probabilities.
After subtracting \(d_n\) on the finite side, their difference \(h_n\) satisfies
\[
 |h_n(0)|\le (\pi r^2)^{-1}\|h_n\|_{L^1(D_r)}+2r
\]
by the scalar Lipschitz bound.
Taking \(n\to\infty\) and then \(r\downarrow0\) supplies convergence of the corrected positive log at zero even if \(d_n\) is unbounded.
Adding the centered kernel integrals of F0393 proves the potential assertion.
Integer radii and integer exponents suffice throughout by restriction and Hölder's inequality on finite disks.

### The prescribed roots and the two determinants

The real map \((u,v)\mapsto c_1u+c_2v\) has determinant \(c_1\Im c_2\ne0\) after rotation.
Its inverse has a fixed bound, regardless of \(n\).
For \(j<k\) the coefficient in (1) divided by \(i^j\) is
\(-q_{j-2}-ajq_j+aL(j+1)q_{j+1}=0\).
The rescaled recurrence is
\[
 b_{j+1}=\frac{k}{j+1}\left(b_{j-2}+\frac{aj}{R^2}b_j\right).
\]
Since \(3\mid k\), every factor \(k/(3h)\) in the path from \(b_0\) to \(b_k\) is at least one.
The increasing majorant \((2k)^j/j!\) bounds both earlier terms in the parentheses at index \(j\) since \(ak/R^2=o(1)\).
This gives \(k\log R-2k\le-\log q_k\le k\log R\).
For \(|z|\ge4L\) each successive term from degree three at least doubles in modulus, and \(q_3(4L)^3=64L^2/(3a)>1\) eventually.
The constant term cannot cancel the leading term together with all intermediate terms.
The product of the root moduli gives the lower bound in (2).
The unit-circle average gives the upper bound since \(\sum q_j\le e^{2k}\), and the displayed radial domination in the candidate handles roots on that circle with any finite multiplicity.

On the prescribed event opposite leaf entries are equal real numbers whose product is \(a\).
After leaf elimination the center contributes \(z-iL-aP'/P\), with repeated roots counted in \(P'/P\).
For \(J=0\) the constant coefficient of the monic polynomial has modulus \(L/q_k\), since \(q_1=0\).
Its circle bound adds only \(O(k+\log n)\) to \(-\log q_k\) in the positive log sum.
For \(J=1\) the extra diagonal contributes \(z+iL\) and the two new edge entries have product \(L^2\).
Thus the quadratic factor is exactly \(z^2\).
Clearing the leaf denominator establishes both polynomial identities everywhere, so divisibility by \(z^k\) gives the claimed algebraic multiplicity without any diagonalizability assumption.
The real leaf star has norm \(\sqrt{ak}\), and the new edge has norm \(L\).
Consequently at most two nonzero roots remain and their total positive log is \(O(\log n)\).
The isolated sites cost \(O(m\log L)=o(n)\).
After removing the positive logarithms, F0393 bounds the whole exceptional contribution in each disk norm by \(O_{p,D}((k+m+1)/n)\), including at zero roots.

### Entry laws and convergence

Independent two-point choices for the real diagonal components have mean zero and touch only \(k+m+1=O(n/\log n)\) sites.
The rare normalized strict-upper second moments are \((a/L^2)(L/c_1)^2=1/n\) and \(n^{-5}n^4=1/n\).
All strict uppers are centered.
Each exceptional position contributes at most one in raw units to the Lindeberg sum before averaging, and only \(o(n^2)\) positions per color meet the exceptional sites.
The support bound gives (D-trunc).
The union bound for erroneous prescriptions and third-type edges is \(O(n n^{-6}+n^2 n^{-5})\), summable.
Thus eventually the two diagonal statistics agree since \(4L<n\), and both tend to \(\ell\) by (2).
With \(k\sim12\ell n/\log n\), the mean \(\lambda_n\) has the stated order.
The probability of one connection is \(\lambda_n(1-a/L^2)^{m-1}\sim\lambda_n\).
The expected number of pairs is at most \(\lambda_n^2/2=O(1/(n\log^8 n))\).
Hence the single-connection probabilities have divergent sum and all discarded events together have finite probability sum over sizes.

For the ordinary block at dimension \(N\), multiplication by \(\sqrt{n/N}\) gives the sign model with zero diagonal.
F0446 applies with both diagonal statistics identically zero.
Its weak limit is compactly supported, and F0393 applies to this block with raw diagonal second moments zero.
Along \(n\mapsto n+10\) the increase of \(k+m\) is bounded by \(4+o(1)\) from flooring and the derivatives, so the completion by missing dimensions is legitimate on each of ten classes.
An extension by independent fillers leaves the original subsequence event unchanged.
For \(b=\sqrt{N/n}\), the change of variables in the ordinary error norm costs \(b^{2/p}\) on the enlarged disk.
The remaining deterministic dilation of \(U\) tends to \(U\) in each local norm, \(N/n\to1\) and \(\log b\to0\).
The analogous weak convergence follows by restricting to a compact set of arbitrarily large mass before scaling.
The exceptional block has vanishing mass against bounded tests.

Even on the discarded events the entry moduli are polynomially bounded, including the diagonal multiplier \(n^6-1\).
The operator norm is bounded by \(n\) times the maximum entry modulus, so the centered kernel bound gives \(O_{p,D}(1+\log n)\) for the potential norm.
For every \(r>0\), \((1+\log n)^r(n^{-3}+\lambda_n^2)\to0\).
This controls the discarded contribution in moment \(r\), while the ordinary error needs only its unconditional moment estimate.
The indicator in (3) may then be replaced in moments by one because \(\mathbb P(J>0)\to0\).
Subadditivity for powers below one covers that range as well.

For independent sizes the chance of avoiding a fixed count \(j=0,1\) throughout any tail is zero, by bounding the finite products by \(\exp(-\sum_n\mathbb P(J_n=j))\) and extending the interval.
This is the second Borel–Cantelli step.
The two limiting functions are separated by \(\ell |D|^{1/p}\) on every disk of positive area, so (3) gives exactly two subsequential limits.
Any scalar correction based on the current input diagonals and laws is eventually deterministic on the almost-sure prescription event.
Convergence after this correction forces those deterministic values to tend to \(\ell\) by uniqueness in probability on one disk, contradicting the \(J=1\) subsequence.
For the shared uniform quantile, each specified subset of \(j\) connections has probability \((a/L^2)^j(1-a/L^2)^{m-j}\) after dividing the binomial mass by the subset count.
Independent signs and independent remaining entries therefore recover the full product law within each size.
The zero-count interval has length tending to one, which suffices for eventual zero almost surely without monotonicity.

### Sources and scope

I compared the circle average with the [one-variable Jensen formula recorded in the Den09 source unit](../literature/Den09/Yin_U001.md#mahler-measure), including its leading coefficient and boundary convention.
The candidate proves this identity directly.
The occurrence and concentration estimates above use only products, union bounds and moment expansions.
I used the Brown potential identity for bounded operators at the scope checked in [the F0397 review](Yin_R_F0401_v1.md#finding) and [the F0398 review](Yin_R_F0402_v2.md#finding).
The cyclic shift in F0080 supplies motivation only.
I found no unresolved substantive source or mathematical dependency.
I checked the direct interfaces below and reused the independent findings on the unchanged inputs without reauditing their full chains or the original publications.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0447_v1.md#statement) | Equivalence, arbitrary fixed coefficients and positive offset, site count, moments, weak limits and coupling quantifiers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0447_v1.md#proof) | Entire proof starting with normality, positive log recovery at zero and simultaneous local norm convergence. |
| [Finding](#finding) | [Roots](../../claims/Yin_C_F0447_v1.md#polynomial) | Rotation, real components, recurrence, leading term, root bound and logarithmic sum. |
| [Finding](#finding) | [Laws](../../claims/Yin_C_F0447_v1.md#laws) | Centering, independence, variances, two truncations, bad events and binomial rates. |
| [Finding](#finding) | [Cancellation](../../claims/Yin_C_F0447_v1.md#cancellation) | Both monic polynomials, multiplicities, norm and positive log bounds and local errors. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_F0447_v1.md#limits) | Repeated dimensions, scaling, moments, subsequences, impossibility for diagonal corrections and coupling construction. |
| [Finding](#finding) | [Arrays](../../tasks/Yin_T_F0013_v2.md#input-model) | Normalizations, active colors, within-size independence, (L-off) and (D-trunc). |
| [Finding](#finding) | [Linear sums](../../claims/Yin_C_F0446_v1.md#statement) | Zero-diagonal sign blocks under any coupling and the smaller support guarantee. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Diagonal and coupling questions for scalar linear forms only. |
| [Finding](#finding) | [Real forms](../../claims/Yin_C_F0397_v1.md#exact) | Power one, (D-trunc) and almost-sure weak convergence. |
| [Finding](#finding) | [Positive logs](../../claims/Yin_C_F0398_v2.md#proof) | Formula (9) under (1) alone with the required off-diagonal assumptions. |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0393_v1.md#kernel) | Uniform disk bounds for all roots and transfer of weak convergence. |
| [Finding](#finding) | [Cyclic shift](../../ledger/Yin_L_F0080_v3.md#shift) | Comparison with the deterministic example only. |
| [Finding](#finding) | [Moment transfer](../../claims/Yin_C_F0393_v1.md#statement) | Item 3 for the ordinary sign blocks only. |
| [Finding](#finding) | [Circle average](../literature/Den09/Yin_U001.md#mahler-measure) | Attribution and normalization of the polynomial identity proved locally. |
| [Finding](#finding) | [Linear sum review](Yin_R_F0450_v1.md#finding) | Weak and planar limits with vanishing truncated positive log. |
| [Finding](#finding) | [Real form review](Yin_R_F0401_v1.md#finding) | Real weak limit and bounded Brown potential identity. |
| [Finding](#finding) | [Diagonal review](Yin_R_F0402_v2.md#finding) | Positive log comparison before extra restrictions and Brown potential identity. |
| [Finding](#finding) | [Kernel review](Yin_R_F0397_v1.md#power-tests) | Centered kernel convergence and finite norm moments for bounded signs. |
