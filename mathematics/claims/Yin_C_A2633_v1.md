---
author: Yin
---

# Keeping the other entries at the largest height in a block spectral estimate

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route) I examined the method of [Bordenave, Theorem 3 in v2](../literature/pdf/Bor26--arxiv-v2.pdf#page=7).
A pivot can be uniformly invertible even when the remaining operator at the same height is singular.
The following comparison keeps the Schur complement of the pivot.
It estimates the regularized logarithms directly, including when a point mass of a subsystem is lost.

## Statement

### A determinant comparison

Use a countable group \(\Gamma\), a finite symmetric set \(S\) of displacements, and a homomorphism \(\phi:\Gamma\to\mathbb Z\) with unique maximum \(k>0\) at \(a\in S\).
Allow the identity in \(S\).
Use the [finite block conventions of Bor26](../audits/literature/Bor26/Yin_U001.md#height-and-the-block-condition) with actual selfadjointness.
Thus for a finite set \(V=V_0\sqcup V_1\) and a right stationary bounded field we have
\[
            (P f)(x)=\sum_{g\in S}p_g(x) f(g^{-1}x),
       \qquad p_{g^{-1}}(g^{-1}x)=p_g(x)^*,\qquad \|P\|\le K .
\]
The arrays are jointly invariant in law under simultaneous right translations of the sites.
Use the expected trace of the identity diagonal summed over the indicated coordinates, denoted by \(\mathrm t\).
It agrees with the summed regular trace for deterministic convolutions.
Suppose \(V_0\ne\varnothing\).
All positive-height coefficients vanish on the columns \(V_1\).
The \(V_0\)-square corner of \(p_a(x)\) has inverse norm at most \(1/p_*\) for a fixed \(p_*>0\) almost surely at every site.

Define operators on the two coordinate sets by
\[
 A(x)=p_a(x)_{00},\qquad C(x)=p_a(x)_{10},\qquad
 B=\sum_{\phi(g)=0}(p_g)_{01}\lambda_\Gamma(g),\qquad
 P_1=P_{11},\qquad Q=P_1-CA^{-1}B .                                 \tag{1}
\]
Here \(A,C\) are multiplication operators, \(\lambda_\Gamma(g)\) is left translation and the sum uses \(g\in S\).
The compression \(P_1\) has only height zero terms by selfadjointness.
Write \(P_{01}\) for the entire off-diagonal block from \(V_1\) to \(V_0\), including its negative heights.
The operator \(Q\) need not be selfadjoint.
For any bounded square \(T\) use
\[
       L_\epsilon(T)=\tfrac12\mathrm t\log(T^*T+\epsilon^2 I),\qquad
       \ell(T)=\lim_{\epsilon\downarrow0}L_\epsilon(T)
\]
counting a kernel of positive trace as negative infinity.
Write \(\mathcal P\) for the integral of the logarithm on the positive singular values omitting the kernel, and \(\nu\) for trace nullity.
Use zero logarithm and nullity for the empty matrix.
For every \(\lambda\in\mathbb C\) and \(\epsilon>0\),
\[
 \boxed{\quad L_\epsilon(P-\lambda)\ \ge\
                \ell(A)+L_\epsilon(Q-\lambda).\quad}                  \tag{2}
\]
Consequently \(\nu(P-\lambda)\le\nu(Q-\lambda)\) and
\[
              \ell(P-\lambda)\ge\ell(A)+\ell(Q-\lambda).
\]
The latter inequality holds for the omitted logarithms too at equal nullities, keeping \(\ell(A)\) unchanged.
For \(V_1=\varnothing\) this gives injectivity and \(\ell(P-\lambda)\ge |V_0|\log p_*\) at every \(\lambda\).
In particular it gives a uniform bound on the integral of the negative logarithm on bounded sets of \(\lambda\) when the size and \(K,1/p_*\) are bounded.

### A consequence for continuous parts

When \(CA^{-1}B=0\), for instance if the \(V_1\)-by-\(V_0\) block of \(p_a\) also vanishes, use \(Q=P_1\) throughout.
Write \(\mu,\mu_1\) for the summed expected spectral measures of \(P,P_1\).
Now the point masses satisfy \(\mu(\{\lambda\})\le\mu_1(\{\lambda\})\).
Suppose the point masses are in fact **equal at every energy**.
This holds in particular if \(\mu_1\) has no atoms or if every eigenspace of \(P_1\) at a fixed real energy lies almost surely in the kernel of \(P_{01}\).
Assume the continuous part of \(\mu_1\) is [\(\gamma\)-log Hölder](../audits/literature/Bor26/Yin_U001.md#interval-mass-and-atoms), \(0<\gamma\le1\).
Then for the continuous part \(\mu_c\) of \(\mu\), every real interval \(I\) of length \(0<|I|<e^{-2}\) satisfies, with \(T=\log(1/|I|)\),
\[
          \mu_c(I)\le C_0
          \begin{cases}
             T^{-\gamma}, & \gamma<1,\\
             (1+\log T)/T, & \gamma=1 .
          \end{cases}                                                \tag{3}
\]
The constant depends only on the indicated modulus for the subsystem, \(\gamma, |V|,K,p_*\).
Neither deletion of the cross term in general nor cancellation of unequal point masses is used.

## Argument

### Passing to height zero

Use the finite tracial algebra of [stationary bounded kernels from C512](Yin_C_A0512_v1.md#removing-edges-by-a-phase-comparison), with the law of the whole coefficient array as probability space.
All multiplications and translations in (1) are covariant fields in the appropriate matrix sizes.
The inverse of \(A\) is bounded by hypothesis and has the same covariance.
By a term of height \(j\) we mean a multiplication coefficient followed by translation by \(g\) with \(\phi(g)=j\).

Multiply \(P-\lambda I\) on the right by \(\operatorname{diag}(\lambda_\Gamma(a^{-1})I_{V_0},I_{V_1})\), where the occurrence of \(\lambda_\Gamma(a^{-1})\) denotes the left regular unitary.
This preserves \(L_\epsilon\) and moves the height of every term in the first block column down by \(k\).
The second column has only nonpositive heights to begin with.
The terms now of height zero give exactly
\[
                         M=\begin{pmatrix}A&B\\ C&P_1-\lambda I\end{pmatrix}.
\]
In fact the first column retains just the terms previously at \(a\), since the maximum was unique.

Multiply each term now of height \(-j\) by \(z^j\), obtaining an analytic polynomial in \(z\) with value \(M\) at zero.
On \(|z|=1\) this change is conjugation by the diagonal unitary with entries \(z^{-\phi(x)}\).
Its effect on a displacement \(g\) is the factor \(z^{-\phi(g)}\), and it fixes every identity diagonal.
Thus the regularized trace logarithm is constant on the circle.
Subharmonicity from [C512](Yin_C_A0512_v1.md#removing-edges-by-a-phase-comparison) with regularization \(\epsilon^2\) gives
\[
                         L_\epsilon(P-\lambda)\ge L_\epsilon(M).
\]

### Retaining the regularization in the second coordinate

Write \(H=Q-\lambda I\) and \(P_{V_1}\) for the second input projection.
Decrease the positive regularizing term in \(M^*M+\epsilon^2 I\) to \(\epsilon^2 P_{V_1}\).
Use the column shear with upper off-diagonal \(-A^{-1}B\).
It leaves the new regularizing term unchanged under congruence and replaces \(M\) by
\(\left(\begin{smallmatrix}A&0\\ C&H\end{smallmatrix}\right)\).
The bottom diagonal of the new form is \(H^*H+\epsilon^2 I\) and its Schur complement is
\[
               A^*A+C^*\big(I-H(H^*H+\epsilon^2 I)^{-1}H^*\big)C
                 = A^*A+\epsilon^2 C^*(HH^*+\epsilon^2 I)^{-1}C .
\]
This is at least \(A^*A\ge p_*^2 I\), so the decreased form is still boundedly invertible.
The trace logarithm is increasing under positive order and unchanged by the shear and Schur elimination, as in [C2449](Yin_C_A2449_v1.md#a-phase-between-two-projections).
Taking one half the sum of the two lower logarithms gives (2).
For the empty second block one can simply decrease the regularizer to zero.

Divide (2) by \(\log\epsilon<0\) and pass to zero.
The ratio of each regularized logarithm to \(\log\epsilon\) converges to the kernel trace by bounded convergence on the bounded singular spectrum.
This proves the nullity inequality.
For equal nullities subtract the common kernel term before taking the decreasing limit to obtain the omitted version.
Taking the limit without subtraction gives the full logarithm inequality.

### What can be subtracted from the two measures

Assume \(Q=P_1\).
The nullity comparison gives the inequality of the masses of atoms for these two selfadjoint operators.
When \(P_{01}\) kills the eigenspace at a given energy the same vectors remain eigenvectors of \(P\) on including the second coordinate, giving equality at that energy.

Suppose the point masses agree at every energy and write \((\mu_1)_c\) for the continuous part of \(\mu_1\).
For a real \(\lambda\), (2) integrates the same function of the spectral variable \(t\) against the two measures, namely \(\tfrac12\log((t-\lambda)^2+\epsilon^2)\).
At fixed \(\epsilon>0\) one can subtract the common integral on the atomic parts.
Take \(\epsilon=e^{-T}\) and \(|\lambda|\le K+1\).
The integrand differs from \(\log\max(|t-\lambda|,e^{-T})\) by a quantity in \([0,(\log2)/2]\).
The positive parts are uniformly bounded on \([-K,K]\), and \(\ell(A)\ge|V_0|\log p_*\).
Consequently
\[
 \int \min(T,\log^-|t-\lambda|)\,d\mu_c(t)
  \le C_1+\int_0^T (\mu_1)_c([\lambda-e^{-v},\lambda+e^{-v}])\,dv .    \tag{4}
\]
The right side comes from integration of the truncated negative part by its level sets.
For large \(v\) the integrand is at most \(C_2 v^{-\gamma}\), and throughout it is at most \(|V_1|\).
If \(I\) meets the spectrum take its midpoint for \(\lambda\), so that the left side is at least \(T\mu_c(I)\).
Integration gives (3).
If \(I\) misses the spectrum the assertion holds with zero left side.

### Scope for the group-ring problem

The comparison uses the [original height hypothesis and the full leading block](../audits/literature/Bor26/Yin_U001.md#checks-of-the-proof-and-versions).
When \(Q=P_1\) and the two nullities at the energy agree, a lower bound for \(\mathcal P(P_1-\lambda)\) transfers with the additive term \(\ell(A)\).
For deterministic integral arrays at zero, \(A\) is an invertible ordinary integer matrix, so this additive term is nonnegative.
One may iterate at fixed order as long as the same hypotheses hold for the successive compressions.
For \(V_1\) empty no further input on the group is needed.
In the general case the logarithmic loss of \(Q-\lambda\) or the difference of the two kernel masses remains uncontrolled.

## Current assessment

[Selected decision](#decision-reviewed-full-leading-block)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T23:58 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A lower bound for all regularized logarithms in a stationary block array, the nullity and omitted-logarithm comparisons, and continuous interval estimates with matching atoms. |
| argument | [Argument](#argument) | Shift of the first column, stationary trace and polynomial submean inequality, partial regularization before elimination, and the precise cancellation in (4). |
| support | [Bor26 U001](../audits/literature/Bor26/Yin_U001.md#height-and-the-block-condition) | The height and column condition, actual adjoint convention and log Hölder comparison being examined. No asserted spectral inequality of that source is invoked. |
| dependency | [C512](Yin_C_A0512_v1.md#removing-edges-by-a-phase-comparison) | Stationary trace framework and subharmonicity of the regularized trace logarithm. |
| dependency | [C2449](Yin_C_A2449_v1.md#a-phase-between-two-projections) | Positive form comparison and congruence by a shear. |

### Decision reviewed-full-leading-block

| Field | Value |
| --- | --- |
| date | 2026-12-31T00:07 |
| status | proved |
| reason | The complete leading matrix retains both off-diagonal inputs. Decreasing the regularizer on just the pivot leaves the exact Schur complement on the second coordinate. The isolated check verifies the limiting cases and the common-atom subtraction with the required hypotheses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A lower bound for all regularized logarithms in a stationary block array, the nullity and omitted-logarithm comparisons, and continuous interval estimates with matching atoms. |
| argument | [Argument](#argument) | Shift of the first column, stationary trace and polynomial submean inequality, partial regularization before elimination, and the precise cancellation in (4). |
| support | [Bor26 U001](../audits/literature/Bor26/Yin_U001.md#height-and-the-block-condition) | The height and column condition, actual adjoint convention and log Hölder comparison being examined. No asserted spectral inequality of that source is invoked. |
| dependency | [C512](Yin_C_A0512_v1.md#removing-edges-by-a-phase-comparison) | Stationary trace framework and subharmonicity of the regularized trace logarithm. |
| dependency | [C2449](Yin_C_A2449_v1.md#a-phase-between-two-projections) | Positive form comparison and congruence by a shear. |
| review | [R2615](../audits/reviews/Yin_R_A2615_v1.md#finding) | The entire comparison, logarithmic and rank limits, modulus and integral cases, including the stationary trace, submean and elimination arguments. |
