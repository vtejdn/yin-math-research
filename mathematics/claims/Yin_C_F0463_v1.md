---
author: Yin
---

# Matrix rational functions of one polynomial and exact tests at their poles

<a id="statement"></a>
## From a scalar Brown limit to matrix rational limits

Let \(p=P(s)\) for a nonconstant scalar noncommutative polynomial \(P\) of a free standard semicircular tuple in a finite von Neumann algebra with faithful normal tracial state.
Write \(\nu\) for its Brown probability.
Let \(P_n\) be any random complex \(n\)-square matrices whose empirical eigenvalue probabilities converge weakly almost surely to \(\nu\).
Always count algebraic multiplicities and normalize to probability.
There is no integrability assumption on \(P_n\).

In particular for \(P_n=P(W)\) in the [independent Hermitian array model](../tasks/Yin_T_F0013_v2.md#input-model) with (L-off) and (D-trunc), this hypothesis is known for the following classes in arbitrary couplings.

* Any nonconstant [scalar affine form](Yin_C_F0455_v1.md#statement).
* A scalar polynomial with a [separate additive color](Yin_C_F0461_v1.md#statement) under its diagonal growth bound, by its [weak limit](Yin_C_F0461_v1.md#limits).
* Every such scalar polynomial under the [original fixed-law hypotheses](Yin_C_F0186_v47.md#statement).

Let \(S(t)=A(t)/d(t)\) be any \(m\)-square matrix over \(\mathbb C(t)\), with a chosen nonzero scalar polynomial denominator and polynomial matrix numerator.
Put \(D=\{a:d(a)=0\}\), allowing redundant factors.
Only the single scalar letter occurs in \(S\), with no adjoint operation on that letter.
Put \(T=S(p)\) in the affiliated algebra, with normalized matrix trace.
Let \(\mu\) be its Brown probability.
At size \(n\) take
\[
   Z_n=P_n+\epsilon_n I,\qquad
   T_n=A(Z_n)(I_m\otimes d(Z_n)^{\mathrm D}),\qquad
           \epsilon_n\longrightarrow0\quad\text{almost surely}.
\]
Here \({\mathrm D}\) is the Drazin inverse, acting as the inverse on the sum of generalized eigenspaces with nonzero eigenvalue and as zero on the generalized zero eigenspace.
In particular one can use zero shift at every size.
Alternatively any prescribed positive error tolerance tending to zero allows measurable shifts within tolerance avoiding \(D\) in every size, keeping the shift zero on exact success.
Write \(\nu_n,\mu_n\) for the empirical eigenvalue probabilities of \(Z_n,T_n\).

For \(z\notin D\) let \(K(z)\) be the eigenvalue probability of \(S(z)\), and set \(K(z)=\delta_0\) on \(D\).
Then
\[
        \mu_n=\int K(z)\,d\nu_n(z),\qquad
        \mu=\int K(z)\,d\nu(z),\qquad
                \mu_n\Rightarrow\mu\quad\text{almost surely}.          \tag{1}
\]
In particular the mean measures converge weakly.
Thus we have a full-sequence choice in the [rational tiers of F0012](../tasks/Yin_T_F0012_v4.md#axis-b-operators), with the exact limit along every successful subsequence in the unshifted case.
The Drazin prescription pertains to the chosen scalar denominator.
It need not coincide on singular matrices with the Moore–Penrose prescription.

<a id="offset"></a>
## Which pole orders enter the ordinary potential

Write
\[
   \det(wI_m-S(t))=w^m+\sum_{j=1}^m e_j(t)w^{m-j}.
\]
For \(a\in D\cup\{\infty\}\) let \(d_{aj}\) be the pole order of \(e_j\) at \(a\), zero for no pole including \(e_j=0\).
Put
\[
     d_a=\max_j d_{aj},\qquad
     \kappa_a=\max_j d_{aj}/j,\qquad
     B=\{a:d_a>0\}.
\]
For \(a\in D\) put \(\psi_a(z)=\log^+(1/|z-a|)\) off \(a\), with value zero at \(a\).
Put \(\psi_\infty(z)=\log^+|z|\), using \(\log^+0=0\).
Define
\[
  h_{n,a}=\int\psi_a\,d(\nu_n-\nu),\qquad
  b_n=\frac1m\sum_{a\in B}d_a h_{n,a},\qquad
  U_\rho(w)=\int\log|w-y|\,d\rho(y).
\]
Then
\[
        U_{\mu_n}-b_n\longrightarrow U_\mu
        \quad\text{in }L^q_{\mathrm{loc}}(\mathbb C),\qquad 1\le q<\infty,
                                                                     \tag{2}
\]
almost surely simultaneously, and with every fixed disk norm error tending to zero in every positive finite moment.
For unadjusted convergence use any one such disk norm, on a disk of finite positive radius.
In each of the following modes it holds exactly when \(b_n\to0\), equivalently \(h_{n,a}\to0\) for every \(a\in B\), in the same mode.

* Almost surely.
* In probability.
* In \(r\)-th absolute mean for any specified \(0<r<\infty\).

Here and below a moment conclusion concerns the error, allowing infinite moments at finitely many sizes.
The equalities and equivalences of error limits apply also after setting all errors to zero on failures of exact evaluation, with zero shift on successes.
In that formulation convergence on successes alone need not give convergence under conditional laws with vanishing success probabilities.

For a finite \(a\) the scalar test has a direct determinant form.
Let \(L_{n,a}\) be \(1/n\) times the log modulus of the first nonzero coefficient in ascending powers of \(u\) of \(\det((a+u)I-Z_n)\), and \(L_a=\tau\log|p-a|\).
Then
\[
        h_{n,a}=h_{n,\infty}-(L_{n,a}-L_a)+o(1),                       \tag{3}
\]
where the error goes to zero almost surely and in all positive finite moments.
In particular with \(h_{n,\infty}\to0\) the finite pole tests reduce to the corresponding prescribed determinants, omitting exact zero factors.
In the scalar affine case with zero shift one can replace \(h_{n,\infty}\) everywhere up to the same errors by the [weighted coefficient maximum](Yin_C_F0455_v1.md#test) with its deterministic adjustment, after normalizing the scalar affine form as there.

<a id="growth"></a>
## Pole tests for unbounded continuous functions

In any of the three modes, fix a growth function \(G\) in the table.
The following statements are equivalent.

* The integrals against \(\mu_n\) converge to those against \(\mu\) for every continuous real test of growth \(O(1+G(|y|))\), with finite target integrals.
  In the almost-sure case the event is common to all these tests.
* For every \(a\in B\) the integrals of the indicated \(\phi_a\) against \(\nu_n\) converge to their finite integrals against \(\nu\).

| Growth \(G(t)\) | Finite \(a\), with value zero at \(a\) | At infinity |
| --- | --- | --- |
| \((\log^+t)^\alpha,\ \alpha>0\) | \(\psi_a(z)^\alpha\) | \(\psi_\infty(z)^\alpha\) |
| \(t^\beta,\ \beta>0\) | \(\lvert z-a\rvert^{-\beta\kappa_a}\) | \(\lvert z\rvert^{\beta\kappa_\infty}\) |

The log power targets are always finite.
In particular \(r=1\) in the third mode suffices for convergence of the mean measures on that test class.
For example, for
\[
                   S(t)=\begin{pmatrix}0&1/(t-a)\\1&0\end{pmatrix}
\]
we have \(d_a=1,\ \kappa_a=1/2\).
The ordinary potential takes half the finite pole correction, and the power tests use exponent \(\beta/2\).
Replacing the lower left entry by zero removes every pole test, even though the upper right entry still has a pole.

<a id="proof"></a>
## Free and finite spectral formulas

The [free scalar result](Yin_C_F0385_v15.md#scalar) gives a finite \(L_a\) at every prescribed complex \(a\).
Use the [affiliated logarithm and Brown identities](Yin_C_F0394_v1.md#proof), including Haagerup and Schultz's Theorem 2.7, with normalized traces.
In particular \(L_a=\int\log|z-a|\,d\nu(z)\), so \(\nu\) has no atoms and all the \(\psi_a\) above are integrable.
Each \(p-a\) is injective with inverse of finite positive log integral.
By factoring scalar rational functions, substitution at \(p\) therefore gives a homomorphism from \(\mathbb C(t)\) into the affiliated algebra, taking nonzero functions to units in the class of finite positive log integral with inverses in the same class.
For each \(r\ne0\) in this field, multiplicativity and the scalar identities give
\[
                  \tau\log|r(p)|=\int\log|r(z)|\,d\nu(z).
\]

Fix \(w\) such that \(r(t)=\det(wI_m-S(t))\) is not identically zero.
The exceptional set is finite by evaluation at any one point outside \(D\).
Reduce \(wI_m-S\) to diagonal form over the field by swaps and additions of row or column multiples, using any nonzero pivot at each step.
After substitution the swaps are unitary, and an elementary shear has determinant one in the Fuglede–Kadison sense because conjugating by a sign diagonal gives its inverse, with both factors in the logarithmic class.
On the diagonal use multiplicativity and the normalized trace.
With \(\tau_m=\operatorname{tr}_m\otimes\tau\) this gives
\[
       \tau_m\log|wI_m-T|=\frac1m\tau\log|r(p)|
               =\int\frac1m\log|r(z)|\,d\nu(z).
\]
The measure \(\int K(z)\,d\nu(z)\) has a finite positive log moment since the log of the maximum of one and the spectral radius is bounded by a constant plus a fixed multiple of \(\sum_{a\in D\cup\{\infty\}}\psi_a(z)\), by the rational entry bounds.
Thus its potential agrees with the last integral by the ordinary characteristic polynomial and integration of the two log parts.
Taking the distributional Laplacian proves the free assertion in (1).

This also verifies the free limit used in the claim about log powers.
Indeed apply the formula just proved to \(t\mapsto(t-a)^{-1}\).
Its free Brown probability has all finite log powers by the [fixed-law rational result](Yin_C_F0394_v3.md#statement) applied in an auxiliary fixed-law model.
To see the affine realization, take the [word chain](Yin_C_F0385_v15.md#linearization) for \(P-a\), whose first inverse corner gives \((P-a)^{-1}\) by the Schur formula.
Its auxiliary diagonal block is invertible and \(p-a\) is invertible in the affiliated algebra, giving the required free injectivity.
The fixed-law result gives finiteness of the target integrals, independently of the present arrays.
The log powers at infinity are integrable by boundedness of \(p\).

At finite size \(d(Z_n)\) is nilpotent on a generalized eigenspace of \(Z_n\) belonging to a root of \(d\), and invertible on every other generalized eigenspace.
Thus \(T_n\) acts by zero on the first kind after channel amplification.
On each other space upper triangularization and ordering by physical coordinate give a block triangular matrix with each diagonal block \(S(z)\) at the corresponding eigenvalue \(z\).
This proves the finite formula with algebraic multiplicities.
All rules are measurable.
For instance the Drazin inverse of an \(n\)-square matrix \(M\) uses \(\ker M^n\) and \(\operatorname{ran}M^n\), with bases selected by a finite pivot rule, and inversion on the latter summand.
For the shifts try zero and then a countable list of distinct positive fractions of the allowed tolerance, accepting the first with \(\det d(Z_n)\ne0\).
Only finitely many scalar shifts are forbidden for a given input.

The scalar shifts preserve almost-sure weak convergence by testing bounded Lipschitz functions.
The kernel \(K\) is weakly continuous off \(D\) by continuity of the roots of monic polynomials as multisets.
Indeed for converging coefficients the roots stay bounded by the monic equation, and any subsequential list limit factors the limiting polynomial.
Integrals of bounded functions continuous off \(D\) converge by cutting out arbitrarily small neighborhoods of these finitely many null points.
This proves (1), with convergence of expectations for bounded tests by bounded convergence.

<a id="correction"></a>
## The scalar correction

For \(z\notin D\) let \(y_i\) be the roots of the monic characteristic polynomial above at \(z\).
Then
\[
        \sum_{i=1}^m\log^+|y_i|
            =\log\max(1,\max_j |e_j(z)|)+O_m(1).
\]
Indeed each coefficient is bounded by \(2^m\prod_i\max(1,|y_i|)\).
For the other direction the [circular mean formula](../audits/literature/Den09/Yin_U001.md#mahler-measure) identifies the sum with the mean on the unit circle of the log modulus of the characteristic polynomial.
Its modulus there is bounded by \(m+1\) times the maximal coefficient including the leading one.
Near any pole in \(B\) the log maximum equals \(d_a\psi_a(z)+O(1)\) on a punctured neighborhood, including near infinity by using \(1/z\).
This follows by keeping a coefficient with the maximal order and using the upper bounds on all coefficients.
Consequently
\[
        z\longmapsto\int\log^+|y|\,dK(z)(y)
                            -m^{-1}\sum_{a\in B}d_a\psi_a(z)
\]
is bounded and continuous off \(D\), with bounded assigned values on \(D\).
Its integral against \(\nu_n-\nu\) tends to zero almost surely and in all positive finite moments.
Together with (1) and the [bounded centered kernel](Yin_C_F0393_v1.md#kernel) this gives (2), including the moments and the common event by using integer radii and exponents.

The norm of a constant on a fixed disk is its absolute value times a fixed positive factor.
Thus both triangle inequalities give the equivalence with \(b_n\to0\), using \((s+t)^r\le 2^{\max(r-1,0)}(s^r+t^r)\) for \(s,t\ge0\).
For each \(a\), replace \(\psi_a\) by its bounded truncations and then take their limit in the target.
This gives \(\liminf h_{n,a}\ge0\) almost surely, and the negative parts vanish in all positive finite moments since they are bounded by fixed target integrals.
Positivity of all weights on \(B\) now gives the equivalence with the individual tests, even when the errors are multiplied by event indicators.
For example \(d_a h_{n,a}^+\le m|b_n|+\sum_{u\in B}d_u h_{n,u}^-\) for \(a\in B\).

For finite \(a\), \(L_{n,a}\) is the integral of \(\log|z-a|\) with its value at \(a\) replaced by zero, by factoring out all powers of \(u\) at zero.
The positive part \(\log^+|z-a|\) differs from \(\psi_\infty\) by a bounded continuous function.
This gives (3) with the stated error modes.
For \(P_n\) an affine transform of the normalized linear form \(X_n\), say \(P_n=A I+B'X_n\) with \(B'\ne0\), the function
\[
                 \log^+|A+B'z|-\log^+(|z|/R_0)
\]
is bounded continuous.
Choose \(R_0>\max(1,\|x\|)\) for the free normalized input \(x\) as in the affine theorem.
The second term integrates to zero in the free model.
With zero shift the coefficient assertion now follows from the weighted maximum estimate there.

<a id="tests"></a>
## Root size and the test equivalence

Write \(\rho(z)\) for the largest root modulus off \(D\), taking zero on \(D\).
For \(z\notin D\),
\[
       C_m^{-1}\max_j |e_j(z)|^{1/j}
           \le\rho(z)\le 2\max_j |e_j(z)|^{1/j}.
\]
The lower bound uses the elementary symmetric functions.
The upper bound is Fujiwara's estimate as stated in [Ştefănescu, Gerdt and Yevlakov, SGY09, p. 287, immediately after Theorem 8](https://www.mathnet.ru/eng/znsl3587), here with leading coefficient one.
We include the argument, using this citation only for attribution.
For a nonzero root larger than twice the maximum on the right before the factor two, the sum of the nonleading terms after division by the leading one has modulus at most \(\sum_{j=1}^m2^{-j}<1\).
This proves the upper bound including the case of all zero coefficients.
Thus near a finite pole in \(B\) the largest root modulus is comparable to \(|z-a|^{-\kappa_a}\), and near infinity to \(|z|^{\kappa_\infty}\) if infinity lies in \(B\).
On the remaining region away from these poles it is bounded, including near a redundant denominator zero without a coefficient pole.
For each row of the table it follows that
\[
      1+H(z)\ \asymp\ 1+\sum_{a\in B}\phi_a(z),\qquad
                 H(z)=\int G(|y|)\,dK(z)(y).                            \tag{4}
\]
Use \(G(\rho)/m\le H\le G(\rho)\), and increase the comparison constants if necessary at the finite set \(D\).

For clarity consider any nonnegative finite function \(J\) continuous off \(D\) with finite \(\nu\)-integral.
Its scalar integral convergence in the given mode is equivalent to negligibility of
\(\int(J-M)^+\,d\nu_n\)
in the iterated limit \(n\to\infty\) then \(M\to\infty\).
For almost-sure convergence take the pathwise upper limit first.
For probability use the upper limit of the probabilities of exceeding any fixed positive threshold.
For absolute mean of order \(r\) use the upper limit of the corresponding moments.
Indeed subtract the bounded truncation \(J\wedge M\), whose integral errors vanish in every mode, and use that the deterministic limiting tail tends to zero.
The same reasoning with indicator-weighted errors uses the indicator also on the finite-sample tail, since the weighted deterministic tail is bounded by the same unweighted one.

This negligibility transfers to any nonnegative function bounded by \(C(1+\sum_i J_i)\) for a fixed finite list with negligible tails, by subtracting \(C(1+\sum_i M)\) and taking positive parts.
Finiteness on the limiting side transfers as well.
Apply this twice to (4).
The continuous radial test \(G(|y|)\) gives necessity for every \(\phi_a\).
Conversely for a continuous test \(F\) in the class, the conditional integral \(\int F(y)\,dK(z)(y)\) is continuous off \(D\) and bounded in absolute value by \(C(1+H)\).
Apply the same argument to its positive and negative parts.
In the almost-sure case use only the original event of weak convergence and the finitely many scalar tail tests.
The truncation argument then works on that event for every such \(F\).

## Current assessment

[Selected decision](#decision-poles-reviewed)

## Assessment history

### Decision poles-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T22:15 |
| status | open |
| reason | Triangularization and rational elimination give the same root measure. Coefficient pole orders control its logarithm and power tests separately. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Matrix rational evaluation](#statement) | Drazin convention, scalar shifts, weak convergence and exact subsequences. |
| argument | [Two spectral formulas](#proof) | Scalar factorization in the affiliated class, free and finite substitutions and shift selection. |
| support | [Scalar correction and determinants](#offset) | Potential modes and recovery from coefficients at each pole. |
| support | [Unbounded tests](#growth) | Equivalence for all real positive exponents. |
| support | [Correction proof](#correction) | Circular means, entry versus coefficient poles and negative parts. |
| support | [Tail proof](#tests) | Root size comparison and convergence criteria. |
| dependency | [Independent Hermitian array model](../tasks/Yin_T_F0013_v2.md#input-model) | Input model for the applications. |
| dependency | [Scalar affine form](Yin_C_F0455_v1.md#statement) | Affine case without diagonal rate restrictions. |
| dependency | [Separate additive color](Yin_C_F0461_v1.md#statement) | Separate additive color and diagonal bound. |
| dependency | [Weak limit](Yin_C_F0461_v1.md#limits) | Weak convergence hypothesis for the nonlinear application. |
| dependency | [Original fixed-law hypotheses](Yin_C_F0186_v47.md#statement) | Fixed-law hypothesis for any scalar polynomial. |
| dependency | [Rational tiers of F0012](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Rational evaluation regimes. |
| dependency | [Weighted coefficient maximum](Yin_C_F0455_v1.md#test) | Coefficient recovery for the affine input. |
| dependency | [Free scalar result](Yin_C_F0385_v15.md#scalar) | Finiteness of the free determinant at all scalar shifts. |
| dependency | [Affiliated logarithm and Brown identities](Yin_C_F0394_v1.md#proof) | Brown representation and logarithmic class arithmetic with normalized traces. |
| dependency | [Fixed-law rational result](Yin_C_F0394_v3.md#statement) | Finite free log powers via the auxiliary fixed-law model. |
| dependency | [Word chain](Yin_C_F0385_v15.md#linearization) | Affine realization of the inverse of a shifted polynomial. |
| dependency | [Circular mean formula](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circular mean of the characteristic polynomial. |
| dependency | [Bounded centered kernel](Yin_C_F0393_v1.md#kernel) | Weak convergence with one scalar removed and bounds in all disk norms. |

### Decision poles-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T22:23 |
| status | proved |
| reason | The free determination by scalar factors and the Drazin convention yield identical kernel formulas. Independent inspection verifies the coefficient and root estimates for the distinct growth tests. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Matrix rational evaluation](#statement) | Drazin convention, scalar shifts, weak convergence and exact subsequences. |
| argument | [Two spectral formulas](#proof) | Scalar factorization in the affiliated class, free and finite substitutions and shift selection. |
| support | [Scalar correction and determinants](#offset) | Potential modes and recovery from coefficients at each pole. |
| support | [Unbounded tests](#growth) | Equivalence for all real positive exponents. |
| support | [Correction proof](#correction) | Circular means, entry versus coefficient poles and negative parts. |
| support | [Tail proof](#tests) | Root size comparison and convergence criteria. |
| dependency | [Independent Hermitian array model](../tasks/Yin_T_F0013_v2.md#input-model) | Input model for the applications. |
| dependency | [Scalar affine form](Yin_C_F0455_v1.md#statement) | Affine case without diagonal rate restrictions. |
| dependency | [Separate additive color](Yin_C_F0461_v1.md#statement) | Separate additive color and diagonal bound. |
| dependency | [Weak limit](Yin_C_F0461_v1.md#limits) | Weak convergence hypothesis for the nonlinear application. |
| dependency | [Original fixed-law hypotheses](Yin_C_F0186_v47.md#statement) | Fixed-law hypothesis for any scalar polynomial. |
| dependency | [Rational tiers of F0012](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Rational evaluation regimes. |
| dependency | [Weighted coefficient maximum](Yin_C_F0455_v1.md#test) | Coefficient recovery for the affine input. |
| dependency | [Free scalar result](Yin_C_F0385_v15.md#scalar) | Finiteness of the free determinant at all scalar shifts. |
| dependency | [Affiliated logarithm and Brown identities](Yin_C_F0394_v1.md#proof) | Brown representation and logarithmic class arithmetic with normalized traces. |
| dependency | [Fixed-law rational result](Yin_C_F0394_v3.md#statement) | Finite free log powers via the auxiliary fixed-law model. |
| dependency | [Word chain](Yin_C_F0385_v15.md#linearization) | Affine realization of the inverse of a shifted polynomial. |
| dependency | [Circular mean formula](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circular mean of the characteristic polynomial. |
| dependency | [Bounded centered kernel](Yin_C_F0393_v1.md#kernel) | Weak convergence with one scalar removed and bounds in all disk norms. |
| review | [Independent review](../audits/reviews/Yin_R_F0467_v1.md#finding) | All substitutions, moment and probability modes, determinant reduction, examples and identification of the upper root bound. |
