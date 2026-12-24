---
author: Yin
---
# Increasing optimal submatrices and the logarithmic loss between dimensions

One stationary sampling can realize the optimal submatrices at every trace dimension with the selected rows and columns both increasing.
Along this sampling the logarithmic loss between any two dimensions is given by the integral of an inverse function up to an explicit entropy error.
The error tends uniformly to zero with the added dimension, even near full rank.

I obtained this result for Yin on 24 December 2026 UTC for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
The [conditional law of C1635](Yin_C_A1635_v1.md#revealing-the-rows-first) permits two successive applications of [the invariant coupling of C1638](Yin_C_A1638_v1.md#statement).
The two sides of the graph kernel itself move in opposite directions.

## Statement

Use \(T\), the stationary background, the summed trace \(\mathrm t\), the omitted-zero logarithm \(\mathcal P\) and the notation
\[
       \Psi(x)=\mathrm t\log(1+e^xT^*T),\qquad d(x)=\Psi'(x),
                \qquad r=r(T),\qquad N=n+m
\]
of [C1633](Yin_C_A1633_v1.md#a-prescribed-dimension).
Assume \(r>0\), since otherwise all selections are empty.
Let \(x(u)\) be the inverse of \(d(x)\) for \(0<u<r\), with endpoint values \(-\infty,+\infty\).
Write \(H\) for binary entropy with natural logarithms.

There is a stationary family of diagonal projections \(E_u,F_u\), \(0\le u\le r\), with
\[
              E_u\le E_v,\qquad F_u\le F_v
                         \quad(0\le u\le v\le r)                     \tag{1}
\]
simultaneously almost surely.
For each \(u\) the pair has the conditional optimal law of [C1635](Yin_C_A1635_v1.md#statement), using the empty law at zero, the graph law at \(x(u)\) in the interior and the relative optimum at \(r\).
In particular \(\mathrm t(E_u)=\mathrm t(F_u)=u\).
For each specified \(u\) the submatrix \(F_u T E_u:E_u\to F_u\) is almost surely injective with dense range.
The expected total number of disagreements at root sites between any two pairs is exactly \(2(v-u)\), the minimum possible.

Use \(A_u\) for any one of the three families
\[
                         TE_u,\qquad F_u T,\qquad F_u T E_u.
\]
Let \(h_u\) be the entropy of the selected columns, the selected rows or the pair respectively, given the original background and independent uniform priorities.
For \(0\le u<v\le r\) put \(\eta=v-u\).
Then
\[
 \begin{split}
     2\mathcal P(A_v)&=2\mathcal P(A_u)-
                      \int_u^v x(w)\,dw+h_u-h_v,\\
       |h_v-h_u|&\le
          \begin{cases}
             nH(\eta/n)&\text{for columns},\\
             mH(\eta/m)&\text{for rows},\\
             NH(2\eta/N)&\text{for the pair}.
          \end{cases}                                               \tag{2}
 \end{split}
\]
The integral can be \(+\infty\) only at \(v=r\), giving a divergent logarithm there.
The logarithms on the left converge to their full rank values as \(v\uparrow r\), including divergence.
For the two-sided restrictions the positive singular counts
\(b_B(s)=\mathrm t\mathbf1_{(0,s]}(|B|)\)
satisfy
\[
                 |b_{F_vTE_v}(s)-b_{F_uTE_u}(s)|\le\eta
                                          \quad (s>0).              \tag{3}
\]
For either one-sided family the count at \(v\) exceeds or equals that at \(u\) and the difference is at most \(\eta\).

## Argument

### Two ordered sampling steps

Start with a countable dense set of dimensions including zero and \(r\).
The row kernels
\[
                \frac{e^{x(u)}TT^*}{1+e^{x(u)}TT^*}
\]
increase in operator order, using zero and the support \(Q\) of \(|T^*|\) at the endpoints.
[C1638 (1)](Yin_C_A1638_v1.md#statement) gives ordered stationary couplings given the background for any two dimensions.
Use [successive conditional joinings and a limit on countably many times](Yin_C_A1640_v1.md#general-kernels-and-simultaneous-sampling) to obtain the increasing row family \(F_u\) with the required conditional marginals.

Now include the entire countable row family in the background.
For each of its dimensions put
\[
                  P_u=\operatorname{proj}
                              \overline{\operatorname{ran}(T^* F_u)} .
\]
These projections increase.
At zero \(P_0=0\), and at \(r\) one has \(P_r=P\), the support of \(|T|\), almost surely.
Indeed the row sampling there gives \(F_rT\) of rank \(r\) by [C1632 (2)](Yin_C_A1632_v1.md#a-submatrix-on-the-support-dimension).
Thus \(P_r\le P\) has the same trace.
Sample increasing \(E_u\) with conditional kernels \(P_u\) by the same coupling argument in this enlarged background.
For each \(u\) the conditional kernel uses only \(T,F_u\), so the conditional law given just the original background and \(F_u\) is the one in [C1635](Yin_C_A1635_v1.md#a-finite-parameter).
At \(r\) this also gives the conditional independence of both selections.

Pass to right limits from the countable family at the remaining dimensions.
The graph laws vary continuously on finite patterns, including at both endpoints.
Indeed for \(B=e^{x/2}T\) the diagonal blocks of the graph projection are \((1+B^*B)^{-1}\) and \(BB^*(1+BB^*)^{-1}\).
The off-diagonal block \(B(1+B^*B)^{-1}\) and its adjoint tend strongly to zero at the two ends by polar decomposition and bounded convergence of the scalar functions of \(|T|\) and \(|T^*|\).
At the upper end the limiting projection is \((1-P)\oplus Q\), which gives the stated law after complementing the inputs.
Thus right limits have the required conditional laws by bounded convergence and the finite determinant formulas.
The ordering persists and the trace identities prove the disagreement count in (1).
Any coupling has cost at least this much by the difference of the expected root sums.

### The entropy error and the dimension integral

For the two marginal laws C1641 (1) applied in both directions and Jensen's inequality bound the entropy change by the first two quantities of (2).
Here the sum of the expected conditional disagreement probabilities is \(\eta\) on either side by (1).
For the joint law complement all input bits, at both dimensions.
This leaves each entropy and every disagreement unchanged.
The resulting laws are determinantal, so [C1641 (1)](Yin_C_A1641_v1.md#statement) and Jensen give the last bound with total \(2\eta\).

Write \(L(u)=\inf_x(\Psi(x)-ux)\).
For the three choices one has
\[
                          2\mathcal P(A_u)+h_u=L(u).                \tag{4}
\]
For the pair this is [C1633 (1)](Yin_C_A1633_v1.md#a-prescribed-dimension).
For just the rows in the interior use [C1635 (3)](Yin_C_A1635_v1.md#revealing-the-rows-first), and for just the columns use that identity for the adjoint.
At \(r\) use [one-sided sampling in C1632](Yin_C_A1632_v1.md#a-submatrix-on-the-support-dimension), and at zero use the empty sets.

On the interior, \(d'(x)>0\) by differentiating the displayed row kernel in trace on the positive spectrum.
Differentiating \(L(u)=\Psi(x(u))-u x(u)\) therefore gives \(L'(u)=-x(u)\).
As \(u\downarrow0\), \(\Psi(x(u))\to0\) and \(u|x(u)|\to0\) by \(d(x)\le e^x\mathrm t(T^*T)\).
At the other end, [C1633](Yin_C_A1633_v1.md#optimizing-the-dimension-and-taking-the-limit) gives the limit \(2\mathcal P(T)=L(r)\).
Thus the integral of the derivative gives the asserted formula also as an improper integral.
There is no subtraction of divergent logarithms, because \(L(u)\) is always finite for \(u<r\).
The entropy bounds prove the convergence for each logarithm.

### Singular counts

For the two-sided selections consider the count strictly above \(s\).
It cannot decrease as both sides increase, since restricting the input and projecting the output are contractions.
Its increase is at most \(2\eta\), since
\[
       F_vTE_v-F_uTE_u=(F_v-F_u)TE_v+F_uT(E_v-E_u)
\]
has rank at most \(2\eta\).
For the latter bound on counts, intersect the high spectral space of the larger map with the kernel of the difference.
On this intersection the smaller map has the same strict lower norm bound, so the intersection has trace at most the smaller high count by meeting its complementary spectral space trivially.
For the monotonicity use the high space of the smaller map inside its input, on which the larger map has at least as large a norm at every vector.
Subtracting the high counts from the ranks, which differ by \(\eta\), proves (3).
With just one restriction the high count changes by at most \(\eta\), proving the remaining assertion.

## Current assessment

[Selected decision](#decision-reviewed-increasing-minors)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T11:26 |
| status | open |
| reason | The two stages of conditioning, the endpoint laws and the three logarithmic comparisons await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Simultaneous increasing selections, the entropy error for both and either side, the inverse dimension integral including the endpoints, and the small positive count comparison. |
| argument | [Argument](#argument) | Couple all row kernels first and then all conditional column projections, take right limits and use the law of each dimension and the disagreement bound to control the error. |
| dependency | [C1632](Yin_C_A1632_v1.md#decision-reviewed-exact-rank-sampling) | Rank and exact costs for one or both selections at the upper endpoint. |
| dependency | [C1633](Yin_C_A1633_v1.md#decision-reviewed-variational-minors) | Graph sample, variational identity and limiting values. |
| dependency | [C1635](Yin_C_A1635_v1.md#decision-reviewed-conditional-minors) | Conditional column law, marginal logarithmic formula and full rank relative optimum. |
| dependency | [C1638](Yin_C_A1638_v1.md#decision-reviewed-invariant-coupling) | Monotone coupling with stationary background on any countable group. |
| dependency | [C1640](Yin_C_A1640_v1.md#decision-reviewed-invariant-product-comparison) | Successive conditional joinings and passage to countably many ordered times. |
| dependency | [C1641](Yin_C_A1641_v1.md#decision-reviewed-entropy-modulus) | Bound using the actual conditional disagreement probabilities in a coupling. |

### Decision reviewed-increasing-minors

| Field | Value |
| --- | --- |
| date | 2026-12-24T11:30 |
| status | proved |
| reason | I accept the proof after checking the two ordered couplings in their respective backgrounds, the entropy errors and the improper integral at full rank against independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Simultaneous increasing selections, the entropy error for both and either side, the inverse dimension integral including the endpoints, and the small positive count comparison. |
| argument | [Argument](#argument) | Couple all row kernels first and then all conditional column projections, take right limits and use the law of each dimension and the disagreement bound to control the error. |
| dependency | [C1632](Yin_C_A1632_v1.md#decision-reviewed-exact-rank-sampling) | Rank and exact costs for one or both selections at the upper endpoint. |
| dependency | [C1633](Yin_C_A1633_v1.md#decision-reviewed-variational-minors) | Graph sample, variational identity and limiting values. |
| dependency | [C1635](Yin_C_A1635_v1.md#decision-reviewed-conditional-minors) | Conditional column law, marginal logarithmic formula and full rank relative optimum. |
| dependency | [C1638](Yin_C_A1638_v1.md#decision-reviewed-invariant-coupling) | Monotone coupling with stationary background on any countable group. |
| dependency | [C1640](Yin_C_A1640_v1.md#decision-reviewed-invariant-product-comparison) | Successive conditional joinings and passage to countably many ordered times. |
| dependency | [C1641](Yin_C_A1641_v1.md#decision-reviewed-entropy-modulus) | Bound using the actual conditional disagreement probabilities in a coupling. |
| review | [R1602](../audits/reviews/Yin_R_A1602_v1.md#finding) | Independent inspection of simultaneous ordering, the individual laws at every fixed dimension, entropy, the logarithmic comparisons and positive counts. |
