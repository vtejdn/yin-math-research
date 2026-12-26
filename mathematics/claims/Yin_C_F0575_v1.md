---
author: Yin
---

# Logarithmic test functions for matrix polynomials with exceptional diagonal entries

We address the [diagonal assumptions](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) and [unbounded tests](../tasks/Yin_T_F0012_v4.md#axis-c-modes).
For diagonal log moments of order at least one the probability and mean thresholds of [the one-form theorem](Yin_C_F0468_v1.md#statement) hold for every fixed matrix polynomial whose characteristic polynomial depends on the inputs.
For the almost-sure assertion the same generalization fails.
A product of two independent Hermitian matrices can distribute the effect of one exceptional diagonal entry among a growing number of eigenvalues.
The results below leave a range of concave tests open at the diagonal second log moment and do not classify the individual polynomials in all regimes.

<a id="statement"></a>
## Assumptions and guarantees

Use the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) with centered strict upper entries of second absolute moment \(1/n\), (L-off), and an arbitrary coupling across sizes.
Fix a matrix polynomial \(P\) of order \(m\) in the selfadjoint variables.
Let \(\mu_n\) count the eigenvalues of \(P(W)\) with algebraic multiplicity and mass \(1/(mn)\) each.
Let \(\mu\) be the compactly supported Brown probability of \(P(s)\) for free standard semicirculars with normalized channel trace.
Use the [word-chain realization](Yin_C_F0394_v1.md#planar) and the [projection](Yin_C_F0521_v1.md#polynomial) \(\pi\) onto the orthogonal complement of the real directions invisible to its numerator determinant.
Put \(y_i=(W_{j,ii})_j\), \(Y_i=\log^+\|\pi y_i\|\), with \(\log^+0=0\).
Assume
\[
  \frac1n\sum_i\mathbb E\min(1,\|\pi y_i\|^2)\longrightarrow0,
  \qquad
  \frac1n\sum_i\mathbb E Y_i^p\longrightarrow0,\quad 0<p<\infty .       \tag{1}
\]
For \(\alpha>0\) take all continuous real \(f\) with \(|f(z)|\le C_f(1+g_\alpha(z))\), where \(g_\alpha(z)=(\log^+|z|)^\alpha\).
Write \(I_n(f)=\int f\,d(\mu_n-\mu)\).

When \(\pi\ne0\) and \(p\ge1\), the following guarantees are sharp for each fixed \(P\).

| Conclusion for every such test | Exact range |
| --- | --- |
| \(I_n(f)\rightarrow0\) in probability | \(\alpha\le p\) |
| Convergence against the mean measures | \(\alpha\le p\) |
| \(\mathbb E\lvert I_n(f)\rvert^r\rightarrow0\), \(0<r<\infty\) | \(\alpha\max(1,r)\le p\) |

Mean measures are tested at sufficiently large sizes.
Convergence for them in the stated range holds even in absolute mean for the random integrals.
For almost-sure conclusions assume also \(\mu_n\Rightarrow\mu\) almost surely in the coupling considered.
When \(p>2\) the exact almost-sure range for each fixed \(P\) with \(\pi\ne0\) is \(2\alpha<p\), with one event for all these exponents and tests.
For arbitrary \(p>0\), the almost-sure guarantee fails for each such \(P\) whenever \(2\alpha\ge p\).
These failures at \(2\alpha\ge p\) for each \(P\) use circular Gaussian strict uppers.

If \(P\) has the same empirical eigenvalue probabilities on every finite Hermitian tuple as a fixed matrix polynomial normal on every such tuple, the table holds for all \(p>0\) and the almost-sure range is exactly \(2\alpha<p\), still taking \(\pi\ne0\).
In this case almost-sure weak convergence follows under the stated array conditions.
In contrast, for \(P=x_1x_2\) the following failures hold even with almost-sure weak convergence and centered entries.

* If \(p<1\), every \(\alpha>0\) can fail even in probability, for the means and for every positive error moment.
* If \(p<2\), every \(\alpha>0\) can fail almost surely.
  At \(p=2\) there is failure for every \(\alpha\ge1/2\).

All failures use the radial test \(g_\alpha\).
For \(p=2,\ 0<\alpha<1/2\) the [final calculation](#remaining) gives necessary features of a counterexample conditional on weak convergence.
For \(\pi=0\) all tests converge exactly in every dimension, as explained below.

At \(\alpha=1\) these conclusions give the corresponding classification for ordinary potential error in each local \(L^q\) norm, \(1\le q<\infty\), on disks of positive finite radius.
For \(\pi\ne0\), convergence in probability is guaranteed exactly for \(p\ge1\), convergence in positive absolute mean of order \(r\) exactly for \(p\ge\max(1,r)\), and almost-sure convergence given almost-sure weak convergence exactly for \(p>2\).
These claims concern uniform guarantees over laws for the given \(P\).

<a id="weak"></a>
## The role of projected truncation

By [determinant invariance](Yin_C_F0520_v1.md#invisible), changing the diagonal tuple at each site from \(y_i\) to \(\pi y_i\) preserves the entire characteristic polynomial.
This replacement suffices for deterministic bounds and leaves the projected vectors independent across sites.
To apply the weak theorem requiring independence also across colors, use instead the [independent translation](Yin_C_F0521_v1.md#remove) under the first condition of (1).
That argument invokes no additional strict-upper hypothesis.
It preserves the characteristic polynomial, leaves strict upper entries unchanged and gives (D-trunc) in each color.
The [weak theorem in probability](Yin_C_F0418_v6.md#statement) now applies because the polynomial denominator has determinant one.
The [almost-sure assembly](Yin_C_F0571_v1.md#assembly) applies, for instance, if all noisy numerator blocks pass its separation test.
In the spike and cycle examples below the strict upper entries on a principal set of \(n-o(n)\) sites in every color are circular Gaussian, so their pseudovariances are zero.
These ordered pairs alone give the positive lower bound in [the separation test](Yin_C_F0561_v1.md#statement), since every term is nonnegative.

When \(\pi=0\), determinant invariance allows removal of every input, including its off-diagonal part.
Thus \(\mu_n\) is the eigenvalue probability of \(P(0)\) identically.
It equals \(\mu\) by applying the weak theorem to zero diagonals and circular Gaussian strict uppers.

Suppose the finite probabilities agree with those of a fixed polynomial \(Q\) as in the normal case above.
The projection is the same for \(Q\) because invariance of all finite characteristic polynomials is equivalent to invariance of the finite probabilities.
Use the independently translated inputs satisfying (D-trunc).
For rational \(a,b\), the real projection \(z\mapsto a\operatorname{Re}z+b\operatorname{Im}z\) of each probability is the spectral law of the selfadjoint polynomial \(a\operatorname{Re}Q+b\operatorname{Im}Q\) by normality.
By [selfadjoint polynomial convergence](Yin_C_F0397_v1.md#weak) these projected measures converge almost surely, simultaneously for these countably many pairs.
Their deterministic limits are the projections of \(\mu\) by the weak theorem in probability.
The coordinate projections give tightness in the plane.
Every subsequential weak limit therefore agrees with \(\mu\) by continuity and uniqueness of the characteristic function, proving the almost-sure assertion.
For example \(x_1^2x_2^2\) and \(x_2 x_1^2 x_2\) have identical finite characteristic polynomials by cyclic rotation, and the second is selfadjoint.

Given the corresponding weak convergence already, the positive tail transfers below only use the second condition of (1).
The pair of conditions in (1) is equivalent to \(n^{-1}\sum_i\mathbb E\big[(\log(1+\|\pi y_i\|))^p\big]\rightarrow0\).
Indeed on every interval \([0,\epsilon]\) all three integrands are uniformly small as \(\epsilon\downarrow0\).
Away from that interval the positive log power plus the truncated square and the power of \(\log(1+t)\) bound one another up to fixed factors.
The positive log power alone gives no weak guarantee, as \(P=x_1\) with constant normalized diagonal \(1/2\) and circular Gaussian strict uppers has the translated semicircle limit.
The projected truncation is also unnecessary in some individual laws.
For \(P=(x_1-c)^2\) with \(0<c<1/2\), a constant normalized diagonal \(2c\) and the same strict uppers give the target by symmetry of the centered semicircle law, although \(\pi=I\) and projected truncation fails.
Both examples follow from the centered weak limit, the scalar spectral mapping theorem and continuity of pushforward under a fixed continuous map.

<a id="transfer"></a>
## Transferring tails

For a nonnegative list \(a_i\), use the tail average of order \(b>0\) above \(K\), namely the average of \(a_i^b\mathbf1_{\{a_i>K\}}\).
Vanishing tails mean that its upper limit as \(n\rightarrow\infty\) tends to zero as \(K\rightarrow\infty\), either on a path or after expectation as specified.
Write \(Z_j\) for the \(j\)-th input with zero diagonal.
For every \(b>0\), the lists of \(\log^+s_i(Z_j)\) have vanishing tails of order \(b\) in expectation and almost surely.
Indeed the expected average squared singular value is bounded by the variance normalization and the pathwise average of the square roots is bounded by the [zero-diagonal estimate](Yin_C_F0393_v1.md#paths).
Every positive log power is little-oh of either positive power of its argument at infinity.

Let \(A_j=Z_j+\operatorname{diag}((\pi y_i)_j)\).
At a positive threshold \(t\), the singular count of \(A_j\) is at most the sum of the singular count of \(Z_j\) above \(t/2\) and the number of \(\|\pi y_i\|>t/2\), by removing the corresponding singular directions.
Thus if \(n^{-1}\sum_iY_i^b\rightarrow0\) in expectation or along a path, the log singular lists of \(A_j\) have vanishing tails of order \(b\) in the same sense.
For example integrate the count bound for the increasing function \((\log^+t)^b\mathbf1_{\{\log^+t>K\}}\), including its jump, and use \(\log^+(2t)\le 2\log^+t\) for \(2t>e^K,\ K\ge2\).
The [rank truncation bound](Yin_C_F0393_v1.md#proof) transfers these tails to the log singular list of \(P(A)\) for every \(b>0\).
Indeed the bound groups a fixed number of output singular values below \(C_P\max(1,\max_j s_i(A_j))^{\deg P}\) for each index \(i\), with the input lists ordered decreasingly.
The additive constant and degree in the logarithm only rescale large thresholds and their powers by fixed factors.

For \(b\ge1\) the [integrated exterior power bound](Yin_C_F0427_v1.md#tails) transfers these tails to the log moduli of the eigenvalues, unchanged by the projection.
Explicitly, with \(z_i\) the decreasing positive logarithms of eigenvalue moduli and \(x_i\) the decreasing positive singular logarithms, exterior powers give \(\sum_{i\le j}z_i\le\sum_{i\le j}x_i\) for each \(j\), by restricting on the left to the positive terms.
Maximizing after subtracting \(jK\) gives \(\sum_i(z_i-K)_+\le\sum_i(x_i-K)_+\).
For \(b>1\) integrate the same inequality at thresholds \(K+t\) against \(b(b-1)t^{b-2}\,dt\) on \(t>0\) to obtain the corresponding bound for the \(b\)-th powers of the positive parts.
On \(z_i>2K\), \(z_i^b\le2^b(z_i-K)_+^b\), proving the transfer.
In the normal case apply the same singular bound to \(Q(A)\).
The list of its singular values equals the list of its absolute eigenvalues, giving the transfer for every \(b>0\) by equality of the finite probabilities.
Use \(b=p\) in expectation.
Cutting off the tests and using weak convergence in probability gives absolute mean convergence for every \(\alpha\le p\) in the indicated cases, since the bounded errors converge in absolute mean.
For \(r\le1\) use concavity.
For \(r>1\), Jensen bounds the \(r\)-th power of the tail integral by the integral of the \(r\)-th power on that tail, so \(r\alpha\le p\) suffices as well.

For paths, whenever \(2b<p\), the [independent truncation argument](Yin_C_F0468_v1.md#threshold) gives \(n^{-1}\sum_i Y_i^b\rightarrow0\) almost surely.
It uses only nonnegativity, independence across sites and \(p/b>2\).
For \(p>2\) choose a countable sequence \(1\le b<p/2\) increasing to \(p/2\).
In the normal case one can choose positive \(b<p/2\) for every \(p>0\).
On the intersection with the weak event, the tails just proved and continuous cutoffs give the simultaneous almost-sure assertions.
The [bounded centered kernel](Yin_C_F0393_v1.md#kernel) identifies ordinary potential convergence with convergence of the integral of \(g_1\) in all the indicated modes.
Indeed the centered errors converge with weak convergence and have bounded disk norms, and subtracting the two potential errors gives a constant function.

<a id="spike"></a>
## One outlier for each polynomial with a visible direction

Fix \(j\) with \(\pi e_j\ne0\).
By the [one-site degree formula](Yin_C_F0520_v1.md#statement), at some finite size \(l\) a Hermitian tuple \(X\) has a characteristic polynomial for \(P((X_a+\mathbf1_{\{a=j\}}t e_{11})_a)\) depending nontrivially on \(t\).
Consequently for some fixed \(h\ge1\) the unnormalized trace of its \(h\)-th power depends nontrivially on \(t\).
Indeed for a square matrix \(B\) the formal identity
\[
       \log\det(I-uB)=-\sum_{h\ge1}\operatorname{Tr}(B^h)u^h/h
\]
follows by expanding over its eigenvalues.

Retain the diagonal vectors of \(X\) on the first \(l\) sites, padding by zeros.
Let \(H_n(t,x)\) be the same trace of a power with these diagonals, the same change at site one and the unscaled strict upper entries given by independent real coordinates \(x\) for their real and imaginary parts.
The total degree is uniformly bounded.
Every coefficient of a positive power of \(t\) is preserved on passing from size \(n\) to \(n+1\) and setting the new coordinates equal to zero, since the extra summand in the trace is then independent of \(t\).
Thus the greatest exponent \(d>0\) of \(t\) occurring at any size \(n\ge l\), and the greatest total degree \(a\) in \(x\) of its coefficient at any such size, occur together at some fixed \(n_0\).
For every \(n\ge n_0\) the homogeneous part of degree \(a\) of this coefficient restricts to the same nonzero polynomial on the coordinates up to \(n_0\).

Now take \(x=G/\sqrt{2n}\) with independent real standard Gaussians.
Write \(A_n\) for the resulting coefficient of \(t^d\).
If \(a=0\), it is a fixed nonzero constant.
Otherwise choose a real unit vector supported on the strict upper coordinates among the first \(n_0\) sites where that fixed homogeneous part is nonzero.
Condition on all Gaussian directions orthogonal to this vector.
As a polynomial of the remaining standard Gaussian, \(A_n\) has leading coefficient \(c(2n)^{-a/2}\) with a fixed \(c\ne0\).
Terms containing a complementary coordinate cannot affect this coefficient by maximality of \(a\).
If \(\lvert A_n\rvert<|c|(2n)^{-a/2} n^{-2a}\), this Gaussian lies within \(n^{-2}\) of one of at most \(a\) complex roots by factorization.
The conditional probability is \(O_a(n^{-2})\) by the bounded real density.
Almost surely eventually \(|A_n|\ge n^{-C}\) for a fixed \(C\).
All lower coefficients are bounded by \(n^{C'}\) almost surely eventually, since all standardized Gaussians have modulus at most \(n\) eventually by summability and the fixed trace expansion has polynomially many terms of bounded degree.

For any \(T_n/\log n\rightarrow\infty\), at both \(t=\pm e^{T_n}\) the leading term dominates.
Eventually almost surely \(|H_n(t,x)|\ge e^{dT_n/2}\).
Bounding this trace by \(mn\) times the \(h\)-th power of the spectral radius proves, with \(c_\alpha>0\),
\[
                  \int g_\alpha\,d\mu_n\ \ge\ c_\alpha T_n^\alpha/n      \tag{2}
\]
on the sizes using either spike.
The probability of the good event at each size tends to one independently of the spike choice.

For centered examples replace each nonzero fixed diagonal value \(u\) independently by \(u\) with probability \(1-n^{-3}\) and \(-(n^3-1)u\) otherwise.
The prescribed values then occur eventually almost surely, and the added cost in (1) tends to zero for every fixed \(p\).
Add the independent signed spike with probability \(q_n\) at the designated site and color, using fair signs.
These changes preserve independence of the actual entries.
Only \(l\) diagonal sites are used, so (1) holds whenever \(q_nT_n^p/n\rightarrow0\).
All strict uppers are normalized circular Gaussians.
In particular the weak limit holds almost surely.
Use independent sizes.

* For \(2\alpha\ge p\), let \(T_n=(n^2\sqrt{\log n})^{1/p}\) and \(q_n=1/(n\log n)\).
  The spikes occur infinitely often almost surely, and (2) diverges along them.
* For \(\alpha>p\), take \(q_n=1\) and \(T_n=n^\theta\), \(1/\alpha<\theta<1/p\).
  The lower bound diverges in probability, so the nonnegative test fails also in mean and in every positive error moment.
* For \(r\alpha>p\), take \(T_n=n^\theta\), \(\theta>r/(r\alpha-p)\), and \(q_n=T_n^{-p}\).
  On a spike the lower bound diverges on the good event.
  The expected \(r\)-th power of the absolute error is at least a constant times \(n^{-r}T_n^{r\alpha-p}\) for all large sizes, which diverges.
* Without the second condition of (1), \(T_n=e^n,\ q_n=1\) gives failure for every positive \(\alpha\) in all modes with the first condition intact.

<a id="cycle"></a>
## Distributing one spike over a long cycle

Set \(P=x_1x_2\), so \(\pi=I\) by [scalar invariance](Yin_C_F0520_v1.md#invisible).
Choose odd \(k=k_n\ge3\), \(k=o(n)\), and label the first \(k\) sites by \(\mathbb Z/k\mathbb Z\).
In this block use the two reflections
\[
                         a(i)=-i,\qquad b(i)=1-i .
\]
For color one use an independent fair signed entry of modulus \(n^{-1/2}\) on each transposition of \(a\), and for color two do likewise on \(b\).
At the unique fixed point of \(a\) use the signed spike of modulus \(e^{T_n}\) with probability \(q_n\) and zero otherwise.
At the unique fixed point of \(b\) use an independent fair sign.
All other diagonals are zero.

Within the complement use normalized circular Gaussian strict uppers.
For every still unspecified strict upper entry, including the links to the complement, take zero except with probability \(n^{-6}\), when it has fair sign and modulus \(n^{5/2}\).
Use mutual independence within sizes, Hermitian reflection below the diagonal and independent sizes.
All strict upper entries are centered of second absolute moment \(1/n\).
The exceptional pairs meet only \(O(nk)=o(n^2)\) positions, proving (L-off).
The first condition of (1) costs at most \(2/n\), and the second costs exactly \(q_nT_n^p/n\).
The weak limit holds almost surely by [separation](#weak).
By a union bound the exceptional entries intended to vanish all do so eventually almost surely, with failure probability \(O(n^{-4})\).

On these good sizes with a spike, the isolated block of the product is a weighted permutation matrix for \(a\circ b:i\mapsto i-1\).
Its \(k\)-th power is scalar of modulus \(e^{T_n}n^{-(k-1)}\), since each reflection has one fixed point and \(k-1\) moving sites.
All \(k\) eigenvalues therefore have the same log modulus, giving
\[
        \int g_\alpha\,d\mu_n \ \ge\
        \frac{k}{n}\left(\frac{T_n}{k}-\frac{k-1}{k}\log n\right)_+^\alpha .    \tag{3}
\]

* If \(p<1\), take \(k\sim n/\log n,\ q_n=1,\ T_n=n^{1+\delta}\) with \((1+\delta)p<1\) and \(\delta>0\).
  The right side diverges for every \(\alpha>0\) on good sizes, proving all the asserted failures.
* If \(p<2\), use the same \(k,T_n\) with \(0<\delta\) chosen so \((1+\delta)p<2\), and \(q_n=1/(n\log n)\).
  Then (1) holds and (3) diverges almost surely along the infinitely many spike sizes for every \(\alpha>0\).
* For \(p=2\), use \(k\sim n/\sqrt{\log n}\), \(T_n=10n\sqrt{\log n}\), and \(q_n=1/(n\log n\log\log n)\) at sufficiently large sizes.
  The second average in (1) equals \(100/\log\log n\).
  The spikes still occur infinitely often almost surely.
  The bound (3) diverges there for \(\alpha>1/2\) and tends to \(3\) for \(\alpha=1/2\).
  The latter exceeds the free integral, at most \(\sqrt{\log 4}\) since \(\|s_1s_2\|\le4\).

The endpoint example does not settle the smaller exponents.
For \(0<\alpha<1\), positivity of the bracket in (3) implies \(k\le 2T_n/\log n\) at large sizes.
Thus the block contribution is at most \(2^{1-\alpha}T_n/[n(\log n)^{1-\alpha}]\).
If \(p=2,\ \alpha<1/2\), a contribution exceeding a fixed tolerance would require \(T_n\ge c n(\log n)^{1-\alpha}\).
At those sizes (1) forces \(q_n=o(1/[n(\log n)^{2-2\alpha}])\), summable.
This obstruction concerns the displayed cycle construction alone.

<a id="remaining"></a>
## Necessary features of a counterexample at the second log moment

Assume (1) with \(p=2\), fix \(0<\alpha<1/2\), and work on almost-sure weak convergence.
Choose \(1/[2(1-\alpha)]<\beta<1\) and \(1/2<\gamma<\beta(1-\alpha)\).
Almost surely
\[
       \int_{\log^+|z|>(\log n)^\beta} g_\alpha(z)\,d\mu_n(z)
                       \longrightarrow0.                                \tag{4}
\]
If convergence of the test class fails on such a path, there must be a subsequence with a single site \(i_n\) satisfying
\[
    Y_{i_n}/n\longrightarrow\infty,\qquad
    Y_{i_n}/[n(\log n)^\gamma]\longrightarrow0,\qquad
    \frac1n\sum_{i\ne i_n}Y_i\longrightarrow0.
\]
For each fixed \(R>\max(1,\|P(s)\|)\) along this subsequence, at least \(c n/(\log n)^{\alpha\beta}\) eigenvalues counted with multiplicity must lie in \(R<|z|\le \exp((\log n)^\beta)\) for all sufficiently large indices.
Here \(c>0\) can depend on the failing path and test.

Indeed set \(D_n=n^{-1}\sum_iY_i\).
Its mean vanishes by (1), and independence gives \(\operatorname{Var}(D_n)=o(1/n)\).
Chebyshev's inequality and summability of \(1/[n(\log n)^{2\gamma}]\) give \(D_n=o((\log n)^\gamma)\) almost surely.
The singular count, rank truncation and exterior estimates in [the transfer](#transfer), used for the entire first log moment, give
\[
                         \int g_1\,d\mu_n\le C(1+D_n)
\]
eventually on each path in a full event.
Here \(C\) may depend on the path through the bounded half-power singular averages of the zero-diagonal inputs.
Division by \((\log n)^{\beta(1-\alpha)}\) proves (4).

Fix \(3/4<\theta<1\).
The probability of two sites with \(Y_i>n^\theta\) is at most \((\sum_i\mathbb E Y_i^2/n^{2\theta})^2=o(n^{2-4\theta})\), summable.
The average of \(Y_i\wedge n^\theta\) tends to zero almost surely by the exponential chord estimate in [the independent truncation argument](Yin_C_F0468_v1.md#threshold), since its untruncated expectation vanishes and \(\theta<1\).
Along any subsequence with bounded \(D_n\), the displayed first moment bound gives vanishing tails of order \(\alpha<1\), hence convergence of all the tests by weak convergence.
On a subsequence where a test error stays bounded away from zero, \(D_n\) must therefore tend to infinity.
The unique exceptional site accounts for \(D_n\) up to \(o(1)\), giving the three assertions.
For any indicated \(R\), the test integral on the closed disk converges by weak convergence because the boundary has zero limiting mass.
The contribution above the upper radius vanishes by (4).
In between, the absolute test is bounded by \(C_f(1+(\log n)^{\alpha\beta})\).
The necessary eigenvalue count follows on that same subsequence.

## Current assessment

[Selected decision](#decision-logs-reviewed)

## Assessment history

### Decision logs-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T08:52 |
| status | open |
| reason | The single-site trace argument and a pair of finite reflections test different obstructions. The stated thresholds and the necessary condition at the second log moment await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Test exponents](#statement) | All stated ranges and failures, including the conditional pathwise assertions and the potential consequences. This includes the necessary features of a counterexample at the second logarithmic moment below. |
| support | [Second-moment obstruction](#remaining) | Necessary features of a pathwise failure below one half. |
| argument | [Weak limits and invariance](#weak) | Full proof including the projected assumptions and the normal case. |
| support | [Tails](#transfer) | Singular values, absolute eigenvalues and integrals. |
| support | [One very large eigenvalue](#spike) | One-site trace witness for each visible matrix polynomial. |
| support | [Many eigenvalues](#cycle) | Reflection construction and the endpoint of this construction. |
| support | [diagonal assumptions](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Diagonal hypotheses. |
| support | [unbounded tests](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Logarithmic test problem. |
| dependency | [the one-form theorem](Yin_C_F0468_v1.md#statement) | Benchmark for one affine form. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Entry independence and normalization. |
| dependency | [word-chain realization](Yin_C_F0394_v1.md#planar) | Linear realization with determinant-one denominator. |
| dependency | [projection](Yin_C_F0521_v1.md#polynomial) | Visible projection. |
| dependency | [scalar invariance](Yin_C_F0520_v1.md#invisible) | All-site invariance and scalar directions. |
| dependency | [independent translation](Yin_C_F0521_v1.md#remove) | Translation preserving independence. |
| dependency | [weak theorem in probability](Yin_C_F0418_v6.md#statement) | All matrix polynomials in probability. |
| dependency | [almost-sure assembly](Yin_C_F0571_v1.md#assembly) | Separated weak limits through all sizes. |
| dependency | [the separation test](Yin_C_F0561_v1.md#statement) | Test on the large Gaussian corner. |
| dependency | [selfadjoint polynomial convergence](Yin_C_F0397_v1.md#weak) | Selfadjoint polynomial limits. |
| dependency | [zero-diagonal estimate](Yin_C_F0393_v1.md#paths) | Singular tails of the zero-diagonal matrices. |
| dependency | [rank truncation bound](Yin_C_F0393_v1.md#proof) | Degree and rank control. |
| dependency | [integrated exterior power bound](Yin_C_F0427_v1.md#tails) | Eigenvalue logarithms, with derivation here. |
| dependency | [the independent truncation argument](Yin_C_F0468_v1.md#threshold) | Truncation for paths under independence. |
| dependency | [bounded centered kernel](Yin_C_F0393_v1.md#kernel) | Scalar obstruction and local norms. |
| dependency | [one-site degree formula](Yin_C_F0520_v1.md#statement) | Finite witness in an active diagonal direction. |

### Decision logs-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T09:02 |
| status | proved |
| reason | Power traces detect a fixed visible spike with the required probability even at the boundary, and two reflections give a distinct obstruction for concave tests. Independent review confirms the guarantees, conditional pathwise implications and the necessary scale of a remaining counterexample. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Test exponents](#statement) | All stated ranges and failures, including the conditional pathwise assertions and the potential consequences. This includes the necessary features of a counterexample at the second logarithmic moment below. |
| support | [Second-moment obstruction](#remaining) | Necessary features of a pathwise failure below one half. |
| argument | [Weak limits and invariance](#weak) | Full proof including the projected assumptions and the normal case. |
| support | [Tails](#transfer) | Singular values, absolute eigenvalues and integrals. |
| support | [One very large eigenvalue](#spike) | One-site trace witness for each visible matrix polynomial. |
| support | [Many eigenvalues](#cycle) | Reflection construction and the endpoint of this construction. |
| support | [diagonal assumptions](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Diagonal hypotheses. |
| support | [unbounded tests](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Logarithmic test problem. |
| dependency | [the one-form theorem](Yin_C_F0468_v1.md#statement) | Benchmark for one affine form. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Entry independence and normalization. |
| dependency | [word-chain realization](Yin_C_F0394_v1.md#planar) | Linear realization with determinant-one denominator. |
| dependency | [projection](Yin_C_F0521_v1.md#polynomial) | Visible projection. |
| dependency | [scalar invariance](Yin_C_F0520_v1.md#invisible) | All-site invariance and scalar directions. |
| dependency | [independent translation](Yin_C_F0521_v1.md#remove) | Translation preserving independence. |
| dependency | [weak theorem in probability](Yin_C_F0418_v6.md#statement) | All matrix polynomials in probability. |
| dependency | [almost-sure assembly](Yin_C_F0571_v1.md#assembly) | Separated weak limits through all sizes. |
| dependency | [the separation test](Yin_C_F0561_v1.md#statement) | Test on the large Gaussian corner. |
| dependency | [selfadjoint polynomial convergence](Yin_C_F0397_v1.md#weak) | Selfadjoint polynomial limits. |
| dependency | [zero-diagonal estimate](Yin_C_F0393_v1.md#paths) | Singular tails of the zero-diagonal matrices. |
| dependency | [rank truncation bound](Yin_C_F0393_v1.md#proof) | Degree and rank control. |
| dependency | [integrated exterior power bound](Yin_C_F0427_v1.md#tails) | Eigenvalue logarithms, with derivation here. |
| dependency | [the independent truncation argument](Yin_C_F0468_v1.md#threshold) | Truncation for paths under independence. |
| dependency | [bounded centered kernel](Yin_C_F0393_v1.md#kernel) | Scalar obstruction and local norms. |
| dependency | [one-site degree formula](Yin_C_F0520_v1.md#statement) | Finite witness in an active diagonal direction. |
| review | [Independent review](../audits/reviews/Yin_R_F0578_v1.md#finding) | Independent review of the matrix polynomial log-power thresholds, one-site and cycle examples and second-moment obstruction. |
