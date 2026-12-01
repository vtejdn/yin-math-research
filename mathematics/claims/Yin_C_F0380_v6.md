---
author: Yin
---

# All dyadic sizes at a nonresonant center for general critical Wigner colors

<a id="statement"></a>
## Almost-sure comparison along the full dyadic sequence

Under the exact original critical-or-bounded Wigner assumptions of the [positive first-factor theorem](Yin_C_F0380_v3.md#statement), take a fixed nonreal \(z\) satisfying its free pulse test whenever the first upper law is unbounded.
Then under every size coupling the ordinary normalized logarithm of \((\alpha+W_{1,N})B(W_N)-z\) converges almost surely to \(u(z)\) along the entire sequence \(N=2^j\).
In particular this holds outside the [algebraic exceptional curve](Yin_C_F0380_v5.md#statement) for any real selfadjoint \(B\), and at every off-axis center in the sign-odd case.
The full-size convergence in probability and full almost-sure limsup already follow from the positive first-factor theorem.
A different probability-one event may be used for each fixed center.

<a id="argument"></a>
## Summable background guards and a growing word approximation

Use the conditional-small background of the [critical restoration](Yin_C_F0380_v3.md#base), \(T=K\sqrt N\) with the same small fixed \(K\), and its fixed \(m\)-channel word-chain inverse.
All its needed fixed norm guards fail with summable probabilities on the dyadics.
For a symmetric unbounded color, the [GOE trace comparison](Yin_C_F0373_v5.md#core-norm) bounds the core below raw \(\sqrt N/\log^3(N+3)\) by \(2+\epsilon\) except with summable probability even through all sizes.
The conditional variance is at most \(1+O_K(N^{-3/2})\); division by its upper standard-deviation bound before the trace comparison changes the limit by \(o(1)\).
Triple intermediate-edge incidence costs \(O_K(N^{-1/2}\log^{27}(N+3))\).
For a bounded, possibly nonsymmetric upper law the zero-diagonal matrix has norm at most \(2+\epsilon/2\) in probability as used in the background theorem.
The norm is convex in the independent bounded real raw coordinates and has Euclidean Lipschitz constant \(\sqrt{2/N}\).
The [bounded-product convex concentration bound](Yin_C_F0187_v2.md#argument) therefore gives an exponentially small upper tail above \(2+\epsilon\), by centering at the median (or the mean by integration of the same concentration bound).
For each original diagonal color and fixed \(\epsilon>0\), \(\sum_j 2^j\Pr(|\zeta|>\epsilon 2^{j/2})<\infty\) by integrating the tail of \(|\zeta|^2\) on adjacent geometric intervals.
This makes the normalized diagonal norms \(o(1)\) almost surely on dyadics under every coupling.
The binomial flag count is \(O_K(\sqrt N)\) outside a summable dyadic event by its tail bound.
Rank transfer of the [original weak laws](Yin_C_F0186_v4.md#statement), uniform approximation to the selfadjoint sandwich, and the negative-index correction in the background proof now give the base log almost surely along all dyadics.
The estimates also give a fixed bound for the affine inverse on the fixed guards.

For any fixed \(H>0\), on these guards the probability that the background affine inverse at a uniform site's diagonal channel block differs from the free vacuum \(G\) by more than \(\log^{-H}(N+3)\) is \(O_H(N^{-c})\), allowing also a separate summable dyadic global failure probability.
Here are quantitative details which permit the increasing accuracy.
Use a Neumann polynomial in \(I-L^* L/b\) times \(L^*/b\) for the inverse of the finite affine pencil \(L\) and its free evaluation.
Choose \(b\) above their common squared norm ceiling.
A fixed lower singular bound on the guards permits degree \(d=O_H(1+\log\log(N+3))\) in the colors with error at most a tenth of the required tolerance.
By the affine expansion the sum of absolute word coefficients, including the fixed channel constants, is at most \(C^d\).

<a id="moments"></a>
## Uniform site moments for these words

For the unbounded background colors cut their conditional-small raw entries additionally to zero above \(N^{1/8}\), preserving symmetry and taking zero diagonals now for all colors.
Fixed bounded colors need no extra upper cutoff.
The clipped zero-diagonal norms have a common fixed bound outside a summable dyadic event by the same core estimate and bounded-product estimate.
The expected normalized squared Hilbert-Schmidt difference from the true background for each color is \(O(N^{-1/8})\), including \(O(N^{-1})\) for the true diagonal.
Indeed the raw conditional second moment above \(h=N^{1/8}\) is \(O(1/h)\) by the cubic tail upper bound and the uniformly positive conditional denominator.
On the common norm guards, telescoping a word of length \(d\) bounds its normalized Hilbert-Schmidt difference by \(d C^d\) times the sum of the color differences in that norm.
At a uniform site independent of these inputs the mean squared diagonal error restricted to the guards is thus \(N^{-1/8+o(1)}\), also for the polynomial with coefficient sum \(C^d\).

For completeness expand a diagonal word in the additionally clipped zero-diagonal variables at a fixed root.
All strict-upper inputs are centered; a singleton colored edge gives zero.
For an edge of multiplicity \(k\ge2\) its normalized absolute moment is at most \(C^kN^{-k/2+(k-2)/8}\), and its normalized variance is \(N^{-1}(1+O(N^{-1/8}))\).
For a connected shape on \(v\) vertices with \(e\) distinct colored edges and total length \(l\le2d\), summing with its root fixed costs at most
\[
      C^l N^{-(e-v+1)-(1/2-1/8)(l-2e)} .
\]
There are at most \((2d+2)^{O(d)}=N^{o(1)}\) shapes for one word or for two joined at their fixed root.
The leading single-word shapes are precisely the trees with each colored edge traversed twice; their contour pairings are the free colored noncrossing pairings.
Their label and variance errors are \(O(d^2/N+dN^{-1/8})\) per shape up to \(C^d\).
All other shapes have at least one of the nonnegative integer deficits in the exponent positive.
For a variance subtract the product of means.
Only pairs sharing a colored edge contribute; in a doubled tree each closed walk traverses any edge it uses an even number of times, so a shared edge prevents that leading shape.
Both joint and product expectations obey the displayed absolute bound (split edge moments have at most the same power).
These bounds and the polynomial coefficient sum give a squared site error from its free word polynomial tending to zero at a power rate, still after multiplication by any fixed logarithmic power.
Together with the telescoping comparison and the uniform approximation this proves the site assertion.

<a id="return"></a>
## Growing the amplitude cap while retaining every original amplitude

Use \(L_N=\log(N+3)\) as the temporary upper cap in units of \(\sqrt N\).
For each relevant unbounded color the ideal diagonal pair determinant is \(p_j(t)p_j(-t)\).
It has constant term one and no real zero by the pulse hypothesis or positivity of the unperturbed first factor.
Its modulus on the whole real axis is bounded below by a positive constant: a nonconstant polynomial tends to infinity in modulus and a constant one equals one.
The matrix block has norm \(O(1+|t|)\) in dimension \(2m\), so its smallest singular value is at least \(c(1+|t|)^{-(2m-1)}\).
Use the site tolerance \(\log^{-(2m+2)}(N+3)\).
For \(|t|\le L_N+K\) the resulting on-site and off-site errors, respectively \(O(L_N\log^{-(2m+2)}(N+3))\) and \(O(L_NN^{-1/32})\), preserve half the uniform floor on this interval.
For the off-site bound use the [fourth-trace random restriction](Yin_C_F0373_v13.md#selection) of the finitely many bounded affine-inverse blocks, with its polynomial exceptional probability and \(O(N^{1/4})\) expected geometric deletions on the guards.
The total retained determinant comparison now costs at most \(O_K(\sqrt N\log\log(N+3))\) downward before normalization.

On the global guards the expected number of suppressed edges divided by \(\sqrt N\) is \(O(N^{-c'})\) for some \(c'>0\): collisions cost \(O_K(1)\), geometry costs \(O_K(N^{1/4})\), and the fixed-accuracy site count is replaced by the polynomial probability just proved.
The site estimate here is charged only on the common guards, which are independent of flags before the sampled restriction.
Global guard failures with only a dyadic summability bound are charged once at each dimension.
The [two actual restoration stages](Yin_C_F0380_v3.md#return) now cost \(O(N^{-c'})+O(L_N^{-4})\) in failure probability outside these guards, reducing \(c'\) as necessary.
Indeed each suppressed original draw has conditional cost \(O(N^{-2}+T^{-1})\); the far draws have expected count \(O(N^2(L_N\sqrt N)^{-3})\) and each has conditional cost \(O(N^{-2}+(L_N\sqrt N)^{-1})\).
The selections, categories and the stopped tests use the same exposure as in that proof and every original amplitude is returned.
Both costs sum over the dyadics since \(L_{2^j}\) grows linearly in \(j\).
The per-size moderate loss after division by \(N\) is \(O_K(\log N/\sqrt N)\).
The first Borel--Cantelli lemma, the dyadic background limit and the pathwise upper bound prove the assertion under every coupling.

## Current assessment
[Selected decision](#decision-all-dyadic-reviewed)

## Assessment history

### Decision all-dyadic-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T21:33 |
| status | open |
| reason | Growing word accuracy and a logarithmic amplitude cap give summable dyadic errors even when the degree at infinity of the pulse polynomial drops. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Whole dyadic comparison](#statement) | Every prescribed nonresonant nonreal center under the general critical-color hypotheses. |
| argument | [Summable guards](#argument) | Only second moments on the original diagonals, nonsymmetric bounded upper colors and the growing Neumann approximation. |
| support | [Uniform physical words](#moments) | Extra symmetric clip, quantitative rooted trees and their variances up to logarithmic-logarithmic degree. |
| support | [Original amplitude return](#return) | Nonvanishing polynomial floor on a growing amplitude cap and summable two-stage restoration costs. |

### Decision all-dyadic-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T21:35 |
| status | proved |
| reason | Increasing the accuracy of the background word approximation permits a logarithmic cap in the two-stage restoration, whose failure costs then sum over every dyadic size. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Whole dyadic comparison](#statement) | Every fixed nonreal point satisfying the free pulse hypothesis under the original critical-or-bounded laws. |
| argument | [Original background](#argument) | Summable guards, finite diagonal second moments and a logarithmic-logarithmic word degree. |
| support | [Restoration](#return) | Uniform polynomial floor, growing cap and summable return of all true amplitudes. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0386_v6.md#all-dyadic-nonresonant) | Original laws, site moment rates, uniform pair floor and every dyadic size. |
