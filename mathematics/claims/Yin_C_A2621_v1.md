---
author: Yin
---

# Simultaneous dyadic Fourier coefficients for a function and its reciprocal with an integrable comparison

On 30 December 2026 UTC I investigated the comparison of two circle variables for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
The aim is to read that comparison by reflection of one argument, while retaining finite logarithms for the denominator and even power estimates for polynomials in the single function.
The arithmetic constraint concerns every Fourier coefficient of the function **and its reciprocal**.
This construction uses real-valued functions on a torus, with no group rank assumption.

## Statement

Take normalized Haar measure on the two-torus in angles \(\theta,\phi\), and put \(x=\cos\theta,\ y=\cos\phi\).
Use natural logarithms and write
\[
  \ell(v)=\log(e^{10}+v),\qquad h(v)=\ell(v)(\log\ell(v))^2,\qquad
  N(m)=1+\|m\|_\infty .
\]
There is a strictly positive smooth function \(f\), invariant under simultaneous negation of the angles, with these properties.

1. For some positive integer \(C\) and \(c>0\), the Fourier coefficients of both \(f\) and \(f^{-1}\) satisfy
   \[
        2^{C N(m)}\widehat {f^{\pm1}}(m)\in\mathbb Z,\qquad
        |\widehat {f^{\pm1}}(m)|\le C\exp\big(-c\sqrt{N(m)/h(N(m))}\big).
                                                                        \tag{1}
   \]
2. With \(\delta(\theta,\phi)=f(\theta,\phi)-f(-\theta,\phi)\) and \(a(\theta,\phi)=\delta(\theta,\phi)+\delta(\phi,\theta)\), one has
   \[
               \log|a|\in L^1,\qquad
               \delta/a=\mathbf1_{\{x>y\}}\quad\text{almost everywhere}.
                                                                        \tag{2}
   \]
3. For every nonzero complex polynomial in \(f\) with Laurent polynomial coefficients in the two circle variables, the resulting function has no point where all derivatives, including order zero, vanish.
   In particular its absolute value has mass \(O(t^\gamma)\) through \(t\downarrow0\) for some \(\gamma>0\).
   One can take uniform constants and exponent over coefficient vectors of norm one at fixed monomial support.

There is a threshold for (2).
It is impossible to have (2) if \(f\) itself satisfies the decay bound in (1) with \(h(v)\) replaced by \(\ell(v)\).
This restriction concerns the indicated comparison, without any dyadic condition.

## Argument

### Flat functions and two analytic branches

For \(0<s\le1\) set
\[
     L(s)=\log(e^{10}/s),\qquad
     b(s)=\frac{1}{sL(s)(\log L(s))^2}.
\]
It is integrable near zero by substitution of \(L(s)\).
Set
\[
 s_\pm=\left|\sin\frac{\theta\pm\phi}{2}\right|,\qquad
 w=\begin{cases}
       \exp(-b(s_+)-b(s_-)),&x>y,\\
       0,&x\le y .
    \end{cases}
\]
The product \(2s_+s_-\) is \(|x-y|\).
Both sine magnitudes have the ordinary absolute sine law of a uniform angle, since \(\theta\pm\phi\) modulo \(2\pi\) is uniform.
Consequently \(-\log w\) on \(x>y\) has finite integral.
Both magnitudes are unchanged by simultaneous negation and are exchanged by reflection of one angle.

We first describe an analytic family, then choose its member arithmetically.
Use a complex parameter \(W\) independent of the angles, complex angles \(\zeta,\xi\) and a variable \(\rho\) on the two sheets
\[
       \rho^2=2-\cos\zeta,\qquad
       |\operatorname{Im}\zeta|,\ |\operatorname{Im}\xi|<3,\qquad |W|<3.
\]
Use bounded holomorphic functions there, periodic in the angles, with the symmetry \((\zeta,\xi)\mapsto(-\zeta,-\xi)\) at fixed \(\rho,W\), real at real arguments and real \(\rho\).
Only entire expressions restricted to this domain and uniform limits of them are needed.
Write
\[
       \Psi=\rho+ W(\sin\zeta\sin\xi+H),\qquad
                \|H\|_\infty\le\epsilon_0 ,                            \tag{3}
\]
where \(\epsilon_0>0\) will be sufficiently small and absolute.
On the real torus use the positive square root and \(W=w\).
Write \(\psi\) for this evaluation of \(\Psi\), and \(f=e^\psi\).

For each fixed real \(0\le W\le1\) on this sheet the function \(H\) of the real angles has all derivatives of order at most two bounded by \(C_0\epsilon_0\) by the Cauchy estimates on a fixed neighborhood.
Its part odd in the first angle is odd also in the second.
This part vanishes when either angle is a multiple of \(\pi\).
Integrate its mixed derivative from nearest such multiples in each variable to bound its absolute value by \(C_1\epsilon_0|\sin\theta\sin\phi|\).
On \(x>y\) the reflected arguments use the same \(W=w\).
The exponential has derivative bounded above and away from zero on the bounded real range in (3).
Thus there
\[
                  |\delta|\asymp w|\sin\theta\sin\phi| .
\]
Off this region the difference vanishes.
The swapped difference covers the other region, so (2) follows by integrability of the logarithm of the absolute sine and the estimate on \(w\).

### Smoothness and decay

On \(x>y\) put \(s=\min(s_+,s_-)>0\).
In a complex polydisk of radii \(c_0 s\) about the two angles, use for each sine its local sign on the real slice.
The continued values differ from their positive center values by relative errors at most \(C_2 c_0\).
For \(c_0\) sufficiently small this gives
\[
        \operatorname{Re} b(s_\pm^{\rm cont})\ge b(s_\pm)/2 .
\]
Indeed the logarithms in the denominator change by \(O(c_0)\), using the branch near each positive value and \(L(s_\pm)\ge10\).
The continuation of \(w\) has modulus at most \(e^{-b(s)/2}\).
The positive square root also continues on these disks.
Putting \(f_0=\exp\sqrt{2-\cos\theta}\), the Cauchy estimates give, for any derivative of total order \(n\),
\[
   |\partial^n(f^{\pm1}-f_0^{\pm1})|
       \le C_3 n! (C_3/s)^n \exp(-b(s)/2).
\]
The right side tends to zero faster than any power of \(s\) for fixed \(n\).
The differences extend smoothly by zero with all jets zero on the boundary.
For instance at a boundary point \(s\) is at most a constant times the distance to that point, so the derivative assertions follow successively by difference quotients.

For \(n\ge1\) and \(v\ge1\),
\[
             v^n e^{-c_1 v/h(v)}\le (C_4 n h(n))^n .
\]
For \(v\le n^2\) use \(h(v)\le C_5 h(n)\) and maximize with the latter constant in the exponential.
For \(v> n^2\), \(c_1v/h(v)\ge n\log v\) for all sufficiently large \(n\), since \(\sqrt v/(h(v)\log v)\to\infty\).
Enlarging the constant treats the remaining \(n\).
Since \(b(1/v)\asymp v/h(v)\), including the analytic background yields
\[
                      \|\partial^n f^{\pm1}\|_\infty
                      \le (C_6 n^2 h(n))^n .                            \tag{4}
\]
Integrate by parts in an angle of maximal frequency, taking \(n\) the integer part of a sufficiently small positive constant times \(\sqrt{N(m)/h(N(m))}\).
This gives the decay in (1), absorbing bounded frequencies in the constant.

### Polynomial tests

The analytic background \(f_0\) is transcendental over the Laurent variables.
Indeed in one variable \(u=e^{\mathrm i\theta}\) an algebraic relation would make \(e^z\) algebraic over \(\mathbb C(z)\) near a generic value \(z=\sqrt{2-(u+u^{-1})/2}\), since \(u\) is algebraic over this field.
Clearing denominators and continuing would give a nonzero polynomial relation in \(z,e^z\) on the whole plane, impossible by taking \(z\) to positive real infinity and comparing the highest exponential.
The independent second variable cannot give a relation, by separating Laurent coefficients.

If a nonzero polynomial test as in the statement were flat at a boundary point, substitution of \(f_0\) would give a real analytic function with zero jet there, contrary to transcendence.
In either open region \(f\) is real analytic.
A flat point there would give vanishing on that whole connected component by the identity principle, hence flatness at a boundary point by continuity of all derivatives.
Such a boundary exists because the torus is connected and the opposite region is nonempty.

For completeness, near each point some directional derivative of a real or imaginary part of the polynomial test is bounded away from zero, possibly the value itself.
The direction can be chosen by evaluating a nonzero homogeneous Taylor term.
This remains true on a small box for nearby coefficient vectors.
For derivative order \(j>0\), on each parallel segment a subset of length measure \(m_0>0\) where the absolute value is at most \(t\) contains \(j+1\) points separated by at least \(m_0/(4j)\), by successive deletion of intervals.
The divided difference at the points is \(O_j(t m_0^{-j})\) and is the derivative somewhere divided by \(j!\).
This bounds \(m_0\) by \(C t^{1/j}\).
Use Fubini, and a finite cover of the torus times the compact coefficient sphere, to obtain the uniform assertion.
This argument also applies in any fixed number of variables for a family without flat points.

### An exponential lower bound for a moment matrix

Use one representative \(m\) of each pair \(m,-m\) of integer frequencies with \(\|m\|_\infty\le n\), including zero once.
Write \(e_m=\cos(m_1\theta+m_2\phi)\).
The Fourier coefficients of a real function with the prescribed symmetry are exactly its integrals against these functions, repeated at opposite frequencies.
For real linear combinations \(P,Q\) of these cosines, normalize the combined Euclidean norm of their coefficient vectors to one.
Uniformly for (3) and \(n\ge1\) I claim
\[
           \int w\,|e^\psi P-e^{-\psi}Q|^2\,dm_{\mathbb T^2}
                   \ge e^{-C_7 n}.                                    \tag{5}
\]
Here \(m_{\mathbb T^2}\) denotes Haar probability.
We use continuation on both sheets to avoid dependence on a possible ill-conditioned approximation of the exponential by trigonometric quotients.

We give the quantitative continuation argument.
If an analytic function is bounded by \(M\) on a disk of radius \(4r\) and by \(\epsilon\le M\) on its central horizontal interval of length \(r\), then on the disk of radius \(r\) it is bounded by
\[
                        C M^{1-\gamma}\epsilon^\gamma
\]
for absolute \(C,\gamma>0\), with \(0<\gamma<1\).
Indeed interpolate at \(l+1\) equally spaced points on that interval for \(l\ge1\).
The \(j\)-th Lagrange denominator has modulus \((r/l)^l j!(l-j)!\) and the numerator at most \((3r/2)^l\).
Thus the interpolating polynomial is bounded by \(C_8^l\epsilon\) there.
The contour remainder using the circle at radius \(4r\) is at most \(2M(3/7)^{l+1}\) by the Cauchy formula with the nodal polynomial.
One can use slightly smaller circles and pass to the bound if the domain is open.
Balancing the two terms by an integer \(l\) gives the assertion, with the zero case by the identity principle.
Along a fixed path admitting a uniform radius, take successive centers within \(r/2\) of the previous center.
The estimate iterates a bounded number of times, only changing \(C,\gamma\).

Take a small fixed closed rectangle around \((\pi/3,2\pi/3)\) inside \(x>y\).
On it \(w\) is bounded below.
Let \(\epsilon\) now denote the square root of the integral in (5) and suppose \(\epsilon\le1\).
The function \(U=e^\psi P-e^{-\psi}Q\) and its first derivatives there are bounded by \(e^{C_9 n}\) by (3) and the degree bounds.
On an inner rectangle it follows that
\[
                         |U|\le e^{C_{10}n}\epsilon^{1/2}.
\]
Indeed an absolute value \(a>0\) persists to within a factor two on a disk of radius \(c a e^{-C_9 n}\) after adjusting the derivative bound and the fixed constant, giving the assertion by integration.

Keep \(\phi\) fixed in its inner interval.
In the complex first angle start at \(\pi/3\), move along the real axis to zero, then along the imaginary axis toward \(\mathrm i\operatorname{arcosh}2\), make a small circle around that point and return on the reverse path.
On this path \(s_+,s_-\) continue as \(\sin((\phi+\zeta)/2),\sin((\phi-\zeta)/2)\), respectively.
On the straight portions their real parts are bounded below by a positive constant, and their moduli are bounded above by two.
These bounds with a small relaxation hold uniformly on the circle and in a sufficiently small neighborhood of the entire path.
There \(L\) and \(\log L\) use the branches from positive arguments and \(w\) is a single-valued holomorphic function of modulus less than three.
For example one can keep the real parts of the two sines above \(1/3\) and their moduli below \(5/2\), so \(\operatorname{Re}L>9\) and \(|b|<1/10\).
The path switches the sign of \(\rho\) by the simple zero of \(2-\cos\zeta\).
It avoids all branch points.
The continued \(U\) is bounded by \(e^{C_{11}n}\) in disks of uniform radius along the path by the strip bounds on (3) and the polynomials.
The preceding disk estimate therefore bounds both determinations on a possibly smaller real rectangle by \(e^{C_{12}n}\epsilon^{\gamma_1}\) for some \(\gamma_1>0\).

On the two sheets the real values of \(\Psi\) differ by \(2\sqrt{2-x}+O(\epsilon_0)\), bounded away from zero.
The two rows \((e^\Psi,-e^{-\Psi})\) have a uniformly bounded inverse as a two-row matrix.
Thus \(P,Q\) both obey the last bound there up to a constant.
Propagate it for the trigonometric polynomials alone first in one angle along the real circle and then in the other, using the disk estimate and their strip bound \(e^{C_{13} n}\).
It gives a global bound \(e^{C_{14}n}\epsilon^{\gamma_2}\) for some \(\gamma_2>0\).
Orthogonality of the cosines gives \(\int(|P|^2+|Q|^2)\ge1/2\), proving (5).

### Simultaneous rounding

Start with \(H=0\).
At step \(n\ge1\), write \(v\) for the combined real coefficient vector of \(P,Q\) at degrees through \(n\), now of arbitrary norm.
Consider the change
\[
     \Psi_v=\Psi+W(e^\Psi P-e^{-\Psi}Q),                              \tag{6}
\]
where the polynomials are evaluated at the complex angles, and \(\Psi\) is the function **before** the change.
Let \(T(v)\) list the real cosine integrals of \(e^{\psi_v}\) and \(e^{-\psi_v}\) through that degree on the real torus.
The derivative \(T'(0)\) is precisely the Gram matrix in (5), since the second list differentiates with the negative sign.
In particular its inverse has norm at most \(e^{C_7 n}\).

The change of \(H\) on the full domain in (3) has supremum norm at most \(e^{C_{15}n}\|v\|\) by (6).
On the ball \(\|v\|\le e^{-C_{15}n}\), the second derivative of \(T\) has norm at most \(e^{C_{16}n}\).
In fact the two differentiated factors of the linear perturbation have norms at most \(3e^{C_{15}n}\) on unit directions, the real exponentials are uniformly bounded there and the number of entries is \(O((1+n)^2)\).
These constants are independent of earlier steps as long as (3) persists.

Choose \(C_{17}\) so large that for \(r_n=e^{-C_{17}n}\),
\[
 e^{C_{15}n}r_n\le \epsilon_0 2^{-n},\qquad
 e^{(C_7+C_{16})n}r_n\le1/2 .
\]
Every target \(t\) within \(r_n e^{-C_7 n}/2\) of \(T(0)\) is attained on this ball.
Indeed \(v\mapsto v+T'(0)^{-1}(t-T(v))\) has derivative norm at most \(1/2\) there and sends zero within \(r_n/2\) of zero.
The contraction principle gives the assertion.

Keep all earlier moments unchanged and round every new one to the nearest multiple of \(2^{-C_{18}n}\).
At step one include the zero frequency.
Taking a sufficiently large integer \(C_{18}\) puts the Euclidean rounding error within the stated bound because there are only \(O((1+n)^2)\) entries.
This specifies (6) at each step.
The changes preserve the symmetry and reality, and the functions \(H\) converge uniformly on the complex domain to a bounded holomorphic function with norm at most \(\epsilon_0\).
Every prescribed integral is unchanged thereafter and passes to the limit by uniform convergence on the real torus.
Increasing the integer \(C\) in (1) gives both required bounds.

### Why the logarithm in the rate matters

Suppose instead the decay bound holds for \(f\) with \(\ell\) in place of \(h\).
Termwise differentiation gives
\[
                     \|\partial_\theta^n f\|_\infty
                              \le (C_{19}n^2\ell(n))^n \qquad(n\ge1).
\]
To see this retain half the exponential decay as a summable factor.
For \(N=N(m)\le n^4\) use \(\ell(N)\le C_{20}\ell(n)\) and maximize \(N^n\exp(-c_2\sqrt{N/\ell(n)})\).
For \(N>n^4\) one has \(c_2\sqrt{N/\ell(N)}\ge n\log N\) for all sufficiently large \(n\), and the finitely many smaller orders can be absorbed as in (4).

If (2) holds, \(\delta=0\) on \(x<y\) by continuity.
For \(\phi\) in a fixed small interval near \(\pi/2\), every first-angle derivative of \(\delta\) is zero at \(\theta=\phi\).
At \(\theta=\phi-s\) with \(s>0\) small one has \(x>y\), hence \(a=\delta\) there.
Taylor's estimate and \(n!\ge(n/e)^n\) give
\[
                     |a|\le (C_{21} s n\ell(n))^n .
\]
Choose \(n=\lfloor c_3/(s\log(1/s))\rfloor\) with \(c_3>0\) small enough.
The bound implies \(-\log|a|\ge c_4/(s\log(1/s))\) for all sufficiently small \(s\), contradicting (2) by integration.
The replacement in the threshold assertion is thus impossible.

### Scope of the comparison

On 30 December 2026 UTC I compared the earlier dyadic examples of C504 and C2316, the regularity thresholds in C1393 and the cyclic coefficient of C2571.
Following the discovery check in C2516 I searched for dyadic Fourier approximations, compactly supported smooth functions and logarithmic determinants with rapidly decreasing coefficients.
The proof above derives the estimates directly.
The nontrivial comparison uses a reflection of the coefficient, which is outside the individual polynomial test in part 3.

## Current assessment

[Selected decision](#decision-reviewed-simultaneous-rounding)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T22:20 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two dyadic Fourier series for reciprocal functions, an actual comparison with integrable denominator, uniform power sublevels and the obstruction at the indicated decay threshold. |
| argument | [Argument](#argument) | Flat boundary estimates, analytic continuation on two sheets, the uniform Gram bound, dyadic correction and the sublevel and threshold proofs. |
| support | [C504](Yin_C_A0504_v1.md#decision-reviewed-sparse-resampling) | Comparison only with dyadic coefficients on a solvable group. |
| support | [C2316](Yin_C_A2316_v1.md#decision-reviewed-amenable-series) | Comparison only with a rapidly decreasing conditional series. |
| support | [C1393](Yin_C_A1393_v1.md#decision-reviewed-logarithmic-threshold) | Comparison only with thresholds for smooth classes in abelian algebras. |
| support | [C2571](Yin_C_A2571_v1.md#decision-reviewed-single-modulus) | The earlier cyclic absolute value in a divergent system. |

### Decision reviewed-simultaneous-rounding

| Field | Value |
| --- | --- |
| date | 2026-12-30T22:23 |
| status | proved |
| reason | Both Fourier lists are corrected with one uniformly convergent holomorphic perturbation. The comparison, the absence of flat polynomial tests, the prescribed decay and the separate obstruction at the faster rate hold with the stated quantifiers. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two dyadic Fourier series for reciprocal functions, an actual comparison with integrable denominator, uniform power sublevels and the obstruction at the indicated decay threshold. |
| argument | [Argument](#argument) | Flat boundary estimates, analytic continuation on two sheets, the uniform Gram bound, dyadic correction and the sublevel and threshold proofs. |
| support | [C504](Yin_C_A0504_v1.md#decision-reviewed-sparse-resampling) | Comparison only with dyadic coefficients on a solvable group. |
| support | [C2316](Yin_C_A2316_v1.md#decision-reviewed-amenable-series) | Comparison only with a rapidly decreasing conditional series. |
| support | [C1393](Yin_C_A1393_v1.md#decision-reviewed-logarithmic-threshold) | Comparison only with thresholds for smooth classes in abelian algebras. |
| support | [C2571](Yin_C_A2571_v1.md#decision-reviewed-single-modulus) | The earlier cyclic absolute value in a divergent system. |
| review | [R2602](../audits/reviews/Yin_R_A2602_v1.md#finding) | Independent isolated review of all parts, including the quantitative continuation through the two sheets and the uniform rounding step. |
