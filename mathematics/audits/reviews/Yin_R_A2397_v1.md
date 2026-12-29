---
author: Yin
---

# Rational deficiency and the logarithmic cost of shared inputs

## Finding

At 2026-12-29T19:44 UTC a separate agent for Yin independently checked the full statement and argument of [C2427 v1](../../claims/Yin_C_A2427_v1.md#decision-initial) through the initial decision, Git blob `8cc42052efc8a36897614a2089053468c2867864`.
The reviewer had no part in proof development and received the fixed proposal, access to the named inputs and the [Task contract](../../tasks/Yin_T_A0006_v2.md#contract), and the applicable rules.
The review used no proposer discussion, defense or earlier review of this proposal.
The argument establishes (1), (2), finiteness of the logarithm in (3) and both conditional implications (4) and (5).
Inequality (3) remains a hypothesis for the sign deductions, and this finding does not resolve the general lower-bound questions in the contract.

### Rank and cost

The actual inclusions preserve the singular distributions and ranks by the coset decomposition.
The regular closure over rational coefficients is fixed pointwise by coefficient conjugation since relative inversion commutes with it.
Thus the free positive summands over the matrix base have real entries under this conjugation, and in C2327 the trial is
\[
 K=((m-1)C+sI)/m,\qquad C=E((A+sI)^{-1})^{-1}.
\]
It is a real scalar metric with \(K\ge sI\).
The trace mass is \(n\), so the loss in (7) is \(n b_m<n\) for \(m\ge2\).
Freeness follows entrywise from centered alternating products on distinct successive factors.
For \(m=1\) the full rational input attains the nullity and (6) suffices.

A shortest nonzero quotient vector is primitive, so its lift extends the preceding basis and keeps the next quotient a lattice.
Rounding a lift along the current shortest vector gives \(e^{u_j}\le e^{u_{j+1}}+e^{u_j}/4\).
Consequently \(\lambda_j-u_j\le(j-1)\log(4/3)\).
On a constant block of length \(l\) the first minimum is attained in the block lattice itself.
Its squared covolume is the product of the \(e^{u_j}\) in that block by orthogonalization.
The translate count for the cube has mean greater than one on a fundamental domain, giving a nonzero difference vector and hence block loss at most \(l\log l\).
Only the standalone \(\log\det K\) in (7) incurs this loss.

For the negative prefix the projection formula gives \(D K_0^{-1}D^*\le K^{-1}\).
The Schur complement after pivoting on \(Q\) adds a positive form to the Gram on \(Q^\perp\).
C676 (5) with \(Y_iD\) therefore leaves the cost \(-2c_i\) and the metric height of \(Q\).
The intersection of \(Q\) with the first \(j\) coordinates has dimension \(j-a_i(V_j)\).
Splitting off the last coordinate successively gives a contraction to the quotient of metric \(e^{u_j}\), with image dimension \(1-a_{ij}\).
C692 (7) thus gives the stated sum after dropping nonnegative heights, without the rank or width restrictions of the later estimates in C2421.
Subtracting \(\sum_{j\le l}u_j\) leaves \(-\sum_{j\le l}a_{ij}u_j\), which decreases upon replacing \(u_j\) by \(\lambda_j\).
For the empty prefix the output logarithm in the compression formula is nonnegative.

Each negative level counts a rational prefix since the running maxima are ordered and bounded below by \(\log s\).
The integrated deficiency is at most \(-\delta\log s\), even if the basis varies with \(s\).
Restriction gives \(\delta\le d(\ker Z)\), while the upper spectral bound contradicts strict inequality as \(s\downarrow0\).
After subtraction of the exact kernel term, monotone convergence off zero using the constant upper bound gives \(2\mathcal P_G(Z)\).

### Private coordinates and the sign implication

The private restriction in C2415 preserves the closed output and decreases its Gram, independently of width.
The diagonal blocks on their supports have finite logarithms by (1) and the factor height inequalities.
The triangular calculation and the factorization \(Z=(\bigoplus_i Z_i|_{P_i})S^*\) use the inherited corner traces.
For (4), injectivity of \(Z\) forces injectivity of \(S^*\), and equality of dimensions gives dense image.
Applying (1) to the projections gives finiteness for \(S^*\).
Boundedness and finite logarithms put the inverses on supports in the logarithmic ring, so multiplicativity applies without assuming \(D(G)\).
Complement symmetry cancels the heights of the initial projections using (3) and (6).

Under the integer hypothesis, each deficiency supremum for a column subset is a bounded supremum of integers.
The same rank calculation after any row selection uses the new private images, with private columns alone covered by the factor ranks.
Hence every greedy increase is one and a skipped column or row adds no closed image by faithfulness.
The selected square matrix has full rank, so its private columns remain independent and the residual stack maps injectively and densely to the sum of the new complements.
Its component ranks sum to \(k\) and cannot increase under the two contractions.
The height inequality for \(D_i\) on \(R_i\) gives \(h_i(R'_i)\le c_i\).
For \(ZB\) and \(Z\) the nested output supports coincide by equal trace, and for \(Z'\) and \(ZB\) both input supports are full.
Thus regularized Gram comparison gives \(\mathcal P(Z)\ge\mathcal P(ZB)\ge\mathcal P(Z')\), retaining every original private term in (2).
For \(k=0\) the residual logarithm is zero and no test is needed.

The cited inputs cover the substantive uses checked here.
The review accepts the fixed results at the indicated interfaces and the recorded HS07 evidence for Lemma 2.3 and Propositions 2.5–2.6.
It does not re-audit the original source proofs or the full dependency chains of the earlier Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2427_v1.md#statement) | All widths and factor counts, costs, rank formula, finiteness and conditional sign implications through (5). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2427_v1.md#argument) | Whole proof including the common metric, both lattice bounds, integration, factorization and rank-preserving deletions. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Actual inclusions, closure operations and projection traces for rational group rings. |
| [Finding](#finding) | [C675](../../claims/Yin_C_A0675_v1.md#maps-between-subspaces) | Polar identifications, corner trace weights and triangular additivity. |
| [Finding](#finding) | [C676](../../claims/Yin_C_A0676_v1.md#decision-reviewed-heights) | Factor heights, complements, restriction, integral maps and the projected inequality (5). |
| [Finding](#finding) | [C692](../../claims/Yin_C_A0692_v1.md#changing-the-inner-product) | Inequality (7) for coordinate contractions between scalar metrics. |
| [Finding](#finding) | [C693](../../claims/Yin_C_A0693_v1.md#the-contribution-of-a-regularized-row) | Compression and Schur comparison with the single positive metric. |
| [Finding](#finding) | [C2327](../../claims/Yin_C_A2327_v1.md#decision-reviewed-sharp-intervals) | Real average trial for free summands over the matrix base and the mass factor in its error. |
| [Finding](#finding) | [C2415](../../claims/Yin_C_A2415_v1.md#decision-reviewed-two-shared-inputs) | Private restriction and triangular estimate (7) before any width restriction. |
| [Finding](#finding) | [C2421](../../claims/Yin_C_A2421_v1.md#decision-reviewed-five-coordinates) | Quotient contraction and splitting (5) before the restricted dimension estimates. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring, inverses on supports and multiplicativity under finite corner normalization. |
