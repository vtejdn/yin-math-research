---
author: Yin
---

# Fluctuations at a bounded scale with unrestricted off-diagonal tails

<a id="statement"></a>
## Independent pair records

For [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) take the [real sites and reflections](Yin_C_F0733_v1.md#statement) with the following replacement of its size and covariance bounds.
As there, \(\ell=\log n,\ v=\log\ell,\ 0<s\le\ell,\ s^2/(\ell v)\to\infty\), and \(\varepsilon=e^{-s/10}\).
For some \(a_n\ge0\) put \(\eta=e^{-a_n}\), where
\[
           (v+a_n)\ell/s^2\longrightarrow0 .
\]
The centered real raw vectors \(\xi\) of fixed length \(g\) have uniformly bounded second moments.
For each pair \(i<l\) use the following experiment, independent from pair to pair.
For a record \(\mathcal D\) write
\[
 \xi=b+Z,\qquad b=\mathbb E(\xi\mid\mathcal D),\qquad
       \mathbb E ZZ^{\mathsf T}\succeq c\eta^2 I,\qquad
                      \|Z\|\le C\sqrt n\,e^{-s/2} .                    \tag{1}
\]
The covariance lower bound uses the unconditional law.
There is no uniform size bound on \(b\).
Use deterministic \(\rho_n\) with
\[
 \sqrt{(v+a_n)/\ell}\le \rho_n,\qquad \rho_n \ell/s\longrightarrow0 .   \tag{2}
\]
For example take equality in the lower bound.
In particular \(\rho_n s/(v+a_n)\to\infty\).
All assertions allow arbitrary coupling across sizes.

Allow real diagonals \(x_{j,i}\) in the \(X_j\), independent of the strict upper vectors.
In this claim the entries of \(X_j\) on the strict upper triangle are \(\xi_{il,j}/\sqrt n\) and on the lower triangle use the sign \(\sigma_j\) as in the real site model.
Write \(\widehat X_j\) for the matrix obtained by replacing an off-diagonal vector by zero, with its reflection, if \(\|\xi\|>\sqrt n\ell^2\), and replacing each diagonal of modulus above \(\ell^{C_0}\) by zero.
Fix \(C_0\ge1\).
Then almost surely eventually the following hold.

* Both [rectangular estimates (4)](Yin_C_F0733_v1.md#nets) hold with \(\widehat X_j\), using \(\rho_n\) in place of \(\rho\), the same tolerances, hypotheses on real subspaces and orders, and any fixed increases in the bounds.
  The menus of prescribed spaces can also use the diagonals.
  At fixed sites take the joint data determining the menu together with the diagonals independent of the interior strict upper pairs.
* At fixed order the [kernel estimate (6)](Yin_C_F0733_v1.md#nullity) holds for the clipped matrices with the same change.
  For the original arrays its right side may be increased by \(O(n/\ell^2)+O(b_n)\), where \(b_n\) counts the sites with some diagonal modulus above \(\ell^{C_0}\).
* For [recovery on the full square](Yin_C_F0735_v1.md#statement), use the **original** arrays with Gaussian width at most \(C\rho_n n\).
  Assume \(b_n\le C\rho_n n\) and \(\max |x_{j,i}|\le\exp(\ell^{C_1})\) for fixed \(C_1\ge1\).
  Use the original independence of the Gaussian lists from all the arrays.
  Then (3) there holds with the size of the exceptional set replaced by \(C'\rho_n n\) and the two polynomial bounds replaced by \(n^{C'}\).
  Under its flag hypothesis (4) there holds with \(\exp(\ell^{C_2})\) in place of the displayed exponential for some fixed \(C_2\).
  The word list uses the original matrices, including their diagonals.

The first two assertions use no bound on \(b_n\).
The variable \(b\) in (1) is an offset on a pair, separate from the site count \(b_n\).
All conclusions concerning unmodified samples are estimates on the given arrays.

<a id="argument"></a>
<a id="clip"></a>
## Norms, rank cost and a conditional difference

Use \(\mathbb E\|\xi\|^2\le C'\).
The expected number of pairs where clipping occurs is \(O(n/\ell^4)\).
The count is \(O(n/\ell^2)\) almost surely eventually, since its exponential moment at one is bounded by the exponential of \(e-1\) times the expectation by independence across pairs.
Thus all clipped off-diagonal entries are incident to a set of \(O(n/\ell^2)\) sites.
On the truncated centered strict upper entries the second moment is at most \(C'/n\) and the modulus at most \(2\ell^2\).
Divide these centered entries by \(2\ell^2\) and use the [moment proof for the operator norm](Yin_C_F0733_v1.md#fourier).
The pattern estimate there uses only the bound one and the second moment upper bound.
The truncated means on the matrix scale have modulus \(O(1/(n\ell^2))\), since the lost raw first moment is at most \(C'/(\sqrt n\ell^2)\).
The matrix of these means has bounded norm by its Frobenius norm.
The retained diagonal entries have polynomial bounds in \(\ell\).
Consequently \(\max_j\|\widehat X_j\|\le\ell^{C_3}\) almost surely eventually for a fixed \(C_3\).
For the unmodified strict triangles and their reflections one may always use \(n^2\) almost surely eventually by the Frobenius second moment and summation.

Let \(\widehat\xi\) denote the clipped vector on the raw scale.
Take a conditionally independent copy of the full entry given \(\mathcal D\), denoted by primes.
For any real \(t\in\mathbb R^g\) with \(2C\|t\|\sqrt n e^{-s/2}\le1\) we have
\[
 \begin{split}
  1-|\mathbb E \exp({\rm i}t^{\mathsf T}\widehat\xi)|^2
  &\ge \mathbb E [1-\cos(t^{\mathsf T}(\widehat\xi-\widehat\xi'))]\\
  &\ge c'\eta^2\|t\|^2 .                                             \tag{3}
 \end{split}
\]
The first inequality is conditional Jensen followed by the identity for two copies.
For the second, on the event that neither copy was clipped, the argument is \(t^{\mathsf T}(Z-Z')\) and has modulus at most one.
The unrestricted expectation of its square is at least \(2c\eta^2\|t\|^2\) by (1) and the conditional centering.
The squared contribution removed is at most
\[
           4C^2\|t\|^2 n e^{-s}\,\frac{2C'}{n\ell^4}
                              =o(\eta^2\|t\|^2),
\]
since \(a_n=o(s)\).
The integrand is nonnegative without restriction, proving (3).

<a id="loss"></a>
## Dimensions and the loss in the exponent

Condition on the diagonals along with each prescribed menu at a fixed restriction.
For a fixed input the diagonal contributions in \(L_I(Y)\) are translations.
At the frequencies in [the fixed-input estimate (7)](Yin_C_F0733_v1.md#fourier), each coefficient vector \(t\) satisfies \(2C\|t\|\sqrt n e^{-s/2}\le C'\ell^{C_4}e^{-s/2}/\varepsilon=o(1)\).
Use (3) at each pair.
In the notation of that estimate the integrand thus has majorant \(\exp(-c'\eta^2\mathcal Q(T)/\varepsilon^2)\).
The subtraction of the diagonal terms still costs \(o(1)\) in the coefficient of \(\|T\|_{\rm F}^2\) in the Gaussian integral.
The codimension to remove the cross terms remains at most \(p^2\).
The estimate is therefore
\[
          \exp\{-mJ(\eta S)+O(mp+p^2s)\}
          \ \le\ \exp\{-mJ(S)+O(mp+p^2s)+mp a_n\}.                     \tag{4}
\]
Here \(J(\eta S)\ge J(S)-p a_n\) by the definition using positive logarithms, and all covering arguments still use the original precision \(\varepsilon\).

For [the input and noise comparison](Yin_C_F0733_v1.md#comparison) the coefficient \(\ell^2\) in its drift inequality (8) becomes \(\ell^{C_3}\).
Indeed it multiplies the noise image in norm and includes the retained diagonals.
This changes only constants in the \(O(pv)\) error and the least stretch powers.
Use the same [singular value nets](Yin_C_F0733_v1.md#nets) with the mesh exponent increased by a fixed constant for this norm bound.
In the first case \(p(v+a_n)=o(s)\), \(\rho_n p=o(1)\).
Thus in (4) and the union bound the errors \(O(np(v+a_n)+\rho_n nps+p^2s)\) are \(o(ns)\).
In the fixed order case (2) gives \(v+a_n=o(\rho_n s)\), so (4) still leaves a saving of order \(\rho_n n s\) in the logarithm.
The summable conclusions, including realification and the kernel estimate by the zero rows, follow as there.
On the unmodified sample the rank difference is at most twice the fixed real channel dimension times the number of sites incident to any change, giving the second assertion.

<a id="exterior"></a>
## Recovering the original full equation

Use [the two scalar tests outside a small set](Yin_C_F0735_v1.md#exterior) for the original arrays.
Allow sets of size at most \(C'\rho_n n\) for any fixed \(C'\).
The projected Gaussian estimate is unchanged since these sets have size \(o(n)\) and all columns in the projection are independent of the Gaussians.
For the scalar exterior sum, conditional copies given the record at a pair have difference \(Z-Z'\).
For any unit complex combination of that difference its squared modulus has expectation at least \(2c\eta^2\) by (1), and is bounded above by \(4 C^2 n e^{-s}\).
Its modulus is therefore at least \(\sqrt c\eta\) with probability at least \(c'\eta^2 e^s/n\) in the joint experiment.
Use the same exchange of the first qualifying whole vector, preserving its record.
At a coefficient norm above \(n^2\) the resulting separation of the two complex sums is at least \(n^{3/2}\sqrt c\eta\), tending to infinity because \(a_n=o(s)\) and \(s\le\ell\).
This gives the scalar failure bound for the relaxed tests with
\[
                        d_n'=\eta^2 e^s
\]
in place of \(d_n\).
In particular \(\sqrt{d_n'}\) dominates every power of \(\ell\).
For \(a\) column sites the logarithmic cost of the sets, patterns and bounded omissions remains \(O(a\log(en/a)+\ell)\).
It is absorbed by the saving of order \(\min(n,a\sqrt{d_n'})\), uniformly for the new size range.
There is never a diagonal in a tested pair.

For [the order statistic restriction](Yin_C_F0735_v1.md#regular) first exclude from the ordering the sites of all diagonal and off-diagonal clipping, the support and the observation exceptions.
This costs \(O(\rho_n n)\).
Keep \(k=\lceil n/\ell^2\rceil\).
Use \(A\) equal to all the excluded sites and the first \(2k\) sites in the new order.
On the remaining square all entries agree with the clipped ones.
When projecting off the columns from \(A\), the Gaussian and projected norm argument thus costs at most a fixed power of \(n\), as before.
Apply the new scalar exterior estimate to the **original** columns from \(A\).
There are at most \(p|A|/\sqrt{d_n'}=o(k)\) exceptional sites in the union for the channel coordinates since \(p=O(\ell/s)\).
This gives the comparison of the two order statistics with a factor \(n^{C_5}\) for fixed \(C_5\), still allowing selection from \(O(\ell)\) dyadic intervals.

On the resulting restriction with the segment of comparable norms use the clipped rectangular estimate, with the original omitted column ranges and the Gaussian lists in the prescribed translations.
For each fixed set these ranges use only pairs incident to the complement.
The selection of the set by clipping need not be imposed when proving the estimates for those fixed choices.
The channel dimension bound, [the gain on real subspaces](Yin_C_F0734_v1.md#statement) and the largest-row bound are unchanged.
Here the projection to the kernel of the observation costs \(O(\ell^{C_6}\sqrt n)\) before normalization, with a fixed \(C_6\), since all retained matrices have the clipped norm bound.
Thus the contradiction for a \(2k\)-th ordered norm above \(n^5\) still applies.
This proves the claimed input and Gaussian bounds.

For the additional conclusion use [the change of word lengths](Yin_C_F0735_v1.md#length) exactly as before.
In [the iteration of the exceptional sets](Yin_C_F0735_v1.md#shrink) an output row off the current set sees a diagonal acting on an already retained input, in addition to the strict triangles of norms at most \(n^2\).
Use the original bound \(\exp(\ell^{C_1})\) for these diagonal terms.
Thus each iteration costs at most \(\exp(C_7(\ell+\ell^{C_1}))\), and the exceptional count decreases by at least the factor two eventually because \(p/\sqrt{d_n'}\to0\).
The \(O(\ell)\) iterations, return to the terminal equations and the bounded number of steps restoring the empty word all cost at most \(\exp(\ell^{C_2})\) for a fixed \(C_2\).
Every supported contribution in this restoration uses the original site words.
This completes the full-square assertion.

## Current assessment

[Selected decision](#decision-conditional-tails-reviewed)

## Assessment history

### Decision conditional-tails-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T11:16 |
| status | open |
| reason | The proposed proof measures the covariance retained by differences at fixed records, clips only for the rectangular estimates and uses the original arrays throughout the exterior and source equations. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Independent conditional records](#statement) | Extension of the growing rectangular, fixed-order nullity and full-square estimates to unrestricted raw tails and the stated diagonal schedules. |
| argument | [Clipping and conditional differences](#argument) | Loss from the clipped pairs and the resulting characteristic function bound. |
| support | [Rate comparison](#loss) | Keeping the common precision while allowing a smaller variance on the bounded fluctuations. |
| support | [Exterior sums](#exterior) | Restoring the original equations including large entries and the exceptional diagonal sites. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular realization context. |
| dependency | [real sites and reflections](Yin_C_F0733_v1.md#statement) | Normalization, overlaps of reflected pairs and rectangular systems. |
| dependency | [singular value nets](Yin_C_F0733_v1.md#nets) | Both simultaneous estimates, the costs of the nets and the unshifted row conditions. |
| dependency | [kernel estimate (6)](Yin_C_F0733_v1.md#nullity) | Fixed-order consequence including realification. |
| dependency | [recovery on the full square](Yin_C_F0735_v1.md#statement) | Full equations and source and flag conditions. |
| dependency | [the fixed-input estimate (7)](Yin_C_F0733_v1.md#fourier) | Norm and frequency bounds for fixed input matrices. |
| dependency | [the input and noise comparison](Yin_C_F0733_v1.md#comparison) | Comparing the singular values of the input and of the noise images. |
| dependency | [the two scalar tests outside a small set](Yin_C_F0735_v1.md#exterior) | Uniform scalar exterior sums and projected Gaussian test. |
| dependency | [the order statistic restriction](Yin_C_F0735_v1.md#regular) | Selection and use of a segment of comparable row norms. |
| dependency | [the gain on real subspaces](Yin_C_F0734_v1.md#statement) | Required expansion on every real subspace of the observation kernel. |
| dependency | [the change of word lengths](Yin_C_F0735_v1.md#length) | Physical length before eliminating the last exceptions. |
| dependency | [the iteration of the exceptional sets](Yin_C_F0735_v1.md#shrink) | Full elimination and return to the original site words. |

### Decision conditional-tails-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T11:23 |
| status | proved |
| reason | The independent review verifies conditional differences after clipping, both entropy estimates, the rank loss on the original samples and the return to their full equations. The recovery assertion retains the diagonal schedules and its final step requires the stated flag hypothesis. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Independent conditional records](#statement) | Extension of the growing rectangular, fixed-order nullity and full-square estimates to unrestricted raw tails and the stated diagonal schedules. |
| argument | [Clipping and conditional differences](#argument) | Loss from the clipped pairs and the resulting characteristic function bound. |
| support | [Rate comparison](#loss) | Keeping the common precision while allowing a smaller variance on the bounded fluctuations. |
| support | [Exterior sums](#exterior) | Restoring the original equations including large entries and the exceptional diagonal sites. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular realization context. |
| dependency | [real sites and reflections](Yin_C_F0733_v1.md#statement) | Normalization, overlaps of reflected pairs and rectangular systems. |
| dependency | [singular value nets](Yin_C_F0733_v1.md#nets) | Both simultaneous estimates, the costs of the nets and the unshifted row conditions. |
| dependency | [kernel estimate (6)](Yin_C_F0733_v1.md#nullity) | Fixed-order consequence including realification. |
| dependency | [recovery on the full square](Yin_C_F0735_v1.md#statement) | Full equations and source and flag conditions. |
| dependency | [the fixed-input estimate (7)](Yin_C_F0733_v1.md#fourier) | Norm and frequency bounds for fixed input matrices. |
| dependency | [the input and noise comparison](Yin_C_F0733_v1.md#comparison) | Comparing the singular values of the input and of the noise images. |
| dependency | [the two scalar tests outside a small set](Yin_C_F0735_v1.md#exterior) | Uniform scalar exterior sums and projected Gaussian test. |
| dependency | [the order statistic restriction](Yin_C_F0735_v1.md#regular) | Selection and use of a segment of comparable row norms. |
| dependency | [the gain on real subspaces](Yin_C_F0734_v1.md#statement) | Required expansion on every real subspace of the observation kernel. |
| dependency | [the change of word lengths](Yin_C_F0735_v1.md#length) | Physical length before eliminating the last exceptions. |
| dependency | [the iteration of the exceptional sets](Yin_C_F0735_v1.md#shrink) | Full elimination and return to the original site words. |
| review | [Independent review](../audits/reviews/Yin_R_F0742_v1.md#finding) | Independent review of the rectangular, nullity and full recovery estimates under bounded conditional fluctuations. |
