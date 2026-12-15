---
author: Yin
---

# Sharp power tests and local logarithmic potentials for Wigner polynomials

<a id="statement"></a>
## What weak convergence already implies

Use the [fixed laws](Yin_C_F0186_v47.md#statement) or the [triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) with (L-off) and bounded average raw diagonal second moments in each color.
Independence is required only within each size, as in those models.
In the implications conditional on weak convergence below, the diagonal means need not vanish in either model.
Let \(T_N=P(W^{(N)})\) for a fixed matrix polynomial of degree \(k\ge1\) and fixed coefficient size \(m\).
Let \(\mu_N\) count its eigenvalues with algebraic multiplicity and mass \(1/(mN)\) each.
Suppose \(\mu_N\) tends weakly almost surely to a deterministic compactly supported probability \(\mu\).
For scalar polynomials under the original fixed laws with centered diagonals this hypothesis holds with \(\mu=\mu_{P(s)}^{\rm Br}\) by the [all-size Brown theorem](Yin_C_F0186_v47.md#statement).

1. On one event of probability one, integrals converge for all continuous real tests with \(|f(z)|\le C(1+|z|^r)\) for \(0<kr\le1\) under fixed laws and \(0<kr<1\) under the array hypotheses.
2. The mean measures converge against all such tests for \(0<kr\le2\) in both models.
   In fact the corresponding random integrals converge in mean absolute error.
3. Write \(U_\nu(w)=\int\log|w-y|\,d\nu(y)\), locally up to planar null sets.
   For \(1\le q<\infty\) and disks \(D_R=\{|w|<R\}\), \(0<R<\infty\), almost surely simultaneously
   \[
      \|U_{\mu_N}-U_\mu\|_{L^q(D_R)}\longrightarrow0.
   \]
   Every positive finite power of each displayed norm tends to zero in expectation as well.

Both test conclusions include all finite powers of logarithmic growth.
The exponents in 1 and 2 are sharp as uniform guarantees over these models and polynomials of a given degree, even assuming almost-sure weak convergence.
The almost-sure guarantees are for arbitrary couplings, with possibly different events for different couplings.
They leave room for stronger estimates under special couplings.
These are project deductions for [F0012, Axis C](../tasks/Yin_T_F0012_v4.md#axis-c-modes).
They do not supply the missing weak law for general arrays or a pointwise-in-\(w\) logarithmic limit.

<a id="proof"></a>
## From one input to a polynomial

For a list of nonnegative numbers say that its \(a\)-power tails vanish if the limsup in \(N\) of the list average of \(x^a\mathbf1_{x>M}\) tends to zero as \(M\to\infty\).
For mean tails take expectation before the limsup.
We first reduce both estimates to the singular values of individual inputs.

Let \(t_i=\max(1,\max_j s_i(W_j^{(N)}))\) for decreasing singular values and \(1\le i\le N\).
Removing the first \(i-1\) singular directions in each input gives a tuple of norm at most \(t_i\).
By telescoping each word, evaluation differs by rank at most \(B(i-1)\), where one may take \(B=m\max(1,\sum_u |u|)\) with the sum over the words present.
The truncated evaluation has norm at most \(C_P t_i^k\).
Thus \(s_{1+B(i-1)}(T_N)\le C_P t_i^k\) whenever this index exists.
Grouping at most \(B\) consecutive terms proves that vanishing \(a\)-power tails of input singular values imply vanishing \(r=a/k\) tails of output singular values.
This sharpens the [small-power estimate](Yin_C_F0186_v4.md#small-power-tightness) at the relevant endpoints.

For any matrix with eigenvalues \(\lambda_i\) ordered by decreasing modulus and singular values \(s_i\),
\[
 \sum_i\log^+(|\lambda_i|/u)\le\sum_i\log^+(s_i/u)\qquad(u>0).
\]
Indeed the product over the first \(l\) eigenvalue moduli is at most the norm of the \(l\)-th exterior power, the product of the first \(l\) singular values.
Take \(l\) equal to the number above \(u\) on the left.
Integrating against \(u^{r-1}du\) from \(M\) to infinity controls \(\sum_{|\lambda_i|>2M}|\lambda_i|^r\) by \(C_r\sum_{s_i>M}s_i^r\), by scaling \(u\) by the relevant modulus in each term.
This also holds for expected tails.
The same argument at \(M=0\) bounds the full eigenvalue power sum by the singular power sum.

<a id="mean"></a>
## The second power in mean

For one color \(W\), let \(B_N\) have zero diagonal and upper entries obtained by keeping raw entries of modulus at most \(\sqrt N\), centering, then dividing by \(\sqrt N\).
Use the Hermitian reflection below the diagonal.
Then \(\mathbb E\operatorname{tr}_N |W-B_N|^2=o(1)\) by (L-off) at one and the average diagonal bound, with \(\operatorname{tr}_N\) normalized.
Fixed laws satisfy (L-off) by dominated convergence.
Moreover \(\mathbb E\operatorname{tr}_N B_N^4=O(1)\).
In the closed walks of length four every participating unoriented edge must recur for a nonzero expectation.
Two edges give \(O(N^3)\) walks with expectations bounded by \(N^{-2}\).
One edge gives \(O(N^2)\) walks bounded by \(4/N\) since the normalized entries have modulus at most two.
Division by \(N\) gives the assertion.
The inequality \(s_{2i-1}(X+Y)\le s_i(X)+s_i(Y)\) follows by adding rank-\((i-1)\) approximations.
Grouping pairs and bounding a sum by twice its larger summand therefore gives vanishing mean second-power tails of \(W\) from the fourth-moment bound and the negligible mean square remainder.
In particular no convergence theorem for the empirical input law is needed here.

<a id="paths"></a>
## The first power on sample paths

Write \(Y\) for each normalized independent upper or diagonal entry of one color, with weights \(h=2\) or \(1\) respectively.
We have \(\sum\mathbb E|Y|^2=O(N)\) and \(\sum\mathbb E|Y|^2\mathbf1_{|Y|>1}=o(N)\).
Split \(W\) into the matrices of small and large entries at modulus one without recentering.
The small part has bounded normalized squared Hilbert--Schmidt norm almost surely.
Indeed the sum of \(h |Y|^2\mathbf1_{|Y|\le1}/N\) has bounded mean, summands bounded by \(2/N\) and total variance \(O(1/N)\), so Bernstein's inequality gives summable deviations above any fixed tolerance.
Hence its singular \(a\)-power tails vanish for \(0<a\le1\).

For the large part \(H\), concavity applied to the diagonal entries of \(HH^*\) in its spectral representation and then subadditivity give
\[
 \operatorname{tr}_N |H|^a\le S_N:=N^{-1}\sum h |Y|^a\mathbf1_{|Y|>1}.
\]
The mean of \(S_N\) tends to zero.
For \(a<1\), choose \(0<\delta<1/a-1\) and discard \(|Y|>N^{1/a-\delta}\).
The probability of any discard is \(O(N^{1-2/a+2\delta})\), summable.
Each remaining summand is bounded by \(2N^{-a\delta}\), with total variance \(O(1/N)\) since \(2a\le2\).
Another application of Bernstein's inequality gives \(S_N\to0\) almost surely.

For fixed laws at \(a=1\), treat each of the two raw laws \(X\) separately.
The probability of discarding any \(|X|>N^{3/2}\) is summable because
\(\sum_N N^2\mathbb P(|X|>N^{3/2})\le C\mathbb E|X|^2\).
For the remaining terms of \(S_N\), centering and expanding the fourth power of the sum leaves only single indices and pairs.
There are at most \(N^2\) entries of weight at most \(2N^{-3/2}\) in raw units.
The fourth centered moment of their sum is bounded by
\[
 C N^{-4}\mathbb E\big[|X|^4\mathbf1_{|X|\le N^{3/2}}\big]
       +C N^{-2}(\mathbb E|X|^2)^2 .
\]
This is summable since \(\sum_{N\ge\max(1,x^{2/3})}N^{-4}\le C/(1+x^2)\).
Markov's inequality and Borel--Cantelli finish the endpoint.
Pairing singular values of the small and large parts as above proves the asserted input tail estimates.
Use just the endpoint or a countable sequence increasing to one, as appropriate.
Continuous cutoffs now prove 1 and 2 from weak convergence and the eigenvalue tail bounds, using bounded convergence on each fixed cutoff for 2.
The pathwise reasoning covers every test on the same event.

<a id="kernel"></a>
## A bounded kernel after subtracting one scalar

For any fixed finite \(q\ge1\), the map
\[
 y\longmapsto g_y,\qquad
 g_y(w)=\log|w-y|-\log^+|y|,\quad w\in D_R,
\]
is continuous into \(L^q(D_R)\) and tends to zero there as \(|y|\to\infty\).
For bounded centers use translation continuity of the logarithm cut off outside a sufficiently large disk, which belongs to \(L^q\) by polar integration.
For \(|y|>2R+1\), the expression is uniformly \(O(R/|y|)\).
Thus weak convergence of probabilities implies norm convergence of the integrals of \(g_y\).
Indeed approximate this continuous map on the one-point compactification uniformly by finite sums of fixed vectors times bounded continuous scalar functions using a partition of unity.

For measures with finite \(\ell(\nu)=\int\log^+|y|\,d\nu(y)\), the integral equals \(U_\nu-\ell(\nu)\) by Fubini.
Consequently, given weak convergence, convergence of the potentials on even one disk in \(L^1\) is equivalent to convergence of the scalar \(\ell\), and then all finite local \(L^q\) limits follow.
Here the scalar converges almost surely by 1.
Take integer \(R,q\) and use restriction and Hölder for simultaneity.
Also the norms of the bounded-kernel integrals are uniformly bounded, and for every \(b\ge1\)
\[
 \mathbb E\ell(\mu_N)^b
 \le\mathbb E\int(\log^+ |y|)^b\,d\mu_N(y)
 \le C_{b,k}\left(1+\mathbb E\int |y|^{2/k}\,d\mu_N(y)\right).
\]
The last side is bounded by the preceding estimates, so arbitrarily high moments give uniform integrability for each required power.

<a id="sharp"></a>
## Why the endpoints differ

Take \(P(x)=x^k\), zero diagonal and real symmetric inputs.
Then the statistic of \(|z|^r\) is \(N^{-1}\sum_i|\lambda_i(W)|^a\) with \(a=kr\).
Its limit predicted by the compact free law is at most \(2^a\).
Use independent sizes for the pathwise counterexamples.

For \(a>1\) choose a symmetric raw law with tail proportional to \(x^{-\alpha}\) for all large \(x\), rescaled to variance one, where
\(2<\alpha<3/(1/2+1/a)\).
The probability that some upper entry in raw units exceeds \(C N^{1/2+1/a}\) in modulus is bounded below by a positive constant times
\(\min(1,N^{2-\alpha(1/2+1/a)})\).
These probabilities have divergent sum.
Infinitely often the operator norm is at least \(C N^{1/a}\), so the statistic is at least \(C^a\), with \(C>2\).
For mean failure at \(a>2\), use \(2<\alpha<a\).
The very same norm lower bound by a single normalized entry gives infinite expected statistic at every \(N\ge2\).
Weak convergence holds in these examples by the fixed-law theorem.

For the array endpoint \(a=1\), fix \(C>2\).
At every sufficiently large size take independent signed raw entries of modulus \(C N^{3/2}\) with probability \(p_N=1/(N^3\log N)\), otherwise of modulus
\[
 b_N=\left(\frac{1-p_N C^2 N^3}{1-p_N}\right)^{1/2}.
\]
Use independent fair signs and any admissible bounded initial laws.
Then \(b_N\to1\), the variance is one and the (L-off) contribution is \(C^2/\log N\) eventually for each fixed cutoff.
The chance of a spike is comparable to \(1/(N\log N)\), so the statistic is at least \(C\) infinitely often.
Weak convergence still holds almost surely.
Indeed the expected number of unordered pairs of distinct spikes is \(O((N\log N)^{-2})\), so eventually the perturbation of the signed matrix with common raw modulus \(b_N\) has rank at most two.
Hermitian interlacing, the fixed-law semicircle limit for the signs and continuity of \(x\mapsto x^k\) conclude the check.

## Current assessment

[Selected decision](#decision-power-tests-reviewed)

## Assessment history

### Decision power-tests-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T11:17 |
| status | open |
| reason | The candidate argument separates sample-path and mean power tails and derives finite local potential norms from weak convergence. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Tests and local potentials](#statement) | Uniform exponent guarantees and counterexamples, conditional on weak convergence outside the fixed scalar case. |
| argument | [Proof beginning with polynomial comparison](#proof) | Full argument through the endpoint counterexamples. |
| support | [Mean tails](#mean) | Second-power input endpoint. |
| support | [Pathwise tails](#paths) | First-power fixed-law endpoint and strict array range. |
| support | [Centered kernel](#kernel) | Every finite local exponent and moment. |
| support | [Counterexamples](#sharp) | Sharpness under the respective model quantifiers. |
| dependency | [All-size Brown convergence](Yin_C_F0186_v47.md#statement) | The unconditional fixed scalar case and weak limits in the examples. |

### Decision power-tests-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T11:24 |
| status | proved |
| reason | Independent review verifies the tail transfers, both endpoint arguments, the sharpness examples and the centered-kernel upgrade. The original scalar case uses centered fixed diagonal laws. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Tests and local potentials](#statement) | Uniform exponent guarantees and counterexamples, conditional on weak convergence outside the fixed scalar case. |
| argument | [Proof beginning with polynomial comparison](#proof) | Full argument through the endpoint counterexamples. |
| support | [Mean tails](#mean) | Second-power input endpoint. |
| support | [Pathwise tails](#paths) | First-power fixed-law endpoint and strict array range. |
| support | [Centered kernel](#kernel) | Every finite local exponent and moment. |
| support | [Counterexamples](#sharp) | Sharpness under the respective model quantifiers. |
| dependency | [All-size Brown convergence](Yin_C_F0186_v47.md#statement) | The unconditional fixed scalar case and weak limits in the examples. |
| review | [Independent review](../audits/reviews/Yin_R_F0397_v1.md#power-tests) | All three conclusions and proofs, including the distinction between conditional and unconditional results and uniform optimality. |
