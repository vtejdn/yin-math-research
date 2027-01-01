---
author: Yin
---

# Finite conditional Brown laws over a central torus and the determinant sign

On 1 January 2027 UTC along [S49](../strategies/Yin_S_A0049.md#route) for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract), I tested the concentration near \(\lambda^D=z\) proposed by agent-S in a restriction to long cycles.
The relevant measure is the joint Brown measure of an integral matrix and a central unitary.
A priori even a finite conditional law could have varying weights.
Here the integrality of the central moments and their congruences force positive rational weights constant over entire algebraic families of roots.
The sign follows from the integer Laurent polynomials obtained by taking products over these roots.

## Statement

### Conditional law

Let \(G\) be any discrete group and fix a central subgroup \(Z\cong\mathbb Z^s\), with a chosen basis \(u=(u_1,\ldots,u_s)\), allowing \(s=0\).
Use the left regular representation, group trace summed on matrix diagonals \(\mathrm t\), and
\[
             R=\mathbb Z[z_1^{\pm1},\ldots,z_s^{\pm1}],\qquad
             K=\operatorname{Frac} R .
\]
Let \(X\in M_k(\mathbb ZG)\), \(k\ge1\).
Each central letter acts as a scalar matrix of order \(k\).
Take the joint Brown measure of \(X,u\), using the convention of [C1511](Yin_C_A1511_v1.md#statement) with the matrix trace scaled to mass \(k\).
Write it as
\[
              d\nu(\lambda,z)=d\mu_z(\lambda)\,dz ,
\]
where \(dz\) is Haar probability on \(\mathbb T^s\), so the conditional measures have mass \(k\).
Assume \(\mu_z\) has **finite support for almost every \(z\)**, with no bound assumed on its size.

There are distinct monic polynomials \(P_a\in R[y]\) of positive degree, irreducible over \(K\), and positive rational numbers \(w_a\) such that almost everywhere
\[
                   \mu_z=\sum_a w_a
                        \sum_{P_a(z,\lambda)=0}\delta_\lambda .       \tag{1}
\]
The list is finite and all the roots in it are distinct almost everywhere.
In particular \(\sum_a w_a\deg_y P_a=k\).
Thus the number of points is constant almost everywhere.

### Integral polynomials and rectangular matrices

For an \(h\) by \(l\) matrix \(F\) over \(R[y]\) put \(A=F(u,X)\), of size \(hk\) by \(lk\) over the group ring.
Let \(r_a\) be the rank of \(F\) over the field \(K[y]/(P_a)\).
Then
\[
 \operatorname{rk}_G A\ge r_F=\sum_a w_a(\deg_y P_a)r_a,\qquad
 \operatorname{rk}_G A=r_F\quad\Longrightarrow\quad
                    \mathcal P_G(A)\ge0.                            \tag{2}
\]
Use the regular dimension of the initial support and the logarithmic integral of positive singular values omitting the kernel.
Equality of ranks always holds for normal \(X\).
If \(F\) is square the **full** logarithm counting any kernel as \(-\infty\) is nonnegative when no \(P_a\) divides \(\det F\) over \(K\), and is \(-\infty\) otherwise.
A full logarithm of \(-\infty\) need not describe the omitted-zero logarithm.

In particular take \(s=1,\ F=y^D-z\), \(D\ge1\).
The full logarithm of \(X^D-uI_k\) is nonnegative unless \(y^D-z\) itself occurs in (1), in which case that logarithm is \(-\infty\).
Occurrence requires at least \(D\) conditional points almost everywhere.
For injective \(X^D-uI_k\) this gives a dichotomy between nonnegativity and individual divergence.

### A test for general inputs

Take any rectangular integral matrix \(B\) with \(k\) columns and put \(X=B^*B\).
Then \(\mu_z\) is its conditional Gram spectral law.
If it has finite support on even a set of positive Haar measure, (1) holds and
\[
                       \mathcal P_G(B)=\tfrac12\mathcal P_G(X)\ge0.    \tag{3}
\]
If also \(G\) is torsion-free then \(B\) has integer rank and \(\mathrm t\mathbf1_{(0,t]}(|B|)=O(t^\alpha)\) as \(t\downarrow0\) for some \(\alpha>0\) depending on the input.

Otherwise the compact sets \(S_z=\operatorname{supp}\mu_z\) are infinite almost everywhere, and their transfinite diameters satisfy
\[
       \int_{\mathbb T^s}\log\big(\operatorname{diam}S_z/4\big)\,dz
        \ \ge\ \int_{\mathbb T^s}\log\operatorname{cap}(S_z)\,dz
        \ \ge\ 0 .                                                   \tag{4}
\]
Here \(\operatorname{cap}(S)\) is the limit of the maximal product of pair distances over \(l\) points raised to \(2/(l(l-1))\).
The same alternative and bound (4) hold for any selfadjoint integral \(X\).
No torsion hypothesis is needed for the nonnegative logarithms in (2)–(3) or for (4).

## Argument

### Conditional trace moments

Use normalized trace on \(M_k(\mathcal N(G))\) for the probability version of the Brown formulas, multiplying the resulting integrals by \(k\).
The central marginal is \(k\,dz\) by the ordinary joint spectral law of the independent central letters.
The first coordinate is supported in the disk of radius \(\|X\|\).
Conditional measures can be taken simultaneously for all continuous functions on that disk.
For example take Radon–Nikodym derivatives over Haar measure for a countable dense rational vector space of real continuous tests containing the constants.
Off one null set, linearity, positivity, mass \(k\) and the uniform bound by \(k\) times the supremum norm give positive functionals extending continuously, hence measures.
Approximation gives the stated disintegration, also for Borel tests by monotone classes.

Put \(m_j(z)=\int\lambda^j\,d\mu_z\) for \(j\ge0\), so \(m_0=k\).
Taking Laurent monomials in \(u\) is allowed in C1511 since these unitaries have integral inverses.
The joint substitution and [bounded first moment in C927](Yin_C_A0927_v1.md#matrices-and-bounded-traces), as used for [C2426 (5)](Yin_C_A2426_v1.md#arithmetic-of-directional-moments), give
\[
             \int z^{-a}m_j(z)\,dz=\mathrm t(X^j u^{-a})
                                   \qquad(a\in\mathbb Z^s).
\]
Thus \(m_j\) is the Laurent polynomial obtained by summing the diagonal entries of \(X^j\) and retaining precisely the group labels in \(Z\).
In particular \(m_j\in R\).
All these identities may be taken off a common null set.

For each fixed \(j\) and every sufficiently large rational prime \(p\),
\[
                         m_{pj}\equiv m_j^p\pmod{pR}.                 \tag{5}
\]
This is the cyclic calculation of [C2057 (11)](Yin_C_A2057_v1.md#frobenius-congruences-for-the-laurent-polynomials) for central labels.
In the product of \(p\) copies of \(X^j\), rotate the closed index lists with their chosen group labels.
The product labels change by conjugation so any central product is unchanged.
Every orbit of size \(p\) cancels modulo \(p\).
On a fixed list one diagonal entry and one group label \(g\) are repeated.
For the finitely many labels of \(X^j\), large enough \(p\) ensures \(g^p\in Z\) implies \(g\in Z\) by considering their orders in \(G/Z\).
The remaining sum modulo \(p\) is the Frobenius power of \(m_j\).
This explains the order of quantifiers in (5).

### Recovering a polynomial with coefficients in the integer Laurent ring

There is some \(r\ge1\) for which a positive-measure set has exactly \(r\) distinct atoms and no other support.
For measurability, having at least \(r\) support points can be tested by positive mass in \(r\) disjoint members of a countable base.
The infinite matrix \((m_{i+j})_{i,j\ge0}\) has rank exactly \(r\) over \(K\).
In fact on the chosen set all minors of order \(r+1\) vanish, hence vanish identically, since a nonzero Laurent polynomial vanishes only on a Haar null set by induction in the variables.
For
\[
                H_l=(m_{i+j+l})_{0\le i,j<r}\qquad(l\ge0),
\]
the matrix \(H_0\) is invertible there, by the factorization
\[
        H_l=V\,\operatorname{diag}(b_i\lambda_i^l)\,V^{\mathsf T},
                  \qquad V_{ji}=\lambda_i^j .                        \tag{6}
\]
Here \(\lambda_i\) are the distinct points and \(b_i>0\) their masses.
The transpose need not be an adjoint.
For any finite support the same argument gives the size from the rank almost everywhere, so it is \(r\) almost everywhere under the finiteness hypothesis.
For a real law a finite-support set of positive measure alone suffices.
Indeed a singular leading Hankel matrix of order \(r+1\) for a positive measure on the real line gives a nonzero polynomial of degree at most \(r\) with zero squared integral.

In particular \(C=H_0^{-1}H_1\) has those \(r\) distinct eigenvalues almost everywhere and
\[
                                C^l=H_0^{-1}H_l                       \tag{7}
\]
as rational matrices for all \(l\ge0\), first on the chosen set by (6) and then by clearing denominators.
Its characteristic polynomial \(P\) is square-free over \(K\).
We claim \(P\in R[y]\).
Every entry of every power has denominator dividing \(\det H_0\) by (7).
Consequently at each irreducible of \(R\) the orders of the characteristic coefficients of all powers are bounded below independently of \(l\).
The ring is factorial by the polynomial Gauss lemma and localization.

For a fixed such order let \(e_j\) be the elementary symmetric coefficients of a matrix \(M\), with \(e_0=1\).
If the minimum order is negative, take the largest \(j\) attaining it.
From the coefficients of
\(\det(I+tM)\det(I-tM)=\det(I-t^2M^2)\),
\[
                  e_j(M^2)=e_j(M)^2+
                        2\sum_{a\ge1}(-1)^a e_{j-a}(M)e_{j+a}(M),
\]
using zero outside the coefficient range.
Every term in the sum has order strictly larger than twice the minimum.
The new minimum is therefore exactly twice the old one.
Iteration from \(C\) contradicts the uniform lower bound for its powers.
All orders are nonnegative, giving the claim.
Gauss's lemma also puts every monic irreducible factor \(P_a\) over \(K\) in \(R[y]\).

### Rational and constant weights

There is a unique \(w\in K[y]\) of degree below \(r\) satisfying
\[
                    \operatorname{Tr}\big(w(C)C^j\big)=m_j
                                      \qquad(0\le j<r),              \tag{8}
\]
where \(\operatorname{Tr}\) is the ordinary matrix trace of order \(r\).
The system for its coefficients has matrix \((\operatorname{Tr}C^{i+j})\), invertible by (6) with weights one and distinct roots.
On the finite fibers \(w(\lambda_i)=b_i\) by Vandermonde inversion.
Consequently (8) holds over \(K\) for **every** \(j\ge0\), by the same clearing of denominators as for (7).
Only denominators from \(C,w\) are used, though their powers may increase.

We adapt the [two Vandermonde comparisons and prime splitting argument of C2057](Yin_C_A2057_v1.md#frobenius-congruences-for-the-laurent-polynomials) to algebraic functions of the torus coordinates.
Reduce the rational-function identities at a sufficiently large prime \(p\) into \(\mathbb F_p(z_1,\ldots,z_s)\).
We can preserve nonvanishing of the fixed denominators, the discriminant of \(P\) and any other fixed finite list of nonzero polynomials by excluding finitely many primes.
Thus (8) at all indices reduces using those same denominators.
In a splitting field write \(\alpha_1,\ldots,\alpha_r\) for the distinct reduced eigenvalues.
Using (5) for just the initial \(r\) indices gives
\[
      \sum_{i=1}^r\big(w(\alpha_i)-w(\alpha_i)^p\big)(\alpha_i^p)^j=0
                                    \qquad(0\le j<r).
\]
The powers \(\alpha_i^p\) are distinct, also if one is zero.
Thus \(w(\alpha_i)^p=w(\alpha_i)\) and these reduced values all belong to \(\mathbb F_p\).

The characteristic polynomial \(Q\) of \(w(C)\) therefore has coefficients reducing to constants for every sufficiently large \(p\).
Each coefficient already belongs to \(\mathbb Q\).
Otherwise a nonzero minor of order two of its numerator and denominator coefficient rows would stay nonzero for all large \(p\).
Every irreducible factor of \(Q\) over \(\mathbb Q\) splits completely modulo all sufficiently large primes.
Indeed \(Q\) does, and we may clear denominators and exclude the discriminants of the individual factors.
The [integer ideal count in C2057](Yin_C_A2057_v1.md#frobenius-congruences-for-the-laurent-polynomials) now gives degree one for each such factor.
Its input is a monic minimal polynomial of an algebraic integer splitting into distinct linear factors for all large primes, which applies after multiplying a chosen root by a common denominator.
This uses the counting argument there, including its attribution to Burger and Valette.

It follows that the values \(w(\lambda_i)\) are rational constants, and for all roots of any one \(P_a\) they are the same.
Indeed a value at one abstract root is rational and the others are its images under the \(K\)-embeddings of the simple extension.
Equivalently \(P_a\) divides \(w-w_a\) over \(K\), so the assertion holds at all specializations off a null set.
The values are positive since they give the actual masses.
This proves (1).

For comparison, [Beukers, Houben and Straub, Theorem 8.1](../literature/pdf/BHS18--author.pdf#page=18) state and prove a result of Minton for a rational generating function over \(\mathbb Q\), relating prime congruences to rational linear combinations of logarithmic derivatives with a factor of the series variable.
Their partial fraction argument is related to the calculation above.
Here the coefficients lie in a Laurent ring, the roots need not be constant times monomials, and the exceptional primes in (5) may depend on \(j\).
No classification of multivariate Gauss congruences is assumed.

### Products over the roots

For each \(a\), choose a minor \(D_a(z,y)\) of order \(r_a\) nonzero modulo \(P_a\), taking \(1\) at rank zero.
All larger minors vanish on every root of that factor almost everywhere by divisibility and specialization.
The product
\[
                    L_a(z)=\prod_{P_a(z,\lambda)=0} D_a(z,\lambda)
\]
is a nonzero member of \(R\).
Indeed it is the determinant of multiplication by \(D_a\) in the basis \(1,y,\ldots,y^{\deg_y P_a-1}\) modulo the monic \(P_a\).
This gives integral Laurent coefficients, and nonvanishing follows from invertibility over the field.
Thus the chosen minor is nonzero on each such root almost everywhere and each rank there equals \(r_a\).

Use the [Laurent polynomial logarithm and minor estimate of C2426](Yin_C_A2426_v1.md#logarithms-on-the-translates).
In particular \(\int\log|L_a(z)|\,dz\) is finite and nonnegative by successively taking leading coefficients in the one-variable circle formula.
The product of positive singular values of \(F(z,\lambda)\) dominates the modulus of the chosen minor.
All the quantities inside the logarithms are bounded above on the joint support.
Hence the integral of the logarithm of that product over \(\nu\) is bounded below by
\[
                              \sum_a w_a\int\log|L_a(z)|\,dz\ge0 .
\]
Apply C1511 (2), rescaling by \(k\) as for the moments, to obtain (2).
For normal \(X\) the tuple is commuting normal, so joint spectral calculus identifies its matrix rank with the integrated ordinary rank.
For a square matrix C1511 (1) gives the full logarithm by integrating the logarithm of its determinant modulus.
A factor dividing \(\det F\) contributes positive measure of zeros, and otherwise the same products over roots give the claimed sign.
For \(y^D-z\) use irreducibility over \(\mathbb Q(z)\) by Eisenstein at \(z\) in \(\mathbb Q[z]\).

### General inputs and transfinite diameter

For \(X=B^*B\) the equality in (3) follows by spectral calculus and the sign follows by taking \(F=y\).
If \(G\) is torsion-free, (1) gives \(P(u,X)=0\) by joint spectral calculus.
The relative inverse \(X^\dagger\) then has entries in \((\operatorname{Frac}\mathbb CZ)\mathbb CG\).
Indeed over \(K\) interpolate a polynomial taking value \(1/y\) modulo each factor different from \(y\) and zero modulo \(y\) if that factor occurs.
Use the Chinese remainder identity for the distinct factors, and specialize outside the zeros of the finitely many central denominators.
This gives the relative inverse as an affiliated operator by the pointwise spectral formula.
Consequently \(B^\dagger=X^\dagger B^*\) has entries of the same form.
Apply [C2049 (2) and the relative inverse test](Yin_C_A2049_v1.md#statement) with just the central subgroup, requiring no other virtually abelian cosets.
This gives the rank and power assertions.

Suppose now that \(X\) is selfadjoint and the conditional support is infinite almost everywhere.
Put \(V_l(S)=\max_{x_1,\ldots,x_l\in S}\prod_{i<j}|x_i-x_j|\).
As in [C2191](Yin_C_A2191_v1.md#leading-coefficients-in-the-group-ring), \(V_l^{2/(l(l-1))}\) decreases for \(l\ge2\) by deleting each point in turn.
These quantities are measurable on the fibers, since each maximum is the essential supremum for the product of the fiber measures.
They are bounded above by a common constant from the norm.
The leading moment determinant \(D_l=\det(m_{i+j})_{0\le i,j<l}\) is an integer Laurent polynomial positive almost everywhere.
By the [Vandermonde integral in C2191](Yin_C_A2191_v1.md#leading-coefficients-in-the-group-ring),
\[
             D_l(z)=\frac{1}{l!}\int\prod_{i<j}|x_i-x_j|^2
                                    \,d\mu_z^{\otimes l}
                      \le\frac{k^l}{l!}V_l(S_z)^2 .
\]
The determinant identity also follows by expanding the two alternants and permuting the integration variables.
Integrate its logarithm, using \(\int\log D_l\ge0\) as before, and divide by \(l(l-1)\).
The term \(\log(k^l/l!)/(l(l-1))\) tends to zero.
Monotone convergence after subtracting from a common upper bound gives \(\int\log\operatorname{cap}(S_z)\ge0\).

For an interval of length \(d>0\) centered at \(b\), the polynomial
\[
       (d/4)^j\, C_j\big(4(y-b)/d\big),\qquad C_j(2\cos v)=2\cos(jv)
\]
is monic of degree \(j\ge1\) by the cosine recurrence and has modulus at most \(2(d/4)^j\) on the interval.
Replace the monomial columns of the Vandermonde determinant by these columns, keeping the initial constant.
The determinant is unchanged, and expansion bounds its modulus by \(l!\,2^{l-1}(d/4)^{l(l-1)/2}\).
Taking the indicated powers and the limit gives \(\operatorname{cap}(S)\le d/4\) for any such subset, proving (4).

The bound (4) concerns the support of the conditional law.
It does not bound the mass the law may place near zero when the support is large.
The sign result needs neither equal conditional weights as in [C2181](Yin_C_A2181_v1.md#conditional-moments) nor a prescribed rational parametrization of individual spectral points.

## Current assessment

[Selected decision](#decision-reviewed-conditional-weights)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T13:26 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Algebraic decomposition of finite conditional laws, integer-matrix sign at equal rank, central powers, Gram application and the averaged transfinite diameter bound. |
| argument | [Argument](#argument) | Laurent moments, bounded denominators of the recurrence, reduction and weights, minor products, spectral calculus and Vandermonde estimates. |
| dependency | [C1511](Yin_C_A1511_v1.md#decision-reviewed-matrix-substitution) | Joint Brown measure, scalar substitutions, the determinant and rectangular comparison with the integrated rank. |
| dependency | [C927](Yin_C_A0927_v1.md#decision-reviewed-power-locality) | First moment of the bounded substitutions. |
| dependency | [C2057](Yin_C_A2057_v1.md#decision-reviewed-centralizer-weights) | Cyclic Frobenius calculation for central labels and the integer ideal count for the rationality of constant roots. |
| dependency | [C2426](Yin_C_A2426_v1.md#decision-reviewed-torus-laws) | Moment conventions, logarithmic integral of nonzero integer Laurent polynomials and the comparison using a maximal minor. |
| dependency | [C2049](Yin_C_A2049_v1.md#decision-reviewed-virtually-abelian-entries) | Torsion-free rank and power estimates from a relative inverse over the central localization. |
| dependency | [C2191](Yin_C_A2191_v1.md#decision-reviewed-branch-length) | Transfinite diameter and the Vandermonde integral. |
| support | [C2181](Yin_C_A2181_v1.md#decision-reviewed-conditional-laws) | Comparison with finite conditional laws with prescribed multiplicities. |
| support | [BHS18](../literature/pdf/BHS18--author.pdf#page=18) | Theorem 8.1 and its partial fraction proof of the univariate result attributed to Minton, for comparison. |

### Decision reviewed-conditional-weights

| Field | Value |
| --- | --- |
| date | 2027-01-01T13:36 |
| status | proved |
| reason | The independent review verifies recovery over the Laurent field, rational weights, the rank qualification and the averaged transfinite diameter bound. The latter does not estimate the mass near zero. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Algebraic decomposition of finite conditional laws, integer-matrix sign at equal rank, central powers, Gram application and the averaged transfinite diameter bound. |
| argument | [Argument](#argument) | Laurent moments, bounded denominators of the recurrence, reduction and weights, minor products, spectral calculus and Vandermonde estimates. |
| dependency | [C1511](Yin_C_A1511_v1.md#decision-reviewed-matrix-substitution) | Joint Brown measure, scalar substitutions, the determinant and rectangular comparison with the integrated rank. |
| dependency | [C927](Yin_C_A0927_v1.md#decision-reviewed-power-locality) | First moment of the bounded substitutions. |
| dependency | [C2057](Yin_C_A2057_v1.md#decision-reviewed-centralizer-weights) | Cyclic Frobenius calculation for central labels and the integer ideal count for the rationality of constant roots. |
| dependency | [C2426](Yin_C_A2426_v1.md#decision-reviewed-torus-laws) | Moment conventions, logarithmic integral of nonzero integer Laurent polynomials and the comparison using a maximal minor. |
| dependency | [C2049](Yin_C_A2049_v1.md#decision-reviewed-virtually-abelian-entries) | Torsion-free rank and power estimates from a relative inverse over the central localization. |
| dependency | [C2191](Yin_C_A2191_v1.md#decision-reviewed-branch-length) | Transfinite diameter and the Vandermonde integral. |
| support | [C2181](Yin_C_A2181_v1.md#decision-reviewed-conditional-laws) | Comparison with finite conditional laws with prescribed multiplicities. |
| support | [BHS18](../literature/pdf/BHS18--author.pdf#page=18) | Theorem 8.1 and its partial fraction proof of the univariate result attributed to Minton, for comparison. |
| review | [R2906](../audits/reviews/Yin_R_A2906_v1.md#finding) | Independent review of all four statements, the entire proof and applicability of the cited results. |
