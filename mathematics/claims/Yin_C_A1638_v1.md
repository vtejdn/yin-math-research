---
author: Yin
---
# A trace norm bound for invariant couplings of determinantal processes

Two equivariant positive contractions on a countable group give determinantal processes that admit an invariant coupling with disagreement probability at each site bounded by the corresponding diagonal entry of the absolute difference of the kernels.
In particular ordered kernels admit a monotone invariant coupling.
The coefficient one in the summed trace norm bound is sharp already on constant diagonal kernels.

I developed this argument for Yin on 24 December 2026 UTC along [S49](../strategies/Yin_S_A0049.md#route), to compare the [optimal row and column samples](Yin_C_A1635_v1.md#statement) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The result answers the trace norm question [after Lemma 7.8 of Lyons and Thom](../audits/literature/LT16/readme.md#unaudited-discovery-overview) for the indicated group actions.
Their Theorem 5.1 constructs a monotone coupling on sofic groups with an additional approximation property.
Here there is no sofic assumption and no claim of that additional property.
The proof transports the actual law on finite restrictions and uses a simultaneous estimate at the boundary to obtain an invariant map for kernels with finite propagation and spectral margins.
It then takes limits of the joint laws.

## Statement

Let \(I=G\times\{1,\ldots,n\}\) with \(G\) an arbitrary countable group and \(o_i=(1_G,i)\).
Use simultaneous right translations.
Let \(K,L\) be covariant positive contractions on \(\ell^2(I)\) given in a stationary background \(\mathcal A\), including the case of fixed translation invariant operators.
Write \(\mu_J\) for the conditional determinantal law with kernel \(J\) as in [C1631](Yin_C_A1631_v1.md#law-order-and-pattern-matrix).

On a stationary extension there are jointly stationary bit fields \(X,Y\) with respective conditional laws \(\mu_K,\mu_L\) given \(\mathcal A\) and
\[
 \boxed{\qquad
       \mathbb P(X_y\ne Y_y\mid\mathcal A)
                 \le \langle |L-K|\delta_y,\delta_y\rangle
                                \qquad(y\in I).\qquad}              \tag{1}
\]
Consequently with \(\mathrm t\) the expected root sum trace,
\[
       \sum_{i=1}^n \mathbb P(X_{o_i}\ne Y_{o_i})
                          \le \mathrm t(|L-K|).                     \tag{2}
\]
This gives the upper bound on the infimum over invariant couplings, with no commutation hypothesis.
If \(K\le L\), (1) forces \(X\le Y\) everywhere almost surely and equality holds in (1) and (2).

When both kernels have finite propagation and a common strictly positive spectral margin from zero and one, a version of (1) with any additive error \(\epsilon>0\) at every site is available by an equivariant map from the background, \(X\) and independent marked clocks.
Besides the background, the map at each site needs only the initial bits and clocks on a ball in a suitable bounded degree invariant graph.
The radius has an exponential tail under the joint law.
The constants can depend on the two propagation sets, the margins, the number of types and \(\epsilon\).

## Argument

### Moving a finite restriction through an affine path

First assume the stated finite propagation and margins.
Thus the kernels are supported on finite sets of group differences and
\[
                    \delta\,1\le K_t=K+t(L-K)\le(1-\delta)1,
                      \qquad 0\le t\le 1
\]
for a fixed \(0<\delta<1/2\).
Put \(D=L-K\).
First use any decomposition
\[
                 D=\sum_{j=1}^q\sigma_j V_j V_j^*,
       \qquad H=\sum_{j=1}^q V_j V_j^*,\qquad \sigma_j\in\{1,-1\}     \tag{3}
\]
with covariant uniformly bounded finite propagation matrices on \(I\) given in the background.
Write \(v_{j,z}=V_j\delta_z\).
For every \(j,z\) choose a block \(B_{j,z}\) containing \(z\) and the possible support of this column, using all allowed displacements, covariantly under translations.
Sizes and the number of blocks per site are uniformly bounded.
Use an invariant graph with all pairs of sites in each block adjacent when distinct, also joining any distinct sites of possible nonzero entries of \(K,L\).
It has uniformly bounded degree.

For finite \(F\subseteq I\), take the kernel \((K_t)_{FF}\).
Add the rates of [C1636 (1)](Yin_C_A1636_v1.md#statement) for the columns \(P_F v_{j,z}\), blocks \(F\cap B_{j,z}\) and signs \(\sigma_j\).
Here \(P_F\) denotes coordinate restriction.
Only finitely many blocks meet \(F\).
Call the total rate at \(y\in F\) \(a_y^F(t,\eta)\), with \(\eta\) the bits on \(F\), using zero for a rate off its block.
All rates are bounded by one common constant \(M>0\), independent of \(F\).
By linearity of differentiation and the exact compression of (3), the probability vector \(\mu_t^F=\mu_{(K_t)_{FF}}\) satisfies
\[
          \frac{d}{dt}\mu_t^F(f)
               =\mu_t^F\left(\sum_{y\in F}a_y^F(t,\eta)
                     (f(\eta\mathbin{\triangle}\{y\})-f(\eta))\right),
               \qquad \mu_t^F(a_y^F(t,\cdot))=H_{yy}.              \tag{4}
\]

Sample \(X\) from \(\mu_K\) and start the finite evolution on \(F\) from \(X_F\), using clocks as in [C1637](Yin_C_A1637_v1.md#statement).
Given the background this evolution has law \(\mu_t^F\) at each time \(t\).
Indeed the expected change of any \(f\) is the sum of the changes at accepted marks.
The [clock integration formula](Yin_C_A1637_v1.md#clocks-and-local-comparisons) gives the integral version of the first identity in (4) for its own law since the previous state is unchanged by insertion of a clock point.
The two solutions have the same initial law and coincide by iteration of the bounded finite system, with a factorial denominator after each repeated integration.
The same integration applied to the number of flips at \(y\) over the interval \([0,1]\), counting both directions of change, gives conditional expectation \(H_{yy}\) by the second identity in (4).
Thus the probability of unequal endpoint bits at that site is at most \(H_{yy}\).

### A common bound for changes of the boundary

Take the reference rates on the whole set from the same columns and blocks by C1636.
Use \(N(\omega)\) for the projection on zero bits and put
\[
                        J=(K_t-N(\omega))^{-1}.
\]
To apply [C1637 (1)](Yin_C_A1637_v1.md#statement) take
\[
 W_{yu}=C_0\sum_{(j,z):\,y\in B_{j,z}}
             \left(\mathbf1_{\{u\in B_{j,z}\}}+
                         \sum_{b\in B_{j,z}}|J_{ub}|^2\right).
                                                                    \tag{5}
\]
For a block contained in \(F\) the first bound of C1637 follows term by term from [C1636 (2)](Yin_C_A1636_v1.md#statement) with \(C_0\) sufficiently large.
If a block is cut, one of its sites is missing, so the first term in parentheses suffices by the common rate bound even if the restricted block has a different size.

For \(j\ge0\) the squared entries in each row or column of \(J\) at distances at least \(j\) have sum at most
\[
                              \delta^{-2}(1-2\delta)^{2j}.
\]
Indeed the sign change and geometric series of [C1636](Yin_C_A1636_v1.md#conditioning-and-its-bounds) give an approximation supported at distances less than \(j\) by retaining terms of degrees zero through \(j-1\), with norm error at most \(\delta^{-1}(1-2\delta)^j\).
Use the zero approximation for \(j=0\).
Thus the row sums of (5) have exponential tails in distance, by bounded block counts, sizes and diameter.
The same holds for its column sums, since each \(b\) appears in only boundedly many blocks and each of these contributes at only boundedly many \(y\) within distance one of \(b\).
This proves all the estimates of C1637.

Its simultaneous stabilization gives a stationary output \(Y\) at time one.
Along any deterministic exhaustion the final fields converge almost surely on every finite set.
The conditional probabilities on those sets for the finite fields eventually agree with the corresponding pattern probabilities of \(\mu_L\), by (4).
Testing also against bounded functions of the background proves this conditional law for \(Y\) and passes the conditional disagreement bound \(H_{yy}\) to \(X,Y\).
The radius estimate is exactly that of C1637.

### The cost of a signed decomposition

For the given finite propagation \(D\) we can ensure \(H\le|D|+\epsilon\,1\) in (3).
Choose \(0<\rho<\epsilon/2\).
Approximate the functions \(\sqrt{t_+}\) and \(\sqrt{(-t)_+}\) on \([-1,1]\) by real polynomials \(p,q\) closely enough that
\[
        R=D-p(D)^2+q(D)^2,\qquad
        \|R\|\le\rho,\qquad
        \|p(D)^2+q(D)^2-|D|\|\le\rho .
\]
Here \(\|D\|\le1\) by the order bounds.
In addition to the two polynomial terms of opposite sign use
\[
               R=\left(\frac{R+\rho\,1}{2\sqrt\rho}\right)^2
                    -\left(\frac{R-\rho\,1}{2\sqrt\rho}\right)^2 .
\]
These two squares sum to \((R^2+\rho^2\,1)/(2\rho)\le\rho\,1\).
This proves the cost bound with four finite propagation terms whose bounds and possible displacements can be fixed uniformly as stated.
In particular the exact endpoint marginals in (4) have not been perturbed by this approximation.

### Passing to arbitrary kernels

Use the trace square norm \(\|A\|_2^2=\mathrm t(A^*A)\).
There are covariant finite propagation approximations \(K_j,L_j\) in this norm with spectral margins \(\delta_j>0\) and measurable in the same background.
For example approximate \(2K-1\) by the [clipped finite propagation operators of C1625](Yin_C_A1625_v1.md#removing-the-propagation-bound) with norm at most \(1+1/j\).
Take the selfadjoint part and divide by \(1+2/j\), then add the identity and divide by two.
Do the same for \(L\).
All entries at fixed positions converge in mean square by stationarity.
Also \(|L_j-K_j|\to|L-K|\) in trace square norm, by uniform polynomial approximation of absolute value and continuity of multiplication on uniformly bounded sets in this norm.

Use the preceding couplings with \(\epsilon=1/j\) for these approximations.
For the countable collection of pairs of cylinder patterns, take a subsequence along which all the conditional joint probabilities converge weakly in \(L^2(\mathcal A)\).
Indeed in the separable closed linear span of the countably many functions one can take successive subsequences for convergence on a dense list of test vectors, then a diagonal subsequence, using the common bound one.
The limits are represented in this Hilbert space by the bounded limit functionals and give weak convergence also against vectors outside the span.

The limits obey positivity, consistency, total mass one and covariance by the weak identities and inequalities, testing inequalities against indicators.
They satisfy these requirements simultaneously almost surely by countability.
The marginal probabilities have the required values since the finite pattern determinants converge in mean by the bounded entry convergence.
The conditional bounds pass to (1) by the same testing with the mean convergence of the diagonal entries.
These conditional probabilities define the joint law on an extension by the [successive finite sampling procedure of C1631](Yin_C_A1631_v1.md#finite-probabilities), using both bits per site.
The translated law is unchanged by covariance.
This proves (1), hence (2).

For ordered kernels the conditional mean of \(Y_y-X_y\) is \((L-K)_{yy}\), the upper bound in (1).
Since \(|Y_y-X_y|\ge Y_y-X_y\), equality of their conditional means forces \(X_y\le Y_y\) almost surely, simultaneously at the countably many sites.
Even for scalar multiples of the identity this lower bound applies to every coupling by the one-site probabilities, giving sharpness.

## Current assessment

[Selected decision](#decision-reviewed-invariant-coupling)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T11:09 |
| status | open |
| reason | The finite evolution, the boundary estimate, the cost of the exact signed decomposition and the limiting invariant law await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Simultaneous conditional diagonal disagreement bounds, the trace norm inequality for invariant couplings, monotonicity for ordered kernels, sharpness and an approximate finite radius construction with exact marginal laws. |
| argument | [Argument](#argument) | Interpolate on finite restrictions by signed rank one derivatives, stabilize the driven histories by an inverse estimate, approximate the optimal signed decomposition with exact sum and pass the conditional couplings to weak limits. |
| dependency | [C1631](Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Conditional determinant probabilities and sampling from consistent finite laws. |
| dependency | [C1636](Yin_C_A1636_v1.md#decision-reviewed-single-site-rates) | Rate construction for signed changes, exact derivative and uniform estimate with a single inverse. |
| dependency | [C1637](Yin_C_A1637_v1.md#decision-initial) | Finite radius stabilization and clock integration. |
| dependency | [C1625](Yin_C_A1625_v1.md#decision-reviewed-single-site-cost) | Bounded finite propagation approximation in trace square norm. |
| support | [Lyons and Thom](../audits/literature/LT16/readme.md#yin) | Trace norm question after Lemma 7.8 and comparison with Theorem 5.1. |

### Decision reviewed-invariant-coupling

| Field | Value |
| --- | --- |
| date | 2026-12-24T11:14 |
| status | proved |
| reason | I accept the argument after checking the signed compression, boundary estimates, invariant limit and the normalization in the comparison with Lyons and Thom. The independent stabilization review of C1637 also passed. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Simultaneous conditional diagonal disagreement bounds, the trace norm inequality for invariant couplings, monotonicity for ordered kernels, sharpness and an approximate finite radius construction with exact marginal laws. |
| argument | [Argument](#argument) | Interpolate on finite restrictions by signed rank one derivatives, stabilize the driven histories by an inverse estimate, approximate the optimal signed decomposition with exact sum and pass the conditional couplings to weak limits. |
| dependency | [C1631](Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Conditional determinant probabilities and sampling from consistent finite laws. |
| dependency | [C1636](Yin_C_A1636_v1.md#decision-reviewed-single-site-rates) | Rate construction for signed changes, exact derivative and uniform estimate with a single inverse. |
| dependency | [C1637](Yin_C_A1637_v1.md#decision-reviewed-clock-stabilization) | Finite radius stabilization and clock integration. |
| dependency | [C1625](Yin_C_A1625_v1.md#decision-reviewed-single-site-cost) | Bounded finite propagation approximation in trace square norm. |
| support | [Lyons and Thom](../audits/literature/LT16/readme.md#yin) | Trace norm question after Lemma 7.8 and comparison with Theorem 5.1. |
| review | [R1598](../audits/reviews/Yin_R_A1598_v1.md#finding) | Independent inspection of the entire coupling proof, its use of the finite radius theorem and the precise scope of the trace norm question. |
