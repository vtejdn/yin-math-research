---
author: Yin
---

# Differentiating the continuous part of a polynomial kernel at every parameter

For A0006 v2 on S49, the polynomial evaluations in [C2722](Yin_C_A2722_v1.md#a-projection-on-the-whole-plane) remove the extra kernel at exceptional points.
They also allow differentiation through such points in the topology of convergence in measure.
Compare [C143](Yin_C_A0143_v1.md#statement) for Laurent asymptotics of scalar rational expressions on their domain.
Here the projection is defined throughout the plane and no formal invertibility assumption is needed.

## Statement

Take a finite von Neumann algebra \(\mathcal M\) with faithful normal tracial state, using the summed trace on matrices and the algebra of affiliated operators \(\mathcal U\).
Use the rank of the closed image for affiliated matrices, denoted by \(\operatorname{rk}\).
For an \(l\)-by-\(k\) polynomial matrix \(L(z)\) of degree at most an integer \(h\ge0\), \(k,l\ge1\), over \(\mathcal M\), use the projections and dimensions in [C2722 (1)](Yin_C_A2722_v1.md#a-projection-on-the-whole-plane).
Thus \(P^\circ(z)\) projects onto the closed span of all values of polynomial solutions, \(P_n(z)\) onto those from degrees less than \(n\) after taking closure, and their traces are \(\nu,e_n\), respectively.
Here \(\nu\) is the smallest kernel dimension, \(e_n\uparrow\nu\), and \(\nu-e_n\le hk/n\).

In the two real coordinates of \(z\), every iterated real partial derivative of \(P^\circ\) exists and is continuous in measure.
Orders of differentiation commute.
For any two multi-indices \(\alpha\in\mathbb N_0^2\) and \(\beta\in\mathbb N_0^2\) use the ordinary notation \(D^\alpha\) and \(b^\beta=b_1^{\beta_1}b_2^{\beta_2}\) for \(b\in\mathbb R^2\).
For each integer \(d\ge0\) and each \(\alpha\),
\[
 \frac{D^\alpha P^\circ(z+b)-
       \sum_{|\beta|\le d}\frac{b^\beta}{\beta!}D^{\alpha+\beta}P^\circ(z)}
      {|b|^d}
                  \longrightarrow0\quad\text{in measure}              \tag{1}
\]
as \(b\to0\) through nonzero increments, uniformly for \(z\) in compact sets.
Every \(P_n\) has these properties and one has, on the whole plane,
\[
           \operatorname{rk}\big(D^\alpha P^\circ(z)-D^\alpha P_n(z)\big)
                   \le 2^{|\alpha|}(\nu-e_n).                           \tag{2}
\]
The derivatives can be unbounded.
There is no assertion of a convergent infinite Taylor series.

If \(L\) is over \(\mathbb ZJ\) for a discrete group \(J\) in the left regular representation, at every integer \(z=w\) the derivatives in the real direction alone belong to the rank closure of the star-regular closure of \(\mathbb QJ\) inside the affiliated algebra.
For all real partial derivatives the same holds with \(\mathbb Q(i)\) in place of \(\mathbb Q\).
If all integral matrices on \(J\) have integer ranks, these conclusions hold already in the respective regular closures.
Then one can use \(n=kh+1\) and fixed regular expressions, computable from the signed word matrix, the orders and \(w\).

## Argument

### Operations in measure

Use the [finite trace measure topology of Fack and Kosaki, §§1.2 and 1.4–1.5](../audits/literature/FK86/Yin_U001.md#measure-topology-interface).
This uses the accepted statements on pp. 271–272, without a new proof audit of their foundations.
The topology is complete and Hausdorff with continuous addition, multiplication and adjoint, using closures of affiliated operations.
All these statements apply to matrices by working in finite matrix corners with a fixed multiple of the normalized trace.
To tend to zero in measure it suffices to tend to zero in norm on right projections whose complementary trace tends to zero.
Rank tending to zero suffices even after arbitrary scalar multiplication, by using the kernel projections.
Convergence in trace Hilbert norm also suffices by spectral truncation.
We use continuity of inversion on units from [C938](Yin_C_A0938_v1.md#exceptional-points-continuity-and-necessity).

Rank is lower semicontinuous in measure, by the [spectral cut argument of C973](Yin_C_A0973_v1.md#the-rank-closure-as-a-borel-set).
Consequently a sequence Cauchy in rank distance has a limit in that distance.
Indeed it has a measure limit by completeness, and the rank bound on differences in any tail passes to differences with that limit by lower semicontinuity.
All these statements apply without any separability assumption, using the countable neighborhood base given by norm and complementary trace tolerances tending to zero.

### Constant rank polynomial matrices

For the moment let \(B(z)\) be any rectangular polynomial matrix of constant rank on the plane.
Use \(P_B(z),Q_B(z)\) for its range projection and the range projection of its adjoint.
Both are continuous in trace Hilbert norm by the [constant rank calculation in C2722](Yin_C_A2722_v1.md#continuity), applied also to the adjoint, which is norm continuous as well.
Hence
\[
             N=(B^*B+I-Q_B)^{-1},\qquad B^\dagger=N B^*
\]
are continuous in measure.
The inverse exists as an affiliated unit by the kernel decomposition for \(B^*B\), and the displayed relative inverse is the inverse between supports extended by zero.

For two evaluations \(X=B(z), Y=B(z+b)\), write \(P_X,P_Y\) for the corresponding range projections.
The exact identity
\[
     P_Y-P_X=(I-P_Y)(Y-X)X^\dagger
                      +(Y^\dagger)^*(Y-X)^*(I-P_X)                    \tag{3}
\]
holds in the affiliated algebra.
Indeed the first term is \(-(I-P_Y)P_X\), since \((I-P_Y)Y=0\) and \(XX^\dagger=P_X\).
The second is \(P_Y(I-P_X)\) by the analogous adjoint identities.
Apply (3) also to \(B^*\) for the difference of the \(Q_B\)'s.
Writing \(N_X,N_Y\) for the inverses above, use
\[
          N_Y-N_X=-N_Y\big(Y^*Y-X^*X-(Q_Y-Q_X)\big)N_X.                \tag{4}
\]

Here are details justifying Taylor expansion in this topology.
Consider together the finite list \(B,B^*,P_B,Q_B,N,B^\dagger,(B^\dagger)^*\).
Each difference between its values at \(z+b,z\) is a finite sum of products of entries at the two points with a polynomial factor in \(b\) vanishing at zero and having coefficients continuous in \(z\).
For (3) this factor is \(Y-X\) or its adjoint.
In (4) use the formula for \(Q_Y-Q_X\) and the polynomial difference \(Y^*Y-X^*X\).
Take the difference of the product \(N B^*\) by changing one factor at a time.
All the polynomial factors come from \(B,B^*\) and their ordinary products at the two points.

Difference quotients in either real direction give continuous derivatives by the continuity of the operations, and each first derivative is a polynomial expression in the list and the ordinary derivatives of the polynomial data.
The product rule follows by taking a difference one factor at a time, so further differentiation gives all iterated derivatives with continuity in measure.
They commute by induction in their order.
In fact differentiate the exact differences as functions of \(b\) at zero in any prescribed order.
At least one derivative must hit the vanishing polynomial factor for a term to survive.
Only lower order derivatives of the list remain in that term, so by induction the result is independent of the order, using the ordinary Leibniz counts with the factors kept in place.

The same differences give (1) for the list by induction on \(d\), starting with continuity.
In a product with a vanishing factor use expansions through degree \(d-1\) for the values at \(z+b\).
Every discarded error after division by \(|b|^d\) tends to zero in measure, because the polynomial factor divided by \(|b|\) has bounded coefficients on compact sets of center points and bounded increments.
The resulting coefficients agree with the partial derivatives divided by factorials by the differentiation just checked.
These statements are uniform on compact sets.
Given any sequence of centers in the compact set, pass to a subsequence on which both the centers and the unit increment directions converge.
All retained operator factors before division converge in measure where used, and the scaled polynomial differences and normalized monomials of matching degrees converge as well.
Thus the product rules for the error terms follow from continuity of multiplication, and a sequence violating uniformity is impossible.
Every iterated derivative is itself a finite polynomial expression in the list and polynomial data, so multiplying expansions gives (1) also for those derivatives.

### Uniform rank approximation

Apply the calculation to \(B_n(z)\) from C2722, with \(P_B=P_n\).
For \(m\ge n\), nesting gives
\[
                      \operatorname{rk}(P_m-P_n)=e_m-e_n\le \nu-e_n.
\]
If a function has rank at most \(c\) everywhere, the rank of a difference quotient is at most \(2c\) by subadditivity.
By lower semicontinuity this holds for its derivative in measure when that derivative exists.
Iteration for \(P_m-P_n\) gives the bound \(2^{|\alpha|}(\nu-e_n)\) on the rank of the derivative difference.

Thus \(D^\alpha P_n\) tends in rank uniformly on the plane to a function \(U_\alpha\), continuous in measure by uniform convergence there, with \(U_0=P^\circ\).
For fixed \(\alpha,d\) write the quotient in (1) using the \(U\)'s in place of the derivatives.
Its difference from the quotient for \(P_n\) has rank at most
\[
         \left(2^{|\alpha|}+\sum_{|\beta|\le d}2^{|\alpha|+|\beta|}\right)
                  (\nu-e_n)
\]
for every nonzero increment and every center.
First choose \(n\) to make this rank arbitrarily small, then use the constant rank Taylor estimate on the given compact set.
This proves the convergence for the \(U\)'s.
Taking \(d=1\) successively identifies \(U_{\alpha+\mathbf e_i}\) with the \(i\)-th partial derivative of \(U_\alpha\), for the two standard coordinate vectors \(\mathbf e_i\).
This proves (1), (2) and commutation of derivatives.

### The coefficient rings

At integer \(w\) the finite convolution kernel projection \(F_n\) is obtained from the finite input matrix \(X\) as \(I-X^\dagger X\).
All evaluations \(B_n(w)\), range projections, relative inverses and the formulas above then use only rational regular operations.
Real direction differentiation of the polynomial data preserves these coefficients, and differentiation in the imaginary direction also permits \(i\).
Thus the finite derivatives have the asserted coefficients.
The uniform rank limit gives the claim in the respective rank closure.
With integer ranks [C2722](Yin_C_A2722_v1.md#two-finite-families-of-columns) gives \(P^\circ=P_{kh+1}\) everywhere, so finite differentiation suffices.
All the finite operations can be written on the original labels without any rank decisions.

## Current assessment

[Selected decision](#decision-reviewed-measure-derivatives)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T10:22 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All real derivatives and compact-uniform Taylor asymptotics in measure of the selected kernel, rank bounds on the derivative error, and descent to the indicated coefficient rings. |
| argument | [Argument](#argument) | Constant rank projections and relative inverses, algebraic differentiation in measure, compact-uniform expansions and uniform rank approximation. |
| dependency | [C2722](Yin_C_A2722_v1.md#decision-reviewed-continuous-part) | Polynomial solution projections, constant ranks and their increments, Hilbert continuity and finite stabilization. |
| dependency | [FK86, Yin U001](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Completeness and the finite tracial topological star algebra, using the accepted statements only. |
| dependency | [C938](Yin_C_A0938_v1.md#decision-reviewed-planar-criterion) | Continuity of inversion at units. |
| dependency | [C973](Yin_C_A0973_v1.md#decision-reviewed-compact-projections) | Rank lower semicontinuity under measure convergence. |
| support | [C143](Yin_C_A0143_v1.md#decision-analytic-laurent-specialization) | Comparison with scalar Laurent asymptotics under formal invertibility. |

### Decision reviewed-measure-derivatives

| Field | Value |
| --- | --- |
| date | 2026-12-31T10:27 |
| status | proved |
| reason | The projection identities give finite Taylor expansions using multiplication in measure. For each fixed order the uniform rank errors survive division by arbitrary nonzero steps, so differentiation passes to the selected part at all points. The rank may jump for the actual kernel. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All real derivatives and compact-uniform Taylor asymptotics in measure of the selected kernel, rank bounds on the derivative error, and descent to the indicated coefficient rings. |
| argument | [Argument](#argument) | Constant rank projections and relative inverses, algebraic differentiation in measure, compact-uniform expansions and uniform rank approximation. |
| dependency | [C2722](Yin_C_A2722_v1.md#decision-reviewed-continuous-part) | Polynomial solution projections, constant ranks and their increments, Hilbert continuity and finite stabilization. |
| dependency | [FK86, Yin U001](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Completeness and the finite tracial topological star algebra, using the accepted statements only. |
| dependency | [C938](Yin_C_A0938_v1.md#decision-reviewed-planar-criterion) | Continuity of inversion at units. |
| dependency | [C973](Yin_C_A0973_v1.md#decision-reviewed-compact-projections) | Rank lower semicontinuity under measure convergence. |
| support | [C143](Yin_C_A0143_v1.md#decision-analytic-laurent-specialization) | Comparison with scalar Laurent asymptotics under formal invertibility. |
| review | [R2709](../audits/reviews/Yin_R_A2709_v1.md#finding) | Independent verification of the full statement and argument, uniform remainders, the derivative rank bound, an example of unboundedness and the coefficient rings. |
