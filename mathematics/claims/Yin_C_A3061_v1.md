---
author: Yin
---

# A smooth reciprocal pair with an arbitrarily small change under reflection about a moving axis

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route), I investigated on 2 January 2027 UTC two occurrences of the smooth diagonal term.
The reflection used for the comparison in C2621 and the reflection used below have different axes.
An added even term can vary very little under the second reflection while leaving the first comparison intact.
I keep its amplitude as an independent complex variable when rounding the Fourier coefficients.

## Statement

### Prescribing the small change

Use the two-torus in angles \(\theta,\phi\), with Haar probability, and write
\[
           x=\cos\theta,\quad y=\cos\phi,\qquad
           \sigma(\theta,\phi)=(\theta,\theta-\phi).
\]
For \(j\ge1\) set
\[
    E_j=\{|\theta-\pi|\le 2^{-j-1},\quad
                    |\phi-\pi/3|\le 1/20\}
\]
using distances modulo \(2\pi\).
For **any** sequence of positive numbers \(\epsilon_j\) there is a positive smooth real function \(f\), invariant under simultaneous negation of the two angles, with these properties.

1. With \(N=1+\|m\|_\infty\), \(h(N)=\log(e^{10}+N)(\log\log(e^{10}+N))^2\),
   \[
        2^{C N}\widehat{f^{\pm1}}(m)\in\mathbb Z,\qquad
             |\widehat{f^{\pm1}}(m)|\le C\exp(-c\sqrt{N/h(N)}).         \tag{1}
   \]
   Here \(C\ge1\) is an integer and \(c>0\), independent of the sequence.
   Both functions are uniformly bounded.

2. With
   \[
         \delta=f(\theta,\phi)-f(-\theta,\phi),\qquad
         a(\theta,\phi)=\delta(\theta,\phi)+\delta(\phi,\theta)
   \]
   we still have \(\log|a|\in L^1\) and \(\delta/a=\mathbf1_{\{x>y\}}\) almost everywhere.

3. The law of \(R_f=f/(f\circ\sigma)\) has no atoms, but
   \[
                    |\log R_f|\le\epsilon_j
                             \quad\text{on }E_j\quad(j\ge1).          \tag{2}
   \]

4. On \(\mathbb R^2\), for every finite list of exponential polynomials \(B_j\) of C2708, not all identically zero, \(\sum_{j=0}^d B_j f^j\) has no flat point.
   This means that at each point some derivative, possibly of order zero, is nonzero.
   The same assertion holds for every limit of functions constructed below in the topology of uniform convergence of all derivatives.
   Every sequence in the construction has a convergent subsequence in this topology.

There is no assertion of atomlessness for a limiting ratio.
The family in the last assertion is the one given by the construction, with arbitrary positive inputs \(\epsilon_j\).

## Argument

### An even amplitude

Use
\[
  \beta(t)=
       \begin{cases}
           \exp(-1/t),&t>0,\\
           0,&t\le0,
       \end{cases}
       \qquad
  r(\theta)=1+\cos\theta,\qquad
  b(\theta)=\sum_{k\ge1} b_k\beta(r(\theta)-4^{-k})
\]
with \(0<b_k\le 2^{-k-3}\min(1,\epsilon_1,\ldots,\epsilon_k)\).
It follows that \(0\le b\le1/8\) and \(b(\theta)>0\) except at \(\theta=\pi\) modulo the period.
For \(r(\theta)\le4^{-j}\) the sum uses only \(k>j\), so \(2b(\theta)\le\epsilon_j\).
This holds throughout \(E_j\), since \(1-\cos t\le t^2/2\).

Uniformly for \(k\) and \(n\ge1\),
\[
    \left\|\partial_\theta^n\beta(r(\theta)-4^{-k})\right\|_\infty
                               \le n!(C_1 n)^n .                      \tag{3}
\]
Indeed when \(t=r(\theta)-4^{-k}>0\), use a complex disk about \(\theta\) of radius \(c_1 t\).
With a fixed small \(c_1>0\), the continued argument differs from \(t\) by at most \(t/2\), since the sine is bounded on a fixed strip and \(t\le2\).
Thus the real part of its reciprocal is at least \(c_2/t\).
Cauchy estimates give \(n!(c_1t)^{-n}\exp(-c_2/t)\), whose supremum has the stated bound.
For each fixed derivative this estimate gives vanishing at the interface by extension by zero, including all derivatives there.
The sum for \(b\) converges in every derivative norm.
Every limit under coordinatewise convergence of the \(b_k\) has the same estimates with \(b_k\ge0\), and at any zero of that limit all its derivatives vanish, by termwise evaluation.

On the complex path used in the proof of C2621 (5), starting near \(\pi/3\), moving to zero and encircling \(i\operatorname{arcosh}2\), the functions \(r(\zeta)-4^{-k}\) stay in a right half-plane bounded away from zero.
Indeed \(1+\cos\zeta\ge3/2\) on the real segment, is at least two on the imaginary segment, and is near three on the small circle.
This persists in a fixed tube about the path.
Using the analytic positive-argument formula for \(\beta\) there gives a single-valued holomorphic continuation of \(b\) bounded by \(1/8\), also for every allowed sequence of amplitudes.

### Adding a parameter before the rounding

Use \(w=w(\theta,\phi)\) of C2621, zero for \(x\le y\), and otherwise
\[
     w=\exp\{-B(s_+)-B(s_-)\},\quad
     s_\pm=\left|\sin\frac{\theta\pm\phi}{2}\right|,\qquad
     B(s)=\frac{1}{s\log(e^{10}/s)(\log\log(e^{10}/s))^2}.
\]
In the complex domain of C2621 (3) add an independent variable \(b_*\) with \(|b_*|<2\).
Thus \(|\operatorname{Im}\zeta|,|\operatorname{Im}\xi|<3\), \(\rho^2=2-\cos\zeta\), \(|W|<3\), on both sheets for \(\rho\).
Use the family
\[
       \Psi=\rho+b_*\cos\xi+
                    W(\sin\zeta\sin\xi+H),\qquad \|H\|_\infty\le\eta  \tag{4}
\]
with \(H\) holomorphic, periodic in the angles, invariant under their simultaneous negation at fixed \(\rho,W,b_*\), and real for real arguments.
Choose \(\eta>0\) sufficiently small independently of all \(b_k\).
On the real torus evaluate at the positive square root, \(W=w,\ b_*=b(\theta)\), writing \(\psi\) for the result and \(f=e^\psi\).
The family is uniformly bounded in both signs of the exponential.
The desired symmetry is preserved.
At fixed real \(W,b_*\), the term \(b_*\cos\xi\) is even in each angle.
Both \(w\) and \(b(\theta)\) are unchanged by reflecting the first angle.
As in C2621 after (3), the odd part of \(H\) in the first angle is odd also in the second.
Its mixed derivative is bounded by \(C_2\eta\) by Cauchy estimates at the real angles, uniformly for the actual parameters.
Integrating from the nearest multiples of \(\pi\) bounds this part by \(C_3\eta|\sin\theta\sin\phi|\).
Hence on \(x>y\)
\[
                 |\delta|\asymp w|\sin\theta\sin\phi|,
\]
and \(\delta=0\) on \(x\le y\).
C2621's integrability of \(B(s_\pm)\) and of the logarithms of the sines proves property 2.

### Uniform derivative estimates

At \(W=w\), with the positive root and with \(b_*\) still independent, write \(G_\pm=\exp(\pm\Psi)\).
The proof of C2621 (4) applies uniformly for \(|b_*|\le1\).
In its complex polydisks of radii \(c_0\min(s_+,s_-)\) in \(x>y\), the added background factor \(\exp(\pm b_*\cos\xi)\) is uniformly bounded.
The difference from the new background \(\exp(\pm(\rho+b_*\cos\phi))\) still contains the factor \(w\) times a uniformly bounded holomorphic factor there.
This gives smooth extension of the difference by zero with all jets zero at \(x=y\).
It also gives, with \(n=|\alpha|\) the total angle order and \(|b_*|\le1/2\),
\[
  \|\partial^\alpha\partial_{b_*}^jG_\pm\|_\infty
            \le C_4^{j+1} j! n! (C_4 n h(n))^n                         \tag{5}
\]
by the same maximization as in C2621 before (4) and the Cauchy estimate in \(b_*\).
Take the last power to be one at \(n=0\).
The vanishing of the difference jets includes the \(b_*\) derivatives.

Now substitute \(b(\theta)\).
In jets of order \(n\ge1\) use the ordinary Taylor coefficients from (5), replacing the increment of \(b_*\) by
\[
             \sum_{k=1}^n b^{(k)}(\theta)\,u^k/k!
\]
for first angle increment \(u\).
At order \(n\), a term using angle order \(m\) in (5) and \(j\) increments with orders \(k_i\ge1\) has \(m+\sum_i k_i=n\).
The multinomial coefficient for the two angle derivatives in (5) is at most \(2^m\).
After division by the Taylor factorials, (3) and (5) thus bound each such product by \((C_5 n h(n))^n\).
The number of terms is at most exponential in \(n\), by counting ordered compositions and splits of \(m\).
Multiplying by the angle factorials gives
\[
             \|\partial^\alpha f^{\pm1}\|_\infty
                            \le (C_6 n^2 h(n))^n .
\]
Integrating by parts in an angle of maximal frequency as after C2621 (4) proves the decay in (1).
All derivatives of \(f-\exp(\rho+b(\theta)\cos\phi)\) vanish at \(x=y\).

### The simultaneous rounding with the extra variable

Here are the changes needed in the proof of C2621 (5) and (6).
Take \(P,Q\) real linear combinations of \(\cos(m_1\theta+m_2\phi)\), one per pair \(\pm m\) through maximum degree \(n\ge1\) and including the constant once.
For combined coefficient norm one we have
\[
        \int w\,|e^\psi P-e^{-\psi}Q|^2\,dm_{\mathbb T^2}
                                  \ge e^{-C_7 n}.                     \tag{6}
\]
Indeed \(w\) is bounded below on the same small rectangle about \((\pi/3,2\pi/3)\).
If the square root of the integral is \(a_0\le1\), the first derivative bound \(e^{C_8 n}\) on the linear combination inside the absolute value gives a supremum bound \(e^{C_9 n}a_0^{1/2}\) for that combination on the inner rectangle by the disk integration in C2621.
Continue in the first variable at fixed second angle along the path above.
There \(w\) has the single-valued continuation of modulus less than three checked in C2621, and \(b\) has the continuation checked here.
Only \(\rho\) switches sheets.
The combination is bounded by \(e^{C_{10}n}\) in disks of uniform radius about the path on the continued sheets.
The iterated disk estimate in the proof of C2621 (5) bounds both determinations on a smaller rectangle by \(e^{C_{11}n}a_0^{\gamma_1}\) for a fixed \(\gamma_1>0\).
The two rows \((e^\Psi,-e^{-\Psi})\) form a matrix with uniformly bounded inverse there because the two real exponents differ by \(2\sqrt{2-x}+O(\eta)\).
Hence \(P,Q\) satisfy the same bound up to a constant on this rectangle.
Propagating for \(P,Q\) alone around the two real circles gives a global bound \(e^{C_{12}n}a_0^{\gamma_2}\) with \(\gamma_2>0\).
Since \(\int(|P|^2+|Q|^2)\ge1/2\), this proves (6).

Starting at \(H=0\), at step \(n\) make the perturbation
\[
                \Psi_v=\Psi+W(e^\Psi P-e^{-\Psi}Q)
\]
using \(\Psi\) before the perturbation and allowing arbitrary real coefficient vector \(v\) of the pair.
Use **independent** \(W,b_*\) in this holomorphic formula.
For the moment map \(T(v)\) use the actual values \(W=w,\ b_*=b(\theta)\), taking the cosine integrals through degree \(n\) of both signs of the exponential.
Symmetry makes them the real Fourier coefficients.
The derivative at zero has quadratic form the integral in (6), by the negative sign on the second list.
Its inverse has norm at most \(e^{C_7 n}\).
As in C2621 (6), the increment of \(H\) on the full domain has norm at most \(e^{C_{13}n}\|v\|\), by the strip bound on the cosines and both exponentials.
For \(\|v\|\le e^{-C_{13}n}\), the second derivative of \(T\) has norm at most \(e^{C_{14}n}\) by the same two factors of this linear variation and the polynomial number of coordinates.
These bounds are uniform in the allowed \(b\) and in the preceding \(H\).

Take \(r_n=e^{-A n}\) with \(A\) large enough for
\[
       e^{C_{13}n}r_n\le \eta 2^{-n},\qquad
       e^{(C_7+C_{14})n}r_n\le 1/2 .
\]
As in the contraction argument there, \(v\mapsto v+T'(0)^{-1}(t-T(v))\) contracts the closed ball of radius \(r_n\) into itself when \(\|t-T(0)\|\le r_ne^{-C_7 n}/2\).
Keep the earlier moments and round the new ones, including zero at step one, to the nearest multiple of \(2^{-C_{15}n}\).
The last bound on the displacement holds for a sufficiently large integer \(C_{15}\), since there are \(O((1+n)^2)\) entries.
This constructs the increments with the required symmetry and reality.
The \(H\)'s converge uniformly on the full domain to a holomorphic function bounded by \(\eta\).
Every rounded moment persists in the limit.
Increasing a common integer \(C\) gives (1).

### The distribution under the second reflection

For \(\theta\) other than \(0,\pi,\pm 2\pi/3\) modulo \(2\pi\), write
\[
  A_\theta(\phi)=w(\theta,\phi)
            \big(\sin\theta\sin\phi+H(\theta,\phi,\rho,w,b(\theta))\big),
\]
displaying the parameters in (4).
As a function of \(\phi\) this vanishes outside the open arc \(\cos\phi<\cos\theta\), is analytic inside, and is flat at the two endpoints.
It is not identically zero there.
Indeed by simultaneous negation its difference at \(\phi,-\phi\) equals the change in \(\psi\) under negating the first angle, which is nonzero inside the arc when \(\sin\phi\ne0\).
The endpoints \(\pm\theta\) are disjoint from \(0,2\theta\), the endpoints for \(A_\theta(\theta-\phi)\).

Between successive endpoints the function
\[
 \log R_f=b(\theta)(\cos\phi-\cos(\theta-\phi))+
                   A_\theta(\phi)-A_\theta(\theta-\phi)                \tag{7}
\]
is analytic.
It cannot be constant on such an arc.
With both added terms inactive, this follows from \(b(\theta)>0\) and the nonconstant trigonometric difference.
With exactly one active, a constant identity would express that term on an open interval by an analytic trigonometric expression.
The identity would hold on its entire active arc by analyticity, so flatness at an endpoint would force this term to vanish identically.
With both active, either endpoint of the interval is an endpoint for just one term, while the other is analytic across it.
The same argument from the interior would extend the first term analytically through its flat endpoint, again impossible.
Thus every level set has length zero on these slices, and integration in \(\theta\) gives atomlessness.
On \(E_j\), both added terms vanish since \(|\theta-\pi|\le1/4\) and \(|\phi-\pi/3|\le1/20\) give \(\cos\theta<\min(\cos\phi,\cos(\theta-\phi))\).
Now (2) follows from \(2b\le\epsilon_j\).

### No flat point, including in the closure

From any sequence take a subsequence with convergent \(b_k\) at each index, and with \(H\) converging on compact subsets in the domain of (4).
For the latter assertion, use the common Cauchy bounds in local charts on closed disks inside larger ones.
Convergence on countable dense sets by successive subsequences then gives uniform convergence on compact sets by finite nets, and convergence in each derivative by Cauchy's formula.
For the angle functions the uniform estimates on every derivative likewise give convergence along a further subsequence in all derivatives on the real torus.
The pointwise formula for the limit uses the limiting \(H,b\).
The estimates and boundary jets above still hold.
We prove the assertion for these limits and for the functions themselves.

First consider the background \(G=\exp(\rho+b(\theta)\cos\phi)\).
At a zero of \(b\) its jets agree with those of \(\exp\sqrt{2-\cos\theta}\).
The latter admits no nonzero exponential polynomial relation by C2709 (4) and its proof.
Analyticity therefore excludes a flat point there for the indicated test on \(G\).
At a fixed \(\theta\) with \(b(\theta)>0\), take the least order of a \(\theta\) derivative for which some \(B_j\) has nonzero restriction as a function of \(\phi\) after differentiation.
Such an order exists by analyticity.
In differentiating the test to that order and restricting to this \(\theta\), all lower derivatives of coefficients disappear.
A flat point would therefore give a zero jet in \(\phi\) for an entire function
\[
                    \sum_j D_j(\phi)\exp(j(\rho+b(\theta)\cos\phi)),
\]
where the \(D_j\) are exponential polynomials in \(\phi\), some nonzero.
It would vanish identically.
At \(\phi=i y\), \(y\to+\infty\), the coefficient of the highest surviving index has modulus at least \(e^{-C y}\) eventually, by collecting frequencies and taking the dominant real exponential times a nonzero polynomial.
All coefficients grow at most exponentially in \(y\).
The factor \(\exp(b(\theta)\cosh y)\) grows faster, a contradiction after division by the highest exponential.
This excludes a flat point for the background everywhere.

On \(x\le y\) the jets of \(f\) agree with those of \(G\).
On \(x>y\), at fixed \(\theta\), every \(\theta\) derivative of the test on \(f\) is real analytic in \(\phi\) on the component of the slice.
This holds by (4) since the derivatives of \(b\) there are just fixed numbers.
At a flat point each of these analytic functions has zero jet, so all vanish throughout that interval.
All mixed derivatives then vanish at its endpoint by smoothness.
Such an endpoint exists on the real line even if \(\theta=0\) modulo the period.
There \(x=y\), contradicting the result for \(G\).
This proves property 4.

## Current assessment

[Selected decision](#decision-reviewed-amplitude)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T09:22 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A smooth single coefficient and reciprocal with simultaneous dyadic bounds, the comparison of the two cosines and an atomless quotient as close to one as prescribed on fixed sets, with nonflatness for all limits. |
| argument | [Argument](#argument) | An independent holomorphic parameter for the additional term, continuation to the second sheet, two regions for each reflection and analyticity in the second angle. |
| dependency | [C2621](Yin_C_A2621_v1.md#decision-reviewed-simultaneous-rounding) | The integrable weight and estimates in (3)–(4), disk propagation along a path and the simultaneous rounding argument in (5)–(6). |
| dependency | [C2709](Yin_C_A2709_v1.md#decision-reviewed-minor-scales) | Exponential polynomial independence of the analytic background in the proof of (4). |
| support | [C2708](Yin_C_A2708_v1.md#decision-reviewed-uniform-characters) | Meaning of exponential polynomial and of a flat point. |

### Decision reviewed-amplitude

| Field | Value |
| --- | --- |
| date | 2027-01-02T09:27 |
| status | proved |
| reason | Uniform estimates before substitution allow simultaneous dyadic rounding. The two sets of endpoints exclude atoms for the constructed ratios. Slice analyticity and the background test exclude flat points also for limits. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A smooth single coefficient and reciprocal with simultaneous dyadic bounds, the comparison of the two cosines and an atomless quotient as close to one as prescribed on fixed sets, with nonflatness for all limits. |
| argument | [Argument](#argument) | An independent holomorphic parameter for the additional term, continuation to the second sheet, two regions for each reflection and analyticity in the second angle. |
| dependency | [C2621](Yin_C_A2621_v1.md#decision-reviewed-simultaneous-rounding) | The integrable weight and estimates in (3)–(4), disk propagation along a path and the simultaneous rounding argument in (5)–(6). |
| dependency | [C2709](Yin_C_A2709_v1.md#decision-reviewed-minor-scales) | Exponential polynomial independence of the analytic background in the proof of (4). |
| support | [C2708](Yin_C_A2708_v1.md#decision-reviewed-uniform-characters) | Meaning of exponential polynomial and of a flat point. |
| review | [R3056](../audits/reviews/Yin_R_A3056_v1.md#finding) | Independent check of all four properties, including the prescribed regions, simultaneous estimates and the distinct scope of the two limiting assertions. |
