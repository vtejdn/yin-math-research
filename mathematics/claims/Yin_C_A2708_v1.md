---
author: Yin
---

# Uniform small-value estimates with moving characters and smooth coefficients

For A0006 v2 on S49, [C2622](Yin_C_A2622_v1.md#individual-polynomial-tests) bounds the small values of each fixed polynomial in a smooth coefficient.
The character frequencies may need to change with the accuracy, even on a larger torsion-free abelian group.
We give a condition on the coefficients alone that allows arbitrary such changes at bounded term count.
For constant coefficients compare the stronger exponent of [C1790 (4)](Yin_C_A1790_v1.md#argument) and the [circle theorem of Nazarov, Theorem 1.4, p. 14](../literature/pdf/Naz93.pdf#page=12).

## Statement

Let \(\Phi=(\phi_1,\ldots,\phi_l)\) be a finite list of complex smooth functions on the \(d\)-torus, \(d,l\ge1\).
Use \(2\pi\)-periodic coordinates on \(\mathbb R^d\).
An exponential polynomial here means a finite sum of
\[
                        P(x)\exp(i\lambda\cdot x)
             \qquad(\lambda\in\mathbb R^d,\ P\in\mathbb C[x_1,\ldots,x_d]).
\]
Assume that for any such functions \(B_1,\ldots,B_l\), not all identically zero, the function \(\sum_b B_b\phi_b\) has **no flat point**, meaning that at each point some derivative, possibly of order zero, is nonzero.

Take any discrete torsion-free abelian group \(A\) containing a specified \(L=\mathbb Z^d\).
Use Haar probability on \(\widehat A\), and evaluate \(\Phi\) at the restriction to \(L\).
For \(s\le m\) distinct elements \(a_j\) of \(A\) and vectors \(c_j\in\mathbb C^l\) with \(\max_j\|c_j\|_2=1\), put
\[
                U(\omega)=\sum_{j=1}^s
                     \omega(a_j)\, c_j\cdot\Phi(\omega|_L),
\]
using the bilinear dot product.
There exist \(C<\infty\) and \(\gamma>0\) depending only on \(m\) and the fixed list \(\Phi\) such that
\[
            \Pr\{|U|\le\epsilon\}\le C\epsilon^\gamma
                                \qquad(0<\epsilon\le1).               \tag{1}
\]
In particular no bound on the denominators of roots of the original characters is required.
The constants are existential.

## Argument

### A derivative bound with a frequency cost

We first work on a fixed closed rectangular box with nonempty interior in \(\mathbb R^d\).
Consider
\[
          f(x)=\sum_{j=1}^s (c_j\cdot\Phi(x))e^{i\lambda_j\cdot x}
\]
with the same normalization, distinct real frequencies of maximum norm at most \(R\ge1\) and pairwise distances at least \(0<\delta\le1\).
Use the maximum norm for frequencies.
There exist a positive integer \(J\), \(b>0\) and \(C_1>0\) depending only on the fixed data and the box such that at every point
\[
               \max_{|\nu|\le J}|\partial^\nu f(x)|
                       \ \ge\ b\big(\delta/(1+R)\big)^{C_1}.           \tag{2}
\]
This also holds for the single function \(\Phi=1\), which satisfies the assumption by analyticity.

If not, take a sequence indexed by \(n\), with all derivatives through order \(n\) smaller than \(n^{-1}(\delta/(1+R))^n\) at points \(x_n\).
Pass to subsequences so the points converge, the number of terms is fixed and every pairwise distance is bounded or tends to infinity.
Group the frequencies by bounded distance.
Translate \(x_n\) to the origin and incorporate the corresponding phases in the coefficients.
In each group factor out the exponential of a chosen center frequency in that group.
The vector of the remaining coefficient sums is an exponential sum \(P_j(y)\) with bounded frequencies, in the translated variable \(y\).
Here \(j\) indexes groups and the sequence index is suppressed.
The factor \(\Phi(x_n+y)\) has not yet been included.

Let \(M\) be the largest norm among the vectors \(\partial^\beta P_j(0)\) for all groups and \(0\le\beta_q<m\) in each coordinate.
Then \(M\ge c\delta^{m-1}\) for a fixed \(c>0\) along this subsequence.
Indeed in the group containing a coefficient of norm one, take its frequency \(\mu\) after removing the center.
For each other frequency \(\mu'\) in the group choose a coordinate \(q\) with \(|\mu_q-\mu'_q|\ge\delta\).
The product of the linear factors
\[
                        (z_q-\mu'_q)/(\mu_q-\mu'_q)
\]
is one at \(\mu\) and zero at all the other frequencies of the group.
Its coefficients are bounded by \(C\delta^{-(m-1)}\) since all frequencies here are bounded.
Apply the polynomial in \(\partial/i\) at zero to recover the chosen vector, proving the bound.

For \(P_j/M\) all derivatives of each fixed order at zero are bounded uniformly on the subsequence.
Indeed in coordinate \(q\) each component solves the constant coefficient ordinary differential equation with roots \(i\mu_q\) for the frequencies in the group, including multiplicities.
Append zero roots to order \(m\).
The equation writes each derivative of order \(m\) in that coordinate in terms of lower ones with bounded coefficients.
Apply this recursively also after taking derivatives in other coordinates.
Pass to a further subsequence where all these jets at zero and the bounded frequencies converge.
A group attaining the maximum may be fixed, denoted by \(0\).
Its limiting jet is nonzero.

The limiting jets are those of vectors of exponential polynomials.
In one coordinate, an equation with roots \(i\mu\) of multiplicities \(r_\mu\) has basis \(y^k e^{i\mu y}\), \(0\le k<r_\mu\).
Indeed applying the factors for all other roots isolates each frequency and is invertible on its polynomial factor space, proving independence.
The first \(m\) jets determine the solution by the recurrence and analyticity, so by dimension they can be prescribed arbitrarily.
Products of these bases across coordinates therefore realize any initial rectangular array of jets by tensoring the invertible interpolation matrices.
The recurrences then give all the limiting derivatives, proving the assertion.

Divide the translated \(f\) by \(M\) and remove the modulation of group zero.
Every fixed derivative at zero still tends to zero by the assumed bounds, since at order \(k\) the cost is at most \(C_k(1+R)^k\delta^{-(m-1)}\).
Write the result as
\[
           \sum_j e^{i\omega_j\cdot y} B_j(y),
                \qquad B_j(y)=\Phi(x_n+y)\cdot P_j(y)/M,
                \qquad\omega_0=0 .
\]
All derivatives of fixed orders of each \(B_j\) at zero are bounded.
The other centers tend to infinity in norm.
Number them so \(R_j=\|\omega_j\|_\infty\) increases weakly, passing to a subsequence with a fixed ordering.
Choose \(q_j\) with \(|\omega_{j,q_j}|=R_j\).
For a desired derivative of total order \(k\) apply also
\[
                \prod_{j>0}
                   \left(1-\frac{\partial_{q_j}}{i\omega_{j,q_j}}\right)^{l_j},
            \qquad l_j>k+\sum_{0<b<j} l_b                              \tag{3}
\]
with fixed positive integer exponents chosen in order.
The whole expression at zero tends to zero, since it is a bounded linear combination of derivatives up to fixed order.
Its group zero term differs from the desired derivative of \(B_0\) by a quantity tending to zero.

For group \(j>0\), passing all these operators through its exponential replaces each derivative by that derivative plus the corresponding component of \(i\omega_j\).
The \(j\)-th factor now supplies \(R_j^{-l_j}\) in modulus times a derivative.
Each subsequent factor has bounded coefficients since its denominator has size at least \(R_j\).
Each earlier factor costs \(O(R_j^{l_b})\) and the desired derivative costs \(O(R_j^k)\).
Thus that group contributes \(O(R_j^{k+\sum_{0<b<j}l_b-l_j})\), tending to zero.
All derivatives of the limiting group zero term vanish.
Translating back, this is a flat point for \(\Phi\) combined with a nonzero exponential polynomial vector, a contradiction.
This proves (2).

It follows that, for normalized Lebesgue measure on the box,
\[
           \Pr\{|f|\le t\}\le C_2\big((1+R)/\delta\big)^{C_3}
                                          t^{1/J},\qquad 0<t\le1 .     \tag{4}
\]
Here and below constants can increase with the fixed data.
To see this, write \(\sigma\le1\) for the right side of (2), decreasing \(b\) if necessary.
At each point a real or imaginary part has a directional derivative of some order \(j\le J\) of magnitude at least \(c_J\sigma\), allowing order zero.
Indeed the maximum of a homogeneous polynomial on the unit sphere controls its coefficients by equivalence of norms.
All such derivatives have Lipschitz bounds \(C_J(1+R)^{J+1}\) on the box.
Partition into \(O(((1+R)^{J+1}/\sigma)^d)\) smaller boxes of diameter sufficiently small compared with \(\sigma/(1+R)^{J+1}\).
In each, the chosen derivative from one point stays bounded away from zero by \(c_J\sigma/2\).
For \(j>0\) use the divided difference estimate of [C2621](Yin_C_A2621_v1.md#polynomial-tests) along parallel segments.
If the sublevel has length \(b_0>0\) on a segment, one can take \(j+1\) points spaced by at least \(b_0/(4j)\), removing intervals about successive choices.
Their divided difference has size at most \(C_j t/b_0^j\) and equals the derivative somewhere divided by \(j!\).
Hence \(b_0\le C_j(t/\sigma)^{1/j}\).
Fubini, the trivial bound for \(t\) comparable to or larger than \(\sigma\), and exclusion of small values in the order zero case give (4).

### Near frequencies and the quotient characters

We need an elementary estimate for a sum of at most \(m\) characters \(\chi_j\) on a compact abelian group, with complex coefficients of maximum modulus one.
Suppose each pairwise quotient of characters has order at least \(N\ge1\), allowing infinite order.
For Haar probability one has
\[
        \Pr\{|\textstyle\sum d_j\chi_j|\le t\}
                          \le C_m(t^{\beta_m}+N^{-\beta_m})             \tag{5}
\]
for some \(\beta_m>0\).
For a single character this holds with exponent one.
Otherwise let \(b\) be the sublevel probability, assumed positive, and choose index \(1\) with \(|d_1|=1\) and a different index \(2\).
For translation by a Haar point \(h\) the mean intersection measure of the sublevel set and its translate is \(b^2\).
The probability that \(|\chi_1(h)-\chi_2(h)|<c b^2\) is at most \(C c b^2+C/N\), since the ratio is uniform on the circle or on equally spaced roots of unity.
Unless \(b^2\le C'/N\), choose \(c\) small and \(C'\) large so that this probability is less than \(b^2/2\).
There is a choice outside that exception with intersection measure at least \(b^2/2\).
On points \(x\) where \(x\) and \(hx\) are in the sublevel set, subtract \(\chi_2(h)\) times the sum at \(x\) from the sum at \(hx\).
The second term disappears and the first coefficient has modulus at least \(c b^2\).
Induction gives
\[
                 b^2/2\le C_m((2t/(c b^2))^\beta+N^{-\beta})
\]
with a positive exponent \(\beta\) from the previous step.
Taking the larger term on the right, and including the earlier exceptional case, gives (5) with a possibly smaller exponent.
We only need (5) for finite \(N\).

We can replace \(A\) by the subgroup generated by \(L\) and the displayed \(a_j\).
Indeed the joint distribution of the corresponding characters is determined by their integer relations, by integrating monomials and using density of trigonometric polynomials.
Extend the given coordinates on \(L\) to a homomorphism \(\lambda:A\to\mathbb R^d\), by extending linearly over \(\mathbb Q\) in the rational span of this torsion-free group.
Use independent \(x\) uniform on \([0,2\pi]^d\) and \(z\) Haar on \(\widehat{A/L}\).
Then
\[
                       \omega(a)=e^{i\lambda(a)\cdot x} z(a+L)         \tag{6}
\]
has the required Haar law.
Indeed each nontrivial character averages to zero by the \(z\)-integral off \(L\) and by the \(x\)-integral on \(L\).
For distinct \(a,b\) with \(\|\lambda(a)-\lambda(b)\|_\infty\le\rho\), \(\rho>0\), the order of \(a-b+L\) is at least \(1/\rho\) or infinite.
If it has finite order \(k\), then \(k(a-b)\in L\) is nonzero by torsion-freeness.
Its coordinate vector is integral and has norm at least one, proving the claim.
The order on \(A/L\) equals the order of its character on the dual, by separation of points by characters, here just for a finitely generated abelian group.

### Removing all frequency costs

Prove (1) by induction on the number of characters.
With one term ignore its phase and use (4) at zero frequency.
Suppose the conclusion fails at some next number.
There must be a sequence \(\epsilon\downarrow0\) of thresholds and instances with
\[
                        \Pr\{|U|\le\epsilon\}=\epsilon^{o(1)} .         \tag{7}
\]
Indeed otherwise a fixed positive exponent would work for all sufficiently small thresholds.
Equivalently one can take sublevel probabilities greater than \(\epsilon^{1/n}\) at \(\epsilon<1/n\) for successive \(n\).
All subsequences below retain (7).

Put \(R=1+\max_{i,j}\|\lambda(a_i)-\lambda(a_j)\|_\infty\).
By a common modulation take the first real frequency to be zero, leaving the modulus unchanged.
Pass to a subsequence so that either \(R=\epsilon^{-o(1)}\) or \(1/R\le\epsilon^c\) for some fixed \(c>0\).

For a finite list of varying frequency vectors we will use a partition into clusters, after passage to a subsequence.
For every pair take the limit of
\[
                 \frac{\log(1/\min(1,\text{distance}))}
                      {\log(1/\epsilon)}
\]
in \([0,\infty]\), using infinity at zero distance.
The pairs with positive limit, together with the diagonal, form an equivalence relation by the triangle inequality.
Each cluster has diameter at most \(\epsilon^b\) for some common fixed \(b>0\) eventually, and the minimum distance between distinct clusters, capped by one, is \(\epsilon^{o(1)}\).
Use one for the latter quantity if there is only one cluster.

**First case, \(R=\epsilon^{-o(1)}\).**
Cluster the real frequencies themselves.
At fixed \(z\) in (6) replace the frequencies within a cluster by one of them.
The error on the full box is at most \(C\epsilon^b\), since the coefficient vectors, number of terms and functions are bounded.
For the cluster containing a vector of norm one, take a component of that vector of modulus at least \(1/\sqrt l\).
The corresponding merged component is a sum of the characters \(z(a_j+L)\) with pairwise quotient orders at least \(\epsilon^{-b}\) by (6).
Thus by (5), for any fixed \(0<\eta<\min(1,b)\), the largest merged vector norm is at least \(\epsilon^\eta\) except on a set of \(z\)-measure \(O(\epsilon^\kappa)\) for some fixed \(\kappa>0\).
Normalize by that largest norm on every remaining fiber.
Apply (4) to the merged sum with threshold at most \(C\epsilon^{\min(1,b)-\eta}\).
Its frequency cost is \(\epsilon^{-o(1)}\), since this holds both for \(R\) and for the reciprocal separation.
Consequently the sublevel in the full probability space is bounded by a fixed positive power of \(\epsilon\) times a constant.
This contradicts (7).

**Second case, \(1/R\le\epsilon^c\).**
Cluster the real frequencies divided by \(R\).
There are at least two clusters since their total diameter tends to one.
Let \(I\) be the cluster containing a coefficient of norm one.
Write \(U_I\) for the corresponding original partial sum, using the original group characters.
For \(0<\eta<\min(1,b,c)\), the induction hypothesis gives
\[
                       \Pr\{|U_I|\le\epsilon^\eta\}
                                  \le C\epsilon^{\eta\gamma'}
\]
with fixed \(\gamma'>0\), since \(I\) has fewer terms.

At fixed \(z\), partition the angle box into equal cubes of side \(r=2\pi/\lceil 2\pi R\rceil\).
In a cube containing a point \(x_*\) with \(|U_I(x_*,z)|>\epsilon^\eta\), factor out one exponential of frequency \(\lambda_j^*\) per cluster \(j\), using one of its real frequencies.
Freeze each remaining amplitude at \(x_*\).
On the whole cube the resulting error is at most
\[
                       C r(1+R\epsilon^b)
                               \le C'(\epsilon^c+\epsilon^b)
\]
by the derivative bounds for the fixed functions and the intra-cluster differences.
The frozen amplitude of \(I\) has modulus greater than \(\epsilon^\eta\).
On scaling the cube to the unit cube, the exponential sum has frequencies \(r\lambda_j^*\), with any common modulation removed as above.
These are bounded and their minimum separation is at least \(\epsilon^{o(1)}\) since \(rR\) is bounded above and below by positive constants.
Use (4) with the single function \(1\), dividing by the largest frozen amplitude and using threshold at most \(C\epsilon^{\min(1,b,c)-\eta}\).
It bounds the **fraction** of the cube in the original sublevel by a constant times a fixed positive power of \(\epsilon\), uniformly in \(z\) and the cube.
Cubes with no such point lie entirely in the exceptional set for \(U_I\).
Equivalently the bound on each cube is its exceptional fraction plus the uniform power estimate.
Summing the fractions with the cube weights and integrating over \(z\) contradicts (7).
This proves (1).

## Current assessment

[Selected decision](#decision-reviewed-uniform-characters)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T08:37 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Power estimate for any bounded number of moving characters times a smooth list satisfying the nonflatness hypothesis, uniform over torsion-free abelian extensions. |
| argument | [Argument](#argument) | Derivative interpolation, separated clusters, finite-order character differencing, the Haar parametrization and both frequency regimes. |
| dependency | [C2621](Yin_C_A2621_v1.md#decision-reviewed-simultaneous-rounding) | Directional divided differences to pass from derivative lower bounds to small-value estimates, also given directly. |
| support | [C2622](Yin_C_A2622_v1.md#decision-reviewed-single-dyadic-coefficient) | Fixed polynomial tests motivating the uniform problem. |
| support | [C1790](Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Sharper constant-coefficient bound on torsion-free abelian groups for comparison. |
| support | [Naz93, Theorem 1.4](../literature/pdf/Naz93.pdf#page=12) | The circle estimate for pure character sums, for comparison. |

### Decision reviewed-uniform-characters

| Field | Value |
| --- | --- |
| date | 2026-12-31T08:41 |
| status | proved |
| reason | The normalized limiting jets have a nonzero exponential polynomial vector even after roots coalesce. The operators in (3) isolate its derivatives. Separating small real differences in the quotient and freezing amplitudes on small cubes remove the two frequency costs in (4). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Power estimate for any bounded number of moving characters times a smooth list satisfying the nonflatness hypothesis, uniform over torsion-free abelian extensions. |
| argument | [Argument](#argument) | Derivative interpolation, separated clusters, finite-order character differencing, the Haar parametrization and both frequency regimes. |
| dependency | [C2621](Yin_C_A2621_v1.md#decision-reviewed-simultaneous-rounding) | Directional divided differences to pass from derivative lower bounds to small-value estimates, also given directly. |
| support | [C2622](Yin_C_A2622_v1.md#decision-reviewed-single-dyadic-coefficient) | Fixed polynomial tests motivating the uniform problem. |
| support | [C1790](Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Sharper constant-coefficient bound on torsion-free abelian groups for comparison. |
| support | [Naz93, Theorem 1.4](../literature/pdf/Naz93.pdf#page=12) | The circle estimate for pure character sums, for comparison. |
| review | [R2692](../audits/reviews/Yin_R_A2692_v1.md#finding) | Independent review of the entire result, including the derivative estimate, character differencing, joint Haar law and both uniformity arguments. |
