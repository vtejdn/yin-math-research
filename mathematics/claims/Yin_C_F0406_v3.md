---
author: Yin
---

# The last singular value at a planar level requires a common diagonal unitary for all active colors

<a id="statement"></a>
## A test on coefficients and deterministic pseudovariances

Use the [independent arrays and monic diagonal blocks](Yin_C_F0406_v2.md#statement) for matrix polynomials or R1 realizations under (L-off) and
\[
               N^{-1}\sum_i\log(1+|W_{j,ii}^{(N)}|)
                              \to0\quad\text{in probability}
\]
for each color.
Here R1 requires invertibility of the affine denominator on every finite Hermitian tuple.
Take a nonconstant diagonal block
\[
                  M=I+\sum_{j\in A} B_j(w)\otimes W_j^{(N)}
\]
of the normalized linearization for the level \(w\).
The index set \(A\) consists of its active colors.
It is enough to work on Borel sets with fixed block pattern and active sets.
The block size in channels is \(q\), and the noise tuple is irreducible.

For \(i\ne l\) put \(\rho_{il,j}=N\mathbb E[(W^{(N)}_{j,il})^2]\), so \(\rho_{li,j}=\bar\rho_{il,j}\).
For signs \(\sigma_j\in\{1,-1\}\), \(j\in A\), define
\[
 \begin{split}
    d_N(A,\sigma)&=\min_{|\lambda_i|=1}
         \frac1{N^2}\sum_{i\ne l,\ j\in A}
                   (1-\Re(\sigma_j\bar\lambda_i\lambda_l\rho_{il,j})),\\
    r(B,\sigma)&=\min_{\|S\|_{\rm HS}=1}
                  \sum_{j\in A}\|B_j S-\sigma_j S B_j^{\mathsf T}\|_{\rm HS}^2 .
                                                                         \tag{1}
 \end{split}
\]
The first number measures approximation by the real and imaginary axes using a **single** change of basis for all colors in this block.
Indeed conjugate by \(\operatorname{diag}_i(\sqrt{\lambda_i})\), with the adjoint on the left.
The minimum over these conjugations of
\(N^{-1}\sum_j\mathbb E\|X_j^{\mathsf T}-\sigma_j X_j\|_{\rm HS}^2\),
on the changed zero-diagonal inputs, is \(2 d_N(A,\sigma)\).
The second number vanishes exactly when the tuple is similar to its indicated signed transpose, since any nonzero intertwiner is invertible by irreducibility.

Let \(E\) be a Borel set of positive area in a finite disk on which the pattern and active set are fixed and for almost every \(w\)
\[
              \liminf_{N\to\infty}
                    \min_{\sigma}\big(d_N(A,\sigma)+r(B(w),\sigma)\big)>0 .
                                                                         \tag{2}
\]
At an independent uniform level in \(E\), for every \(b>0\),
\[
                  \mathbb P\{s_1(M)\le e^{-bN}\}\to0.                   \tag{3}
\]
Equivalently, any failure of (3) on such a set with fixed pattern and active set requires, on a subsequence, \(d_N(A,\sigma)\to0\) for fixed signs with \(r(B(w),\sigma)=0\) on a subset of positive area.
These are necessary features of a failure.
Exact simultaneous axes for the full inputs, including zero diagonals in the skew colors, give convergence by [the separate symmetry argument](Yin_C_F0406_v2.md#classes).
The test \(d_N\) alone omits all diagonals.

If (2) or any of the [three earlier sufficient conditions](Yin_C_F0406_v2.md#classes) holds for each nonconstant block at almost every level, all the probability and mean conclusions there hold.
In particular the empirical eigenvalue probabilities converge weakly in probability to the Brown probability of the free evaluation, the means converge weakly, and the ordinary potentials converge in probability in every finite local \(L^p\), \(p\ge1\).
The expectation upgrades under bounded average raw diagonal second moments and the slow integer regularization statement for an injective free denominator hold with the same additional requirements there, applying the enlarged block test to each fixed regularization.

<a id="examples"></a>
## Inputs covered without an axis assumption

For example it suffices that in each nonconstant block one active color has a positive lower limit of
\[
                   N^{-2}\sum_{i\ne l}(1-|\rho_{il,j}|).
\]
One can also have \(|\rho_{il,j}|=1\) everywhere on the strict upper triangle.
For a color with \(\rho_{il,j}=e^{2i\phi}\) there at a fixed \(\phi\notin(\pi/2)\mathbb Z\), the one-color distance has positive lower limit for either sign.
Otherwise the unit complex numbers \(\bar\lambda_i\lambda_l \rho_{il,j}\) approach that sign in mean square on the upper triangle.
Choose three increasing indices on which all three errors tend to zero, possible since a pair belongs to at most \(N\) triples.
The product for the first two consecutive pairs divided by the value for the outer pair is \(e^{2i\phi}\), which would have to equal the sign.
Thus centered real upper entries rotated by any one fixed oblique angle in that active color suffice, with arbitrary remaining colors.
This argument uses neither a density bound nor a common distribution of the magnitudes.

<a id="algebra"></a>
## Identifying all site matrices by irreducibility

Consider first any deterministic sizes \(n\to\infty\) and tuples in a fixed compact family of irreducible tuples with all active coefficient norms bounded below.
Assume matrices \(T_i\) are bounded uniformly, with \(n^{-1}\sum_i\|T_i\|_{\rm HS}^2\ge c>0\).
We claim that if \(\mathcal E\) in (1) of [the site relation estimate](Yin_C_F0408_v1.md#statement) tends to zero then
\[
                 \min_\sigma(d_n(A,\sigma)+r(B,\sigma))\to0.            \tag{4}
\]
This assertion requires no random singular-vector data.

For each pair and color use a unit number \(\alpha_{il,j}\) in the direction of \(\bar\rho_{il,j}\) when nonzero, and one otherwise.
It satisfies \(\alpha_{li,j}=\alpha_{il,j}^{-1}\).
The summand in \(\mathcal E\), before the outer normalization and multiplied by \(n\), equals
\[
       \|P-\bar\rho_{il,j} Q\|_{\rm HS}^2+
                    (1-|\rho_{il,j}|^2)\|Q\|_{\rm HS}^2,\qquad
                 P=B_j T_l,\quad Q=T_i B_j^{\mathsf T}.                 \tag{5}
\]
Indeed use \(n\mathbb E |W_{j,il}|^2=1\).
In particular the average over ordered pairs of
\(\sum_j\|B_j T_l-\alpha_{il,j} T_i B_j^{\mathsf T}\|_{\rm HS}^2\) tends to zero.
Take any subsequence and then a further subsequence with converging coefficients and weakly converging empirical distribution of \(T_i\), by compactness.
Use \(B_j\) also for the limiting coefficients within this argument.

For any two points \(S,T\) in the support of the limiting distribution there are unit numbers \(\alpha_j\) with
\[
                     B_j T=\alpha_j S B_j^{\mathsf T},\qquad
                     B_j S=\alpha_j^{-1} T B_j^{\mathsf T}.             \tag{6}
\]
Indeed the product empirical measures converge to the product limit.
The minimum of the sum of the squared errors of both equations over the unit numbers is continuous on the compact sets and its integral vanishes in the limit, since the missing diagonal pairs have vanishing fraction.
Select a nonzero \(S\) in the support by the lower mass assumption and apply (6) with \(T=S\).
Its range is invariant under every \(B_j\), so \(S\) is invertible.
All limiting coefficients are nonzero, and the two equations force \(\alpha_j=\alpha_j^{-1}\).
Call these signs \(\sigma_j\).

For every other \(T\) in the support, (6) gives
\[
                   B_j T S^{-1}
                  =\alpha_j\sigma_j B_j=T S^{-1} B_j .
\]
Thus \(T S^{-1}\) is scalar, as a nonzero eigenspace of an endomorphism is invariant and the tuple is irreducible.
The scalar is of modulus one by the displayed equality with any active color.
This proves that all support points are of the form \(\lambda S,\ |\lambda|=1\).
Returning to the finite data, for choices of nearest multiples \(\lambda_i S\) the average squared distance tends to zero.
In (5) we may replace the matrices by these multiples and the coefficients by their limits at cost \(o(1)\) after averaging, by boundedness.
Now the value of (5) is
\[
             2\|S B_j^{\mathsf T}\|_{\rm HS}^2
                    (1-\Re(\sigma_j\bar\lambda_i\lambda_l\rho_{il,j})).
\]
The fixed factors are positive.
Hence \(d_n(A,\sigma)\to0\), and the equations for \(S\) give \(r(B,\sigma)\to0\) by rescaling \(S\) and continuity.
This proves (4) by the subsequence criterion.

In particular for fixed compact bounds, a fixed \(c>0\) and a positive lower bound on the left of (4), there is a fixed positive lower bound on \(\mathcal E\) for all large sizes.
Otherwise the preceding proof applies to a violating sequence.
The argument also verifies the stated identity with the minimum in changed physical coordinates by expanding the expected squared difference in each entry.

<a id="selection"></a>
## Extracting a relation from failure at a random level

Exhaust \(E\) up to a null set by the [compact patches](Yin_C_F0406_v2.md#pair) for the coefficients, imposing uniform upper bounds and lower margins for irreducibility and nonzero active coefficients.
By (2) also impose
\[
           \min_\sigma(d_N(A,\sigma)+r(B(w),\sigma))\ge d>0
                                \qquad (N\ge N_0)                        \tag{7}
\]
on each patch for its own \(d,N_0\).
All restrictions are Borel, using compact minima and countably many inequalities.
A failure with probability bounded below positively would persist at an independent uniform level in some positive-area patch along a subsequence.
Use (7) there.

Choose two good sites \(a,b'\) as in the [two-site freezing argument](Yin_C_F0406_v2.md#pair), applying it to the active colors.
Write \(n=N-2\), \(M_0\) for the old block, and use the same rescaling by \(\sqrt{N/n}\) on entries and its reciprocal on coefficients.
In (1) the retained pseudovariances are unchanged.
The distance \(d_n\) differs from its full value by \(O(1/N)\), by restriction or arbitrary extension of the two missing phases and the bound two per summand.
The rescaled coefficient test also changes by \(O(1/N)\).
Thus (7) holds for the old data with \(d/2\) at large sizes.
All constants below are uniform on this enlarged compact patch.

By that freezing argument and the [pair estimate](Yin_C_F0407_v1.md#statement), we can choose deterministic old inputs and levels along a subsequence, with the conditional probability of the failure bounded below positively.
The old block has just one exceptional direction, with bottom singular value at most \(e^{-a_0 n}\) for some \(a_0>0\), and \(1/s_2(M_0)\le e^{o(n)}\).
Use \(Y,W\) for its unit right and left bottom vectors in that estimate.
For the fresh site \(a\), with the law of probes in (2) there, there exists \(c_0>0\) such that \(q+1\) independent columns
\[
                \binom{\theta B_jY_i}{\bar\theta B_j^{\mathsf T}\bar W_i}
\]
have least singular value at least \(e^{-c_0 n}\) with probability tending to zero.
We have just swapped the two components of the columns there.
All these assertions remain valid when the additional typical tests specified below are imposed at the selection stage.

Here are the tests.
For each rational \(\alpha>0\) small enough compared with the old gap, and arbitrarily small fixed \(\delta>0\) from a countable sequence, take a set \(F\) of at most \(\delta n\) sites such that with
\[
             r_1=\|\pi_{F^c}Y\|,\quad r_2=\|\pi_{F^c} W\|,\qquad
             u=Y/r_1,\quad v=\bar W/r_2
\]
we have
\[
 \begin{split}
     &r_1,r_2\ge e^{-\alpha n/3},\quad
       \max_{i\notin F}(\|u_i\|+\|v_i\|)\le L/\sqrt n,\\
     &\sum_{i\notin F}u_i u_i^*\succeq \kappa I_q,\qquad
       \sum_{i\notin F}v_i v_i^*\succeq \kappa I_q .                    \tag{8}
 \end{split}
\]
Here \(L\) is fixed for each test and \(\kappa>0\) is independent of \(L,\delta,\alpha\).
Indeed use the [separate normalization](Yin_C_F0406_v2.md#normalize) through the swap inequality.
This part uses only the two residuals and the common exceptional set estimate, with no assumption about agreement of the two pencils.
It uses (6) there for both vectors, at \(\alpha<a_0/3\).
After normalizing use the [rectangular test for a single vector](Yin_C_F0404_v1.md#flat) separately for \(M_0,u\) and \(M_0^*, W/r_2\) with that same \(F\), taking the conjugate for \(v\).
The two residuals are exponentially small by (8) and the gap.
The rectangular threshold is independent of the cap, as required.
The common compression can be chosen small enough for each test that its limsup failure probability is arbitrarily small.
For each \(\alpha\) the imposed statements can be formulated as implications under the residual bounds at exponent \(2\alpha\), before the gap is chosen.

Also impose the implication of [the site relation estimate](Yin_C_F0408_v1.md#statement) for the following deterministic family on the old sites,
\[
       T_i(H)=\left(\sum_j B_j^*B_j\right)^{-1}
                   \sum_j \bar\rho_{ai,j} B_j^* H B_j^{\mathsf T},
                          \qquad \|H\|\le C_0 .                         \tag{9}
\]
The notation \(\rho_{ai,j}\) includes the orientation from the new site to the old one.
For any fixed \(C_0\) the family is uniformly bounded and Lipschitz on the compact parameter ball by the joint kernel lower bound.
We can take all integer radii \(C_0>0\), all accuracies \(1/l,\ l\ge1\), and all integer caps \(L\).
The implications depend on deterministic functions of the level and the array laws, not on the fresh entries.
All failure probabilities for the site relation tests tend to zero by uniformity at each level and integration.
Apply the [countable selection](Yin_C_F0406_v1.md#selection) with these tests and (8), assigning summable arbitrarily small failure budgets.
It gives the deterministic sequence used above.

<a id="fit"></a>
## The probe covariance determines the finite-dimensional parameter

Fix a rational \(\alpha<\min(a_0/3,c_0)\).
For any fixed sufficiently small \(\delta\) in (8) consider the second moment matrix \(\Sigma\) of the probe
\[
      V=\sqrt n\binom{\theta B_j u_i}{\bar\theta B_j^{\mathsf T}v_i}
                                     \mathbf1_{\{i\notin F\}} .
\]
Here \(i,j,\theta\) are sampled as in the pair estimate.
Both diagonal blocks of \(\Sigma\) are bounded above and below by positive multiples of \(I_q\), uniformly in \(\delta\) for large sizes at each fixed \(\delta\).
Indeed the two normalized covariances have trace one and lower bound \(\kappa I_q\).
The directions have modulus one.
The \(o(n)\) sites omitted by the row cutoff in the probe law cost \(o(1)\) at fixed \(L\), and the two joint kernel bounds apply to the uniform choice of color.

The \((q+1)\)-st largest eigenvalue of \(\Sigma\) tends to zero.
Otherwise along a subsequence a unit vector in a leading \((q+1)\)-space perpendicular to any \(q\) earlier probes has pairing of fixed positive size with fixed positive probability.
This follows from its second moment and the fixed bound \(\|V\|\le C L\).
Choosing \(q+1\) probes successively gives a fixed positive lower bound for their volume and thus for their least singular value with probability bounded below.
On this event all probes are outside \(F\).
Returning to the original probes loses at most the factor \(\sqrt n e^{\alpha n/3}\) in the reciprocal lower bound by (8).
This contradicts the necessary condition at \(c_0\).

Write \(V=(V_1,V_2)\) and put \(H=\Sigma_{12}\Sigma_{22}^{-1}\).
Its norm is bounded by a common integer \(C_0\) independent of the erasure fraction and cap.
We have
\[
                   \mathbb E_{\rm probe}\|V_1-H V_2\|^2\to0 .
\]
Indeed any limit of these bounded second moment matrices has rank \(q\) and invertible lower block, hence zero Schur complement.
Taking the conditional mean after multiplication by \(\bar\theta\), and using Jensen, gives
\[
            \sum_{i\notin F,j}
               \|B_j u_i-\bar\rho_{ai,j} H B_j^{\mathsf T}v_i\|^2=o(1).
\]
We used \(\mathbb E(\theta^2\mid i,j)=\rho_{ai,j}+o(1)\) uniformly on good sites by [the weighted second moment calculation](Yin_C_F0405_v1.md#signs), and added the omitted sites at cost \(o(1)\) by the cap.
Multiplying by the bounded left inverse of the stacked \(B_j\) gives
\[
                \|\pi_{F^c}(u-\mathcal T(H)v)\|\to0
\]
with (9).

Use now (3) of the site relation estimate.
Its lower bound \(c\) on the mean squared norm is fixed once \(\kappa,C_0\) and the family bounds are fixed.
By (4) and the old version of (7), there is a positive lower bound on \(\mathcal E(H)\) for all such matrices satisfying the norm lower bound.
Choose the test accuracy \(1/l\) below this lower bound, and then the fixed erasure fraction in (8) below the threshold for that accuracy.
The implication is available at the resulting fixed cap.
The residuals and fitting error tend to zero, so the test gives both the norm lower bound and \(\mathcal E(H)\le1/l\) for all large sizes.
This is the desired contradiction.

Finally, a failure outside the regime (2) must have a positive-area set where (2) fails, since (3) holds on the Borel subset where (2) holds.
There are only finitely many possible signs, and for each fixed pattern \(d_N(A,\sigma)\) is independent of \(w\).
This gives the stated common subsequence and sign choice.
The [one-value reduction](Yin_C_F0406_v2.md#statement) and [operator transfer](Yin_C_F0406_v2.md#limits) now apply block by block on the exhaustion.
They require only the joint probability limit at (3) for the remaining value.
This proves the probabilistic conclusions and their stated extensions.

## Current assessment

[Selected decision](#decision-gauge-reviewed)

## Assessment history

### Decision gauge-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T15:34 |
| status | open |
| reason | A failed probe test would fit the two bottom vectors by site matrices in a fixed parameter family. The induced coefficient equations and irreducibility require one unitary change of physical phases for the entire active tuple. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Common phases](#statement) | Distance, coefficient test, probability conclusion, necessary features of failure and operator consequences. |
| support | [Examples](#examples) | Average covariance deficit and fixed oblique direction on the upper triangle. |
| argument | [Algebraic identification](#algebra) | Full proof beginning with the energy identity and simultaneous phase recovery. |
| support | [Freezing](#selection) | Level exhaustion, deterministic principal sequence, common cap and order of the countable tests. |
| support | [Fitting](#fit) | Probe covariance, site relations, final order of accuracy and cap choices and subsequence quantifiers. |
| dependency | [One-value reduction](Yin_C_F0406_v2.md#statement) | Array and R1 setting, sufficiency of a single logarithm per block. |
| dependency | [Three conditions](Yin_C_F0406_v2.md#classes) | Earlier alternative sufficient conditions and exact quantifiers for the modes. |
| dependency | [Pair conditioning](Yin_C_F0406_v2.md#pair) | Compact patches, two good sites, reduced scaling and the old gap. |
| dependency | [Separate normalization](Yin_C_F0406_v2.md#normalize) | Product of the two masses, lower bound for each and simultaneous cap before testing any joint covariance. |
| dependency | [Operator transfer](Yin_C_F0406_v2.md#limits) | From the remaining logarithm to the R1 and regularization conclusions. |
| dependency | [Countable tests](Yin_C_F0406_v1.md#selection) | Selecting a deterministic sequence with typical principal data and positive conditional failure. |
| dependency | [Single-vector estimate](Yin_C_F0404_v1.md#flat) | Full marginal covariance at a threshold independent of the site cap. |
| dependency | [Directions](Yin_C_F0405_v1.md#signs) | Conditional second moments of the weighted phases and row cutoff. |
| dependency | [Two-site probe](Yin_C_F0407_v1.md#statement) | Necessary loss of the extra probe at one old exceptional singular value. |
| dependency | [Graph estimate](Yin_C_F0408_v1.md#statement) | Energy and mean squared size forced by a deterministic family fitting the normalized vectors. |

### Decision gauge-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T15:40 |
| status | proved |
| reason | Independent inspection confirms that the probe covariance yields a bounded site relation and that every nonzero limiting site matrix must be a unit multiple of one signed intertwiner. All active colors then use the same physical phases. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Common phases](#statement) | Distance, coefficient test, probability conclusion, necessary features of failure and operator consequences. |
| support | [Examples](#examples) | Average covariance deficit and fixed oblique direction on the upper triangle. |
| argument | [Algebraic identification](#algebra) | Full proof beginning with the energy identity and simultaneous phase recovery. |
| support | [Freezing](#selection) | Level exhaustion, deterministic principal sequence, common cap and order of the countable tests. |
| support | [Fitting](#fit) | Probe covariance, site relations, final order of accuracy and cap choices and subsequence quantifiers. |
| dependency | [One-value reduction](Yin_C_F0406_v2.md#statement) | Array and R1 setting, sufficiency of a single logarithm per block. |
| dependency | [Three conditions](Yin_C_F0406_v2.md#classes) | Earlier alternative sufficient conditions and exact quantifiers for the modes. |
| dependency | [Pair conditioning](Yin_C_F0406_v2.md#pair) | Compact patches, two good sites, reduced scaling and the old gap. |
| dependency | [Separate normalization](Yin_C_F0406_v2.md#normalize) | Product of the two masses, lower bound for each and simultaneous cap before testing any joint covariance. |
| dependency | [Operator transfer](Yin_C_F0406_v2.md#limits) | From the remaining logarithm to the R1 and regularization conclusions. |
| dependency | [Countable tests](Yin_C_F0406_v1.md#selection) | Selecting a deterministic sequence with typical principal data and positive conditional failure. |
| dependency | [Single-vector estimate](Yin_C_F0404_v1.md#flat) | Full marginal covariance at a threshold independent of the site cap. |
| dependency | [Directions](Yin_C_F0405_v1.md#signs) | Conditional second moments of the weighted phases and row cutoff. |
| dependency | [Two-site probe](Yin_C_F0407_v1.md#statement) | Necessary loss of the extra probe at one old exceptional singular value. |
| dependency | [Graph estimate](Yin_C_F0408_v1.md#statement) | Energy and mean squared size forced by a deterministic family fitting the normalized vectors. |
| review | [Independent review](../audits/reviews/Yin_R_F0410_v3.md#finding) | All implications including the conditional sign and phase criterion, the oblique example, quantifiers at a random level and the separate graph estimate. |
