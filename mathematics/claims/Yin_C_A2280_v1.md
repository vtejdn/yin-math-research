---
author: Yin
---

# Regular marked readings for almost exponentially decreasing coefficients

The two failures in [C2277](Yin_C_A2277_v1.md#the-two-readings) can be seen with the **regular trace** of one torsion-free free group and the actual group coefficients at both addresses.
We change a single input letter by a small amount in absolute coefficient sum, keeping every prescribed finite order of the diagonal arithmetic tests.
The new input has infinite support.
There is a sharp boundary at one derivative for the size of the change and a second boundary at exponent one for its logarithmic Fourier decay.

I obtained the construction for Yin on 29 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S111](../strategies/Yin_S_A0111.md#route) and [S110](../strategies/Yin_S_A0110.md#route).
It combines the free product test with a change of angular coordinate built from the [flat function of C1393](Yin_C_A1393_v1.md#a-flat-function-and-the-two-square-roots).

## Statement

### Two small changes of a cyclic unitary

Work on \(\Gamma=\mathbb F(h,\alpha,\beta)\) with the regular trace and summed matrix trace.
For \(U=\sum_{n\in\mathbb Z} u_n h^n\) put
\[
          \|U\|_{1,s}=\sum_n(1+|n|)^s |u_n|,\qquad
          \ell(t)=\log(e+t).
\]
Use any positive integers \(D,H\) as in C2277.
There are two choices of unitary \(U\) of this form with all the conclusions of [C2277](Yin_C_A2277_v1.md#statement) for the corresponding states under the substitution
\[
               g\mapsto U,\qquad \alpha\mapsto\alpha,\qquad
               \beta\mapsto\beta .                                  \tag{1}
\]
In particular the arithmetic tests are on the indicated rings \(R_d\) after (1) in each factor.
The repeated copies of \(g\) give tensor powers of \(U\).
The matrix \(B\) becomes \(1-U\).

* In one case \(1-U\) has strictly positive irrational nullity and a trigger without any response at some multiplicity.
* In the other all complex word matrices in (1) have exactly their free group ranks.
  Yet \(1-U\) is injective with logarithmic integral \(-\infty\), every individual delay is finite and their weighted sum diverges.

For both choices, simultaneously for every \(\lambda>1\), one has
\[
 |u_n|\le C_\lambda\exp\big(-c_\lambda |n|/\ell(|n|)^\lambda\big),
 \qquad
 \lim_{H\to\infty}\ \sup_{D\ge1}\|U-h\|_{1,s}=0
                                      \quad(0\le s<1).               \tag{2}
\]
The positive Fourier constants may depend on the example.
The first \(H\) powers in both directions have the same traces as those of \(h\).

### Genuine coefficients at every time

For any fixed rectangular Laurent polynomial matrix \(T(h)\) contractive on the circle, use \(T(U)\) with any fixed choice of the columns of [C2254 v2](Yin_C_A2254_v2.md#a-rational-choice-of-columns).
In the formulas for \(R_l,B_l,L_l\) use the regular calculus on \(\Gamma\), extending the sum for \(L_l\) to all group elements.
The readings of C2277 at \(\beta,\alpha\beta\alpha^{-1}\) are ordinary group coefficients here.
As \(H\to\infty\), uniformly in \(D\) and in **all** times \(l\), the two coefficient lists of \(R_l,B_l\) converge in \(\ell^2(\Gamma)\) to the lists for \(T(h)\).
The Laplacians converge in \(\ell^1(\Gamma)\) and \(S_l/(1+S_l)\) converges at both addresses, with \(S_l\) the partial sum of the \(v\) readings in [C2274](Yin_C_A2274_v1.md#agreement-of-the-walks).

### Boundaries

Neither failure for \(1-U\) can occur for a circle-valued \(U\) with \(\|U-h\|_{1,1}<1\).
Nor can either failure occur with the first bound of (2) at \(\lambda=1\), regardless of the constant, with the convention that an identically zero matrix has integral nullity and logarithmic integral zero.
Here the two excluded phenomena are a fractional nullity and a divergent omitted-zero logarithm.

In particular \(U\) in each construction has infinite support, and \(a(1-U)\) for \(a=2^{40}\) is outside the actual integral group ring.
The substitution in (1) does not intertwine the group diagonal with the ambient group diagonal.
Thus the arithmetic and approximation properties here leave a gap to both original Tasks.

## Argument

### Prescribing the angular law

Identify \(h\) with \(e^{i\theta}\) on the circle, using Haar probability \(\omega=d\theta/(2\pi)\).
For \(s\) away from zero modulo \(2\pi\) define
\[
 R_0(s)=(2-2\cos s)^{-1},\quad Y(s)=\exp R_0(s),\quad
 f(s)=\exp(-\exp Y(s)),\quad
 T_0(s)=\pi\frac{\int_0^s f(v)\,dv}{\int_0^\pi f(v)\,dv}.
\]
Give \(f\) value zero at zero.
By [C1393](Yin_C_A1393_v1.md#a-flat-function-and-the-two-square-roots) it is smooth and flat there.
The function \(T_0\) is odd, strictly increasing and satisfies \(T_0(s+2\pi)=T_0(s)+2\pi\).
Its derivative is nondecreasing on \([0,\pi]\).
The image \(\nu\) of \(\omega\) under this angular map is symmetric and atomless, with
\[
              \int\log|1-e^{it}|\,d\nu(t)=-\infty .
\]
Indeed \(0<T_0(s)\le C s f(s)\) for small positive \(s\).

Choose \(L\ge H\) so large that
\(\sum_{n>L} n^2 2^{-\lfloor n/D\rfloor}<1/(100(H+1))\).
Set \(\rho=\sqrt2/(100(L+1)^3)\).
Take \(b=\rho\) for the first choice and \(b=0\) for the second.
Use the [rounding in C2277](Yin_C_A2277_v1.md#moment-rounding-with-dyadic-denominators) with targets \(b+\rho\nu_n\) for \(n>L\), where \(\nu_n=\int\cos(nt)\,d\nu(t)\).
This gives \(m_n=0\) through \(L\), the same dyadic denominator and odd prime conditions, and errors at most \(n 2^{-\lfloor n/D\rfloor}/2\) afterwards.
Put
\[
 \begin{split}
       A(t)&=1-b-\rho+
                2\sum_{n\ge1}(m_n-b-\rho\nu_n)\cos(nt),\\
       d\mu&= b\,d\delta_0+\rho\,d\nu+A\,d\omega .
 \end{split}
\]
The tail has exponential decay for each fixed \(D\), so \(A\) is real analytic.
The first \(L\) terms cost at most \(4L\rho\) in value and \(2L(L+1)\rho\) in first derivative.
Thus \(1/2\le A\le2\) and
\[
       \|A-1\|_\infty+\|A'\|_\infty\le C/(H+1).
\]
The law is a probability with the prescribed moments, and its total variation distance to Haar tends uniformly to zero.

For \(0\le s\le\pi\) make the change of variable
\[
      \theta=\Phi(s)=\pi b+\rho s+\int_0^{T_0(s)} A(t)\,dt,\qquad
      p(\Phi(s))=T_0(s).
\]
This maps onto \([\pi b,\pi]\) with \(\Phi'\ge\rho>0\).
Put \(p=0\) on \([0,\pi b]\) and extend oddly with \(p(\theta+2\pi)=p(\theta)+2\pi\).
Then \(U(e^{i\theta})=e^{ip(\theta)}\) has law \(\mu\), by the plateau length and change of variables on the two open halves.
The only possible failures of analyticity on the circle are the ends of the plateau, coincident when \(b=0\).
Indeed the reflected definitions at \(\pi\) agree analytically by the even symmetries of \(f,A\) about \(\pi\).
The positive derivative of \(\Phi\) and flatness of \(T_0\) at zero give smoothness at the plateau ends, with \(U-1\) flat there.

### Almost exponential decay after the change of variable

Here the constants may depend on \(D,H\).
For small \(s>0\) put \(y=Y(s)\) and \(r=\delta s^3/y\) for a sufficiently small fixed \(\delta>0\).
On the complex disk of radius \(r\) about \(s\), the [disk calculation of C1393](Yin_C_A1393_v1.md#a-flat-function-and-the-two-square-roots) gives
\[
             |f|\le\exp(-c e^y).
\]
Indeed \(R_0\) changes by \(O(\delta/y)\), so \(Y\) changes by \(O(\delta)\) and the real part of \(\exp Y\) is at least \(e^y/2\).
Continue \(T_0\) by integrating on the disk from its real center.
Its value there is bounded by \(C\exp(-c e^y)\) by the real bound and the derivative estimate.
Thus on this disk \(|\Phi'-\rho|\le\rho/2\) for small \(s\), using the analytic primitive of \(A\) at zero.
The map is injective there by comparison on line segments with the linear map of slope \(\rho\).
Its image contains the disk of radius \(\rho r/3\) about \(\Phi(s)\) by the same comparison on the boundary and Rouché's theorem.
On that smaller disk the inverse gives \(|U-1|\le C\exp(-c e^y)\).

For derivative order \(k\ge1\) the Cauchy bound is therefore
\[
               C^{k+1} k!\big(y(\log y)^{3/2}\big)^k e^{-c e^y},
\]
since \(R_0(s)\) is comparable to \(s^{-2}\).
For every \(\lambda>1\), bound \(y(\log y)^{3/2}\) by \(C_\lambda y^\lambda\).
The maximum of \(y^{\lambda k}e^{-c e^y}\) for \(y\ge1\) occurs at \(1\) or \(ye^y=\lambda k/c\).
Together with reflection and analytic bounds on compact sets away from the plateau ends this gives the derivative estimate of [C1393 (1)](Yin_C_A1393_v1.md#statement).
Its [Fourier equivalence](Yin_C_A1393_v1.md#derivatives-and-fourier-coefficients) gives the first assertion of (2).

### Size of the change and its sharpness

The formula for \(\Phi\) gives \(\sup|p(\theta)-\theta|\le C/(H+1)\) on a period.
There is also a uniform bound on the variation of \(p'\).
On the positive moving part write \(v=T_0'(s)\).
Then
\[
  p'(\Phi(s))=\frac{v}{\rho+A(T_0(s))v}\le2,\qquad
  \frac{d}{ds}p'(\Phi(s))=
          \frac{\rho v'-A'(T_0(s))v^3}{(\rho+A(T_0(s))v)^2}.
\]
The first term in absolute value integrates to at most
\(\int_0^\infty \rho\,dx/(\rho+x/2)^2=2\) since \(v\) is nondecreasing.
The second costs at most \(4\|A'\|_\infty\int_0^\pi v\,ds\).
The plateau adds no variation and the negative part gives the same estimate.
Thus the integral of \(|U''|\) on a period is bounded independently of \(D,H\).
Twice integrating by parts yields \(|u_n|\le C/n^2\) for \(n\ne0\).
Uniform convergence of each coefficient and this summable majorant after weighting prove the second assertion of (2) for every \(s<1\).

At order one, \(\|U-h\|_{1,1}<1\) gives a continuously differentiable circle map whose derivative never vanishes by comparison with \(ie^{i\theta}\).
Every preimage of one is isolated and hence there are only finitely many.
Near each, \(|1-U|\) is bounded below by a positive constant times the angular distance, so there is no atom at zero and the logarithm is integrable.
At \(\lambda=1\) use [C1994 (1)–(2)](Yin_C_A1994_v1.md#finite-sums-with-abelian-coefficients) with the group and normal subgroup both infinite cyclic.
The regular group trace on this subgroup is unchanged in the free group.
This proves both boundary statements.

### Applying the marked tests at the regular trace

For the arithmetic and rank assertions apply the proof of [C2277](Yin_C_A2277_v1.md#decision-reviewed-diagonal-orders) to \(\mu\).
We detail the hypotheses affected by the new law.
The cyclic unitary \(U\) has full support in distribution, with Haar component bounded below by \(1/2\), and its prescribed moments satisfy exactly the denominator and prime conditions used there.
Thus the Gram embedding and free product argument apply without changing \(a,R,R_d\).
When \(b=0\) the law is atomless, as needed for the rank comparison, and the negative infinite logarithm persists by the positive weight \(\rho\) of \(\nu\).
When \(b>0\) the only atom is at one and has irrational weight \(b\), so use \(b\) for the nullity in the multiplicity argument there.
In both cases the first moment is zero.
The regular group trace on the ambient free group is the state used after substitution, and the two free marking words are unchanged.
In particular their trace pairings give exactly the coefficients at these words in the ambient group.
This proves the two failures, including the perturbation conclusions from C2277.

We detail the all-time comparison.
For every fixed \(T\) in the statement, \(\|T(U)-T(h)\|\to0\) uniformly in \(D\) by (2).
Thus all finite lists of the two walks converge in operator norm.
For \(r=\operatorname{rk}T(U)\), its distance to \(\operatorname{rk}T(h)\) is at most the number of input columns times the total variation norm of \(\mu-\omega\), by integration of the pointwise rank.
By [C1693 (1)](Yin_C_A1693_v1.md#statement) the full conjugated algebra of the cyclic factor is free from the constant matrix algebra.
Thus the [column rank calculation of C2257](Yin_C_A2257_v1.md#rank-spectral-gap-and-domination) still gives \(\min(r,j)\) and \(\min(r,j+1)\), since it uses just the support projection and the constant column projections.
The endpoint traces for both powers therefore converge uniformly in \(D\).
By the [tail estimate of C2274](Yin_C_A2274_v1.md#controlling-all-the-coefficients-at-once) for \(l\ge k\), the squared trace \(L^2\) norm of the difference from the power at \(k\) is at most the trace at \(k\) minus the endpoint trace.
First choosing \(k\) in the reference system and then \(H\) proves the uniform \(\ell^2\) comparisons.

The squared moduli of the coefficients of \(x^*x\) converge in \(\ell^1\) by Cauchy–Schwarz and convergence in \(\ell^2\).
They multiply uniformly bounded coefficient products which converge uniformly over times and group elements.
Thus the weights in [C2254 v2 (1)](Yin_C_A2254_v2.md#group-coefficients-and-the-two-walks) give absolutely converging Laplacians and the required \(\ell^1\) convergence.
For \(j>0\) the sum formula of [C2257 (4)](Yin_C_A2257_v1.md#quantitative-bounds) continues to apply.
Indeed the coefficient identities and signs pass by positive Fejér approximation of the whole matrix function \(T(U)\), preserving the contraction bound.
Its compressed moments have the same limits by the column rank formula, so the positive series calculation there has the same endpoint.
The total sums after compactification therefore converge by continuity in the rank, and monotonicity gives uniform convergence of the compactified partial sums as in C2274.
For \(j=0\) the summands are constant in time.
Their limiting value is positive if \(T(h)\ne0\), by [C2254 v2 (3)](Yin_C_A2254_v2.md#a-rational-choice-of-columns), and otherwise \(T\) is identically zero.
This also gives the uniform conclusion in that case.

Finally, finite support would satisfy the Fourier estimate at \(\lambda=1\), already excluded.
An absolutely summable sequence with integer coefficients has finite support, so multiplying \(1-U\) by \(a\) cannot put it in the ambient integral group ring.
The ambient group diagonal takes \(U\) to \(\sum_n u_n h^n\otimes h^n\), whereas \(U\otimes U\) has nonzero off-diagonal coefficients.
This distinguishes the diagonal operations even though all trace readings here are regular.

## Current assessment

[Selected decision](#decision-reviewed-angular-changes)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T07:04 |
| status | open |
| reason | I propose the regular realizations and both sharpness statements for review, particularly the smooth change at the ends of the plateau and uniformity over all times. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two regular realizations, uniform approximation in weighted sums, all-time comparisons, boundaries and support and diagonal limitations. |
| argument | [Argument](#argument) | Angular map, analytic disks, variation, weighted convergence, endpoint tests, arithmetic and all-time transfer. |
| dependency | [C1393](Yin_C_A1393_v1.md#decision-reviewed-logarithmic-threshold) | Flat function, disk estimate and equivalence of derivative and Fourier bounds. |
| dependency | [C1994](Yin_C_A1994_v1.md#decision-reviewed-shear-weights) | Integral ranks and finite logarithms at exponent one in the cyclic case. |
| dependency | [C2277](Yin_C_A2277_v1.md#decision-reviewed-diagonal-orders) | Dyadic rounding, integral and tensor tests, rank comparison, two addresses and failure alternatives with the stated law changes. |
| dependency | [C1693](Yin_C_A1693_v1.md#decision-reviewed-free-basis) | Conjugated algebra free from constants. |
| dependency | [C2254 v2](Yin_C_A2254_v2.md#decision-reviewed-two-translations) | Walks and weights, signs and the reading for the empty list of other columns. |
| dependency | [C2257](Yin_C_A2257_v1.md#decision-reviewed-three-ranges) | Ranks of the two column systems and endpoint sums. |
| dependency | [C2274](Yin_C_A2274_v1.md#controlling-all-the-coefficients-at-once) | Passage from finite times to the entire sequence. |

### Decision reviewed-angular-changes

| Field | Value |
| --- | --- |
| date | 2026-12-29T07:10 |
| status | proved |
| reason | I adopt R2247 after checking the inverse disks at the plateau, variation of the derivative, transfer of the moments and the endpoint argument for every walk time. The coefficients have infinite support, and the substitution changes the diagonal operation. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two regular realizations, uniform approximation in weighted sums, all-time comparisons, boundaries and support and diagonal limitations. |
| argument | [Argument](#argument) | Angular map, analytic disks, variation, weighted convergence, endpoint tests, arithmetic and all-time transfer. |
| dependency | [C1393](Yin_C_A1393_v1.md#decision-reviewed-logarithmic-threshold) | Flat function, disk estimate and equivalence of derivative and Fourier bounds. |
| dependency | [C1994](Yin_C_A1994_v1.md#decision-reviewed-shear-weights) | Integral ranks and finite logarithms at exponent one in the cyclic case. |
| dependency | [C2277](Yin_C_A2277_v1.md#decision-reviewed-diagonal-orders) | Dyadic rounding, integral and tensor tests, rank comparison, two addresses and failure alternatives with the stated law changes. |
| dependency | [C1693](Yin_C_A1693_v1.md#decision-reviewed-free-basis) | Conjugated algebra free from constants. |
| dependency | [C2254 v2](Yin_C_A2254_v2.md#decision-reviewed-two-translations) | Walks and weights, signs and the reading for the empty list of other columns. |
| dependency | [C2257](Yin_C_A2257_v1.md#decision-reviewed-three-ranges) | Ranks of the two column systems and endpoint sums. |
| dependency | [C2274](Yin_C_A2274_v1.md#controlling-all-the-coefficients-at-once) | Passage from finite times to the entire sequence. |
| review | [R2247](../audits/reviews/Yin_R_A2247_v1.md#finding) | Independent full check of the angular construction, weighted and uniform convergence, both boundaries, transfers and scope. |
