---
author: Yin
---
# Polygonal approximation of both endpoints in logarithmic potential order

## Finding

At 2026-12-20T13:10 UTC an isolated Codex reviewer for Yin checked the full statement and argument of [C949 v1](../../claims/Yin_C_A0949_v1.md#decision-initial) registered at 2026-12-20T13:07 UTC.
The reviewer had no part in proof development and received the fixed claim, its named inputs, applicable rules, the human requirements and [Task scope](../../tasks/Yin_T_A0009_v1.md#contract).
No development dialogue, defense or earlier finding on C949 entered the review.
After forming the findings from the argument and sources, the reviewer compared the scalar passages in [R807](Yin_R_A0807_v1.md#finding), [R904](Yin_R_A0904_v1.md#finding) and [R905](Yin_R_A0905_v1.md#finding) for the three dependencies.

The argument proves the stated equivalence, the quantitative area estimate, global convergence and the coupling assertion.
No mathematical gap or unresolved attribution was found at this scope.
This review covers the planar probability result only, leaving any matrix realization and completion of the Task outside its scope.

### Area estimates and pointwise order

For the scalar logarithm the Riesz measure in C852 (8) is a unit atom at the pole, by the flux \(2\pi\) around it.
The mean at a smaller radius tends to the value at the center when the pole is elsewhere, giving \(\log\max(r,|z-w|)\) at every \(r>0\), including equality of the radii.
For a pole at the center the mean is \(\log r\) directly.
The mean is bounded below by \(\log r\) and its integrand's positive part by \(\log^+(|z-w|+r)\), so integration against the law of \(w\) is legitimate at each fixed radius.

The monic polynomial with the children as roots gives the prescribed polygon potential.
Inside and outside the circle the logarithmic series uses respective moduli \(t^k\) and \(t^{-k}\).
With area element \(2\pi r^2t\,dt\) after taking the angular bound, the denominators are \(kj+2\) and \(kj-2\).
They are bounded below by \(kj\) and \(kj/3\), respectively, including \(k=3,j=1\), so the normalized error is bounded by \(16r^2 k^{-2}\sum_{j\ge1}j^{-2}\).
The normalized positive kernel integrates to \(4\int_0^r s\log(r/s)\,ds=r^2\).
Each child receives its parent's weight divided by \(k\), cancelling all intermediate potentials almost everywhere.
The zero mean of the roots of unity gives conditional second moment \(|a|^2+r^2\).
These two telescoping sums prove (3) and the energy identity even with repeated labels, zero radii and unequal depths in the mixture.

The scalar argument of C947 applies to both marginals.
On \(|z|\le B\), the upper tail is uniformly negligible since \(\log^+(B+|w|)=o(|w|^2)\) at infinity.
Cutting off distances below \(\eta\) costs at most \(\pi\eta^2/2\) in area per probability.
Weak convergence between the cutoffs therefore gives local \(L^1\) convergence.
The bounded energies and diverging minimum \(k\) now imply \(G\to D\) locally in \(L^1\) and \(D\ge0\) almost everywhere.
Shrinking disk averages of each potential recover its value by the decreasing circle means, even at \(-\infty\).
This gives order everywhere without subtracting two infinite values.

For any ordered pair, subtracting \(\log r\) in each angular average gives the nonnegative kernel \(\log^+(|w|/r)\).
C946's radial integral gives \(|w|^2\) with the normalization above.
Subtracting the two finite limits on exhausting disks gives (4) by positivity, and the flux identity gives its factor \(4\) in the Laplacian.
Convergence of both second moments makes the total masses of \(G\) converge to that of \(D\).
Outside any fixed disk the tail integrals thus converge too, proving global \(L^1\) convergence by taking a large disk.
For \(\mu\) supported in radius \(R\), the angular difference at any \(b>R\) is nonnegative and equals \(-\int\log^+(|w|/b)\,d\lambda(w)\).
Hence \(\lambda\) is supported in radius \(R\) and \(D\) vanishes almost everywhere outside it, also for \(R=0\).

### Testing the envelope and separating the pair

A neighborhood excluding the convex hull uses finitely many test coordinates on the two marginals.
Its projected target is outside the closed projected hull, so strict separation gives (5) with finite left side.
On the plane a single step at a fixed root with admissibly large \(k\) and radius tending to infinity rules out \(b<0\) in the terminal test.
No sign condition on the root test is needed.

Zero radius gives monotonicity and the quadratic mean identity bounds \(g_j-b|x|^2\) between the bounds for \(h\) on the plane.
The compact case has constant bounds.
Clipping a radius to the available boundary distance is continuous in the center, including when that distance is zero.
Reverse Fatou on the resulting bounded sets gives upper semicontinuity at each stage.
The decreasing limit is upper semicontinuous and satisfies the submean inequality by bounded convergence at each fixed circle.

A radial smoothing of the limit dominates it by the submean inequality, and upper semicontinuity bounds the pointwise upper limit by the original value as the smoothing radius decreases.
On the enlarged disk the positive margin \(\epsilon\) permits smoothing and a cutoff constant near the smaller disk, which carries both measures and the area density.
On the plane, for each fixed smoothing radius, the smoothed bounded remainder has bounded derivatives through order two.
The two cutoff derivative terms in \(\Delta(q\chi(\cdot/L))\) are bounded on their support by constants times \((1+L)/L\) and \((1+L^2)/L^2\).
Thus the area integral passes to the limit by (4), yielding \(4\int q\,d(\mu-\lambda)=\int D\Delta q\,dA\ge0\).
The probability integrals admit a common quadratic bound for smoothing radii at most one.
This verifies (6) in both settings.

For each fixed depth, the same \(k\) is used in each subtree and their finitely many costs can approach their separate infima simultaneously.
Rounding a uniform angle gives exactly the discrete law and converges pointwise in angle.
At varying centers the clipped radii converge, so the inductive upper limit applies to every resulting child sequence.
The common local upper bound permits reverse Fatou for these simple functions.
For every fixed \(x,d\), arbitrarily large \(k\) satisfy both restrictions for the chosen \(\delta\).
The infimum in (5) is therefore at most \(f(x)+g_d(x)\) for every \(d\), hence at most \(f(x)+g_\infty(x)\).
Integration against \(\lambda\) and (6) contradict strict separation without a measurable choice of trees.

Rational approximation of the finite weight vector preserves any prescribed finite test tolerance, including for the two second moments.
The countable tests and tightness then give the claimed sequence as \(\delta\downarrow0\).
This works separately for each enlarged disk, using restrictions of the same plane tests as the margins decrease.

### Coupling and source scope

Marginal tightness gives joint tightness, and conditioning first on the chosen tree gives the endpoint martingale identity even at coinciding roots.
The uniform second moment bounds imply uniform integrability of \(y-x\).
Hence all bounded continuous root tests pass to a weak limit and determine the zero conditional drift.
The test \(\bar x\) follows by truncation since \(|x|\,|y-x|\) is integrable by Cauchy–Schwarz.
Expansion gives mean squared displacement \(m_2(\mu)-m_2(\lambda)\), including zero.

The title page and pp. 21–23 of Ghoussoub, Kim and Lim, arXiv:1906.11635v1, confirm the attribution.
Definition 3.6 uses successive uniform directions, Lemma 3.7 iterates the infimum of spherical means, and Lemma 3.8 separates weighted terminal laws at a fixed initial law.
C949 proves the pair separation, second moment approximation and finite polygon bounds itself.
No stopping theorem or measurable selection from that source is used or certified here.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C949 statement](../../claims/Yin_C_A0949_v1.md#statement) | All finite second moment pairs, (1)–(3), rational weights, shrinking disk margins, area convergence and martingale coupling. |
| [Finding](#finding) | [C949 argument](../../claims/Yin_C_A0949_v1.md#argument) | Whole argument in both directions, including (4)–(6), the plane cutoff, pair separation, discrete recursion, depth restrictions and passage to the limit. |
| [Finding](#finding) | [C852](../../claims/Yin_C_A0852_v1.md#subharmonic-functions-and-circle-means) | Formula (8) for the scalar logarithm and the normalized Laplacian. |
| [Finding](#finding) | [C946](../../claims/Yin_C_A0946_v1.md#the-brown-term-and-the-positive-scales) | Angular integration and radial second moment calculation for finite second moment laws. |
| [Finding](#finding) | [C947](../../claims/Yin_C_A0947_v1.md#recovering-the-part-at-scale-zero) | Truncation for local area convergence and recovery of pointwise potential order. |
| [Finding](#finding) | [GKL20 source note](../literature/GKL20/readme.md#yin) | Identification and stated scope of the comparison. |
| [Finding](#finding) | [GKL20 v1](../../literature/pdf/GKL20--arxiv-v1.pdf#page=21) | Title page and pp. 21–23, Definition 3.6 and Lemmas 3.7–3.8 for the method. |
