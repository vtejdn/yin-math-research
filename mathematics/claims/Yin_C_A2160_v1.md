---
author: Yin
---

# Recovering integrability on both sides of a sum of double cosets

For products of affiliated operators from subgroups with finite intersections, a finite sum can have a finite positive logarithmic moment only if it can be written with that property on **both** sides.
The same is true for \(p\)-th moments with \(p\ge2\).
A dyadic estimate controls their tails by a product of scalar laws.
Below two the converse fails even with a single product on two free cyclic subgroups.
We give a two-sided estimate of the decreasing singular numbers in that case and more generally under the coset coloring condition.

I obtained the estimates for Yin on 27 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
Use the [support projections for products on one double coset from C1973](Yin_C_A1973_v1.md#relations-on-one-double-coset) and the [conditional norm comparison of C2156](Yin_C_A2156_v1.md#two-conditional-expectations-and-one-norm-bound).
The recovery of the individual factors requires no coloring.

## Statement

Let \(H,K\) be subgroups of a discrete group \(G\).
Use the left regular von Neumann algebras \(M_H,M_K,M_G\), their affiliated rings \(U_H,U_K,U_G\), subgroup conditional expectations given by Fourier restriction, and trace \(\mathrm t\) summed over matrix coordinates.
For \(A\) write
\[
 F_A(s)=\mathrm t\mathbf1_{(s,\infty)}(|A|),\qquad
                  \mu_t(A)=\inf\{s\ge0:F_A(s)\le t\}.
\]
The trace singular law including zero is denoted by \(\sigma_A\).
For a group \(J\), let \(\mathcal E(J)\) be any one of the following classes, using the same choice throughout.
\[
    M_J,\qquad
    \{A:\mathrm t\log^p(1+|A|)<\infty\}\quad(p>0),\qquad
    L^p(M_J)\quad(2\le p<\infty).
\]
Use the corresponding matrix versions.

### A finite list of double cosets

Let \(g_i\) represent finitely many distinct double cosets \(H g_i K\), with \(L_i=H\cap g_i K g_i^{-1}\) finite for every \(i\).
Then
\[
 \boxed{\quad
     \left(\sum_i U_H g_i U_K\right)\cap\mathcal E(G)
                         =\sum_i \mathcal E(H) g_i\mathcal E(K).
       \quad}                                                       \tag{1}
\]
Products of spaces in (1) mean finite sums of products, with no topological closure.
For rectangular matrices allow arbitrary finite intermediate widths and interpret each \(g_i\) diagonally.
The implication from membership on the left to the representation on the right holds also for \(L^p\) with \(0<p<2\).
In particular, when a relative inverse has such a finite sum representation, its logarithmic integrability at infinity is equivalent to existence of the corresponding logarithmically integrable representation.
This applies to the actual omitted-zero question since its positive singular law is the reciprocal of the original positive singular law.

More precisely suppose
\[
                  T=\sum_i X_i g_i Y_i,\quad
          X_i\in M_{m,r_i}(U_H),\quad Y_i\in M_{r_i,n}(U_K).
\]
Let \(p_i\) be the smallest projection over \(M_{L_i}\) fixing \(g_iY_i\) on the left and \(q_i\) the smallest there fixing \(X_i\) on the right.
There are constants \(C,c>0\), possibly depending on the factors, such that
\[
                F_{X_i p_i}(s)+F_{q_i g_i Y_i}(s)
                                   \le C F_T(c s)\qquad(s>0).       \tag{2}
\]
The second term can equally be taken on \((g_i^{-1}q_i g_i)Y_i\) over \(K\).
Both constants in the estimate for the first term alone can be chosen using only the right factors and the indicated subgroup data, and conversely.
The constants cannot be required to work uniformly for all nonzero scalar right factors, by letting such a factor tend to zero in the estimate of the first term.

For the converse, a single product \(XY\) over \(H,K\) with \(L=H\cap K\) finite satisfies
\[
       F_{XY}(3s)\le \frac{|L|}{s^2}
                   \iint_{xy>s/4}x^2 y^2\,d\sigma_X(x)d\sigma_Y(y)
                                   \qquad(s>0).                     \tag{3}
\]

### Singular numbers for two scalar factors

Here assume \(H\cap K=\{e\}\) and the coloring [C2156 (1)](Yin_C_A2156_v1.md#statement) for \(H,K\) in \(G\) with bound \(d\).
For any scalar \(X\in U_H,Y\in U_K\) and \(0<t<1/2\), put
\[
  x_t=\mu_t(X),\qquad y_t=\mu_t(Y),\qquad
  R_X(t)=\|\min(|X|,x_t)\|_2,\qquad
  R_Y(t)=\|\min(|Y|,y_t)\|_2,\qquad
  D(t)=x_t R_Y(t)+y_t R_X(t).
\]
One has
\[
       \boxed{\quad \mu_{2t}(XY)\le\sqrt d\,D(t),\qquad
              \mu_{t/(16d)}(XY)\ge D(t)/4 .\quad}                   \tag{4}
\]
Consequently membership of \(XY\) in any \(L^p,\ 0<p<\infty\), is equivalent to integrability of \(D(t)^p\) near zero.

For two infinite-order elements \(a,b\) generating cyclic subgroups satisfying these hypotheses, and positive integers \(j,k\), the integral group-ring element \(A=(I-a)^j(I-b)^k\) is injective and
\[
               \mathrm t\mathbf1_{(0,s]}(|A|)
                            \asymp s^{1/(j+k-1/2)}\quad(s\downarrow0).
                                                                    \tag{5}
\]
The constants can be taken in terms of \(j,k,d\) alone.
In particular no assumption of freeness of the two cyclic subgroups is needed.
One can use any two such cyclic subgroups with trivial intersection in a free vertex action on a bounded-valence hyperbolic graph, by the quasiconvexity in [C1411](Yin_C_A1411_v1.md#a-single-amalgam) and the coloring in C2156.

## Argument

### Recovering a whole row of factors

First clear all right factors by a common right multiplier
\[
            R=\left(I+\sum_i Y_i^*Y_i\right)^{-1/2}\in M_n(M_K).
\]
It is a contraction invertible in the affiliated algebra and \(Y_i R\) are contractions by the positive Gram identity, or by taking the graph isometry of the stacked column.
Write \(B\) for the column of blocks \(B_i=g_i Y_i R\).
The matrix \(E_H(B B^*)\) is block diagonal, with entries
\[
              C_i=E_{L_i}(g_i Y_i R^2 Y_i^*g_i^{-1}) .
\]
Indeed the other blocks have support on \(g_i K g_j^{-1}\) disjoint from \(H\).
On each diagonal the two subgroup expectations agree by Fourier restriction.
The support of \(C_i\) is \(p_i\), as in [C1973 (9)](Yin_C_A1973_v1.md#relations-on-one-double-coset).
For a proposed fixing projection the complementary compression of \(C_i\) vanishes exactly when the corresponding compression of \(B_i B_i^*\) vanishes by faithfulness, and \(R\) can be cancelled in the affiliated ring.

Let \(p=\operatorname{diag}(p_i)\) and \(X=[X_i]p\).
Unless \(p=0\), there is \(\delta>0\) with \(E_H(B B^*)\ge\delta p\), by finite dimensionality of the finitely many intersection algebras.
We have \(X B=T R\).
For \(s>0\) put \(P=\mathbf1_{(s,\infty)}(|X^*|)\).
Use the polar decomposition of \(X\) to take a bounded row \(D\) with \(D D^*=P,\ D p=D\), namely its polar partial isometry multiplied by \(P\) on the left.
Then \(sD\) is a left contraction times \(X\), using \(s|X^*|^{-1}\) on \(P\).
Consequently
\[
 \delta\,\mathrm t(P)\le\|D B\|_2^2
       \le \tfrac{\delta}{2}\,\mathrm t(P)+\|B\|^2
                                    F_T(s\sqrt{\delta/2}).          \tag{6}
\]
For the lower bound insert \(E_H(B B^*)\) in the trace by bimodularity.
For the upper bound split at singular level \(\sqrt{\delta/2}\) and use the rank at most \(\mathrm t(P)\) and the contraction comparisons of [C1867](Yin_C_A1867_v1.md#logarithms-and-singular-values).
This controls the whole \(F_X(s)=\mathrm t(P)\) and in particular each block.
For \(p=0\) the left assertion is immediate.
Apply the same argument to the adjoint, using the inverse double cosets and the conjugated intersections \(g_i^{-1} L_i g_i\).
This gives the other term and proves (2).

The identity
\[
              X_i g_i Y_i=(X_i p_i)(q_i p_i)^\dagger(q_i g_iY_i)    \tag{7}
\]
follows by \(X_i=X_i q_i,\ p_i g_iY_i=g_iY_i\) and the relative inverse identity for \(q_i p_i\).
That inverse is bounded and over \(M_{L_i}\), since this algebra is finite-dimensional, including the zero case.
Move the final \(q_i\) through \(g_i\) by conjugation.
This proves the factor recovery for all classes by integrating the counts, using \(F_{X_i p_i}\) and \(F_{q_i g_iY_i}\) with the fixed threshold rescaling of (2).
It gives simultaneous choices for every moment that exists.

### Upper tails of a product

For bounded \(X,Y\), expectation onto the intersection gives
\[
      \|XY\|_2^2=\mathrm t\big(E_L(X^*X) E_L(YY^*)\big)
                  \le |L|\,\|X\|_2^2\|Y\|_2^2 .                    \tag{8}
\]
Each positive element over \(M_L\) has norm at most \(|L|\) times its summed trace by the ordinary finite regular representation on each matrix coordinate.

To prove (3), take \(|X|\) and \(|Y^*|\) on the common space.
Use the pieces \(X_i,Y_j\) on their respective dyadic intervals \((2^{i-1},2^i]\), with the projection on the right of \(X\) and left of \(Y\).
At a fixed \(i+j=l\), the maps \(X_iY_j\) have mutually orthogonal input supports and mutually orthogonal output supports by the polar decompositions.
Their sum has norm at most \(2^l\).
Thus the part with \(2^l\le s\) has norm at most \(2s\) by the geometric series.
For the other terms, distinct pairs are orthogonal in trace Hilbert norm because at least one of the input and output supports is orthogonal.
By (8) the squared norm of this part is at most
\[
             |L|\sum_{2^{i+j}>s}\|X_i\|_2^2\|Y_j\|_2^2
                 \le |L|\iint_{xy>s/4}x^2 y^2\,d\sigma_X d\sigma_Y .
\]
Here only positive laws enter, which agree for a matrix and its adjoint.
For bounded factors one can first take finite dyadic lists and let the lower endpoints decrease to zero, with norm convergence.
A perturbation of norm at most \(2s\) and the squared trace estimate at level \(s\) give (3), also at atoms by lower semicontinuity of the strict count.
For arbitrary affiliated factors drop the parts above a common finite dyadic level, changing the product by rank tending to zero.
The upper bound only decreases for the truncations, proving the general inequality.

For \(p>2\), integration against \(s^{p-1}\,ds\) gives a finite bound by a constant depending on \(p,|L|\) times the product of the two \(p\)-th moments.
Indeed the inner integral is \(\int_0^{4xy}s^{p-3}ds=(4xy)^{p-2}/(p-2)\).
For \(p=2\) use (8) by truncation, and for boundedness use ordinary multiplication.
For the logarithmic moments one may use
\[
                 F_{X Y}(s^2)\le F_X(s)+F_Y(s)
\]
by dropping the parts above \(s\) in each factor.
The estimate \(\log(1+s^2)\le2\log(1+s)\) gives the desired integrability.
Conjugate the second factor by \(g_i\) and use \(H,g_i K g_i^{-1}\) to apply these statements to a summand of (1).
Singular counts of a finite sum above the sum of thresholds are bounded by the sum of the individual counts by the same rank decomposition.
This proves (1).

### Two-sided singular numbers

Assume now the scalar and coloring hypotheses.
For bounded \(A\in M_H,\ B\in M_K\), the two conditional estimates and the trace factorization reduce to
\[
  \|A B\|\le\sqrt d\,(\|A\|\|B\|_2+\|A\|_2\|B\|),
          \qquad \|A B\|_2=\|A\|_2\|B\|_2                           \tag{9}
\]
by [C2156 (5)–(6)](Yin_C_A2156_v1.md#two-conditional-expectations-and-one-norm-bound) and (8) with trivial intersection.
Clip the moduli of \(X,Y\) at \(x_t,y_t\), retaining their polar isometries.
Their product changes by rank at most \(2t\).
Apply (9) to the clipped product to obtain the first bound of (4).

For the other direction it suffices to obtain the two terms in \(D(t)\) separately.
Suppose \(x_t R_Y(t)>0\).
Let \(P=\mathbf1_{[x_t,\infty)}(|X|)\), and let \(B\) be \(Y\) clipped at \(y_t\).
Write \(a=\mathrm t(P)\), \(R=R_Y(t)\).
By the quantile definition \(a\ge t\), also when the level has an atom, and \(R\ge\sqrt t\, y_t\).
The product \(x_t P B\) is obtained from \(X Y\) by contractions on both sides, using the polar inverse of \(X\) scaled by \(x_t\) on the indicated projection and the right clipping multiplier for \(Y\).
By (9),
\[
              \|P B\|_2^2=a R^2,\qquad
              \|P B\|\le\sqrt d\,(R+\sqrt a\, y_t)
                            \le2\sqrt{da/t}\,R.
\]
The rank is at most \(a\), so splitting the squared moment at level \(R/2\) gives
\[
          aR^2\le a R^2/4+(4da/t) R^2 F_{P B}(R/2).
\]
Thus \(F_{P B}(R/2)\ge3t/(16d)\).
This proves \(\mu_{t/(16d)}(X Y)\ge x_t R_Y(t)/2\).
Use the adjoint for the other term, interchanging the colors as well as the two subgroups.
Taking the maximum proves (4), with zero terms automatic.
The moment criterion follows by integrating the quantiles, since the positive part of their distribution is the original positive singular law by the definition using strict counts.

### Powers and the threshold at two

If a scalar has \(\mu_t(X)\asymp t^{-\alpha}\) near zero for \(\alpha>1/2\), then
\[
          R_X(t)^2=t x_t^2+\int_t^1 \mu_v(X)^2\,dv
                                  \asymp t^{1-2\alpha}.
\]
Thus when \(Y\) has the corresponding exponent \(\beta>1/2\), (4) gives
\[
                    \mu_t(XY)\asymp t^{-(\alpha+\beta-1/2)} .       \tag{10}
\]
For \(A\) in (5), \(I-a,I-b\) are injective by the cyclic Fourier transform.
Their inverses have singular numbers comparable to \(1/t\) since the arc where \(|1-z|\le s\) has normalized length comparable to \(s\) for \(0<s<1\).
Apply (10) to \(A^{-1}=(I-b)^{-k}(I-a)^{-j}\).
Inverting the power bounds for the quantiles gives high counts between constants times \(u^{-1/(j+k-1/2)}\) for large \(u\), including when a closed threshold is used by comparing levels \(u, u/2\).
Reciprocity gives (5) with the stated dependence.

Finally fix any \(0<p<2\).
In the free group on \(a,b\) use the two cyclic subgroups, with coloring bound one.
Take \(1/(2p)+1/4<\alpha<1/p\), possible since \(p<2\).
Then \(X=|I-a|^{-\alpha}\), \(Y=|I-b|^{-\alpha}\) both belong to \(L^p\), whereas their product does not, by (10).
This proves the failure of the reverse implication from the factor representation below two.
The example uses arbitrary affiliated coefficients and leaves the integral divergence question open on torsion-free groups.

## Current assessment

[Selected decision](#decision-reviewed-factor-integrability)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T23:12 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact inheritance and recovery for finite sums with finite subgroup intersections, the threshold at p equal to two, estimates (2)–(5) and the cyclic application. |
| argument | [Argument](#argument) | Common right and left clearing, support projections and conditional Grams, the dyadic estimate with integration, two-sided quantile bounds including atoms and sharp examples. |
| dependency | [C1973](Yin_C_A1973_v1.md#decision-reviewed-each-double-coset) | Smallest fixing projections using bounded clearing and compression to the common subgroup in (9). |
| dependency | [C2156](Yin_C_A2156_v1.md#decision-reviewed-coset-comparison) | Scalar conditional norm comparison and coloring of the amalgam and quasiconvex pairs. |
| dependency | [C1867](Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Rank and norm perturbation comparisons and the reciprocal singular law on the invertible supports. |
| dependency | [C1411](Yin_C_A1411_v1.md#decision-reviewed-hyperbolic-amalgam) | Quasiconvexity of cyclic orbits for the geometric example. |

### Decision reviewed-factor-integrability

| Field | Value |
| --- | --- |
| date | 2026-12-27T23:18 |
| status | proved |
| reason | I accept the factor recovery for finite intersections, its moment ranges, and the two-sided scalar bounds under the coloring. R2129 checked the direct mathematics and selected decisions in isolation. I checked the earlier coverage of the specific inputs in R1940, R2125, R1830 and R1367. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact inheritance and recovery for finite sums with finite subgroup intersections, the threshold at p equal to two, estimates (2)–(5) and the cyclic application. |
| argument | [Argument](#argument) | Common right and left clearing, support projections and conditional Grams, the dyadic estimate with integration, two-sided quantile bounds including atoms and sharp examples. |
| dependency | [C1973](Yin_C_A1973_v1.md#decision-reviewed-each-double-coset) | Smallest fixing projections using bounded clearing and compression to the common subgroup in (9). |
| dependency | [C2156](Yin_C_A2156_v1.md#decision-reviewed-coset-comparison) | Scalar conditional norm comparison and coloring of the amalgam and quasiconvex pairs. |
| dependency | [C1867](Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Rank and norm perturbation comparisons and the reciprocal singular law on the invertible supports. |
| dependency | [C1411](Yin_C_A1411_v1.md#decision-reviewed-hyperbolic-amalgam) | Quasiconvexity of cyclic orbits for the geometric example. |
| review | [R2129](../audits/reviews/Yin_R_A2129_v1.md#finding) | Independent verification including the dyadic estimate, both moment endpoints, the scalar quantiles and the cyclic example, with prior findings checked separately by the responsible agent. |
