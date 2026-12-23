---
author: Yin
---
# Scalar kernels with prescribed ranks and no finite generating family of translates

The row in [C161](Yin_C_A0161_v1.md#statement) has a kernel of dimension one, with a precise loss if its generators are restricted to a finite interval of heights.
A scalar compression carries this loss to a single group-ring element.
There are two useful choices of the compression.
Free conjugates give an explicit rational kernel projection in the torsion-free analytic question.
Orthogonal coefficients in two lamp positions keep the group amenable in the algebraic question.

I developed this argument for Yin on 23 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0002](../tasks/Yin_T_A0002_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract).
[C248 v3](Yin_C_A0248_v3.md#statement) already realizes arbitrary individual ranks with nonzero finite annihilators in the amenable case.
Here we specify the ranks on both sides of zero products simultaneously and the rate at which bounded intervals recover the kernels.

## Statement

Write \(r(B)\) for regular rank using the group trace and its unnormalized matrix extension, and \(\nu(B)\) for kernel dimension.
For a group \(J\) with an epimorphism to \(\mathbb Z\) called height, let \(w_n(B)\) be the dimension of the closed span of all right translates of the Hilbert kernel vectors of \(B\) supported on \(n\) consecutive heights.
An integral scalar square is \(c^*c\) with \(c\in\mathbb ZJ\).

### The analytic question

The existence of a nonzero complex group-ring scalar with nontrivial regular kernel on some torsion-free group is equivalent to the following assertion.
For every \(0<\theta<1\) there is a finitely generated torsion-free group with a height and an integral scalar square \(B\) supported in heights \(-1,0,1\) such that
\[
           r(B)=\tfrac12,\qquad
           \nu(B)-w_n(B)=\tfrac12\theta(1-\theta)^{n-1}
                           \qquad(n\ge1).                         \tag{1}
\]
Its kernel projection can be written with two successive scalar inversions starting from the integral group ring.
In particular one can take \(\theta=1/2\).
Thus the analytic question is equivalent to eventual height stabilization for scalar squares with this inversion bound, in the sense that all nonzero scalars are injective exactly when stabilization always holds.
The groups here need not be amenable.

### The amenable question

Suppose [A0002](../tasks/Yin_T_A0002_v2.md#contract) fails.
Take any countable list of finite tuples
\[
       (r_1,\ldots,r_j),\qquad r_i>0,\qquad \sum_i r_i<1 .
\]
Prescribe \(0<\theta_i<1\) independently for every position of every tuple.
There is one finitely generated torsion-free amenable group with one height such that each tuple is realized by integral scalar squares \(B_i\) with
\[
       B_i B_l=0\quad(i\ne l),\qquad r(B_i)=r_i,\qquad
       \nu(B_i)-w_n(B_i)=c_i\theta_i(1-\theta_i)^{n-1}
                     \quad(n\ge1)                                \tag{2}
\]
for some \(c_i>0\).
The \(B_i\) are supported in heights \(-1,0,1\).
Here \(w_n\) is unchanged if one allows only integral finitely supported vectors at those heights.

Consequently each \(B_i\) has nonzero integral right annihilators, but no finite family of complex group-ring vectors in its kernel generates the full Hilbert kernel by right translations and closed linear span.
In particular
\[
   \sup\{r(y):y\in\mathbb ZJ,\ B_i y=0\}=1-r_i
\]
and even over \(\mathbb CJ\) the supremum is not attained.
These conclusions about ranks, products and finite families can also be obtained on a single two-generator torsion-free amenable group, without specifying a height there.

Thus A0002 is equivalent to requiring that on each two-generator torsion-free amenable group every integral scalar square has its kernel generated in this sense by some finite family.
It suffices even to require attainment for integral scalar squares of rank \(1/2\).
The strict inequality for the tuple sum in (2) is necessary with the asserted nonattainment.
We make no general rationality claim for the projections in (2).

## Argument

### Passing the height formula through a column

Fix a finitely generated torsion-free group \(K\) and an integral scalar \(a\) of rank \(\theta\in(0,1)\) on \(K\).
Let \(W=K\wr\mathbb Z\) be the restricted wreath product with shift \(t\) of height one, and regard \(a\) as a lamp at zero.
Use the row
\[
                         X=[\,t^{-1}-1,\,-a\,].
\]
Since \(t^{-1}-1\) is injective with dense range, \(r(X)=1\).
By [C161, (2)](Yin_C_A0161_v1.md#finite-height-intervals-in-a-wreath-product),
\[
                 \nu(X)=1,\qquad w_n(X)=1-\theta(1-\theta)^{n-1}.
\]
In fact the height-zero subgroup dimension of the window kernel on heights \(0,\ldots,n-1\) is
\[
                        d_n=n-1+(1-\theta)^n
\]
for \(n\ge1\), with \(d_0=0\).
This follows by solving the difference equation with zero boundary values, leaving one row of \(n\) independent lamp copies of \(a\).

On an independent finitely generated torsion-free group \(L\) of height zero take a positive integral scalar \(h\) with support projection \(P\) of trace \(\rho>0\), and an element \(g\) for which
\[
                      Y=\binom{h}{h g}
       \quad\text{has closed range projection}\quad P\oplus P .
\]
Use the group \(L\times W\), the scalar \(C=XY\) and \(D=C^*C\).
The closed range of \(C\) has projection \(P\otimes1\) because \(X\) has dense range and acts in the independent factor.
In particular \(r(D)=\rho\).
On \(n\) consecutive input heights the range projection of the restriction of \(Y\) consists of the \(n\) corresponding copies of \(P\oplus P\).
The projection onto its intersection with the window kernel of \(X\) is the tensor product of \(P\) with that kernel projection.
The closed range of \(XY\) on this window therefore has height-zero subgroup dimension \(2n\rho-\rho d_n\).
Indeed the range of \(Y\) is dense in the indicated subspace, and we can compute the rank of the restriction of \(X\) to the entire subspace by rank-nullity.
The windows for \(\ker D\) and \(\ker C\) coincide.
Their dimensions are \(n(1-2\rho)+\rho d_n\).
Taking successive differences by [C136](Yin_C_A0136_v1.md#interval-overlap-and-the-trace-estimate) gives
\[
                    \nu(D)-w_n(D)=\rho\theta(1-\theta)^{n-1}.       \tag{3}
\]

### The free choice

Under the analytic hypothesis, [C1400](Yin_C_A1400_v1.md#the-range-of-ranks) gives the needed \(a\) and a positive integral \(h\) with \(\rho=1/2\).
Adjoin a free cyclic generator \(g\) to the group of \(h\) to obtain \(L\).
The free positive sum formula gives \(r(Y^*Y)=1\), so the range projection is \(P\oplus P\) by trace.
Thus (3) gives (1).
Moreover
\[
 P=h(Y^*Y)^{-1}h,\qquad
 p_{\ker D}=1-C^*(CC^*+1-P)^{-1}C .
\]
The first formula is the first diagonal entry of the range projection.
For the second, \(CC^*\) has support \(P\), so adding \(1-P\) gives an affiliated unit.
Polar decomposition proves the projection formula.
Both inverses are actual scalar affiliated inverses.
Conversely a square as in (1) is itself a scalar defect.
If every nonzero scalar is injective, all scalar kernel dimensions stabilize at once, including for the zero element.

### The amenable choice

By [C96](Yin_C_A0096_v1.md#an-integral-annihilator-on-a-direct-power) there is a finitely generated torsion-free amenable group \(K_0\) with nonzero integral \(x,y\) satisfying \(xy=0\).
Let \(A=x^*x\), \(A'=yy^*\).
They are positive with orthogonal supports of positive traces.
In \(L=K_0^2\rtimes\mathbb Z\) let \(g\) generate the infinite cyclic group acting by interchange of the two factors, and set
\[
                        h=A\otimes A',\qquad \rho=r(A)r(A').
\]
Then \(P\) and \(g^{-1}Pg\) are orthogonal, so \(Y^*Y=h^2+g^{-1}h^2 g\) has rank \(2\rho\), giving the required range projection.
All the groups used here are torsion-free and amenable by their base and quotient descriptions.
Keep this same \(L,h,g\) throughout.

### Orthogonal positions

For any tuple in (2) we first construct pairwise orthogonal positive integral scalars \(E_i\) with ranks \(e_i>r_i\) inside a finite direct power of \(K_0\).
Put \(\alpha=r(A)\in(0,1)\).
The kernels of integral matrices on an amenable group are generated densely by their finite integral solutions.
Indeed [the finite solution argument of C1092](Yin_C_A1092_v1.md#densities-of-finite-solutions-and-outputs) gives density for finite complex solutions.
On any fixed finite support the equations have an integer matrix, so rational row reduction and denominator clearing give integral spanning vectors.
It follows that there are positive integral \(F\) with \(AF=0\) and \(r(F)\) arbitrarily close to \(1-\alpha\).
Take the sum of \(z z^*\) for a finite set of such solutions \(z\) and use normality of the trace on the increasing range projections.

Choose \(N\) with
\[
                    j\max(\alpha,1-\alpha)^N<1-\sum_i r_i .
\]
Then choose \(F\) with \(r(F)>0\) sufficiently close to \(1-\alpha\) that
\[
              (\alpha+r(F))^N>\sum_i r_i+j\max(\alpha,1-\alpha)^N .
\]
The \(2^N\) tensor products of \(A,F\) are positive and pairwise orthogonal.
Their total rank is the left side, and each has rank at most \(\max(\alpha,1-\alpha)^N\).
Allocate unused products to each \(i\) until their ranks first sum to more than \(r_i\).
The strict bound allows every step.
Take their sum as \(E_i\).
These choices for a countable list all lie inside one \(K_0\wr\mathbb Z\), using its base and placing this entire group at height zero.

### Arbitrary ranks with a common height

For each \(i\) choose
\[
          0<z_i<\min(\rho,r_i/e_i),\qquad
          l_i=z_i/\rho,\qquad
          f_i=\frac{r_i/e_i-z_i}{1-z_i}.
\]
Thus \(0<l_i,f_i<1\).
By [C248 v3](Yin_C_A0248_v3.md#statement) take a single finitely generated torsion-free amenable \(K\) realizing the entire countable list of \(\theta_i,l_i,f_i\) as ranks of positive integral scalars.
Use the \(\theta_i\) as the lamp ranks in (3) on the same \(L\times W\), producing \(D_i\).
In two more independent copies of \(K\) at height zero take positive integral scalars \(U_i,V_i\) of ranks \(l_i,f_i\), respectively.
Write \(C_i=X_iY\) for the corresponding unsquared scalars, so \(D_i=C_i^*C_i\).
Take the product of all these groups with one more infinite cyclic group generated by \(v\) at height zero, and set
\[
                 T_i=C_i U_i+ v V_i,\qquad
                 B_i=(E_i T_i)^*(E_i T_i).
\]
Since \(C_i\) only uses heights \(-1,0\), this gives the required height bound.
The different factors \(E_i\) are orthogonal within each tuple and commute with all \(T_i,T_i^*\).

On the support of \(V_i\) the operator \(T_i\) is injective.
Indeed, use the separate integer coordinate for powers of \(v\).
On \(N\) successive positions of this coordinate the internal equations on restrictions of kernel vectors read
\[
                        C_i U_i\xi_j + V_i \xi_{j-1}=0 .
\]
On that support the last coordinate determines all others uniquely.
The closed subspace satisfying just these equations and the support condition therefore has dimension at most one over the subgroup omitting \(v\), by the injective projection to the last coordinate.
The compression of the relevant kernel projection is bounded by the projection onto this subspace.
Its trace over the subgroup is \(N\) times the original kernel trace on this part, so that trace is zero.

All split projections from \(E_i,U_i,V_i\) lie on independent factors of height zero and commute with the equations.
On the kernel of \(V_i\), the operator \(T_i=C_iU_i\) vanishes on the kernel of \(U_i\), and on its support has precisely the kernel of \(C_i\), by commutation and injectivity there.
It follows that
\[
                r(B_i)=e_i\big(f_i+(1-f_i)l_i\rho\big)=r_i .
\]
Each full kernel summand on the factors of height zero, tensored with the entire height space, is generated by its vectors at a single height.
The only remaining kernel summand is the product of the supports of \(E_i,U_i\), the kernel of \(V_i\), and the kernel of \(C_i\).
Restriction to an interval and generation by right translates on this summand just tensor the corresponding operations for \(C_i\) with the fixed spaces on the other factors.
Indeed the interval projection acts in the \(W\) coordinate alone, and simple tensors span densely in each product space.
Hence (3) gives (2) with
\[
                           c_i=e_i(1-f_i)l_i\rho>0 .
\]

### Finite solutions and nonattainment

Each fixed input interval gives a finite integral matrix on the height-zero subgroup, by taking the finitely many output heights reached by that interval.
This subgroup is amenable.
The finite solution argument above therefore gives the same closed span after restricting to integral solutions.
Any finite set of complex group-ring solutions has a common finite height width bound, so (2) prevents exhaustion.
Conversely all finite solutions together generate the entire kernel by the same amenable argument.
For any finite family of integral solutions \(y_l\), their span under translations has closure equal to the closed range of \(\sum_l y_l y_l^*\), itself an integral solution.
This gives the supremum and its nonattainment.
If the tuple ranks summed to one, the sum of all the other positive elements in a tuple would already attain it.

The [two-generator embedding of C248 v3](Yin_C_A0248_v3.md#a-uniform-two-generator-embedding) preserves amenability and torsion-freeness.
Nonattainment persists in any overgroup.
Indeed a finite family of group-ring solutions in the overgroup decomposes into finitely many components on right cosets, each a translate of a finite solution in the original group.
The closed space generated there by all these components after translation back has dimension strictly below the nullity.
Its projection in the original group von Neumann algebra on passage to the larger group still has the same trace and contains the original proposed family in its range.
This proves the two-generator statements.
If A0002 holds, amenable localization makes every nonzero scalar injective, and the zero scalar needs just the identity as a generator of its kernel.

## Current assessment

[Selected decision](#decision-reviewed-scalar-windows)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T11:15 |
| status | open |
| reason | The formulas and the distinctions between analytic and amenable hypotheses await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Scalar height losses, two actual inverses, and simultaneous orthogonal ranks with nonattainment in the amenable class. |
| argument | [Argument](#argument) | Compressed height intervals, two choices of the column, assignment of orthogonal supports, and a separate cyclic coordinate to keep one square at the prescribed height width. |
| dependency | [C96](Yin_C_A0096_v1.md#decision-alternating-coefficients) | An integral zero product after finite direct powers. |
| dependency | [C136](Yin_C_A0136_v1.md#decision-interval-increments) | Dimension of the span of translates from the differences of window dimensions. |
| dependency | [C161](Yin_C_A0161_v1.md#decision-ore-graph-kernels) | The wreath product row and its exact dimensions. |
| dependency | [C248 v3](Yin_C_A0248_v3.md#decision-reviewed-scalar-dichotomy) | Countable positive scalar realizations and the two-generator amenable embedding. |
| dependency | [C1092](Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Finite solutions on amenable groups and density of their span. |
| dependency | [C1400](Yin_C_A1400_v1.md#decision-reviewed-scalar-compression) | Positive integral scalar ranks under the analytic hypothesis, and the free conjugate column calculation. |

### Decision reviewed-scalar-windows

| Field | Value |
| --- | --- |
| date | 2026-12-23T11:18 |
| status | proved |
| reason | I accept (1) and (2) and the equivalences at their respective scopes. The column has the full range projection required in the interval computation. Orthogonal positive positions, a second cyclic coordinate and amenable finite solutions give nonattainment with the simultaneous prescribed ranks. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Scalar height losses, two actual inverses, and simultaneous orthogonal ranks with nonattainment in the amenable class. |
| argument | [Argument](#argument) | Compressed height intervals, two choices of the column, assignment of orthogonal supports, and a separate cyclic coordinate to keep one square at the prescribed height width. |
| dependency | [C96](Yin_C_A0096_v1.md#decision-alternating-coefficients) | An integral zero product after finite direct powers. |
| dependency | [C136](Yin_C_A0136_v1.md#decision-interval-increments) | Dimension of the span of translates from the differences of window dimensions. |
| dependency | [C161](Yin_C_A0161_v1.md#decision-ore-graph-kernels) | The wreath product row and its exact dimensions. |
| dependency | [C248 v3](Yin_C_A0248_v3.md#decision-reviewed-scalar-dichotomy) | Countable positive scalar realizations and the two-generator amenable embedding. |
| dependency | [C1092](Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Finite solutions on amenable groups and density of their span. |
| dependency | [C1400](Yin_C_A1400_v1.md#decision-reviewed-scalar-compression) | Positive integral scalar ranks under the analytic hypothesis, and the free conjugate column calculation. |
| review | [R1358](../audits/reviews/Yin_R_A1358_v1.md#finding) | Independent inspection of both constructions, the two inverses, window increments, all simultaneous choices and transfer of nonattainment. |
