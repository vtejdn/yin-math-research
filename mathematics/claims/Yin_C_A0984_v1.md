---
author: Yin
---

# Conditioning a positive element by intersections of spectral subspaces

Conditioning an event by its intersections with a smaller algebra gives its usual conditional probability in a commutative probability space.
In a tracial algebra the same construction applies to the whole spectral resolution of a positive element.
We bound the change in the conditional **subspaces**, in the rank metric, by the gain of one second moment.

## Statement

### Conditional spectral projections

Use [the coefficient setting of C932](Yin_C_A0932_v1.md#conditional-dimensions).
Thus \(M,N\) are von Neumann algebras with faithful normal tracial states, \(B\subseteq L^0(M)\) is a complex unital star-regular algebra closed in rank, and \(f:B\to L^0(N)\) is a unital complex algebra homomorphism preserving all matrix ranks.
For a projection \(W\) over \(B\), let \(iW\) be the range projection of \(f(W)\).
For a fixed matrix size \(n\), use summed trace \({\rm t}\) and write \(\dim W={\rm t}(W)\).
The map \(f\) need not preserve adjoints.

Take a positive integrable affiliated matrix \(Y\) over \(N\) of size \(n\).
Write \(P_s=1_{(s,\infty)}(Y)\).
On projections of size \(n\) over \(B\) put
\[
  m_Y(W)=\int_0^\infty \dim(P_s\wedge iW)\,ds,\qquad
  a_B(t)=\max_W\{m_Y(W)-t\dim W\}\quad(t>0).                         \tag{1}
\]
The largest maximizing \(W_t^B\) exists and decreases in \(t\), and is the unique maximizer except at countably many \(t\).
There is a positive integrable affiliated matrix \(D_B(Y)\) over \(M\) with
\[
  W_t^B=1_{[t,\infty)}(D_B(Y)),\quad
  {\rm t}(D_B(Y))={\rm t}(Y),\quad
  {\rm t}((D_B(Y)-tI)_+)=a_B(t) .                                    \tag{2}
\]
The spectral projections displayed here belong to the matrix algebra over \(B\).
Membership of \(D_B(Y)\) in that ring is not assumed.
For every \(W\) in (1),
\[
  m_Y(W)\le\int_0^\infty \dim(W\wedge W_s^B)\,ds
                           \le {\rm t}(D_B(Y)W),                    \tag{3}
\]
with equality throughout on each \(W=W_t^B\).

This recovers [C932](Yin_C_A0932_v1.md#decision-reviewed-conditional-projection) for an event projection and ordinary conditional expectation of a nonnegative integrable function for the scalar inclusion of two sigma fields.
For a general inclusion \(B=L^0(M)\subseteq L^0(N)\) and bounded \(Y\), put \(C=E_{M_n(M)}Y\) for the trace-preserving expectation.
Then the positive-part traces of \(D_B(Y)\) are bounded above by those of \(C\).
Equality of their second moments holds exactly when \(C\) and \(Y\) commute, in which case \(D_B(Y)=C\).

### Refinement

Use \(B_0\subseteq B_1\) satisfying the same conditions with a single \(f\) on \(B_1\).
Write \(D_j=D_{B_j}(Y)\) and \(W^j_t=W^{B_j}_t\).
Then
\[
 \begin{split}
 {\rm t}((D_0-tI)_+)&\le {\rm t}((D_1-tI)_+)
                                    \le {\rm t}((Y-tI)_+),\\
 {\rm t}((D_0-tI)_+)&\le {\rm t}((D_{B_0}^{\,{\rm id}}(D_1)-tI)_+)
                                    \le {\rm t}((D_1-tI)_+).        \tag{4}
 \end{split}
\]
Here the second conditioning uses the inclusion into \(L^0(M)\).
Even on a positive matrix the first inequality on the second line can be strict.

If \(D_1\) has finite second moment, then
\[
 \boxed{\quad
     \left(\int_0^\infty \operatorname{rk}(W_t^1-W_t^0)\,dt\right)^2
            \le n\big({\rm t}(D_1^2)-{\rm t}(D_0^2)\big).
       \quad}                                                       \tag{5}
\]
The constant is sharp already for commuting events at \(n=1\).
The estimate controls dimensions of lost intersections and does not require the two spectral families to commute.

## Argument

### Construction and comparison on a trial subspace

The [image lattice of C932](Yin_C_A0932_v1.md#the-image-lattice) preserves dimension, meets and joins and is complete, by rank closure.
In (1) the integrand is decreasing in \(s\) and bounded by \(\dim P_s\), whose integral is \({\rm t}(Y)\).
Each term as a function of \(W\) is supermodular by the modular dimension identity.
Indeed the two intersections have meet the intersection for the meet of the trials, while their join is contained in the intersection for the join.
For a nested increment in \(W\) the increase of the integrand is at most the dimension increment.
Hence for projections \(U,W\) and \(K>0\) the absolute difference of the functionals \(m_Y\) is at most
\[
        K\operatorname{rk}(U-W)+\int_K^\infty\dim P_s\,ds .          \tag{6}
\]
Here compare both projections with their meet, using
\(\operatorname{rk}(U-W)=\dim U+\dim W-2\dim(U\wedge W)\) as in C932.
In particular \(m_Y\) is continuous in rank and under monotone limits, including nets.

The [complete lattice argument of C417](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) applies directly.
For fixed \(t\) the loss from the supremum is subadditive under joins.
For tests of losses at most \(2^{-j}\), the decreasing limit of their tail joins therefore attains the supremum.
Joining or meeting all optimizers gives the two extreme optimizers.
For \(s<t\), comparison at \(s\) with the join and at \(t\) with the meet shows that the optimizer at \(t\) lies inside every optimizer at \(s\), since \(t-s>0\).
Different extreme dimensions at a level thus require a jump of a bounded monotone function.
This gives uniqueness outside countably many levels.
The same reasoning applies to all trials contained in a given projection over \(B\).

Let \(W_t=W_t^B\).
Its limit from smaller levels is also optimal at \(t\) by monotone continuity and the bounded dimensions, so equals \(W_t\) by largest choice.
Extend \(a_B\) to \(0\) by \(a_B(0)={\rm t}(Y)\), attained at the identity.
For \(0\le s<t\), with \(W_0=I\),
\[
      (t-s)\dim W_t
         \le a_B(s)-a_B(t)\le(t-s)\dim W_s .
\]
Moreover
\[
    m_Y(W)\le\int_0^\infty\min(\dim W,\dim P_u)\,du
                  \le t\dim W+\int_t^\infty\dim P_u\,du .           \tag{7}
\]
This proves \(a_B(t)\to0\) at infinity.
Summing the difference bounds gives \(a_B(t)=\int_t^\infty\dim W_s\,ds\) including at zero.
Thus \(W_t\downarrow0\) at infinity.
The decreasing left-continuous resolution on positive levels defines a positive affiliated operator by the spectral theorem, with the remaining subspace at zero.
Its trace and positive-part traces give (2) by integration of spectral projections.
Using \(>\) in place of \(\ge\) at the countably many possible atoms does not change the integrals.

For fixed \(W\) repeat the argument with all trials constrained to lie in \(W\).
The value at zero is now \(m_Y(W)\).
Every constrained optimizer \(U\) at \(s\) lies below \(W_s\).
Indeed the constrained comparison with \(U\wedge W_s\) and supermodularity imply that \(U\vee W_s\) is an unconstrained optimizer, hence contained in \(W_s\).
Integrating the constrained dimensions gives the first inequality in (3).
The second follows from \(\dim(W\wedge V)\le{\rm t}(WV)\) for projections, by compression to \(W\) and integration.
For a level \(W_t\) both bounds are equalities since
\[
          m_Y(W_t)=a_B(t)+t\dim W_t
                            ={\rm t}(D_B(Y) W_t).
\]

### The ordinary expectation

For \(Y\) a projection the integral in (1) is precisely the intersection dimension of C932.
In the scalar probability setting \(m_Y(W)=\int_W Y\) by the integral of the level sets, hence the largest maximizers are the events where the ordinary conditional expectation is at least \(t\).

For a bounded positive \(Y\) and the inclusion of full affiliated algebras use [the trace pairing](Yin_C_A0839_v1.md#gluing-the-tracial-data).
For each projection \(W\) over \(M\),
\[
           m_Y(W)\le{\rm t}(YW)={\rm t}(CW).
\]
The first inequality is equality exactly when \(W\) commutes with \(Y\).
For a spectral projection \(P_s\), the difference
\({\rm t}(WP_s)-\dim(W\wedge P_s)\) is the trace of the positive compression of \(P_s\) to the remainder in \(W\).
It vanishes exactly when the remainder is killed by \(P_s\), equivalently when the projections commute.
Equality after integration gives commutation for almost every level and hence with \(Y\).

The maximum of \({\rm t}((C-tI)W)\) is \({\rm t}((C-tI)_+)\) by the spectral theorem.
Except for eigenvalues of \(C\) the maximizing projection is unique, since equality includes the entire positive support and avoids the negative one by faithfulness.
This gives the claimed comparison, and equality of second moments forces equality at every positive level by integrating the continuous positive-part traces with factor two.
At every level outside the countable exceptional set the maximizing projection of (1) is then the spectral projection of \(C\) and commutes with \(Y\).
It follows that \(C\) commutes with \(Y\), and \(D_B(Y)=C\) by agreement of levels almost everywhere.
Conversely if \(C\) commutes with \(Y\), its spectral trials attain both bounds, giving the same equality.

### A repeated conditioning

The first line of (4) follows from increased trial sets and (7).
For \(W\) over \(B_0\), (3) at \(B_1\) gives
\(m_Y(W)\le m_{D_1}^{\,{\rm id}}(W)\).
Taking maxima gives the other lower bound in (4), and (7) for \(D_1\) gives the upper bound.

For strictness take \(M=N=M_3(\mathbb C)\) with normalized trace at size \(n=1\).
Use the diagonal algebra for \(B_1\), and the diagonal matrices with last two entries equal for \(B_0\).
Take the identity inclusion and let \(Y\) project onto the line through \((1,1,0)\).
The intersection with a diagonal subspace is zero unless that subspace contains the first two coordinate axes.
Thus
\[
              D_1=\operatorname{diag}(1/2,1/2,0),\qquad
              D_0=I/3 .
\]
Conditioning \(D_1\) on \(B_0\) instead gives \(\operatorname{diag}(1/2,1/4,1/4)\) by the commuting calculation.
The comparison is strict at \(t=1/3\).

### An estimate by one second moment

Write \(U_t=W_t^0,\ V_s=W_s^1\).
We first prove for any two decreasing spectral families on a finite interval \([0,K]\), starting at the identity, that
\[
 \left(\int_0^K \operatorname{rk}(U_t-V_t)\,dt\right)^2
 \le n\left(
  \int_0^K 2t(\dim U_t+\dim V_t)\,dt
           -2\int_0^K\int_0^K\dim(U_t\wedge V_s)\,ds\,dt
 \right).                                                         \tag{8}
\]
Consider first step functions for a common grid \(0=x_0<\cdots<x_l=K\) with \(U_i,V_i\) denoting the respective constant values on \((x_{i-1},x_i]\), \(1\le i\le l\).
Put \(U_0=V_0=I\) and \(U_{l+1}=V_{l+1}=0\).
For \(c_{ij}=\dim(U_i\wedge V_j)\), the weights
\[
                 c_{ij}-c_{i+1,j}-c_{i,j+1}+c_{i+1,j+1}
\]
at \((x_i,x_j)\), \(0\le i,j\le l\), are nonnegative.
Indeed the two subspaces in the subtracted terms have join below the first and meet the last.
The weights have total mass \(n\), and the mass on \([x_i,K]\times[x_j,K]\) equals \(c_{ij}\).
For coordinates \(x,y\) the integral of \(|x-y|\) against these weights is therefore the integral on the left before squaring, by the rank formula for two projections.
The integral of \((x-y)^2\) is the parenthesis on the right, by expanding the square and integrating the marginal and joint tails.
Cauchy–Schwarz proves (8).
For general decreasing families use right endpoint values on refining grids.
The dimension functions of the individual projections are bounded monotone, and so is the dimension of their meet at equal levels.
The joint meet dimension is decreasing separately, with upper and lower rectangular sums differing by at most \(2nK\) times the mesh by telescoping in the two coordinates.
Thus all integrals in (8) are obtained in the limit.

Now by (4) and integration, \({\rm t}(D_0^2)\le{\rm t}(D_1^2)<\infty\).
By (3) and equality on the smaller level projections,
\[
      \int_0^\infty \dim(U_t\wedge V_s)\,ds
                         \ \ge\ m_Y(U_t)={\rm t}(D_0 U_t).
\]
Integrating in \(t\), the last expression gives \({\rm t}(D_0^2)\) by scalar integration on its spectral resolution.
All double integrals here are finite since on every square the joint integral is at most half the sum of the two second moments by (8).
Let \(K\to\infty\) in (8) using monotone convergence of the separate integrals.
We obtain (5).

For sharpness take a probability space with two equally likely classes and an event of conditional probabilities \(1/2+c\) and \(1/2-c\) on them, \(0<c<1/2\).
Use the trivial sigma field and the field generated by the classes.
The integrated rank difference is the mean absolute deviation \(c\), while the second moment difference is \(c^2\).

## Current assessment

[Selected decision](#decision-reviewed-conditional-refinement)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T16:28 |
| status | open |
| reason | Extend the conditional dimension to an integrable positive element and quantify its change under refinement of the source lattice. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Largest spectral optimizers, the trial estimate, ordinary conditional expectation and its commutation criterion, failure of the tower identity and sharp integrated rank inequality. |
| argument | [Argument](#argument) | Complete lattice arguments for the integrated intersection dimensions, the two comparisons, explicit counterexample and nonnegative weights on pairs of finite flags. |
| dependency | [C932](Yin_C_A0932_v1.md#decision-reviewed-conditional-projection) | The image lattice, the event case, the rank of the difference of projections and the spectral comparison argument adapted here. |
| dependency | [C417](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) | Attainment, order and uniqueness off countably many levels by supermodularity. |
| dependency | [C839](Yin_C_A0839_v1.md#gluing-the-tracial-data) | Trace-preserving expectations for comparison with the ordinary operation. |

### Decision reviewed-conditional-refinement

| Field | Value |
| --- | --- |
| date | 2026-12-20T16:32 |
| status | proved |
| reason | Supermodularity survives integration of the intersections. The restricted maximization gives the trial inequality and enforces the closed spectral cuts. Dimensions of intersections of two flags yield nonnegative weights on pairs of levels, giving the sharp second moment bound despite failure of exact iterated conditioning. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Largest spectral optimizers, the trial estimate, ordinary conditional expectation and its commutation criterion, failure of the tower identity and sharp integrated rank inequality. |
| argument | [Argument](#argument) | Complete lattice arguments for the integrated intersection dimensions, the two comparisons, explicit counterexample and nonnegative weights on pairs of finite flags. |
| dependency | [C932](Yin_C_A0932_v1.md#decision-reviewed-conditional-projection) | The image lattice, the event case, the rank of the difference of projections and the spectral comparison argument adapted here. |
| dependency | [C417](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) | Attainment, order and uniqueness off countably many levels by supermodularity. |
| dependency | [C839](Yin_C_A0839_v1.md#gluing-the-tracial-data) | Trace-preserving expectations for comparison with the ordinary operation. |
| review | [R942](../audits/reviews/Yin_R_A0942_v1.md#finding) | The whole construction on integrable affiliated inputs and non-star embeddings, both comparisons with ordinary expectation, the strict tower example, the integrated rank estimate and sharpness. |
