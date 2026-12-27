---
author: Yin
---

# Independent review of angular representations with two loss tolerances

## Finding

At 2026-12-27T17:02 UTC an isolated agent for Yin reviewed the complete [fixed candidate](../../claims/Yin_C_F0789_v1.md#decision-fixed-loss-candidate) of 2026-12-27T16:58.
The reviewer had no part in development and inspected the statement, all five argument sections and their indicated inputs before receiving any other findings or author defenses.
The review covers the representation and prediction assertions for each fixed product, using the cited project estimates at their stated scopes.
It does not evaluate completion of Axis B.

**Verdict.** The argument establishes both assertions under the stated conditions.
I found no mathematical gap requiring repair.
In particular the loss at an exceptional input can be fixed using only the dimension and the permitted loss on the small pool.

### Order of the choices

Put \(r=d+1\).
In the exceptional case multiplication of each target datum by \(\bar q^c_{ik}\) preserves membership in \(6H(B)\) by balance.
Applying the common completion with \(L=6\) gives \((\widehat q_{i_0 k},Y_{i_0})\) for every covering list at once.
Multiplication by \(\overline{\widehat q_{i_0 k}}\) gives exactly (2) with \(p_k=\overline{\widehat q_{i_0 k}}/h_{i_0}\).
This choice precedes the marks and the successful bases.

For the ordinary case the testing functions lie in the same space of dimension at most \(r\) for every \(k\).
The extension with allowance \(\lfloor\epsilon_0 M\rfloor\) costs at most \(r\epsilon_0 M\) sites.
On the retained set it gives zero on every annihilator and modulus at most \(12r\) on each extended coordinate functional of the basis.
This proves span membership even in deficient rank and bounds the coefficients without any conditioning hypothesis on the basis.
The two losses are each at most \(\tau M/2\) by choosing the completion tolerance first and decreasing \(\epsilon_0\) afterwards.
Thus \(\kappa<\epsilon_0/4\) can be fixed before any large-pool tolerance.

### Incidences before the fair bits

The two endpoint marginals of the weighted draw agree and the unselected mixture restores the original law.
The additional eligibility test changes which bits are retained.
It leaves the selection probability and the fair conditional choice between the two recorded endpoints intact.
The disk comparison applies to the probability law conditional on selection and acceptance at each permitted exceptional pair.
Separation by an annihilator or a coordinate functional gives a strict miss outside \(H(B)\) with conditional probability at least \(1/4\) if the target misses \(6H(B)\).
Ordinary misses are deterministic given selection.

For \(\lceil\delta n\rceil\) violating inputs and witnesses fixed from the first sample, the fresh expected count before subsequent deletions is at least
\[
  \frac{ab}{4n}\left((\epsilon_0-\kappa)M\lceil\delta n\rceil-o(n^2)\right).
\]
Here one can take \(a\le1\).
The bound is a positive multiple of \(nb\) for fixed \(\delta>0\), even if the excluded positions concentrate on the same small-pool sites.
A sufficiently small incidence constant leaves a gap of that order between the first count and a typical fresh count.
On swapping records the eligibility indicators travel with the individual records for each fixed cut and prescribed test.
Minor, span and coefficient tests use \(O_d(n)\) real parameters because the \(Y_i\) are common and only the bases vary with \(k\).
Counting signs, including equalities, on \(O(nb)\) selected records costs \(\exp(O_d(n\log(2+b)))\) including the cuts.
Its logarithm is \(o(nb)\), so the exponential swap tail suffices.
The targets on the entire cut enter only in choosing a witness and bounding its fresh expectation.
Removing \(o(nb)\) incidences costs \(o(n)\) inputs at half the original threshold.
The empty list gives the degree test since the first coordinate is one.

This verifies uniformity in the cut and the common family, with exceptions chosen separately for each.
Eligibility data are prescribed independently of the records.
The subsequent mark estimate applies to a family fixed before the surviving bits.

### Returns and packets

Take \(4\delta<\epsilon\) and a lost mark allowance \(\omega' nb\) with \(\omega'<c\delta/8\).
All rows of degree below \(a'b\) together lose at most \(a'nb\) marks even if many rows have degree zero.
Choose \(a'\) small compared with \(\omega'\).
On the other rows the conditional expected loss from unbalanced counts is at most \(4nb\,O(e^{-c_1 a'b})/p_0\) for an absolute \(c_1>0\).
At a good row the deleted mark is uniform among \(m_i\ge a'b/4\) alternatives including itself.
Ordering by score within each label charges at most \(\gamma m_i+1\) symbols per label.
Multiplication by the degree bound \(4b\) and conditioning give the stated quantile term.
Reversal preserves \(d_i,m_i\), and charging reverse loss above \(\gamma/2\) gives at most \(8\delta_{\rm rev}nb/\gamma\) in conditional expectation.
Choose \(\gamma\) and then \(\delta_{\rm rev}\) small before taking \(b\) large.
The reverse hypothesis is needed at this threshold, including the stated relaxation for bounded partner deletions.
For distinct prescribed positions the original selection indicators still dominate the restricted indicators.

Each surviving mark has at least \(\gamma a'b/8\) alternatives.
With \(K_0 n/b\) replacement draws up to rounding, the miss probability is at most \(e^{-K_0\gamma a'/8}\), and the expected number of draws meeting a given row is bounded in terms of \(K_0,c_0\).
Taking \(K_0\) large and then the cap large leaves room in \(\omega'\) on a fixed positive conditional fraction.

At a leaf the fair lower tail beats the polynomial count of neighbor lists.
The first three exceptional fractions account for the incidence test, the mark tail and loss of at least \(cb/8\) marks.
On each remaining leaf any failing list still has \(cb/8\) covered misses.
For \(\lceil K n/b\rceil\) center draws the cited basis sum is \(O_{r,c_0}((1+K)^r e^{-cK/8+o(1)})\).
Taking \(K\) large makes the fourth exceptional fraction at most \(\delta\) by averaging.
A maximum-volume basis covers every drawn vector within the unit bounds, so every retained leaf satisfies the target premise.
Completion now gives the same covered leaves for every \(i_0\), without another loss by averaging over \(i_0\).

In the primary orientation the degree estimate is on \(J\).
The unexposed alphabet keeps at least one quarter of the good degree, so the hypergeometric tail again beats the polynomial list count.
A failing basis of size \(t\) forces the other \(k_1-t\) symbols to avoid a fraction at least \(c'/4\).
The packet bound tends to zero by choosing the fixed length large and then \(b\) large, including the collision cost.
The box exponent depends on the fixed number of packet positions.
The row test must have the stipulated positive mass and tuple fraction for the chosen target.
Holding that target fixed, one averages the original row tuples and injections and subtracts packet failures from the positive box probability.
A joint lower bound supported only on indices outside \(I_*\) would give no such assertion for a prescribed \(i_0\).

### Predictions and physical rows

For a fixed target index the phase formulas use its row and the common blocks in the logarithmic parameter group.
The successful block numbers have sum \(O(n)\), giving an exponential count together with the block choices and local alternatives.
Selected centers have \(O(n)\) incident selections in total, with bounded replacement choices per usable incidence.
Encoding the basis incidence subsets and local minors therefore preserves the exponential count.
For each fixed menu the remaining center and replacement coordinates cost \(O(n/b)\).
Cramer's rule uses only a bounded number of local factors with nonzero denominators.
The phases need none of the other sublinear variables, even when a target row also appears among the centers.
The scalar error is bounded by the coefficient bound times \(r\) times the exchange error, followed by at most \(\sqrt n\) in Euclidean norm.

This verifies admissibility of the description in the cited phase estimate.
An application of its site conclusions still needs its physical hypotheses and sufficiently many observed sites across the full array.
The pool lower bounds alone do not ensure that observation size.

A constant first block is a linear image of the scalar first coordinate.
Dividing \((qK^+,K_i^-)\) by the unit \(q\) gives \((K^+,\bar q K_i^-)\), and restoring the reciprocal of the completed multiplier preserves coefficient moduli.
For actual minus prescribed discrepancy \(\Delta\), subtraction of \((\Delta/\omega)\) times the pure relation at the same exchange costs at most \(1+A\) for \(\omega>0\).
At zero the discrepancy vanishes.
This operation includes the replacement terms, with the normalized factor subject to the same exposure and degree conditions for prediction.
The claim supplies neither a missing pure measurement nor a physical reverse estimate.

**Source scope.** The cited project arguments and the elementary estimates above account for the substantive inputs to this deduction.
I found no missing external source at this scope.
This review checks applicability of the upstream estimates and does not recertify their entire antecedent chains.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0789_v1.md#statement) | Both products, order of choices, separate tolerances and conditional conclusions. |
| [Finding](#finding) | [Completion](../../claims/Yin_C_F0789_v1.md#argument) | Common exceptional units, ordinary rows and retained set. |
| [Finding](#finding) | [Incidences](../../claims/Yin_C_F0789_v1.md#incidences) | Fixed losses, swaps, adaptive families and deletions. |
| [Finding](#finding) | [Returns](../../claims/Yin_C_F0789_v1.md#returns) | Lost marks, reverse average, two selections and primary boxes. |
| [Finding](#finding) | [Menu](../../claims/Yin_C_F0789_v1.md#menu) | Discrete and numerical description, exposure and errors. |
| [Finding](#finding) | [Conversion](../../claims/Yin_C_F0789_v1.md#physical) | Both normalizations and the conditional ordinary correction. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluation setting only. |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_F0783_v2.md#sampling) | Weighted record law and bit exposure. |
| [Finding](#finding) | [Conventions](../../claims/Yin_C_F0783_v2.md#statement) | Pools, preliminary omissions and products. |
| [Finding](#finding) | [Quantiles](../../claims/Yin_C_F0773_v2.md#returns) | Good rows, reversibility and replacement sampling. |
| [Finding](#finding) | [Packets](../../claims/Yin_C_F0783_v2.md#packets) | Ordered injections and positive tuple condition. |
| [Finding](#finding) | [Completion estimate](../../claims/Yin_C_F0787_v1.md#statement) | Assertion (2) for arbitrary covering bases. |
| [Finding](#finding) | [Profiles](../../claims/Yin_C_F0757_v1.md#profiles) | Exceptional count and extension including zero. |
| [Finding](#finding) | [Sample comparison](../../claims/Yin_C_F0783_v2.md#incidence) | Independent witnesses and swaps. |
| [Finding](#finding) | [Disk](../../claims/Yin_C_F0780_v1.md#direction) | Comparison (4) for a conditional direction law. |
| [Finding](#finding) | [Signs](../../claims/Yin_C_F0773_v2.md#signs) | Dimension divisor and zero signs. |
| [Finding](#finding) | [Centers](../../claims/Yin_C_F0783_v2.md#returns) | Covered misses and maximum-volume sampling. |
| [Finding](#finding) | [Weights](../../claims/Yin_C_F0773_v2.md#primary) | Hypergeometric bound, relaxed rows and two selection indicators. |
| [Finding](#finding) | [Exchange observation](../../claims/Yin_C_F0783_v2.md#menu) | Formula (3), incident data and replacement terms. |
| [Finding](#finding) | [Unit formulas](../../claims/Yin_C_F0787_v1.md#code) | Rational local choices and block description. |
| [Finding](#finding) | [Phase estimate](../../claims/Yin_C_F0785_v1.md#statement) | Admissibility of parameter groups and prediction format. |
