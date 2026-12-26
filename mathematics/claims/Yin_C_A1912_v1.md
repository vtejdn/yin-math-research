---
author: Yin
---

# Three projected coordinates that must span a plane

Consider a signed equation with at most three terms at each output.
At small positive singular values the projected coordinate vectors at those terms nearly sum to zero after applying the signs.
On a torsion-free group a sufficiently large spectral space forces all three pairs in one row to span planes with a quantitative area bound.
A second estimate discards an integrable set of scales and gives a stronger angular requirement when the spectral space is small.
It uses only the three **diagonal** masses to test a strict triangle inequality.

I derived these estimates on 26 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0001](../tasks/Yin_T_A0001_v1.md#contract) on [S49](../strategies/Yin_S_A0049.md#route).
In [C1898 (7)](Yin_C_A1898_v1.md#statement) the remaining energy can come from the input or output side.
Here the tests are on the output rows alone and use the simultaneous regular translates of the projected inputs.
The integrated estimate uses the [two finite bounds in C1477](Yin_C_A1477_v1.md#two-finite-bounds).

## Statement

Let \(X\) be a matrix over \(\mathbb ZG\) for a countable discrete group \(G\), with \(n\ge1\) columns, norm at most \(R\ge2\) and at most \(R\) signed group terms in total in the chosen presentation.
Use left convolution and the trace \(\mathrm t\) summed over matrix diagonals.
Fix a presentation of each row by **at most three** terms \(\epsilon g\) at specified columns \(i\), with \(\epsilon=\pm1\), allowing repetitions.
One can apply this to all ordinary triangle boundaries of [C1910](Yin_C_A1910_v1.md#statement) with the stated incidence bound three.

Let \(P\) be an invariant orthogonal projection on the input, commuting with simultaneous right translations.
Write
\[
           x_i=P\delta_{(i,1)},\qquad a_i=\|x_i\|^2,\qquad
           a=\mathrm t(P)=\sum_i a_i .
\]
At a term \((i,g,\epsilon)\) use the signed vector \(x=\epsilon x_i g^{-1}\), writing right translations by juxtaposition.
These are the signed projected inputs at the identity output.
For a pair of such vectors use
\[
 \operatorname{area}(x,y)=
        (\|x\|^2\|y\|^2-|\langle x,y\rangle|^2)^{1/2},\qquad
 d(x,y)=\frac{\operatorname{area}(x,y)}{\|x\|\|y\|}
\]
with \(d=0\) when one vector vanishes.

### A bound at each scale

Assume \(G\) torsion-free, \(a>0\), and \(P\) orthogonal to the closure of the finitely supported vectors of \(\ker X\).
There are \(c_0,c_1>0\) depending just on \(n,R\) such that
\[
     \|XP\|_{2,\mathrm t}\le c_0 a^{3/2}
        \quad\Longrightarrow\quad
     \begin{array}{l}
        \text{some three-term row has }
            \operatorname{area}(x,y)\ge c_1 a^2\\
        \text{for every pair of terms in that row.}
     \end{array}                                                     \tag{1}
\]
Here \(\|Z\|_{2,\mathrm t}^2=\mathrm t(Z^*Z)\).
Thus the smaller eigenvalue of the two-vector Gram matrix is at least \(c a^3\) for every such pair.
These powers of \(a\) in the area and eigenvalue bounds are sharp for positive spectral cutoffs.
In particular (1) applies to any nonzero invariant part of the kernel orthogonal to the finite solutions.

### Scales with bounded total loss

For \(v\ge0\) take
\[
        P=P_v=\mathbf1_{(0,e^{-v}]}(|X|),\qquad
        a_i=a_i(v),\qquad a=a(v).
\]
Fix \(0<\eta\le1\).
Let \(D(v)\) be the maximum of \(d(x,y)\) over pairs in rows of three terms with
\[
       \|x\|,\|y\|\ge e^{-\eta v/4},
       \qquad
       \text{the third length at least }e^{-\eta v/2}.                \tag{2}
\]
Use maximum zero for the empty list.
For every \(A>0\) there is a uniform finite \(C=C(n,R,\eta,A)\) such that
\[
                   \boxed{\quad
       \int_{\{v:(1+v)D(v)\le A\}}a(v)\,dv\le C .
                          \quad}                                    \tag{3}
\]
For a single fixed matrix, including its group labels, there is even a \(\delta>0\) such that
\[
                          \int_{\{v:D(v)\le\delta\}}a(v)\,dv<\infty .
                                                                        \tag{4}
\]
No torsion restriction is needed in (3) and (4).

For a triple of positive lengths \(l_1,l_2,l_3\) use the relative slack
\[
                 \sigma=\frac{\sum l_i-2\max l_i}{\min l_i}.
\]
It may be negative for an approximate relation.
There is an absolute \(c>0\) such that outside a set of scales with uniformly bounded integral of \(a(v)\) for fixed \(n,R,\eta\), some three-term row has two lengths at least \(e^{-\eta v/4}\), all lengths at least \(e^{-\eta v/2}\) and
\[
                       \sigma\ge c/(1+v)^2 .                         \tag{5}
\]
For a single fixed matrix we may replace the right side by a fixed positive number depending on the matrix, with finite exceptional integral.
The lengths here are just square roots of the diagonal masses \(a_i(v)\), repeated according to the row.
In particular a divergent logarithmic integral off zero requires one such row carrying a divergent integral of the **total** mass on the scales where the row passes the test.
This does not say that the three diagonal masses themselves each have divergent integral.
Indeed \(\int_0^\infty a(v)\,dv\) is the negative logarithmic integral by Tonelli.

## Argument

### Changing the site representatives

Choose a set \(J\) of column types with positive \(a_i\).
Take the bipartite graph of these columns and their incident rows, with one edge for each indicated occurrence from \(J\).
Take a spanning tree in each connected component.
Change the column and row representatives by \(h_i,k_b\in G\) so the label in row \(b\) becomes
\[
                             s=k_b^{-1}g h_i
\]
and all tree labels become the identity.
Starting at a root, solve for each new representative along the tree.
These changes multiply the submatrix on the left and right by diagonal group unitaries.
Writing \(y_i=x_i h_i\), the vectors of a row after common right translation by \(k_b\) and removal of signs are \(y_i s^{-1}\).
Their projective distances are unchanged.

Suppose every pair from \(J\) in a common row has distance at most \(\theta\).
The distance of the lines is the Hilbert–Schmidt distance of their rank-one projections divided by \(\sqrt2\), so satisfies the triangle inequality.
All the \(y_i\) in a component are at distance at most \(n\theta\) from a fixed root column \(y\) along the tree.
Comparing any other occurrence with a tree term in its row then gives
\[
                         d(y,y s^{-1})\le(2n+1)\theta               \tag{6}
\]
for every label of the component.
An isolated column has no labels to test.

### A finite component when the lines are too close

Assume torsion-freeness.
For any nonidentity \(s\) and any \(y=x_i h_i\ne0\),
\[
                             d(y,y s^{-1})\ge c\, a_i .             \tag{7}
\]
Indeed for \(z=y/\sqrt{a_i}\) one has \(Pz=z\), and
\[
                \sum_{j\in\mathbb Z}|\langle z,z s^j\rangle|^2
                         \le 1/a_i
\]
because the corresponding coordinate vectors \(\delta_{(i,h_i s^j)}\) are distinct and orthonormal.
By the triangle inequality the distance at step \(j\ge0\) is at most \(j\) times the one-step distance.
Using \(0\le j\le\lceil2/a_i\rceil\) as in [C1661](Yin_C_A1661_v1.md#parallel-columns) gives (7).

Put \(\kappa=R^{1-n}\) and choose \(0<\beta<1\) so that \(R\sqrt n\,\beta\le\kappa/4\).
Arrange the lengths \(\sqrt{a_i}\) in decreasing order.
Stop at the first ratio of the next length to the current length below \(\beta\), or at the last length if none occurs.
Use these initial types as \(J\).
Its smallest length \(l\) satisfies \(l\ge\beta^{n-1}\sqrt{a/n}\) and every length off \(J\) is at most \(\beta l\).
Thus if every pair from \(J\) in a common row has \(d\le c_2 a\), with \(c_2>0\) sufficiently small depending just on \(n,R\), (6) and (7) force all the changed labels to be trivial.

Write \(E_J\) for the corresponding coordinate projection on the input.
In this case \(X|_J\) is unitarily equivalent by these changes to an ordinary integral matrix at each site.
Its least positive singular value, when present, is at least \(\kappa\), since the product of the nonzero Gram eigenvalues is a positive integer and the rank is at most \(n\).
Its kernel is generated by finitely supported solutions, still of finite support when we undo the changes and extend by zero.
Therefore \(E_J P\) is orthogonal to that kernel and
\[
           \kappa l\le\kappa\|E_JP\|_{2,\mathrm t}
              \le\|X E_JP\|_{2,\mathrm t}
              \le\|XP\|_{2,\mathrm t}+R\sqrt n\,\beta l .
\]
This is impossible under the hypothesis in (1) for small enough \(c_0\), since \(a\le n\).

There is consequently a pair with area at least \(c_2 a l^2\ge c_3 a^2\).
The sum of the signed vectors at the row is \(P X^*\) applied to the root at that row and has norm at most \(\|XP\|_{2,\mathrm t}\).
Each vector has length at most \(\sqrt a\).
With just two terms the area would be at most \(c_0 a^2\).
With three terms replacing either vector of the pair by the third changes the area by at most \(c_0 a^2\), by the triangle inequality for the exterior product.
Decrease \(c_0\) to be less than \(c_3/2\).
This gives (1) and the eigenvalue estimate by dividing the squared area by the upper bound \(2a\) for the larger eigenvalue.

### Sharpness

On the infinite cyclic group with generator \(u\) use
\[
                            X=\begin{pmatrix}1-u&1\\0&1-u\end{pmatrix}.
\]
It is injective by Fourier transformation.
The larger singular value of the two by two matrix on the circle is between one and three, so the smaller one is comparable to \(|1-u|^2\) by the determinant.
For \(P=\mathbf1_{(0,h]}(|X|)\) at small \(h\), \(a\) is comparable to \(\sqrt h\), with supports on the circle where \(|1-u|\le C\sqrt h\).
In particular \(\|XP\|_{2,\mathrm t}\le h\sqrt a=o(a^{3/2})\).
The only three-term row has two terms at the first input, with opposite signs.
For those terms the norm of their sum is at most \(C\sqrt h\,\sqrt a\le C' a^{3/2}\).
Their area is therefore at most \(C' a^2\), and their smaller Gram eigenvalue is at most a constant times \(a^3\) by testing equal coefficients.
This proves sharpness.

### The cost when the changed labels have small expansion

For a fixed submatrix \(Y\) obtained from a component after changing representatives let \(S\) be its displayed labels together with the identity.
Use
\[
               \alpha_S=\inf_{0<|F|<\infty}
                         \frac{|FS|-|F|}{|F|},\qquad F\subset G .
\]
When (6) holds in that component,
\[
                          \alpha_S\le C(n,R)\theta .                 \tag{8}
\]
To see this take a unit normalization \(z\) of its root vector \(y\).
For each \(s\) there is a phase \(w_s\) such that
\(\|z s^{-1}-w_s z\|\le\sqrt2\, d(z,zs^{-1})\), by the inner product formula for the distance.
The probability on \(G\) summing the squared moduli of \(z\) over the column types therefore differs from its translate by \(s^{-1}\) in \(\ell^1\) norm by at most \(2\sqrt2(2n+1)\theta\), by Cauchy–Schwarz.
The bound is the same for translation by \(s\).
Integrate the sizes of the finite positive superlevel sets of this probability to get one.
Integrating their boundary sizes for \(S\) gives at most the sum of those translation errors, by integrating the differences of indicators one translate at a time.
This proves (8).

For every \(V>0\), with \(r=\operatorname{rk}Y\) and \(b_Y(t)=\mathrm t\mathbf1_{(0,t]}(|Y|)\),
\[
                \int_0^V b_Y(e^{-w})\,dw
                        \le r\log R + r V\alpha_S .                 \tag{9}
\]
In fact take the [whole row section of C1474](Yin_C_A1474_v1.md#statement) over the trivial subgroup with rows at \(F\) and columns at \(FS\), allowing zero padding for any collected terms.
Write \(l=|F|\), \(k=|FS|\).
The section has rank at least \(lr\), and its integral entries imply that the logarithm on its full positive spectrum is nonnegative by the product of nonzero Gram eigenvalues.
The same is true on its largest mass \(lr\), even for a fractional mass, by averaging the decreasing rearrangement.
Apply the upper bound in [C1477 (1)](Yin_C_A1477_v1.md#two-finite-bounds) to see that the logarithmic integral on the largest mass \(lr/k\) of \(|Y|\) is nonnegative.
The trivial zero-rank case needs no comparison.
Since \(\|Y\|\le R\), on this mass the negative part costs at most \(r\log R\).
On the remaining positive mass the logarithm truncated at depth \(V\) costs at most \(r(1-l/k)V\).
Taking the infimum over \(F\) proves (9).
In particular no uniform lower bound on expansion is assumed.

### Selecting the columns at a depth

For \(P=P_v\) choose
\[
                    J=J(v)=\{i:\sqrt{a_i}\ge e^{-\eta v/4}\}.
\]
The norm of the row sum of projected vectors is at most \(e^{-v}\) since \(\|X P_v\|\le e^{-v}\).
For a pair from \(J\), if a third term has length less than \(e^{-\eta v/2}\), or is absent, the norm of the sum of the pair is at most \(e^{-v}+e^{-\eta v/2}\).
Projecting perpendicular to either vector and dividing by the other length bounds the projective distance by \(2e^{-\eta v/4}\).
All other pairs from \(J\) satisfy (2).
It follows from (8) that on every component
\[
                    \alpha_S\le C(n,R)
                           \big(D(v)+2e^{-\eta v/4}\big) .          \tag{10}
\]

On the other hand the total mass off \(J\) is at most \(n e^{-\eta v/2}\), and
\[
             \|X E_J P_v\|_{2,\mathrm t}^2
                      \le 2n e^{-2v}+2R^2 n e^{-\eta v/2}.
\]
The images of the components use disjoint rows.
In each component the part of \(P_v\) projected onto those input columns is orthogonal to the kernel of the restricted matrix.
Indeed extension by zero takes that kernel into \(\ker X\).
This holds also after transforming both the columns and the projection by the chosen unitaries.
For the spectral cutoff \(e^{-\eta v/8}\) in \(|Y|\), the input mass on the positive part below or at the cutoff is at most \(b_Y(e^{-\eta v/8})\), since a compression of \(P_v\) is a positive contraction.
The mass above it is bounded by the squared output norm in the trace times \(e^{\eta v/4}\).
Summing over components gives
\[
                a(v)\le C(n,R)e^{-\eta v/4}
                       +\sum_{Y\text{ at }J(v)} b_Y(e^{-\eta v/8}). \tag{11}
\]

Fix the trees and representatives once for each of the at most \(2^n\) column sets.
There are at most \(n2^n\) resulting component matrices.
On the set in (3), (10) bounds \((1+v)\alpha_S\) by \(C(n,R,\eta,A)\).
For a particular component with \(\alpha_S>0\), integrate its term in (11) only up to \(C(n,R,\eta,A)/\alpha_S\), using (9) with \(w=\eta v/8\).
This gives a common finite bound independent of \(\alpha_S\).
For \(\alpha_S=0\) the same bound follows by taking \(V\to\infty\) in (9).
Integrating the first term of (11) proves (3).
All choices of scales here are measurable by spectral calculus and the finite lists of types and pairs.

For (4), among the finite list of component matrices for the fixed input take the least strictly positive \(\alpha_S\), if any.
Choose \(\delta>0\) small enough in (10), and then \(v\) large enough, to exclude every positive \(\alpha_S\) on \(D(v)\le\delta\).
If all \(\alpha_S\) vanish this already holds.
Apply (9)–(11) as before.
The bound in (4) makes no uniformity assertion in the labels.

### A test on three diagonal entries

Take any row counted in (2).
Order its vectors \(x,y,z\) by lengths \(l_1\le l_2\le l_3\) and put \(e=e^{-v}\).
The sum has norm at most \(e\), so
\[
          l_1+l_2-\|x+y\|\le l_1\sigma+e.
\]
Writing hats for the unit vectors, the left side equals
\[
         \frac{l_1 l_2\|\widehat x-\widehat y\|^2}
                      {l_1+l_2+\|x+y\|}
             \ \ge\ \frac{l_1}4\|\widehat x-\widehat y\|^2 .
\]
Moreover
\[
              \|z+l_3\widehat y\|
                 \le e+l_1\|\widehat x-\widehat y\|
                                      +|l_1+l_2-l_3|.
\]
For the last absolute value use \(\sigma\ge-e/l_1\), by the triangle inequality.
Since \(\sigma\le1\) and \(e/l_1\le e^{-v/2}\), all three squared projective distances are bounded above by an absolute constant times \(\max(0,\sigma)+e^{-v/2}\).
This uses the projective triangle inequality and the fact that the line distance is at most the ordinary distance between chosen unit representatives.
Outside the set in (3) with \(A=1\) the maximum in (2) exceeds \(1/(1+v)\).
The exponential error can be absorbed at an absolute depth, and the bounded initial interval costs at most its length times \(n\).
This proves (5).
The same reasoning with (4) gives the fixed-matrix assertion.

The tests require genuinely two-dimensional projected inputs even if the row coefficients are scalars.
They do not give an upper bound on the loss from rows satisfying (2) and (5).
The integrated tests apply in particular to the divergent case with torsion in C1910, so that part alone does not distinguish it from a possible torsion-free failure.

## Current assessment

[Selected decision](#decision-reviewed-projected-coordinates)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T05:41 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The pointwise area and Gram eigenvalue bounds, sharpness, uniform and individual exceptions and the diagonal test. |
| argument | [Argument](#argument) | Tree representatives, projective displacement, finite columns and sharpness, expansion and finite sections, active components and the three lengths. |
| dependency | [C1661](Yin_C_A1661_v1.md#decision-reviewed-cubic-nullity) | The distance argument along powers of a nonidentity element. |
| dependency | [C1474](Yin_C_A1474_v1.md#decision-reviewed-scaled-sections) | The convention for whole row sections over the trivial subgroup. |
| dependency | [C1477](Yin_C_A1477_v1.md#decision-reviewed-sharp-sections) | The rank sandwich and the upper bound at partial positive mass in (1). |
| dependency | [C1898](Yin_C_A1898_v1.md#decision-reviewed-two-term-paths) | Comparison with the simultaneous input and output estimate (7). |
| dependency | [C1910](Yin_C_A1910_v1.md#decision-reviewed-all-triangles) | The ordinary boundary tests, three terms per row and divergence in the torsion example. |

### Decision reviewed-projected-coordinates

| Field | Value |
| --- | --- |
| date | 2026-12-26T05:49 |
| status | proved |
| reason | I accept the pointwise and integrated conclusions after R1877 checked the gauges, finite-support orthogonality, sharpness and the exceptional-set integration using finite row sections. A row selected on a divergent set of scales need not carry the full loss on its three coordinates. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The pointwise area and Gram eigenvalue bounds, sharpness, uniform and individual exceptions and the diagonal test. |
| argument | [Argument](#argument) | Tree representatives, projective displacement, finite columns and sharpness, expansion and finite sections, active components and the three lengths. |
| dependency | [C1661](Yin_C_A1661_v1.md#decision-reviewed-cubic-nullity) | The distance argument along powers of a nonidentity element. |
| dependency | [C1474](Yin_C_A1474_v1.md#decision-reviewed-scaled-sections) | The convention for whole row sections over the trivial subgroup. |
| dependency | [C1477](Yin_C_A1477_v1.md#decision-reviewed-sharp-sections) | The rank sandwich and the upper bound at partial positive mass in (1). |
| dependency | [C1898](Yin_C_A1898_v1.md#decision-reviewed-two-term-paths) | Comparison with the simultaneous input and output estimate (7). |
| dependency | [C1910](Yin_C_A1910_v1.md#decision-reviewed-all-triangles) | The ordinary boundary tests, three terms per row and divergence in the torsion example. |
| review | [R1877](../audits/reviews/Yin_R_A1877_v1.md#finding) | Independent assessment of the entire result, constants and uses of the five direct dependencies. |
