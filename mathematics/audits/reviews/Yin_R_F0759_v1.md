---
author: Yin
---

# Independent review of positive returns on almost all leaves

## Finding

On 2026-12-27T13:13 UTC an isolated Codex reviewer for Yin checked the entire statement and argument of [F0755 v1](../../claims/Yin_C_F0755_v1.md#statement), including the use of two cuts at one level.
The reviewer had no part in developing the argument and received the fixed candidate, the specified input scopes and the governing instructions without development discussion or prior review conclusions.
I checked the cited mathematical interfaces at the scopes below, including the exposure conventions.
I found no gap in the conditional assertions.
The result gives simultaneous representations on a positive conditional fraction of members, with one replacement pool and one center set per member.
The prediction requires (1) on that member.
The argument supplies no spectral conclusion or completion of Axis B.

### Returns on the same member

For a fixed residual row of size \(d_i-1\), every remaining symbol gives exactly one completion with one designated deletion.
The original probabilities and the deletion probabilities \(1/d_i\) coincide across these completions.
Before conditioning on \(\mathcal F\), the rank count within each label therefore loses at most \(M(\gamma+1/m_i)\) of the row probability in total, including ties.
The factor \(d_i\le 2b_n\) converts this to an expected mark count and conditioning costs at most \(1/p_0\).
The label and score can depend on all the other rows.

Under reversal the product mass, \(d_i\), \(m_i\) and good row status are unchanged.
Dropping the initial event after reversal gives exactly the upper bound by the conditional reverse average with weights \(1/(n d_i m_i)\).
Thus the expected loss for more than \(\gamma m_i/2\) failed alternatives is at most \(4\delta n b_n/\gamma\).
The cut with all leaves bounds the number of deficient eligible rows by \(\lambda n\).
On the other rows the mean is between \(acb_n/2\) and \(b_n\), so the lower tail contributes \(o(b_n)\) marks per row and conditioning on one specified mark gives the same upper tail estimate.
Taking \(\gamma\) small and then \(\delta,\lambda\) sufficiently small accommodates the indicated additional loss of disqualified starting marks.
With conditional probability at least \(1/2\), the loss is at most \(\omega n b_n/2\).
Every surviving mark has at least \(\gamma acn/6\) alternatives, so the expected additional loss from a pool of \(K_0\) draws is at most \(2n b_n e^{-\gamma ac K_0/6}\).
This proves existence of one pool with total loss at most \(\omega n b_n\) without any simultaneous prescription at different alternatives.

### Simultaneous representations

The minor for an independent list gives bounded-degree tests for the residual coordinates and for the squared moduli of the unique coefficients after clearing the determinant.
Perturbing each real test by both signs of a common sufficiently small extra variable distinguishes equality from either strict sign.
The local polynomial sign bound therefore gives polynomially many restrictions in the sample size, with constants controlled by \(d\).
For a separated family of size \(P\), the probability that some pair agrees on the proposed sample is at most \(P^2 e^{-\eta t}<1\).
Consequently \(P\) is bounded by a fixed polynomial in \(1+\log(2P)\) and hence bounded independently of \(n\).
The cut condition for each representative and the error \(a\zeta n/8\) in approximating its set justify the simultaneous lower bound \(a\zeta n/4\) outside the first exceptional leaves.

Consider any independent list \(B\) of length \(j\) with eligible edges to this leaf and \(|I\setminus H_B|\ge\zeta n\).
Its own indices belong to \(H_B\).
The marks required for the list are independent of those outside \(H_B\), whose mean at a retained leaf is at least \(2\kappa b_n\).
The factor \((b_n/n)^j\) cancels the \(n^j\) choices up to \(b_n^j\), so the lower tail beats the whole sum even for arbitrarily slow divergence of \(b_n\).
The degree cap and these tests lose at most a further \(\zeta n\) leaves with probability tending to one, also after conditioning.
The pool loss removes fewer than another \(\zeta n\) leaves at threshold \(\kappa b_n/2\).

For the common center sample, specifying the basis draw positions first permits repeats elsewhere.
Conditional on these positions giving any qualifying list, each other draw misses its covered complement with probability at most \(1-\kappa b_n/(2n)\).
The displayed sum in the candidate has limiting upper bound \(e^{-\kappa K/2}\sum_{j=0}^d(4K/c)^j/j!\), which can be made smaller than \(\zeta\).
The maximum volume basis in the actual span bounds each coordinate by one by the determinant replacement formula.
The empty basis covers precisely the zero vectors and cannot represent a scalar one.
Averaging the exceptional leaf count gives a single choice of centers, and charging all centers on the exceptional leaves costs at most \(5\zeta n^2\) missed pairs in total.
Since \(5\zeta=\epsilon^2/2\), the required center and leaf bounds follow on conditional mass at least \(1/2-o(1)\).

### Predictions and exposure

For each retained \(i_0\), grouping the representation coefficients times \(h_{rb}\) by \(r,b,u\) gives one column per triple on \(J_{i_0}\).
The common scalars \(V_{b,u}\) multiply these columns, and the residual is bounded by \(dL\) per coordinate, hence by \(d\sqrt n L\) in norm.
The space is common to the labels for this \(i_0\) and its dimension is at most \(K_0\) times the number of pairs \((r,b)\).
For the incidence bound, the probability of any excess is at most
\[
  \exp\big((\log 2+(e-1)(K+1)-C_K)n\big)
\]
by independence on unordered pairs.
With \(C_K\) sufficiently large the test can precede the sections.
For fixed \(C\), the two records of each proposed exchange meet \(C\).
The independent vector data determine the coefficients for a specified basis.
Encoding omission or one pooled replacement per incident mark, together with the site subsets and the polynomially many choices, gives the stated exponential menu without inspecting success.
The fresh rectangle must avoid the exposed centers and be estimated before event conditioning.
A later use of the probe implication requires menus fixed before probing and the contraction identity also on represented unmarked pairs.

### Two cuts

Under the stated product exposure, \(H\times P\) and \(S\times H\) use distinct unordered pairs despite sharing sites in \(H\).
This uses availability fixed by the exposure and a letter allowing either order, with the conjugated increment in the lower triangle.
The eligible density survives deletion of \(o(n^2)\) edges at fixed cut scale after reducing the density constant.
The binomial bounds then leave almost all primary rows usable at any fixed tolerance.
At each positive pivot the later retained rows and later pivots have orthogonal coordinate bounded by that pivot distance.
Backward substitution therefore bounds each coefficient by one plus the sum of the later absolute coefficients.
There are at most \(h_2\) steps, with at most \(h_2\lceil\xi n\rceil\) discards, and padding uses zero coefficients.
The positive fraction of tuples follows from the linear number of choices at each selection or padding step.

Rank changes of at most \(2q\) per star make the selected residue sufficient on comparisons involving at most \(h_2+1\) stars.
Averaging fixes the tuple while retaining positive mass.
At each selected row the uniform injection is independent uniform sampling from an alphabet of linear size conditioned on no collisions, with collision probability \(O(1/n)\) before conditioning.
The box inequality and averaging give a fixed positive mass for the intersection of corner events at each of the finitely many rows.
For the grouping at one level the degree bound uses only the rank change on the selected stars and the fixed polynomial degree.
Thus the polynomial loss in the group length raised to a fixed box power still dominates the exponentially small collision loss for large fixed group length.
The finite choice of grouping and base retains a positive lower bound independent of the later return tolerances.
Fixing the secondary records meeting the selected primary centers by averaging preserves such a section and leaves the four used endpoint sets disjoint.
For a surviving good row, write \(d,m\) for the restricted degree and replacement alphabet size.
If \(r\) marked and \(s\) unmarked neighbors were removed, the ratio of restricted to original weights is
\[
             (1+r/d)(1+s/m)=1+o(1),
             \qquad r+s\le h_2 .
\]
The widened preliminary degree range contains this row.
The same individual failures on surviving exchanges are therefore controlled by the preliminary test imposed before the sections.
The choice of replacement adds no equations to an individual test.
At fixed tolerance the menu dimension is bounded and the logarithmic menu cost is \(O(n)\), below the order \(n(\log n)^3\) in the probe estimate.

I found no unresolved source input for these deductions.
I checked the local proof of the polynomial sign estimate and the cited counting and sampling arguments at their uses.
The first noise power comparison motivates the desired coverage.
This review does not certify that comparison, any new reverse prescription, recovery on every ordinary site or a limit theorem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0755_v1.md#statement) | All hypotheses, joint representations and conditional prediction conclusions. |
| [Finding](#finding) | [Quantile](../../claims/Yin_C_F0755_v1.md#argument) | Whole row count, reverse losses and common replacement pool. |
| [Finding](#finding) | [Spans](../../claims/Yin_C_F0755_v1.md#centers) | Uniform cut, both sampling estimates, basis coefficients and missed pairs. |
| [Finding](#finding) | [Menu](../../claims/Yin_C_F0755_v1.md#menu) | Norm, dimension, incidence and conditional enumeration. |
| [Finding](#finding) | [Two cuts](../../claims/Yin_C_F0755_v1.md#pools) | Entire two-cut arrangement, order of choices and reverse weights. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluation setting only. |
| [Finding](#finding) | [Positive section](../../claims/Yin_C_F0664_v1.md#positive) | Fixed common primary corners and exterior probability. |
| [Finding](#finding) | [First noise power](../../claims/Yin_C_F0688_v1.md#first) | Motivation for coverage only. |
| [Finding](#finding) | [Candidate cuts](../../claims/Yin_C_F0441_v1.md#statement) | Single letter, common mark law and uniform cut estimates. |
| [Finding](#finding) | [Reverse test](../../claims/Yin_C_F0630_v1.md#exchange) | Normalization including the identity symbol. |
| [Finding](#finding) | [Incident records](../../claims/Yin_C_F0716_v1.md#menus) | Coefficient data and prior exposure for fixed centers. |
| [Finding](#finding) | [Polynomial signs](../../claims/Yin_C_F0409_v2.md#signs) | Strict signs in fixed dimension and the local proof. |
| [Finding](#finding) | [Common direction](../../claims/Yin_C_F0720_v1.md#derivative) | Required contraction at unmarked pairs. |
| [Finding](#finding) | [Two changes](../../claims/Yin_C_F0664_v1.md#derivative) | Shared base observations for separate exchanges. |
| [Finding](#finding) | [Row selection](../../claims/Yin_C_F0722_v1.md#point) | Successive distances and padding only. |
| [Finding](#finding) | [Rank changes](../../claims/Yin_C_F0630_v1.md#dimensions) | Nullity comparison on a bounded number of stars. |
| [Finding](#finding) | [Primary cube](../../claims/Yin_C_F0630_v1.md#grids) | Fixed widths and positive common exterior mass. |
| [Finding](#finding) | [Grouping](../../claims/Yin_C_F0720_v1.md#corner) | One level with fixed coefficient lists. |
| [Finding](#finding) | [Probe](../../claims/Yin_C_F0720_v1.md#probe) | Menu cost and codimension only. |
| [Finding](#finding) | [Cut exposure](../../claims/Yin_C_F0633_v1.md#primary) | Definition of the product exposure used by the positive section. |
| [Finding](#finding) | [Ordered cuts](../../claims/Yin_C_F0711_v1.md#sample) | Exposure and the distinction from a prescribed site order. |
