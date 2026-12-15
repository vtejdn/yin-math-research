---
author: Yin
---

# Exact and perturbed rational evaluations with a generically invertible numerator at zero input

<a id="statement"></a>
## The denominator may have a kernel at zero

Use [independent Hermitian Wigner arrays](../tasks/Yin_T_F0013_v2.md#input-model) \(W=W^{(N)}\) with centered strict upper entries of second absolute moment \(1/N\), (L-off) and (D-trunc) in each color, as in [the probability theorem for R1](Yin_C_F0418_v4.md#statement).
Take fixed affine blocks with \(D,Q\) square of sizes \(m,h\), respectively, and put
\[
              R=D-CQ^{-1}B,\qquad
              L_w=\begin{pmatrix}D-wI_m&C\\B&Q\end{pmatrix}.
\]
Assume
\[
                 Q(s)\text{ is injective},\qquad
                    \det L_w(0)\not\equiv0 \ \text{in }w.               \tag{1}
\]
Here \(s\) denotes the free standard semicircular tuple with a faithful normal tracial state.
Let \(\mu\) be the Brown probability of the affiliated evaluation \(R(s)\) with normalized matrix trace.
The second condition holds when \(Q(0)\) is invertible, by the leading coefficient.
It also allows \(Q(0)\) singular, for example \(D=0,\ C=-1,\ B=1,\ Q=x_1\) for \(x_1^{-1}\).

For \(a>0\) let
\[
            W(a)=(W+aG)/\sqrt{1+a^2}
\]
with additional independent normalized GUE matrices \(G\), independent of \(W\).
Write \(E_N=\{\det Q(W)\ne0\}\) and \(\mu_N\) for the empirical eigenvalue probability of \(R(W)\) on \(E_N\), counting algebraic multiplicities.
Use a bounded weak metric \(d\) on probabilities on \(\mathbb C\).
Then the following conclusions hold under every coupling across sizes.

1. For **every** deterministic choice \(a_N>0\), the perturbed evaluations are defined almost surely for all sufficiently large \(N\).
   Their empirical eigenvalue probabilities converge weakly in probability to \(\mu\), and their means converge weakly to \(\mu\).
   There is no lower scale constraint on \(a_N\).
2. For each \(\epsilon>0\),
\[
       \mathbb P\{E_N,\ d(\mu_N,\mu)>\epsilon\}\longrightarrow0 .        \tag{2}
\]
   In particular along sizes with \(\liminf_N\mathbb P(E_N)>0\) the exact conditional laws have weak convergence in probability and convergence of the mean measures.
   When \(\mathbb P(E_N)\to1\), any measurable probability assignment on failed sizes gives the unconditional conclusions.
3. A choice using an infinitesimal perturbation at each **fixed** size gives a probability on the Riemann sphere, defined [below](#projective), agreeing with the exact evaluation on \(E_N\).
   These probabilities and their conditional means given \(W\) converge weakly in probability to \(\mu\) on the sphere, with vanishing expected mass at infinity.
   Moving any mass at infinity to zero gives the same conclusions on the plane, including weak convergence of the means.

For each planar conclusion the [centered potentials](Yin_C_F0418_v4.md#statement) converge in every finite local \(L^p\) norm, \(p\ge1\), with every finite positive moment of the error tending to zero, using the same conditional or unconditional law.
For (2) alone the moment assertion uses an indicator of \(E_N\).
Ordinary potential convergence in probability or in any such moment is equivalent to convergence of the scalar \(\ell(\nu)=\int\log^+|y|\,d\nu(y)\) to \(\ell(\mu)\) in the corresponding mode whenever the positive logarithmic moments are finite for the individual probabilities.
These statements give no general invertibility probability for \(W\), no almost-sure spectral limit and no identification with a Moore–Penrose evaluation.

<a id="generic"></a>
## Principal restrictions and the free determinant

We first prove the weak conclusion for arrays having a joint density on each real space of Hermitian inputs.
Keep all the within-size independence conditions.
The [affiliated Schur identity](Yin_C_F0394_v1.md#proof) gives finite \(l(Q(s))\), a probability \(\mu\) with finite \(\ell(\mu)\), and
\[
              m U_\mu(w)=(m+h)l(L_w(s))-h\,l(Q(s)),                    \tag{3}
\]
where \(l\) is the log Fuglede–Kadison determinant normalized in the respective corner.
The same identity holds at each exact finite evaluation with the logarithms normalized by the full matrix sizes.

At every sufficiently large size the polynomial \(\det Q(X)\) on Hermitian inputs is not identically zero.
Indeed the [fixed-law theorem](Yin_C_F0385_v17.md#statement) applied to independent normalized GUE inputs gives eventual invertibility almost surely.
There is no shrunk subspace by injectivity, no obstruction on a noisy block because the active raw strict upper laws are planar, and a constant block must be invertible.
In particular an exact substitution exists at every sufficiently large size.
A nonzero polynomial has a null zero set by induction on the real coordinates and Fubini.
This proves finite exactness almost surely at these sizes for the density model.

For any size and any fixed \(w\) off the finite zero set in (1), \(\det L_w(X)\) on every principal set of \(u\) physical sites is nonzero as a polynomial because its value at zero is \((\det L_w(0))^u\).
It follows by density and Fubini that almost surely all such principal restrictions are invertible at almost every level.
Here a restriction uses all channels on the chosen sites, including in the denominator.
The denominator itself need not be invertible on that restriction.
In particular the assertion holds simultaneously for data-dependent sets.

Normalize on the left by \(L_w(0)^{-1}\), obtaining monic coefficients rational in \(w\).
Use the [algebraic composition flag](Yin_C_F0423_v1.md#flag) with coefficients over a finite extension of \(\mathbb C(w)\).
Let \(M_\alpha=1+\sum_j B_{\alpha j}(w)\otimes W_j\) be its diagonal pencils on the same measurable choice of a sheet at the level, and write \(q_\alpha\) for the channel sizes.
They have all the simultaneous invertibilities just proved, by block triangularity.
Their free versions have finite logs since their drift is identity by the [affine dichotomy](Yin_C_F0385_v17.md#statement).
We have
\[
     (m+h)l(L_w(s))=\log|\det L_w(0)|
                           +\sum_\alpha q_\alpha l(M_\alpha(s)).        \tag{4}
\]
For example apply the fixed-law theorem at this fixed level to the original pencil and every diagonal pencil on one auxiliary GUE sequence.
No pencil has a shrunk subspace or an obstruction, the block factorization is exact in finite dimensions, and taking the limits gives (4).
This argument is levelwise and uses no simultaneous event over uncountably many levels.

<a id="defect"></a>
## Isolating the two terms after elimination

Use two independent uniform levels \(w,w'\) on any fixed disk centered at zero, independently of the arrays.
Use one [ordinary elimination](Yin_C_F0416_v1.md#choice) \(T_0\) with all colors and the initial set of sites where some diagonal has modulus above one.
Its size is \(o_{\mathbb P}(N)\) and it is independent of both levels.
Put \(O=T_0^c\).
In a diagonal block, omitting \(\alpha\), write
\[
 H=M_{T_0,T_0},\qquad K=M_{O,T_0} H^{-1}M_{T_0,O},\qquad
 L=M_{O,O}-K,\qquad x=\log^-s_{\min}(L).
\]
Take zero loss on the empty set and omit the vanishing probability that \(|O|<N/2\).
For each block we have in joint probability
\[
       \log|\det M|-N q\,l(M(s))
                 =\log|\det H|+J^+(K)-x+o_{\mathbb P}(N),
       \qquad J^+(K)=\sum_i\log^+s_i(K).                                \tag{5}
\]

Here are details of (5) avoiding comparison with the rational evaluation on zero-diagonal inputs, where exactness could fail.
For an identity block the result is immediate.
Use the [compact patches](Yin_C_F0418_v4.md#criterion) on which the nonzero coefficients are bounded above and away from zero and the tuples stay in compact irreducible families.
All estimates need hold only on a fixed patch before exhaustion.
For each fixed regular level the [weak singular comparison](Yin_C_F0397_v1.md#weak) gives the free singular law for \(M\), hence the same comparison in joint probability at the independent level by integration.
Padding \(L\) with zeros changes this empirical comparison at only \(O(q|T_0|)\) indices in the counting inequality by rank.
Thus bounded clipped singular logs of \(L\) normalized by \(N\) converge to \(q\) times the clipped free integral.

The [second-index estimate](Yin_C_F0417_v1.md#statement) removes the negative clip after the one loss \(x\) is set aside.
Indeed the ordinary diagonals are bounded with negligible normalized squared sum by (D-trunc).
The correction is determined by the revealed data and both ranges are in the allowed column spaces by Hermitian reflection.
The [spread and revelation hypotheses](Yin_C_F0416_v1.md#statement) therefore have their required form, including if all colors are used for site selection.
For the positive log, the largest \(q|T_0|\) singular values of \(L\) contribute \(J^+(K)+o_{\mathbb P}(N)\) by [the small-rank comparison](Yin_C_F0418_v1.md#singular).
Its positive-part argument uses only the rank bound and \(\|M_{O,O}\|_{\rm HS}^2=O_{\mathbb P}(N)\), the latter from the bounded ordinary diagonals and the off-diagonal second moments.
The remaining high tail is bounded by the tail for \(M_{O,O}\) by rank and so is negligible on this scale by the same square estimate.
Deleting all the indicated indices in fixed bounded tests costs \(o_{\mathbb P}(N)\) in the unnormalized sums.
Free clips can be removed in probability in the level by pointwise log finiteness.
The Schur identity now proves (5).

The first two terms on the right of (5) have sum differing by \(o_{\mathbb P}(N)\) between the two levels.
In fact take all minors of \(K\) of orders \(0\le r\le\min(q|T_0|,q|O|)\), including the empty order, multiplied by \(\det H\).
Up to sign these are determinants
\[
                   \det\begin{pmatrix}
                      H&M_{T_0,J}\\ M_{I,T_0}&0_{r,r}
                       \end{pmatrix},
\]
with individual channel and site lists \(I,J\) of size \(r\) in \(O\).
By the exterior power norm the log of the largest absolute value differs from \(\log|\det H|+J^+(K)\) by at most
\(\max_r\log\binom{q|O|}{r}=o_{\mathbb P}(N)\).
Indeed the operator norm lies between the maximum entry and that entry times the exterior dimension.
These expressions have degree at most \(2q|T_0|\) in the fixed algebraic coefficients, with at least one nonzero expression by principal invertibility.
Apply the [area bound for arbitrary families](Yin_C_F0423_v1.md#statement) conditionally on the input on each compact patch.
For \(|T_0|\le\delta N\) the conditional mean absolute difference for the two log maxima divided by \(N\) is \(O(\delta+1/N)\) there, with constants depending on the patch.
Use Markov, let \(\delta\) decrease and exhaust the disk.
The estimate uses the same coefficients from the input at the two levels.

<a id="last"></a>
## Why the first-loss comparison still applies

For the third term in (5),
\[
                              x(w)-x(w')=o_{\mathbb P}(N)                \tag{6}
\]
for each block.
We specify the application of [the two-level transfer](Yin_C_F0418_v4.md#comparison), since the numerator is now more general than in the R1 theorem.
The comparison after the choice of the block requires monic irreducible coefficients from a fixed algebraic flag and almost-sure principal invertibility at an independent level.
Both hold here.
The assertions used to start it are as follows.

* The [common inverse comparison](Yin_C_F0418_v3.md#intersection) uses the inverse restrictions of that block, ordinary spread and the second index.
  The [extended lists](Yin_C_F0419_v1.md#compatibility) permit the same comparison with a prepared elimination.
* In the [proof of the skew obstruction](Yin_C_F0418_v2.md#preparation) the use of the characteristic determinant for the block test is to ensure the eliminated inverse.
  It is available here for both levels by the density argument.
  The [conditional experiment](Yin_C_F0418_v2.md#conditional) and the subsequent [constraints](Yin_C_F0418_v2.md#constraints), [channel argument](Yin_C_F0418_v2.md#channel) and [graph transfer](Yin_C_F0418_v2.md#return) concern just this monic block, the independent arrays and their Schur correction.
  They use no value of \(Q\) on any auxiliary tuple.
  In particular one need not use the earlier separate argument excluding real scalar blocks by R1.
* The [relative comparison](Yin_C_F0418_v3.md#statement) uses the same principal invertibility for the common inverse and for defining the positive threshold.
  Its [median selection](Yin_C_F0418_v3.md#selection) and relative row tests use just the monic block with the indicated coefficient margins.
  These margins follow on the [common compact sets](Yin_C_F0418_v4.md#bounds) by choosing the basis and subsystem over the field as there.

Indeed failure of (6), exchanging the two levels if necessary, gives \(x(w)-x(w')\ge cN\) on events of positive lower probability along a subsequence for some \(c>0\).
Apply the prepared extraction and common inverse comparison, reducing \(c\) if needed.
The obstruction gives a compatible skew form on a further subsequence, which by [field specialization](Yin_C_F0423_v1.md#flag) can be fixed over the field, so \(q\) is even.
Use the relative comparison at \(w\) on subevents of positive lower probability with \(\epsilon<c/8\).
Its second elimination \(T\), gauge and shifts are functions of the input and deterministic data using the prescribed joint law, independent jointly with the input of both levels.
The signed ratio there satisfies \(\log\rho_w\le -x(w)+\epsilon N\).
The [cleared signed minors](Yin_C_F0423_v1.md#minor) give \(\log\rho_{w'}=\log\rho_w+o_{\mathbb P}(N)\) in the ambient law on the common compact set.
At \(w'\) the [first singular inequality](Yin_C_F0422_v1.md#statement) and the common inverse comparison give \(x(w')\ge-\log\rho_{w'}-o(N)\) off vanishing probability, since the ordinary part has polynomial norm and the correction has rank at most \(q|T|\).
Together these contradict the gap, proving (6).
All restrictions to patches here may be made with arbitrarily small excluded area before applying the comparison in the product law.

By (3)–(6) and the finite block factorization, the difference of \(U_{\mu_N}-U_\mu\) at the independent levels tends to zero in probability.
In taking that difference the entire log of the denominator cancels, however large its error may be.
The [two-level argument](Yin_C_F0418_v1.md#two) now proves the weak conclusion in the density model.
Specifically the centered difference at the two levels has uniformly bounded second moment, so convergence in probability implies convergence in mean absolute value.
Integration and Jensen give convergence to zero in mean disk \(L^1\) after subtracting a sample constant.
The distributional Laplacian and exhaustion by disks give the conclusion since \(\mu\) has full mass.

<a id="noise"></a>
## Input noise at any positive scale

Each array \(W(a_N)\) has a density and the original independence, centering and second moments off the diagonal.
For two complex numbers \(u,v\),
\[
   |u+v|^2\mathbf1_{\{|u+v|>\eta\}}
        \le4\big(|u|^2\mathbf1_{\{|u|>\eta/2\}}
                       +|v|^2\mathbf1_{\{|v|>\eta/2\}}\big).
\]
This follows by taking the larger modulus.
Both real multipliers of \(W,G\) have absolute value at most one, so (L-off) holds, using Gaussian tails for \(G\).
Likewise \(\min(1,|u+v|^2)\le 2\min(1,|u|^2)+2\min(1,|v|^2)\) proves (D-trunc).
This gives the first assertion.

For fixed \(N\), on \(E_N\) the empirical probability at \(W(a)\) tends almost surely to \(\mu_N\) as \(a\downarrow0\).
Indeed the matrix expression is continuous there and the roots of its monic characteristic polynomial vary continuously as an unordered multiset with multiplicities.
Thus we can choose deterministic \(0<a_N<1/N\) so that the probability on \(E_N\) of a weak distance above \(1/N\) from \(\mu_N\) is below \(1/N\).
The first assertion and the triangle inequality imply (2).
Dividing by \(\mathbb P(E_N)\) when it is bounded below proves the conditional assertion.
Bounded continuous tests give the convergence of the means.

<a id="projective"></a>
## Taking the perturbation limit first

Fix any size and put \(d_N=mN\).
Homogenize the polynomial \(\det L_w(W(a))\) to degree \(d_N\) in two scalar variables.
Thus a missing degree corresponds to a root at infinity.
The coefficients are real analytic in \(a\) near zero.
Almost surely they are not all identically zero in \(a\), since at one fixed regular level the numerator determinant is nonzero almost surely for each positive rational \(a\) by the principal restriction argument.
At each sufficiently large size the coefficient of \(w^{d_N}\) in the affine chart is also nonzero almost surely at every positive rational \(a\), by the denominator test.
At those sizes analyticity therefore gives almost-sure invertibility of \(Q(W(a))\) for all sufficiently small positive \(a\).

Use the **first nonzero coefficient form** in the Taylor expansion in \(a\).
It is a nonzero homogeneous form of degree \(d_N\).
Let \(\nu_N\) put mass \(1/d_N\) on each of its projective roots with multiplicities.
These are measurable choices by testing the countably many Taylor coefficients and using continuity of the multiset of roots in the projective class of a nonzero form.
For clarity, the map from unordered lists of \(d_N\) points of the sphere to projective classes of forms given by multiplying corresponding linear factors is continuous in local coordinates.
It is a bijection by factorization over \(\mathbb C\), and its inverse is continuous by compactness and the Hausdorff property.
This also proves the finite-root continuity used above.
Dividing out the first power of \(a\) with nonzero coefficient therefore proves almost-sure weak convergence of the projective root measures to \(\nu_N\) as \(a\downarrow0\) at fixed size.
At all sufficiently large sizes these are the perturbed empirical eigenvalue probabilities for sufficiently small positive \(a\).
On \(E_N\) this is the exact measure.
Whenever \(\det L_w(W)\) is not the zero polynomial, the construction simply counts its roots, including the degree deficit at infinity.

Choose a deterministic \(a_N\) as above for the **unconditional** distance to \(\nu_N\) on the sphere.
The first assertion on the plane implies the same weak convergence on the sphere by restriction of continuous tests.
Thus \(\nu_N\) converges weakly in probability on the sphere to \(\mu\).
For every continuous test on the sphere the error tends to zero in mean absolute value, and conditional expectation given \(W\) is contractive for this norm.
This gives the assertion for the conditional mean measures by a countable dense family of continuous tests.
They have the same agreement on \(E_N\) since that event and the exact measure there are determined by \(W\).
Continuous functions between zero and one equal to one near infinity and vanishing on successively larger disks give the asserted expected mass bound since \(\mu\) is supported on the plane.
For either measure, multiplication of any bounded continuous planar test by a continuous compact cutoff equal to one on a large disk now controls the error in mean absolute value after assigning the mass at infinity to zero.
Indeed the expected mass outside that disk can be made arbitrarily small in the upper limit by the same continuous majorants.
This proves weak convergence in probability and of the means on the plane.

Finally [the bounded centered kernel](Yin_C_F0393_v1.md#kernel) gives the centered norm conclusions directly from weak convergence.
For (2) alone one may use \(\mu\) as the assignment on \(E_N^c\).
The [constant comparison](Yin_C_F0418_v4.md#limits) gives the ordinary mode equivalences under the stated finiteness assumption.

## Current assessment

[Selected decision](#decision-projective-reviewed)

## Assessment history

### Decision projective-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T18:29 |
| status | open |
| reason | A joint density supplies every principal inverse needed by the numerator. The two-level proof removes the denominator and the limit of arbitrarily small input noise preserves exact evaluations. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Rational evaluations](#statement) | Every positive input scale, exact events, conditional and projective laws and potential modes. |
| argument | [Generic finite evaluations](#generic) | Full proof starting with principal determinants and the free factorization. |
| support | [Defect](#defect) | Comparison with free singular laws and cancellation of large positive contributions. |
| support | [Last singular loss](#last) | Applicability of the two-level argument without universal denominator invertibility. |
| support | [Perturbation](#noise) | All positive scales and exact-event transfer. |
| support | [Projective limit](#projective) | Taking the limit first at fixed size, averaging and returning to the plane. |
| dependency | [Array model](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, normalization and both negligibility hypotheses. |
| dependency | [Polynomial and R1 theorem](Yin_C_F0418_v4.md#statement) | Input and potential conventions. |
| dependency | [Affiliated identity](Yin_C_F0394_v1.md#proof) | Finite free logs, Brown probability and Schur factorization. |
| dependency | [Fixed-law theorem](Yin_C_F0385_v17.md#statement) | Auxiliary Gaussian exactness and free determinant comparison. |
| dependency | [Algebraic flag](Yin_C_F0423_v1.md#flag) | Specialization and compatibility of the signed forms. |
| dependency | [Ordinary sites](Yin_C_F0416_v1.md#choice) | Common elimination independent of the spectral levels. |
| dependency | [Coefficient patches](Yin_C_F0418_v4.md#criterion) | Compact exhaustion of the irreducible tuples. |
| dependency | [Weak singular comparison](Yin_C_F0397_v1.md#weak) | Fixed-level weak laws under the truncated conditions. |
| dependency | [Second index](Yin_C_F0417_v1.md#statement) | Removal of the negative clip beyond the least singular value. |
| dependency | [Spread](Yin_C_F0416_v1.md#statement) | Ordinary vectors and revelation rule. |
| dependency | [Positive singular tail](Yin_C_F0418_v1.md#singular) | Positive-part argument for a low-rank correction. |
| dependency | [Area bound](Yin_C_F0423_v1.md#statement) | Conditional estimate for bordered minors on an algebraic branch. |
| dependency | [Level transfer](Yin_C_F0418_v4.md#comparison) | One-sided comparison of signed ratios. |
| dependency | [Common inverse](Yin_C_F0418_v3.md#intersection) | Switching between two ordinary sets. |
| dependency | [Extended lists](Yin_C_F0419_v1.md#compatibility) | Earlier estimates for prepared sets. |
| dependency | [Preparation](Yin_C_F0418_v2.md#preparation) | Needed principal invertibilities and compatible pattern. |
| dependency | [Conditional experiment](Yin_C_F0418_v2.md#conditional) | Fresh independent edges after selection. |
| dependency | [Constraints](Yin_C_F0418_v2.md#constraints) | Precision despite unrestricted eliminated coordinates. |
| dependency | [Channel](Yin_C_F0418_v2.md#channel) | Skew necessity. |
| dependency | [Restriction](Yin_C_F0418_v2.md#return) | Restoring deleted coordinates. |
| dependency | [Relative estimate](Yin_C_F0418_v3.md#statement) | Second elimination, shifts and upper bound for the signed ratio. |
| dependency | [Selection](Yin_C_F0418_v3.md#selection) | Threshold law and conditional data. |
| dependency | [Uniform choices](Yin_C_F0418_v4.md#bounds) | Single field subsystem and margins. |
| dependency | [Cleared minors](Yin_C_F0423_v1.md#minor) | Transfer of the signed ratio at fixed input. |
| dependency | [First singular inequality](Yin_C_F0422_v1.md#statement) | Unconditional comparison at the other level. |
| dependency | [Two levels](Yin_C_F0418_v1.md#two) | Canceling the scalar and recovering weak convergence. |
| dependency | [Kernel](Yin_C_F0393_v1.md#kernel) | Centered norm continuity and uniform bounds. |
| dependency | [Ordinary potentials](Yin_C_F0418_v4.md#limits) | Constant comparison in both directions. |

### Decision projective-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T18:34 |
| status | proved |
| reason | Direct comparison of the numerator with the free block logs uses only generic principal invertibility. Independent review verifies the exact-event transfer and distinguishes the projective definition at every size from the empirical interpretation at large sizes. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Rational evaluations](#statement) | Every positive input scale, exact events, conditional and projective laws and potential modes. |
| argument | [Generic finite evaluations](#generic) | Full proof starting with principal determinants and the free factorization. |
| support | [Defect](#defect) | Comparison with free singular laws and cancellation of large positive contributions. |
| support | [Last singular loss](#last) | Applicability of the two-level argument without universal denominator invertibility. |
| support | [Perturbation](#noise) | All positive scales and exact-event transfer. |
| support | [Projective limit](#projective) | Taking the limit first at fixed size, averaging and returning to the plane. |
| dependency | [Array model](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, normalization and both negligibility hypotheses. |
| dependency | [Polynomial and R1 theorem](Yin_C_F0418_v4.md#statement) | Input and potential conventions. |
| dependency | [Affiliated identity](Yin_C_F0394_v1.md#proof) | Finite free logs, Brown probability and Schur factorization. |
| dependency | [Fixed-law theorem](Yin_C_F0385_v17.md#statement) | Auxiliary Gaussian exactness and free determinant comparison. |
| dependency | [Algebraic flag](Yin_C_F0423_v1.md#flag) | Specialization and compatibility of the signed forms. |
| dependency | [Ordinary sites](Yin_C_F0416_v1.md#choice) | Common elimination independent of the spectral levels. |
| dependency | [Coefficient patches](Yin_C_F0418_v4.md#criterion) | Compact exhaustion of the irreducible tuples. |
| dependency | [Weak singular comparison](Yin_C_F0397_v1.md#weak) | Fixed-level weak laws under the truncated conditions. |
| dependency | [Second index](Yin_C_F0417_v1.md#statement) | Removal of the negative clip beyond the least singular value. |
| dependency | [Spread](Yin_C_F0416_v1.md#statement) | Ordinary vectors and revelation rule. |
| dependency | [Positive singular tail](Yin_C_F0418_v1.md#singular) | Positive-part argument for a low-rank correction. |
| dependency | [Area bound](Yin_C_F0423_v1.md#statement) | Conditional estimate for bordered minors on an algebraic branch. |
| dependency | [Level transfer](Yin_C_F0418_v4.md#comparison) | One-sided comparison of signed ratios. |
| dependency | [Common inverse](Yin_C_F0418_v3.md#intersection) | Switching between two ordinary sets. |
| dependency | [Extended lists](Yin_C_F0419_v1.md#compatibility) | Earlier estimates for prepared sets. |
| dependency | [Preparation](Yin_C_F0418_v2.md#preparation) | Needed principal invertibilities and compatible pattern. |
| dependency | [Conditional experiment](Yin_C_F0418_v2.md#conditional) | Fresh independent edges after selection. |
| dependency | [Constraints](Yin_C_F0418_v2.md#constraints) | Precision despite unrestricted eliminated coordinates. |
| dependency | [Channel](Yin_C_F0418_v2.md#channel) | Skew necessity. |
| dependency | [Restriction](Yin_C_F0418_v2.md#return) | Restoring deleted coordinates. |
| dependency | [Relative estimate](Yin_C_F0418_v3.md#statement) | Second elimination, shifts and upper bound for the signed ratio. |
| dependency | [Selection](Yin_C_F0418_v3.md#selection) | Threshold law and conditional data. |
| dependency | [Uniform choices](Yin_C_F0418_v4.md#bounds) | Single field subsystem and margins. |
| dependency | [Cleared minors](Yin_C_F0423_v1.md#minor) | Transfer of the signed ratio at fixed input. |
| dependency | [First singular inequality](Yin_C_F0422_v1.md#statement) | Unconditional comparison at the other level. |
| dependency | [Two levels](Yin_C_F0418_v1.md#two) | Canceling the scalar and recovering weak convergence. |
| dependency | [Kernel](Yin_C_F0393_v1.md#kernel) | Centered norm continuity and uniform bounds. |
| dependency | [Ordinary potentials](Yin_C_F0418_v4.md#limits) | Constant comparison in both directions. |
| review | [Independent review](../audits/reviews/Yin_R_F0422_v5.md#finding) | All three convergence assertions and centered and ordinary potential modes under the stated numerator hypothesis. |
