---
author: Yin
---

# An inner product of all finite indecomposable multiplicities from two linear systems

For one scalar variable the common atoms of two spectral measures contribute the products of their masses to the mass of the diagonal.
There is a version for any finite quiver of affiliated operators.
It counts finite-dimensional indecomposables, with the normalization determined by the rank of the whole representation.
The calculation only uses the arrows in two copies, one acting on the left and one on the right.
There are no adjoints in the two systems.

## Statement

### Two representations

Let \(Q\) be a finite quiver, allowing loops and parallel arrows.
Let \(X,Y\) be representations with matrices over \(U_M=L^0(M),U_N=L^0(N)\) for von Neumann algebras with faithful normal tracial states.
At a vertex \(i\) use \(n_i,m_i\) coordinates respectively, allowing zero.
An arrow \(a:i\to j\) acts by \(X_a,Y_a\) from the respective source columns to the target columns.
Write \(n=\sum_i n_i\), \(m=\sum_i m_i\).
Use the product trace on \(M\bar\otimes N^{\rm op}\) and sum over all matrix diagonals.
If \(h\in Z(M)\) and \(k\in Z(N)\), weight that trace by \(h\otimes k^{\rm op}\), with **no** conjugation in the notation \(k^{\rm op}\).
Write \(\nu_{h,k}\) for the weighted kernel dimension.

Make the following maps on columns over \(L^0(M\bar\otimes N^{\rm op})\).
An array of shape \(p\times q\) means \(pq\) coordinates.
In \(X T\) each entry of \(X\) acts by its first copy.
In \(T Y\) each entry of \(Y\) acts by its second, opposite copy on the left of the corresponding coordinate.
Thus right multiplication by \(Y\) uses the transposed opposite matrix and commutes with the first action.
For \(T=(T_i)_i\) with shapes \(n_i\times m_i\) and \(S=(S_a)_a\) with shapes \(n_i\times m_j\) on \(a:i\to j\), put
\[
 \begin{split}
   (\delta T)_a &= X_a T_i-T_j Y_a,\\
   (\partial S)_i
       &=\sum_{a:i\to j} S_aY_a-\sum_{a:j\to i} X_aS_a.
 \end{split}                                                       \tag{1}
\]
Write \(V\) for the full column space of \(T\).
Define
\[
 \begin{split}
 \kappa_{h,k}(X,Y)
   &= \dim_{h,k}\operatorname{im}
           \big(\ker\delta\longrightarrow V/\operatorname{im}\partial\big)\\
   &= \nu_{h,k}(\delta\oplus\partial)
           -\nu_{h,k}\begin{pmatrix}\delta&0\\-I&\partial\end{pmatrix}.
 \end{split}                                                       \tag{2}
\]
All images and quotients here use affiliated columns.
Dimensions are those of the corresponding summands with their indicated weights.
The identity in (2) follows by mapping the second kernel to \(T\).
Its image is \(\ker\delta\cap\operatorname{im}\partial\) and its kernel is \(\ker\partial\).

For each isomorphism class of nonzero finite-dimensional indecomposable complex representations \(C\) of \(Q\) put
\[
                  m_C^h(X)=\kappa_{h,1}(X,C),\qquad
                  d_C=\sum_i\dim_{\mathbb C} C_i .
\]
The second algebra here is just the scalars.
Use \(m_C(X)\) for unit weight.
Then
\[
 \boxed{\displaystyle
                  \kappa_{h,k}(X,Y)
                    =\sum_{[C]} m_C^h(X)m_C^k(Y).}                  \tag{3}
\]
The sum is absolutely convergent with at most countably many nonzero terms.
In particular \(Y=X,\ k=h^*\) gives the sum of squared moduli.
For finite-dimensional complex matrices with scalar trace on the coefficient algebra, \(m_C(X)\) is the number of summands isomorphic to \(C\).

### The normalization and the missing mass

For \(n>0\) let \(\rho_X\) be the normalized matrix rank on the complex path algebra of \(Q\) given by this block representation, using matrix trace divided by \(n\) on its coefficients.
Paths act by composition, with the last arrow on the left.
Then for the weights of [C990](Yin_C_A0990_v1.md#a-weight-exposed-by-finitely-many-matrices),
\[
                  w_C(\rho_X)=\frac{d_C}{n}m_C(X),
                  \qquad
                  \sum_{[C]}d_C m_C(X)\le n.                        \tag{4}
\]
In particular the unweighted diagonal in (3) vanishes exactly when the rank has no positive component given by a finite-dimensional module.
Any mass left over in (4) belongs to a nonnegative Sylvester rank, after dividing the masses by \(n\).
The diagonal need not measure this residual rank.
No classification of finite-dimensional indecomposables of the quiver is required to evaluate (2).

## Argument

### Multiplicities on affiliated columns

We use [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) for supports and dimensions on affiliated columns.
Isomorphisms preserve dimensions on every central cut by polar decomposition and hence also the weighted dimensions, by step approximation of bounded weights.
In particular invertible changes of coordinates at all vertices of either representation preserve (2).
Indeed for changes \(G_i,H_i\) taking the arrows to \(G_j X_aG_i^{-1},H_jY_aH_i^{-1}\), the changes for \(T_i,S_a,(\delta T)_a\) are
\[
      G_i T_i H_i^{-1},\qquad G_i S_a H_j^{-1},\qquad
                             G_j(\delta T)_a H_i^{-1}.
\]
The tensor actions of affiliated entries respect these identities by truncation and [continuity in measure](../audits/literature/FK86/Yin_U001.md#measure-topology-interface).

For the second argument \(C\), the first kernel in (2) is the module of path algebra maps from \(C\) to \(L=U_M^n\).
The idempotents of the vertices impose exactly the displayed vertex blocks.
The quotient \(V/\operatorname{im}\partial\) identifies with \(C^\vee\otimes_{\mathbb C Q}L\).
Balancing the vertex idempotents first leaves \(\bigoplus_i C_i^\vee\otimes_{\mathbb C} U_M^{n_i}\).
The balancing relations for an arrow are the image of its \(S_a\) in (1), and the relations for products follow successively.
The map in (2) takes \(u:C\to L\) to
\[
                          \sum_l e_l^\vee\otimes u(e_l)
\]
for a basis respecting the vertices and its dual basis.

An endomorphism of an indecomposable complex \(C\) has just one eigenvalue on the sum of its vertices since its generalized eigenspaces are subrepresentations.
Its nonunits are precisely the endomorphisms with eigenvalue zero.
The residue division algebra in [C990, (3)–(4)](Yin_C_A0990_v1.md#a-finite-pair-of-formulas) is \(\mathbb C\), since subtracting the sole eigenvalue times the identity gives a nonunit.
We can use ordinary trace for the functional there, as its value is \(d_C\) times the eigenvalue.
Thus the kernel of the displayed map is exactly the subformula \(H\) of C990.
The path algebra is finitely generated even with cycles.
On evaluating equations in its block representation, projected system dimensions in C990 are the affiliated dimensions divided by \(n\), by kernel subtraction in [C837](Yin_C_A0837_v1.md#projecting-a-solution-space).
This proves (4), the finite-dimensional assertion and the conclusion about the residual rank.
A component given by any nonzero finite-dimensional module would supply at least one of the indecomposable components by decomposing that module.

It follows that only countably many \(m_C(X)\) are positive.
The bound \(|m_C^h(X)|\le\|h\|_\infty m_C(X)\) follows from the dimension of an image in (2).
This gives absolute convergence in (3), with the zero-dimensional input cases immediate.
It remains to show that the sum exhausts the left side.

### Bounded representations

We first prove (3) for bounded arrows.
We use the trace pairing in [C450, (2)–(5)](Yin_C_A0450_v1.md#finite-dimensional-summands-and-the-trace-pairing), proved there for one pair of arrows in the regular group representation.
We specify how the two different inputs, opposite algebra and general graph enter that proof.

It suffices to argue with separable trace Hilbert spaces.
Indeed pass to the von Neumann algebras generated by the finite lists of entries and the weights with their adjoints.
They have separable trace Hilbert spaces by the density of polynomials there.
Normal trace-preserving inclusions keep the kernel projections of the bounded matrices in (1)–(2) and the analogous matrices for each \(C\), by spectral calculus.
The same is true on the product by taking the two separate inclusions.

Use the Hilbert spaces \(L^2(M)\) and \(L^2(N)\) at each coordinate of the two diagrams.
Write \(\mathcal H(Y,X)\) for the closed space of Hilbert–Schmidt intertwiners.
It is the Hilbert space kernel of \(\delta\), under the identification of a rank-one map \(v w^*\) with \(v\otimes\bar w\).
Here \(b^{\rm op}\) on \(\overline{L^2(N)}\) acts as \(\overline{b^*}\).
The trace is \(\tau_N(b)\) since this action is the conjugate of the adjoint, and it identifies with the trace representation of \(N^{\rm op}\) by the conjugate of the trace vector.
Postcomposition and precomposition give exactly (1).

Pair \(\mathcal H(Y,X)\) with \(\mathcal H(X,Y)\) by the ordinary Hilbert space trace of the product, summed over vertices.
Write \(P\) for the projection onto the first space and \(Q_0\) for the projection onto the adjoints of elements of the second.
The orthogonal complement of this adjoint space is the closure of the Hilbert space image of \(\partial\).
Indeed the adjoint of the reversed intertwiner equation, followed by taking Hilbert adjoints of all components, gives \(S_aY_a\) at the source and \(-X_aS_a\) at the target.
Thus the projection \(\Pi\) onto the orthogonal complement of the left radical within the first space is the initial support of \(Q_0P\).
Its weighted dimension is precisely (2), since \(\ker Q_0\) is the range projection of \(\partial\), representing the exact image on affiliated columns.
The same construction also works for a finite input \(C\).

For a finite indecomposable \(C\) put \(U_C(X)=\mathcal H(C,X)\) and \(V_C(Y)=\mathcal H(Y,C)\).
Use a superscript \(0\) for the orthogonal complement of the radical against the corresponding reversed space.
The \(h\)-dimension of \(U_C^0(X)\) is \(m_C^h(X)\).
The \(k^{\rm op}\)-dimension of \(V_C^0(Y)\) is \(m_C^k(Y)\).
For the latter assertion the projection from \(U_C(Y)\) to the adjoints of elements of \(V_C(Y)\) identifies their two supports by polar decomposition.
Taking adjoints on Hilbert–Schmidt maps conjugates vectors and swaps the factors.
It takes a projection over \(N\) to its conjugate, with matrix indices identified by the swap.
The trace with weight \(\overline{k^*}\) there is the conjugate of the original trace with \(k^*\), hence the original trace with \(k\).
This explains the choice of opposite weight in (3).

For \(u\in U_C(X)\), \(v\in V_C(Y)\), use the product \(uv\in\mathcal H(Y,X)\).
This is bounded as a linear map on the Hilbert tensor product, by contraction over the finite spaces of \(C\).
Pair it with \(u'v'\) in the reverse direction through \(C'\).
For \(C'\) nonisomorphic to \(C\), the composition around \(C\) cannot be invertible since it factors through \(C'\) and would split off \(C\).
Its trace therefore vanishes.
For \(C'=C\) the trace of the product is
\[
                               d_C\,\chi_C(vu')\,\chi_C(v'u),
\]
where \(\chi_C\) is the map to the residue field, the trace divided by \(d_C\).
This follows by cyclicity and multiplicativity in the residue field.

Products through finite indecomposables detect the radical against the whole reversed space.
In fact if \(T\) pairs nontrivially against \(S\), the trace class endomorphism \(ST\) of the source diagram has a nonzero eigenvalue by [the Lidskii argument of C450](Yin_C_A0450_v1.md#finite-dimensional-summands-and-the-trace-pairing).
Its Riesz projection \(E\) at that eigenvalue has finite rank and respects all arrows, since the resolvents intertwine on a common contour at all vertices.
Now \(ES\) still pairs nontrivially with \(T\) by the nonzero trace of \(EST\).
The image of \(ES\) is a finite-dimensional diagram and splits into a finite sum of indecomposables by induction on its total dimension.
This is the same use of the [trace theorem](../literature/pdf/LW18--author.pdf#page=2) and [compact spectral projections](../literature/pdf/Kat95.pdf#page=201) as in C450.

Consequently any product with a radical input projects to zero under \(\Pi\).
For a finite list of distinct classes the projected product map
\[
               \bigoplus_C U_C^0(X)\ \widehat\otimes\ V_C^0(Y)
                          \ \longrightarrow\ \operatorname{ran}\Pi
\]
is injective.
The reverse products test the individual summands, and the functionals from the two nondegenerate pairings have dense spans in the respective Hilbert duals.
Their products separate the completed tensors as well.
After identifying the coordinate arrays this map consists of scalar contractions on the finite indices followed by \(\Pi\), restricted by the indicated projections.
Thus its polar isometry is over the product algebra, and the weighted dimension of its closed image is the finite sum in (3).

Let \(Z\) be the closed span of all these images and \(Z'\) the span with closure obtained in the reverse direction using the corresponding projection.
Both have the same unweighted dimension, by the finite sums and normality.
The orthogonal projection from \(\operatorname{ran}\Pi\) to the space of adjoints of \(Z'\) is injective by radical detection, since subtracting a radical from a reversed product does not change the pairing.
The projection onto that adjoint space belongs to the matrix algebra over \(M\bar\otimes N^{\rm op}\), by the conjugation and swap above.
Its unweighted dimension is that of \(Z'\).
It follows by polar decomposition that \(\dim\operatorname{ran}\Pi\le\dim Z\), so \(Z=\operatorname{ran}\Pi\) by faithfulness.
Taking weighted traces on the increasing spans proves (3).

### Removing boundedness without changing the linear systems

For any representation \(X\) form a new one \(\widetilde X\) on a quiver in which each vertex \(i\) is replaced by \(i^-,i^+\), with a new identity arrow from \(i^-\) to \(i^+\).
All old arrows go from the minus copy of their source to the plus copy of their target.
Do the same for \(Y\).
For these representations (1) imposes \(T_i^-=T_i^+\) in the kernel.
In the quotient in (2) the sum of the two coordinates identifies the new quotient with the old one.
Indeed the image from the new arrow consists of all pairs \((S,-S)\), and the other relations project to exactly the old ones.
The resulting map from the kernel is twice the old map.
Hence \(\kappa\) is unchanged, also for the pair \(X,C\).

Change coordinates only at the plus vertices of \(\widetilde X\) by the invertible affiliated matrices
\[
                G_j=\left(I+\sum_{a:i\to j}X_a X_a^*\right)^{-1/2}.
\]
All arrows are now bounded, since \(G_j X_a X_a^*G_j\le I\), and the new arrows \(G_j\) are injective with dense range.
Use the same change for \(\widetilde Y\).
If a finite indecomposable of this new quiver has positive unweighted multiplicity in either changed representation, it is a bounded direct summand as a diagram of Hilbert spaces.
Indeed the pairing with its reversed Hom space is nonzero, giving two maps whose composition on that indecomposable has nonzero trace and hence is invertible.
Composing with the inverse gives the splitting.
Each new arrow of this summand is injective by restriction and has dense range by projecting the full dense range onto the summand along the splitting.
It is therefore an isomorphism in finite dimension.
Identifying the two copies by these arrows gives exactly \(\widetilde C\) up to isomorphism for one old indecomposable \(C\), since intertwining the identity arrows forces the maps at the two copies to agree.
Conversely each \(\widetilde C\) is indecomposable by the same observation.
Its weighted multiplicities are the old ones by (2) and coordinate invariance.
Applying the bounded result on the new quiver proves (3) in general.

### The diagonal of two scalar spectral measures

For one vertex with one loop take \(X,Y\) to be the coordinate functions on the complex plane with arbitrary probability laws \(\mu,\nu\), acting in the corresponding abelian algebras.
Here \(\delta\) is multiplication by \(z-w\), and \(\partial\) is its negative.
The image in (2) on the diagonal has dimension \((\mu\otimes\nu)\{z=w\}\) at unit weights.
For the one-dimensional label \(\lambda\), (2) gives \(m_\lambda(X)=\mu\{\lambda\}\).
All other labels have zero multiplicity, since at a scalar point they cannot be summands by the finite-dimensional case, and the kernels of the finite systems are computed pointwise by measurable matrix operations.
Thus (3) gives exactly \(\sum_\lambda\mu\{\lambda\}\nu\{\lambda\}\).

## Current assessment

[Selected decision](#decision-reviewed-quiver-pairing)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T17:41 |
| status | open |
| reason | Check the mixed trace pairing on a finite quiver of arbitrary affiliated entries, and whether it measures the same weights as the algebraic cone. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two linear systems (1)–(2), their weighted inner product (3), and its relation (4) to finite indecomposable components of the rank. |
| argument | [Argument](#argument) | Balancing, bounded mixed Hilbert–Schmidt comparison, the two radicals, removal of boundedness by doubled vertices, and the diagonal measure example. |
| dependency | [C990](Yin_C_A0990_v1.md#decision-reviewed-finite-weights) | The formula for one indecomposable via a finite pair, residual positivity and the sum of all finite weights. |
| dependency | [C450](Yin_C_A0450_v1.md#decision-reviewed-trace-pairing) | The trace pairing, detection by finite products including Lidskii and compact Riesz projection inputs, and the completed tensor argument. The mixed quiver case and its two linear systems are checked here. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Support dimensions, images and projected equation systems on affiliated columns. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Truncation and continuity of the affiliated operations. |

### Decision reviewed-quiver-pairing

| Field | Value |
| --- | --- |
| date | 2026-12-20T17:46 |
| status | proved |
| reason | The two systems compute the full pairing after taking the closure of the Hilbert space image. The quotient on affiliated columns is exact. Doubling by identity arrows preserves the pairing for all finite quivers. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two linear systems (1)–(2), their weighted inner product (3), and its relation (4) to finite indecomposable components of the rank. |
| argument | [Argument](#argument) | Balancing, bounded mixed Hilbert–Schmidt comparison, the two radicals, removal of boundedness by doubled vertices, and the diagonal measure example. |
| dependency | [C990](Yin_C_A0990_v1.md#decision-reviewed-finite-weights) | The formula for one indecomposable via a finite pair, residual positivity and the sum of all finite weights. |
| dependency | [C450](Yin_C_A0450_v1.md#decision-reviewed-trace-pairing) | The trace pairing, detection by finite products including Lidskii and compact Riesz projection inputs, and the completed tensor argument. The mixed quiver case and its two linear systems are checked here. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Support dimensions, images and projected equation systems on affiliated columns. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Truncation and continuity of the affiliated operations. |
| review | [R955](../audits/reviews/Yin_R_A0955_v1.md#finding) | Whole argument and statement, including the opposite weight convention, trace-class detection, lack of any closed-range requirement, the two radicals and the cone normalization. |
