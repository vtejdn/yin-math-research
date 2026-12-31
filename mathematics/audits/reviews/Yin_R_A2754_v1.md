---
author: Yin
---

# Finite compressions determined by a kernel diagonal

## Finding

At 2026-12-31T15:51 UTC an isolated agent outside proof development independently reviewed the entire statement and argument of C2768 v1.
The initial inputs were its mathematical text, the mathematical text of C2767 v1 and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract).
No earlier findings, development discussion or author defenses were consulted.
The proof is valid at the stated scope, including the application with the indicated results of C2767 as inputs.
Neither lower-bound question of the contract is settled by these comparisons.

### The two counts

The polar decomposition of the injective square \(T\) gives final support of full finite trace, hence \(T^*\) is injective.
The gap gives closed range for \(L^*\), so a last-coordinate vector in this range must vanish.
This proves injectivity of \(D\) by the projection formula and makes the two finite numerators positive definite.
Congruence by the inverse square root of the denominator reduces the strict generalized count to the ordinary spectral subspace dimension.

The image under \(E^*\) of the row subspace lies on \((\operatorname{supp}E)^{-1}F\), with at most \(d|F|\) sites.
Its projection estimate is strict even at \(u=1/2\) since the starting quotient is strict.
In reverse, the truncated geometric sum has support in \(S^nF\) since the terminal \(E\) costs one factor and \(e\in S\).
The error relative to \((I-\Pi)Jw\) is at most \(\sqrt u\|w\|\) by the isometry of \(L^*Z^{-1/2}\) and \(EE^*\le Z\).
Adding the strictly smaller projection error gives \(\|L^*v\|>\|w\|/2\) even at \(u=1/16\), hence injectivity and quotient strictly below \(16u\).
The ceiling costs at most one factor \(d\), including \(d=1\).
Both estimates hold before taking suprema with the new support size in the denominator.
For the inverse \(s\)-moment, the interval \([2^{-k-1},2^{-k})\) contributes at most \(2^{(k+1)s}N(2^{-k})\) per site.
The count bound of order \(s+1\) suffices, and the reverse moment-to-count bound follows termwise.
The polynomial loss in (2) is absorbed by increasing the exponent in the simultaneous condition.

### Support per independent column

For \(0<\theta\le\log 2\), mean loss at least \(2\theta\) forces a fraction at least \(\theta/\log 2\) with loss at least \(\theta\).
Such eigenvalues satisfy \(t\le 2^{-j}(\theta^{-1}-1)<2^{-j}/\theta\).
With \(\theta=h_j/(2Cm)\), summing the separate dimension bounds costs exactly the sum of the support sizes, regardless of overlaps.
The lower bound \(h_j\ge2^{-j}/4\) absorbs this additional factor into the exponential rate.
The case \(2u>1\) gives full scalar count, and equality \(2u=1\) remains covered by (2).

Conversely \(u=C2^{-j}/h_j\ge C2^{-j}/\log 2\) makes the loss \(u^a\) at worst exponential when \(u\le1/16\).
Half the positive density bound is attainable on some finite set by the definition of supremum.
On a real basis of the resulting spectral subspace the denominator and \(16u\) times the denominator minus the numerator are both positive definite.
This open condition survives rational approximation and clearing denominators, including for complex combinations.
The one block thus retains the required rank per site, and \(f_j(t)\ge h_j/(2(h_j+16C))\) controls \(b_j/m\) up to a constant.
For \(u>1/16\) a single coordinate suffices since \(h_j<16C2^{-j}\).
Right cosets give weighted averages for finite counts in an overgroup, and sets in the original group preserve the reverse inequality and the trace law.

### Trace recovery and the wreath example

For each compression eigenvector the spectral variance equals its squared leakage outside \(F\).
Summation gives (5) since \(D\delta_x\) has coefficient \(d_g\) at \(gx\).
The difference \((t+2^{-j-1})^{-2}-(t+2^{-j})^{-2}\) is uniformly positive on \([0,1]\) for fixed \(j\).
Approaching the supremum in (4) therefore forces each support boundary ratio to vanish.
The symmetric difference estimate extends this to every fixed finite list of words.
Choosing one right coset by the weighted mean of the sum of these ratios controls the entire list on the same translated set in \(H\).

Conversely square summability gives countable support and a summable majorant in (5), so a Følner sequence in \(H\) gives continuous trace convergence by the Taylor bounds and polynomial approximation.
Continuous minorants of \(\mathbf1_{[0,u)}\) avoid any assumption at an atom at \(u\).
The preceding fraction estimate with \(\theta=h_j/2\) now gives (3).
For each \(\epsilon>0\) convexity bounds every regularized inverse moment above by the regular trace and the sequence attains it in the limit.
Taking suprema over \(F\) and \(\epsilon>0\) in either order gives the extended equality by monotone convergence.

The wreath boxes have right boundary ratio \(1/(2n+1)\) for each shift or lamp generator, so inversion and the coset argument apply.
The original \(m=1\) loss equals the first transformed loss by C2767, and its polynomial lower bound contradicts \(h_j\le2^{-j}\tau D^{-1}\) for finite inverse trace.
For the second transformation, full coordinate blocks in C2767 (5) cover \(s\ge1\) and domination by the first inverse power covers \(0<s<1\).
Every exponential support bound fits (7) since \(Bj-\eta j^3\) is bounded above.
Thus (8) excludes the comparison already for \(I_j=\{j\}\), while (6) gives absolute summability of the differences.

The cited C2767 statements supply the required hypotheses and normalizations.
I found no missing substantive source input in the local deductions.
This review checks the use of C2767 without reauditing its upstream proofs or sources.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2768 v1 statement](../../claims/Yin_C_A2768_v1.md#statement) | All hypotheses, both counts, the simultaneous moments, support equivalences, subgroup criterion and wreath conclusions. |
| [Finding](#finding) | [C2768 v1 argument](../../claims/Yin_C_A2768_v1.md#argument) | Entire proof including strict thresholds, support costs, coset and trace arguments and the C2767 applications. |
| [Finding](#finding) | [C2767 v1 statement](../../claims/Yin_C_A2767_v1.md#statement) | Applicability of the loss normalization, unchanged first projection, second transformation bounds and wreath obstruction. |
