---
author: Yin
---

# One smooth diagonal coefficient on the Klein bottle group and two occurrences before imposing a relation

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route), I investigated on 2 January 2027 UTC a scalar version of the construction at size two.
In C3042 a scalar difference has a finite logarithm when the quotient by the abelian normal subgroup is locally indicable.
Here one extra relation changes that quotient from the integers to the group of order two while preserving both the coefficient and the torsion-free property of the ambient group.

## Statement

### Two groups with the same abelian subgroup

Take the Klein bottle group \(K\) and a group \(\Gamma\) as follows.
\[
 \begin{split}
     K&=\langle s,v\mid svs^{-1}=v^{-1}\rangle,\qquad u=s^2,\\
     \Gamma&=\langle u,v,s\mid [u,v]=[u,s]=1,\ svs^{-1}=v^{-1}\rangle .
 \end{split}
\]
In each group \(L=\langle u,v\rangle\cong\mathbb Z^2\) is abelian and normal.
Both groups are torsion-free, locally indicable and virtually abelian.
The quotient map \(\Gamma\to K\) imposing \(u=s^2\) identifies the two copies of \(L\).
For a positive function \(D\) on \(\widehat L\) use the scalar and matrix
\[
   T=D-(s+s^{-1})\quad\text{over }K,\qquad
   Y=D I_2-\begin{pmatrix}
              0&(1+u)s\\s^{-1}(1+u^{-1})&0
            \end{pmatrix}\quad\text{over }\Gamma .                    \tag{1}
\]
Use regular left convolution and group traces summed on matrix diagonals.
Use the positive singular count \(b_T\) and negative logarithmic moments \(J_q\) as in C3065, with the corresponding trace, and the logarithmic integral \(\mathcal P\) omitting zero.

### Prescribing the rank and the positive count

Let \(M\) be any [weight sequence](../audits/literature/Rai22/Yin_U001.md#weight-classes) with
\(\sum_{j\ge1}a_j<\infty\), \(a_j=M_{j-1}/M_j\).
Use \(W_M\) of C3064.
Let \(E\) be any nonempty closed subset of the first circle, invariant under negation and avoiding \(\pi\).
Write \(\nu\) for circle Haar probability and \(V_E(w)=\nu\{0<\operatorname{dist}(\theta,E)\le w\}\).
Let \(U\) be any positive nonincreasing function on \(t>0\) tending to zero with \(U\ge W_M\).

There is a choice of \(D\) such that \(T,Y\) are positive and the following hold.

1. Their full spectral measures satisfy \(\mu_Y=2\mu_T\).
   In particular
   \[
                   r(T)=1-\tfrac12\nu(E),\qquad r(Y)=2-\nu(E).         \tag{2}
   \]
   For some \(A,B\ge1\) and all sufficiently large \(t\),
   \[
       A^{-1} V_E(U(t+B))\le b_T(e^{-t})\le A V_E(U(t-B)).             \tag{3}
   \]
   The zero mass is excluded on both sides.
   With \(U=W_M\) the count is comparable to \(V_E(W_M(t))\).
   Taking \(E\) to be a closed arc centered at zero or the singleton zero gives **any** \(r(T)\in(1/2,1]\).
   At each of these ranks one can attain
   \[
           J_q(T)<\infty\ \Longleftrightarrow\
                         \sum_{j\ge1}j^q a_j<\infty                    \tag{4}
   \]
   simultaneously for all \(q>0\).
   At the same rank, for any nonnegative \(p(t)\to0\) one can instead arrange, with one coefficient,
   \[
       b_T(e^{-t})\ge p(t)\quad(t\text{ sufficiently large}),\qquad
       J_q(T)=\infty\quad(q>0),\qquad \mathcal P_K(T)=-\infty.           \tag{5}
   \]
   This includes an injective scalar.

2. In all choices \(D,D^{-1}\) are smooth and uniformly bounded, and \(D\) satisfies the derivative estimates C3065 (1) with \(M\).
   If \(M_j/j!\) is log-convex, \(D^{-1}\) also satisfies these estimates.
   Both have dyadic rational Fourier coefficients with
   \[
                2^{C(1+\|m\|_\infty)}\widehat {D^{\pm1}}(m)
                      \in\mathbb Z\qquad(m\in\mathbb Z^2)              \tag{6}
   \]
   for a positive integer \(C\).
   The commuting estimates C3062 (2)–(3) hold with \(D\) on this pair of generators for every torsion-free abelian extension of \(L\).
   These include the uniform scalar power bound, generic rank and logarithmic estimates from all the formal minors.
   The bounds on the functions, derivatives, arithmetic exponents, commuting tests and the constants in (3) can be taken independently of \(U\) for fixed \(M,E\) and fixed test sizes, degrees and term counts.
   On \(\Gamma\), every scalar difference from \(D\) by an element of the division closure of \(\mathbb C\Gamma\) has full rank and finite absolute logarithmic integral.

The two choices involving the series and the arbitrary lower bound may use different functions.
All examples in (1) have infinite support.
The results give no counterexample in the integral group ring.

### A Fourier threshold

For (5) at any indicated rank, one can take both signs in (6) to satisfy
\[
       |\widehat {D^{\pm1}}(m)|
           \le C'\exp\left(-\frac{c N}{\ell(N)\ell(\ell(N))^2}\right),
       \qquad N=1+\|m\|_\infty,\quad\ell(N)=\log(e+N).                 \tag{7}
\]
This gives every bound with denominator \(\ell(N)^\beta\), \(\beta>1\), simultaneously with suitable constants.
At denominator \(\ell(N)\) for \(D\) alone, \(T,Y\) have a power estimate for the positive count and integer ranks.

## Argument

### Coset and matrix representations

For \(K\) use the semidirect product of \(\langle v\rangle\cong\mathbb Z\) by \(\langle s\rangle\cong\mathbb Z\) acting by inversion.
The presentation gives that product since the relation collects every word to \(v^j s^k\) and the product distinguishes these forms.
For \(\Gamma\) take the extra direct factor generated by \(u\).
This gives torsion-freeness and an abelian subgroup of index two in each case by taking the even \(s\) exponents.
For local indicability project to the \(s\) exponent.
A nontrivial finitely generated subgroup either has nonzero cyclic image or is free abelian of positive finite rank.
In \(K\) the even subgroup is \(L\), while in \(\Gamma\) the quotient by \(L\) is infinite cyclic.

Write \(\theta,\phi\) for the angles of \(u,v\) and \(D^\sigma(\theta,\phi)=D(\theta,-\phi)\).
The coset representation over \(L\) with representatives \(1,s\) in \(K\) gives the matrix
\[
                   B=\begin{pmatrix}
                     D&-(1+u)\\-(1+u^{-1})&D^\sigma
                   \end{pmatrix}.                                      \tag{8}
\]
Indeed \(s\) has first column \((0,1)^{\mathsf T}\), second column \((u,0)^{\mathsf T}\) and \(D s=sD^\sigma\).
As in C1382 and C399 v4, the summed trace on spectral projections is doubled since the two diagonal trace terms coincide by right translations.
On \(\Gamma\), conjugating \(Y\) on the left by \(\operatorname{diag}(1,s)\) and on the right by its adjoint gives exactly (8).
Restriction to \(L\) leaves its full measure unchanged by the right coset decomposition.
This proves the measure identity without a general assertion of spectral invariance under the quotient.

### Removing a square root on a constant arc

For \(b\) take the even function of C3065 (8) on the first circle with the indicated \(E,U\), prescribing a small compact arc about \(\pi\) in the complement.
In that construction \(b=1/8\) on a neighborhood of the arc, independently of \(U\).
Fix \(d>0\) small so this holds for distance at most \(3d\) to \(\pi\).
Take an even smooth function \(\kappa\) between zero and one which is zero through distance \(d\) from \(\pi\) and one at distance at least \(2d\), satisfying C3065 (1).
Indeed apply \(S\) of C3064 (3) to the distance minus \(d\) multiplied by \(2\sum a_j/d\).
The result is constant near the two corners of the distance and is an affine substitution elsewhere.
Set on \([-\pi,\pi]\) and extend periodically
\[
                        P(\theta)=2\cos(\theta/2)\kappa(\theta).
\]
Thus \(P\) is smooth and nonnegative.
Outside the arc of radius \(2d\) one has \(P^2=|1+u|^2\) and \(P\) is bounded away from zero.

Use the same independent variable \(z\), angles, holomorphic bounds, symmetry and reality of \(H\) as in C3063 (5).
With \(z=\rho(\phi)=(2-\cos\phi)^{1/\sqrt2}\) on the real torus put
\[
        D=P(\theta)\exp(z\sin\theta\sin\phi)
                               +b(\theta)(64z+H(\theta,\phi,z)).        \tag{9}
\]
Uniformly take \(\|H\|_\infty\le\eta<1/4\) on that complex domain, with \(\eta\) small below.
Then \(D\) has simultaneous negation symmetry and is uniformly bounded above and away from zero.
On the arc of radius \(2d\) the second summand alone is greater than seven, for both \(D\) and \(D^\sigma\).
Off the arc the product of the first summands is \(|1+u|^2\).
Expanding the product and using \(0\le b\le1\) and the uniform real bounds now yields, everywhere,
\[
                     c_1 b\le DD^\sigma-|1+u|^2\le C_1 b .              \tag{10}
\]
On the arc this uses \(b=1/8\).
Thus (8) is positive, its larger eigenvalue is uniformly bounded above and away from zero, and its smaller eigenvalue lies between \(c_2 b\) and \(C_2 b\).

### Simultaneous dyadic coefficients

We adapt the constant arc argument C3063 (6)–(8).
Here the constant arc used for rounding is \(\operatorname{dist}(\theta,\pi)\le d\), where \(P=0\) and \(b=1/8\).
Use the holomorphic expression \(F_*=(64z+H)/8\) on the full independent domain, representing \(D\) on this arc.
On an inner rectangle about \((\pi,\pi/3)\) of first radius less than \(d/2\), the two determinations of \(F_*^2\) at \(z=\rho,\omega\rho\), \(\omega=e^{2\pi i/\sqrt2}\), are separated uniformly.
Indeed their difference is \(64\rho^2(1-\omega^2)+O(\eta)\) and \(\omega^2\ne1\).
The two rows \((F_*^2,-1)\) thus have a uniformly bounded inverse.

For real cosine polynomials \(P_1,Q_1\) through degree \(n\) with combined coefficient norm one, we have
\[
                 \int_{\rm rectangle}|D^2P_1-Q_1|^2\,dm
                         \ge e^{-C_3n}\qquad(n\ge1)
\]
by the proof of C3063 (6).
In fact the first derivative estimate there holds on this rectangle by the holomorphic bound for \(F_*\) and the positive determination.
Along the same path in the second angle all determinations are inside the domain, so disk propagation on both determinations followed by propagation on the two trigonometric polynomials gives exactly that proof.

Use the increment of \(H\) in C3063 (7) with these polynomials and \(W=(1-\cos\zeta)/2\), a translate of the former weight by \(\pi\).
The derivative of the simultaneous moment map has quadratic form
\[
       \int b W^{L_0 n}(P_1-D^{-2}Q_1)(F_*^2P_1-Q_1)\,dm ,
\]
where \(L_0\) is a positive integer.
On the arc the integrand is \(b W^{L_0n}D^{-2}(D^2P_1-Q_1)^2\).
The supremum of \(W\) off the arc is strictly smaller than its minimum on the rectangle.
As in C3063 (8), a fixed sufficiently large \(L_0\) therefore gives an inverse derivative norm at most \(e^{C_4 n}\).
Indeed the error off the arc is bounded by the \(L_0 n\)-th power of that smaller bound times \(e^{C_5 n}\).
Only the real bounds on (9) are needed off the arc.

The increment of \(H\) is affine in the combined vector of coefficients with norm bound \(e^{C_6 n}\) times its norm on the full domain.
The variation of \(D\) is that increment times \(b\) on the real torus, and the Hessian bound for the reciprocal on an exponentially small ball uses the same positive lower bound as in (9).
Thus the contraction and rounding after C3063 (8) apply with changed constants.
Keep earlier moments unchanged, including the constant terms once set at step one, and choose a mesh \(2^{-C_7 n}\) at each step with fixed sufficiently large integer \(C_7\).
The construction converges with increments of norm at most \(\eta 2^{-n}\), giving (6).
All choices of constants are independent of \(U\).

### Regularity and the commuting comparisons

The function \(P\) satisfies C3065 (1) by the product rule and log-convexity, since the local cosine factor on the interval has bounded derivatives and the product vanishes near the seam.
All analytic factors in (9) have common Cauchy bounds \(C^{n+1} n!\) on the real torus.
These also satisfy C3065 (1), since \(j a_j\to0\) by summability and monotonicity of the \(a_j\) and hence \(n!\le C^n M_n\).
For the first limit use the tail from \(\lceil j/2\rceil\).
The stated derivative bounds follow by products, uniformly for the family.
Smoothness gives absolute summability of the Fourier coefficients of both signs by integration by parts.
If \(m_n=M_n/n!\) is log-convex then products of \(m_j\)'s with indices summing to \(n\) are at most \(m_n\).
Taylor coefficients of \(D\) at order \(n\) are bounded by \(C^{n+1}m_n\) by the multinomial bound.
In the geometric expansion for the reciprocal, the inverse constant term is uniformly bounded.
Products contributing at order \(n\) cost at most an exponential in \(n\) times \(m_n\), and their number is at most exponential by counting ordered compositions of \(n\) and distributing each term between two variables.
This proves the reciprocal assertion.

Apply the proof of C3063 (9) to (9) here.
At fixed first angle every first-angle derivative is analytic in the second angle, with \(P,b\) and their jets frozen.
If an exponential polynomial test were flat, continuation of each such identity around the same loop would again give a polynomial relation in the formal first-angle series for every \(z\), by the infinitely many determinations accumulating inside the disk.
Choose \(\phi\) with \(\sin\phi\ne0\), \(\sin\theta\sin\phi\ge0\) and some nonzero coefficient jet, possible on an open half-circle by analyticity as there.
The \(z\) derivative at zero of the constant term of the series is
\[
              P\sin\theta\sin\phi+b(64+\partial_z H(\theta,\phi,0)).
\]
It is positive unless \(b=0\) and \(\sin\theta=0\), since \(P>0\) wherever \(b=0\).
In the exception \(b'=0\), and the linear coefficient in the first-angle increment is \(P'+Pz\cos\theta\sin\phi\), nonconstant in \(z\).
Either alternative supplies infinitely many distinct roots in the field of formal Laurent series, impossible.

All derivatives of \(b\) have common bounds and the constant arc is fixed.
Every sequence has a subsequence converging in all derivatives on the whole circle.
Take \(H\) converging locally in all derivatives as in C3063, with \(P\) fixed.
The same nonflatness argument applies to the limit because \(b\) retains nonnegativity and the value on the constant arc.
The uniform argument for C3062 (2)–(3) thus applies to these two coordinates without any frequency bound.
In particular \(D\) has infinite support, since subtracting a putative finite sum would violate the scalar estimate.
Every nonzero polynomial in \(D\) over \(\mathbb C L\) is injective with finite logarithmic integral by that estimate.
C3042 (1) and (3) now give the scalar conclusion for \(\Gamma\), since \(\Gamma/L=\mathbb Z\).
For \(K\) that quotient has order two, so this application would fail.

### Spectral conclusions

By (10), (8) has one nonzero eigenvalue on \(E\) and two off \(E\).
This gives (2) with the trace convention already verified.
Use C3065 (4) and the two bounds on the smaller eigenvalue.
At \(t+B\), choose \(B\) large enough for \(C_2 e^{-t-B}\le e^{-t}\).
This gives the lower bound for the count from the exterior neighborhood of radius \(c_0 U(t+B)\), with \(c_0\) from C3065.
At \(t-B\) take \(c_2 c_0 e^{-t+B}>e^{-t}\) for the upper bound outside the neighborhood of radius \(C_0 U(t-B)\).
The larger eigenvalue is uniformly above the threshold for large \(t\).
The fixed-factor comparison for \(V_E\) in C3065 and division of the trace by two give (3).
The shift property of C3064 proves the assertion for \(W_M\).
For a closed arc of length strictly less than \(2\pi\), including length zero, \(V_E(w)=w/\pi\) for small \(w\).
Equation (6) and the following integral calculation in C3065 yield (4) for all \(q>0\).

For (5) with the same arc use
\[
  U(t)= W_M(t)+2\pi A
            \max\left(\sup_{y\ge t/2}\min(1,p(y)),\
                             \frac1{\log(e+t)}\right).
\]
Here \(A\) in (3) can be taken before the choice of \(U\).
This function decreases weakly to zero.
For \(t\ge B\), the supremum for \(U(t+B)\) includes \(y=t\), where eventually \(p(t)\le1\).
Thus the lower estimate in (3) gives the required bound and also \(b_T(e^{-t})\ge2/\log(e+t+B)\) eventually.
Each \(J_q(T)\) is at least \(t^q b_T(e^{-t})\), hence infinite, while boundedness controls the positive logarithm.
At the singleton the zero projection has trace zero, giving injectivity.

For (7) take
\[
           \mu_j=j\,\ell(j)\ell(\ell(j))^2,\qquad
           M_n=\prod_{j=1}^n\mu_j .
\]
This gives a weight sequence, \(M_n/n!\) is log-convex and the \(a_j\) are summable by integration of \(1/(x\log x(\log\log x)^2)\) at infinity.
In particular \(M_n\le n!(\ell(n)\ell(\ell(n))^2)^n\).
Integrating by parts in an angle of maximal frequency, take \(n\) the integer part of a small fixed positive multiple of \(N/(\ell(N)\ell(\ell(N))^2)\).
For large \(N\) the bound is at most \(C\,2^{-n}\), which gives (7) after increasing the constant at small \(N\).
Since \(\ell(\ell(N))^2=o(\ell(N)^\epsilon)\) for every \(\epsilon>0\), this proves the simultaneous assertion.

Conversely, at denominator \(\ell(N)\) the equivalence in C1393 gives its derivative class at exponent one.
The matrix (8) is in this class by the product and affine substitution bounds there.
Each nonzero minor has no flat point by the same claim, so the positive count has a power bound by the nonflat case of the proof of C3065, also if the matrix has a kernel.
C1393 gives integer rank for \(T\) on \(K\) since it is torsion-free with \(L\) abelian of finite index.
The measure calculation gives integer rank for \(Y\) as well.
This argument uses no dyadic condition at the endpoint.

C1382 and C1393 motivate the choice of the index two action and the use of a flat correction.
Here the loss of rank is visible as a variation of the pointwise rank of (8) whenever the zero set has positive measure.
This does not treat the separate possibility of constant rank one in a two-dimensional coset representation.

## Current assessment

[Selected decision](#decision-reviewed-klein-scalar)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T10:03 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A positive scalar on the Klein bottle group and a positive two by two matrix before imposing a single relation, with prescribed ranks and positive tails, commuting estimates, dyadic coefficients and the Fourier threshold. |
| argument | [Argument](#argument) | The coset representation, a cutoff at the change of square root, localized dyadic rounding, continuation on the second circle and estimates in terms of the neighborhoods of the prescribed set. |
| dependency | [C3065](Yin_C_A3065_v1.md#statement) | Closed sets and width estimates (4) and (8), comparison of exterior neighborhoods, and the moment integral in (6). |
| dependency | [C3064](Yin_C_A3064_v1.md#decision-reviewed-levels) | The function S in (3) for the cutoff and the stability of the width under bounded shifts. |
| dependency | [C3063](Yin_C_A3063_v1.md#decision-reviewed-constant-arc) | Construction (5)–(9), analytic continuation, estimates for the moment derivative and exclusion of flat points. |
| dependency | [C3062](Yin_C_A3062_v1.md#decision-reviewed-two-entries) | Integral and power estimates from the uniform commuting test (2)–(3). |
| dependency | [C3042](Yin_C_A3042_v1.md#decision-reviewed-sharp-separation) | The scalar conclusion at a locally indicable quotient in (1), (3). |
| dependency | [C1393](Yin_C_A1393_v1.md#decision-reviewed-logarithmic-threshold) | Power of the logarithm equal to one, equivalence of the two regularity bounds, quasianalyticity and integer ranks. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Coset representation and the index factor on spectral projections. |
| support | [C1382](Yin_C_A1382_v1.md#decision-reviewed-directional-norm) | Coset formula for an index two abelian normal subgroup and motivation for the norm calculation. |

### Decision reviewed-klein-scalar

| Field | Value |
| --- | --- |
| date | 2027-01-02T10:10 |
| status | proved |
| reason | The same abelian matrix gives the two measures with a factor of two. The determinant comparison survives simultaneous rounding and permits a prescribed rank and lower profile. The Fourier refinement (7) uses the weight selected in its proof. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A positive scalar on the Klein bottle group and a positive two by two matrix before imposing a single relation, with prescribed ranks and positive tails, commuting estimates, dyadic coefficients and the Fourier threshold. |
| argument | [Argument](#argument) | The coset representation, a cutoff at the change of square root, localized dyadic rounding, continuation on the second circle and estimates in terms of the neighborhoods of the prescribed set. |
| dependency | [C3065](Yin_C_A3065_v1.md#decision-reviewed-variable-rank) | Closed sets and width estimates (4) and (8), comparison of exterior neighborhoods, and the moment integral in (6). |
| dependency | [C3064](Yin_C_A3064_v1.md#decision-reviewed-levels) | The function S in (3) for the cutoff and the stability of the width under bounded shifts. |
| dependency | [C3063](Yin_C_A3063_v1.md#decision-reviewed-constant-arc) | Construction (5)–(9), analytic continuation, estimates for the moment derivative and exclusion of flat points. |
| dependency | [C3062](Yin_C_A3062_v1.md#decision-reviewed-two-entries) | Integral and power estimates from the uniform commuting test (2)–(3). |
| dependency | [C3042](Yin_C_A3042_v1.md#decision-reviewed-sharp-separation) | The scalar conclusion at a locally indicable quotient in (1), (3). |
| dependency | [C1393](Yin_C_A1393_v1.md#decision-reviewed-logarithmic-threshold) | Power of the logarithm equal to one, equivalence of the two regularity bounds, quasianalyticity and integer ranks. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Coset representation and the index factor on spectral projections. |
| support | [C1382](Yin_C_A1382_v1.md#decision-reviewed-directional-norm) | Coset formula for an index two abelian normal subgroup and motivation for the norm calculation. |
| review | [R3061](../audits/reviews/Yin_R_A3061_v1.md#finding) | Independent check of both groups, trace factors, the constant arc, analytic continuation, estimates for the chosen weight and the two spectral choices. |
