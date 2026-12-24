---
author: Yin
---
# A sharp bound on the expected rank of independent translates

Given a scalar invariant projection of trace \(p\), sample each of its columns independently with probability \(x\).
The closed span of the sample has expected dimension at least \(p(1-(1-x)^{1/p})\) in the stationary algebra.
Equality at even one interior probability forces a partition into finite cosets, with the projected columns on each coset parallel.

I derived this bound for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S3](../strategies/Yin_S_A0003.md#route) for [A0004](../tasks/Yin_T_A0004_v2.md#contract).
It controls the number of linear constraints that can be lost when edges of the [two factor tree](Yin_C_A1653_v1.md#ordering-by-removal-times) are erased.

## Statement

Let \(P\) be a projection of group trace \(p>0\) on a countable group \(H\), commuting with right translation.
Use a Bernoulli diagonal \(D_x\) with independent bits of probability \(x\in[0,1]\), and the [stationary trace](Yin_C_A1414_v1.md#diagonal-traces-of-closed-paths) \(\mathrm t\).
For \(Q_x\) the projection onto the closure of the range of \(P D_x\), set
\[
          r_P(x)=\mathrm t(Q_x),\qquad
          f_P(x)=x-r_P(x)=\mathrm t(D_x\wedge(1-P)).
\]
The meet denotes the projection onto the intersection.
For \(v_h=P\delta_h\) and identity \(o\), put
\[
 h_P(x)=\mathbb P\!\left(v_o\in
       \overline{\operatorname{span}}\{v_g:g\ne o,\ D_x(g)=1\}\right).
\]
Then \(f_P\) is nondecreasing, convex and 1-Lipschitz with
\[
              f_P(y)\ge f_P(x)+(y-x)h_P(x) \quad(0\le x,y\le1),      \tag{1}
\]
and
\[
  \boxed{\quad f_P(x)\le \Phi_p(x):=x-p+p(1-x)^{1/p}.\quad}           \tag{2}
\]
Equality in (2) for some \(0<x<1\) holds exactly when there is a finite subgroup \(J\le H\) such that the columns are parallel on each right coset of \(J\) and orthogonal across different cosets.
In that case \(p=1/|J|\) and equality holds everywhere.
In particular the bound is strict throughout the interior for any torsion-free \(H\) and \(0<p<1\).

Write \(f^*(u)=\sup_{0\le x\le1}(ux-f(x))\) on \([0,1]\).
For \(0<p<1\),
\[
         \Phi_p^*=\Phi_{1-p},\qquad
         f_P^*(u)\ge\Phi_{1-p}(u),\qquad
         f_P^*(h_P(x))=x h_P(x)-f_P(x).                             \tag{3}
\]
The middle inequality is strict on \(0<u<1\) if (2) is strict in the interior.

## Argument

### Marginal probabilities

The expression by intersection follows by polar decomposition on the selected domain.
Couple the masks using common independent uniforms.
For \(y>x\), the rank gain from \(D_x\) to \(D_y\) lies between zero and \(y-x\), by subadditivity of the trace dimension on closed sums.
This proves the monotonicity and Lipschitz bounds for both functions.

Among the added sites, those having their projected columns in the old closed span do not affect that span.
The others have expected root mass \((y-x)(1-h_P(x))\), since the event concerning all the other sites is independent of the uniform at the site being added.
Thus
\[
                      r_P(y)-r_P(x)\le(y-x)(1-h_P(x)).
\]
For the reverse estimate take the added sites whose columns lie outside the closed span of all other columns in the enlarged mask.
On their coordinate space the map \((1-Q_x)P\) is injective.
Indeed a vector sent to zero would have its image under \(P\) in the old closed span.
Any nonzero coordinate would then put the corresponding column in the enlarged span with that column omitted, using norm convergence of the other terms.
By polar decomposition the rank gain is at least the expected root mass of these sites, namely \((y-x)(1-h_P(y))\).
The two estimates imply (1).
The supporting lines realize \(f_P\) as their supremum and thus prove convexity.

### A differential inequality

Write \(\Delta_x\) for the squared norm of the projection of \(v_o\) onto the span closure in the definition of \(h_P(x)\).
Since \(Q_x\le P\), its expected root diagonal is
\[
           r_P(x)=xp+(1-x)\mathbb E\Delta_x
                         \ \ge\ xp+(1-x)p h_P(x).                   \tag{4}
\]
Indeed on selecting the root the squared projection norm is \(p\), and otherwise it is \(\Delta_x\).
At almost every \(x\), (1) gives \(h_P(x)=f_P'(x)\), so (4) yields
\[
                  p(1-x)r_P'(x)\ge p-r_P(x).
\]
Thus \((p-r_P(x))(1-x)^{-1/p}\) is nonincreasing by absolute continuity on compact intervals below one.
Its initial value is \(p\), giving (2) also at one by continuity.

### Equality

If equality holds at some interior \(x_0\), this last function is constant on \([0,x_0]\).
Consequently (4) is an equality almost everywhere in this interval and \(\Delta_x\) takes only the values zero and \(p\) almost surely for those \(x\).

Suppose some \(v_b\) is neither parallel nor orthogonal to \(v_o\).
Condition on selecting \(b\ne o\) in the mask of other sites.
The projection onto the span of \(v_b\) alone gives squared norm strictly between zero and \(p\).
As \(x\downarrow0\) the conditional squared norm \(\Delta_x\) converges in probability to that value.
Indeed the projection onto the closed span of the remaining selected columns tends to zero in probability on both fixed vectors \(v_o,v_b\).
For a full independent sample the expected squared norm on each vector equals \(r_P(x)\le x\), by translation of the root calculation, and the remaining sample uses fewer sites.
Adding \(v_b\) back adds the projection onto its residual after this span, which converges in probability to projection onto its line.
Hence \(\Delta_x\) has strictly positive probability of an intermediate value for every sufficiently small positive \(x\), contradicting equality.

By translation, every pair of columns is therefore parallel or orthogonal.
The parallel class \(J\) of the root is the subgroup preserving its line under right translation, and the classes are its right cosets.
In the root column of \(P\), entries on \(J\) have absolute value \(p\) by parallelism and the others vanish.
The squared norm \(p=|J|p^2\) gives finiteness and \(p=1/|J|\).
Conversely in this case the root diagonal of \(Q_x\) equals \(p\) precisely if at least one site in \(J\) is selected and vanishes otherwise.
Thus \(r_P(x)=p(1-(1-x)^{1/p})\) as required.
For example averaging over a finite subgroup gives exactly these columns.

### Conjugates

For \(0<p<1\) the derivative of \(\Phi_p\) is \(1-(1-x)^{(1-p)/p}\).
Its inverse is the derivative of \(\Phi_{1-p}\).
Maximizing directly at \(x=1-(1-u)^{p/(1-p)}\) gives the first identity in (3).
The inequality follows by (2), and strictness follows by testing at this interior maximizer.
The last equality is (1) at the indicated slope.

## Current assessment

[Selected decision](#decision-reviewed-sampled-rank)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T12:45 |
| status | open |
| reason | The two dimension comparisons, extremal case and dual bound await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Convex nullity, supporting probabilities, sharp lower rank bound, equality characterization and the conjugate comparisons. |
| argument | [Argument](#argument) | Bound dimension gains from both ends of a sampling interval, use the expected projection loss in a differential inequality and condition on a single nonparallel column to test equality. |
| dependency | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | Traciality and polar decomposition on stationary subspaces. |

### Decision reviewed-sampled-rank

| Field | Value |
| --- | --- |
| date | 2026-12-24T12:48 |
| status | proved |
| reason | I accept the proof after independent inspection of the two rank comparisons, the differential inequality, strictness and the conjugate bounds. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Convex nullity, supporting probabilities, sharp lower rank bound, equality characterization and the conjugate comparisons. |
| argument | [Argument](#argument) | Bound dimension gains from both ends of a sampling interval, use the expected projection loss in a differential inequality and condition on a single nonparallel column to test equality. |
| dependency | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | Traciality and polar decomposition on stationary subspaces. |
| review | [R1617](../audits/reviews/Yin_R_A1617_v1.md#finding) | The full proof and examples, including infinite spans and both endpoints. |
