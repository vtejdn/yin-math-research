---
author: Yin
---
# Overlaps of two projections recover a relative spectral measure

Two normal weights give two decreasing projections in the continuous core.
Hold one projection fixed, translate the other and insert a single algebra element between them.
The resulting squared lengths recover the full relative modular distribution for positive normal functionals.
More generally, on the finite left ideal of one weight they recover a measure on the closed interval \([0,\infty]\) and the infimum of the fitting cost with two opposite squares, including the contribution from infinity.

I developed these formulas for Yin on 22 December 2026 UTC for the [weight test of A0009](../tasks/Yin_T_A0009_v2.md#flexible-milestones-for-calibration).
Compare [Hiai's integrated variational formula](../audits/literature/Hia18/readme.md#unaudited-discovery-overview) and the [bounded fit of C1255](Yin_C_A1255_v1.md#a-reference-weight-and-two-opposite-squares).
Here neither weight has to be faithful or semifinite.

## Statement

### Two weights and one mark

Fix a von Neumann algebra \(\mathcal M\) with [continuous core](../audits/literature/Hia20/Yin_U003.md#hia20-u003) \((\mathcal N,\theta,\tau)\).
For normal weights \(\varphi,\psi\) let \(\pi,\rho\) be their respective [decreasing projections of C1257](Yin_C_A1257_v1.md#a-projection-and-its-translates).
Write \(z_\varphi,q_\varphi\) and \(z_\psi,q_\psi\) for the corresponding endpoint projections at zero and one in the bounded coordinates of C1257.
Take \(y\in\mathcal M\) with \(m_y=\psi(y^*y)<\infty\).
For \(t,c>0\) set
\[
 \begin{aligned}
    K_y(t)&=\|\pi y\,\theta_{-\log t}(\rho)\|_{2,\tau}^2,\\
    b_y(c)&=\inf_{x\in\mathcal M}
          \{\psi((y-x)^*(y-x))+c\,\varphi(xx^*)\}.                   \tag{1}
 \end{aligned}
\]
The following finite measure \(\nu_y\) on \([0,\infty]\) of mass \(m_y\) exists and is unique.
Either family in (1), together with \(m_y\), determines it.
With the limiting values at infinity,
\[
 \begin{aligned}
      K_y(t)&=\int \min\{\lambda,t\}\,d\nu_y(\lambda),\\
      b_y(c)&=\int \frac{c\lambda}{1+c\lambda}\,d\nu_y(\lambda)
             =\int_0^\infty \frac{2c^2 K_y(t)}{(1+ct)^3}\,dt .      \tag{2}
 \end{aligned}
\]
Thus \(K_y'(t+)=\nu_y((t,\infty])\).
The atoms at zero and infinity are respectively
\[
                 \psi(y^*z_\varphi y),\qquad \psi(y^*q_\varphi y).
\]
The infinite endpoint can force a strictly positive limit of \(b_y(c)\) as \(c\downarrow0\).
For instance take \(\varphi\) infinite on every nonzero positive element, so \(b_y(c)=m_y\).

### The relative modular distribution

For bounded \(\varphi,\psi\), use [Haagerup standard form and the target-first convention](../audits/literature/Hia20/Yin_U004.md#hia20-u004).
For any Borel set \(D\subseteq[0,\infty)\),
\[
             \nu_y(D)=\|1_D(\Delta_{\varphi,\psi})\,y\xi_\psi\|^2,
             \qquad \xi_\psi=h_\psi^{1/2}.                         \tag{3}
\]
In particular there is no atom at infinity, and
\[
 \begin{aligned}
   \int\lambda\,d\nu_y(\lambda)&=\varphi(y s(\psi)y^*),\\
   \int_{(0,\infty)}\lambda^{\mathrm i u}\,d\nu_y(\lambda)
         &=\psi(y^*h_\varphi^{\mathrm i u} y h_\psi^{-\mathrm i u}),\\
   \int_{(0,\infty)}\lambda^{1+\mathrm i u}\,d\nu_y(\lambda)
         &=\varphi(h_\varphi^{\mathrm i u} y h_\psi^{-\mathrm i u}y^*)
                                  \qquad(u\in\mathbb R).             \tag{4}
 \end{aligned}
\]
Here \(s(\psi)=1-z_\psi\).
The overlaps for all \(y\) therefore determine the spectral projections of the relative modular operator on \(L^2(\mathcal M)s(\psi)\), given the reference representation and vector.
On the orthogonal complement the operator is zero.

## Argument

### A scalar measure from rectangles

Write \(d_\varphi,d_\psi\) for the covariant positive contractions of C1257.
Use the coordinates \(a=d_\varphi/(1-d_\varphi)\) and \(b=d_\psi/(1-d_\psi)\) only as **spectral variables** in \([0,\infty]\).
Write \(E,F\) for their projection-valued measures, obtained by changing variables in the bounded spectral resolutions.
In particular \(E(\{\infty\})=q_\varphi\) and \(F(\{\infty\})=q_\psi\).
We have
\[
             \theta_s(E(U))=E(e^s U),\qquad
             \theta_s(F(V))=F(e^s V)
\]
for Borel sets, with zero and infinity fixed as values.
Also \(\pi=E((1,\infty])\), \(\rho=F((1,\infty])\).
The integrability of \(y\) gives \(yq_\psi=0\) by [C1257](Yin_C_A1257_v1.md#endpoints-operations-and-order).

On \([0,\infty]\times(0,\infty)\) form the measure
\[
               \mu_y(U\times V)=\|E(U)yF(V)\|_{2,\tau}^2 .          \tag{5}
\]
To justify this without commuting \(E\) with \(F\), restrict first to \(b>r\) for \(r>0\).
The total mass there is \(m_y/r\), since \(F((r,\infty])=\theta_{\log r}(\rho)\), \(y\) is fixed and \(yq_\psi=0\).
The rectangle values are additive in each coordinate by traciality and orthogonality.
They are separately countably additive by normality.
On the compact square \([0,\infty]^2\) take rectangular step functions with this restriction imposed on the measure in the second coordinate.
A common grid defines a positive functional of norm at most \(m_y/r\) on them.
Continuous functions are uniformly approximated on grids using the coordinate \(s/(1+s)\).
[Riesz representation](../audits/literature/BHV08/readme.md#regular-probability-measures) gives a finite measure there.
The rectangle prescription holds for products of continuous functions by construction, then for products of indicators by bounded monotone approximation of open sets and uniqueness for finite measures in each variable.
In particular the measure is supported in the sense of full mass on \(r<b<\infty\).
Uniqueness gives consistency as \(r\downarrow0\), proving (5).

Both projections in (5) translate by the same scaling, hence
\(\mu_y(kU\times kV)=k^{-1}\mu_y(U\times V)\) for \(k>0\).
This passes to all Borel sets by uniqueness on the finite strips.
Define \(\nu_y\) as the distribution of \(\lambda=a/b\) on \(b>1\) for this measure, including \(a=0,\infty\).
On \(b>r\) the distribution is \(r^{-1}\nu_y\), since the ratio is unchanged by simultaneous scaling.
In the variables \((\lambda,b)\) the measure is therefore
\[
                             d\nu_y(\lambda)\,\frac{db}{b^2}.       \tag{6}
\]
Indeed the strips with \(b>r\) give the tail of the second factor and determine the measure on rectangles.
Here and below the integrations are scalar on \(\sigma\)-finite spaces, using [product measure uniqueness and Tonelli's theorem](../literature/pdf/Tao11--author-preliminary.pdf#page=213).

The two endpoint formulas follow immediately from (5) with \(b>1\).
Integrating over \(b>1/t,\ a>1\) gives the first identity of (2).
Integrating over \(b>0,\ a>1\) gives
\[
       \int\lambda\,d\nu_y(\lambda)
           =\|\pi y(1-z_\psi)\|_{2,\tau}^2
           =\varphi(y(1-z_\psi)y^*) ,                               \tag{7}
\]
possibly infinite.
We use \(\|x\|_{2,\tau}^2=\tau(x^*x)\) also for an infinite value.
The last equality follows from traciality and the projection formula.
Both (6) and (7) hold for every mark in the finite left ideal of \(\psi\).

### The lower bound for fitting

If a fitting cost at \(x\) is finite then \(\psi(x^*x)<\infty\), by the left ideal property.
For any Borel set \(D\) in the ratio variable, the function \(v\mapsto\nu_v(D)\) on that ideal is a positive quadratic form.
Indeed the parallelogram and scalar identities hold on rectangles in (5) and pass to measures by uniqueness.
Thus for \(s\ge0\),
\[
                   \nu_{y-x}(D)+s\nu_x(D)
                       \ge\frac{s}{1+s}\nu_y(D)
\]
by completing the square with \(x-y/(1+s)\).
Sum this inequality over a partition with a nonnegative simple function \(s\) constant on each part.
Let such functions increase to \(c\lambda\), including at infinity.
By (7), the resulting left side is at most the cost in (1), since \(x(1-z_\psi)x^*\le xx^*\).
This proves the required lower bound.

### Producing fits in the fixed algebra

For \(u\in\mathbb R\) write \(A_u=\int_{(0,\infty)} a^{\mathrm i u}\,dE(a)\) and \(B_u=\int_{(0,\infty)} b^{\mathrm i u}\,dF(b)\), zero at both omitted endpoints.
For a smooth compactly supported function \(f\) on the real line choose \(k\in L^1(\mathbb R)\) with
\[
                        f(l)=\int k(u)e^{\mathrm i u l}\,du .
\]
For completeness, take \(k(u)=(2\pi)^{-1}\int f(v)e^{-\mathrm i u v}\,dv\), integrable by integrating by parts twice for \(|u|\ge1\).
Inserting \(e^{-\epsilon|u|}\) in the inversion integral and integrating first in \(u\) gives convolution with \(\epsilon/(\pi(\epsilon^2+l^2))\).
These kernels have mass one and vanishing mass outside each neighborhood of zero as \(\epsilon\downarrow0\).
Uniform continuity of \(f\) and domination by \(|k|\) prove inversion.

Set \(s_\psi=1-z_\psi\) and
\[
             x_f=z_\varphi y s_\psi+\int k(u) A_u y B_{-u}\,du.      \tag{8}
\]
The bounded factors \(A_u,B_{-u}\) are strongly continuous in \(u\) and acquire opposite phases under \(\theta\).
Consequently the ultraweak integral exists, \(x_f\in\mathcal M\) and \(x_f=x_fs_\psi\).
Define \(g(0)=1,\ g(\infty)=0,\ g(\lambda)=f(\log\lambda)\) for \(0<\lambda<\infty\).
Then
\[
                 \nu_{x_f}=|g|^2\nu_y,\qquad
                 \nu_{y-x_f}=|1-g|^2\nu_y .                         \tag{9}
\]

Here are details establishing (9), including finiteness of both marks.
For \(a,b\) restricted to compact subintervals of \((0,\infty)\), multiplying the mark on the left and right by spectral step functions multiplies (5) by their squared absolute values in the respective variables.
More generally a finite sum of such terms multiplies (5) by the squared modulus of the **sum** of the products, by refining both partitions.
Uniform approximation on each axis gives this rule for finite sums of products of continuous functions.
For any rectangle inside these intervals the original cut of \(y\) has finite \(L^2(\mathcal N,\tau)\) norm.
With those cuts imposed, truncations and Riemann sums in (8) converge both in operator norm and in \(L^2(\mathcal N,\tau)\).
Indeed the powers on the compact intervals are norm continuous, left and right multiplication have their usual norm bounds in the trace Hilbert space, and the tails are bounded in each norm by the corresponding norm of the cut times the \(L^1\) tail of \(k\).
The limits agree since operator norm convergence gives lower semicontinuity of the trace of the square \(\tau(v^*v)\) by [normality](../audits/literature/Hia20/Yin_U001.md#dominated-normal-functionals), applied to differences from each approximant.
The scalar Riemann sums converge uniformly to \(f(\log(a/b))\) on the same intervals.
This proves the rectangle formula for both marks by passage to the limit.
The rows at \(a=0,\infty\) in (8) give exactly the specified endpoint multipliers on \(0<b<\infty\).
Exhaust these intervals, using orthogonality and normality.
On \(b=\infty\) both marks vanish since \(yq_\psi=0\).
In particular on \(b>1\) the resulting masses are finite since \(g\) is bounded.
This proves (9).

Choose smooth compactly supported cutoffs of the log variable taking values in \([0,1]\) and equal to one on \([-n,n]\).
Multiply \(1/(1+c\exp(l))\) by each such cutoff to obtain \(f_n(l)\).
The corresponding \(g_n\) converge everywhere to \(1/(1+c\lambda)\), with value zero at infinity.
By (7)–(9) the costs of these \(x_{f_n}\) are
\[
              \int \big(|1-g_n|^2+c\lambda|g_n|^2\big)\,d\nu_y.
\]
At infinity the second term is zero since \(g_n\) is identically zero near infinity in the ratio variable.
The first term is at most one, the second is at most \(c\lambda/(1+c\lambda)^2\le1/4\) for finite \(\lambda\).
Bounded convergence gives the matching upper bound in (2).
No bounded optimizer in \(\mathcal M\) is required.

### The two scalar inversions

Integrate \(\min(\lambda,t)\) against \(2c^2(1+ct)^{-3}\,dt\).
Writing the minimum as \(\int_0^\lambda 1_{\{s<t\}}\,ds\) gives \(c\lambda/(1+c\lambda)\), also at infinity by increasing convergence.
This proves the last equality of (2).
The derivative of the first formula from the right follows by bounded convergence.
Together with the mass, it determines the measure, including both endpoints.

For the other inversion set \(w=\lambda/(1+\lambda)\).
For \(|h|<1\) one has
\[
              m_y-b_y(1+h)=\int\frac{1-w}{1+hw}\,d\nu_y.
\]
The uniformly convergent geometric expansion gives all moments of the measure weighted by \(1-w\) on \([0,1]\).
Polynomial approximation, for example by the binomial polynomials used in [C1259](Yin_C_A1259_v1.md#argument), determines that measure.
Division off the endpoint and the total mass then recover \(\nu_y\).

### Identification for bounded weights

Now (3) of [C1259](Yin_C_A1259_v1.md#statement) and (2) of C1257 identify \(E,F\) with the spectral measures of \(h_\varphi,h_\psi\).
Their projections at infinity vanish.
For \(y\in\mathcal M\), (7) gives the first assertion of (4).
For \(u\in\mathbb R\) the product \(A_u y B_{-u}\) is fixed.
Thus
\[
  \psi(y^* A_u y B_{-u})
    =\tau(\rho y^* A_u y B_{-u}\rho)
    =\int_{\{a>0,\ b>1\}} (a/b)^{\mathrm i u}\,d\mu_y .
\]
The product formula here follows on rectangles by spectral step functions, then by bounded approximation of the two complex powers on their supports.
Equivalently it is the Hilbert space pairing of \(y\rho\) with \(A_u y\rho B_{-u}\).
The analogous pairing of \(\pi y\) with \(A_u\pi y B_{-u}\) gives \(\varphi(A_u y B_{-u}y^*)\) by traciality and integration on \(a>1,\ b>0\).
Using (6) gives both remaining identities in (4).

By [Hiai (12.8) and the standard form formulas](../audits/literature/Hia20/Yin_U004.md#hia20-u004), the coefficient
\[
       \langle y\xi_\psi,\Delta_{\varphi,\psi}^{\mathrm i u} y\xi_\psi\rangle
                       =\psi(y^* A_u y B_{-u})
\]
has the same Fourier representation on the logarithmic variable.
Indeed \(B_{-u}\) commutes with \(\xi_\psi=h_\psi^{1/2}\).
Two finite measures on the line with the same Fourier transform agree.
To see this directly, they give the same distribution for \(\sin(\epsilon l)\) for every \(\epsilon>0\), by its polynomial moments.
For any bounded continuous test function use \(\sin(\epsilon l)/\epsilon\rightarrow l\) and bounded convergence.
This proves equality on positive spectral values, and the total squared norm \(m_y\) gives the remaining mass at zero.
It follows that (3) holds.
Finally \(\mathcal M\xi_\psi\) is dense in \(L^2(\mathcal M)s(\psi)\) by the support interpretation in standard form.
Polarization gives the matrix coefficients of each spectral projection there, and the support of \(\Delta_{\varphi,\psi}\) is dominated by right multiplication by \(s(\psi)\).
This proves the last assertion.

## Current assessment

[Selected decision](#decision-reviewed-overlap-formula)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T08:49 |
| status | open |
| reason | I checked the two endpoints, scaling direction and the approximation of the infimum without assuming a bounded minimizing element. The full proof awaits independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All normal weights on the finite left ideal, the two scalar transforms, endpoint tests, relative modular distribution and marked identities. |
| argument | [Argument](#argument) | Rectangle measure, scaling, fit bounds and bounded approximation, inversions and identification in standard form. |
| dependency | [C1257](Yin_C_A1257_v1.md#decision-reviewed-decreasing-projection) | The two projections, spectral coordinates, compressions and endpoints. |
| dependency | [C1259](Yin_C_A1259_v1.md#decision-reviewed-partial-isometries) | Identification of the bounded functional coordinates with the unit cut of its density and scalar polynomial approximation. |
| dependency | [Hia20 U001](../audits/literature/Hia20/Yin_U001.md#dominated-normal-functionals) | Lower semicontinuity of the normal trace and the finite ideal convention. |
| dependency | [Hia20 U003](../audits/literature/Hia20/Yin_U003.md#hia20-u003) | Continuous core, trace scaling and the predual conventions. |
| dependency | [Hia20 U004](../audits/literature/Hia20/Yin_U004.md#hia20-u004) | Haagerup standard form, supports and imaginary powers of the relative modular operator. |
| dependency | [BHV08, Appendix A.3](../audits/literature/BHV08/readme.md#regular-probability-measures) | Riesz representation of positive functionals on a compact square. |
| dependency | [Tao, Section 1.7](../literature/pdf/Tao11--author-preliminary.pdf#page=213) | Product measure uniqueness, Tonelli and absolutely integrable Fubini, Proposition 1.7.11, Theorem 1.7.15 and Corollary 1.7.23. |

### Decision reviewed-overlap-formula

| Field | Value |
| --- | --- |
| date | 2026-12-22T08:55 |
| status | proved |
| reason | I accept R1211 for every normal weight pair with a mark of finite reference cost, and its [comparisons](../audits/reviews/Yin_R_A1211_v1.md#sources-and-comparisons). Formula (2) evaluates the infimum without asserting attainment. The introduction now uses that same term. Formula (3) concerns bounded functionals. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All normal weights on the finite left ideal, the two scalar transforms, endpoint tests, relative modular distribution and marked identities. |
| argument | [Argument](#argument) | Rectangle measure, scaling, fit bounds and bounded approximation, inversions and identification in standard form. |
| dependency | [C1257](Yin_C_A1257_v1.md#decision-reviewed-decreasing-projection) | The two projections, spectral coordinates, compressions and endpoints. |
| dependency | [C1259](Yin_C_A1259_v1.md#decision-reviewed-partial-isometries) | Identification of the bounded functional coordinates with the unit cut of its density and scalar polynomial approximation. |
| dependency | [Hia20 U001](../audits/literature/Hia20/Yin_U001.md#dominated-normal-functionals) | Lower semicontinuity of the normal trace and the finite ideal convention. |
| dependency | [Hia20 U003](../audits/literature/Hia20/Yin_U003.md#hia20-u003) | Continuous core, trace scaling and the predual conventions. |
| dependency | [Hia20 U004](../audits/literature/Hia20/Yin_U004.md#hia20-u004) | Haagerup standard form, supports and imaginary powers of the relative modular operator. |
| dependency | [BHV08, Appendix A.3](../audits/literature/BHV08/readme.md#regular-probability-measures) | Riesz representation of positive functionals on a compact square. |
| dependency | [Tao, Section 1.7](../literature/pdf/Tao11--author-preliminary.pdf#page=213) | Product measure uniqueness, Tonelli and absolutely integrable Fubini, Proposition 1.7.11, Theorem 1.7.15 and Corollary 1.7.23. |
| review | [R1211](../audits/reviews/Yin_R_A1211_v1.md#finding) | Full statement, argument, seven dependencies and two comparisons. No assumption of existence of a minimizing algebra element. |
