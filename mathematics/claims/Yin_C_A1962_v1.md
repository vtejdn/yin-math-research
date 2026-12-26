---
author: Yin
---

# Area bounds for logarithmic costs after separate changes of basis

For a pair of affiliated operators commuting up to a scalar, one can first change basis **separately for every direction** in the lattice of powers.
The truncated negative logarithms give supporting half-planes of a polygon.
Its area is at least linear in logarithmic depth, even for changes of basis with no logarithmic moments.
The rectangle gives an improvement of the [two-variable bound of C1328](Yin_C_A1328_v1.md#statement).
A hexagon gives a test for the actual coefficients of a periodic product.

I obtained the estimates on 26 December 2026 UTC for Yin on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions) for torsion-free [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
The application concerns the [sixth power relation of C1960](Yin_C_A1960_v1.md#statement) and the [coefficient ideals of C1959](Yin_C_A1959_v1.md#all-coefficient-ideals).

## Statement

### A polygon for any finite list

Use a von Neumann algebra with faithful normal tracial state \(\tau\), and the algebra of affiliated operators with sums and products taken with closure.
For an affiliated unit \(A\) and \(T>0\) put
\[
  J_T(A)=\tau\min(T,\log^- |A|),\qquad
  I_T(A)=J_T(A)+J_T(A^{-1})=\tau\min(T,|\log |A||).
\]
Suppose \(P,Q\) are affiliated units and
\[
       P Q=e^{-d} Q P,\qquad d>0,\qquad
       W_v=e^{d i j/2}P^i Q^j\quad(v=(i,j)\in\mathbb Z^2).
\]
Take nonzero lattice vectors \(v_1,\ldots,v_m\) whose nonnegative real span is the whole plane.
For each choose an arbitrary fixed affiliated unit \(S_i\) and form
\[
      h_i(T)=J_T(S_i W_{v_i}S_i^{-1}),\qquad
      K_T=\{x\in\mathbb R^2:\det(x,v_i)\le h_i(T)\ (1\le i\le m)\}.
\]
Then, with ordinary Euclidean area in these coordinates,
\[
                     \boxed{\quad
     \liminf_{T\to\infty}\frac{\operatorname{area}(K_T)}{T}
                                      \ \ge\ \frac d4 .\quad}        \tag{1}
\]
In particular for \(v,w\) linearly independent and arbitrary affiliated units \(A,B\),
\[
 \liminf_{T\to\infty}
       \frac{I_T(AW_v A^{-1}) I_T(BW_w B^{-1})}{T}
                      \ge \frac{d|\det(v,w)|}{4}.                   \tag{2}
\]
Using \(v,w,v+w\), let \(H_T\) be the largest of the three absolute costs, with any one fixed conjugator per direction.
Then
\[
                \liminf_{T\to\infty}\frac{H_T}{\sqrt T}
                               \ge\sqrt{\frac{d|\det(v,w)|}{3}}.     \tag{3}
\]

### The numerator and its third translate

Take the group and automorphisms of C1960, with \(R=\alpha\beta\) and \(R^6=\mathrm{id}\).
Thus \(\Gamma\) is torsion-free, \(\alpha^2=\beta^3=\mathrm{id}\), and for an affiliated unit \(X\) over the group with its regular trace,
\[
                  \alpha(X)=X^{-1},\qquad
                      \beta^2(X)\beta(X)X=\lambda^3,\quad\lambda>1.
\]
Write \(\mathcal L=\{x:\tau\log^+|x|<\infty\}\).
For **any** affiliated unit \(M\) with
\[
                 I=\mathcal L M,\qquad \alpha(I)X=I ,
\]
put \(V_M=R^3(M)M^{-1}\).
We have
\[
 \boxed{\quad
      \liminf_{T\to\infty}\frac{I_T(X)}{\sqrt T}\ge\sqrt{2\log\lambda},
        \qquad
      \liminf_{T\to\infty}\frac{I_T(V_M)}{\sqrt T}\ge\sqrt{2\log\lambda}.
        \quad}                                                     \tag{4}
\]
Moreover \(V_M\) and its inverse have the same singular law.
In particular \(I\) and \(R^3(I)\) are incomparable by inclusion.
If \(M\in\mathcal L\), then
\[
         \liminf_{T\to\infty}\frac{J_T(M)}{\sqrt T}
                          \ge \tfrac12\sqrt{2\log\lambda}.           \tag{5}
\]
This holds for any bounded injective \(u\) giving \(X=\alpha(u)^{-1}u\), using \(M=u\).
For \(u\) in the group ring the support cannot lie in one left coset of the fixed subgroup of \(R^3\).
For the finite families of occupied cosets of [C1959 (7)](Yin_C_A1959_v1.md#separate-tests-on-the-least-supporting-coset), take any nonempty union of whole occupied orbits under the hypotheses there.
The column of all pieces of \(u\) in this union satisfies (5) for its modulus \(M\), and at least one of the third translates of the pieces lies outside their generated left ideal over \(\mathcal L\).

Finally for \(\lambda=2\), in the [column selection of C1959 (9)](Yin_C_A1959_v1.md#every-maximal-independent-set-of-columns-has-logarithmic-loss), including its alternative without a division premise, let \(\delta>0\) be the number of omitted columns and \(W_0\) the matrix of the kept columns.
If \(R^6=\mathrm{id}\), then with singular measure \(\mu_{|W_0|}\) in **summed** trace,
\[
   \liminf_{T\to\infty}\frac1{\sqrt T}
        \int_{(0,1)}\min(T,-\log t)\,d\mu_{|W_0|}(t)
                           \ge \frac{\delta}{2}\sqrt{2\log 2}.        \tag{6}
\]
These estimates do not show that the periodic identities hold for any group-ring numerator.

## Argument

### Oriented products

We first check
\[
                      J_T(A B)\le J_T(A)+J_T(B).                  \tag{7}
\]
It suffices by inversion to prove the corresponding upper logarithm bound.
Ignore the polar unitary on the left of \(A\).
Split the modulus into a product of the three spectral functions keeping it on \((0,1)\), \([1,e^T]\), \((e^T,\infty)\), respectively, with value one off each interval.
The contraction on the left can only decrease the singular quantiles.
The factor above \(e^T\) costs at most \(T\) times the trace of that spectral part by the rank bound on strict high tails.
The middle factor costs at most the integral of the logarithm on its interval by [C1192 (3)](Yin_C_A1192_v1.md#a-bound-for-changing-coordinates), since clipping the positive part is one-Lipschitz.
This is the [truncation in C1328](Yin_C_A1328_v1.md#truncation-on-both-sides) applied just to the positive part, using the rank comparison of [C1192 (5)](Yin_C_A1192_v1.md#expansion-in-a-positive-direction).
The last two charges sum to the positive clipped cost of \(A\), proving (7).
For every fixed affiliated unit \(A\), \(I_T(A)=o(T)\) by bounded convergence after division by \(T\).

The product law is
\[
            W_v W_w=e^{-d\det(v,w)/2} W_{v+w}
\]
by commuting the powers, so \(W_v^n=W_{nv}\) for all integers \(n\).
For a closed polygon with consecutive counterclockwise edges \(n_i v_i\), \(n_i\) nonnegative integers, the product of those powers in the boundary order equals \(e^{-d A}\), where \(A\) is its area.
Indeed the exponent uses half the sum of determinants of earlier edges with later ones.
This sums \(\det(x_i,n_i v_i)/2\) for the initial vertices \(x_i\) by closure, giving the area by triangulation.
On each edge insert \(S_i^{-1},S_i\) around the conjugated power.
By (7),
\[
                    \min(T,d A)\le
                      \sum_i n_i h_i(T)+\sum_i I_T(S_i).           \tag{8}
\]
The cost of each change of basis is paid just once per edge.

### Integer side lengths for the supporting half-planes

Fix \(T\) and enlarge each \(h_i=h_i(T)\) by \(\epsilon>0\).
The resulting polygon contains a neighborhood of zero and is bounded since the directions positively span the plane.
Let \(A_\epsilon\) be its area.
Each counterclockwise edge is \(s_i v_i\) with \(s_i>0\) for an active index \(i\), since the interior lies to the left of \(v_i\) on the line \(\det(x,v_i)=h_i+\epsilon\).
Use one index per edge, allowing zero \(s_i\) for the other indices, and sort in circular order.
We have
\[
           \sum_i s_i v_i=0,\qquad
                   \sum_i s_i(h_i+\epsilon)=2A_\epsilon .
\]

There is a constant \(C_0\) depending only on the list of directions such that for every nonnegative closed list of lengths \(t_i\), meaning \(\sum_i t_i v_i=0\), there are integers \(n_i\) with
\[
                    t_i\le n_i\le t_i+C_0,\qquad
                              \sum_i n_i v_i=0 .
\]
Indeed the nonzero lists are positive multiples of the slice \(\sum_i t_i=1\).
Every point of that slice is a convex combination of finitely many rational points from a fixed finite set.
To see this, if there is a nonzero variation supported on the positive coordinates preserving the three equalities, move to the two endpoints of its allowed interval and express the point as their convex combination.
Each endpoint has smaller support.
With no variation the solution on that support is unique and rational by the integral equations.
Clear denominators of these finitely many solutions to get a fixed list of nonnegative integer vectors.
Expand the original closed list in their nonnegative span and round every coefficient up to the nearest integer to obtain the assertion.

In circular order the edges \(n_i v_i\) form a convex polygon containing a translate of the polygon with edges \(t_i v_i\), when the latter has positive area.
Here are details of the containment.
Any closed list with nonnegative lengths in circular order gives the boundary of its convex hull, allowing a segment traversed both ways or a point.
Indeed for each linear functional the increments along successive edges are first nonnegative and then nonpositive after a cyclic change of start, with sign determined by the direction alone.
In particular each edge is supported by its line, with all vertices to its left.
The directions traverse just one turn.
Start all lists at zero in the same order.
For every linear functional its maximum among the vertices is attained at a common index for the lists \(t_i,\ n_i-t_i,\ n_i\), by the same sign rule.
The maximum for \(n_i\) is therefore the sum of those for the two other lists, hence at least the maximum for \(t_i\).
This gives containment of the convex hulls by separation.

Apply this construction to \(t_i=s_i\sqrt{T/(d A_\epsilon)}\).
The rounded polygon has \(d A\ge T\).
Inserting it in (8) gives
\[
       T\le 2\sqrt{T A_\epsilon/d}
                + C_0\sum_i h_i +\sum_i I_T(S_i).
\]
The enlarged areas decrease to \(\operatorname{area}(K_T)\) as \(\epsilon\downarrow0\) by continuity of finite area on decreasing sets.
The remainder divided by \(T\) tends to zero, proving (1).

### Two and three directions

Use both signs of each direction with the same conjugator for the two signs.
Then the allowed interval for \(\det(x,v)\) has length \(I_T(AW_v A^{-1})\), since \(W_{-v}=W_v^{-1}\).
The coordinates \(\det(x,v),\det(x,w)\) change area by the factor \(|\det(v,w)|\).
The two intervals therefore give (2).
For the third direction the sum of the two coordinates must also lie in an interval of length at most \(H_T\).
Enlarge each of the three intervals to length \(H_T\).
Inside a square of side \(H_T\), the area captured by an interval of this length for the sum is at most \(3H_T^2/4\).
After centering the square this is the integral of the triangular function \((H_T-|s|)_+\) on the centered interval of length \(H_T\), maximal by symmetry and monotonicity on either side.
This yields (3).

### Three changes of basis for the periodic equations

Use [C1960 (8) and the two lifted letters](Yin_C_A1960_v1.md#two-commuting-actions-and-the-scalar-left-by-their-lifts) over \(\Lambda=\Gamma\rtimes\mathbb Z^2\).
Here \(d=6\log\lambda\).
The three monomials in (3) for the two coordinate directions and their sum are
\[
            W^{(i)}=R^i(X^{-1})g_i,\qquad
            g_2=p,\quad g_0=q,\quad g_1=pq .
\]
Indeed \(e^{d/2}P Q=\lambda^3 P Q=R(X^{-1})p q\).
Conjugation by \(g_i\) acts on \(\Gamma\) by \(a_i=R^i\alpha R^{-3-i}\).
Each \(W^{(i)}\) thus has absolute cost \(I_T(X)\), giving the first inequality in (4).

The equality \(\alpha(I)X=I\) means that
\[
                 F=\alpha(M) X M^{-1}\in\mathcal L^\times .
\]
Indeed the generators are affiliated units and mutual inclusion in the two principal modules gives both \(F,F^{-1}\in\mathcal L\).
Use conjugator \(R^i(M)\) separately on each \(W^{(i)}\).
Since \(X^{-1}=M^{-1}F^{-1}\alpha(M)\),
\[
 \begin{split}
   R^i(M)W^{(i)}R^i(M)^{-1}
      &=R^i(F^{-1}) R^i\alpha(M)\,g_i R^i(M)^{-1}\\
      &=R^i(F^{-1}) g_i\, R^i(V_M).
 \end{split}
\]
The second equality uses \(a_i^{-1}R^i\alpha=R^{3+i}\).
Thus each absolute cost after conjugation is at most \(I_T(V_M)+\tau|\log|F||\) by C1328 (1), the group trace and the subgroup inclusions.
This common bound in (3) gives the second part of (4).
Since \(R^3(V_M)=V_M^{-1}\), each half of the absolute cost equals half the total.
Comparability would put \(V_M\) or its inverse in \(\mathcal L\), contrary to (4).
Finally \(I_T(V_M)\le 2 I_T(M)\), and \(I_T(M)-J_T(M)\) is bounded for \(M\in\mathcal L\).
This proves (5).

For \(M=u\) the generator identity holds with \(F=1\).
If \(u\) is supported on one left coset \(g\operatorname{Fix}_\Gamma(R^3)\), then \(R^3(u)=R^3(g)g^{-1}u\), impossible by (4).
For a union of occupied orbits let \(p_L\) be the pieces from C1959 (7).
Their left ideal over \(\mathcal L\) is \(\mathcal L M\) with \(M=(\sum_L p_L^*p_L)^{1/2}\) by the isometric column argument there, since each nonzero piece is injective under those hypotheses.
That equation permutes the pieces by \(p_L\mapsto\alpha(p_L)X\), so \(\alpha(I)X=I\).
The claimed consequences follow from (5) and incomparability.

### The selected columns

Use the proof of [C1959 (9)](Yin_C_A1959_v1.md#every-maximal-independent-set-of-columns-has-logarithmic-loss) before replacing the high trace by the pointwise lower bound of C1922.
There all \(\delta\) entries on the extracted diagonal are translates of \(X/2\), and the omitted column matrix \(V_0\) has nonzero norm.
It follows for every \(t\ge0\) that
\[
        \mu_{|W_0|}\big((0,\|V_0\| e^{-t})\big)
                          \ \ge\ \delta\,\tau\mathbf1_{(2e^t,\infty)}(|X|).
\]
Indeed splitting the relative inverse of \(W_0\) at \(e^t/\|V_0\|\) costs exactly the left trace in discarded rank and bounds the rest of the diagonal by \(e^t\) in norm.
After integration from zero to \(T\), removing the shift of threshold on the left costs at most the number of kept columns times \(|\log\|V_0\||\).
Removing the shift on the right costs at most \(\delta\log2\).
The unshifted right integral is \(\delta I_T(X)/2\) by the involution.
Now (4) gives (6).

## Current assessment

[Selected decision](#decision-reviewed-log-area)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T13:46 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Oriented area inequality with separate similarities, the two and three direction estimates, the third translate of a principal generator, and all indicated column and coset consequences. |
| argument | [Argument](#argument) | One-sided clipping, rounding a polygon with exact closure, the strip areas, conjugation of three monomials and transfer to the coefficient and column tests. |
| dependency | [C1328](Yin_C_A1328_v1.md#decision-reviewed-complementary-losses) | Absolute cost, inversion and product inequality (1). |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Absolute comparison of logarithmic quantiles and high spectral perturbations by rank, for the one-sided estimate. |
| dependency | [C1960](Yin_C_A1960_v1.md#decision-reviewed-sixth-power) | The commuting actions, the two lifted letters and the coefficient of their product in the sixth power case. |
| dependency | [C1959](Yin_C_A1959_v1.md#decision-reviewed-rotated-coefficients) | The logarithmic ring, finite-column ideal calculation, permutation (7), the selected diagonal and the spectral comparison before (9). |

### Decision reviewed-log-area

| Field | Value |
| --- | --- |
| date | 2026-12-26T13:50 |
| status | proved |
| reason | I accept the proof after R1929, including the independent conjugators per direction. The third translate test and the improved column bounds require the sixth power relation and the stated hypotheses on the generator or the selection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Oriented area inequality with separate similarities, the two and three direction estimates, the third translate of a principal generator, and all indicated column and coset consequences. |
| argument | [Argument](#argument) | One-sided clipping, rounding a polygon with exact closure, the strip areas, conjugation of three monomials and transfer to the coefficient and column tests. |
| dependency | [C1328](Yin_C_A1328_v1.md#decision-reviewed-complementary-losses) | Absolute cost, inversion and product inequality (1). |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Absolute comparison of logarithmic quantiles and high spectral perturbations by rank, for the one-sided estimate. |
| dependency | [C1960](Yin_C_A1960_v1.md#decision-reviewed-sixth-power) | The commuting actions, the two lifted letters and the coefficient of their product in the sixth power case. |
| dependency | [C1959](Yin_C_A1959_v1.md#decision-reviewed-rotated-coefficients) | The logarithmic ring, finite-column ideal calculation, permutation (7), the selected diagonal and the spectral comparison before (9). |
| review | [R1929](../audits/reviews/Yin_R_A1929_v1.md#finding) | Independent review of the polygon containment, the one-sided estimate, both constants, and the ideal and column consequences. |
