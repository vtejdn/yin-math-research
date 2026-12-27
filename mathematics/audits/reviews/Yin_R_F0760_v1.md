---
author: Yin
---

# Independent review of the simultaneous linear fit for signed transposes

## Finding

At 2026-12-27T13:18 UTC an isolated agent for Yin independently reviewed the full [statement](../../claims/Yin_C_F0756_v1.md#statement) and argument of the [candidate dated 2026-12-27T13:10](../../claims/Yin_C_F0756_v1.md#decision-linear-fit-candidate).
The reviewer took no part in development and received the fixed candidate, the indicated inputs and the review scope without development discussion, author defenses or prior findings.

**Verdict.** The proof establishes (2)–(4) and the conclusion following (8) at their stated scopes.
I found no unresolved mathematical gap or necessary repair.
The probability-one assertion fixes the deterministic sequences of signs, unitaries and ranks first and is simultaneous in the fitted coefficients, diagonal and positive error.
The gauge conclusion uses the particular majority choice of sign.
The two earlier results on strict factors and repeated units supply comparisons only.
This finding leaves the broader Axis B question and the cost of individual prescriptions outside its scope.

### Detecting changes with an unrestricted diagonal

After conditioning on unordered copies of one letter, fixing the other letters and choosing one matching per threshold graph, the matched bits are fair and independent.
A matching of size \(k=\lceil bn\rceil\) has disjoint sets of row and column sites, so compression kills every fitted diagonal and keeps just one orientation of each matched change.
It preserves the rank and error upper bounds.
For an approximant of rank \(m\le r_n\), maximal volume on an isometry for its range bounds each row coefficient by one by determinant replacement.
Adding the errors on that row and the selected rows gives \(1+m\).
If both alternatives pass, the squared length of the projection of the corresponding coordinate vector onto the selected row span is at least \(1-4(1+r_n)^2/n^6\).
The trace is at most \(m\), allowing at most \(2r_n\) free bits, including none for rank zero.

For selected rows \(A\), the projection is the limit of \(A^*(AA^*+xI)^{-1}A\) as \(x\downarrow0\).
The first nonzero coefficient in increasing powers of \(x\) of the determinant is positive.
The matching numerator coefficients give the projection entries with that common denominator.
Testing the coefficient stratum and the two squared row distances uses polynomially many polynomials of polynomial degree in \(2g\) real variables.
In the cited strict sign proof the perturbation preserves an interior maximum for each realized pattern and the gradient equations reduce every monomial to exponents below the degree bound.
Interpolation then bounds the number of patterns.
One common positive perturbation variable captures all zero tests as well.
Including the nested graphs, the conditional probability is at most
\[
 n^{O_g(1)}2^{-k+2r_n}\sum_{m\le r_n}\binom{k}{m}2^m
     =\exp(-bn\log 2+o(n)).
\]
No parameter for the unrestricted diagonal appears in this count.

For a violation of (5) at level \(\delta n\), lower semicontinuity permits countably many closed intervals inside the open violating set of positive moduli.
On each such interval and bounded closed ball the feasible witness set is compact.
Successive coordinate minima there are Borel by [Coste, Theorem 2.6, p. 28](../literature/Cos00/readme.md#ordered-real-field), since singular value inequalities admit real polynomial tests and the interval endpoints are constants.
I checked the statement in the October 2002 text and accept this use of real quantifier elimination.
The probabilities themselves need no semialgebraic description.
Given this first-sample witness, each fixed set of at most \(2bn\) sites covers all changed edges with conditional probability at most \(\exp(-(\delta-2b)n/2)\) by the two-copy triangle inequality and pair independence.
For small fixed \(b\) this dominates the cover count.
Summable schedules follow by making the tail sum at each successive fixed tolerance at most \(2^{-l}\) at stage \(l\).
This uses no relation between sizes.

Right continuity at the threshold, including zero, gives (6) by scaling.
The two tests for a deterministic representative each exclude probability at most \(1/4\) by averaging.
When the relevant nonnegative quantity has zero expectation, it vanishes almost surely.
For a sum of independent failure indicators with mean \(\mu=o(n)\), the exponential moment at one gives a summable bound beyond \((\exp(1)-1)\mu+3\log n\).
The candidate laws are each dominated by \(n/b_n\) times the original law for large \(n\).
The expected number of removed positions off the erasure is at most \(2n/b_n\) times the summed failure probabilities, hence \(o(n^2)\).
Subtracting passing values gives (4) for the change in the chosen letter, in either orientation.

### Fitting the diagonal and controlling the ranges

Transposition gives \(F_j^{\mathsf T}=-\sigma_jF_j\).
After removing the separate coordinates at cost \(O_g(n^8\theta)\), symmetric and skew projections at most double the rank, and only the negative signs retain the fitted diagonal.
The moment estimate here needs just \(\mathbb E\|F_j\|_{\rm HS}^2\le4n\), giving probability at most \(4n^{-5}\) for \(\|F_j\|>n^3\).
No fourth moment is required.
For small \(t_j\) the passing entries contribute \(O(n^{-2})\) to the expected squared discrepancy.
On failures of modulus at most one use the bounded representatives and the summed probabilities.
Above one, (L-off) at \(1/2\) gives \(o(n)\) by \(|F_{j,il}|\le2|W_{j,il}|\).
Centering gives \(A_n=\sum_j\|M_j\|_{\rm HS}^2=o(n)\) on these letters.
The deterministic rank in (7) can include \(\lceil\sqrt{n A_n}\rceil\), since for unit coefficients the square of the next singular value is bounded by \(A_n/(1+\lceil\sqrt{n A_n}\rceil)\).
Off the erased rows and columns and failed edges the replacement error is \(O_g(n^4\theta)\) in norm by (6).

In each nonempty group the ball of radius \(B_n\) guarantees positive determinant supremum on every sufficiently large truncation.
Half the supremum suffices even if the free diagonal makes the projected feasible set nonclosed.
The column replacement bound applies both to that ball and eventually to every fixed \(c/(n^{10}\theta)\) satisfying the tests.
The first use yields \(\|P_L\|\le2\sqrt{d'}/B_n\).
The second controls the sum of the basis residuals with error \(O_g(n^{10}\theta)\).
Each untrimmed fitted diagonal differs from \(M_j\) by rank at most \(d'r'_n\) up to norm \(O_g(1/B_n)\).
Removing its largest \((d'+1)r'_n\) entries therefore costs only sublinear rank and gives norm \(o(1)\).
Subtracting (7) and passing to the fixed-size limit proves (2), even for a singular limiting \(P\).
The subsequence is deterministic and independent of the triple, so the truncation radius need never bound all triples at once.
For an exact rank fit the same left side of (2) is bounded by \(n^{20}\theta\) for every positive \(\theta\) at fixed size and hence vanishes.
An empty symmetric group gives the diagonal estimate directly from (7).
For negative signs \(D_j=-2H_j C_j\), and for positive signs the skew fit is zero.
The identity \(T_LP_L=I\) before the limit gives \(nt_j|c_j|\le\sqrt{d'}\|Pc\|\) on each fitted group.
The separate coordinates give the remaining bound in (4).

For (3) the weighted discrepancies on successful entries are bounded by \(d'/n\).
Their samplewise limits follow from convergence of \(t_jw_j^k\) for \(t_j>0\) and exact vanishing of the discrepancy for \(t_j=0\).
After the bounded parts are subtracted, the deterministic residual matrices converge and belong columnwise to the limiting ranges because the corresponding projections converge.
The failed-edge discrepancy is independent of the truncation and has range on its endpoint axes.
Restoring erased rows adds only deterministic coordinate axes, and restoring erased columns adds their actual span.
All dimensions are bounded by a fixed multiple of the deterministic sublinear ranks and site counts, allowing the same \(R_n\) in (2) and (3).
For \(\ell=o(n)\) the stated logarithmic estimate follows from concavity and tightness of \(\|F_k\|_{\rm HS}^2/n\).
The logarithmic and candidate-loss conclusions retain their in-probability scope.

### Absolute error in the phase choice

Discarding \(o(n)\) sites leaves a graph of mutual good pairs of minimum degree \(n-o(n)\).
In the large-norm case every retained \(\|V_i\|\) is positive and at least the largest retained norm minus \(4e\), by common neighbors.
For the product \(Q=q_{ik,j}q_{kl,j}q_{li,j}\) along a good triangle, use (8) in orders \(ik,lk,li\) and \(q_{kl,j}=\overline{q_{lk,j}}\).
The resulting error between \(U_i\) and \(QV_i\) is at most \(3e\).
The reverse triangle gives \(|\operatorname{Im}Q|\|V_i\|\le3e\).
Thus \(U_i\) lies within \((3+3\sqrt2)e\) of \(\operatorname{sgn}(\operatorname{Re}Q)V_i\).
The cutoff \(100e\) makes that sign unique at each vertex.
Each good edge lies in a good triangle and the graph is connected, so cyclic permutation gives a common sign.
Since these triangles account for \(1-o(1)\) of the ordered triples, the chosen majority sign makes the common sign positive.

Comparison with a retained reference \(U_*\) now gives trial phases within absolute error \(O(e)\) in the matrices and error \(O(e/\|U_*\|)\) in the pair ratios.
The quantile is a continuous order statistic on a compact torus.
One common row aligns the minimizing list with the trial list on at least \(0.97n\) columns, leaving a strict majority of accurate translates at every retained site.
Coordinate medians and unit projection preserve this error up to an absolute factor, since projection costs at most twice the distance to any given unit point, even with arbitrary choice at zero.
Multiplying back by \(\|U_*\|\) gives the claimed absolute error on both lists.
For \(e=0\) the same reasoning is exact unless all retained matrices vanish, when \(Z=0\) works as in the small-norm case.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0756_v1.md#statement) | Full simultaneous estimates, probabilities, ranges, candidate changes and phase conclusion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0756_v1.md#argument) | Whole proof, including matching, witness selection, cutoffs and erasures. |
| [Finding](#finding) | [Coordinates](../../claims/Yin_C_F0756_v1.md#coordinates) | Group separation, unrestricted fits, diagonal trimming, limiting coefficients, actual decompositions and tails. |
| [Finding](#finding) | [Gauges](../../claims/Yin_C_F0756_v1.md#gauges) | Sign, quantile, medians and absolute error for both lists in (8). |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluation setting only. |
| [Finding](#finding) | [Arrays](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, (L-off) and coupling with the candidate's line support and zero diagonal. |
| [Finding](#finding) | [Strict pair](../../claims/Yin_C_F0674_v1.md#statement) | Comparison with the exponent in the strict subquotient conclusion only. |
| [Finding](#finding) | [Repeated unit](../../claims/Yin_C_F0689_v1.md#statement) | Comparison with the lower bound for a prescribed unit and zero opposite orientation only. |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_F0441_v1.md#sampling) | Mixture, common mark probability, endpoint domination and orientation. |
| [Finding](#finding) | [Matching](../../claims/Yin_C_F0683_v1.md#thin) | Conditional swaps, rank approximation, row count and cover argument adapted to an unrestricted diagonal. |
| [Finding](#finding) | [Signs](../../claims/Yin_C_F0409_v2.md#signs) | Direct polynomial sign proof and application with the extra variable for zeros. |
| [Finding](#finding) | [Real tests](../../claims/Yin_C_F0583_v1.md#convention) | Selection for compact real tests with numerical parameters. |
| [Finding](#finding) | [Phase choice](../../claims/Yin_C_F0584_v1.md#phase) | Quantile minimization, alignment on one row and medians with the present accuracy. |
