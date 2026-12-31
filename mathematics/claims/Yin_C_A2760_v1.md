---
author: Yin
---

# Uniform logarithmic asymptotics at every phase of a central free abelian factor

For A0006 v2 on S49, [C2757 v2](Yin_C_A2757_v2.md#finite-support-over-the-kernel) compresses a matrix in a restriction identity to the kernel of an expanding quotient.
For a direct product we can pass to that kernel by setting all the central labels equal to the identity.
This retains the matrix size and does not increase the sum of absolute coefficients.
In fact the cutoff logarithms at all phases agree up to the order of the small spectral mass.

## Statement

Let \(G=K\times\mathbb Z^n\), \(n\ge1\), with \(K\) any discrete group.
Take \(\alpha=(\gamma,T)\), where \(\gamma\) embeds \(K\) into itself with finite index \(p\), and \(T\) is an integer matrix with all eigenvalues of modulus greater than one.
Write \(m=|\det T|\), \(d=pm\).
Assume the restriction identity of C2756 (1),
\[
                       \Phi(A)\oplus I_r=L(D\oplus Q_q(A))R,          \tag{1}
\]
with \(q\ge d\).
Here \(A\in M_k(\mathbb ZG)\), \(\Phi\) is left multiplication in left coset coordinates for \(\alpha(G)\) followed by \(\alpha^{-1}\) on entries, and \(Q_q(A)\) has \(q\) alternating factors \(A,A^*\), ending in \(A\) on the right.
The block \(D\) is boundedly invertible and \(L,R\) are the products of shears, permutations and signed group diagonals specified there.

For \(z\in\mathbb T^n\) write \(X(z)\) for substitution of these phases for the standard central generators.
Use left convolution, regular probability trace summed over matrix diagonals and
\[
        F_X(t)=\mathrm t\mathbf1_{(0,e^{-t}]}(|X|),\qquad
        P_t(X)=\mathrm t\max\{\log|X|,-t\},\qquad
        \beta=\log d/\log q ,
\]
using \(-t\) on the kernel.
Write \(\mathcal P\) for the integral of the logarithm on strictly positive singular values.

Every \(A(z)\) is injective.
Every \(D(z)\) is boundedly invertible, with
\[
                        \mathcal P_K(D(z))=\mathcal P_G(D).
\]
As \(t\to\infty\),
\[
                \boxed{\quad
                \sup_{z\in\mathbb T^n}|P_t(A(z))-P_t(A)|
                                   =O(t^{-\beta}).\quad}              \tag{2}
\]
In particular C2756 (4) holds at each phase with the **same** periodic term and uniform error.
If \(A\) has no bounded inverse, then for all large \(t\) and every \(z\)
\[
                     c t^{-\beta}\le F_{A(z)}(t)\le C t^{-\beta}      \tag{3}
\]
for fixed \(0<c\le C<\infty\).
Thus in this case the integral matrix \(A(1,\ldots,1)\) over \(K\) already has logarithmic integral \(-\infty\).
This assertion requires the exact identity (1).

## Argument

### Laurent inverses

Write \(U_K,U_G\) for the affiliated rings.
By C2757 v2, the actual inverse of \(A\) has the form
\[
                              A^{-1}=\sum_{v\in F} z^v Z_v,            \tag{4}
\]
using a finite set \(F\subset\mathbb Z^n\), with entries of \(Z_v\) in \(U_K\).
Here \(z^v\) also denotes the corresponding formal central monomial.
The identities with \(A\) are Laurent identities by independence of the height coordinates, so after substitution at **every** phase they give the affiliated inverse of \(A(z)\).
In particular these matrices are injective.

Take the \(F\) and the compression \(B\) of C2757 v2.
In its (17) the column of all \(Z_v\) is \(B^{-1} C\), with \(\|C\|\le\|A\|\).
Substitute the numerical phase row in place of its \(J\).
This row still has norm \(\sqrt{|F|}\), so the argument for the first bound of C2757 v2 (5) now gives
\[
         F_{A(z)}(t)\le b_B(\sqrt{|F|}\,\|A\|e^{-t})
                             \le 2 |F| F_A(t/2-c_1)                  \tag{5}
\]
with a fixed constant \(c_1\) by the second bound there.
Here \(b_B(u)\) is the summed mass on \((0,u]\).
This proves the upper bound in (3) by C2756, also valid when \(A\) has a bounded inverse.

By inverting (1) in affiliated matrices, \(D^{-1}\) is a corner of
\[
                         R(\Phi(A^{-1})\oplus I_r)L .
\]
It too is a Laurent matrix over \(U_K\).
Indeed the finite coset expansion of C399 v4 puts the restriction of each \(Z_v\) along \(\gamma\) over \(U_K\), and the free abelian part acts by monomial matrices.
One can use product representatives, since any change of representatives is a permutation and diagonal group elements.
Because \(D^{-1}\) is bounded, all its Laurent coefficients are bounded.
For example, multiply the finite affiliated coefficient list by a common right affiliated unit over \(K\) making it bounded, chosen itself bounded as in C2757 v2.
Taking bounded Fourier coefficients gives the original bounded operator coefficients multiplied by this same unit on the right.
Cancelling identifies the affiliated list with the bounded coefficients.
Thus \(D(z)\) has a bounded inverse for all \(z\in(\mathbb C^\times)^n\), with a uniform bound on the unit torus.

### The logarithm of the invertible block

Fix every phase except one.
For an analytic invertible matrix \(D(z)\) the trace logarithm of its absolute value is harmonic in this variable on the punctured plane.
Indeed use \(\tfrac12\mathrm t\log(D^*D)\) and differentiate cyclically under the trace by the resolvent formula of C468.
Its complex derivative is \(\tfrac12\mathrm t(D^{-1} D')\), holomorphic there.
On \(z=\exp(s+i\theta)\) the function is \(O(1+|s|)\) in absolute value by the Laurent matrices for \(D\) and its inverse.
Its Fourier coefficient of any nonzero order \(j\) in \(\theta\) solves \(h''-j^2 h=0\) on the real line.
The growth bound forces it to vanish.
This proves constancy on the circle, and doing this for each coordinate gives constancy on the torus.
Its mean is \(\mathcal P_G(D)\) by Fourier decomposition, or first by equality of the Gram moments on averaging and then uniform polynomial approximation on the common spectral interval away from zero.

### A uniform Fourier bound for the cutoffs

Use probability Haar measure on the torus.
Put
\[
           p_t(z)=P_t(A(z)),\qquad \overline p_t=\int p_t(z)\,dz=P_t(A).
\]
The mean identity again follows from the Gram moments using the continuous floored logarithm.
We claim that for \(b\in\mathbb Z^n\setminus\{0\}\)
\[
                 |\widehat p_t(b)|\le C/\|b\|_\infty+C t^{-\beta}
                                   \qquad(t\text{ large}).            \tag{6}
\]
First replace \(p_t\) by \(\tfrac12\mathrm t\log(A(z)^* A(z)+e^{-2t}I)\).
The error on a singular value \(\lambda\) is nonnegative, at most \(\tfrac12\log 2\), and at most \(e^{-t}/2\) if \(\lambda>e^{-t/2}\).
By (5) and injectivity the change in function is \(O(t^{-\beta})\) uniformly.

Choose a coordinate in which \(|b_i|=\|b\|_\infty\), fixing the others.
Multiplying \(A\) by a scalar monomial makes it polynomial of some bounded degree \(l\) in this variable without changing the boundary values of the trace function.
Call the polynomial \(P\) and use
\[
           v(s,\theta)=\tfrac12\mathrm t\log(I+e^{2t}PP^*)
                       \quad\text{at }z_i=\exp(s+i\theta).
\]
At \(s=0\) this differs from the smoothed function by \(kt\), since the two Gram matrices have identical laws.
The function is smooth and satisfies \(g=v_{ss}+v_{\theta\theta}\ge0\), by the trace calculation of C468 for \(Y=e^t P\) and the analytic exponential substitution.
Also \(0\le v\le C_t+kl\max(s,0)\), uniformly in \(\theta\).
The circle average \(h_0(s)\) is convex with derivative between zero and \(kl\) by these growth bounds.
Thus the integral of the circle mean of \(g\) over all \(s\) is at most \(kl\).

For every nonzero angular order \(j\), the coefficient \(h_j(s)\) of \(v\) has at most linear growth and satisfies
\[
                       h_j''-j^2 h_j=g_j,\qquad
                   \int_{\mathbb R}|g_j(s)|\,ds\le kl .
\]
The bounded solution obtained by convolution with \(-e^{-|j||s|}/(2|j|)\) has the prescribed second derivative equation by the jump of its first derivative at zero.
It equals \(h_j\) since the homogeneous equation has no nonzero solution of at most linear growth on the whole line.
Hence \(|h_j(0)|\le kl/(2|j|)\).
Integration over the remaining phases and the smoothing error prove (6).

### Restriction and averaging

Write \(\varphi(z)^v=z^{Tv}\) for the dual torus endomorphism and set
\[
                        S f(w)=m^{-1}\sum_{\varphi(z)=w} f(z).
\]
Each fiber has \(m\) points by the lattice index.
For product representatives the restriction \(\Phi(A)(w)\) is unitarily equivalent to the sum of the \(m\) matrices \(\Phi_\gamma(A(z))\) for \(\varphi(z)=w\), where \(\Phi_\gamma\) restricts the \(K\)-coefficients.
Indeed in the abelian part each character extending \(w\) on \(T\mathbb Z^n\) gives the evaluation row on the coset representatives as a joint left eigenvector.
Distinct such rows are orthogonal since the ratios of the characters are nontrivial characters of the finite quotient.
Dividing by \(\sqrt m\) gives the unitary change.
An original change of group representatives also gives a unitary change at \(w\).
Restriction along \(\gamma\) multiplies the summed trace by \(p\).

Apply the floored logarithm at \(qt\) to (1) at \(w\).
The estimates C2756 (6) apply uniformly.
Indeed the specialized multipliers and their inverses have uniformly bounded norms and logarithm zero by their prescribed factors.
The block \(D(w)\) has a uniform gap, and (5) controls the tail of \(Q_q(A(w))\) at a bounded shift of \(qt\).
All constants for multiplication in C2756 (6) use only these bounds and the sizes.
Writing \(a=\mathcal P_G(D)\) gives
\[
                        d S p_{qt}(w)=a+q p_t(w)+O(t^{-\beta}).
\]
The mean of \(Sf\) is the mean of \(f\), and \(\widehat{Sf}(b)=\widehat f(T b)\) by the character formula.
For \(r_t=p_t-\overline p_t\), subtraction and iteration therefore yield
\[
           \big\|r_t-(d/q)^j S^j r_{q^j t}\big\|_\infty
                               \le C t^{-\beta}\qquad(j\ge1).        \tag{7}
\]
Indeed the successive errors are bounded by a constant times \(t^{-\beta}(d/q)^i q^{-i\beta}\), a summable geometric sequence.

For fixed large \(t\), every Fourier coefficient of the subtracted term in (7) tends to zero as \(j\to\infty\).
At frequency zero this holds by definition.
At nonzero \(b\) use (6), \(\|T^j b\|_\infty\to\infty\), and \(d/q\le1\).
Integrating (7) against any trigonometric polynomial and passing to the limit bounds its pairing with \(r_t\) by \(C t^{-\beta}\) times its \(L^1\)-norm.
Use the product of the one-dimensional Fejér kernels centered at any desired point.
These are nonnegative trigonometric polynomials of mass one concentrating there, by the formula \(N^{-1}|\sum_{j=0}^{N-1}e^{ij\theta}|^2\) in each variable.
Continuity of \(r_t\) by continuous functional calculus gives (2) everywhere.

If \(A\) has no bounded inverse, C2756 (2) gives
\[
           P_t(A)-P_{2t}(A)=\int_t^{2t}F_A(u)\,du\ge c' t^{1-\beta}
\]
with a fixed positive constant, including for \(\beta=1\).
By (2) at \(t\) and \(2t\), for large \(t\) the same lower bound with half the constant holds for \(A(z)\) uniformly.
Its difference is at most \(t F_{A(z)}(t)\).
This proves the remaining bound in (3).
Since \(\beta\le1\) the logarithmic integral diverges at every phase, in particular at the identity, where collecting coefficients preserves integrality and cannot increase their absolute sum.

## Current assessment

[Selected decision](#decision-reviewed-phase-asymptotics)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T14:51 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Injectivity, constant logarithm of the invertible block, agreement of cutoff logarithms to order of the tail and divergence at the original size at phase one in the stated case. |
| argument | [Argument](#argument) | Finite Laurent inverses, uniform spectral comparison, vanishing angular coefficients for the eliminated block, smoothing and Fourier estimates, transfer and summable errors. |
| dependency | [C2756](Yin_C_A2756_v1.md#decision-reviewed-restriction-law) | Identity and singular comparison, cutoff expansion (4) and product estimate (6). |
| dependency | [C2757 v2](Yin_C_A2757_v2.md#decision-reviewed-height-tails) | Finite inverse, compression formula (17) and two spectral inequalities (5). |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Restriction of affiliated matrices and the corresponding finite index trace factor. |
| dependency | [C468](Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Cyclic trace differentiation and the subharmonicity calculation for bounded analytic operator matrices. |

### Decision reviewed-phase-asymptotics

| Field | Value |
| --- | --- |
| date | 2026-12-31T14:55 |
| status | proved |
| reason | The independent review verifies Laurent specialization, the constant logarithm of the eliminated block, the uniform Fourier bound and the vanishing of the iterated remainder against fixed tests. The critical case and the specialization at the identity retain their stated scope. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Injectivity, constant logarithm of the invertible block, agreement of cutoff logarithms to order of the tail and divergence at the original size at phase one in the stated case. |
| argument | [Argument](#argument) | Finite Laurent inverses, uniform spectral comparison, vanishing angular coefficients for the eliminated block, smoothing and Fourier estimates, transfer and summable errors. |
| dependency | [C2756](Yin_C_A2756_v1.md#decision-reviewed-restriction-law) | Identity and singular comparison, cutoff expansion (4) and product estimate (6). |
| dependency | [C2757 v2](Yin_C_A2757_v2.md#decision-reviewed-height-tails) | Finite inverse, compression formula (17) and two spectral inequalities (5). |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Restriction of affiliated matrices and the corresponding finite index trace factor. |
| dependency | [C468](Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Cyclic trace differentiation and the subharmonicity calculation for bounded analytic operator matrices. |
| review | [R2746](../audits/reviews/Yin_R_A2746_v1.md#finding) | Full independent verification of the statement and argument, including every phase and the period in the critical case. |
