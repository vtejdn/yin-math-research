---
author: Yin
---

# The gain from disjoint intervals under a small negative drift

Consider a stationary sequence with the usual square root bound on a moment of its partial sums above order two.
Charge a fixed cost per interval and maximize the sum over disjoint intervals.
A dyadic distribution of the cost controls the mean gain per site, including when a negative drift reduces the gain.
If the block sums have the Gaussian limit with independent increments, the leading term depends only on the variance and the scaled drift.

I obtained the estimates on 25 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They extend the [small drift calculation of C1216](Yin_C_A1216_v1.md#an-independent-weight-with-small-drift) to dependent sequences.
The [dyadic argument of C1789](Yin_C_A1789_v1.md#the-dyadic-bound) gives a logarithmic loss at the square root scale with second moments alone.
The higher moments and Gaussian limits of [C1829](Yin_C_A1829_v1.md#statement) motivate the hypotheses here.

## Statement

For a stationary integrable real sequence \(Z\), write \(K_N(Z,t)\) for the maximum of
\[
           \sum_I\left(\sum_{j\in I} Z_j-t\right)
\]
over disjoint nonempty intervals of sites in \([0,N)\), permitting the empty family.
For \(t>0\) put \(k_t(Z)=\lim_{N\to\infty}\mathbb E K_N(Z,t)/N\).
Suppose \(G\) is a centered stationary sequence and
\[
          \Big\|\sum_{j=0}^{m-1}G_j\Big\|_q\le B\sqrt m
                    \qquad(m\ge1)
\]
for some \(q>2,\ B>0\).
Then for any \(d\ge0\),
\[
     0\le k_t(G-d)\le C_q\frac{B^2}{t}
                      (1+dt/B^2)^{1-q/2}.                             \tag{1}
\]
As \(t\to\infty\), allow the law of \(G=G^{(t)}\) to vary with the same \(q,B\).
Suppose \(td\to a\in[0,\infty)\) and for each \(\delta>0\) and positive integer \(L\) the sums of \(G\) over \(L\) successive blocks of length \(\lfloor\delta t^2\rfloor\), divided by \(t\), converge jointly in distribution to independent centered Gaussians of variance \(\delta V\).
Then
\[
        t k_t(G-d)\longrightarrow \Phi_V(a),\qquad
        \Phi_V(a)=\frac{a}{e^{2a/V}-1}\quad(a,V>0),                  \tag{2}
\]
with \(\Phi_V(0)=V/2,\ \Phi_0(a)=0\).

## Argument

### Distributing the cost

As in [C1789 (4)](Yin_C_A1789_v1.md#inverse-minors-with-a-free-endpoint), concatenation and cutting give
\[
                0\le k_t(Z)-\mathbb E K_N(Z,t)/N\le t/N.             \tag{3}
\]
Indeed each cut costs at most one extra penalty.
Using repeated blocks of size \(N\) with a final remainder of bounded mean cost for fixed \(N\) gives the same bounds on both limits, proving existence.

Decompose each selected interval into maximal aligned dyadic intervals in the integer line.
There are at most two of any length \(l=2^j,\ j\ge0\), since a parent must cross a boundary.
Choose \(0<\eta<(q/2-1)/(q-1)\) depending only on \(q\).
For \(m_*>0\) let
\[
      w_l=c_q\min\{(l/m_*)^\eta,(m_*/l)^\eta\},
\]
with \(4\sum_l w_l\le1\) uniformly by geometric summation.
Charge \(t w_l\) to each piece, which uses at most the available cost.
Taking all positive gains among all aligned pieces bounds the optimum since the pieces used are disjoint.
There are at most \(N/l\) candidates of length \(l\).
Thus the expected gain per site is bounded by the sum over \(l\) of
\[
  \frac1l\mathbb E\left(\sum_{j=0}^{l-1}G_j-dl-tw_l\right)_+
       \le \min\left\{B l^{-1/2},
                     \frac{B^q l^{q/2-1}}{(dl+t w_l)^{q-1}}\right\}.    \tag{4}
\]
This follows from the moment hypothesis and \((u-v)_+\le |u|^q/v^{q-1}\) for \(v>0\).

For \(dt\le B^2\) take \(m_*=(t/B)^2\).
For \(dt>B^2\) take \(m_*=t/d\).
The sum over \(l\le m_*\) in both cases is at most
\[
            C_q B^q t^{1-q} m_*^{q/2-1}                                \tag{5}
\]
by the second bound with \(d\) omitted, since \(q/2-1-\eta(q-1)>0\).
For \(l>m_*\) in the first case the first bound sums to at most \(C B m_*^{-1/2}\).
In the second case the second bound with \(t w_l\) omitted sums to at most \(C_q B^q d^{1-q} m_*^{-q/2}\).
These inequalities remain valid for \(m_*<1\).
Substitution gives (1).

### Comparing block optima

Fix \(0<\epsilon<1\), \(\delta>0\), \(L\ge1\) integral and \(m=\lfloor\delta t^2\rfloor\ge1\).
Write \(N=Lm\).
Let \(D_Z(c)\) be the expectation of the optimum restricted to intervals consisting of complete blocks of length \(m\) in the given partition, at cost \(ct\) per interval, multiplied by \(t/N\).
For \(Z=G-d\) and fixed \(c>0\),
\[
 D_Z(c)\le t k_{ct}(Z),\qquad
 t k_{(c+\epsilon)t}(Z)
     \le D_Z(c)+\frac{(c+\epsilon)t^2}{N}
                  + C_q B^q \epsilon^{1-q}\delta^{q/2-1}.             \tag{6}
\]
The lower comparison follows by restriction and (3).
For the upper comparison keep the complete blocks of each selected interval and allocate \(ct\) to their interval whenever nonempty.
What remains of each original interval consists of at most two fragments of lengths at most \(m\).
Apply the dyadic argument to these fragments with \(m_*=m\) and cost \(\epsilon t\) per original interval, which suffices for four pieces per length.
All fragments are disjoint, so (5) with \(t\) replaced there by \(\epsilon t\) bounds the mean contribution per site.
Multiplication by \(t\) and the upper bound in (3) give (6).

### The comparison sequence

For \(V>0\), use independent copies of \(W=-\log|1-x|\) for Haar \(x\) on the circle, centered with variance \(v_0=\pi^2/12\) and finite absolute moments of every order as in [C1216](Yin_C_A1216_v1.md#an-independent-weight-with-small-drift).
Take \(Z_*=bW-d\) in sequence notation with \(b=\sqrt{V/v_0}\).
This centered part has the required moment bounds by expanding any even moment of order at least \(q\), since a singleton index gives zero.
Its normalized block sums have the required joint limit by the same expansion.
For a fixed order only pairs survive after normalization, giving the Gaussian moments, and distinct blocks are independent.
The characteristic function argument at the end of C1829 gives convergence in distribution.
By rescaling C1216 (15),
\[
 t k_{ct}(Z_*)=t b\, k_{ct/b}(W-d/b)
        \longrightarrow (b^2/c)\Phi_{v_0}(ca/b^2)
        =c^{-1}\Phi_V(ca) .                                         \tag{7}
\]
For \(V=0\) take \(Z_*=-d\), for which the same conclusion holds directly.

For each fixed \(\delta,L,c\), \(D_Z(c)-D_{Z_*}(c)\to0\).
Indeed the vectors of block sums divided by \(t\) have the same limit, with additive drift \(-\delta a\) in each component.
The optimum divided by \(t\) is a continuous maximum of finitely many affine functions of this vector and is uniformly integrable by the moment bounds.
Also \(t^2/N\to1/(L\delta)\).
By (6) at \(c=1-\epsilon\) for \(Z\), then the lower comparison for \(Z_*\), the upper limit of \(t k_t(Z)\) is at most
\[
   (1-\epsilon)^{-1}\Phi_V((1-\epsilon)a)
       +1/(L\delta)+C_q B^q\epsilon^{1-q}\delta^{q/2-1}.
\]
Enlarge \(B\) if necessary to cover both sequences.
Using (6) at \(c=1\) for \(Z_*\) and the lower comparison for \(Z\) gives the lower limit at least
\[
   (1+\epsilon)^{-1}\Phi_V((1+\epsilon)a)
       -(1+\epsilon)/(L\delta)-C_q B^q\epsilon^{1-q}\delta^{q/2-1}.
\]
Let \(L\) increase without bound, then \(\delta\) decrease to zero, then \(\epsilon\) decrease to zero.
This proves (2).

## Current assessment

[Selected decision](#decision-reviewed-interval-gain)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T02:03 |
| status | open |
| reason | The uniform costs, block comparison and drift limit await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform gain bound as a function of cost and drift, and the leading constant from Gaussian block limits. |
| argument | [Argument](#argument) | Cost distribution on dyadic pieces, comparison on complete blocks and rescaling an independent model. |
| dependency | [C1216](Yin_C_A1216_v1.md#decision-reviewed-lamp-thresholds) | Independent moving lamp calculation (15) with its normalization and moments. |
| support | [C1789](Yin_C_A1789_v1.md#decision-reviewed-stationary-blocks) | Interval cutting and dyadic decompositions, proved here at the needed scope. |
| dependency | [C1829](Yin_C_A1829_v1.md#decision-reviewed-cumulant-sums) | Passage from Gaussian moments to distributional convergence. |

### Decision reviewed-interval-gain

| Field | Value |
| --- | --- |
| date | 2026-12-25T02:06 |
| status | proved |
| reason | I accept the proof. At most four aligned pieces of each length cover the two boundary fragments in the comparison. The moment above order two makes that error vanish and the scaled independent model fixes the constant. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform gain bound as a function of cost and drift, and the leading constant from Gaussian block limits. |
| argument | [Argument](#argument) | Cost distribution on dyadic pieces, comparison on complete blocks and rescaling an independent model. |
| dependency | [C1216](Yin_C_A1216_v1.md#decision-reviewed-lamp-thresholds) | Independent moving lamp calculation (15) with its normalization and moments. |
| support | [C1789](Yin_C_A1789_v1.md#decision-reviewed-stationary-blocks) | Interval cutting and dyadic decompositions, proved here at the needed scope. |
| dependency | [C1829](Yin_C_A1829_v1.md#decision-reviewed-cumulant-sums) | Passage from Gaussian moments to distributional convergence. |
| review | [R1793](../audits/reviews/Yin_R_A1793_v1.md#finding) | Independent inspection of the full statement, both cost regimes, comparison and limits. |
