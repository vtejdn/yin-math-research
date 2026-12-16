---
author: Yin
---

# Independent review of the reduction of coordinate exceptions

## Finding

At 2026-12-15T20:03 a separate Codex reviewer for Yin checked the full [candidate](../../claims/Yin_C_F0434_v1.md#decision-exceptions-candidate), including the random application.
The reviewer took no part in development and formed the initial findings from the statement, proof, Task interfaces and necessary mathematical inputs before consulting earlier assessments or source checks.
No development dialogue or proposer defense was supplied.

**Mathematical conclusion.**
The reduction and the Wigner application hold at the stated scope.
For \(k=|J|>0\), \(l=\lceil k/4\rceil\) is admissible.
On the range of \(H\), \(P\) inverts \(H\) with values in \((\ker H)^\perp\), and it vanishes on the orthogonal complement of the range.
Thus \(PH=I-Q\) and the squared exterior norm of \([P,aQ]\) is \(\operatorname{rank}H\) for every \(a\).
At most \(l-1\) rows of the concatenation on \(J\) can exceed the threshold in (4).
Finiteness lets one force every nonzero kernel row on \(J\) into this same exceptional set, independent of all triples.

For \(y\in V_0\) approximating \(v_{F^c}\) within \(\epsilon\), use \(w=(zI-X_{F^c,F^c})y\in W\).
The exterior residual gives \(\|Hv_F-w\|\le(1+n^B+R)\epsilon\) since \(F^c\subset S^c\).
Approximating by \(y+Pw\) leaves error \(P(Hv_F-w)\) on \(J\setminus J'\), where the restricted inverse has squared Hilbert–Schmidt norm at most \(kn/(cl)\le n^2/c\).
All remaining errors on \(F\) are free coordinates on \(S\cup J'\).
The residual itself is unchanged, so the displayed tolerance multiplier works even at \(\epsilon=0\).

Since \(\dim W\le2\dim V\), each step increases dimension by at most a factor of three and leaves fewer than \(k/4\) sites.
After at most \(1+\log_4 k\) steps the dimension is at most \(3k^{\log_4 3}d\), and the logarithm of the tolerance multiplier is \(O_{B,c,R}((\log n)^2)\) for \(n\ge2\).
Empty \(J\) needs no step and zero initial dimension stays zero.
Summing over the families gives \(O((\log n)^A n^{1/10+\log_4 3})=o(n)\) extra dimensions, and the log loss is \(o(t)\) uniformly in the specified range.

**Random inputs.**
The simultaneous support tests in [F0399, items 1–2](../../claims/Yin_C_F0399_v1.md#proof) precede the choice of any initial set.
At a first crossing, disjoint additions have total size between \(m\) and \(5m\), hence \(m/4\le\sum l\le5m\).
The union with the initial set fits within \(6m\) and contains the large diagonal sites.
The same Gaussian witnesses give at least \(m/10\) large sites with probability bounded below uniformly, since each of \(\lceil m/4\rceil\) selected sites succeeds with probability above \(0.46\).
On that event the exterior cost is at least \(c'm\), contradicting its expectation bound \(5cm\) for sufficiently small \(c\).
Thus on one event each admissible initial set has an enlargement \(S\), which can depend on that set.
Substituting \(Y_j=c_j Z\) preserves the stacked row norms and annihilates the exterior input term.

The indicator of any required diagonal exception at \(i\) is bounded by \(\sum_j\min(1,|W_{j,ii}|^2)\).
The count \(N\) has mean \(o(n)\) and independent indicators within each size, so \(\mathbb E e^N\le\exp((e-1)\mathbb EN)\) gives summable tails at every fixed positive fraction.
Off the diagonal, centering and independence across colors give second moment \(1/n\) in each orientation.
The probability of norm above \(n^2\) is at most \((n-1)/n^4\), and the remaining diagonal contributes at most one on \(S^c\).
These estimates permit arbitrary cross-size couplings for each fixed sufficiently small \(\theta\).

**Sources and limits.**
The [scalar row](../../claims/Yin_C_F0398_v1.md#proof) and [support estimates](../../claims/Yin_C_F0398_v1.md#spread) underlying F0399 use off-diagonal inputs for the simultaneous tests.
Their [recorded BCH24 source check](../literature/BCH24/Yin_U001.md#section-by-section-verification) covers §4.1 (4.8) and §4.2 Lemma 4.1.
No logarithmic diagonal hypothesis or new external result is needed for this application.
I found no missing source at this scope.
This review concerns the affine estimate only and establishes no planar convergence or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0434_v1.md#statement) | All triples, fixed family data, dimension and precision across families. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0434_v1.md#inverse) | Joint inverse and kernel test, residual restriction, iteration and limiting bounds. |
| [Finding](#finding) | [Wigner application](../../claims/Yin_C_F0434_v1.md#random) | Full application, including sample-dependent initial sets and the norm bound. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Affine application and scope relative to the exploratory objective. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Scaling, within-size independence, centering, second moments, (L-off) and (D-trunc). |
| [Finding](#finding) | [Common exterior estimate](../../claims/Yin_C_F0399_v1.md#proof) | Items 1–2, including simultaneous support tests, enlargement and specialization of (2). |
