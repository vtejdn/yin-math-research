---
author: Yin
---

# Independent review of the planar singular tail from index two

## Finding

At 2026-12-15T20:10 UTC an isolated Codex reviewer outside proof development checked the full argument of Yin_C_F0436_v1 in the revision dated 2026-12-15T20:08.
The initial review used the candidate, the relevant Task scope, the cited mathematical inputs and the applicable rules, without prior review findings, development dialogue or proposer defenses.
The reviewer checked the interface of Yin_C_F0435_v1 as an input theorem and left its proof to its separate review.

**Mathematical conclusion.** The argument establishes (2), the assertion for all initial segments of vanishing relative size and (3) under the stated hypotheses.
It leaves the first singular loss uncontrolled and supplies no completion finding for F0012.

### Comparison and local tests

Off the two finite spectra, compression of the inverse gives domination term by term in increasing singular order.
Deleting the rows and columns in \(T\) and adding the Schur correction changes rank by at most \(3|T|\).
The resulting upper bound for \(P_M-P_S\) uses only the top \(3|T|\) positive logs.
The perturbation estimate charges at most \(nd_n\) plus a term negligible after normalization and the successive limits in \(n,\eta\), since the remaining matrix has bounded normalized singular half-power sum.
The lower bound for \(\log|\det B|\) cancels \(nd_n\) even if \(d_n\) diverges, since \(T\) contains all the large diagonal sites.
The remaining normalized integral costs at most \(O_R(e_n+\eta+n^{-2})\) in this lower bound.
For empty \(T\) the comparison is exact.

The minors retaining \(T\) on both sides give the claimed submatrix of the exterior power, including its polynomial continuation.
The rank bound on the correction and the bounded ordinary diagonal give a uniform upper bound on \(s_j(S)\) through \(H+1=o(n)\).
Consequently \(f_0-O_R((H+1)/n)\le f_j\le P_M/n-d_n\) almost everywhere, giving the uniform local integrability required for smoothing.
The cutoff and gradient errors sum to \(O_R(u+ru^{-3})=O_R(b^{-75})\).
Bounded overlap then gives losses \(O_R(b^{-38})\) for bad disks and \(O_R(b^{-7})\) for the simultaneous tests (8).
The extra cutoffs on \(f_0,L_M/n\) discard vanishing area by (4).

The deterministic list has size \(O_R(b^{637}(1+\log b))=o(n^2)\), including the entire lattice.
On the retained set \(k_S(2t)\le b^3/2\) and the loss at \(H+1\) is below \(t\).
Telescoping to the first crossing gives the required gap because \(2Hh/t=O(b^{-3})\).
The neighboring mean errors in the second difference cost \(4n/b^{20}=o(h)\).
Rounding the central mean costs at most \(w/8\) within the lattice range, and the submean error on the disk is \(4w/b^2\).
These errors fit the two upper margins, since \(w=o(t)\).
Testing only three neighbors in (7) loses relative area at most \(1200b^{-2}\), eventually below \(10^{-15}\), and leaves the gap at least \(h\).
One choice of the rounded mean per disk and index suffices after applying the simultaneous theorem.
Thus the local conditioning exceptions cost \(O_R(b^{-11}(1+\log b))\) in area with no lattice multiplier.

### Compression, integration and the limit

With \(m=\lfloor10\eta n\rfloor\), the initial set \(T\) satisfies the inclusion requirement and \(|T|\le m/2\) eventually.
Each pair uses a fixed \(J=E\setminus S_*\) of size at most \(m\) throughout its smaller disk.
The sum of the added dimensions is bounded by a fixed power of \(b\) times \(O(n^{\log_4 3+1/10})=o(n)\).
For fixed \(\eta\) the loss in the exponent is \(O((\log n)^2)=o(t)\), uniformly over the levels.
Projection thus changes the column matrix by at most \(\sqrt j\,e^{-t/3000}=o(e^{-\gamma})\).
The errors lie in \(U^\perp\), so applying \(M\) costs at most \(n^2+1+R\) there.
Since \(\gamma+\log n=o(t)\), division by the lower singular bound leaves residual at most \(e^{-t/5000}\) on a \(j\)-dimensional subspace.
This proves (9) by the variational principle, including the trivial counts zero and one.

The final dyadic interval reaches beyond \(nb\).
Each compressed singular loss \(q\) contributes at most \(\sum_{t\le5000q}2t\le20000q\) over the listed levels.
The initial cost after normalization is \(O(1/b)\), and Cauchy–Schwarz with (4) controls every discarded set.
Termwise domination bounds the price of returning to \(M\) by the total comparison error.
The uniform compression estimate applies once at dimension fraction \(21\eta\).
Taking the countable small-\(\eta\) limit is legitimate since the local failures are summable for each list sequence, with no independence across sizes needed.

The combined truncated square condition follows from (D-trunc) by bounded independent concentration and the fixed coefficient normalization.
The truncated log alternative in Yin_C_F0398_v2 therefore gives the remaining tail above \(\lceil200\log n\rceil\) without extra edge hypotheses.
For any \(m_n=o(n)\), clipping adds at most \(Lm_n/n\) to the normalized initial loss bound.
The modified potential equals \(P_M/n-d_n\) minus the normalized negative loss from index two.
The positive part converges with this offset, and deleting the first clipped negative log costs at most \(L/n\).
Weak singular convergence, bounded convergence at fixed clip and (2) give the free negative part in disk \(L^1\) by monotone convergence.
The uniform higher norms in (4), the two-sided positive-log estimate and Fatou justify interpolation on the same event for all finite exponents and radii by integer exhaustion.

**Source scope.** The cited project statements and argument sections supply the substantive inputs at their indicated scopes.
The reference to Yin_C_F0398_v1 concerns free integrability and clipping only.
Its stronger diagonal hypothesis is unnecessary here.
I found no missing substantive source in the new argument and did not re-audit underlying external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0436_v1.md#statement) | Fixed complex coefficients, coupling, diagonal conditions, all radii and finite exponents, initial segments and potential. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0436_v1.md#bounds) | Complete argument through (3), including inverse compression, rank and offset comparison. |
| [Finding](#finding) | [Mesh](../../claims/Yin_C_F0436_v1.md#mesh) | Polynomial minors, uniform bounds, smoothing and area rates. |
| [Finding](#finding) | [Levels](../../claims/Yin_C_F0436_v1.md#levels) | Deterministic list, gap, rounding and simultaneous local tests. |
| [Finding](#finding) | [Common subspace](../../claims/Yin_C_F0436_v1.md#common) | Pair families, projection, dimension, residual and singular counts. |
| [Finding](#finding) | [Summation](../../claims/Yin_C_F0436_v1.md#summation) | Integrated losses, order of limits, residual tail and interpolation. |
| [Finding](#finding) | [Potential](../../claims/Yin_C_F0436_v1.md#potential) | Offset, clipping, signs, free limit and higher norms. |
| [Finding](#finding) | [Model](../../claims/Yin_C_F0433_v1.md#statement) | Active colors, scaling, arbitrary coupling and diagonal condition. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the affine reduction only. |
| [Finding](#finding) | [Physical compressions](../../claims/Yin_C_F0433_v1.md#compression) | Uniformity over sample-dependent subspaces fixed in the planar variable and the lower eigenvalue log bound. |
| [Finding](#finding) | [Full logarithm](../../claims/Yin_C_F0433_v1.md#disk) | Disk norms of the shifted log determinant. |
| [Finding](#finding) | [Local estimate](../../claims/Yin_C_F0435_v1.md#statement) | Hypotheses, shared set, simultaneous event, pairwise witnesses, conditioning and rates as theorem inputs. |
| [Finding](#finding) | [Positive logs](../../claims/Yin_C_F0398_v2.md#proof) | Perturbation (7), weak singular convergence and offset comparison (9). |
| [Finding](#finding) | [Exterior estimate](../../claims/Yin_C_F0434_v1.md#random) | Prescribing the initial set on the full sample with fraction \(10\eta\). |
| [Finding](#finding) | [Variable exceptions](../../claims/Yin_C_F0434_v1.md#statement) | Fixed sets and spaces for each family, common dimension and exponent loss. |
| [Finding](#finding) | [Residual](../../claims/Yin_C_F0398_v2.md#residual) | Atomic-edge tail with the truncated positive log alternative. |
| [Finding](#finding) | [Free limit](../../claims/Yin_C_F0398_v1.md#integral) | Free negative log integrability and fixed clipping. |
