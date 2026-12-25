---
author: Yin
---

# All boundary exponents on one finitely presented torsion-free group

Every rational logarithmic moment threshold at least three occurs for an integral group ring element on one fixed finitely presented torsion-free group.
At each such threshold the moment itself can be either finite or infinite.
We realize every pair of exponents in [the boundary law of C1837](Yin_C_A1837_v1.md#statement), even with just two free generators on the translating edge.
For a four-term example the third moment truncated at logarithmic cutoff \(t\) grows as a positive constant times \(\log\log t\).

I obtained the constructions on 25 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They use [the metabelian presentation in C1030](Yin_C_A1030_v1.md#keeping-one-auxiliary-presentation).
For comparison [C1216](Yin_C_A1216_v1.md#fixed-coordinates-and-all-rational-thresholds) realizes rational thresholds at least two by adjoining invariant coordinates.
Here the action on the lamp characters has no nonzero periodic element.

## Statement

Let \(\Gamma=\mathcal B\times\mathbb F_2\), where
\[
  \mathcal B=\langle y,U,S\mid [y,UyU^{-1}]=1,\ [S,U]=1,\
                                  SyS^{-1}=y(UyU^{-1})\rangle .
\]
This is a finitely presented torsion-free group.
Use free generators \(v_1,v_2\) of the second factor.
Write \(F_X(t)=\tau\mathbf1_{[0,e^{-t}]}(|X|)\) for the group trace.
For every rational \(\beta\ge1\) and every integer \(m\ge0\), there is an injective \(X\in\mathbb Z\Gamma\) with
\[
             F_X(t)\sim c\, t^{-2-\beta}(\log t)^{-m\beta},
                       \qquad 0<c<\infty .                             \tag{1}
\]
The orders \(k>0\) with \(\tau((-\log|X|)_+^k)<\infty\) have supremum \(2+\beta\), attained exactly when \(m\beta>1\).

Already
\[
           X=1-\big(v_1+(1-y)v_2\big)U
           \qquad\text{has}\qquad
           F_X(t)\sim\frac{\pi^7\sqrt3}{31104\,t^3\log t}.             \tag{2}
\]

## Argument

### Two free letters

By C1030 the factor \(\mathcal B\) is torsion-free with independent commuting lamps \(U^j yU^{-j}\) and infinite cyclic shift \(U\).
The presentation and free factor give the claimed properties of \(\Gamma\).
We use only \((\mathbb Z\wr\mathbb Z)\times\mathbb F_2\) inside it.
Traces and singular laws agree by the decomposition over right cosets.
The lamp dual has independent Haar circle coordinates and the shift on the lamp group has no nonzero periodic point by finite support.
Use
\[
           X=B-(P v_1+Q v_2)U
             =B-(P+Qw)Uv,\qquad v=v_1,\quad w=v_2v_1^{-1}
\]
with \(B,P,Q\) nonzero integral Laurent polynomials in the lamps.
The two letters \(v,w\) are a free basis by inverse substitution.
All three polynomials are nonzero almost everywhere on the lamp dual, for instance by induction on the variable count using the univariate root bound and Fubini.
Thus the free quotient \(B^{-1}(P+Qw)\) has nonscalar modulus almost everywhere.
This gives the setting of [C1833](Yin_C_A1833_v1.md#statement), including injectivity from [C1825](Yin_C_A1825_v1.md#statement).
For fixed \(X\) a translation of \(t\) by the logarithm of its largest coefficient modulus does not change an equivalent of the form (1).

At a fixed lamp point put
\[
       R=|P|^2+|Q|^2,\quad D=\big||P|^2-|Q|^2\big|,\quad W=D/R .
\]
We use examples with \(W>0\) almost everywhere.
In the free trace the squared modulus of \(P+Qw\) has law \(R+2|P Q|\cos\theta\) at uniform angle.
The scale \(s\) for its quantile at \(p=1-q\) satisfies
\[
           q=\frac{s}{\sqrt{s^2+2Rs+D^2}},
\]
by integrating \(s/(s+R+2|P Q|\cos\theta)\) with the substitution \(\tan(\theta/2)\).
Solving for its positive root and restoring \(B\) gives the logarithmic quantile
\[
 f_{1-q}=\tfrac12\log\left(
            \frac{\sqrt{q^2 R^2+(1-q^2)D^2}+qR}{1+q}
                 \right)-\log|B| .
\]
Thus the lower endpoint observable and the mean slope in [C1832](Yin_C_A1832_v1.md#statement) are
\[
 f_1=\tfrac12\log D-\log|B|,\qquad
 h(1-q)=\frac{1}{2(1-q^2)}
       \left(\mathbb E\frac1{\sqrt{q^2+(1-q^2)W^2}}-1\right).          \tag{3}
\]
Indeed subtracting \(f_1\) gives half the difference between
\(\operatorname{arsinh}(q/(W\sqrt{1-q^2}))\) and \(\operatorname{artanh} q\).
Differentiate for \(0<q<1\), where the derivative is bounded locally uniformly in \(W\).

### Producing the powers and logarithms

Choose positive integers \(b,r,k\).
Use \(k b\) distinct lamp coordinates \(x_{ij}\), \(1\le i\le k,\ 1\le j\le b\), all distinct from \(y\).
Set
\[
 E_i=\sum_{j=1}^b ((1-x_{ij})(1-x_{ij}^{-1}))^r,\quad
 E=\prod_{i=1}^k E_i,\quad
 B=2E(1-y),\quad P=1+E^2,\quad Q=1-E^2.
\]
Here \(E\ge0\) is nonconstant and positive almost everywhere.
Then \(D=4E^2,\ R=2(1+E^4)\).
The endpoint observable is \(-\log|1-y|\), of mean zero and asymptotic variance \(\pi^2/12\) by [C1216](Yin_C_A1216_v1.md#an-independent-weight-with-small-drift), since its shifts are independent.
Therefore we are at the finite lower end of C1837 at \(u=0\).

Write \(\alpha=b/(4r)>0\).
The distribution of \(W\) satisfies
\[
           \Pr(W\le z)\asymp z^\alpha(\log(1/z))^{k-1}
                           \qquad(z\downarrow0).                       \tag{4}
\]
Indeed \(W=2E^2/(1+E^4)\) is comparable to \(E^2\) by boundedness.
On each group of \(b\) coordinates use angles uniform on \([-\pi,\pi]\).
The largest absolute angle divided by \(\pi\) has distribution function \(x^b\) on \([0,1]\), so its \(b\)-th power \(U_i\) is uniform.
Comparison of the chord with the absolute angle gives \(E_i^2\asymp U_i^{4r/b}\).
The \(U_i\) are independent, and the product of \(k\) independent uniforms has distribution function \(z\sum_{j=0}^{k-1}|\log z|^j/j!\) on \(0<z\le1\), as in [C1832](Yin_C_A1832_v1.md#volume-estimates).
This proves (4).

The expectation in (3) is comparable for small \(q\) to
\[
      \mathbb E\frac1{\max(q,W)}
             =1+\int_q^1\Pr(W\le z)\frac{dz}{z^2}.
\]
Thus for \(\alpha<1\) the slope is comparable to \(q^{\alpha-1}(\log(1/q))^{k-1}\), by substituting \(v=\log(1/z)\) and integrating the increasing exponential times a power.
For \(\alpha=1\) it is comparable to \((\log(1/q))^k\).
For \(\alpha>1\) it tends to a strictly positive finite limit by domination with \(1/W\) and \(W<1\) almost everywhere.
Since C1837 (1) already gives a leading equivalent, these comparisons determine its two exponents uniquely.
Use the following choices.

* For \(\beta>1\), choose \(b,r\) so \(b/(4r)=1/\beta\) and set \(k=m+1\).
* For \(\beta=1,\ m\ge1\), take \(r=1,\ b=4,\ k=m\).
* For \(\beta=1,\ m=0\), take \(r=1,\ b=5,\ k=1\).

Equation (3) of C1837 gives (1) and the threshold behavior in all cases.

### A four-term example

Take \(B=P=1,\ Q=1-y\), with \(y=e^{i\theta}\).
Now \(D=|2\cos\theta-1|,\ R=3-2\cos\theta\).
For the endpoint observable, factor \(y^2-y+1\) to get
\[
 f_1=\tfrac12\left(\log|y-e^{i\pi/3}|+\log|y-e^{-i\pi/3}|\right).
\]
Its mean is zero, and it has independent translates.
Using the circle expansion in C1216 gives variance
\[
 V_*=\tfrac12\sum_{n\ge1}\frac{\cos^2(n\pi/3)}{n^2}
       =\frac{\pi^2}{36}.
\]
Indeed the squared cosine equals one on multiples of three and \(1/4\) otherwise.

There are two simple zeros of \(2\cos\theta-1\), each with absolute derivative \(\sqrt3\), and \(R=2\) there.
Thus the distribution of \(W\) has a continuous density from the right at zero with limiting value \(4/(\pi\sqrt3)\).
This follows by the four one-sided changes of variables with absolute derivative of \(W\) approaching \(\sqrt3/2\), each with angular density \(1/(2\pi)\).
For any fixed small \(\epsilon>0\),
\[
 \int_0^\epsilon\frac{dz}{\sqrt{q^2+(1-q^2)z^2}}
       =\frac{\operatorname{arsinh}(\epsilon\sqrt{1-q^2}/q)}
                   {\sqrt{1-q^2}}\sim\log(1/q).
\]
Outside this interval the integrand is uniformly bounded as \(q\downarrow0\).
Squeezing the density between constants arbitrarily close to its limit on sufficiently short intervals in (3) gives
\[
             h(1-q)\sim \frac{2}{\pi\sqrt3}\log(1/q).
\]
Use C1837 with \(\beta=m=1,\ K=\pi\sqrt3/2\).
The leading constant is \(K\pi^2 V_*^2/12=\pi^7\sqrt3/31104\), proving (2).
For the negative logarithm truncated above at \(t\), the third moment grows as three times this constant times \(\log\log t\) by integrating \(3s^2 F_X(s)\).

## Current assessment

[Selected decision](#decision-reviewed-realized-boundaries)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T02:30 |
| status | open |
| reason | The realization of all exponents, the embedding and the four-term constant await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Realization of all rational boundary exponents and logarithmic degrees in one finitely presented torsion-free group, and an exact four-term example. |
| argument | [Argument](#argument) | Two free letters, independent blocks of lamps, the lower endpoint slope and the circle computation. |
| dependency | [C1837](Yin_C_A1837_v1.md#decision-reviewed-boundary-asymptotics) | Leading slope and spectral constants and behavior at the threshold. |
| dependency | [C1833](Yin_C_A1833_v1.md#decision-reviewed-inverse-cube) | Two free letters and normalization. |
| dependency | [C1832](Yin_C_A1832_v1.md#decision-reviewed-endpoint-slopes) | Mean slope and distribution of a product of uniforms. |
| dependency | [C1825](Yin_C_A1825_v1.md#decision-reviewed-free-weights) | Injectivity on two levels. |
| dependency | [C1216](Yin_C_A1216_v1.md#decision-reviewed-lamp-thresholds) | Haar logarithm and comparison with invariant coordinates. |
| dependency | [C1030](Yin_C_A1030_v1.md#decision-reviewed-fixed-enlargement) | The torsion-free finitely presented metabelian group and its shifts. |

### Decision reviewed-realized-boundaries

| Field | Value |
| --- | --- |
| date | 2026-12-25T02:34 |
| status | proved |
| reason | I accept the proof. The independent lamps give every required distribution exponent. The absence of nonzero periodic elements concerns the discrete character group of the lamp dual, as used in the Fourier test. The four-term constant and both behaviors at every threshold follow. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Realization of all rational boundary exponents and logarithmic degrees in one finitely presented torsion-free group, and an exact four-term example. |
| argument | [Argument](#argument) | Two free letters, independent blocks of lamps, the lower endpoint slope and the circle computation. |
| dependency | [C1837](Yin_C_A1837_v1.md#decision-reviewed-boundary-asymptotics) | Leading slope and spectral constants and behavior at the threshold. |
| dependency | [C1833](Yin_C_A1833_v1.md#decision-reviewed-inverse-cube) | Two free letters and normalization. |
| dependency | [C1832](Yin_C_A1832_v1.md#decision-reviewed-endpoint-slopes) | Mean slope and distribution of a product of uniforms. |
| dependency | [C1825](Yin_C_A1825_v1.md#decision-reviewed-free-weights) | Injectivity on two levels. |
| dependency | [C1216](Yin_C_A1216_v1.md#decision-reviewed-lamp-thresholds) | Haar logarithm and comparison with invariant coordinates. |
| dependency | [C1030](Yin_C_A1030_v1.md#decision-reviewed-fixed-enlargement) | The torsion-free finitely presented metabelian group and its shifts. |
| review | [R1801](../audits/reviews/Yin_R_A1801_v1.md#finding) | Independent inspection of the embedding, all boundary exponents, the four-term constant and the moment statements. |
