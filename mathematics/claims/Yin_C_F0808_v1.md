---
author: Yin
---

# Coefficient tests for an individual array with arbitrary nested inverses

<a id="statement"></a>
## Positive logarithms and ordinary disks

For [Axis C](../tasks/Yin_T_F0012_v4.md#axis-c-modes) take a fixed square expression \(F\) of order \(m\) in constants and selfadjoint letters with arbitrary finite nesting of rectangular Moore–Penrose inverses, and [the qualitative array hypotheses and evaluations](Yin_C_F0799_v1.md#statement).
Thus strict upper entries are centered of second absolute moment \(1/n\) with (L-off), the diagonals satisfy (D-trunc) and the entries in the independent Hermitian lists are independent within each size apart from reflection.
Allow arbitrary coupling over the sizes.
Use normalized Brown probability \(\mu\) of \(F\) at the free standard semicirculars and empirical eigenvalue probabilities \(\mu_n\) at finite sizes with weights \(1/N\), \(N=mn\), counting multiplicities.
The construction tests one specified sequence of laws.
It requires no radius hypothesis on other input tuples and uses every size, including all rank drops.

For a positive integer \(k\) write
\[
  \det(I-z F(W)^k)=\sum_{j=0}^N c_{k,j} z^j,\qquad
  H_k(t)=\frac1{kN}\log\sum_{j=0}^N |c_{k,j}|t^{-kj}\quad(t>0).       \tag{1}
\]
The coefficients depend on the sample and size.
For fixed \(k\) they are ratios of [coefficients of affine minors](#minors), of bounded degree per input entry even as \(n\) grows.
The rank choice in this description is essential.
Let \(U_\lambda(w)=\int\log|w-z|\,d\lambda(z)\) and \(D_a=\{|w|<a\}\).

For each \(r>0\) the following are equivalent.

1. For one \(a>0,\ 1\le q<\infty\), \(\mathbb E\|U_{\mu_n}-U_\mu\|_{L^q(D_a)}^r\to0\).
2. The same holds for all such \(a,q\).
3. The integrals of \(\log^+|z|\) converge to the free integral in \(r\)-th absolute moment.
4. The coefficients in (1) at \(k=1\) satisfy
   \[
                   \lim_{R\to\infty}\limsup_n
                              \mathbb E H_1(R)^r=0 .                  \tag{2}
   \]

The same equivalence holds for convergence in probability, using in (2) the probabilities of exceeding each fixed positive tolerance.
In a given coupling with almost sure weak convergence, it holds for almost sure convergence with the requirement \(\lim_{R\to\infty}\limsup_n H_1(R)=0\) almost surely.
All almost sure disk assertions apply simultaneously to the indicated parameters.
One can replace the sum in (1) by the maximum in these positive logarithm tests.
For probability and pathwise conclusions one can even use [only the first coefficients](#short).
These tests and the following extension to unbounded envelopes were obtained for Yin on 2026-12-27.

<a id="envelopes"></a>
## A fixed power for each doubling envelope

Take any continuous nonnegative nondecreasing function \(b:[0,\infty)\to[0,\infty)\) satisfying
\[
                 b(2t)\le C b(t)\quad(t\ge t_0),\qquad C\ge1,\ t_0>0.
\]
Use any fixed integer \(k\) with \(2^k\ge2C\) and \(3C/k<(\log 2)/2\).
For \(R\ge2t_0\) let \(d b_R\) be the positive measure on \([R,\infty)\) with mass \(b(R)\) at \(R\) and increments of \(b\) on \((R,\infty)\).
Use the sample statistic
\[
             S_n(R)=\int_{[R,\infty)}
                             [H_k(t/2)-H_k(t)]\,d b_R(t).              \tag{3}
\]
The power \(k\) in the affine minors does not depend on the size or on the moment tested.
This covers every positive power of \(|z|\) and of \(\log^+|z|\), with its own doubling constants.

For each \(r>0\) the following are equivalent.

* The target integrates \(b(|z|)\) and the integrals of this function converge in \(r\)-th absolute moment.
* The same finiteness holds and there is convergence in that moment for every continuous real \(f\) with \(|f(z)|\le C_f(1+b(|z|))\).
* \(\lim_{R\to\infty}\limsup_n \mathbb E S_n(R)^r=0\).

For convergence of integrals against the **mean probabilities** with target finiteness, the corresponding test is the last condition with \(r=1\), also for the single nonnegative envelope.
The equivalences between the three bullets hold for convergence in probability with the probability test as in (2).
Given almost sure weak convergence in a coupling, they hold for almost sure convergence with the pathwise test as in (2), and with a single event for the whole test class.
For both coefficient tests, if weak convergence holds almost surely in every coupling, the guarantee of the corresponding almost sure conclusion in every coupling is equivalent to
\[
     \text{for each }\epsilon>0\text{ there exists }R<\infty
         \quad\text{with}\quad
                \sum_n\Pr\{Z_n(R)>\epsilon\}<\infty,                  \tag{4}
\]
using \(Z_n=H_1\) or \(Z_n=S_n\), respectively.
Take \(R\ge 2t_0\) in the latter case.
This use of (4) retains the separate hypothesis on weak convergence.

<a id="argument"></a>
<a id="minors"></a>
## Computing the statistics before solving for the eigenvalues

Apply [the finite graph equations](Yin_C_F0619_v1.md#argument) to the expression \(F^k\), a product with \(k\) copies.
They give \(A u=B v,\ y=C_*u\) with affine \(A,B\), constant \(C_*\), solvability for every \(v\) and the same output \(F(W)^k v\) for every solution.
Take lexicographically the first nonsingular minor \(A_{I,J}\) of size equal to \(\operatorname{rank}A\), allowing the empty one.
Use \(u\) supported on \(J\) and solve in rows \(I\).
The remaining rows follow since the columns on \(J\) span the range and the selected rows are injective on that range.
Thus (1) uses coefficients of the single determinant ratio
\[
             \frac{\det\begin{pmatrix}
                    I_N&z(C_*)_{:,J}\\ B_{I,:}&A_{I,J}
                    \end{pmatrix}}
                  {\det A_{I,J}} .                                    \tag{5}
\]
This follows by the Schur complement and holds at every tuple.
For a given rank and minor the numerator coefficients and denominator are polynomials in the real entry coordinates.
For one unordered pair in one letter only the rows of the fixed affine system at the two sites can change, at most twice its number of row channels.
By row expansion this bounds the degree in that pair, for the minor tests as well.
Hence the moment or probability tests can be integrated against the original one-size product laws.
The number of possible minors need not be small.

<a id="log"></a>
## The coefficient sums and the additive scalar

Put \(\lambda_i\) for the eigenvalues of \(F(W)\), \(x_i=|\lambda_i|\) and
\[
             L(t)=\frac1N\sum_i\log^+(x_i/t),\qquad
             P_k(t)=\frac1N\sum_i\min\{1,(x_i/t)^k\}.
\]
Adapting [the circle and coefficient comparison](Yin_C_F0455_v1.md#coefficients) gives
\[
                       L(t)\le H_k(t)\le L(t)+P_k(t)/k.               \tag{6}
\]
For the lower bound average the logarithm of the modulus of the determinant in (1) at \(z=t^{-k} e^{i\theta}\).
For each factor \(1-z\lambda_i^k\) its circular mean is \(k\log^+(x_i/t)\), by the logarithmic power series inside the circle and factoring out the larger term outside.
At equality one can pass to the limit from below by domination near the zero by a constant plus the absolute logarithm of angular distance.
The sum of absolute coefficients at that radius bounds the modulus pointwise.
For the upper bound expand the product before using the triangle inequality.
Each factor contributes at most \(k^{-1}\log(1+(x_i/t)^k)\), bounded by the desired two terms.
The log of a maximum and of a sum here differ after normalization by at most \(\log(N+1)/(kN)\).

By the nested probability theorem we have weak convergence in probability.
The free positive logarithm is integrable by [the free logarithmic bound](Yin_C_F0799_v1.md#argument).
Subtract the empirical and free scalars \(\int\log^+|z|\) from the respective potentials.
The [bounded continuous kernel](Yin_C_F0510_v1.md#centering) gives convergence of these differences in each disk norm in probability and in all positive finite norm moments, and pathwise wherever weak convergence holds.
For example one may pass to almost surely weakly convergent further subsequences and approximate the kernel by finitely many fixed functions in \(L^q(D_a)\) with continuous scalar weights.
Subtracting the two error terms leaves a constant on \(D_a\), of norm \((\pi a^2)^{1/q}\) times its modulus.
This proves the equivalences between the first three conditions, using subadditivity of the \(r\)-th power for \(0<r<1\).
Integer parameters suffice for the simultaneous local conclusions.

For fixed \(R\ge1\) the difference \(L(1)-L(R)\) is the integral of the bounded continuous function \(\min(\log^+|z|,\log R)\).
It converges in all the modes under consideration to the corresponding truncated target integral, which increases to the full one as \(R\to\infty\).
Thus the scalar convergence is equivalent to the corresponding double limit with \(L(R)\).
The error \(P_1(R)\) in (6) is also a bounded continuous test integral, with target tending to zero.
This proves the positive logarithm tests without assuming a compact target.

<a id="short"></a>
## Fixed positive fractions and their limit

For probability convergence and for almost sure convergence given the corresponding weak limit, one may replace the full coefficient condition by
\[
 Q_n(\eta)=\frac1N\log\max_{0\le j\le\eta N}|c_{1,j}|,\qquad
                      \lim_{\eta\downarrow0}\limsup_n Q_n(\eta)=0,    \tag{7}
\]
where the displayed limit is used almost surely for the pathwise version.
In the probability version take \(\lim_{\eta\downarrow0}\limsup_n\Pr\{Q_n(\eta)>\epsilon\}=0\) for every \(\epsilon>0\).
No assertion on moments from just these short lists is needed.

Indeed \(Q_n(\eta)\le H_1(R)+\eta\log R\) for \(R\ge1\).
Conversely put \(c=\int\log^+|z|\,d\mu\) and \(R_\eta=\exp((c+3)/\eta)\) for fixed \(0<\eta<1\).
With probability tending to one, or eventually on the weak event, \(L(1)-L(R_\eta)\le c+1\).
Since \(\sum_j|c_{1,j}|\le\exp(N(L(1)+\log 2))\), the portion with \(j>\eta N\) after weighting by \(R_\eta^{-j}\) totals at most
\[
                    \exp\big(N(L(R_\eta)-1)\big).
\]
The full weighted sum is at least \(\exp(N L(R_\eta))\).
Consequently \(L(R_\eta)\le Q_n(\eta)+o(1)\) on that event, using at most \(N+1\) coefficients.
This proves (7) by (6) and monotonicity of the logarithmic tails.
The bounds do not use absence of atoms in the target.

<a id="comparison"></a>
## Controlling a radial tail by fixed-degree coefficient sums

Write \(T(R)=N^{-1}\sum_{x_i\ge R} b(x_i)\), and let \(V(R)=b(R)P_k(R)\).
We prove for constants \(c_*,C_*>0\) depending only on \(C,k\) that
\[
             c_*T(R)-C_*V(R)
                    \ \le\ S_n(R)\
                    \le C_*\big(T(R/2)+V(R/2)\big).                   \tag{8}
\]
In particular the integral in (3) is finite for every sample.
For one \(x\ge0\), the integral of \(\min(1,(x/t)^k)\) against \(d b_R(t)\) is bounded by
\[
           3C\begin{cases}
                   b(x)&x\ge R,\\
                   b(R)(x/R)^k&x<R.
               \end{cases}                                           \tag{9}
\]
For \(x\ge R\) the part up to \(x\) has mass \(b(x)\), and on \((2^j x,2^{j+1}x]\) the integral is at most \(2^{-jk}C^{j+1}b(x)\).
Sum for \(j\ge0\) and use \(2^k\ge2C\).
For \(x<R\) use the atom and the same intervals starting at \(R\), multiplying by \((x/R)^k\).

The contribution of a single \(x\) to \(L(t/2)-L(t)\) lies between \((\log 2)\mathbf1_{\{x\ge t\}}\) and \((\log 2)\mathbf1_{\{2x\ge t\}}\), before normalization.
Thus its integral is between \((\log 2)b(x)\mathbf1_{\{x\ge R\}}\) and \((\log 2)b(2x)\mathbf1_{\{2x\ge R\}}\).
For the lower bound of (8) use (6) at the two arguments and subtract the integrated error at \(t\), bounded by (9) divided by \(k\).
The part proportional to \(T(R)\) is absorbed by the choice of \(k\).
For the upper bound add the error at \(t/2\), using (9) with \(2x\) and \(b(2x)\le C b(x)\) for \(x\ge R/2\).
The remaining part costs at most \(3C b(R)P_k(R/2)/k\), bounded by \(3C^2 V(R/2)/k\).
This proves (8).

<a id="limits"></a>
## Necessity and sufficiency of the tail limits

If the target integrates \(b\), for each fixed \(R\) the term \(V(R)\) converges as a bounded continuous test integral.
Its target goes to zero as \(R\to\infty\).
Indeed \(b(R)\min(1,(x/R)^k)\) is bounded by a constant times \(1+b(x)\) and tends pointwise to zero by dyadic doubling and \(2^k>C\).
For \(t_0\le x<R\), choose the first \(j\) with \(2^j x\ge R\) and use \(C^j 2^{-(j-1)k}b(x)\).
For \(x<t_0\) use the bound for \(t_0\).
Thus (8) gives equivalence of the corresponding double-limit tests with \(S_n\) and \(T\).

In the direction from the test with \(S_n\), target integrability follows automatically.
For some large fixed \(R\), \(V(R)\) is bounded deterministically and (8) bounds the full integral of \(b\) by \(b(R)+c_*^{-1}(S_n(R)+C_*V(R))\).
In the probability and moment cases the probability that \(S_n(R)>1\) can be kept below \(1/2\) for all sufficiently large sizes.
If the free integral were infinite, bounded continuous truncations increasing to \(b\) and weak convergence in probability would force the full empirical integrals to tend to infinity in probability.
For a pathwise test one may instead fix a path satisfying the two limits, choose \(R\) there with finite limsup and use the same bounded truncations.

For the comparison with the integrals themselves take continuous cutoffs \(\chi_R\), one up to \(R\), zero from \(2R\) on, with values in \([0,1]\).
The bounded test \(\chi_R b\) converges under the weak hypothesis.
The discarded term for \(b\) lies between \(T(2R)\) and \(T(R)\).
This proves the equivalence for the single envelope, by the triangle inequality and its positive power version.
It also proves sufficiency for every indicated continuous test by bounding the discarded terms by a constant times the tails of \(b\) and of the constant function.
The latter tails are negligible by weak convergence to a probability and the same cutoff argument.
This works for all the tests on the same path once weak convergence and the tail condition hold.
If the integrals of \(b\) against the mean probabilities converge to a finite target value, subtract the bounded cutoff integrals in expectation to obtain the tail condition in absolute mean by nonnegativity.
The converse and the assertion for the class follow.

Finally \(H_1(R)\) decreases in \(R\).
The difference \(H_k(t/2)-H_k(t)\) is nonnegative and decreasing in \(t\) by convexity of \(v\mapsto H_k(e^v)\).
The latter follows by Hölder on the sum in (1).
Moving \(R\) to the right in (3) moves the lower part of its integration measure to the new left endpoint and thus decreases \(S_n(R)\).
It therefore suffices to take integer thresholds \(R\) tending to infinity in these limits.
Sufficiency of (4) follows by Borel–Cantelli at countably many tolerances.
If (4) fails, under independent sizes the fixed tolerance is exceeded infinitely often for every such integer \(R\) almost surely.
This contradicts the required tail limit and proves necessity.

## Current assessment

[Selected decision](#decision-coefficient-tails-reviewed)

## Assessment history

### Decision coefficient-tails-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:30 |
| status | open |
| reason | The proof proposes coefficient conditions for a given array, including unbounded free targets, fixed powers for doubling envelopes and a short list for logarithmic tails. The rank choices and the two limits need independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Individual disk tests](#statement) | Equivalence of one disk, all disks, scalar logarithms and affine minor conditions at one size at a time. |
| support | [Growth classes](#envelopes) | Individual doubling envelopes, powers, the mean, every positive finite moment, probability and conditional pathwise comparisons. |
| argument | [Rank strata](#argument) | Coefficients computed before inversion, including bounded degree per entry. |
| argument | [Logarithm](#log) | Ordinary disk norms and the normalized sum of absolute coefficients. |
| argument | [Short lists](#short) | The initial coefficients suffice for probability and pathwise tails with a possibly unbounded target. |
| argument | [Integrated comparison](#comparison) | Two-sided bounds for the envelope tail with a vanishing bounded-test error. |
| argument | [Double limits](#limits) | Finiteness of the free integral, convergence tests and the universal coupling criterion under almost sure weak convergence. |
| support | [Axis C](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Convergence modes and unbounded test classes for nested inverses. |
| dependency | [the qualitative array hypotheses and evaluations](Yin_C_F0799_v1.md#statement) | Triangular model, all-size probability limit and normalization. |
| dependency | [the finite graph equations](Yin_C_F0619_v1.md#argument) | Solvable affine graph with a common output for every solution. |
| dependency | [the circle and coefficient comparison](Yin_C_F0455_v1.md#coefficients) | Positive logarithm and short list estimate for the linear case, adapted to the present powers and target. |
| dependency | [the free logarithmic bound](Yin_C_F0799_v1.md#argument) | Finite positive logarithm under the nested evaluation. |
| dependency | [bounded continuous kernel](Yin_C_F0510_v1.md#centering) | Bounded continuous logarithmic kernel and consequences of weak convergence. |

### Decision coefficient-tails-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:36 |
| status | proved |
| reason | The independent review verifies the determinant ratio at each realized rank and the two-sided comparison for doubling envelopes. The short lists are taken at fixed positive fractions before sending the fraction to zero. The universal coupling test requires the corresponding weak limit. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Individual disk tests](#statement) | Equivalence of one disk, all disks, scalar logarithms and affine minor conditions at one size at a time. |
| support | [Growth classes](#envelopes) | Individual doubling envelopes, powers, the mean, every positive finite moment, probability and conditional pathwise comparisons. |
| argument | [Rank strata](#argument) | Coefficients computed before inversion, including bounded degree per entry. |
| argument | [Logarithm](#log) | Ordinary disk norms and the normalized sum of absolute coefficients. |
| argument | [Short lists](#short) | The initial coefficients suffice for probability and pathwise tails with a possibly unbounded target. |
| argument | [Integrated comparison](#comparison) | Two-sided bounds for the envelope tail with a vanishing bounded-test error. |
| argument | [Double limits](#limits) | Finiteness of the free integral, convergence tests and the universal coupling criterion under almost sure weak convergence. |
| support | [Axis C](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Convergence modes and unbounded test classes for nested inverses. |
| dependency | [the qualitative array hypotheses and evaluations](Yin_C_F0799_v1.md#statement) | Triangular model, all-size probability limit and normalization. |
| dependency | [the finite graph equations](Yin_C_F0619_v1.md#argument) | Solvable affine graph with a common output for every solution. |
| dependency | [the circle and coefficient comparison](Yin_C_F0455_v1.md#coefficients) | Positive logarithm and short list estimate for the linear case, adapted to the present powers and target. |
| dependency | [the free logarithmic bound](Yin_C_F0799_v1.md#argument) | Finite positive logarithm under the nested evaluation. |
| dependency | [bounded continuous kernel](Yin_C_F0510_v1.md#centering) | Bounded continuous logarithmic kernel and consequences of weak convergence. |
| review | [Independent review](../audits/reviews/Yin_R_F0812_v1.md#finding) | Independent review of individual coefficient tests for disk errors and doubling envelopes. |
