---
author: Yin
---

# Sharp growth envelopes for logarithmic tests of matrix polynomials

<a id="statement"></a>
## A criterion for one event under arbitrary couplings

Use the [matrix polynomial model and diagonal projection](Yin_C_F0575_v1.md#statement) for the [unbounded test question](../tasks/Yin_T_F0012_v4.md#axis-c-modes).
Thus \(P\) has order \(m\), \(\nu_n\) is the empirical eigenvalue probability of \(P(W)\), \(\mu\) is the free Brown probability and \(\pi\) projects off directions invisible to every finite characteristic determinant.
Use [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off), with any coupling of sizes.
For normalized diagonal vectors \(y_i\) assume
\[
           \frac1n\sum_i\mathbb E\min(1,\|\pi y_i\|^2)\to0,\qquad
           \frac1n\sum_i\mathbb E Y_i^p\to0,\qquad
          Y_i=\log^+\|\pi y_i\|,\qquad p>0 .                           \tag{1}
\]
As usual \(\log^+0=0\).
Take any continuous nondecreasing function \(b:[0,\infty)\to[0,\infty)\).
Consider the class of continuous real functions satisfying
\[
                        |f(z)|\le C_f(1+b(\log^+|z|)).
\]
Write \(I_n(f)=\int f\,d(\nu_n-\mu)\).
For \(\pi\ne0\) the following are exact guarantees over laws for **each** fixed \(P\).

* For \(p>2\), assuming almost-sure weak convergence in the coupling considered, \(I_n(f)\to0\) almost surely on one event for the whole class is guaranteed exactly when
\[
                         \int_1^\infty \frac{b(t)^2}{t^{p+1}}\,dt
                                                    <\infty .           \tag{2}
\]
  If \(P\) has the same finite eigenvalue probabilities as a matrix polynomial normal on every finite Hermitian tuple, the same equivalence holds for all \(p>0\), and the weak premise follows.
* For \(p\ge1\), convergence in probability for every such test is guaranteed exactly when
\[
                                   b(t)=O(t^p).                         \tag{3}
\]
  The same condition is exact for convergence against the mean measures.
  For \(\mathbb E|I_n(f)|^r\to0\) for every such test, with \(r>0\), the exact condition is \(b(t)^{\max(1,r)}=O(t^p)\).
  For the normal representative case all these equivalences again hold for every \(p>0\).

The necessity assertions in these two bullets already hold for the single radial test \(b(\log^+|z|)\) using centered entries and circular Gaussian strict uppers.
In particular failure of (2) precludes the stated almost-sure guarantee for **any** \(p>0\).
The case \(\pi=0\) has constant finite laws equal to \(\mu\).
For \(p>2\), an envelope equal at large \(t\) to \(t^{p/2}(\log t)^{-\lambda}\) therefore has the almost-sure guarantee precisely at \(\lambda>1/2\).

More generally over **all** fixed matrix polynomials, with the same weak premise for the almost-sure statements, the following completes the envelope rules.

* For \(0<p\le2\) the almost-sure guarantee holds exactly for bounded \(b\).
* For \(0<p<1\) boundedness is also necessary and sufficient for each of the probability, mean-measure and positive error moment guarantees.

In the last two regimes use the [prescribed spectral block](Yin_C_F0577_v1.md#statement) and its [lower-moment variant](Yin_C_F0577_v1.md#lower) for \(P=x_1x_2\), taking the nonnegative radial test.
For bounded growth weak convergence suffices, using the [probability limit under projected truncation](Yin_C_F0575_v1.md#weak) for the assertions in probability and in mean.
Those arguments also cover \(\pi=0\).
The individual tests of two particular products are treated in the last section.

<a id="argument"></a>
## Independent diagonal entries at the integral threshold

For a nonnegative nondecreasing locally bounded \(B\) satisfying (2) in place of \(b\), one has
\[
                            \sum_{j\ge0}2^{-jp}B(2^{j+1})^2<\infty .    \tag{4}
\]
Indeed integrate on the consecutive dyadic intervals starting at \(2^{j+1}\).
The reverse implication follows by bounding the integrand on the preceding interval.
In particular \(B(t)=O(t^{p/2})\) for \(t\ge1\).
Adding constants to the argument or multiplying it by any fixed positive factor preserves finiteness of the integral at infinity.

Let \(Z_i=B(Y_i)\mathbf1_{\{Y_i\ge1\}}\) at size \(n\).
The \(Z_i\) are independent at that size.
We claim \(\sum_i Z_i/n\to0\) almost surely for arbitrary couplings.
Write \(B_j=B(2^{j+1})\).
The total probability of any \(Z_i>n\), summed over the sizes, is at most
\[
          C\sum_{j\ge0}2^{-jp}\sum_{n<B_j} n
                                      \le C'\sum_{j\ge0}2^{-jp}B_j^2 ,
\]
using \(\sum_i\mathbb E Y_i^p\le Cn\) for all sufficiently large sizes.
For \(Z'_i=\min(Z_i,n)\) the mean and second moment sums are \(o(n)\) since \(B(t)+B(t)^2\le C t^p\) on \(t\ge1\).
Independence and expansion of the fourth centered moment give
\[
 \mathbb E\left|\frac1n\sum_i(Z'_i-\mathbb E Z'_i)\right|^4
        \le \frac C{n^2}+\frac C{n^3}
                     \sum_{j\ge0}2^{-jp}\min(n,B_j)^4 .
\]
Here the sum of the fourth moments uses the same dyadic bound as for the probability.
Since \(\sum_{n\ge1}n^{-3}\min(n,B)^4\le C B^2\) by splitting at \(B\), these estimates are summable.
Markov and Borel–Cantelli prove the claim.

<a id="majorant"></a>
## Passing through the absolute eigenvalues

First consider \(p>2\) and assume (2).
Define a convex nondecreasing function \(G\) by
\[
      a(u)=\sup_{1\le s\le\max(1,u)}\frac{b(2s)}s,\qquad
                   G(t)=\int_0^t a(u)\,du .
\]
For \(t\ge2\), use \(s=t/2\) on \([t/2,t]\) to see \(G(t)\ge b(t)\).
Also \(G\) satisfies (2).
In fact for \(j\ge0\),
\[
  2^{-jp/2}G(2^j)
     \le \sum_{i=0}^j 2^{-(j-i)(p/2-1)}
                                         2^{-ip/2} b(2^{i+2}) .
\]
This follows from \(G(2^j)\le2^j a(2^j)\) by splitting the supremum dyadically.
The last sequence in \(i\) is square summable by (4).
The geometric weights have finite sum since \(p>2\).
The triangle inequality in the space of square summable sequences, applied to the shifted sequences, proves the assertion.

Use the [singular tail and rank estimates](Yin_C_F0575_v1.md#transfer).
For clarity, for every fixed \(C\ge1\) the averages of
\[
                  G(C(1+\log^+s_i(Z)))
\]
on \(\log^+s_i(Z)>K\) have pathwise vanishing tails for the zero-diagonal inputs \(Z\), by their bounded pathwise singular half-power averages and polynomial growth of \(G\).
For a projected diagonal matrix the same assertion follows from the preceding independent estimate for \(B(t)=G(C(1+t))\).
Replacing each site diagonal vector by its projection preserves finite characteristic polynomials.
For the sum of the two matrices use the singular count above \(t\) bounded by the two counts above \(t/2\).
In particular the descending singular values at indices \(2i-1,2i\), when present, are bounded by twice the larger of the two input singular values at index \(i\).
The fixed rank estimate for a polynomial groups a bounded number of output singular values below a constant times a fixed power of the largest of the corresponding input singular values and one.
Consequently the decreasing singular logarithms \(x_i=\log^+s_i^\downarrow(P(W))\), computed on the projected inputs, have vanishing tails of \(G(x_i)\) on \(x_i>K\).
All needed choices of \(C\) may be taken from the positive integers.

Let \(z_i\) be the decreasing positive logarithms of eigenvalue moduli.
Exterior powers give \(\sum_{i\le j}z_i\le\sum_{i\le j}x_i\) at every \(j\), hence
\(\sum_i(z_i-t)_+\le\sum_i(x_i-t)_+\) by maximizing after subtracting \(jt\).
The same inequality holds after replacing the hinge by \((G(\cdot)-G(K))_+\).
Indeed this convex nondecreasing function vanishes at zero and is approximated on every fixed finite interval by nonnegative sums of hinges, using linear interpolation with increasing slopes.
The interval can contain both finite lists.
If \(G\) is unbounded, take \(K'\ge K\) with \(G(K')\ge2G(K)\).
Then
\[
    \sum_{z_i>K'} b(z_i)
         \le 2\sum_i(G(z_i)-G(K))_+
         \le 2\sum_{x_i>K} G(x_i) \qquad(K\ge2).
\]
If \(G\) is bounded all the tests are bounded.
The tail estimate and weak convergence prove the common-event assertion by continuous cutoffs.
In the normal representative case apply the same singular argument directly with \(b\) instead of \(G\) to that representative, for every \(p>0\).
Its visible space is the same, and the singular values are exactly the absolute eigenvalues.

For the other modes the sufficient conditions follow immediately by domination by the corresponding powers \(p\) or \(p/\max(1,r)\) in the [logarithmic power theorem](Yin_C_F0575_v1.md#statement).

<a id="necessity"></a>
## Turning divergence into a sequence of probabilities

Use the [one-site power witness](Yin_C_F0575_v1.md#spike).
For every \(P\) with \(\pi\ne0\) it gives fixed centered input preparations on finitely many diagonal sites, with an additional signed spike of magnitude \(e^{T_n}\) and probability \(q_n\), and centered circular Gaussian strict uppers.
More precisely the ordinary finite diagonal prescriptions have the rare centering corrections there.
The assumptions (1) hold provided
\[
                        q_n T_n^p/n\to0 .
\]
The weak limit holds almost surely in any coupling.
For \(T_n/\log n\to\infty\), on a spike and the good event there, some eigenvalue has log modulus at least \(cT_n\) for a fixed \(c>0\).
The good events occur eventually almost surely and are independent of the spike choice at that size.
We can use just a subsequence and put zero diagonals elsewhere.

Suppose (2) fails.
Then \(b\) is unbounded, and for fixed \(A>0\) put \(s_n=\inf\{t\ge1:b(t)\ge An\}\).
The failure is equivalent to
\[
                                   \sum_n n s_n^{-p}=\infty .
\]
Indeed \(s_n^{-p}=p\int_{s_n}^{\infty}t^{-p-1}\,dt\), and summing under the integral gives \(\sum_{n\le b(t)/A}n\), comparable to \(b(t)^2\) for large \(t\).
Replacing \(s_n\) by \(\max(s_n,\log^2 n)\) preserves divergence, since either only finitely many terms change or the modified terms along infinitely many indices tend to infinity.
Take
\[
                      T_n=\max(s_n,\log^2 n)/c .
\]
There are numbers \(a_n\downarrow0\) with \(\sum_n a_n\min(1,n/T_n^p)=\infty\) and \(0<a_n\le1\).
For example take \(a_n=1/j\) on successive finite intervals where the unweighted sum is at least one.
Set \(q_n=a_n\min(1,n/T_n^p)\).
Use independent sizes, so spikes occur infinitely often almost surely.
At every large spike the radial integral is at least \(b(cT_n)/(mn)\ge A/m\).
Take \(A\) greater than \(m\) times the limiting integral plus \(m\).
This disproves convergence.

If (3) fails, pick \(t_j\to\infty\) with \(b(t_j)/t_j^p\to\infty\).
After passage to a subsequence use the strictly increasing sizes
\[
                 n_j=\left\lfloor t_j^p
                            \min\big(t_j,\sqrt{b(t_j)/t_j^p}\big)\right\rfloor .
\]
Then \(t_j/\log n_j\to\infty,\ t_j^p/n_j\to0\) and \(b(t_j)/n_j\to\infty\).
Use \(T_{n_j}=t_j/c,\ q_{n_j}=1\).
The radial integral diverges in probability on this subsequence, giving the failure also for the means and all positive error moments.
For a possibly nonintegrable radial function divergence of the nonnegative expectations is understood in the extended sense.
If finite expectations at every size are desired, one can truncate the Gaussian inputs as described below.

Finally suppose \(r>1\) and \(b(t)^r/t^p\) is unbounded at infinity.
Pick \(t_n\ge n\) with \(b(t_n)^r/t_n^p\ge n^{2r}\) and use \(T_n=t_n/c,\ q_n=\min(1,T_n^{-p})\).
The spike integral is at least \(b(t_n)/(mn)\) on the good event.
It follows that \(\mathbb E |I_n(f)|^r\) for this radial test is at least a fixed positive multiple of \(b(t_n)^r/(n^r t_n^p)\) for all large sizes, which diverges.

For the optional finite-expectation version, in each real Gaussian coordinate before normalization keep the standard normal variable on \([-n,n]\) and replace its complement by its sign times the conditional root mean square on that complement.
This is a bounded centered variable of variance one.
The changed arrays differ from the Gaussian construction only with summable probability, by a union bound, and retain (L-off) by the vanishing Gaussian second moment tails.
All spike probability estimates still hold by independence of the spike choices from the new upper variables and the good events there.
At every fixed size the outputs are bounded.
Thus unbounded test integrals in the examples can always be made integrable at every size.

<a id="individual"></a>
## Individual tests for a real product and a complex product

For \(P=x_1x_2\) put \(F(z)=(f(z)+f(\bar z))/2\).
For \(P=x_1(x_2+\mathrm i x_3)\) put \(F=f\).
Here \(f\) is any continuous real test.
Use (1) at \(p>0\) and define
\[
                        b_F(t)=\max_{|z|\le e^t}|F(z)| .
\]
This is continuous and nondecreasing by continuity on compact disks and radial approximation.
The following are exact guarantees for this **individual test** over the indicated laws, keeping the weak premise for almost-sure convergence.

| Mode | Condition |
| --- | --- |
| Almost surely, \(p>2\) | (2) for \(b_F\) |
| Almost surely, \(p\le2\) | \(F\) bounded |
| In probability, \(p\ge1\) | \(b_F(t)=O(t^p)\) |
| In positive absolute mean of order \(r\), \(p\ge1\) | \(b_F(t)^{\max(1,r)}=O(t^p)\) |
| In probability or in any given positive absolute mean, \(p<1\) | \(F\) bounded |
| For the mean measures, any \(p>0\) | The probability condition and \(|f(z)|=O(1+(\log^+|z|)^p)\) |

Testing the mean measures requires ordinary Lebesgue integrability at all sufficiently large sizes.
An absolute error moment refers instead to the random integral, allowing cancellation inside each finite spectrum.
We prove the extra assertions in the table here.

For finite spectra and for \(\mu\), the integrals of \(f\) equal those of \(F\) by [conjugation invariance](Yin_C_F0577_v1.md#argument) in the real product case and by definition in the other case.
The positive implications for the random integrals thus follow from the preceding envelope results and the two boundedness characterizations already cited.
If \(|f|\) has the displayed growth, it is integrable against the mean probabilities at all sufficiently large sizes.
Indeed for these two polynomials \(\pi=I\).
At any such fixed size \(\log^+\|P(W)\|\) is bounded by a size-dependent constant times one plus the sum of the positive entry logarithms, all with finite \(p\)-th moments.
The positive assertion for the mean measures now follows by absolute mean convergence of the random integral, using the probability condition with \(r=1\).

For necessity in the remaining random tests reuse the three choices of \(T_n,q_n\) in the preceding section with \(b=b_F,\ c=1\).
We give a construction that realizes the chosen value of \(F\), which need not be radial.
In each case \(T_n/\log n\to\infty\) along the sizes used, and one may use zero diagonals with Gaussian strict uppers at all other sizes.
Choose \(w_n\) attaining \(b_F(T_n)\) and use the [arrowhead identity](Yin_C_F0577_v1.md#interpolation) with one leaf, node one and center magnitude \(t=\exp(6T_n)\).
The two roots are \(w_n,\bar w_n\) or \(w_n,w_n\), respectively.
The target edge entries and center diagonal of the second factor are \(O(e^{-2T_n})\), hence at most \(n^{-10}\) eventually, since the two-root polynomial at one has modulus at most \((1+e^{T_n})^2\).
Use the [independent correction laws](Yin_C_F0577_v1.md#laws) with rare probability \(n^{-6}\) and all the same conventions on the complementary Gaussian block.
For the almost-sure and \(r>1\) spike tests one may use the fair signed spike with probability \(q_n\), counting its positive occurrences.
For the failure in probability use \(t\) with probability \(1-n^{-6}\), corrected to mean zero on the remaining atom as for the other diagonals.
This adds at most \(C_p(T_n+\log n)^p/n=o(1)\) to the diagonal average in that case.
For the fair signed choice the cost is at most \(C_p q_n T_n^p/n\), in addition to the costs of the bounded prescriptions and their rare corrections.
All these arrays have the weak limit almost surely by the [complement calculation](Yin_C_F0577_v1.md#weak).

On the positive spike and successful corrections the block contributes \(2F(w_n)/n\).
The Gaussian complement contributes a bounded amount on a good event independent of the spike, of probability tending to one and holding almost surely eventually.
Indeed its spectrum stays in a fixed disk by the same net estimate.
In the divergent integral case take \(A\) large enough to exceed this bound plus the absolute limiting integral and one.
In the two other cases the spike contribution diverges in modulus on the relevant sizes.
The same probability and moment estimates therefore give all claimed failures for the random tests.

<a id="mean"></a>
## Integrability and convergence for the mean probabilities

For \(p\ge1\) the displayed growth of \(|f|\) implies the probability condition already.
When \(0<p<1\), suppose first that \(|f|\) has this growth but \(F\) is unbounded.
Use the construction for \(p<1\) in the lower-moment variant, with the growing isolated block.
On the prescribed event the deterministic block contribution has modulus tending to infinity.
The expected contribution from the Gaussian complement there stays bounded.
Indeed the positive logarithms of the operator norms of its Gaussian inputs have uniformly bounded moments of every fixed order by the net estimate with any threshold above eight.
The event of any correction, including the spike correction, has probability \(O(n^{-4})\).
On it the block entries and their links to the complement have log moduli bounded above by \(C(nL+\log n)\), \(L=(\log n)^{1/4}\).
By the polynomial norm bound and independence of the Gaussian complement, the expected absolute test integral on that event is \(O_f(n^{-4}(1+(nL)^p))=o(1)\).
Thus the absolute values of the signed means diverge as well.

Finally, suppose that \(|f(z)|/(1+(\log^+|z|)^p)\) is unbounded.
Use two special sites at each sufficiently large size.
For each index \(j\ge1\) choose a complex number \(w_j\) with \(T_j=\log|w_j|\ge n+j\) and
\[
                             |f(w_j)|\ge 2^{30j} T_j^p .
\]
Dependence of this list on the size is allowed.
Use the one-leaf targets just constructed at \(w_j\), including the positive center \(t_j=e^{6T_j}\).
Choose \(T_j\) strictly increasing.
For the first center give the two signs of \(t_j\) probability \(2^{-j-2}T_j^{-p}\) each, with all leftover mass at zero.
For every other diagonal within the block independently give the two signs of its target at \(j\) mass \(2^{-j-2}\) each, putting leftover mass at zero.
The expected diagonal log cost in (1) is \(O(1/n)\), since these latter targets have modulus at most one.
On the one interior strict upper edge of each color use the same signed target masses.
Their total second moment is at most \(n^{-20}\).
Use the remaining probability for an equally signed pair of values giving total second moment \(1/n\).
Coincident atoms may be realized with separate labels.
For all links to the complement use the zero prescription with the original correction law, and take a Gaussian complement with zero diagonals.
This gives independent entries satisfying (L-off), (D-trunc) and (1).
All strict upper entries and all diagonal entries except the first center in the first input are centered.
That exceptional diagonal variable \(X\) is symmetric with **undefined expectation**.
In fact
\[
  \mathbb E X^+=\mathbb E X^-=
          \sum_{j\ge1}2^{-j-2}T_j^{-p}e^{6T_j}=\infty,
       \qquad
  \mathbb E(\log^+|X|)^p=6^p\sum_{j\ge1}2^{-j-1}<\infty .
\]
The divergence follows from \(T_j\ge n+j\).
The model requires only the displayed diagonal controls, and the conclusion for the mean measures takes the full class of those laws.
For example if all diagonals were required to have finite absolute first moments, the two independent inputs of the real product would have integrable operator norms at each size, by the finite sums of absolute entry values.
Then \(f(z)=\operatorname{Im} z\) would be integrable against each mean probability since the spectral radius is at most \(\|W_1\|\,\|W_2\|\).
Its signed integral would always vanish by conjugation symmetry, although \(|f|\) fails the growth condition.
The weak assertion follows again by the isolated block and bounded Gaussian complement.

At each such size the event of all ordinary links to the complement being zero has positive probability.
Independently require the matching prescribed values at index \(j\) with the prescribed signs in the block.
There are at most nine independent choices for the two-site diagonals and internal edges.
The joint probability is at least \(c_n 2^{-9j}T_j^{-p}\) for some \(c_n>0\) independent of \(j\).
These events are disjoint by the first center.
Each gives a root at \(w_j\).
Hence \(\mathbb E\int |f|\,d\nu_n=\infty\) at every such size.
This proves the remaining necessity in the table.

## Current assessment

[Selected decision](#decision-envelope-reviewed)

## Assessment history

### Decision envelope-revised

| Field | Value |
| --- | --- |
| date | 2026-12-26T09:19 |
| status | open |
| reason | This version specifies the exceptional diagonal law in the last construction and the precise one-way implication from the singular count estimate. The full classification and the corrected argument await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Sharp envelopes](#statement) | All stated guarantees, including the individual product tests and integrability of their mean measures below. |
| argument | [Summable deviations](#argument) | Whole proof for all modes and both individual products. |
| support | [Convex majorant](#majorant) | Passage to singular logarithms and the absolute eigenvalues. |
| support | [Single large eigenvalue](#necessity) | All radial necessity assertions for each visible matrix polynomial. |
| support | [Individual product tests](#individual) | Sharp criteria for each test in probability, almost surely and in absolute moments. |
| support | [Mean probabilities](#mean) | Integrability and convergence for both products. |
| dependency | [logarithmic power theorem](Yin_C_F0575_v1.md#statement) | Polynomial assumptions, visible projection, power guarantees and normal representatives. |
| support | [unbounded test question](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Growth question. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Joint array model and normalization. |
| dependency | [prescribed spectral block](Yin_C_F0577_v1.md#statement) | Boundedness criterion up to the second logarithmic moment. |
| dependency | [lower-moment variant](Yin_C_F0577_v1.md#lower) | Sublinear moment obstruction. |
| dependency | [probability limit under projected truncation](Yin_C_F0575_v1.md#weak) | General probability and normal representative weak limits. |
| dependency | [singular tail and rank estimates](Yin_C_F0575_v1.md#transfer) | Positive logarithm tails and rank comparison. |
| dependency | [one-site power witness](Yin_C_F0575_v1.md#spike) | Single-site polynomial witness with Gaussian strict uppers. |
| dependency | [conjugation invariance](Yin_C_F0577_v1.md#argument) | Real product symmetry. |
| dependency | [arrowhead identity](Yin_C_F0577_v1.md#interpolation) | One-leaf and general interpolating blocks. |
| dependency | [independent correction laws](Yin_C_F0577_v1.md#laws) | Independent variance corrections. |
| dependency | [complement calculation](Yin_C_F0577_v1.md#weak) | Spectral support and weak limits for the Gaussian complement. |

### Decision envelope-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T09:33 |
| status | proved |
| reason | The exceptional center in the countable mixture is symmetric with undefined expectation, which is permitted under the diagonal hypotheses. The singular count argument uses only the forward inequality. Independent re-review confirms closure of both issues and all growth and integrability equivalences in this version. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Sharp envelopes](#statement) | All stated guarantees, including the individual product tests and integrability of their mean measures below. |
| argument | [Summable deviations](#argument) | Whole proof for all modes and both individual products. |
| support | [Convex majorant](#majorant) | Passage to singular logarithms and the absolute eigenvalues. |
| support | [Single large eigenvalue](#necessity) | All radial necessity assertions for each visible matrix polynomial. |
| support | [Individual product tests](#individual) | Sharp criteria for each test in probability, almost surely and in absolute moments. |
| support | [Mean probabilities](#mean) | Integrability and convergence for both products. |
| dependency | [logarithmic power theorem](Yin_C_F0575_v1.md#statement) | Polynomial assumptions, visible projection, power guarantees and normal representatives. |
| support | [unbounded test question](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Growth question. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Joint array model and normalization. |
| dependency | [prescribed spectral block](Yin_C_F0577_v1.md#statement) | Boundedness criterion up to the second logarithmic moment. |
| dependency | [lower-moment variant](Yin_C_F0577_v1.md#lower) | Sublinear moment obstruction. |
| dependency | [probability limit under projected truncation](Yin_C_F0575_v1.md#weak) | General probability and normal representative weak limits. |
| dependency | [singular tail and rank estimates](Yin_C_F0575_v1.md#transfer) | Positive logarithm tails and rank comparison. |
| dependency | [one-site power witness](Yin_C_F0575_v1.md#spike) | Single-site polynomial witness with Gaussian strict uppers. |
| dependency | [conjugation invariance](Yin_C_F0577_v1.md#argument) | Real product symmetry. |
| dependency | [arrowhead identity](Yin_C_F0577_v1.md#interpolation) | One-leaf and general interpolating blocks. |
| dependency | [independent correction laws](Yin_C_F0577_v1.md#laws) | Independent variance corrections. |
| dependency | [complement calculation](Yin_C_F0577_v1.md#weak) | Spectral support and weak limits for the Gaussian complement. |
| review | [Independent re-review](../audits/reviews/Yin_R_F0581_v2.md#finding) | Independent re-review of logarithmic growth envelopes and the individual product tests, including the corrected countable mixture. |
