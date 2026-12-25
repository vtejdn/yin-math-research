---
author: Yin
---

# A uniform singular tail profile for the moving lamp with inward drift

For the one moving lamp with a coefficient between one half and one, the leading term at logarithmic depth \(t\) depends on the product of \(t\) and the deficit of the coefficient from one.
The remainder is integrable against \(t\,dt\) uniformly down to zero drift.
This makes it possible to measure a logarithmic determinant by the second logarithmic moment on a direct product.

I obtained the estimates on 25 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They use [the reflected optimum and the small drift calculation of C1216](Yin_C_A1216_v1.md#an-independent-weight-with-small-drift).
Here we need a quantitative error and the opposite sign of the log weight.

## Statement

On \(L=\mathbb Z\wr\mathbb Z\) with the bilateral shift \(U\), lamp generator \(x\) at zero and group trace \(\tau\), put
\[
 X_a=1-(1-a)(1-x)U,\qquad
 J_a(t)=\tfrac12\tau\log(|X_a|^2+e^{-2t}I),\quad
 F_a(t)=\tau\mathbf1_{[0,e^{-t}]}(|X_a|),\qquad 0\le a\le1/2 .
\]
Then \(X_a\) is injective, \(\tau\log|X_a|=0\), and for \(t\ge2\),
\[
 \begin{split}
 J_a(t)&=\frac{\Phi(at)}t+O\left(\frac{\log t}{t^2}e^{-cat}\right),\\
 F_a(t)&=\frac{\Psi(at)}{t^2}
                   +O\left(\frac{\sqrt{\log t}}{t^{5/2}} e^{-cat}\right),
 \end{split}                                                         \tag{1}
\]
with absolute constants, \(c>0\), and
\[
       v=\pi^2/12,\qquad
       \Phi(w)=\frac{w}{e^{2w/v}-1},\qquad
       \Psi(w)=\Phi(w)-w\Phi'(w)=\frac{w^2}{2v\sinh^2(w/v)} ,
       \qquad \Phi(0)=\Psi(0)=v/2 .
\]

## Argument

### Boundary corrections at the exponential root

By [C1824 (1)](Yin_C_A1824_v1.md#statement) with the scalar convention in [C1831](Yin_C_A1831_v1.md#scalar-weights-and-sharpness), the two weights are injective with integrable logarithms and the difference is injective with mean log zero.
Indeed the translated lamp coordinates are independent uniform circle variables and their shift has only constant invariant functions by the infinite character orbits.
For \(\delta=-\log(1-a)\in[0,\log 2]\) the scalar increments along the shift are independent copies of
\[
                       Z=G-\delta,\qquad G=\log|1-x|.
\]
They have mean \(-\delta\), variance \(v\) and a uniform absolute exponential moment by [C1216](Yin_C_A1216_v1.md#an-independent-weight-with-small-drift).
The invariant positive drift contribution is therefore zero.

Let \(k_t\) denote the mean gain per site for disjoint intervals of these increments at cost \(t\), as in [C1216 (7)](Yin_C_A1216_v1.md#the-interval-optimum).
At \(\delta=0\) the choice of sign there is immaterial by complementation.
For \(0<\delta\le\log 2\) take the clipped recursion of C1216 starting at \(q_0=0\),
\[
 V_j=(q_j+Z_j-t)_+,\qquad H_j=(-q_j-Z_j)_+,\qquad
 q_{j+1}=q_j+Z_j-V_j+H_j .
\]
The time averages of \(\mathbb E V_j,\mathbb E H_j\) tend respectively to \(k_t,k_t+\delta\).
For \(s>0\) small with \(\mathbb E e^{sZ}\le1\), independence of \(q_j,Z_j\) and correction of the two overshoots give
\[
  \mathbb E(e^{sq_{j+1}}-e^{sq_j})
       \le -e^{st}\mathbb E(e^{sV_j}-1)+\mathbb E(1-e^{-sH_j}).
\]
There is equality if \(\mathbb E e^{sZ}=1\).
Thus \((e^{st}-1)k_t\le\delta\) by averaging and the tangent bound.
Since \(\log\mathbb E e^{sG}=vs^2/2+O(s^3)\), one may take \(s=c_0\delta\) for an absolute \(c_0>0\), giving
\[
                     k_t\le C t^{-1}e^{-c_1 t\delta}.
\]
For sufficiently small positive \(\delta\), one can instead take the positive root
\(s=2\delta/v+O(\delta^2)\), by dividing the expansion by \(s\) and continuity across \(\delta/v\) and \(3\delta/v\).

For this root
\[
  \mathbb E(e^{sV_j}-1)\le s(1+C s)\mathbb E V_j,\qquad
  \mathbb E(1-e^{-sH_j})\ge s(1-C s)\mathbb E H_j .
\]
Indeed \(0\le V_j\le\log 2\).
Also \(\mathbb E H_j^2\le C\mathbb E H_j\) uniformly.
To see this condition on \(q_j\), writing \(H_j=(-G_j-b)_+\) for \(b=q_j-\delta\ge-\log 2\).
If \(b\ge0\), the tail of \(-G_j\) at \(b+w\), \(w\ge0\), is comparable to \(e^{-b-w}\) by the length of a circular arc.
So both conditional moments are comparable to \(e^{-b}\).
For \(-\log2\le b\le0\) the first is bounded below by the value at zero and the second is bounded above.
Taylor bounds give the two inequalities.

Averaging the equality now gives
\[
           \frac{\delta}{e^{s(t+C')}-1}
                  \le k_t\le \frac{\delta}{e^{st}-1} ,              \tag{2}
\]
by \((1+C s)/(1-C s)\le e^{C's}\) for small \(s\).

### A uniform gain estimate

Put \(h(w)=w/(e^w-1)\) with \(h(0)=1\).
Both \(h,h'\) have exponential decay on the positive half-line and are bounded near zero.
Multiplying (2) by \(t\), the two endpoints have the form
\[
               \frac{\delta}{s}\frac{t}{t+b}\,h(s(t+b)),
                                \qquad b=0,\ C' .
\]
Here \(\delta/s=v/2+O(\delta)\),
\(\delta=a+O(a^2)\), and \(s(t+b)-2at/v=O(a^2t+a)\).
The arguments are comparable to \(at\) for \(t\ge1\).
The mean value bound and exponential decay, absorbing powers of \(at\) into a smaller exponential rate, therefore give
\[
                  k_t=t^{-1}\Phi(at)+O(t^{-2}e^{-c_2 at}) .         \tag{3}
\]
For \(\delta\) bounded away from zero use the earlier exponential bound and reduce the rate.
For \(\delta=0\) use continuity of \(k_t\) in \(\delta\), immediate from the Lipschitz bound one on every normalized finite length objective.

### From the gain to the mass

Use C1824 (2) for the normalized first weight one, so
\[
               k_t\le J_a(t)\le k_{t-2z}+e^{-2z}\quad(0<2z<t).
\]
With \(z=t/4\) this gives \(0\le J_a(t)\le C e^{-c_3 at}/t\) for \(t\ge2\).
Consequently \(F_a(t)\le C e^{-c_4 at}/t^2\) by using \(J_a(t/2)\), since the integrand after subtracting \(\log|X_a|\) contributes at least \(t/2\) on the indicated event.
The same exponential bounds hold for the main terms of (1).
Thus both assertions of (1) hold for \(at\ge D\log t\) by choosing an absolute \(D\) sufficiently large and reducing the exponential rate.

For the first line at \(at<D\log t\) take \(z=B\log t\) with \(B\) fixed large enough for \(e^{-2z}\le t^{-2} e^{-c_2 at}\), at sufficiently large \(t\).
Apply (3) and use
\[
           -\frac{d}{dt}\big[t^{-1}\Phi(at)\big]=t^{-2}\Psi(at).
\]
The right side has modulus bounded by \(C t^{-2}e^{-c_5 at}\), also for arguments in \([t/2,2t]\) after reducing the rate.
This proves the first line globally.

Put \(B_a(t)=-J_a'(t)\).
By [C1216 (11)](Yin_C_A1216_v1.md#recovering-the-mass), this function is decreasing, with
\[
        B_a(t+h)-e^{-2h}\le F_a(t)\le(1+e^{-2h})B_a(t-h).
\]
At \(h=\sqrt{t\log t}\) and large \(t\), the forward average of \(B_a\) over length \(h\) at \(t+h\) bounds that value below.
The backward average at \(t-h\) bounds that value above.
Evaluate these averages by differences of \(J_a\).
Each equals
\[
  t^{-2}\Psi(at)+O\left(
            e^{-c_6 at}\left(\frac{h}{t^3}+
                   \frac{\log t}{h t^2}\right)\right)
\]
by the first line and the derivative bound on \(t^{-2}\Psi(at)\), obtained from the smoothness and exponential decay of \(\Psi,\Psi'\).
When \(at<D\log t\) the extra \(e^{-2h}\) is negligible against this error bound.
This proves the second line of (1), enlarging constants on bounded \(t\) intervals.

## Current assessment

[Selected decision](#decision-reviewed-uniform-lamp)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T03:22 |
| status | open |
| reason | Uniformity at zero drift and the integrable error in the mass estimate await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A uniform gain and spectral profile for the moving lamp with coefficient between one half and one. |
| argument | [Argument](#argument) | Relative overshoot bounds at the exponential root, interval comparisons and differentiation by monotone averages. |
| dependency | [C1216](Yin_C_A1216_v1.md#decision-reviewed-lamp-thresholds) | Lamp logarithm variance and exponential tails, interval recursion, comparison (11) and exponential root calculation modified for the other sign. |
| dependency | [C1824](Yin_C_A1824_v1.md#decision-reviewed-free-quotient) | Injectivity, log determinant and interval bounds for the normalized quotient. |
| dependency | [C1831](Yin_C_A1831_v1.md#decision-reviewed-inverse-square) | Scalar convention and the ergodicity test. |

### Decision reviewed-uniform-lamp

| Field | Value |
| --- | --- |
| date | 2026-12-25T03:25 |
| status | proved |
| reason | I accept the proof. The conditional overshoot moments bound the correction by a uniform relative error at the exponential root. The resulting profile has an integrable mass error down to zero drift. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A uniform gain and spectral profile for the moving lamp with coefficient between one half and one. |
| argument | [Argument](#argument) | Relative overshoot bounds at the exponential root, interval comparisons and differentiation by monotone averages. |
| dependency | [C1216](Yin_C_A1216_v1.md#decision-reviewed-lamp-thresholds) | Lamp logarithm variance and exponential tails, interval recursion, comparison (11) and exponential root calculation modified for the other sign. |
| dependency | [C1824](Yin_C_A1824_v1.md#decision-reviewed-free-quotient) | Injectivity, log determinant and interval bounds for the normalized quotient. |
| dependency | [C1831](Yin_C_A1831_v1.md#decision-reviewed-inverse-square) | Scalar convention and the ergodicity test. |
| review | [R1812](../audits/reviews/Yin_R_A1812_v1.md#finding) | Independent inspection of the full uniform estimates for the inward drift and zero drift endpoint. |
