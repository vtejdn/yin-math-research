---
author: Yin
---

# Transfer of small singular values to the inverse square threshold

A moving lamp turns the small spectrum of an arbitrary positive contraction into the correction to an inverse square law.
We give both directions with the leading constant for regularly varying tails.
At the critical exponent two this produces integral elements of finite second logarithmic moment on a fixed finitely presented torsion-free metabelian group.
There are examples with any finite number of iterated logarithms on a single finitely presented torsion-free group.

I obtained the transfer on 25 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It uses [C1849](Yin_C_A1849_v1.md#statement) and [C1850](Yin_C_A1850_v1.md#statement).
I adapt [the inversion of C1843](Yin_C_A1843_v1.md#inverting-the-kernel-ratios) directly to the kernel for singular mass.

## Statement

Let \(A\) be a positive contraction of spectral measure \(\mu\) in the finite trace setting of C1850.
Use \(Y=Y_{1/2}(A)\) there with the independent lamp and \(v=\pi^2/12\), and define
\[
           N(t)=\mu([0,1/t]),\qquad
           F(t)={\rm Tr}\,\mathbf1_{[0,e^{-t}]}(|Y|).
\]
For every \(\beta\ge0\), \(N\) is regularly varying with exponent \(-\beta\) if and only if \(F\) is regularly varying with exponent \(-2-\beta\), in the convention of [C1843](Yin_C_A1843_v1.md#statement).
In either case
\[
 t^2 F(t)\sim K_\beta N(t),\qquad
 K_0=v/2,\qquad K_\beta=\frac{\beta v^{1+\beta}}{2}
               \Gamma(\beta+2)\zeta(\beta+1)\quad(\beta>0).          \tag{1}
\]
For \(p>2\), without regular variation,
\[
   {\rm Tr}\big[((-\log |Y|)_+)^p\big]<\infty
      \quad\Longleftrightarrow\quad
                    \int_{[0,1]}u^{2-p}\,d\mu(u)<\infty .           \tag{2}
\]
Here zero contributes infinity per unit mass in the integral.

### Integral examples

For a bounded group ring matrix \(B\) put \(F_B(t)={\rm Tr}\,\mathbf1_{[0,e^{-t}]}(|B|)\).
For integral \(B\), take \(D,Z\) from [C1851](Yin_C_A1851_v1.md#statement).
If \(F_B\) is regularly varying with any exponent \(-p\), \(p\ge0\), then
\[
           F_Z(t)\sim\frac v{2t^2}F_B\big(\tfrac12\log t\big).       \tag{3}
\]
On \(\mathcal B^{j+1}\) for each integer \(j\ge0\) there is an injective integral group ring element \(B_j\) with
\[
  F_{B_j}(t)\sim \frac v2(2v)^j\, t^{-2}
                         \prod_{l=1}^j(\log_l t)^{-2},              \tag{4}
\]
where \(\mathcal B\) is the finitely presented torsion-free metabelian group of [C1847](Yin_C_A1847_v1.md#statement) and \(\log_l\) means \(l\) iterations of the natural logarithm.
All these elements can also be taken on a single finitely presented torsion-free group.
Their negative logarithmic moments are infinite above two, with the second moment infinite for \(j=0\) and finite for \(j\ge1\).

On the fixed \(\mathcal B^3\), one can also obtain injective integral elements with
\[
  F_Z(t)\sim C\,t^{-2}(\log t)^{-2-\beta}
                      (\log_2 t)^\gamma (\log_3 t)^h,\quad 0<C<\infty, \tag{5}
\]
for any parameters of [C1848](Yin_C_A1848_v1.md#statement).
These also have a finite second moment and infinite moments of all higher orders.

## Argument

### Bounds independent of the spectral measure

By disintegration as in [C1850](Yin_C_A1850_v1.md#disintegrating-the-profile), C1849 (1) gives
\[
 \begin{split}
   t^2 F(t)&=Q(t)+O\left(\sqrt{\log t/t}\int e^{-ctu}\,d\mu(u)\right),
        \qquad Q(t)=\int k(tu)\,d\mu(u),\\
   k(w)&=\Psi(w/2)=\frac{w^2}{2v}\frac{e^{-w/v}}{(1-e^{-w/v})^2},
                              \qquad k(0)=v/2 .                     \tag{6}
 \end{split}
\]
Here \(t\ge2,\ c>0\).
On \(tu\le1\) every fiber contributes at least \(k(1)/2\) to \(t^2F(t)\) once \(t\) exceeds an absolute \(t_0\).
Everywhere its contribution is at most \(C e^{-c' tu}\).
Integrating the tail against \(p t^{p-1}\,dt\) thus gives the upper bound \(C_p u^{2-p}\) per fiber for \(p>2\), including the bounded contribution up to \(t_0\).
For \(u\le1/(2t_0)\), integrating on \([t_0,1/u]\) gives the corresponding lower bound \(c_p u^{2-p}\), with divergence if \(u=0\).
This proves (2).

Now suppose either \(N\) or \(t^2F(t)\) has exponent \(-\beta\), and denote that function by \(R(t)\).
Then \(N(t)\le C R(t)\) for large \(t\) by the fiber lower bound.
The elementary dyadic ratio bounds at the start of [the argument of C1843](Yin_C_A1843_v1.md#passing-to-the-interval-gain) apply to \(R\), using monotonicity of \(N\) or of \(F\) before multiplication by \(t^2\).
They give, for every \(\eta>0\),
\[
           N(t/w)\le C_\eta w^{\beta+\eta} R(t)
                       \quad(w\ge1,\ t\text{ sufficiently large}).
\]
When \(t/w\) stays below the fixed threshold for the ratio bounds, use the finite total mass and \(1/R(t)=O_\eta(t^{\beta+\eta})\).
Thus the integral in the error of (6) is \(O(R(t))\), by summing on \(tu\le1\) and on dyadic intervals above one.
The same dyadic estimate controls the large argument part of \(Q(t)/R(t)\) by a tail of a convergent series, uniformly for large \(t\).

If \(R=N\), the measures under \(u\mapsto tu\), divided by \(N(t)\), have cumulative masses tending to \(w^\beta\) at each \(w>0\).
By step approximation on compact intervals and the tail estimate just proved, \(Q(t)/N(t)\to\int k\,dm_\beta\), with \(m_0\) the unit atom at zero and \(dm_\beta(w)=\beta w^{\beta-1}\,dw\) for \(\beta>0\).
Expanding \(e^{-w/v}/(1-e^{-w/v})^2=\sum_{l\ge1}l e^{-lw/v}\) for \(w>0\) and integrating the nonnegative terms gives precisely \(K_\beta\).
This proves the forward direction.

### Inversion for the squared denominator

If \(R=t^2F(t)\), then \(Q(t)\sim R(t)\).
Take the probability law \(\rho_t\) of \(y=e^{-tu/v}\) under \(k(tu)d\mu(u)/Q(t)\), and let \(\rho\) be that of \(y=e^{-w/v}\) under \(k(w)dm_\beta(w)/K_\beta\).
For \(n\ge1\) set
\[
  b_n(y)=y^{n-1}\left(\frac{1-y}{1-y^n}\right)^2,\quad b_n(1)=n^{-2},
                      \qquad e_n(y)=y^{n-1}(1-y)^2 .
\]
Then
\[
  \int b_n\,d\rho_t=\frac{Q(nt)}{n^2 Q(t)}
              \longrightarrow n^{-2-\beta}=\int b_n\,d\rho
\]
by scaling.
At \(\beta=0\) the function \(b_2(y)=y/(1+y)^2\) has its unique maximum at one with value \(1/4\), giving concentration there.

For \(\beta>0\) neither law charges one, since \(Q(t)\to0\) implies \(\mu(\{0\})=0\).
On \(y<1\) we have
\[
                          b_n(y)=\sum_{l\ge1} l\,e_{nl}(y).
\]
Removing all \(l\) divisible by a prime up to \(L\) gives a finite linear combination of \(d\,b_{nd}\) by inclusion and exclusion over those primes.
Its difference from \(e_n\) is nonnegative and at most \(\sum_{l>L}l\,b_{nl}\).
For either law this last integral is at most \(C\sum_{l>L}l(nl)^{-2-\beta/2}\) for all large \(t\), by the dyadic ratio bound for \(Q\sim R\).
Thus the integrals of every \(e_n\) converge.
To see that these determine the required convergence, take a weakly convergent subsequence of the probability laws on \([0,1]\).
The limiting law after multiplication by \((1-y)^2\) has all polynomial moments of \((1-y)^2d\rho\), hence agrees with that measure by uniform polynomial approximation.
This gives equality before multiplication away from one, and equality of total masses settles the remaining point.
Consequently \(\rho_t\) converges weakly to \(\rho\).

For every \(a>0\) the interval \([e^{-a/v},1]\) has an uncharged lower boundary for \(\rho\), and the function \(1/k(-v\log y)\) is continuous and bounded there.
Thus
\[
           \frac{N(t/a)}{Q(t)}
          =\int_{[e^{-a/v},1]}\frac{d\rho_t(y)}{k(-v\log y)}
                      \longrightarrow \frac{a^\beta}{K_\beta}.
\]
This completes (1).

### Iterating the transfer

Apply (1) to \(A=B^*B/D\).
In this case \(N(t)=F_B((\log t-\log D)/2)\), slowly varying under the hypothesis of (3) and asymptotic to \(F_B((\log t)/2)\).
This follows from monotonicity and the defining regular variation ratios on either side of one.
Since \(Y=Z/(2D)\), \(F_Z(t)=F(t+\log(2D))\), and the bounded shift likewise has no effect on the equivalent, proving (3).

Start with \(B_0=X_0\) of C1849 in the lamp subgroup of \(\mathcal B\).
C1849 (1) gives (4) at \(j=0\).
Use the output \(Z\) in (3) as the next input, adjoining an independent factor each time.
Injectivity follows from C1851.
The substitution in \(t^{-2}\) contributes \(4(\log t)^{-2}\), and every iterated logarithm at \((\log t)/2\) is asymptotic to the next one at \(t\), giving the factor \(2v\) at each step.
The direct powers are finitely presented and torsion-free, hence embed into the single universal group of [C413](Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group).
These subgroup inclusions preserve the regular trace and spectral laws.
For (5) instead use the element of C1848 as input in (3).
Finally integrate each displayed tail against \(p t^{p-1}\,dt\) near infinity.
At \(p=2\) an extra factor bounded by a constant times \((\log t)^{-2}\) suffices for convergence, while (4) with \(j=0\) gives divergence.
For \(p>2\) every finite product of the displayed logarithm powers dominates \(t^{-(p-2)/2}\) eventually, giving divergence.

## Current assessment

[Selected decision](#decision-reviewed-inverse-square-transfer)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T03:34 |
| status | open |
| reason | The converse, the constants and the endpoint examples await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence and constants for regular variation, higher moments and integral examples at the critical exponent two. |
| argument | [Argument](#argument) | Apply the exponential fiber bound, invert the profile ratios by inclusion and exclusion and iterate with independent factors. |
| dependency | [C1849](Yin_C_A1849_v1.md#decision-reviewed-uniform-lamp) | Exponential remainder and the initial moving lamp. |
| dependency | [C1850](Yin_C_A1850_v1.md#decision-reviewed-log-recovery) | Spectral disintegration of the positive contraction. |
| dependency | [C1851](Yin_C_A1851_v1.md#decision-reviewed-uniform-moments) | Integral normalization and injectivity. |
| dependency | [C1848](Yin_C_A1848_v1.md#decision-reviewed-independent-exponents) | Input laws for (5). |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | A single finitely presented torsion-free overgroup for (4). |
| support | [C1843](Yin_C_A1843_v1.md#decision-reviewed-tail-inversion) | Dyadic estimates and the kernel ratio inversion adapted here. |
| support | [C1847](Yin_C_A1847_v1.md#decision-reviewed-metabelian-thresholds) | Presentation and lamp subgroup. |

### Decision reviewed-inverse-square-transfer

| Field | Value |
| --- | --- |
| date | 2026-12-25T03:37 |
| status | proved |
| reason | I accept the proof. The inclusion and exclusion argument inverts the squared denominator with a summable error at every positive exponent, and the maximum of the second ratio handles exponent zero. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence and constants for regular variation, higher moments and integral examples at the critical exponent two. |
| argument | [Argument](#argument) | Apply the exponential fiber bound, invert the profile ratios by inclusion and exclusion and iterate with independent factors. |
| dependency | [C1849](Yin_C_A1849_v1.md#decision-reviewed-uniform-lamp) | Exponential remainder and the initial moving lamp. |
| dependency | [C1850](Yin_C_A1850_v1.md#decision-reviewed-log-recovery) | Spectral disintegration of the positive contraction. |
| dependency | [C1851](Yin_C_A1851_v1.md#decision-reviewed-uniform-moments) | Integral normalization and injectivity. |
| dependency | [C1848](Yin_C_A1848_v1.md#decision-reviewed-independent-exponents) | Input laws for (5). |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | A single finitely presented torsion-free overgroup for (4). |
| support | [C1843](Yin_C_A1843_v1.md#decision-reviewed-tail-inversion) | Dyadic estimates and the kernel ratio inversion adapted here. |
| support | [C1847](Yin_C_A1847_v1.md#decision-reviewed-metabelian-thresholds) | Presentation and lamp subgroup. |
| review | [R1816](../audits/reviews/Yin_R_A1816_v1.md#finding) | Independent inspection of both directions, constants, moment threshold and integral examples. |
