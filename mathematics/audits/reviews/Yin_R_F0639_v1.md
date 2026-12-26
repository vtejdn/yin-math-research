---
author: Yin
---

# Independent review of recovery of a prescribed coordinate from marked subspaces

## Finding

At 2026-12-26T16:49 UTC a separate agent for Yin reviewed the full statement and argument of [the prescribed-coordinate implication](../../claims/Yin_C_F0635_v1.md#statement) in the version dated 2026-12-26T16:43.
The reviewer had no part in developing the proof.
The initial inputs were the fixed candidate, its specified mathematical inputs, the Axis B context and the applicable rules.
The review used no development discussion, author defense or prior review finding.

**Verdict.** The implication holds as stated on a disk and at a single point.
I found no mathematical gap requiring repair.
The spread test (1) and the successful marked tests (2) remain hypotheses.
Applying this result to singular evaluations in Axis B still requires establishing those hypotheses for the proposed array, with a common kernel per center at each point and the prescribed menus fixed before marking.

### Uniform estimate and order of choices

For \(k=\lceil\delta n b_n\rceil\) with \(\delta=\theta/8\), the word estimate counts the union over witnesses.
The entries of all \(u_l,\pi_i\) take \(h=O_d(n)\) real parameters even if allowed to vary freely.
The restriction to orthogonal projections recovers exactly the norms of the restricted functionals.
No bound on these row parameters enters the degree-four test.
With \(Q=e^{-g}>0\), (4) gives \(P\le e^{-2g}\le e^{-100}Q\), whereas weakness forces \(P<e^{100}Q\), excluding disallowed pairs.
At each leaf its single normalized row then selects fewer than \(\kappa n\) weak centers by (1), since \(e^{50-g/2}<e^{-g/20}\) eventually.
A choice of kernel separately for each pair would invalidate this count.

I checked the freedom to choose \(\kappa\) before the chart and independently of \(d\).
For \(B>1+\log(1/\delta)\), take fixed \(M\) with \(\log M\ge4B+20\) and \(\kappa=1/(2M)\).
In the product argument of the word estimate the other \(M-1\) entries per position avoid weakness at cost at most \(e^k\) in the count.
After separation by Hamming distance \(k/4\), the \(\lceil e^k\rceil\) evaluation rows have off-diagonal ratios at most \(e^{-25k}\).
Their full rank contradicts the log rank bound \(h(1+\log(1+4kM/h))=o(k)\), since \(b_n\to\infty\) for any fixed \(d\).
Ignoring a third index gives exactly \(n^k\) lifts per pair word.
For distinct pairs the marked probability is at most \((b_n/n)^k\), and every violating set gives \(k!\) orders.
This gives the claimed \((e^{1-B}/\delta)^k\) bound.
The exponential moment estimates for all marks and for small sets of leaves work with \((e-1)\eta<\delta/2\), since \(2^n=\exp(o(nb_n))\).
Thus both fractions can depend on \(\theta\) alone.

### From pointwise kernels to disk tests

For a rank \(r<d\) pivot the entries of \(P_j\) are signed minors of order \(r\) or zero.
A maximal pivot at the point bounds their moduli by \(|\Delta|\).
The selected rows span there and the free coordinates give (5), including the coordinate basis at rank zero.
At full column rank the kernel contains only zero, so the supremum in (10) is zero.
Clearing a matrix denominator at a nonzero value preserves its kernel.
The columns and their scalar residuals have degrees at most \(r C_1n\) and \((r+1)C_1n\), respectively.
The fixed lists give \(O_{d,L}(1)\) tests per marked pair, including all possible pivot and matrix choices.
Identically zero tests impose no exception.

With \(\mu=\lambda/2\) the first oscillation estimate at relative radius \(3n^{-\mu/2}\) costs \(O(n^{-\mu/4}(\log n)^A)\) per pair.
Summation over at most \(2nb_n\) marks and division by \(\delta nb_n\) give the claimed \(O(n^{-\mu/5})\) exceptional fraction, including the separate test for \(q\).
For \(z\in E\cap D\), the enlarged disk \(E^+\) is within that comparison radius and inside \(2D\) eventually.
Only \(P_j(z)\) must lie in the chosen kernel.
Dividing the oscillation bound for its scalar residual by \(M_E\|P_j\|_{E^+}\) gives (7), since \(|q(z)|\le q_E\).
For the expansion of a unit kernel vector, the ratio \(\|P_j\|_{E^+}/|\Delta(z)|\) is at most \(\sqrt d\,e^g\).
The sum of the moduli of the free coordinates is at most \(\sqrt d\), giving (8).

Direction sampling is applied to each original menu restricted to one support, before any further thinning.
The union costs at most \(2^n\exp(-c''nb_n\log n)\).
Post-marking lists enter the oscillation estimate and supply witnesses for strong tests.
The filtered coefficient vectors in (9) may come from the larger restricted menus and remain fixed throughout \(E\).
All pivot columns together meet both sampling bounds eventually, since their number per center is bounded and their total is \(O_{d,L}(n)=o(nb_n)\).
The threshold \(T\) may be any real number.
The normalized data have norm at most one on \(E^+\), so the additional axes satisfy (9) with zero coefficients.
In the sampling argument the comparison at one point allows arbitrary inverse matrices and direction values as parameters.
This keeps the number of real variables \(O_{d,L}(n)\) regardless of the polynomial degrees on the chart.
At a fixed leaf and point, if an extra filtered direction has a coordinate of modulus at least two in a maximizing basis, replacing that column strictly increases the maximal absolute determinant.
Among the enlarged sample at most \(d\) draws can be indispensable for its maximum, which gives the exchangeability bound even with ties.
The sampling exception counts pairs admitting **any** offending direction.
Thus after removing the two sets of fewer than \(\delta nb_n\) pairs, every required column on each remaining pair has inverse image of norm at most \(\sqrt d\,e^g\).
Together with (8) this proves (10) for every \(x\in K_i\) of norm at most one.

### Fixed coordinate, bases and common denominator

For \(w_l=H_l^{-1}e_0\) the row \(w_l^*H_l^{-1}/\|w_l\|^2\) takes value one on \(e_0\).
On a remaining pair its restriction to \(K_i\) has norm at most \(d^{3/2}e^{2g}/\|w_l\|\).
When \(\|w_l\|>e^{4g}\) this is at most \(e^{-g}\) eventually, so (4) removes fewer than another \(\delta nb_n\) pairs.
The surviving count is at least \(5\delta nb_n\), forcing more than \(\eta n\) leaves by the incidence bound.
This step controls precisely the prescribed vector even if the full inverse has very large norm.

The scaled axes ensure invertibility at the selecting point.
The \(2N^d\) determinant and adjugate-column expressions have degree \(O(n)\), and \(N\le n^{3\chi}\) with \(3d\chi<\mu/8\) puts their count below \(n^{\mu/8}\) eventually.
The second oscillation estimate applies since \(2E\subset E^+\).
Two points of a second grid disk are within \(2n^{-\mu}\) times the radius of \(E\).
Comparison at the selecting point bounds the numerator above, and comparison at the other point bounds the determinant below by \(e^{-g}\) times its nonzero selecting value.
The same ordered basis therefore gives \(\|H^{-1}e_0\|\le e^{6g}\) at every retained point of the family.

Within each ordered tuple the multipliers are common because \(H(H^{-1}e_0)=e_0\).
The residuals use the bilinear transpose, so no conjugation of the multipliers occurs.
The resulting fixed span has dimension at most \(dN^d|U|\le n^{\xi+\lambda}\), including the zero space for empty \(U\).
Cauchy–Schwarz at each leaf and the Euclidean norm over the leaves cost \(\sqrt{dn}\).
The common scalar \(M_E/q(z)\) preserves this complex span and changes the error bound to
\[
  \sqrt{dn}\,e^{-T+7g}\frac{M_E}{|q(z)|}
  =\sqrt{dn}\,e^{-t+8g}\frac{q_E}{|q(z)|}
  \le \sqrt{dn}\,e^{-t+9g}\le e^{-t+10g}.
\]
The first inequality uses regularity of \(q\) and the last uses \(g/\log n\to\infty\).
This reasoning allows arbitrary column sizes and supplies no corresponding assertion for separate denominators.

The two grids give \(O(n^{4\mu})=O(n^{2\lambda})\) families.
Bounded overlap sums the first-grid area costs \(n^{-\chi/2}\) and \(O(n^{-\mu/4})\) against \(D\), giving the stated \(\rho\) together with the initial exception.
On rank strata the projections are Borel, and the strict inequalities witnessing failure of (1) persist under rational approximation within \(ue_0=1\).
Finite choices and a fixed tie rule therefore suffice for measurable families.
For a singleton the sampling exception has mass below one and the comparison ratios can be taken directly at the point.

### Source scope

The substantive estimates used here are the fixed project word, direction sampling and oscillation results.
I checked the word argument, the sampling comparison and filtered-basis argument, and the oscillation bounds at the scales used here.
The chart and sparse marking facts were checked at their indicated uses.
The earlier single-direction, rescaling and grid arguments identify methods adapted in this proof.
Their stronger or differing hypotheses are not premises of this implication.
I found no missing external theorem at the candidate's scope.
This review does not certify the full transitive source literature, an application to an array or completion of Axis B.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0635_v1.md#statement) | All hypotheses, simultaneous choices, constants, exceptional probability, disk and singleton conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0635_v1.md#argument) | Whole argument from the uniform count through recovery, measurability and the singleton case. |
| [Finding](#finding) | [Uniform count](../../claims/Yin_C_F0635_v1.md#count) | Projections, unbounded normalized rows, weak fraction, distinct pairs and incidence tails. |
| [Finding](#finding) | [Kernel directions](../../claims/Yin_C_F0635_v1.md#directions) | Pointwise ranks, all pivots, bounded lists, degrees and oscillation costs. |
| [Finding](#finding) | [Prescribed vector](../../claims/Yin_C_F0635_v1.md#bases) | Rescaling, simultaneous filtered tests, inverse on the kernel and normalized row. |
| [Finding](#finding) | [Fixed space](../../claims/Yin_C_F0635_v1.md#fixed) | Basis comparison, dimension, common denominator, error and coverage. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Context of singular evaluations only. |
| [Finding](#finding) | [Earlier observation](../../claims/Yin_C_F0522_v1.md#statement) | Comparison with one spread direction per center and recovery of all coordinates. |
| [Finding](#finding) | [Earlier count](../../claims/Yin_C_F0522_v1.md#count) | Change from unit rows and one direction to normalized rows and projections. |
| [Finding](#finding) | [Scaling](../../claims/Yin_C_F0625_v1.md#direction) | Comparison of component normalization and rescaling of unbounded columns. |
| [Finding](#finding) | [Charts](../../claims/Yin_C_F0492_v1.md#statement) | Regular branch, polynomial degree, annulus sampling and subdisk deficit used by the estimates. |
| [Finding](#finding) | [Constant fraction count](../../claims/Yin_C_F0498_v1.md#words) | Union over witnesses, separation, dimension and independence of the weak fraction from the fixed dimension factor. |
| [Finding](#finding) | [Grid construction](../../claims/Yin_C_F0501_v1.md#regular) | First-grid comparison for pointwise witnesses and its change to all pivots. |
| [Finding](#finding) | [Direction sampling](../../claims/Yin_C_F0499_v1.md#statement) | Arbitrary thresholds, menus, list counts, marking probability, filtered bases and point mass. |
| [Finding](#finding) | [Sampling comparison](../../claims/Yin_C_F0499_v1.md#test) | Nested residual and inverse-image tests with a linear number of variables in this application. |
| [Finding](#finding) | [Filtered bases](../../claims/Yin_C_F0499_v1.md#sample) | Exchangeability and the exceptional count of distinct pairs with any offending direction. |
| [Finding](#finding) | [Oscillation](../../claims/Yin_C_F0500_v1.md#oscillation) | Integrated estimate (4) and simultaneous estimate (5) with the two required radii. |
| [Finding](#finding) | [Ordered tuples](../../claims/Yin_C_F0500_v1.md#space) | Fixed coefficient span and joint errors specialized to the prescribed coordinate. |
| [Finding](#finding) | [Marked objects](../../claims/Yin_C_F0491_v1.md#marks) | Sparse marked comparison used in direction sampling for one position per object. |
| [Finding](#finding) | [Algebraic expressions](../../claims/Yin_C_F0423_v1.md#statement) | Fixed generators, regular evaluation and the area input to the subdisk deficit. |
