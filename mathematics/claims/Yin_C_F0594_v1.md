---
author: Yin
---

# Which diagonal conditions are necessary for the planar polynomial limits

<a id="statement"></a>
## Coordinate tests on a given array

Use the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) of size \(n\), with a fixed number \(g\) of colors, centered strict upper entries with second absolute moment \(1/n\), and (L-off).
The normalized real diagonals \(y_{ji}=W_{j,ii}\) have arbitrary laws.
Retain independence of all diagonal and strict upper entries within each size, including across colors, and allow arbitrary coupling across sizes.
Use \(y_i=(y_{ji})_{j=1}^g\) and set
\[
 D_n=\frac1n\sum_{j,i}\mathbb E\min(1,|y_{ji}|^2),\qquad
 X_{ji}=\frac1n\log^+|y_{ji}|,\qquad
 S_n=\sum_{j,i} X_{ji}.
\]
We take \(\log^+0=0\).
For a fixed \(m\)-square matrix polynomial \(P\) in the selfadjoint letters write \(\nu_n\) for the empirical probability of \(P(W)\), with weight \(1/(mn)\) per eigenvalue counted with algebraic multiplicity, and \(\mu\) for the Brown probability of \(P(s)\) for free standard semicirculars in a finite tracial von Neumann algebra with faithful normal trace and with normalized matrix trace.
The word “every” below allows the event to depend on \(P\).

The following are equivalent for the given array.

1. \(D_n\to0\), that is, (D-trunc).
2. For every coordinate \(P=x_j\) the mean empirical probabilities tend weakly to the standard semicircle.
3. For every fixed \(P\) one has \(\nu_n\Rightarrow\mu\) almost surely, with one event for all bounded continuous real tests for that \(P\).

This is also equivalent to weak convergence in probability for every \(P\), or weak convergence of the means for every \(P\).
The almost-sure part holds under every coupling when the equivalent conditions hold.

Write \(U_\nu(z)=\int\log|z-y|\,d\nu(y)\).
Consider the following ordinary potential comparison in a specified mode,
\[
                 \|U_{\nu_n}-U_\mu\|_{L^q(D_a)}\longrightarrow0
                    \qquad(0<a<\infty,\ 1\le q<\infty),              \tag{1}
\]
where \(D_a\) is the disk centered at zero with radius \(a\).
Use one of almost-sure convergence, convergence in probability or convergence of errors to zero in absolute mean of fixed order \(r>0\).
For **each** mode, the following are equivalent for the given array.

* Equation (1) holds for every coordinate \(P=x_j\).
* \(D_n\to0\) and \(S_n\to0\) in the specified mode, where \(D_n\) is deterministic.
* Equation (1) holds for every fixed \(P\).

It suffices to test the coordinates on all integer disks with \(q=1\).
When (D-trunc) is known, any single disk of positive radius and one \(q\) suffice.
For the almost-sure conclusion all the disks and all finite exponents can use a common event for each fixed polynomial.
These tests concern the [diagonal and coupling questions](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) with no change in the given strict upper laws.

<a id="marginals"></a>
## The conditions using only single diagonal laws

For the additional test \(S_n\to0\) the following criteria apply.

* For convergence in probability require
\[
                         \sum_{j,i}\mathbb E\min(1,X_{ji})\to0 .       \tag{2}
\]
* For absolute mean of order \(r>0\) require (2) and
\[
                   \sum_{j,i}\mathbb E[X_{ji}^r\mathbf1_{\{X_{ji}>1\}}]
                                                     \longrightarrow0 . \tag{3}
\]
* For almost-sure convergence under every coupling require, for every \(\delta>0\),
\[
 \sum_n\left[
       \sum_{j,i}\mathbb P\{X_{ji}>\delta\}
      +\inf_{t\ge0}e^{-8\delta t}
               \prod_{j,i}\mathbb E e^{t\min(X_{ji},\delta)}
                 \right]<\infty .                                    \tag{4}
\]
  This is also exact for almost-sure convergence under independent sizes.

All three tests are necessary and sufficient.
In particular the first series inside (4) alone need not suffice even with (2) and (3) at every order.

For **one** fixed \(P\) the same ordinary potential tests have another interpretation.
Let \(\pi\) be the real orthogonal projection off the [invariant directions](Yin_C_F0520_v1.md#invisible) of its finite characteristic determinant, using the [word-chain realization](Yin_C_F0394_v1.md#planar).
Given the diagonal laws, suppose only that
\[
                  \frac1n\sum_i\mathbb E\min(1,\|\pi y_i\|^2)\to0 .    \tag{5}
\]
The weak and centered limits of the [planar theorem](Yin_C_F0592_v1.md#statement) then hold for this polynomial for every admissible choice of strict uppers.
For ordinary potentials the guarantee **over all** such choices is exactly \(S_n^\pi\to0\) in the specified mode, with
\[
            X_i^\pi=n^{-1}\log^+\|\pi y_i\|,\qquad S_n^\pi=\sum_i X_i^\pi .
\]
Use these independent site variables in place of the \(X_{ji}\) in (2)–(4).
For a prescribed coupling of the diagonals take the almost-sure test \(S_n^\pi\to0\) in that coupling and all admissible extensions.
This does not assert necessity at every single choice of upper laws for one \(P\).

<a id="argument"></a>
## Recovering truncation from the mean semicircle law

The [almost-sure weak limit](Yin_C_F0592_v1.md#statement) gives sufficiency of (D-trunc).
Either almost-sure or probability convergence of the probabilities implies convergence of the means by bounded continuous testing.
Fix a color \(W\) for which the mean empirical probability tends to the standard semicircle.
Use
\[
        G=(W-\mathrm i I)^{-1},\qquad m_n=n^{-1}\operatorname{Tr}G .
\]
The limit of \(\mathbb E m_n\) is \(\mathrm i a_0\), where \(a_0=(\sqrt5-1)/2=1/(1+a_0)\).
Indeed the real part vanishes by symmetry, and the imaginary part is the integral of \(1/(1+x^2)\) against the semicircle.
With \(x=2\sin v\) this is \(4/\pi\) times the integral of \(\cos^2 v/(1+4\sin^2 v)\) from zero to \(\pi/2\).
Use \(\cos^2 v/(1+4\sin^2 v)=-1/4+(5/4)/(1+4\sin^2 v)\) and then \(\tan v\) as variable.

In fact \(m_n\to\mathrm i a_0\) in mean square.
Group the independent upper triangle by rows including the diagonal.
Resampling one group changes \(W\) by rank at most two and hence its resolvent by rank at most two, by the resolvent identity.
Both inverses have norm at most one, so the normalized trace changes by at most \(4/n\).
In the martingale of successive conditional means each difference has modulus at most \(4/n\), by averaging the replacement inequality over the remaining independent groups.
Orthogonality gives a variance bound \(16/n\).
For the principal deletion of index \(i\) use \(G^{(i)}\) to denote the resolvent in dimension \(n-1\).
Replacing that row and column by zeros gives in the same way
\[
            \big|n^{-1}\operatorname{Tr}G^{(i)}-m_n\big|\le 5/n .
\]

Write \(v_i\) for the rest of column \(i\), independent of \(G^{(i)}\), and \(y_i\) temporarily for its scalar diagonal entry.
We claim
\[
          \frac1n\sum_i\mathbb E
               |v_i^*G^{(i)}v_i-n^{-1}\operatorname{Tr}G^{(i)}|
                    \longrightarrow0 .                               \tag{6}
\]
To see this condition on \(G^{(i)}=H\) and expand the quadratic form.
The sum off the diagonal has second moment at most \(2\|H\|_{\rm HS}^2/n^2\le2/n\), since centering leaves only equal and reversed pairs of distinct indices and all second absolute moments are \(1/n\).
In the diagonal part keep \(|(v_i)_l|^2\mathbf1_{\{|(v_i)_l|\le\eta\}}\), subtracting its own expectation.
Its weighted sum has second moment at most \(\eta^2\sum_l\mathbb E|(v_i)_l|^2\le\eta^2\) by independence and \(|H_{ll}|\le1\).
The remaining centered sum costs at most twice the sum of the discarded second moments in absolute mean.
The average of those costs tends to zero by (L-off), since each unordered pair occurs twice.
Cauchy–Schwarz and then \(\eta\downarrow0\) prove (6).

The Schur complement gives
\[
             G_{ii}=\big(y_i-\mathrm i-v_i^*G^{(i)}v_i\big)^{-1}.
\]
The two denominators here and after replacing the quadratic form by \(\mathrm i a_0\) have imaginary part at most \(-1\), since the imaginary part of the resolvent of a Hermitian matrix at \(\mathrm i\) is positive.
Thus (6) and the trace bounds permit this replacement in the averaged expectation with \(o(1)\) error.
With \(b_0=1+a_0\), taking imaginary parts gives
\[
 \frac1n\sum_i\mathbb E\frac{y_i^2}{b_0(b_0^2+y_i^2)}
       =\frac1{b_0}-\frac1n\sum_i\mathbb E\frac{b_0}{b_0^2+y_i^2}
                      \longrightarrow a_0-a_0=0 .
\]
This controls the average of \(\min(1,y_i^2)\) from above up to a constant.
Repeating for every color proves the weak equivalences.

<a id="ordinary"></a>
## Recovering the diagonal logarithms on the original samples

If (1) holds for the coordinates on all integer disks in any of the stated modes, distributional testing against the Laplacian of a smooth compactly supported function gives convergence of its empirical integrals in probability.
These integrals are bounded, so the means have the same limits.
The mean probabilities then converge weakly by compact approximation and the unit mass of the target, as in the [root argument](Yin_C_F0592_v1.md#assembly).
Thus (D-trunc) follows in every case.

Work under (D-trunc).
For one color write \(W=Y+W^\circ\), where \(Y\) is its diagonal matrix.
Put \(k=\#\{i:|Y_{ii}|>1\}\).
Then \(k/n\to0\) almost surely and in all positive moments.
Indeed its expectation tends to zero, and \(\mathbb E e^k\le\exp((e-1)\mathbb E k)\) by independence gives summable bounds at every fixed positive fraction of \(n\).
For a matrix \(A\) let \(J_k(A)\) sum the first \(k\) positive logarithms of singular values in decreasing order, with \(J_0=0\).
We have
\[
      \frac1n\sum_i\log^+|Y_{ii}|=\frac1n J_k(Y)
            \le\frac{k}{n}\log 2+\frac1n J_k(W)+\frac1n J_k(W^\circ).
                                                                         \tag{7}
\]
For example, the inequality follows by removing the singular values above \(2e^t\) in the sum using the dimensions needed for the two summands above \(e^t\).
More explicitly, after retaining the terms of each singular value decomposition with singular value strictly greater than \(e^t\), the difference of the remainders has norm at most \(2e^t\).
So the count above \(2e^t\) is at most the sum of the two counts above \(e^t\).
Cap the counts at \(k\), integrate over \(t\ge0\), and bound the initial interval of log length \(\log 2\) by \(k\log2\).

Since \(W\) is Hermitian, \(J_k(W)/n\) is at most
\[
             (k/n)\log 3+\int\log^+(|x|/3)\,d\nu_n(x).
\]
Here \(\nu_n\) is the empirical probability of this coordinate.
Weak convergence alone gives convergence of the integrals of the bounded continuous function \(\min(\log^+|x|,\log 3)\) almost surely and in all positive finite moments.
Its semicircular integral equals that of \(\log^+|x|\).
By the [scalar criterion](Yin_C_F0592_v1.md#modes), (1) in the chosen mode on even one disk therefore makes \(J_k(W)/n\to0\) in that mode.
For \(W^\circ\) the same bound applies, with all modes automatic by the zero diagonal case of that theorem.
Equation (7) now gives \(S_n\to0\) by summing the fixed number of colors.
This argument does not vary any of the original upper laws.

For the converse apply the [polynomial diagonal bound](Yin_C_F0573_v1.md#statement).
For clarity, \(\pi\) is an orthogonal projection, and
\[
         n^{-1}\sum_i\log^+\|\pi y_i\|
               \le S_n+\frac{\log g}{2n}
                   \#\{i:\max_j |y_{ji}|>1/\sqrt g\}.
\]
The last count divided by \(n\) tends to zero almost surely and in all positive moments by the preceding exponential estimate and (D-trunc).
Thus the vanishing criteria for the projected variables follow from the corresponding convergence of \(S_n\).
For the one-polynomial assertions under (5), the [translation of invisible directions](Yin_C_F0521_v1.md#remove) replaces the diagonals by independent translates or zeros satisfying (D-trunc), without changing any characteristic polynomial.
This gives the required weak limit in every coupling.
The [exact diagonal criteria](Yin_C_F0573_v1.md#criteria) now apply without a separate almost-sure weak premise.
They give sufficiency for every choice of strict uppers and necessity for a guarantee over all choices by the Gaussian example there.
This proves the ordinary equivalences and the one-polynomial assertions, subject only to the marginal tests below.

<a id="independence"></a>
## Complete convergence from the marginal laws

For (2) and (3) we include the [independent sum calculation](Yin_C_F0465_v1.md#modes) to specify the thresholds before the proof of (4).
Write \(X_l\) for any of the independent nonnegative summands in one size and \(S=\sum_l X_l\).
By independence,
\[
            \mathbb E e^{-S}=\prod_l(1-\mathbb E(1-e^{-X_l})).
\]
The product tends to one precisely when the sum of the subtracted quantities tends to zero, by the union bound inequality for the product and \(1-x\le e^{-x}\).
Since \(1-e^{-x}\) is comparable to \(\min(1,x)\) on \(x\ge0\), this proves (2).
It also implies \(\sum_l\mathbb P\{X_l>1\}\to0\).
On disjoint events with \(X_l>1\) and every other summand at most one, the \(r\)-th moment of \(S\) dominates the sum in (3) times \(1-o(1)\), by independence.
This proves necessity of (3).

Conversely, the sum truncated by keeping only summands at most one tends to zero in probability and has uniformly bounded exponential moment of order one by (2) and the chord bound \(e^x\le1+(e-1)x\) on \([0,1]\).
Thus all its positive moments tend to zero.
For \(r\le1\) use subadditivity on the remaining terms.
For \(r>1\), let \(N_l\) count the other summands greater than one.
The sum of the remaining terms to power \(r\) is at most \(\sum_l X_l^r\mathbf1_{\{X_l>1\}}(1+N_l)^{r-1}\), by convexity using the number present.
The \(N_l\) have uniformly bounded exponential moments of order one and each is independent of \(X_l\).
This gives sufficiency of (3).

The all-couplings and independent-size almost-sure criteria both reduce to \(\sum_n\mathbb P\{S_n>\delta\}<\infty\) for every \(\delta>0\), by the two Borel–Cantelli lemmas.
Under (4), a union bound for any \(X_l>\delta\) and the exponential Markov bound on \(\sum_l\min(X_l,\delta)\) give that result at \(8\delta\).
Conversely fix \(\delta>0\) and put \(p=\mathbb P\{S>\delta\}\).
At sufficiently large sizes
\[
           \sum_l\mathbb P\{X_l>\delta\}
                 \le-\log(1-p)\le2p
\]
by independence and the inclusion of the event of any exceedance in \(\{S>\delta\}\).

In a fixed order of the indices, accumulate the capped summands \(\min(X_l,\delta)\) until their subtotal first exceeds \(\delta\), then start afresh.
If \(H\) such blocks finish, the total capped sum is at most \(2\delta H+\delta\).
The probability of finishing at least \(k\) blocks is at most \(p^k\).
Indeed after any specified completed prefix the unexposed summands are independent of that prefix and their sum exceeds \(\delta\) with probability at most \(p\).
Sum over possible ending positions and iterate.
For \(p>0\) sufficiently small choose \(t=\log(1/p)/(4\delta)\).
Then
\[
 e^{-8\delta t}\prod_l\mathbb E e^{t\min(X_l,\delta)}
    \le e^{-7\delta t}\sum_{k\ge0}e^{2\delta tk}p^k
    =\frac{p^{7/4}}{1-\sqrt p}\le 2p .
\]
When \(p=0\) let \(t\to\infty\).
This proves (4) from summability of the probabilities and completes the equivalences.

<a id="example"></a>
## Three couplings with identical laws at each size

Here is an example where **many smaller diagonal contributions** decide (4).
Fix any matrix polynomial and color \(j\) for which \(\pi e_j\ne0\).
Take independent circular Gaussian strict uppers of variance \(1/n\).
Make every diagonal zero except for color \(j\).
There use independent normalized diagonal entries with
\[
            |y_{ji}|=\exp(n/k_n)\ \text{with probability }1/n,
            \qquad |y_{ji}|=0\ \text{otherwise},
\]
using independent fair signs on the nonzero entries.
Here \(k_n\to\infty,\ k_n=o(n)\) are positive deterministic numbers.
All entries are centered at each size and (D-trunc) holds.
Let \(N_n\) count nonzero diagonal entries, so \(S_n=N_n/k_n\).
Every fixed moment of \(N_n\) stays bounded since \(\mathbb E e^{N_n}\le e^{e-1}\).
Thus all positive finite moments of \(S_n\) tend to zero, and for fixed \(\delta>0\) no individual \(X_{ji}\) exceeds \(\delta\) eventually.

For the [one-site function](Yin_C_F0520_v1.md#statement) of the word-chain numerator put \(d_j=\sum_\alpha\operatorname{rank} B_{\alpha j}\), over the field on its strict diagonal blocks.
Then \(d_j>0\) and \(F_{L_z}(t e_j)=d_j\log |t|+O(1)\) as \(|t|\to\infty\).
Indeed the separating sets detect a nonzero minor of largest order in each nonzero block, and at each fixed evaluation each positive singular value scales by \(|t|\).
For any coupling, \(N_n/n\to0\) almost surely by the exponential bound.
The [Gaussian equality for the offset](Yin_C_F0573_v1.md#statement) and (1) of the planar theorem therefore give
\[
           U_{\nu_n}-U_\mu=\frac{d_j}{m}\frac{N_n}{k_n}+o(1)
      \quad\text{almost surely in every finite local }L^q.             \tag{8}
\]
The error includes \(O(N_n/n)\).
In particular (8) applies to \(P=x_j\) with \(d_j=m=1\).

Write \(L(x)=\log x/\log\log x\) for large \(x\).
The following three couplings satisfy all the within-size assumptions.

1. With independent sizes, \(\limsup N_n/L(n)=1\) almost surely.
2. With independent uniforms \(U_i\) on \([0,1]\) shared across sizes, activate site \(i\le n\) when \(U_i\le1/n\).
   Then \(\limsup N_n/L(\log n)=1\) almost surely.
   This construction shares the marks across sizes while keeping a triangular array of size-dependent values.
3. Use a single uniform variable for the quantiles of the binomial counts \(N_n\).
   Use a fresh uniform permutation independent of that variable at each size and take the initial segment of the specified cardinality.
   Then \(\sup_n N_n<\infty\) almost surely.

In all cases take signs independent of the activation variables, and strict uppers independent of all diagonal data.
For the third coupling the uniform permutation gives the required product Bernoulli law, since every subset of size \(l\) has probability \((1/n)^l(1-1/n)^{n-l}\).
The exponential bound on \(N_n\) bounds all quantiles at every fixed probability strictly below one, uniformly in \(n\), proving the last assertion.

For the first two assertions, a binomial variable \(Z\) with parameters \(M,p\), with \(p\le1/2\) and \(Mp\) between two fixed positive constants, satisfies
\[
                 \log\mathbb P\{Z\ge l\}=-l\log l+O(l)
                      \qquad(1\le l\le M/2).
\]
For the upper bound count all \(l\)-subsets of successes and use \(\binom Ml\le(eM/l)^l\), which follows by comparing the \(l\)-th term of \((1+l/M)^M\) to \(e^l\).
For the lower bound use exactly \(l\) successes, \(\binom Ml\ge (M/(2l))^l\) and \((1-p)^M\ge e^{-2Mp}\).
Thus the probability at threshold \(\lceil cL(n)\rceil\) in the first case is \(n^{-c+o(1)}\).
For rational \(c>1\) use summation, and for rational \(0<c<1\) use independence and divergence.

For \(2^l\le n<2^{l+1}\) in the second coupling, the count is bounded above by the number of \(i\le2^{l+1}\) with \(U_i\le2^{-l}\).
At \(n=2^l\) it dominates the count over \(2^{l-1}<i\le2^l\) with this same bound on \(U_i\).
The upper counts have mean two and the lower counts have mean \(1/2\), with the latter independent across \(l\).
The same summation and divergence argument now uses \(\lceil cL(l)\rceil\).
Uniformly on each such interval \(L(\log n)/L(l)\to1\), giving the second assertion.

Thus \(k_n=L(n)\) gives failure of almost-sure ordinary convergence with independent sizes but success in both other couplings.
At \(k_n=L(\log n)\) it fails also for the shared marks, and succeeds for the quantile coupling.
In both examples the potential errors still tend to zero in all positive finite moments, and weak convergence holds almost surely in every coupling.

## Current assessment

[Selected decision](#decision-diagonal-reviewed)

## Assessment history

### Decision diagonal-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T11:36 |
| status | open |
| reason | The coordinate tests compare diagonal truncation and positive log sums on an unchanged array. The marginal summability test distinguishes couplings with identical one-size laws. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Coordinate criteria](#statement) | Equivalences for the given array, mean and almost-sure weak limits, all fixed polynomials and the three modes of ordinary potential convergence. |
| support | [Marginals](#marginals) | Probability, positive moments, complete convergence and separate one-polynomial guarantees. |
| argument | [Resolvent](#argument) | Whole proof beginning with the diagonal truncation forced by the mean semicircle law. |
| support | [Logarithms](#ordinary) | Given-array necessity, upper bounds and the projected case. |
| support | [Independent sums](#independence) | Single-site criteria and capped exponential test. |
| support | [Couplings](#example) | Three different almost-sure count asymptotics at identical laws and the resulting offsets. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Scaling, independence and qualitative upper condition. |
| support | [diagonal and coupling questions](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Minimal diagonal hypotheses and coupling distinctions. |
| dependency | [invariant directions](Yin_C_F0520_v1.md#invisible) | Projection off the determinant-invariant directions. |
| dependency | [word-chain realization](Yin_C_F0394_v1.md#planar) | Everywhere exact realization for polynomials. |
| dependency | [almost-sure weak limit](Yin_C_F0592_v1.md#statement) | All-size almost-sure weak limit and centered comparisons. |
| dependency | [root argument](Yin_C_F0592_v1.md#assembly) | Distributional inversion of the potential comparison. |
| dependency | [scalar criterion](Yin_C_F0592_v1.md#modes) | Local norm equivalence with the scalar moment, including zero diagonals. |
| dependency | [Gaussian equality for the offset](Yin_C_F0573_v1.md#statement) | Full diagonal upper bound and equality for the Gaussian choice. |
| dependency | [translation of invisible directions](Yin_C_F0521_v1.md#remove) | Removal of the invisible directions by independent translation. |
| dependency | [exact diagonal criteria](Yin_C_F0573_v1.md#criteria) | All modes with fixed diagonal laws over upper choices, including substitution of the projected log norm. |
| dependency | [independent sum calculation](Yin_C_F0465_v1.md#modes) | Comparison of criteria for nonnegative independent sums in probability and positive absolute mean. |
| dependency | [one-site function](Yin_C_F0520_v1.md#statement) | One-site logarithm and the ranks detected by separating sets. |

### Decision diagonal-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T11:49 |
| status | proved |
| reason | The single-coordinate resolvent and singular value estimates give necessity for the original arrays. Independent review confirms the projected guarantee, marginal criterion and the three coupling thresholds at their stated scopes. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Coordinate criteria](#statement) | Equivalences for the given array, mean and almost-sure weak limits, all fixed polynomials and the three modes of ordinary potential convergence. |
| support | [Marginals](#marginals) | Probability, positive moments, complete convergence and separate one-polynomial guarantees. |
| argument | [Resolvent](#argument) | Whole proof beginning with the diagonal truncation forced by the mean semicircle law. |
| support | [Logarithms](#ordinary) | Given-array necessity, upper bounds and the projected case. |
| support | [Independent sums](#independence) | Single-site criteria and capped exponential test. |
| support | [Couplings](#example) | Three different almost-sure count asymptotics at identical laws and the resulting offsets. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Scaling, independence and qualitative upper condition. |
| support | [diagonal and coupling questions](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Minimal diagonal hypotheses and coupling distinctions. |
| dependency | [invariant directions](Yin_C_F0520_v1.md#invisible) | Projection off the determinant-invariant directions. |
| dependency | [word-chain realization](Yin_C_F0394_v1.md#planar) | Everywhere exact realization for polynomials. |
| dependency | [almost-sure weak limit](Yin_C_F0592_v1.md#statement) | All-size almost-sure weak limit and centered comparisons. |
| dependency | [root argument](Yin_C_F0592_v1.md#assembly) | Distributional inversion of the potential comparison. |
| dependency | [scalar criterion](Yin_C_F0592_v1.md#modes) | Local norm equivalence with the scalar moment, including zero diagonals. |
| dependency | [Gaussian equality for the offset](Yin_C_F0573_v1.md#statement) | Full diagonal upper bound and equality for the Gaussian choice. |
| dependency | [translation of invisible directions](Yin_C_F0521_v1.md#remove) | Removal of the invisible directions by independent translation. |
| dependency | [exact diagonal criteria](Yin_C_F0573_v1.md#criteria) | All modes with fixed diagonal laws over upper choices, including substitution of the projected log norm. |
| dependency | [independent sum calculation](Yin_C_F0465_v1.md#modes) | Comparison of criteria for nonnegative independent sums in probability and positive absolute mean. |
| dependency | [one-site function](Yin_C_F0520_v1.md#statement) | One-site logarithm and the ranks detected by separating sets. |
| review | [Independent review](../audits/reviews/Yin_R_F0598_v1.md#finding) | Diagonal truncation and positive logarithms, marginal tests and distinct almost-sure regimes for equal one-size laws. |
