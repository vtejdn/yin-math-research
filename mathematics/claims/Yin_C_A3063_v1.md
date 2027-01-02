---
author: Yin
---

# Rounding a positive reciprocal pair while retaining a prescribed factor of the determinant

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route), I investigated on 2 January 2027 UTC a version of C3061 with the determinant controlled by a single circle function.
The correction will be linear in that function at evaluation, with an analytic multiplier chosen using the entire input.
This avoids any assumption that a function with particular derivative bounds has a reciprocal with the same bounds.

## Statement

### A prescribed factor

Use angles \(\theta,\phi\) of period \(2\pi\).
Fix \(0<d<\pi\) and \(0<\lambda\le1\).
Let \(b\) be any even smooth function on the first circle with
\[
           0\le b\le1,\qquad b(\theta)=\lambda
                          \quad\text{for }|\theta|\le d,                \tag{1}
\]
using distance to zero modulo the period.
Write \(f^\iota(\theta,\phi)=f(-\theta,\phi)\).
There is a smooth positive \(f\) invariant under simultaneous negation of the two angles, of the form
\[
 \begin{split}
       \rho(\phi)&=(2-\cos\phi)^\alpha,\qquad \alpha=1/\sqrt2,\\
       g(\theta,\phi)&=\exp(\rho(\phi)\sin\theta\sin\phi),\\
       f(\theta,\phi)&=g(\theta,\phi)+b(\theta)h(\theta,\phi),
 \end{split}                                                          \tag{2}
\]
where \(h\) is real analytic with a uniform holomorphic bound on a fixed strip about the real torus.
For positive constants \(c,C\) with \(C\) integral,
\[
 \begin{split}
       c\le f,h\le C,\qquad c b&\le f f^\iota-1\le C b,\\
       2^{C(1+\|m\|_\infty)}\widehat {f^{\pm1}}(m)&\in\mathbb Z
                                      \qquad(m\in\mathbb Z^2).
 \end{split}                                                          \tag{3}
\]
Constants and strip width can be chosen using only \(d,\lambda\).
The dependence of \(h\) on the choice of \(b\) need not be continuous.

### Commuting tests

For each function produced by the construction the combinations
\[
                        \sum_{j=0}^l B_j f^j                          \tag{4}
\]
with exponential polynomials \(B_j\) on \(\mathbb R^2\) as in C2708, not all identically zero, have no flat point.
A flat point means a zero of all derivatives including order zero.
For any family in (1) with a common bound for each derivative order, every sequence of the constructed functions has a subsequence converging uniformly with all derivatives, and (4) has the same property of no flat point for every such limit.

Consequently the commuting estimates C3062 (2)–(3) apply with \(f\) on two independent coordinates in place of \(D\) on six, uniformly for the last family, at fixed degree, dimensions and term counts.
They apply over all torsion-free abelian extensions of the coordinate lattice, with arbitrary frequencies.
In particular \(f\) has infinite Fourier support.

## Argument

### An independent complex variable

Use complex angles \(\zeta,\xi\) with imaginary parts of magnitude less than three, and an independent variable \(z\) with \(|z|<20\).
Set
\[
  G=\exp(z\sin\zeta\sin\xi),\qquad h_*=z+H,\qquad
  F_*=G+\lambda h_*,\qquad \|H\|_\infty\le\eta                         \tag{5}
\]
on this whole domain.
Here \(H\) is holomorphic, periodic in the angles, real on real arguments and invariant under simultaneous negation of the angles at fixed \(z\).
We choose \(\eta>0\) small below, in particular less than \(1/4\).
On the real torus evaluate at \(z=\rho(\phi)\) on the positive branch and write \(h\) for the value of \(h_*\).
Then \(F_*\) evaluates to \(f\) on the arc of (1).
The real values of \(h,g\) are bounded above and away from zero.
Near the real torus the positive determination of \(\rho\) extends to a fixed strip since \(2-\cos\xi\) stays in a right half-plane there.
This gives the holomorphic bound in the statement.
Since \(g^\iota=g^{-1}\) and \(b\) is even,
\[
          f f^\iota-1=b(gh^\iota+g^{-1}h+b h h^\iota).
\]
Thus the real bounds in (3) persist throughout this family.

The continuation in \(\xi\) used below goes from a real point near \(\pi/3\) along the real axis to zero, up the imaginary axis toward \(i\operatorname{arcosh}2\), once counterclockwise around that point on a small circle, and back.
The simple zero of \(2-\cos\xi\) makes the continued power return multiplied by
\[
                         \omega=\exp(2\pi i\alpha).
\]
All repetitions are allowed.
Indeed \(|z|=|2-\cos\xi|^\alpha<20\) throughout the strip on any determination away from the zeros.
The path avoids all zeros and stays a positive distance inside the strip.
The values \(\omega^k\) are distinct since \(\alpha\) is irrational.

### A lower bound on the constant arc

Use real cosine polynomials \(P,Q\) with frequencies of maximum norm at most \(n\ge1\), one per pair \(\pm m\), and the constant once in each.
Let the combined coefficient vector \(v\) have Euclidean norm one.
Take a closed rectangle \(I\times J\) about \((d/3,\pi/3)\) contained in \((0,d/2)\times(0,\pi)\).
We have
\[
           \int_{I\times J}|f^2P-Q|^2\,dm_{\mathbb T^2}
                              \ge e^{-C_1 n},                          \tag{6}
\]
where \(m_{\mathbb T^2}\) is Haar probability.

To check the separation of continuations, write \(A=\sin\theta\sin\phi\), positive and bounded below on this rectangle.
At \(z=\rho\) and \(z=\omega\rho\),
\[
 \begin{split}
       F_*(\rho)&\ge e^{\rho A}+\lambda(\rho-\eta),\\
       |F_*(\omega\rho)|&\le e^{\rho A\operatorname{Re}\omega}
                                     +\lambda(\rho+\eta)
 \end{split}
\]
at the same real angles.
The first right hand side exceeds the second by a fixed positive quantity for small enough \(\eta\), since \(\operatorname{Re}\omega<1\).
Thus the two rows \((F_*^2,-1)\) have a uniformly bounded inverse as a two-row matrix.

For details of the size estimate put \(a\) equal to the square root of the integral in (6) and suppose \(a\le1\).
On the rectangle, \(f^2P-Q\) is the positive-branch value of \(F_*^2P-Q\).
The bound \(e^{C_2 n}\) for its values and first derivatives there gives an inner supremum bound \(e^{C_3 n}a^{1/2}\) by disk integration as in C2621 (5).
For fixed \(\theta\) in the inner interval use the iterated disk estimate of that proof in the second angle along the path above.
Uniform radii and a bound \(e^{C_4 n}\) for the continuation follow from (5), the compact path avoiding zeros, and the strip bounds on the cosines.
Both determinations on a smaller rectangle are therefore bounded by \(e^{C_5 n}a^\gamma\) for some \(\gamma>0\).
The two rows give the same estimate up to a constant for \(P,Q\).
Apply the disk estimate to these polynomials alone, first around one real circle and then around the other.
Their global bound is \(e^{C_6 n} a^{\gamma'}\) for some \(\gamma'>0\).
Since their combined squared integral is at least \(1/2\), this proves (6).

### Rounding on the whole torus

To make the change holomorphic in (5), continue using \(\lambda\) in \(F_*\) even outside the constant arc.
Let
\[
      W(\zeta)=(1+\cos\zeta)/2,\qquad
      H_v=H+ W^{Ln}(F_*^2 P-Q)                                        \tag{7}
\]
with a fixed large integer \(L\) and the old value of \(F_*\).
Allow the coefficient vector \(v\) of \(P,Q\) to vary.
For the moment map \(T(v)\) list the real cosine integrals through degree \(n\) of \(f_v\) and \(1/f_v\), using \(H_v\) and the actual \(b\) in (2).
By reality and simultaneous symmetry these are the Fourier coefficients.
The derivative at zero has quadratic form
\[
      \langle v,T'(0)v\rangle
         =\int b W^{Ln}(P-f^{-2}Q)(F_*^2P-Q)\,dm_{\mathbb T^2},         \tag{8}
\]
using the positive determination for \(F_*\).
The matrix need not be symmetric.

On \(|\theta|\le d\), the integrand is
\(\lambda W^{Ln} f^{-2}(f^2P-Q)^2\).
For a unit vector the integral there is at least
\[
                       c_1 W(d/2)^{Ln} e^{-C_1 n}
\]
by (6).
The absolute value of the remaining integral is at most \(e^{C_7n}W(d)^{Ln}\), by the common real bounds and the polynomial number of coefficients.
Since \(0<W(d)<W(d/2)\), a single \(L\) makes the second bound at most half the first for every \(n\ge1\).
Thus \(\|T'(0)v\|\ge e^{-C_8n}\|v\|\) by (8) and the Cauchy–Schwarz inequality.
The derivative is square, hence invertible with inverse norm at most \(e^{C_8n}\).

Starting with \(H=0\), use (7) at successive degrees.
Its increment on the whole domain of (5) has norm at most \(e^{C_9 n}\|v\|\) by the strip bounds, now with \(L\) fixed.
On a ball of radius \(e^{-C_{10}n}\), take \(C_{10}\) large enough for \(f_v\) to stay above half the uniform lower bound for \(f\).
Then \(T''\) has norm at most \(e^{C_{11}n}\) there.
Indeed \(f_v\) is affine in \(v\), and the second derivatives of its reciprocal use two variations, a factor two and the inverse cube of \(f_v\).
There are \(O((1+n)^2)\) moments.
Take \(r_n=e^{-C_{12}n}\le e^{-C_{10}n}\) so that
\[
         e^{C_9 n} r_n\le \eta 2^{-n},\qquad
         e^{(C_8+C_{11})n}r_n\le1/2 .
\]
By the contraction in the proof of C2621 (6), the image of this ball contains the ball about \(T(0)\) of radius \(r_ne^{-C_8 n}/2\).
Indeed the iteration adding \(T'(0)^{-1}(t-T(v))\) to \(v\) has derivative norm at most \(1/2\) there and moves zero by at most \(r_n/2\) for these targets \(t\).

Fix all earlier moments and round each new one to the nearest multiple of \(2^{-C_{13}n}\), including the two constant terms at step one.
The Euclidean error fits in the target ball for a sufficiently large integer \(C_{13}\) by the number of moments.
The increments respect the symmetries in (5) and converge in sum uniformly there with total norm at most \(\eta\).
The uniform positive lower bound on the real torus allows passage to the limit for both lists of moments.
This proves (3).

### Excluding flat points by repeated continuation

Fix \(\theta_0\).
Suppose (4) has a flat point there at some real second angle.
After any number of first angle derivatives at \(\theta_0\), the result is analytic in the second real angle, since only the fixed values of derivatives of \(b\) occur.
All derivatives of this analytic function at the given second angle vanish.
It therefore vanishes for all real \(\phi\).

Use \(u=\theta-\theta_0\) as formal variable.
For fixed real \(\phi\), use the formal Taylor series \(\mathcal F_\phi(z)\) in \(u\) of
\[
  \exp(z\sin\theta\sin\phi)+
                   b(\theta)(z+H(\theta,\phi,z))                       \tag{9}
\]
and the series \(\mathcal B_{j,\phi}\) of the \(B_j\).
The resulting identity of formal series at \(z=\rho(\phi)\) can be continued coefficient by coefficient in \(\phi\) around the loop any number of times, approaching its starting point along the real axis and returning.
The \(B_j\) are entire and the \(b\) jets are constant on this continuation.
For each fixed \(\phi\), each coefficient in \(u\) of
\[
                     \sum_j\mathcal B_{j,\phi}\mathcal F_\phi(z)^j
\]
is holomorphic for \(|z|<20\) and vanishes at all \(\omega^k\rho(\phi)\), \(k\ge0\).
This is an infinite set with a limit point inside that disk, so the expression vanishes as a formal series for every \(z\) in the disk.

Choose \(\phi\) with \(\sin\phi\ne0\) and \(\sin\theta_0\sin\phi\ge0\) so that some \(\mathcal B_{j,\phi}\ne0\).
Indeed some first-variable Taylor coefficient of some \(B_j\) at \(\theta_0\) is a nonzero analytic function of the second variable.
If \(\sin\theta_0\) or \(b(\theta_0)\) is nonzero, the constant term of \(\mathcal F_\phi(z)\) varies with \(z\).
Its derivative at \(z=0\) is
\[
        \sin\theta_0\sin\phi+b(\theta_0)
                         (1+\partial_z H(\theta_0,\phi,0))>0 ,
\]
using reality and the Cauchy bound on \(\partial_z H\) for small \(\eta\).
If both vanish, \(b'(\theta_0)=0\) by nonnegativity.
The linear coefficient in \(u\) is then \(z\cos\theta_0\sin\phi\), also nonconstant.
Thus a fixed nonzero polynomial over the field of formal Laurent series \(\mathbb C((u))\) has infinitely many distinct roots there.
This contradiction proves the assertion on (4).

### Uniformity

For a sequence from a family as stated take a subsequence of \(b\)'s converging in all derivatives and of \(H\)'s converging on compact subsets with all derivatives, by the finite-net and Cauchy argument used in C3061.
The limit still satisfies (1) and (5).
Evaluation in (2) gives convergence in all derivatives, and the proof by (9) applies without change.
Apply the uniform version of C2708 proved in C3062 to \((1,f,\ldots,f^l)\).
Its hypotheses are exactly this compactness with the absence of flat points for (4).
The grouping by character and the exterior power calculation after that argument in C3062 use only the common bound on \(f\) and the uniform scalar estimate, proving the stated conclusions.
Finite Fourier support would give the forbidden identity in (4) with coefficient one on the first power.

## Current assessment

[Selected decision](#decision-reviewed-constant-arc)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T09:36 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Positive functions with uniformly dyadic Fourier coefficients for both signs of the power, a prescribed factor up to bounded positive multiples, and the full commuting tests in two variables. |
| argument | [Argument](#argument) | Localized variations on a constant arc give an invertible moment derivative. Repeated continuation at fixed first-angle jets excludes flat points. |
| dependency | [C2621](Yin_C_A2621_v1.md#decision-reviewed-simultaneous-rounding) | The disk estimate, propagation for trigonometric polynomials in the proof of (5), and the contraction for rounding in (6). |
| dependency | [C3061](Yin_C_A3061_v1.md#decision-reviewed-amplitude) | The compactness argument for smooth amplitudes and bounded holomorphic functions. |
| dependency | [C2708](Yin_C_A2708_v1.md#decision-reviewed-uniform-characters) | The exponential polynomial test and the estimates with unrestricted characters. |
| dependency | [C3062](Yin_C_A3062_v1.md#decision-reviewed-two-entries) | The uniform version of C2708 for varying lists and the derivation of the commuting bounds (2)–(3). |

### Decision reviewed-constant-arc

| Field | Value |
| --- | --- |
| date | 2027-01-02T09:41 |
| status | proved |
| reason | The contribution on a constant arc controls the moment derivative even without symmetry of the matrix. Repeated continuation at fixed jets forces infinitely many distinct roots of a putative relation, also at limiting functions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Positive functions with uniformly dyadic Fourier coefficients for both signs of the power, a prescribed factor up to bounded positive multiples, and the full commuting tests in two variables. |
| argument | [Argument](#argument) | Localized variations on a constant arc give an invertible moment derivative. Repeated continuation at fixed first-angle jets excludes flat points. |
| dependency | [C2621](Yin_C_A2621_v1.md#decision-reviewed-simultaneous-rounding) | The disk estimate, propagation for trigonometric polynomials in the proof of (5), and the contraction for rounding in (6). |
| dependency | [C3061](Yin_C_A3061_v1.md#decision-reviewed-amplitude) | The compactness argument for smooth amplitudes and bounded holomorphic functions. |
| dependency | [C2708](Yin_C_A2708_v1.md#decision-reviewed-uniform-characters) | The exponential polynomial test and the estimates with unrestricted characters. |
| dependency | [C3062](Yin_C_A3062_v1.md#decision-reviewed-two-entries) | The uniform version of C2708 for varying lists and the derivation of the commuting bounds (2)–(3). |
| review | [R3058](../audits/reviews/Yin_R_A3058_v1.md#finding) | Independent check of both continuations, the derivative bound on the arc, rounding, real comparisons and commuting tests. |
