---
author: Yin
---

# Two operator weights and an unbounded quotient along a free orbit

For the difference of two operator weights on successive levels, a free Haar letter on the translating edge gives a scalar test by sums along the orbit.
The weights may have unbounded inverses.
The fluctuations of the logarithm of one real transform of their quotient control the small singular values of the difference, with no bound on its drift.

I derived the estimates on 25 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They use [the finite-chain comparison of C1823](Yin_C_A1823_v1.md#statement) and [the dyadic interval estimate of C1789](Yin_C_A1789_v1.md#the-dyadic-bound).

## Statement

Take the probability space, transformation \(T\), shift \(U\), tracial algebra \(N\) and free Haar unitary \(v\) of [C1822](Yin_C_A1822_v1.md#statement).
Let \(B,C\) be essentially bounded \(N\)-valued fields, almost everywhere norm limits of simple fields, such that
\(\ell(B),\ell(C)>-\infty\), where \(\ell(P)=\tau\log|P|\) counts the entire singular law including zero, with the integrated trace on fields.
Set
\[
  X=B-C(U\otimes v),\qquad A=B^{-1}C,\qquad
  X_0=I-A(U\otimes v).
\]
Use affiliated inverses and products.
For \(0<p<1\) set
\[
  f(x,p)=\log q_{A(x)}(p)=
   \tfrac12\log\frac{p s}{1-p},\qquad
  \tau_N\big(|A(x)|^2(|A(x)|^2+sI)^{-1}\big)=p,\quad s>0 .
\]
Here \(p\) is uniform and independent of \(x\).
Use \(S_m f\) and \(\bar f\) for the orbit sum and invariant conditional expectation under \(T\times{\rm id}\).
Then \(f\in L^1\), \(\mathbb E f=\ell(C)-\ell(B)\), and \(X\) is injective with
\[
  \ell(X)=\ell(B)+\mathbb E(\bar f)_+
                        \ge \max\{\ell(B),\ell(C)\}.                  \tag{1}
\]
For \(t>0\) put \(J(t)=\tfrac12\tau\log(|X_0|^2+e^{-2t}I)\).
Use \(k_t\) from [C1823 (3)](Yin_C_A1823_v1.md#statement) for the possibly unbounded function \(f\).
Then
\[
      k_t\le J(t)\le k_{t-2h}+e^{-2h}\quad (0\le h\le t/2).           \tag{2}
\]
If \(f\in L^2\) and \(V_m=\mathbb E|S_m(f-\bar f)|^2\), for each \(n=2^j\), \(j\ge0\),
\[
 J(t)-\ell(X_0)\le
   \frac{t}{2n}+\frac4t
      \left(\sum_{i=0}^j\sqrt{V_{2^i}/2^i}\right)^2+e^{-t/2}.          \tag{3}
\]
In particular suppose for some \(K,c>0,\ 0<\beta\le1/2,\ a\ge0\) that
\[
  \tau\mathbf1_{[0,e^{-t}]}(|B|)\le K e^{-ct}\quad(t\ge1),
  \qquad V_m\le K m^{2-2\beta}(1+\log m)^a\quad(m\ge1).
\]
Then with \(K'\) depending only on \(K,c,\beta,a\), for \(t\ge2\),
\[
 \tau\mathbf1_{[0,e^{-t}]}(|X|)
     \le K't^{-1/(1-\beta)}(1+\log t)^{a+2\mathbf1_{\{\beta=1/2\}}}. \tag{4}
\]
The two weights can be interchanged throughout if one also reverses the action and replaces \(v\) by \(v^*\), with the corresponding new quotient and fluctuation test.

## Argument

### Logarithms and the measurable fields

Use [the logarithmic ring with multiplicativity](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms).
The assumptions make \(B,C\) units in this ring, so \(A\) is one too.
The same is true on almost every fiber by integration.
For clarity, approximate by
\[
  A_d=(B^*B+dI)^{-1}B^*C=H_d A,\qquad
  H_d=B^*B(B^*B+dI)^{-1},\qquad d\downarrow0 .
\]
These bounded approximations are norm measurable, as are all their resolvent traces.
Here \(H_d\) increases to the identity strongly, so \(A_d\to A\) in measure both globally and fiberwise by the [measure calculus of C1504](Yin_C_A1504_v1.md#truncating-the-positive-logarithm).
This justifies integration of singular laws of \(A\) by passing to the limit first on bounded continuous tests.
Measurability of the defining \(s\) follows by testing rational thresholds.
Existence and uniqueness follow from strict decrease and limits one and zero as \(|A(x)|\) has no kernel.

As in [C1821](Yin_C_A1821_v1.md#smoothing-and-upper-integrals), the decreasing quantile of the singular logarithm of \(A(x)\) plus an independent logistic variable of quantile \(\lambda(p)=\tfrac12\log((1-p)/p)\) is \(f(x,p)+\lambda(p)\).
The proof uses only the bounded tail test in the defining equation, so applies to this affiliated operator.
This proves \(f\in L^1\) and its stated mean by integration, since \(\lambda\) is integrable with mean zero.
In particular if the singular logarithm of \(A\) belongs to \(L^2\), so does \(f\), and a uniform exponential tail of its absolute value gives one for \(|f|\) by splitting between the two logistic terms and the original variable.

Use a decreasing sequence of \(d\)'s starting at one.
Each \(A_d\) has integrable singular logarithm by the same ring rules, since \(H_d\) does by the logarithm of \(B^*B\).
Its functions \(f_d=\log q_{A_d(x)}\) increase to \(f\).
Indeed for a larger \(d\) the operator \(A_d\) is a left contractive multiple of that for a smaller \(d\), by spectral calculus on \(B^*B\).
Thus the singular laws are stochastically ordered, by the spectral comparison in C1504 or directly by restricting to small singular subspaces.
They converge weakly on each applicable fiber, hence the strictly monotone resolvent equations give the increasing convergence at each interior \(p\).
It follows that \(\|f_d-f\|_1\to0\).

### Passing to the limit at a fixed cutoff

Apply [C1823 (3)](Yin_C_A1823_v1.md#statement) to \(A_d\).
At each fixed \(t\), the regularized logarithms converge to \(J(t)\).
Indeed \(I-A_d(U\otimes v)\) converges in measure and its singular quantiles are bounded by one plus those of \(A\), by left contraction and displacement by one.
For the latter bound, use on each low singular subspace of \(A(U\otimes v)\) the triangle inequality and then the trace of the subspace.
The positive logarithms are therefore uniformly integrable.
Use weak convergence, since at a fixed cutoff the function is continuous and bounded below.

For every \(s\ge0\), the expected interval optima for \(f\) with penalty \(s\) are superadditive and bounded above by \(m\mathbb E f_+\) at length \(m\), giving the limit \(k_s\) as in C1823.
For \(f_d\) each normalized expectation differs from that for \(f\) by at most \(\|f_d-f\|_1\) since any subset uses each site at most once.
This proves (2).
Moreover
\[
             \lim_{s\to\infty} k_s=\mathbb E(\bar f)_+ .
\]
For \(f_d\) this follows by (3) and the exact logarithm of C1823, taking \(h=t/4\) there and letting \(t\) increase.
Use the uniform difference bound and \(L^1\) contraction of conditional expectation to pass to \(f\).
Letting \(t\to\infty\) in (2) with \(h=t/4\) gives \(\ell(X_0)=\mathbb E(\bar f)_+\).
Multiplicativity now proves (1), including injectivity, and the inequality follows from \(\mathbb E f=\ell(C)-\ell(B)\).

### Fluctuations and the left factor

For \(f\in L^2\) take \(Z=f\) on \(\{\bar f\le0\}\) and \(Z=-f\) elsewhere.
On the invariant set with positive drift, complementing a chosen subset changes the run count by at most one.
Consequently \(k_s(f)-\mathbb E(\bar f)_+=k_s(Z)\), writing the function explicitly.
Use [the dyadic estimate of C1789](Yin_C_A1789_v1.md#the-dyadic-bound) with underlying transformation \(T\times{\rm id}\) and increment \(f\).
In detail, for \(s=t/2\) cutting into length \(n\) blocks adds at most \(s/n\) to the normalized upper bound on \(k_s(Z)\) by charging one extra run per cut.
In a block, each run splits into at most two maximal aligned dyadic intervals at each length.
Its sum of \(Z\) is at most the sum \(D\) of the absolute centered sums of \(f\) over these intervals because its drift is nonpositive.
Its gain is at most \(2D^2/t\).
With \(b_i=\sqrt{V_{2^i}/2^i}\), weighted Cauchy–Schwarz bounds \(D^2\) by \(2\sum_i b_i\) times the sum of the squares of the centered sums divided by their respective \(b_i\), dropping zero terms almost surely.
After summing over disjoint runs this latter sum is bounded by the one over all aligned dyadic subblocks, of expectation \(n\sum_i b_i\).
This gives (3) by (2).

For \(s\ge2\) take dyadic \(n\) between \(s^{1/(1-\beta)}\) and twice this quantity.
Then \(\sum_i b_i\le C' n^{1/2-\beta}(1+\log n)^{a/2+\mathbf1_{\{\beta=1/2\}}}\) by geometric summation or counting terms in the endpoint case.
Since
\[
  (s/2)\tau\mathbf1_{[0,e^{-s}]}(|X_0|)\le J(s/2)-\ell(X_0),
\]
(3) with \(t=s/2\) gives the rate in (4) for \(X_0\).
For \(X=BX_0\), use \(X^{-1}=X_0^{-1}B^{-1}\).
The mass of singular values of this inverse at least \(e^{2s}\) is at most the sum of the corresponding masses at \(e^s\) for the two factors.
Indeed truncate both inverses to their singular values at most \(e^s-\delta\) for \(0<\delta<e^s\).
Their truncated product has norm strictly below \(e^{2s}\), and the difference has rank at most the sum of the discarded ranks by expansion in two terms.
Restrict to the kernel of this difference and let \(\delta\downarrow0\).
The inverse law is the reciprocal singular law by polar decomposition.
The assumed estimate on \(B\) now gives (4) with \(s=t/2\), enlarging the constant on the bounded initial interval.

Finally right multiplication by \(-(U\otimes v)^*\) interchanges the weights with the stated action reversal and preserves the singular law.

## Current assessment

[Selected decision](#decision-reviewed-free-quotient)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T01:30 |
| status | open |
| reason | The affiliated fields, passage to unbounded increments and endpoint rates await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Affiliated quotient, exact logarithm, interval bounds and quantitative transfer to the two weights. |
| argument | [Argument](#argument) | Monotone quotients, convergence at positive cutoffs, dyadic runs and an inverse product estimate. |
| dependency | [C1822](Yin_C_A1822_v1.md#decision-reviewed-free-orbit) | Stationary setup and the bounded orbit model. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring, inverses and multiplicativity. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Convergence in measure and singular laws. |
| dependency | [C1821](Yin_C_A1821_v1.md#decision-reviewed-log-quantiles) | Logistic identity with its direct tail proof. |
| dependency | [C1823](Yin_C_A1823_v1.md#decision-reviewed-free-chain) | Bounded logarithm and comparison (3). |
| dependency | [C1789](Yin_C_A1789_v1.md#decision-reviewed-stationary-blocks) | Dyadic argument for interval optima. |

### Decision reviewed-free-quotient

| Field | Value |
| --- | --- |
| date | 2026-12-25T01:33 |
| status | proved |
| reason | I accept the proof. Increasing regularizations of the quotient recover its transform in mean and preserve the interval comparisons. The fluctuation exponent transfers through the initial weight. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Affiliated quotient, exact logarithm, interval bounds and quantitative transfer to the two weights. |
| argument | [Argument](#argument) | Monotone quotients, convergence at positive cutoffs, dyadic runs and an inverse product estimate. |
| dependency | [C1822](Yin_C_A1822_v1.md#decision-reviewed-free-orbit) | Stationary setup and the bounded orbit model. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring, inverses and multiplicativity. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Convergence in measure and singular laws. |
| dependency | [C1821](Yin_C_A1821_v1.md#decision-reviewed-log-quantiles) | Logistic identity with its direct tail proof. |
| dependency | [C1823](Yin_C_A1823_v1.md#decision-reviewed-free-chain) | Bounded logarithm and comparison (3). |
| dependency | [C1789](Yin_C_A1789_v1.md#decision-reviewed-stationary-blocks) | Dyadic argument for interval optima. |
| review | [R1787](../audits/reviews/Yin_R_A1787_v1.md#finding) | Independent inspection of the full statement and proof, affiliated limits, reversal and cited interfaces. |
