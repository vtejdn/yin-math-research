---
author: Yin
---

# Independent review of odd subdivisions of a matrix of unitaries

## Finding

At 2026-12-24T20:15 UTC I found the full statement and argument of [C1763 v1](../../claims/Yin_C_A1763_v1.md#decision-initial) correct, including (1)–(4).
I reviewed the proposal through its initial decision of 2026-12-24T20:13 UTC as an isolated agent with no role in its development.
I read the fixed proposal and then the cited mathematical inputs at their points of use, without proposer discussions, defenses or earlier findings on this submission.
This finding covers the subdivision result and its interfaces only.

### Construction, norm and mass

Internal sign changes preserve the product of the scalar signs along each path, so clearing all signs up to the final edge leaves precisely \((-1)^{r_e}u_e\).
The two consecutive choices of \(r_e\) therefore realize either coefficient with positive group labels.
The disjoint interiors and distinct row and column endpoints force each cycle to traverse at least two complete paths, even for repeated terms.
For \(s=2^{-1/2}\) the sum of neighboring weights at an interior vertex is \(3s\) times its weight since \(s+s^{-1}=3s\).
The excess of the first neighbor's weight over \(s\) is \((1-s^2)s^{2r_e}/(1+s^{2r_e+1})\).
It decreases with \(r_e\), so the weighted quadratic form estimate with at most three incident unitary terms gives exactly (1).

The inverse of each difference block takes partial sums, so \(-K^{-1}V\) copies the original column coordinate and \(-UK^{-1}V=B\) with all cancellations retained.
The shears and the inverse difference block use only the stated ring operations.
Both kernel dimensions survive the invertible changes by polar decomposition.
The graph lift has squared metric \(I+D_c\) and its image under \(T\) has norm \(\|Bz\|\) on a lift of \(z\).
On the spectral space through \(t\), projection of the lifts onto the corresponding low space of \(|T|\) is injective, including at a threshold atom.
Subtracting equal kernel traces proves (2), with the improved threshold since \(D_c\ge rI\) when every column occurs.

### Kernel volumes

The metric calculation in [C347 v7](../../claims/Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) uses polar decomposition, determinant multiplicativity in finite tracial corners and the inverse of the complementary Schur pivot.
These steps apply in the stated algebra without the arithmetic hypothesis used elsewhere in C347.
The logarithms of the invertible triangular factors vanish, and zero padding adds only identity metrics on the extra kernel directions.
As in the [two-shear formula of C1725](../../claims/Yin_C_A1725_v1.md#the-determinant-correction), the right shear costs the volume of its inverse on the kernel and leaves the range unchanged.
The left shear costs the volume of its inverse adjoint on the adjoint kernel.
For \(z\in\ker B\) and \(w\in\ker B^*\), the copies on each path have disjoint new coordinates and entries \(z_{j_e}\) and \(-u_e^*w_{i_e}\), respectively.
Their squared metrics give the two compressions in (3) with the inherited traces and factors \(1/2\).
The corrections are finite even when the original log integral is \(-\infty\).
Each diagonal weight lies between zero and \(3\max_e r_e\), with zero weights for the empty list.
At degree three on both sides, counting incidences forces equal sizes, hence equal nullities, and equal lengths give \(3rI\) on both sides.
Square injectivity forces both kernels to vanish.

### Spectral thresholds

The recurrence gives \((-1)^r f_{2r}=\cos((2r+1)\theta)/\cos\theta>0\) and \((-1)^r f_{2r-1}=-\sin(2r\theta)/\cos\theta\).
Thus each internal block retains \(r\) negative directions throughout the stated open interval.
The endpoint cofactors are \(f_{2r-1}\) on the diagonal and \(1\) across the path.
After positive rescaling, each return adds \(\sin(2r\theta)/\cos\theta\) to its diagonal and the crossing contributes \(-u_e\) at the row end.
The resulting diagonal is between \(\phi_1(x)I\) and \(\phi_3(x)I\) after isolated vertices are removed.
Negative dimension is invariant under invertible congruence by the strict quadratic form characterization, which also gives the required order reversal.
The \(r|E|\) internal directions cancel the increase in positive rank on subtracting the strict upper counts, so the endpoints in (4) are included.
The comparison is exact at common degree, and both counts vanish for an empty graph.
Since \(\sin(2r\theta)/x\to r\), the stated asymptotic coefficient follows.

### Source scope

I checked [Kumar, Mohar, Pragada and Zhan, arXiv:2303.10488v1, Theorem 3](../../literature/pdf/KMPZ25--arxiv-v1.pdf#page=2) against the graph conventions on pages 1–2.
For a fixed finite simple graph of maximum degree three with uniform subdivision of every edge, \(k=1\) gives the limiting value \(3/\sqrt2\).
This comparison supplies the attribution for the constant.
The uniform finite bound with arbitrary labels and lengths is proved directly in C1763.
I found no missing source at the cited interfaces and did not audit the external theorem's proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1763_v1.md#statement) | All hypotheses and conclusions, including parity, girth, both nullities, (1)–(4) and the equal-degree asymptotic. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1763_v1.md#argument) | Full proof from elimination through the Schur complement, including the metric and counting interfaces. |
| [Finding](#finding) | [C347 v7](../../claims/Yin_C_A0347_v7.md#decision-intrinsic-complementary-determinants-on-the-time-chains) | Left and right change of metric for a finite trace, including negative divergence. |
| [Finding](#finding) | [C1725 v1](../../claims/Yin_C_A1725_v1.md#decision-reviewed-branch-cost) | The two kernel volumes in its Schur factorization. |
| [Finding](#finding) | [KMPZ25](../../literature/pdf/KMPZ25--arxiv-v1.pdf#page=2) | Theorem 3 at maximum degree three and first eigenvalue, for comparison only. |
