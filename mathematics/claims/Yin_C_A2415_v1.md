---
author: Yin
---

# The entropy estimate on two coordinates and the determinant sign with two shared inputs

In a matrix over a free product, one can have arbitrarily many equations, private input coordinates and free factors while sharing just two input coordinates.
The following sign theorem for these matrices uses the determinant and rank hypotheses separately on the factors.
The key is the sharp factor two in [C2414 (2)](Yin_C_A2414_v1.md#statement).
A zero difference there leads to a unitary, for which a change of variables in integer polynomials supplies the same factor.

## Statement

Use left convolution, regular traces summed on matrix diagonals, closed images and the omitted-zero logarithm \(\mathcal P\).
For a discrete group \(J\) assume

* \(D(J)\), meaning \(\mathcal P(T)\ge0\) for all square matrices over \(\mathbb ZJ\),
* integral trace ranks of all finite matrices over \(\overline{\mathbb Q}J\), using the algebraic numbers in \(\mathbb C\).

### Heights

Let \(R\) be the actual star-regular closure of \(\mathbb QJ\) in the affiliated algebra.
Use **any** height \(h\) of [C676, condition 2](Yin_C_A0676_v1.md#statement).
Write \(P\) for a subspace or its orthogonal projection over \(R\), \(d(P)\) for its trace and \(\ell_P(B)\) for the trace logarithm of the compression of a positive definite real scalar metric \(B\) to \(P\).
A rational line means a one-dimensional rational scalar subspace amplified by the identity on the group Hilbert space.
If \(P\) has two coordinates and \(d(P)=1\), then for every \(B\)
\[
 \boxed{\quad 2h(P)+\ell_P(B)\ge \tfrac12\log\det B+\log 2\quad}     \tag{1}
\]
unless \(P\) is a rational line.
Consequently [the entropy test C692 (3)](Yin_C_A0692_v1.md#statement) holds in all sizes at most two.

### A free product

Let \(J_1,\ldots,J_m\) satisfy these hypotheses separately.
Over \(G=*_{i=1}^m J_i\) take the stack with rows
\[
           (z_1,\ldots,z_m,x)\longmapsto X_i z_i+Y_i x,\qquad
                   X_i,\ Y_i\text{ over }\mathbb ZJ_i.              \tag{2}
\]
All sizes are finite, \(z_i\) have arbitrary sizes including zero and \(x\) has at most two coordinates.
For the resulting rectangular matrix \(T\),
\[
                             \mathcal P_G(T)\ge0.                    \tag{3}
\]
The bound includes singular stacks.
In particular it removes the shared-coordinate loss of [C730 (9)](Yin_C_A0730_v1.md#a-bound-depending-only-on-the-common-coordinates) under the rank and width assumptions here.
The number of common inputs is essential to this argument.

## Argument

### Testing integral forms

By [C399 v4, dimension groups](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) applied to \(\overline{\mathbb Q}J\), projections over its star-regular closure have integral trace in every size.
This closure contains \(R\).
A nonzero single element of the larger closure is invertible there, since both supports have trace one and the relative inverse belongs to the ring.
The entries of \(R\) are fixed under coefficient conjugation since all starting coefficients are rational and conjugation respects the operations and relative inverses.

Take \(d(P)=1\) and suppose \(P\) is not a rational line.
Use the full determinant \(\Delta_P\) for the trace on this corner, a state.
For every \(M\in M_2(\mathbb Z)\) either \(PMP|_P=0\) or
\[
                         \Delta_P(PMP|_P)\ge e^{-2h(P)}.             \tag{4}
\]
Indeed in the second case the compression has full rank by integrality.
Apply the height inequality to \((u,v)\mapsto Mu+v\) on \(P\oplus P^\perp\).
The closed image is full and the kernel is zero.
The logarithm equals that of the compression by block triangular additivity with identity on \(P^\perp\).
Here and below we use [C675 on the supports](Yin_C_A0675_v1.md#maps-between-subspaces) and the [logarithmic ring and multiplicativity](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms).
In this case one can first remove the off-diagonal block by a bounded shear on the source.
Complement symmetry gives (4).

Write
\[
                 B=\sum_{i=1}^3 b_i v_i v_i^{\mathsf T},
      \qquad b_i\ge0,\quad v_i\in\mathbb Z^2,\quad
                       |\det(v_i,v_j)|=1\quad(i\ne j).
\]
To see this, take a shortest nonzero integer vector for the form \(B\).
It is primitive, so extend it to an integer basis, reducing the second vector by integer multiples of the first and choosing its sign.
In this basis the matrix has entries \(a,c,c,b\) with \(0\le 2c\le a\le b\).
It is the sum of the forms for the two standard vectors and their sum with coefficients \(a-c,b-c,c\).
Transform back by the inverse transpose.
Expansion gives \(\det B=\sum_{i<j}b_i b_j\).

The three positive operators \(A_i=P v_i v_i^{\mathsf T}P|_P\) are nonzero.
Indeed vanishing would put \(P\) in the rational line orthogonal to \(v_i\), hence give equality by dimension.
If every \(A_i-A_j\) with \(i\ne j\) is nonzero, (4) and [C2414 (2)](Yin_C_A2414_v1.md#three-vertices) give
\[
                 \exp\ell_P(B)\ge2e^{-2h(P)}\sqrt{\det B}.
\]
This proves (1) in this case.
The argument so far would suffice with integral ranks just over \(\mathbb QJ\).

### Equal compressed forms

If \(A_i=A_j\), transform \(P\) to its image \(W\) under the unimodular matrix \(D\) with rows \(v_i^{\mathsf T},v_j^{\mathsf T}\).
The metric becomes \(B'=D^{-\mathsf T}B D^{-1}\).
The height inequality for \(D\) and its inverse gives \(h(W)-h(P)=\mathcal P(DP)\).
Since \(D\) is isometric between the two metrics,
\[
                 2h(W)+\ell_W(B')=2h(P)+\ell_P(B)
\]
by multiplicativity, as in [C692 (7)](Yin_C_A0692_v1.md#changing-the-inner-product).
Each coordinate map on \(W\) scales norms by \(1/\sqrt2\), with full image by trace dimension.
Thus \(W\) is the graph of a unitary \(U\), obtained by composing the second coordinate with the inverse of the first restriction, so \(U\in R\).
It is not scalar, since a scalar real unitary would give a rational line.
No nonzero integer polynomial can vanish at \(U\), since it splits in the larger division ring over the central algebraic numbers and \(U\) is nonscalar.
In fact each such polynomial is injective with dense range.

Let \(\mu\) be the spectral probability of \(U\) on the unit circle.
For any nonzero integer polynomial \(f\) of degree at most \(l\), \(l\ge1\),
\[
             h(W)\ \ge\ \tfrac12\log 2-\frac1l\int\log|f(z)|\,d\mu(z).
                                                                        \tag{5}
\]
For \(f=\sum_{i=0}^l a_i z^i\), take the \(l\)-square pencil with first \(l-1\) rows \(-z e_i^{\mathsf T}+e_{i+1}^{\mathsf T}\) for \(1\le i<l\) and last row
\((a_0,\ldots,a_{l-2},a_{l-1}+a_l z)\).
Its determinant is \(\pm f\), also for \(l=1\) with just the last entry.
This pencil at \(U\), divided by \(\sqrt2\), is the restriction of an integral scalar map on \(l\) copies of the graph in their isometric parametrization.
Its rank is full by spectral integration.
The height inequality and the same integration for the logarithm give (5), including finiteness of the integral.

Put \(a=\operatorname{Tr}(B')/2,\ c=B'_{12}\).
Then
\[
  \ell_W(B')=\int\log(a+c\operatorname{Re}z)\,d\mu(z),\qquad
  a+c\operatorname{Re}z=\eta|\alpha+\beta z|^2,\qquad
  \eta=\sqrt{a^2-c^2}\ge\sqrt{\det B'},
\]
where \(\alpha>0,\ \beta\in\mathbb R,\ \alpha^2-\beta^2=1\).
Indeed \(a>|c|\), and we can take \(\alpha\pm\beta=\sqrt{(a\pm c)/\eta}\).

On polynomials of degree at most \(l\) the real linear transformation
\[
       f\longmapsto g(w)=(\alpha-\beta w)^l
                          f\left(\frac{\alpha w-\beta}{\alpha-\beta w}\right)
\]
has determinant one.
The basis \((1+w)^j(1-w)^{l-j}\) diagonalizes it with eigenvalues \((\alpha-\beta)^j(\alpha+\beta)^{l-j}\).
The transformed coefficient lattice has covolume one.
Choose a nonzero integer \(f\) with all coefficients of \(g\) bounded by two, using the [lattice difference argument of C475](Yin_C_A0475_v1.md#a-multiplier-balanced-at-the-embeddings) on a cube of side two.
For \(w=(\alpha z+\beta)/(\alpha+\beta z)\) the circle maps to itself, and
\[
                   |f(z)|\le 2(l+1)|\alpha+\beta z|^l .
\]
Apply (5) and let \(l\to\infty\).
This gives \(2h(W)+\ell_W(B')\ge\log2+\log\eta\), proving (1).
In sizes one and two the remaining dimensions are zero and full, with equality in the entropy test there.
A rational line fails the scalar intersection hypothesis of that test by taking the line itself.

### Eliminating private columns

For each factor choose a height \(h_i\) by [C676](Yin_C_A0676_v1.md#statement).
Put \(R_i=\overline{\operatorname{im}}X_i\), using the same symbol for its projection, and
\[
       Z_i=(1-R_i)Y_i,\qquad P_i=\ker Z_i,\qquad c_i=h_i(R_i).
\]
These subspaces and maps are over the respective regular closures.
By [C676 (1) and (5)](Yin_C_A0676_v1.md#statement),
\[
 \mathcal P(X_i)\ge c_i,\qquad
 \mathcal P(Z_i D)+c_i\ge h_i(\ker(Z_i D))                           \tag{6}
\]
for every integral scalar matrix \(D\) with the appropriate number of rows.
The second inequality discards the nonnegative height of \(R_i+\operatorname{im}(Y_i D)\).
For a rational line spanned by a primitive integer vector \(v\), \(h_i(\mathbb Cv)=\log\|v\|\), with the amplification understood.
Indeed apply the height inequality first to the column \(v\) and then to an integer left inverse on its image.

All factor logarithms and ranks are preserved in \(G\) by the [subgroup inclusion in C676](Yin_C_A0676_v1.md#invariance-and-restrictions).
Write \(Z\) for the stack of the \(Z_i\).
We use
\[
                       \mathcal P(T)\ge\sum_i\mathcal P(X_i)+\mathcal P(Z).
                                                                        \tag{7}
\]
To see this, restrict each private input to the orthogonal complement of \(\ker X_i\), and the shared input to that of \(\ker Z\).
The restricted matrix is injective and has the same closed image as \(T\), namely the orthogonal sum of the \(R_i\) and the closed image of \(Z\).
In these output blocks it is triangular with diagonal the restrictions of the \(X_i\) and \(Z\).
If all their logarithms are finite they add, since the inverses of the diagonal restrictions lie in the logarithmic ring, and the remaining unit triangular factor has logarithm zero by conjugacy to its inverse by a sign.
Here one groups the private coordinates as one block.
If any logarithm is \(-\infty\), (7) is automatic.
The restriction can only decrease the logarithm because it decreases the output Gram operator on its unchanged support.
This comparison follows as well by adding a positive scalar on that support and taking limits.

### The shared inputs

It suffices to show \(\mathcal P(Z)\ge-\sum_i c_i\).
A substack with the same kernel gives a lower bound by the same Gram comparison on the inputs.
This proves the assertion if one \(P_i\) is zero, by (6) at \(D=I\).
It also settles the case of at most one coordinate, since then every other possible kernel is full.
Discard zero maps, allowing the stack to vanish.
We are left with two shared coordinates and rank-one \(P_i\).

Suppose some \(P_j\) is a rational line with primitive vector \(v\).
If all remaining kernels equal it, keep just \(Z_j\).
Otherwise take \(i\) with \(P_i\ne P_j\).
The restriction \(Z_i v\) has full column rank by integrality over its factor and is therefore also injective in \(G\).
Stack \(Z_j,Z_i\), first using the input \(P_j^\perp\) and then the unit column \(v/\|v\|\) on \(P_j\).
This stack is injective and its logarithm is at least
\[
          \mathcal P(Z_j)+\mathcal P(Z_i v)-\log\|v\|
                              \ge -c_j-c_i .
\]
Indeed project each output onto the respective closed images of \(Z_j\) and \(Z_i v\), reducing the input Gram while leaving an injective triangular map with the displayed diagonal logarithm.
Use (6) for the last inequality.

We can now suppose that none of the remaining kernels is a rational line.
A single map suffices when only one remains.
Otherwise take two, numbered one and two.
Use \(A_i=Z_i^*Z_i\) for this pair.
They are free over \(M_2(\mathbb C)\) with entrywise trace by the free product word rule.
The operators are real under coefficient conjugation.
By [C691 (4) and (5)](Yin_C_A0691_v1.md#positive-summands), writing \(\mathrm t\) for the summed matrix trace,
\[
 \begin{split}
 \lim_{s\downarrow0}\mathrm t\log(A_1+A_2+sI)
      &=\inf_{B>0}\left\{\Psi_{A_1}(B)+\Psi_{A_2}(B)-\log\det B\right\},\\
 \Psi_{A_i}(B)&\ge\mathrm t\log(A_i+B)-\log 2\\
              &\ge 2\mathcal P(Z_i)+\ell_{P_i}(B)-\log 2\\
              &\ge \tfrac12\log\det B-2c_i .
 \end{split}
\]
The infimum uses positive definite real symmetric matrices.
The first inequality takes the identity in the supremum.
For the second, pivot on \(P_i\).
The remaining Schur complement dominates the restriction of \(A_i\) to its positive support, since the added Schur complement of \(B\) is positive.
The last inequality uses (6) and (1).
Thus the pair has zero kernel and its stacked logarithm is at least \(-c_1-c_2\).
This finishes (3).

## Current assessment

[Selected decision](#decision-reviewed-two-shared-inputs)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T18:54 |
| status | open |
| reason | Independent verification is pending for the six forms, the unitary case and all reductions for the free product. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two-coordinate entropy for every height and the determinant sign for arbitrary stacks with at most two common inputs. |
| argument | [Argument](#argument) | Reduction of the metric, integral forms, graph pencil, lattice transformation, private columns, all kernel cases and the variational bound. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Integral ranks throughout the star-regular closure. |
| dependency | [C475](Yin_C_A0475_v1.md#a-multiplier-balanced-at-the-embeddings) | Lattice difference argument. |
| dependency | [C675](Yin_C_A0675_v1.md#maps-between-subspaces) | Supports, polar identifications and addition of logarithms. |
| dependency | [Haagerup and Schultz](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and multiplicativity, including in the free product without a determinant sign hypothesis there. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Existence, restriction, complement symmetry and inequalities (1) and (5). |
| dependency | [C691](Yin_C_A0691_v1.md#decision-reviewed-free-sum-formula) | Real two-summand variational identity and the identity trial. |
| dependency | [C692](Yin_C_A0692_v1.md#decision-reviewed-entropy-bound) | Entropy test and transformation of metric and height. |
| dependency | [C2414](Yin_C_A2414_v1.md#decision-reviewed-weighted-differences) | Lower bound (2) from the determinants of three positive operators and their pairwise differences. |
| support | [C730](Yin_C_A0730_v1.md#decision-reviewed-scalar-minimum) | Comparison with the loss in (9) for two factors. |

### Decision reviewed-two-shared-inputs

| Field | Value |
| --- | --- |
| date | 2026-12-29T18:58 |
| status | proved |
| reason | I accept the entropy estimate and the sign theorem, including the unitary case and arbitrary private coordinates. The rank and determinant assumptions are on the factors. The sign conclusion concerns only the stated stacks. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two-coordinate entropy for every height and the determinant sign for arbitrary stacks with at most two common inputs. |
| argument | [Argument](#argument) | Reduction of the metric, integral forms, graph pencil, lattice transformation, private columns, all kernel cases and the variational bound. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Integral ranks throughout the star-regular closure. |
| dependency | [C475](Yin_C_A0475_v1.md#a-multiplier-balanced-at-the-embeddings) | Lattice difference argument. |
| dependency | [C675](Yin_C_A0675_v1.md#maps-between-subspaces) | Supports, polar identifications and addition of logarithms. |
| dependency | [Haagerup and Schultz](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and multiplicativity, including in the free product without a determinant sign hypothesis there. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Existence, restriction, complement symmetry and inequalities (1) and (5). |
| dependency | [C691](Yin_C_A0691_v1.md#decision-reviewed-free-sum-formula) | Real two-summand variational identity and the identity trial. |
| dependency | [C692](Yin_C_A0692_v1.md#decision-reviewed-entropy-bound) | Entropy test and transformation of metric and height. |
| dependency | [C2414](Yin_C_A2414_v1.md#decision-reviewed-weighted-differences) | Lower bound (2) from the determinants of three positive operators and their pairwise differences. |
| support | [C730](Yin_C_A0730_v1.md#decision-reviewed-scalar-minimum) | Comparison with the loss in (9) for two factors. |
| review | [R2386](../audits/reviews/Yin_R_A2386_v1.md#finding) | Independent check of both conclusions, including singular matrices, all factor choices and the assumptions on the eleven bound targets. |
