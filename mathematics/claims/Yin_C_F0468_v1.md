---
author: Yin
---

# Sharp log-power tests under a vanishing average diagonal log moment

<a id="statement"></a>
## Thresholds and a pathwise diagonal formula

Take the [rational functions of one affine form](Yin_C_F0466_v1.md#statement) without reachable finite poles, with a pole at infinity of a characteristic coefficient.
Write
\[
     X_n=b I+\sum_j c_j W_j,\qquad
     D_i=(X_n)_{ii}-b,\qquad Y_i=\log^+|D_i|,
\]
with some \(c_j\ne0\) and \(\log^+0=0\).
Use zero shift and the Drazin choice at failures.
Write \(\nu_n,\nu\) for input eigenvalue probabilities and their free Brown limit, and \(\mu_n,\mu\) for the output probabilities and free Brown limit.
Use the [triangular model](../tasks/Yin_T_F0013_v2.md#input-model) with centered strict upper entries of second absolute moment \(1/n\), (L-off), (D-trunc) and any coupling across sizes.
Assume for fixed \(1\le p<\infty\)
\[
                     n^{-1}\sum_i\mathbb E Y_i^p\longrightarrow0.          \tag{1}
\]
For \(p=1\) this holds under the vanishing average expected positive log for each active color in [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

Take continuous real tests of growth \(O(1+(\log^+|y|)^\alpha)\), \(\alpha>0\).
The following are the exact guarantees over these laws for each given \(S,X\).

| Convergence of output integrals to the Brown integrals | Range |
| --- | --- |
| Almost surely, simultaneously on the class | \(2\alpha<p\) |
| In probability or for mean measures | \(\alpha\le p\) |
| In absolute mean of order \(r>0\) | \(\alpha\max(1,r)\le p\) |

For ordinary potential convergence on any fixed disk of positive finite radius in \(L^q\), \(1\le q<\infty\), the guarantees are those for the test exponent \(\alpha=1\).
In particular they hold in probability for all \(p\), in \(r\)-th absolute mean exactly as a uniform guarantee for \(r\le p\), and almost surely as a uniform guarantee for \(p>2\).
Under (D-trunc) alone with no (1), none of the positive log-power exponents or ordinary potential conclusions in these modes is guaranteed.
All counterexamples can use centered entries and exact evaluation in every dimension almost surely.
The failures of exponent guarantees concern the radial test itself.

More precisely, set \(g_\alpha(t)=(\log^+ t)^\alpha\).
For every fixed \(0<\alpha\le p\), almost surely
\[
         \int g_\alpha(|z|)\,d(\nu_n-\nu)(z)
                    - n^{-1}\sum_iY_i^\alpha\longrightarrow0.            \tag{2}
\]
Thus even outside the guaranteed almost-sure range within \(0<\alpha\le p\), almost-sure convergence for the output test class is equivalent to almost-sure vanishing of this last diagonal average.
For \(\alpha=1\), the same equivalence holds for almost-sure unadjusted potential convergence.
The input formula permits random diagonal averages without a pathwise bound.

<a id="proof"></a>
## Logarithmic tails in expectation

We use the [single-letter test equivalence](Yin_C_F0463_v1.md#growth) and its [ordinary potential criterion](Yin_C_F0463_v1.md#offset).
The [affine comparison](Yin_C_F0455_v1.md#statement) gives almost-sure weak convergence of the inputs.
All output log powers are finite in the limit, and all finite pole tests converge even in every positive finite moment since their singularities are a positive distance from \(E=b+\operatorname{span}_{\mathbb R}\{c_j\}\).
The input probabilities are carried by \(E\).
Only the log-power test at infinity remains, for which it suffices to work with \(\nu_n\).

Put \(A=\operatorname{diag}(D_i)\), \(Z=X_n-A\), including \(bI\) in \(Z\).
The normalized Hilbert–Schmidt square of \(Z\) has bounded expectation by the second moment conditions.
Moreover
\[
             n^{-1}\sum_i s_i(Z)^{1/2}=O(1)
                   \quad\text{almost surely},                           \tag{3}
\]
by the [pathwise power bound](Yin_C_F0393_v1.md#paths) applied to each zero-diagonal color and the singular value inequality for a sum, or by applying the degree-one estimate in that proof to the affine expression.
Indeed counts above \(t\) for a sum of two matrices are bounded by the sum of the counts above \(t/2\) for the summands, by discarding their large singular directions.
All singular values in this proof are counted with multiplicity.

For \(d\ge1,\ R\ge1\) use \(\Phi_{d,R}(t)=(g_d(t)-g_d(R))^+\).
For any matrix \(M\),
\[
           \sum_i\Phi_{d,R}(|\lambda_i(M)|)
                         \le \sum_i\Phi_{d,R}(s_i(M)).                  \tag{4}
\]
Indeed the [exterior power comparison](Yin_C_F0393_v1.md#proof) gives this for \(d=1\) at every \(R\).
For \(d>1\) write \(v=\log^+t,\ u=\log R\).
Use
\[
  (v^d-u^d)^+=d u^{d-1}(v-u)^+
             +\int_u^\infty d(d-1)w^{d-2}(v-w)^+\,dw .
\]

Apply (4) with \(d=p\) and \(M=X_n\).
The singular value count inequality, integrated against the increasing function \(\Phi_{p,R}\), bounds the right side by
\[
              \sum_i\Phi_{p,R}(2|D_i|)+\sum_i\Phi_{p,R}(2s_i(Z)).
\]
For \(R\ge4\) the first sum is at most \(2^p\sum_iY_i^p\).
For the second use \(\Phi_{p,R}(2t)\le o_{R\to\infty}(1)t^2\) uniformly on \(t\ge0\).
By (1), after division by \(n\) the upper limit of the expected excess tends to zero with increasing \(R\).
This implies vanishing expected tails, by bounding \(g_p\) by twice the excess wherever \(g_p>2g_p(R)\).
Truncation and weak convergence give absolute mean convergence for \(g_\alpha\) for all \(\alpha\le p\).
The powers of these integrals of order \(r>1\) with \(r\alpha\le p\) are uniformly integrable asymptotically, since they are dominated by the integrals of \(g_{r\alpha}\) by Jensen, which converge in absolute mean.
This proves the positive probability and mean assertions, also for \(r<1\) by concavity.

To verify (1) at \(p=1\) under the indicated condition on all colors, split each \(\log(1+|W_{j,ii}|)\) according to whether \(|W_{j,ii}|\) exceeds one.
Above one the additive \(\log 2\) costs only the vanishing average exceedance probability in addition to the assumed positive logs.
Below one use Cauchy–Schwarz with (D-trunc).
Then use \(\log(1+\sum_j |c_j W_{j,ii}|)\le\sum_j\max(1,|c_j|)\log(1+|W_{j,ii}|)\).

<a id="matching"></a>
## Separating the largest diagonal entries on a path

Fix \(0<\alpha\le p\) and \(d=\max(1,\alpha)\).
With probability one
\[
              n^{-1}\sum_{|D_i|\le n^4}Y_i^d\longrightarrow0 .           \tag{5}
\]
Indeed the expectation tends to zero by (1) and the power mean inequality.
The centered fourth moment of this average is \(O((1+\log n)^{4d}/n^2)\), since the independent summands before averaging are bounded by \((4\log n)^d\) and each surviving index in the expansion occurs at least twice.
This is summable, proving (5).

Work on the event of (3), (5) and weak convergence.
Also \(\|Z\|\le n^2\) eventually by the bound on its expected Hilbert–Schmidt square and summability.
For each size large enough we can label the eigenvalues of \(X_n\) by \(i\) so that
\[
                       |\lambda_i-D_i|\le 4n^3 .
\]
Indeed along \(A+tZ\), \(0\le t\le1\), every eigenvalue lies in the union of the closed disks about \(D_i\) of radii \(n^2\), by the inverse bound outside and the geometric series.
The count in each connected component of this union remains constant by root continuity.
The diameter of a component is at most \(2n^3\), by a chain of at most \(n\) touching disks.
Match within each component.
Independently label the singular values of \(X_n\) according to the decreasing order of \(|D_i|\).
They differ from the corresponding \(|D_i|\) by at most \(n^2\), by the variational principle.

Put \(I=\{i:|D_i|>n^4\}\).
Its relative size tends to zero by (D-trunc) and bounded concentration for the diagonal indicators, for instance by the same fourth moment argument at a fixed threshold.
We include that event in our path assumptions.
For \(i\in I\) and \(a=\alpha,d\), the mean value estimate gives uniformly
\[
    |g_a(|\lambda_i|)-Y_i^a|+|g_a(s_i(X_n))-Y_i^a|
               \le C_a n^3\sup_{t>n^4/2}\frac{(\log t)^{a-1}}t=o(1).
\]
This holds at arbitrarily high entries.
In (4) with the chosen \(d\), subtracting the matched large terms on both sides therefore gives, for fixed \(R\ge4\),
\[
      \sum_{i\notin I}\Phi_{d,R}(|\lambda_i|)
           \le \sum_{i\notin I}\Phi_{d,R}(s_i(X_n))+o(n).
\]
The remaining singular values are at most \(2n^4\).
For \(R\le t\le2n^4\), their count above \(t\) is at most
\[
        \#\{i\notin I:|D_i|>t/2\}+\#\{j:s_j(Z)>t/2\}.
\]
Indeed subtract \(|I|\) from the full singular count when positive after subtraction, taking the positive part otherwise, and use \(|D_i|>t/2\) for every removed index.
Integration bounds the remaining sum on the right by
\[
          2^d\sum_{i\notin I}Y_i^d+o_{R\to\infty}(1)\sum_i s_i(Z)^{1/2}.
\]
The uniform coefficient tending to zero follows from \(\sup_{t>R/2}g_d(2t)/\sqrt t\to0\).
Thus the remaining eigenvalues have vanishing \(g_d\) tails by (3) and (5), and hence vanishing \(g_\alpha\) tails.
Weak convergence is unchanged on removing \(o(n)\) points with divisor \(n\).
Consequently the remaining \(g_\alpha\) integral tends to its free value.
Adding back the matched terms and using (5) also for the smaller exponent proves (2).

<a id="threshold"></a>
## Almost-sure threshold

If \(2\alpha<p\), put \(a=p/\alpha>2\).
For \(T_i=Y_i^\alpha\) we have \(\sum_i\mathbb E T_i^a=o(n)\) and hence \(\sum_i\mathbb E T_i=o(n)\).
Take \(2/a<\theta<1\).
The probability that any \(T_i>n^\theta\) is \(o(n^{1-a\theta})\), summable.
For \(T_i'=T_i\wedge n^\theta\), the chord bound on the exponential and independence give
\[
     \mathbb E\exp(n^{-\theta}\textstyle\sum_i T'_i)
                 \le\exp((e-1)n^{-\theta}\textstyle\sum_i\mathbb E T'_i)
                 =\exp(o(n^{1-\theta})).
\]
Markov at any fixed positive threshold for the average gives summable probabilities.
This proves almost-sure vanishing of the diagonal term in (2).
The cited single-letter criteria now give the pathwise assertions, including the exact equivalences.

<a id="examples"></a>
## Sharp examples

For every example take real signed strict upper entries of modulus \(1/\sqrt n\), independently with fair signs in every color.
In a chosen active color with coefficient \(c\ne0\) take independent continuous raw diagonals uniform on \([-1,1]\), with an independent symmetric signed spike of modulus \(e^{T_n}\) in **normalized** units added at the first site on a specified event.
All other diagonals can be zero.
The event and magnitude use only independent auxiliary randomness at that site.
At each size the spike has finite magnitude and every entry is centered.
Conditional on the spike and the strict uppers, every denominator test is a nonzero polynomial in the continuous raw diagonals by its top product term.
Thus exactness holds almost surely in every size.

When a spike occurs with \(T_n/\log n\) sufficiently large, the input has an eigenvalue of modulus at least \(|c| e^{T_n}/2\).
Indeed the rank-one diagonal spike has one nonzero eigenvalue and the rest of the matrix has norm \(O(\sqrt n)\).
Use the same homotopy on a circle of half the spike radius as in the component comparison.
By the [root growth at infinity](Yin_C_F0463_v1.md#tests) the output log-power integral on this event is at least \(c_\alpha T_n^\alpha/n\) for all large sizes.
Its free target is finite.
The same lower bound up to fixed factors and a bounded subtraction applies to the ordinary potential error at \(\alpha=1\) by the [centered kernel bound](Yin_C_F0393_v1.md#kernel).
Condition (1) holds whenever the spike probability \(p_n\) satisfies \(p_n T_n^p/n\to0\).
All examples satisfy (D-trunc) since only one unbounded diagonal site is used.

* For \(2\alpha\ge p\), take \(T_n=(n^2\sqrt{\log n})^{1/p}\), \(p_n=1/(n\log n)\) and independent sizes, starting at \(n\ge3\).
  The quantity in (1) tends to zero, but the lower bound diverges on the spikes occurring infinitely often almost surely.
* For \(\alpha>p\), take \(T_n=n^\theta\) with \(1/\alpha<\theta<1/p\) and \(p_n=1\).
  This gives divergence even in probability and for mean measures.
* For \(\alpha r>p\), take \(T_n=n^\theta\) with \(\theta>r/(\alpha r-p)\) and \(p_n=T_n^{-p}\).
  The contribution to the error moment of order \(r\) is at least a fixed multiple of \(n^{-r}T_n^{\alpha r-p}\) eventually, tending to infinity.
* Without (1), take \(T_n=e^n\) and \(p_n=1\).
  Every fixed positive log-power exponent fails even in probability.

These examples prove necessity in the table and for the stated potential modes.

## Current assessment

[Selected decision](#decision-logpowers-reviewed)

## Assessment history

### Decision logpowers-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T22:39 |
| status | open |
| reason | Matching the largest diagonal entries first permits a convex logarithmic estimate on the remaining eigenvalues even when the specified test power is below one. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Uniform thresholds](#statement) | Probability, absolute means, almost-sure convergence, and the pathwise formula. |
| argument | [Expected tails](#proof) | Logarithmic majorization, input hypotheses and moment transfer. |
| support | [Separating the largest entries](#matching) | Joint comparison with the ordered singular values and deletion of the large terms. |
| support | [Almost-sure threshold](#threshold) | The diagonal average for exponents below half the control exponent. |
| support | [Sharp examples](#examples) | Divergent subsequences and failure of probability and moment criteria. |
| dependency | [Rational functions of one affine form](Yin_C_F0466_v1.md#statement) | Output and absence of finite reachable poles. |
| dependency | [Triangular model](../tasks/Yin_T_F0013_v2.md#input-model) | Independence and diagonal truncation. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Diagonal logarithm hypothesis at exponent one. |
| dependency | [Single-letter test equivalence](Yin_C_F0463_v1.md#growth) | Equivalence for rational output test classes. |
| dependency | [Ordinary potential criterion](Yin_C_F0463_v1.md#offset) | Equivalence for every disk potential norm. |
| dependency | [Affine comparison](Yin_C_F0455_v1.md#statement) | Almost-sure weak input convergence. |
| dependency | [Pathwise power bound](Yin_C_F0393_v1.md#paths) | Pathwise half-power sum for each color without its diagonal. |
| dependency | [Exterior power comparison](Yin_C_F0393_v1.md#proof) | Exterior powers and comparisons at every radius. |
| dependency | [Root growth at infinity](Yin_C_F0463_v1.md#tests) | Root growing with positive exponent at infinity. |
| dependency | [Centered kernel bound](Yin_C_F0393_v1.md#kernel) | Deterministic lower bound on potential errors from the first log moment. |

### Decision logpowers-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T22:42 |
| status | proved |
| reason | Removing the largest matched terms before using convex logarithms gives the pathwise formula down to every positive exponent up to the hypothesis. Independent inspection supports all thresholds including endpoint failures. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Uniform thresholds](#statement) | Probability, absolute means, almost-sure convergence, and the pathwise formula. |
| argument | [Expected tails](#proof) | Logarithmic majorization, input hypotheses and moment transfer. |
| support | [Separating the largest entries](#matching) | Joint comparison with the ordered singular values and deletion of the large terms. |
| support | [Almost-sure threshold](#threshold) | The diagonal average for exponents below half the control exponent. |
| support | [Sharp examples](#examples) | Divergent subsequences and failure of probability and moment criteria. |
| dependency | [Rational functions of one affine form](Yin_C_F0466_v1.md#statement) | Output and absence of finite reachable poles. |
| dependency | [Triangular model](../tasks/Yin_T_F0013_v2.md#input-model) | Independence and diagonal truncation. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Diagonal logarithm hypothesis at exponent one. |
| dependency | [Single-letter test equivalence](Yin_C_F0463_v1.md#growth) | Equivalence for rational output test classes. |
| dependency | [Ordinary potential criterion](Yin_C_F0463_v1.md#offset) | Equivalence for every disk potential norm. |
| dependency | [Affine comparison](Yin_C_F0455_v1.md#statement) | Almost-sure weak input convergence. |
| dependency | [Pathwise power bound](Yin_C_F0393_v1.md#paths) | Pathwise half-power sum for each color without its diagonal. |
| dependency | [Exterior power comparison](Yin_C_F0393_v1.md#proof) | Exterior powers and comparisons at every radius. |
| dependency | [Root growth at infinity](Yin_C_F0463_v1.md#tests) | Root growing with positive exponent at infinity. |
| dependency | [Centered kernel bound](Yin_C_F0393_v1.md#kernel) | Deterministic lower bound on potential errors from the first log moment. |
| review | [Independent review](../audits/reviews/Yin_R_F0472_v1.md#finding) | All assertions, the deterministic matching, moment comparison and centered spike examples. |
