---
author: Yin
---

# Universal disk moments and growth of continuous tests for nested inverses

<a id="statement"></a>
## A test on bounded sizes with no convergence assumption

For [Axis C](../tasks/Yin_T_F0012_v4.md#axis-c-modes) fix the square expression \(F\) of order \(m\) and use the [three input classes](Yin_C_F0620_v1.md#statement).
Thus intermediate inverses are rectangular Moore–Penrose inverses with no restriction on the finite or free kernels.
Take actual evaluation in every dimension and the affiliated convention at the free standard semicirculars.
Write \(\mu_n\) for the empirical eigenvalue probability with multiplicities and weights \(1/(mn)\), and \(\mu\) for the Brown probability with normalized free output trace.
Put
\[
 U_\nu(w)=\int\log|w-z|\,d\nu(z),\qquad D_a=\{w:|w|<a\}.
\]
Test one of the following classes at a time, keeping \(F\) fixed.

* Fixed centered laws with finite second moments as in the [fixed law theorem](Yin_C_F0619_v1.md#statement).
* [Independent triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) satisfying (L-off) and \(\sup_n\sum_i\mathbb E|W_{j,ii}|^2<\infty\) in each color in normalized units.
* Independent triangular arrays under (L-off), (D-trunc) with
  \[
               \frac1n\sum_i\mathbb E\,\operatorname{dist}
                   ((W_{j,ii})_{j=1}^g,\mathcal A)^2\to0             \tag{1}
  \]
  for a given semialgebraic set \(\mathcal A\subseteq\mathbb R^g\) containing zero.
  This includes the qualitative hypotheses alone by choosing \(\mathcal A=\mathbb R^g\).

For the first two classes put \(\mathcal A=\{0\}\) in the following radius test, using every rank stratum of this particular expression.
Require for each \(t>0\)
\[
 \sup_{A,Y}\rho(F(A+Y))<\infty,\qquad
 A_j,Y_j\text{ Hermitian},\quad
 [A_j,A_l]=0,\quad\operatorname{spec}_{\rm joint}A\subseteq\mathcal A,
 \quad \max_j\|Y_j\|<t .                                               \tag{2}
\]
The supremum covers all finite sizes.
One may restrict it to [bounded sizes determined by the expression](Yin_C_F0615_v1.md#statement).
Explicitly put \(d\) equal to the sum of input and output channel orders at the root plus the costs of its children, recursively adding both orders at every occurrence and counting the cost of the child of each inverse three times.
The size bound is \(d\) for the zero set \(\mathcal A=\{0\}\) and \(((2g+1)d)^2\) in general.
The question concerns a bound at each \(t\), which is allowed to grow with \(t\).

The following are equivalent.

1. Condition (2) holds.
2. On every input sequence in the class there is at least one choice of \(a>0,\ 1\le q<\infty,\ 0<r<\infty\) for which
   \[
                   \mathbb E\|U_{\mu_n}-U_\mu\|_{L^q(D_a)}^r\to0.     \tag{3}
   \]
3. On every such sequence (3) holds for all the indicated parameters.
4. The target has finite integral of \(\log^+|z|\) and, on every such sequence, \(\int\log^+|z|\,d\mu_n\) converges in absolute mean to \(\int\log^+|z|\,d\mu\).

In fact one can replace the function in item 4 throughout by **any one** fixed continuous unbounded nonnegative nondecreasing function of \(|z|\) of at most polynomial growth in \(1+\log^+|z|\).
One may also replace convergence in absolute mean in this version by convergence of the integrals against the mean probabilities, or convergence of errors in any one fixed positive finite moment.
Failure of (2) allows a *single* sequence defeating all the parameters in item 2 and, for a prescribed such function, all these versions of item 4.
This universal test and the uniform assertions below were obtained for Yin on 2026-12-27.

<a id="growth"></a>
## Growth and the role of the coupling

Under (2) let \(\gamma\) be the least exponent in the polynomial growth bound at infinity for the radius in (2).
The free support is compact.
For \(\gamma>0\) the following statements hold on every input sequence, with no restriction on the coupling over the sizes.

* For each continuous real \(f\) with \(|f(z)|=O(1+|z|^{2/\gamma})\), the integrals converge in probability, in absolute mean and against the mean probabilities.
* For every positive finite \(r\), the error tends to zero in \(r\)-th absolute moment if
  \[
                  |f(z)|=O(1+|z|^{2/(\gamma\max(1,r))}).             \tag{4}
  \]
* On the event of weak convergence the conclusions of (3) with the expectation removed hold almost surely, simultaneously for all disks and exponents.
  On that event we also have almost sure convergence on the class of continuous real tests with \(|f(z)|\le C_f(1+b(|z|))\), for each fixed continuous nonnegative nondecreasing envelope \(b\) satisfying
  \[
     b(t)=O(t^{1/\gamma})\quad\text{for fixed laws},\qquad
     \int_1^\infty b(t)^2\,t^{-1-2/\gamma}\,dt<\infty
                                      \quad\text{for arrays}.           \tag{5}
  \]
  Here and below a conclusion on the weak event allows removal of a null set.
  On one such event the assertions include all positive powers of the positive logarithm simultaneously.
  Conversely ordinary local \(L^q\) convergence on all disks at a single \(q\ge1\) forces weak convergence.

For \(\gamma=0\) all the test assertions hold without growth restrictions.
For fixed laws the weak event has full probability.
For arrays this last step still requires a pathwise hypothesis when one wants a guarantee for **every** coupling.
The bounds by exponent retain the [scope of sharpness of the envelope table](Yin_C_F0620_v1.md#sharpness), in particular the restrictions on the third class and the distinction between bounds by exponent and optimal growth for an individual expression.

<a id="uniform"></a>
## Uniformity over one-size laws

For either array class fix deterministic bounds tending to zero on the Lindeberg defects at thresholds \(1/k\) for each fixed positive integer \(k\) in each letter.
For example one may take separate sequences of bounds for the different \(k\)'s.
For the second class fix finite common bounds on the displayed diagonal second moment sums.
For the third fix deterministic bounds tending to zero on the diagonal truncations and on (1).
Allow any sets of one-size laws satisfying the indicated bounds at the current size.
For each fixed \(F\), (2) implies convergence to zero of the **supremum** of (3) over these laws, with \(a,q,r\) fixed.
The same is true of the absolute error moments in (4) and of the absolute mean errors for each indicated fixed test.
One may in addition take the supremum **inside** the expectation over any family of continuous real tests with the same bound in (4), a common constant, and equicontinuity on each compact set.
For \(\gamma=0\) require uniform boundedness on compact sets and the same equicontinuity.
Use zero for an empty supremum of nonnegative errors.
There is no uniform integrability assumption on an inverse norm in any of these statements.

<a id="argument"></a>
## Removing the weak hypothesis

In the second class the diagonal truncations tend to zero by the second moment bound.
The [full probability limit for nested inverses](Yin_C_F0799_v1.md#statement) therefore applies on both array classes.
It supplies weak convergence in probability at all sizes with the specified finite convention, also on samples with a singular node.
Fixed laws already have the almost sure conclusion.
Thus the [disk criterion with a weak premise](Yin_C_F0620_v1.md#statement) gives item 3 under (2).
Item 3 implies item 2.
The [failure constructions](Yin_C_F0620_v1.md#necessity) for that criterion rule out item 2 when (2) fails.
Indeed the first two classes allow fixed atomic laws giving infinite moments on every disk at all sufficiently large sizes.
The third class allows deterministic diagonals and one fixed upper law with diverging moments on every disk.
The same constructions for the chosen unbounded envelope force divergence of the expectations and of all positive moments of its nonnegative integrals.
If its free integral is infinite, the finiteness requirement in item 4 already fails.
Otherwise the divergence remains for absolute errors from that integral by restricting to values at least twice the integral and at least one.
This gives the claimed converses even for parameters depending on the input sequence in item 2.

Under (2) use [the continuous test estimates](Yin_C_F0620_v1.md#tests) and [their tail proof](Yin_C_F0620_v1.md#transfer).
The compact support, positive logarithm conclusions including item 4 and its variants, and the two moment bounds follow.
The tail events there have probability one without any pathwise spectral convergence hypothesis.
On their intersection with the event of weak convergence one cuts off the tails for each fixed envelope as in (5).
For logarithmic growth use countably many integer powers.
The centered kernel comparison there gives the asserted ordinary disk limits, first for integer radii and integer norm exponents and then by restriction and Hölder.
Conversely apply the distributional Laplacian and the probability normalization as in that transfer.
This proves the pathwise assertions, including the case of bounded support from \(\gamma=0\).

<a id="uniform-proof"></a>
## Uniform errors

First fix a sequence of laws.
For \(\gamma>0\) write \(h(z)=1+|z|^{2/(\gamma\max(1,r))}\).
Let \(0\le \chi_L\le1\) be a continuous compact cutoff, one on the disk of radius \(L\), zero outside the disk of radius \(2L\).
For \(L\) larger than the radius of the free support, the single test \((1-\chi_L)h\) has zero target integral and obeys (4).
Its empirical integral tends to zero in \(r\)-th absolute moment.
Multiplied by the common constant, this bounds every discarded part.
In the case \(\gamma=0\) one fixed cutoff leaves every integral unchanged by (2) and the uniform radius bound.

The family of cutoff tests admits finite nets in the uniform norm.
Indeed choose a finite spatial mesh on the closed disk of radius \(2L\) at a common modulus of continuity, round the bounded values on that mesh at a common precision and keep one test per occupied cell.
Outside that disk every cutoff test vanishes.
The integral difference for an approximated test differs from the difference for its representative by at most twice the net error.
A maximum over finitely many representatives tends to zero in the required moment by bounding its \(r\)-th power by the sum of those powers.
Let the net error go to zero, using \((x+y)^r\le\max(1,2^{r-1})(x^r+y^r)\) for nonnegative \(x,y\).
All suprema over tests are measurable since countably many representatives chosen for successively larger disks and finer meshes suffice for convergence on compact sets, and each individual finite measure and the target have compact support.

Finally, if the uniform conclusion over laws failed, select a subsequence and at each of its sizes a law giving at least a fixed positive error, including the possibility of infinite expectation.
Fill the remaining sizes with fair real signs in raw upper units and zero diagonals.
This gives a sequence satisfying the required limits, since it suffices to check (L-off) at the countably many indicated thresholds.
It contradicts the result for that sequence.
The argument applies also to the fixed disk errors.
It gives no rate without further information on the laws.

## Current assessment

[Selected decision](#decision-universal-moments-reviewed)

## Assessment history

### Decision universal-moments-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:08 |
| status | open |
| reason | The full probability theorem now applies in all three input classes. The quantifiers for individual disk tests, growth envelopes and uniformity over laws need independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Universal guarantee](#statement) | Equivalence of the radius test, disk moments with parameters allowed to depend on the input sequence and convergence for a single prescribed envelope. |
| support | [Growth](#growth) | Moment orders, conditional pathwise assertion and limits of sharpness. |
| support | [Uniformity](#uniform) | Suprema over laws with given bounds and equicontinuous classes of tests. |
| argument | [Weak premise](#argument) | Removing the probability hypothesis, checking necessity and separating the pathwise assertion. |
| argument | [Uniform errors](#uniform-proof) | Finite nets after one cutoff and selection of one-size laws. |
| support | [Axis C](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Ordinary disk norms and test growth for singular expressions. |
| dependency | [disk criterion with a weak premise](Yin_C_F0620_v1.md#statement) | Input classes, radius test and previously conditional equivalence. |
| dependency | [fixed law theorem](Yin_C_F0619_v1.md#statement) | Fixed laws, nested evaluation and almost sure limit. |
| support | [Independent triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independent array model with normalized entries. |
| dependency | [bounded sizes determined by the expression](Yin_C_F0615_v1.md#statement) | Explicit size bounds and growth exponent on all ranks. |
| dependency | [scope of sharpness of the envelope table](Yin_C_F0620_v1.md#sharpness) | Scope of optimality by exponent for the different classes. |
| dependency | [full probability limit for nested inverses](Yin_C_F0799_v1.md#statement) | Probability limit on every array without additional hypotheses on the expression. |
| dependency | [failure constructions](Yin_C_F0620_v1.md#necessity) | Witnesses for every disk and all powers of a prescribed unbounded envelope integral. |
| dependency | [the continuous test estimates](Yin_C_F0620_v1.md#tests) | Sufficient growth bounds and compact target support. |
| dependency | [their tail proof](Yin_C_F0620_v1.md#transfer) | Moment and pathwise tails, logarithmic kernel and distributional Laplacian. |

### Decision universal-moments-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:16 |
| status | proved |
| reason | The independent review confirms that the unconditional probability theorem supplies the missing premise, one input sequence can defeat every disk parameter, and the same cutoff gives the stated uniformity for tests with a common bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Universal guarantee](#statement) | Equivalence of the radius test, disk moments with parameters allowed to depend on the input sequence and convergence for a single prescribed envelope. |
| support | [Growth](#growth) | Moment orders, conditional pathwise assertion and limits of sharpness. |
| support | [Uniformity](#uniform) | Suprema over laws with given bounds and equicontinuous classes of tests. |
| argument | [Weak premise](#argument) | Removing the probability hypothesis, checking necessity and separating the pathwise assertion. |
| argument | [Uniform errors](#uniform-proof) | Finite nets after one cutoff and selection of one-size laws. |
| support | [Axis C](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Ordinary disk norms and test growth for singular expressions. |
| dependency | [disk criterion with a weak premise](Yin_C_F0620_v1.md#statement) | Input classes, radius test and previously conditional equivalence. |
| dependency | [fixed law theorem](Yin_C_F0619_v1.md#statement) | Fixed laws, nested evaluation and almost sure limit. |
| support | [Independent triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independent array model with normalized entries. |
| dependency | [bounded sizes determined by the expression](Yin_C_F0615_v1.md#statement) | Explicit size bounds and growth exponent on all ranks. |
| dependency | [scope of sharpness of the envelope table](Yin_C_F0620_v1.md#sharpness) | Scope of optimality by exponent for the different classes. |
| dependency | [full probability limit for nested inverses](Yin_C_F0799_v1.md#statement) | Probability limit on every array without additional hypotheses on the expression. |
| dependency | [failure constructions](Yin_C_F0620_v1.md#necessity) | Witnesses for every disk and all powers of a prescribed unbounded envelope integral. |
| dependency | [the continuous test estimates](Yin_C_F0620_v1.md#tests) | Sufficient growth bounds and compact target support. |
| dependency | [their tail proof](Yin_C_F0620_v1.md#transfer) | Moment and pathwise tails, logarithmic kernel and distributional Laplacian. |
| review | [Independent review](../audits/reviews/Yin_R_F0809_v1.md#finding) | Independent review of universal nested disk moments and uniform estimates for continuous tests. |
