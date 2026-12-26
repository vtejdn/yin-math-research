---
author: Yin
---

# A sharp diagonal upper bound for ordinary potentials of every matrix polynomial

<a id="statement"></a>
## The offset under unrestricted off-diagonal directions

Let \(P\) be any fixed \(m\)-square matrix polynomial in \(g\) selfadjoint letters.
Use the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off), with arbitrary coupling across sizes.
Write \(y_i=(W_{j,ii})_{j=1}^g\) for the normalized diagonal vectors.
Use the [word-chain realization](Yin_C_F0394_v1.md#planar) of \(P-zI_m\) with numerator \(L_z\) and unit triangular denominator, and let \(F=F_{L_z}\) be the [one-site function](Yin_C_F0520_v1.md#statement).
Thus each noisy block of a strict flag contributes the maximum, over a fixed finite set of separating levels on the sheets, of
\[
                       J\left(\sum_j y_j B_{\alpha j}\right),
             \qquad J(B)=\sum_d \log^+s_d(B)
\]
for its noise matrices \(B_{\alpha j}\).
Use \(\log^+0=0\) and let \(\pi\) be real orthogonal projection off the [invariant directions](Yin_C_F0520_v1.md#invisible) of this determinant.
Assume only the following diagonal negligibility, implied by (D-trunc),
\[
                     \frac1n\sum_i\mathbb E\min(1,\|\pi y_i\|^2)\to0 .  \tag{1}
\]
Put
\[
          u_i=\frac{F(y_i)}{mn},\qquad S_n=\sum_{i=1}^n u_i .
\]
Write \(\nu_n\) for the empirical eigenvalue probability counting multiplicities of \(P(W)\), and \(\mu\) for the Brown measure of \(P(s)\) for a free standard semicircular tuple \(s\).
For \(R>\max(1,\|P(s)\|)\) put
\[
             c_n=\int\log^+(|w|/R)\,d\nu_n(w),\qquad
                  U_\nu(z)=\int\log|z-w|\,d\nu(w).
\]
Then
\[
                   0\le c_n\le S_n+o(1)                               \tag{2}
\]
almost surely, and \(\mathbb E[(c_n-S_n)_+^p]\to0\) for every \(0<p<\infty\).
Neither conclusion requires almost-sure weak convergence.
On each fixed disk of positive finite radius, for all \(1\le q<\infty\),
\[
                        U_{\nu_n}-U_\mu-c_n\to0                         \tag{3}
\]
in probability in the disk \(L^q\) norm and in every positive finite absolute moment of that norm.
On the event of weak convergence to \(\mu\), (3) holds pathwise on every such disk and for every such exponent simultaneously.
In particular the latter statement applies almost surely in the cases of the [all-index comparison](Yin_C_F0571_v1.md#assembly).

For **any** given independent diagonal laws satisfying (1), the choice of independent centered circular Gaussian strict uppers of variance \(1/n\) gives
\[
            \nu_n\Rightarrow\mu,\qquad c_n-S_n\to0
                               \quad\text{almost surely}               \tag{4}
\]
in every coupling.
The upper bound need not be attained at other admissible upper laws, even when weak convergence holds there almost surely.

<a id="criteria"></a>
## Exact guarantees based only on the diagonal laws

Keep \(P\) and those diagonal laws fixed.
For the [ordinary potential problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) and [disk moments](../tasks/Yin_T_F0012_v4.md#axis-c-modes), consider the guarantees over **all** choices of strict uppers as above.
Use any one fixed disk of positive finite radius and index \(1\le q<\infty\), or require the conclusions on all of them.

* Convergence of \(U_{\nu_n}\) to \(U_\mu\) in probability in that norm is guaranteed exactly when
\[
                              \sum_i\mathbb E\min(u_i,1)\to0 .            \tag{5}
\]
* For convergence in absolute mean of order \(p>0\) of the norm error the exact conditions are (5) and
\[
                         \sum_i\mathbb E[u_i^p\mathbf1_{\{u_i>1\}}]\to0 . \tag{6}
\]
* The guarantee that almost-sure weak convergence implies almost-sure ordinary potential convergence in every coupling holds exactly when
\[
                    \sum_n\mathbb P\{S_n>\varepsilon\}<\infty
                                      \quad(\varepsilon>0).             \tag{7}
\]
  If a coupling of the diagonal arrays has been prescribed, use \(S_n\to0\) almost surely in that coupling instead, taking all extensions with the required within-size laws.

For each of these **vanishing criteria** one may replace \(u_i\) by \(n^{-1}\log^+\|\pi y_i\|\), with the sum changed accordingly.
The criteria do not assert necessity at an individual choice of strict uppers.
The third statement leaves the question of universal almost-sure weak convergence separate.
Even if weak convergence holds only on a subsequence on a given path satisfying \(S_n\to0\) and (2), it gives ordinary potential convergence on that subsequence.

<a id="argument"></a>
## Centering outside a disk

First apply the [translation of invisible coordinates](Yin_C_F0521_v1.md#remove) to impose (D-trunc).
That argument uses only (1), the within-size independence and invariance of all the finite determinants.
Explicitly, for \(\pi e_j\ne0\) compare a diagonal vector with the copy obtained by independently resampling coordinate \(j\).
The expected truncated squared difference of the two scalar coordinates is at most \(C\mathbb E\min(1,\|\pi y_i\|^2)\).
Fix the copy by averaging to obtain a deterministic \(c_{ij}\) with the same bound up to a factor two.
If \(\pi e_j=0\) set the coordinate and \(c_{ij}\) to zero.
Writing \(y_i^0\) for the resulting vector before translation, the bound summed over the colors controls the truncated squares of \(y_i^0-c_i\), and hence also those of \(\pi c_i\).
Replace \(y_i\) by \(y_i^0-(I-\pi)c_i\).
This preserves independence within each size and every finite characteristic polynomial, as well as every \(F(y_i)\).
The modified diagonals satisfy (D-trunc).

By the [full probability theorem](Yin_C_F0418_v6.md#statement) for the everywhere exact realization, \(\nu_n\) converges weakly in probability to \(\mu\).
Use the [bounded centered kernel](Yin_C_F0393_v1.md#kernel).
Replacing \(\log^+|w|\) there by \(\log^+(|w|/R)\) adds a bounded continuous scalar function of \(w\), constant for \(|w|\ge R\).
The resulting map of \(w\) into any fixed disk \(L^q\) is bounded and continuous, extending to infinity.
Its integral is continuous under weak convergence by finite uniform approximation using a partition of unity.
The free measure is supported in \(|w|\le\|P(s)\|\) so its centering is zero.
This proves (3), including all finite moments by boundedness.

<a id="upper"></a>
## Scaling rows at a fixed level

We prove (2) without using any direction or column lower bound.
Fix a regular level of the strict flag and a choice of sheet.
Write the matrix in a noisy strict block of size \(b_\alpha\) as
\[
           M_n=I_n\otimes B_0+\sum_j W_j\otimes B_j,\qquad
              A_i=\sum_j y_{ij} B_j .
\]
Suppress \(\alpha\) on the coefficient matrices.
Let \(C_i\) be the positive matrix that in the left singular basis of \(A_i\) has entries \(1/\max(1,s_d(A_i))\).
Then \(\|C_i\|,\|C_i A_i\|\le1\) and
\[
      \log|\det M_n|=\log|\det \widehat M_n|+\sum_i J(A_i),
                     \qquad \widehat M_n=(\bigoplus_i C_i)M_n .         \tag{8}
\]
Use extended logarithms at zero.
Almost surely in every coupling the fraction of sites with \(\|y_i\|>\eta\) tends to zero for every \(\eta>0\), by the truncated condition and independent bounded concentration.
In particular the changed rows have rank cost \(o(n)\).
The [weak singular limit](Yin_C_F0397_v1.md#weak) and singular interlacing therefore give that same almost-sure free singular limit for \(\widehat M_n\).

The positive singular logarithms of \(\widehat M_n\) have vanishing upper tails in normalized sum almost surely.
Indeed its deterministic drift and scaled diagonals have bounded norm here, and all other terms are left contractions of fixed channel multiples of the zero-diagonal inputs.
Those inputs have vanishing singular \(1/2\)-power tails almost surely by the [small and large entry argument](Yin_C_F0393_v1.md#paths).
For a bounded number of sums use \(s_{i+j-1}^\downarrow(B+C)\le s_i^\downarrow(B)+s_j^\downarrow(C)\), or remove the leading singular directions of each input before summing.
This proves the assertion, including when a noise coefficient has deficient rank.
Cap the negative log below at a fixed finite level, use weak convergence and the upper tails, then send the cap to infinity.
We obtain
\[
            \limsup_n n^{-1}\log|\det\widehat M_n|
                   \le b_\alpha\, l(M(s))                              \tag{9}
\]
with normalized free channel trace at that level.

Take a compact regular circle of radius \(R'\) between \(\max(1,\|P(s)\|)\) and \(R\), avoiding the finitely many fixed exclusions and using finitely many regular patches.
One may choose a sheet on each of finitely many consecutive arcs.
By Fubini, (9) holds almost surely at almost every angle for every block.
Uniformly on this compact collection,
\[
                 J(A_i)\le F_\alpha(y_i)+C\mathbf1_{\{\|y_i\|>\eta\}}
\]
with fixed \(C,\eta>0\), where \(F_\alpha\) is that block's contribution to \(F\).
In fact \(e^{J(A_i)}\) is the maximum of the exterior norms, including order zero, and each exterior entry is controlled by its values on the fixed separating set by finite-dimensional norm equivalence.
For small \(\|y_i\|\) the left side in the logarithmic inequality is zero.
The exceptional count is \(o(n)\).
Apply (8) and (9) in the [finite and free determinant identities](Yin_C_F0510_v1.md#comparison).
The basis and noiseless terms agree on the two sides, and the denominator contributes zero.
Consequently almost surely
\[
       \limsup_n\big(U_{\nu_n}(z)-S_n\big)\le U_\mu(z)
                                   \quad\text{for almost every angle}. \tag{10}
\]

For the angle integration there is an almost-sure upper bound uniform in \(n\) and angle, since the drift, scaled diagonal norms and channel coefficients are uniformly bounded on these arcs, and the same zero-diagonal singular tail estimate bounds the average positive logarithms uniformly.
Use the bounded nonzero basis factors on the arcs and the separating-level inequality above.
Thus reverse Fatou applies to (10).
The angular average of \(\log|R'e^{i\theta}-w|\) is \(\log R'+\log^+(|w|/R')\) by the scalar circle mean identity, also at equality of the radii by local logarithmic integrability.
The free average is \(\log R'\).
This gives (2) first with \(R'\) and hence with \(R\) by monotonicity.

For the moment assertion apply the [row bound](Yin_C_F0521_v1.md#moments) directly on the same arcs.
It uses only (8), the separating levels and Hadamard's inequality for the scaled rows.
After angular averaging we have
\[
           (c_n-S_n)_+\le C+\frac Cn\sum_i
                     \log\left(1+\sum_j\sum_{l\ne i}|W_{j,il}|^2\right) .
\]
Here the sum runs over all colors and sites \(l\ne i\).
The right side has bounded moments of every positive order by Jensen for exponents at least one and the bounded expected row energies.
Together with (2) this proves the moment bound, even if \(\mathbb E S_n=\infty\).

<a id="attain"></a>
## Attainment and the quantifiers on the laws

For the circular Gaussian choice the [column and direction hypotheses](Yin_C_F0518_v1.md#strict) hold in every noisy strict block.
Indeed all active colors together have the required two trivial joint kernels.
In the column test use \(d_n=\lfloor\sqrt n\rfloor\), so the truncation in units of the standard deviation tends to infinity and the column sum tends to two.
The [two-coordinate direction test](Yin_C_F0515_v1.md#examples) applies at weight one and \(a_n=O(\log n)\).
Now use the [diagonal formula for matrix polynomials](Yin_C_F0521_v1.md#polynomial), including its [projected hypothesis](Yin_C_F0521_v1.md#projection).
It gives almost-sure weak convergence and
\[
              \ell(\nu_n)-\ell(\mu)-S_n\to0,\qquad
                   \ell(\nu)=\int\log^+|w|\,d\nu(w).
\]
Since \(\log^+|w|-\log^+(|w|/R)\) is bounded continuous and the free centering vanishes, this proves (4).

The [independent sum criteria](Yin_C_F0465_v1.md#modes) identify (5) with \(S_n\to0\) in probability and (5)–(6) with \(\mathbb E S_n^p\to0\).
The first Borel–Cantelli lemma gives the almost-sure assertion under (7).
By (2) and (3) these conditions suffice, using subadditivity of positive powers below one as needed.
For necessity of (5) and (7), use (4), taking independent sizes for the latter and the second Borel–Cantelli lemma.
For the prescribed diagonal coupling extend it by independent Gaussian strict uppers.
In each case the norm of the subtracted constant on any one disk is its modulus times a fixed positive number.
For necessity of (6) use the positive moment part of the same matrix-polynomial diagonal formula for the Gaussian choice, which covers arbitrarily rare diagonal events.
The mere almost-sure equality up to \(o(1)\) in (4) would not suffice here.
The replacement by \(n^{-1}\log^+\|\pi y_i\|\) in the criteria follows by the [comparison with the projected norm](Yin_C_F0521_v1.md#remove).
Indeed the two site functions bound one another up to fixed factors and a bounded error supported outside a fixed neighborhood of zero in the projected variables.
The exceptional fraction tends to zero almost surely and in all positive moments by (1) and bounded concentration, and at each fixed tolerance its exceedance probabilities are summable.

<a id="example"></a>
## The same diagonals and an interval of different limits

Take \(P=x_1x_2\), fix \(c>0\) and put \(k_n=\lfloor\sqrt n\rfloor\).
Give the first \(k_n\) sites of \(W_1\) normalized diagonal \(e^{cn/k_n}\) with independent fair signs and take every other diagonal in both colors to be zero.
These centered laws satisfy (D-trunc).
By the [one-site product computation](Yin_C_F0521_v1.md#remove), \(S_n=c+o(1)\) deterministically in the signs.

For any fixed \(0\le\lambda\le1\) put \(h_n=\lfloor(1-\lambda)k_n\rfloor\).
In the second color on every strict-upper edge meeting the first \(h_n\) sites use normalized value zero except with probability \(n^{-5}\), when it takes the two signs of \(n^2\) equally.
Use independent centered circular Gaussian entries of variance \(1/n\) on all other strict uppers in both colors, with all choices independent within size.
Every upper variance is \(1/n\) and (L-off) holds, since at most \(O(nh_n)\) edges have exceptional laws.
With summable failure all these exceptional entries are zero.

On that event the first \(h_n\) columns of the product vanish.
The remaining diagonal block is the product of the two remaining principal submatrices.
Write \(N=n-h_n,\ \rho_n=\sqrt{N/n}\).
It is \(\rho_n^2\) times the product of two \(N\)-square matrices with the Gaussian upper convention at size \(N\) and the remaining diagonals divided by \(\rho_n\).
On these matrices (4) applies and the normalized sum for their product is
\[
          \frac{k_n-h_n}{N}\left(\frac{cn}{k_n}-\log\rho_n\right)+o(1)
                                  \longrightarrow\lambda c.
\]
To apply (4) first take the remaining matrices without conditioning on the exceptional entries.
The dimensions \(N\) are nondecreasing and occur at most twice each for large \(n\), since \(h_n\) increases by at most one and only at square indices.
Split into the two occurrence lists and fill any missing sizes with Gaussian arrays with zero diagonals.
This works in every coupling.
The remaining empirical measures converge weakly almost surely to \(\mu\), so the same holds after dilation by \(\rho_n^2\to1\) and addition of the fraction \(h_n/n\) of zero roots.
The dilation changes each centering integrand by at most \(|\log\rho_n^2|\).
Thus \(c_n\to\lambda c\) almost surely for the original product.
By (3),
\[
                     U_{\nu_n}\longrightarrow U_\mu+\lambda c
\]
almost surely in all finite local powers and also in every positive finite moment of those norm errors, the latter by (2), boundedness of \(S_n\) and uniform integrability.
This gives every value between zero and the sharp upper limit without changing any diagonal law.

## Current assessment

[Selected decision](#decision-offset-reviewed)

## Assessment history

### Decision offset-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T08:42 |
| status | open |
| reason | The proposed upper estimate uses scaled singular laws and an outer circle. The Gaussian equality case and a family with fixed diagonal laws test its sharpness. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Sharp upper bound](#statement) | All matrix polynomials, unrestricted off-diagonal directions and the Gaussian equality case. This includes the exact guarantees and interval of offsets below. |
| support | [Exact guarantees](#criteria) | Vanishing criteria uniform over the allowed upper laws with fixed diagonal laws. |
| support | [Product example](#example) | An interval of scalar offsets with unchanged diagonal laws. |
| argument | [Recentering](#argument) | Whole proof including removal of invisible directions. |
| support | [Circle estimate](#upper) | Scaling at one level, upper tails and integration. |
| support | [Sharpness](#attain) | Gaussian reference and the probability, moment and coupling implications. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Entry hypotheses. |
| dependency | [word-chain realization](Yin_C_F0394_v1.md#planar) | Numerator and fixed unit triangular denominator. |
| dependency | [one-site function](Yin_C_F0520_v1.md#statement) | Definition of the one-site term. |
| dependency | [invariant directions](Yin_C_F0520_v1.md#invisible) | Invariance of all characteristic determinants. |
| dependency | [all-index comparison](Yin_C_F0571_v1.md#assembly) | Almost-sure weak cases for the pathwise consequence. |
| support | [ordinary potential problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Diagonal and coupling questions. |
| support | [disk moments](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Moment problem. |
| dependency | [projected norms and product term](Yin_C_F0521_v1.md#remove) | Translation, projected norm and product calculation. |
| dependency | [full probability theorem](Yin_C_F0418_v6.md#statement) | Weak convergence in probability. |
| dependency | [bounded centered kernel](Yin_C_F0393_v1.md#kernel) | Continuity into local power spaces. |
| dependency | [weak singular limit](Yin_C_F0397_v1.md#weak) | Almost-sure singular law at each fixed regular level. |
| dependency | [small and large entry argument](Yin_C_F0393_v1.md#paths) | Zero-diagonal pathwise singular tails. |
| dependency | [finite and free determinant identities](Yin_C_F0510_v1.md#comparison) | Block decomposition and determinant cancellations. |
| dependency | [row bound](Yin_C_F0521_v1.md#moments) | Estimate by scaled row norms. |
| dependency | [column and direction hypotheses](Yin_C_F0518_v1.md#strict) | Two joint kernels and the column condition. |
| dependency | [two-coordinate direction test](Yin_C_F0515_v1.md#examples) | Gaussian direction estimates. |
| dependency | [diagonal formula for matrix polynomials](Yin_C_F0521_v1.md#polynomial) | Gaussian equality in potentials and positive moment criterion. |
| dependency | [projected hypothesis](Yin_C_F0521_v1.md#projection) | Projected diagonal assumption in the equality case. |
| dependency | [independent sum criteria](Yin_C_F0465_v1.md#modes) | Laplace and positive moments for independent sums. |

### Decision offset-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T08:50 |
| status | proved |
| reason | The scaled singular laws give the upper estimate on an outer circle and the scaled row norms bound its positive error in every finite moment. The Gaussian law attains the upper limit to vanishing additive error, and the product example attains the entire interval with unchanged diagonals. Independent review confirms the stated quantifiers and the separate weak convergence premise. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Sharp upper bound](#statement) | All matrix polynomials, unrestricted off-diagonal directions and the Gaussian equality case. This includes the exact guarantees and interval of offsets below. |
| support | [Exact guarantees](#criteria) | Vanishing criteria uniform over the allowed upper laws with fixed diagonal laws. |
| support | [Product example](#example) | An interval of scalar offsets with unchanged diagonal laws. |
| argument | [Recentering](#argument) | Whole proof including removal of invisible directions. |
| support | [Circle estimate](#upper) | Scaling at one level, upper tails and integration. |
| support | [Sharpness](#attain) | Gaussian reference and the probability, moment and coupling implications. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Entry hypotheses. |
| dependency | [word-chain realization](Yin_C_F0394_v1.md#planar) | Numerator and fixed unit triangular denominator. |
| dependency | [one-site function](Yin_C_F0520_v1.md#statement) | Definition of the one-site term. |
| dependency | [invariant directions](Yin_C_F0520_v1.md#invisible) | Invariance of all characteristic determinants. |
| dependency | [all-index comparison](Yin_C_F0571_v1.md#assembly) | Almost-sure weak cases for the pathwise consequence. |
| support | [ordinary potential problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Diagonal and coupling questions. |
| support | [disk moments](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Moment problem. |
| dependency | [projected norms and product term](Yin_C_F0521_v1.md#remove) | Translation, projected norm and product calculation. |
| dependency | [full probability theorem](Yin_C_F0418_v6.md#statement) | Weak convergence in probability. |
| dependency | [bounded centered kernel](Yin_C_F0393_v1.md#kernel) | Continuity into local power spaces. |
| dependency | [weak singular limit](Yin_C_F0397_v1.md#weak) | Almost-sure singular law at each fixed regular level. |
| dependency | [small and large entry argument](Yin_C_F0393_v1.md#paths) | Zero-diagonal pathwise singular tails. |
| dependency | [finite and free determinant identities](Yin_C_F0510_v1.md#comparison) | Block decomposition and determinant cancellations. |
| dependency | [row bound](Yin_C_F0521_v1.md#moments) | Estimate by scaled row norms. |
| dependency | [column and direction hypotheses](Yin_C_F0518_v1.md#strict) | Two joint kernels and the column condition. |
| dependency | [two-coordinate direction test](Yin_C_F0515_v1.md#examples) | Gaussian direction estimates. |
| dependency | [diagonal formula for matrix polynomials](Yin_C_F0521_v1.md#polynomial) | Gaussian equality in potentials and positive moment criterion. |
| dependency | [projected hypothesis](Yin_C_F0521_v1.md#projection) | Projected diagonal assumption in the equality case. |
| dependency | [independent sum criteria](Yin_C_F0465_v1.md#modes) | Laplace and positive moments for independent sums. |
| review | [Independent review](../audits/reviews/Yin_R_F0576_v1.md#finding) | Independent review of the sharp diagonal upper bound, Gaussian equality case, criteria and product example. |
