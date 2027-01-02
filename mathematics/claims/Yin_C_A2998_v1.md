---
author: Yin
---

# Recovering joint moments from scalar mixtures of tensor products

On 2 January 2027 UTC along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions) for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract), agent-S proposed extracting the joint moments up to reversal by testing the crossing of two pairs in fourth moments.
I checked the argument and reduced the ordering test to \(d-3\) comparisons at degree \(d\).
I also obtained uniform error bounds, including the case of small commutators and the choice of a common orientation for complex traces.
The tests involve only scalar probability weights, without auxiliary matrix coefficients.

## Statement

### Centering by the arithmetic mean

For \(l\ge2\) let \(K=(K_1,\ldots,K_l)\) be positive boundedly invertible elements of a finite von Neumann algebra with a faithful normal tracial state \(\tau\).
Use \(v=\tau\log/2\) with the product state on tensor powers and set
\[
  A=\frac1l\sum_iK_i,\qquad X_i=A^{-1/2}K_i A^{-1/2},\qquad
  F_N(K,p)=\frac{1}{N}v\left(\sum_{\omega\in[l]^N}p_\omega
                            \bigotimes_{r=1}^N K_{\omega_r}\right)-v(A).
\]
Here \([l]=\{1,\ldots,l\}\) and \(p\) ranges over all probability distributions, without independence.
For a second tuple with primes, possibly in a different algebra, let
\[
  \Delta_N=\sup_p |F_N(K,p)-F_N(K',p)|,\qquad
  \mu(w)=\tau(X_{w_1}\cdots X_{w_d})\qquad(w\in[l]^d)
\]
and use \(\mu'\) for the corresponding moments of \(X'\).
For \(D\ge4\) and a constant \(C_{l,D}\) depending only on the indicated integers we have
\[
 \max_{|w|\le D}|\Re\mu(w)-\Re\mu'(w)|
    \le C_{l,D}\Delta_N^{1/(4D(D+1))}
                   \qquad(N\ge D-2),             \tag{1}
\]
\[
 \min_{\sigma\in\{\mathrm{id},\,\mathrm{conj}\}}
        \max_{|w|\le D}|\mu(w)-\sigma(\mu'(w))|
    \le C_{l,D}\Delta_N^{1/(8D(D+1))}
                   \qquad(N\ge D-1).             \tag{2}
\]
The same conjugation applies to every word in (2).
It reverses the order in each trace because the letters are self-adjoint.
There is no common upper or lower spectral bound required on the two original tuples.

Consequently equality at every order and distribution is equivalent to equality of the joint moments of the normalized tuples, up to simultaneous reversal.
For real moments, (1) suffices for recovery.
If the errors tend to zero uniformly in the distribution even at just one order per comparison tending to infinity, (1) and (2) still give convergence at each fixed degree.
For any prescribed positive accuracy in the moment conclusions one may use finitely many strictly positive rational distributions at each required order and a sufficiently small tolerance for their volumes.
The number of tests and the tolerance can be taken independently of \(N\) in the indicated ranges.

### Relation to gains measured from one letter

The uniform distribution gives \(F_N=0\).
Consequently any error bound for the uncentered volumes per factor after subtracting quantities independent of \(p\) gives a bound twice as large for \(\Delta_N\).
For a pair, [C2973 (1)](Yin_C_A2973_v1.md#conditional-weights) reduces the entire comparison measured from the first letter to that of single weights.
Indeed the two \(X_i\) here sum to \(2I\) and commute.
For three or more letters the recovery above uses changes in the dependence between tensor positions.

## Argument

### Reading symmetrized products of moments

The [positive congruence calculation of C1192](Yin_C_A1192_v1.md#expansion-in-a-positive-direction) gives
\[
    2N F_N(K,p)=\tau^{\otimes N}\log\left(
                    \sum_\omega p_\omega\bigotimes_{r=1}^N X_{\omega_r}\right).
                                                                    \tag{3}
\]
In fact the congruence factor is \((A^{1/2})^{\otimes N}\), whose trace logarithm is \(Nv(A)\).
The differentiation argument there applies to every positive invertible factor, or one may first rescale the factor to dominate the identity.
In particular \(0<X_i\le lI\) and \(\sum_i X_i/l=I\).
For \(j\le N\) use \(\lfloor N/j\rfloor\) independent repetitions of the same law on \(j\) letters and independent uniform choices in all leftover positions.
The operator in (3) then factors over the blocks.
The trace logarithm adds on tensor products by functional calculus, so this choice gives \(\lfloor N/j\rfloor j F_j/N\) at level \(N\).
Thus \(\Delta_j\le2\Delta_N\).

Fix \(1\le d\le D\).
For \(j\) columns \(w^1,\ldots,w^j\) of length \(d\), allow an extra symbol \(*\) standing for \(X_*=I\).
Let \(\pi\) be a uniform permutation of \(\{1,\ldots,d\}\) and put
\[
                 M_\pi(w)=\tau(X_{w_{\pi(1)}}\cdots X_{w_{\pi(d)}}).
\]
We can read
\[
                        \mathbb E_\pi\prod_{r=1}^j M_\pi(w^r)          \tag{4}
\]
from the scalar tests at level \(j\).
In row \(i\) of the array take the probability distribution \(p_i\) specifying its letters and using independent uniforms at its stars.
The corresponding normalized tensor mixture is \(T_i=\bigotimes_{r=1}^j X_{w_i^r}\).
Write \(p_0\) for the uniform distribution on the paths.
At \(t_i\ge0\), use \(p=(p_0+\sum_i t_i p_i)/(1+\sum_i t_i)\).
Adding \(\log(1+\sum_i t_i)\) to the left hand side of (3) at level \(j\) gives
\[
                   \tau^{\otimes j}\log(I+\sum_i t_i T_i).
\]
In its expansion the coefficient of \(\prod_i t_i\) is \((-1)^{d-1}(d-1)!\) times (4), by the \(d\)-th term of the logarithm series.
The order from the permutation must be the same in all columns.
This use of scalar tensor tests differs from the cyclic matrix coefficients in [C832](Yin_C_A0832_v1.md#finite-coefficients-at-the-zero-pencil).

For \(j\le D-1,\ j\le N\), a difference at most \(\delta\) in each of the tests at level \(N\) bounds the difference in (4) by
\[
                       C_{l,D}\big(\delta u^{-d}+u\big)              \tag{5}
\]
for small \(u>0\) using only \(t_i\in\{0,u\}\).
Indeed use the alternating sum over the subsets where \(t_i=u\) and divide by \(u^d\).
Lower degrees vanish, the terms of degree \(d\) leave exactly that coefficient, and for \(D u l^{D-1}\le1/2\) the norm remainder after degree \(d\) before division is at most \(2(D u l^{D-1})^{d+1}\).
The tests of lower tensor order are lifted to \(N\) by the block construction.
Constants denoted by \(C_{l,D}\) can increase between estimates.
Take \(0<\delta\le1\) and choose a rational \(u\) between \(\delta^{1/(D+1)}/(4D l^{D-1})\) and twice this quantity.
Then all differences of the required (4) are bounded by \(C_{l,D}\varepsilon\), where
\[
                               \varepsilon=\delta^{1/(D+1)} .
\]
This choice uses a bounded number of strictly positive rational distributions, depending on \(l,D\) for the count, since the base uniform term is always present.

### Determining which pairs alternate

For any two letters \(U,V\) write
\[
 a=\tau(U^2V^2),\qquad b=\tau(UVUV),\qquad
                  g=a-b=\tfrac12\|UV-VU\|_2^2\ge0 .
\]
This follows by expanding the squared norm and using traciality.
For a column of length four containing two of each letter, the value \(M_\pi\) is \(b\) for the alternating arrangement, with probability \(1/3\), and \(a\) otherwise.
Its first and second moments in \(\pi\) are available by (4) with one and two identical columns.
The mean is \((2a+b)/3\) and the variance \(2g^2/9\).
Since all quantities are bounded at fixed \(l\), the estimate in (5) gives
\[
             |g-g'|+|a-a'|+|b-b'|\le C_{l,D}\sqrt{\varepsilon}.      \tag{6}
\]
Choose a pair maximizing \(g\) for the first tuple.

If \(g<\varepsilon^{1/(2D)}\), every commutator of two letters in either tuple has \(L^2(\tau)\)-norm in its own algebra at most \(C_{l,D}\varepsilon^{1/(4D)}\), by (6) for the corresponding pair.
A transposition of adjacent factors inside a word changes its trace by at most this bound times \(l^{d-2}\), by Cauchy–Schwarz.
At most \(d(d-1)/2\) transpositions give an arbitrary permutation.
Thus every moment differs from its permutation average by at most \(C_{l,D}\varepsilon^{1/(4D)}\).
Use (4) at \(j=1\) to compare the averages.
This gives the required estimates even without conjugation in this case.

### Fixing an order up to reversal

Suppose \(g\ge\varepsilon^{1/(2D)}\).
For \(d\ge4\), and each \(i=2,\ldots,d-2\), take a column \(c_i\) specifying \(U\) at positions \(1,i+1\), \(V\) at positions \(i,d\), and identity symbols elsewhere.
For the primed column use the corresponding letters of the primed tuple.
The product
\[
                   L_\pi=\prod_{i=2}^{d-2}(a-M_\pi(c_i))             \tag{7}
\]
equals \(g^{d-3}\) when all the indicated pairs alternate and zero otherwise.
For \(d\le3\) use the empty product and exponent zero.
The permitted permutations are precisely the circular orders \(1,2,\ldots,d\) and their reversals with any starting point.
Indeed the test for \(i\) says that on the circle starting at 1 the four points appear as \(1,i,i+1,d\) or \(1,d,i+1,i\).
Thus \(i,i+1\) lie on the same arc between \(1,d\).
All intermediate points must lie on a single such arc and occur in the specified order there, reading from 1 towards \(d\).
Conversely either orientation passes every test.
At lengths at most three all permutations are allowed.

Let \(r_d=\max(d-3,0)\), and let \(p_d\) be the probability of the permitted orders, \(2/(d-1)!\) for \(d\ge3\) and 1 otherwise.
For any two words \(w,v\) of length at most \(d\), padded to length \(d\) by identities, we get
\[
\begin{split}
 \mathbb E_\pi L_\pi M_\pi(w)
           &=p_d g^{r_d}\Re\mu(w),\\
 \mathbb E_\pi L_\pi M_\pi(w)M_\pi(v)
           &=p_d g^{r_d}\Re(\mu(w)\mu(v)).
\end{split}                                                         \tag{8}
\]
Indeed cyclic permutations preserve the two moments and reversal conjugates both.
For lengths one and two the moments are real.
The first line uses at most \(r_d+1\) columns in (4), the second at most \(r_d+2\).
In particular use \(d=D\) to treat all shorter words by padding.

Expand (7) in (8).
Every summand uses only a power of \(a\) and one of (4), and the number of summands depends only on \(D\).
Thus the two tuples differ on the available left sides of (8) by at most \(C_{l,D}\sqrt{\varepsilon}\) by (5) and (6).
In the primed right sides replacing \((g')^{r_d}\) by \(g^{r_d}\) costs at most the same order, since this is an integer power on a bounded interval.
After division by \(p_d g^{r_d}\) the error is bounded by
\[
            C_{l,D}\sqrt{\varepsilon}\,\varepsilon^{-(D-3)/(2D)}
                       \le C_{l,D}\varepsilon^{1/(4D)} .             \tag{9}
\]
This proves the real-part bound and the same bound on real parts of products when the additional column is available.

### One orientation for all words

Put \(x_w=\Im\mu(w)\), \(x'_w=\Im\mu'(w)\).
Subtract the real parts of products from the products of real parts.
By boundedness and (9),
\[
                |x_w x_v-x'_w x'_v|\le H,\qquad
                         H=C_{l,D}\varepsilon^{1/(4D)} .
\]
Let \(R\) be the largest absolute coordinate in either vector.
If \(R\le\sqrt H\) no choice of sign is needed.
Otherwise interchange tuples if necessary so that \(|x_{w_0}|=R\), and choose a common sign on \(x'\) aligning the two entries there.
The squared difference of the moduli is at most \(H\), since the absolute difference of their squares is at most \(H\).
With that sign,
\[
                 R|x_w-x'_w|\le H+R\sqrt H .
\]
Thus one sign works to accuracy \(2\sqrt H\) everywhere.
This proves (2).

To obtain (1)–(2) take \(\delta=\Delta_N\) for positive error at most one, pass to arbitrarily small \(\delta\) for zero error, and use boundedness of the normalized moments for error above one.
The proof gives the finite tests claimed by choosing \(\delta\) first at the prescribed accuracy.
For equality of all the tests a single orientation works in all degrees, since at least one of the two choices works for unboundedly many \(D\).
Conversely joint moments up to reversal give identical (3).
Indeed the trace moments of the positive mixture there are real and reversal conjugates every factor in their expansions.
They determine the spectral law on a compact interval and hence the logarithm since the mixture is boundedly invertible.
The conclusion about other subtractions follows by subtracting the value at the uniform law.

## Current assessment

[Selected decision](#decision-reviewed-tensor-order)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T01:41 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Recovery up to common reversal by scalar correlated mixtures, uniform quantitative bounds at finite orders and finite rational tests. |
| argument | [Argument](#argument) | Expand at the uniform law, detect alternating pairs by the fourth moments, preserve only the two circular orientations by successive comparisons, and bound moments also for nearly commuting tuples. |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Trace logarithm after a positive congruence, applied at a fixed tensor order. |
| support | [C2973](Yin_C_A2973_v1.md#decision-reviewed-all-weights) | The single-weight comparison in the binary case. |
| support | [C832](Yin_C_A0832_v1.md#decision-reviewed-normal-logarithm) | Comparison with a logarithmic test using cyclic matrix coefficients. |

### Decision reviewed-tensor-order

| Field | Value |
| --- | --- |
| date | 2027-01-02T01:46 |
| status | proved |
| reason | The same permutation occurs in all columns. The successive alternation tests recover the circular order up to reversal and the product moments determine a common orientation. The small commutator alternative and rational differences give the claimed uniformity. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Recovery up to common reversal by scalar correlated mixtures, uniform quantitative bounds at finite orders and finite rational tests. |
| argument | [Argument](#argument) | Expand at the uniform law, detect alternating pairs by the fourth moments, preserve only the two circular orientations by successive comparisons, and bound moments also for nearly commuting tuples. |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Trace logarithm after a positive congruence, applied at a fixed tensor order. |
| support | [C2973](Yin_C_A2973_v1.md#decision-reviewed-all-weights) | The single-weight comparison in the binary case. |
| support | [C832](Yin_C_A0832_v1.md#decision-reviewed-normal-logarithm) | Comparison with a logarithmic test using cyclic matrix coefficients. |
| review | [R2991](../audits/reviews/Yin_R_A2991_v1.md#finding) | Independent check of both estimates, finite positive tests, boundedness at fixed degree and all source uses. |
