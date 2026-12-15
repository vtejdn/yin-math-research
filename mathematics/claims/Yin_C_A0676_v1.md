---
author: Yin
---

# A submodular height criterion for the integral determinant bound

On 15 December 2026 UTC I developed this criterion for [A0007](../tasks/Yin_T_A0007_v4.md#contract) and [A0008](../tasks/Yin_T_A0008_v2.md#contract) in response to a delegated researcher's test with covolumes in finite models.
I use [C675](Yin_C_A0675_v1.md#statement) for a collection of integral maps whose inputs agree collectively with their kernels and images.
This gives a height directly over the specified group.
No approximation by finite models or assumption on the group orders is required.
The name refers to the logarithmic covolume of the integral points in a rational subspace, where orthogonal projection and addition of rows give the corresponding inequalities.

## Statement

Let \(G\) be any discrete group with the left regular representation, canonical trace and its sum \(\operatorname{tr}\) on matrix diagonals.
Use \(R\) for the actual \(*\)-regular closure of \(\mathbb QG\) in the affiliated algebra.
Use the subspaces of [C675](Yin_C_A0675_v1.md#statement) in all finite numbers of coordinates, including zero.
Thus a subspace \(W\) has orthogonal projection \(P_W\) over \(R\), dimension \(d(W)=\operatorname{tr}P_W\) and complement in its indicated ambient space.
Write \(H^m=\ell^2(G)^m\), and use closed images and closed sums.
Write \(\mathcal P\) for the logarithmic Fuglede–Kadison determinant omitting zero, allowing \(-\infty\) for a bounded operator.
A matrix is called integral here when its entries are in \(\mathbb ZG\).

The following are equivalent.

1. \(D(G)\) holds, meaning \(\mathcal P(T)\ge0\) for all square integral \(T\).
2. There is a nonnegative real function \(h(W)\), called a height here, with these properties.
   It is additive on coordinate direct sums, invariant under coordinate permutations and zero on zero and full subspaces.
   It satisfies \(h(W)=h(W^\perp)\).
   For every rectangular integral \(T\) on the ambient coordinates of \(W\),
   \[
        h(\ker(T|_W))+h(TW)-h(W)\le\mathcal P(T P_W).                \tag{1}
   \]
3. For an unbounded set of real \(M>1\) there is a function \(L_M(W)\) for each such \(M\), additive on coordinate direct sums, invariant under coordinate permutations, increasing under inclusion and submodular.
   It has \(L_M(0)=0,\ L_M(H^n)=n\log M\).
   For every \(W\subseteq H^n\) in the stated collection and each integral \(B:H^l\to H^n\),
   \[
   L_M(W+\operatorname{im}B)-L_M(W)
        \le \frac12\operatorname{tr}\log\big(I_l+M^2 B^*(1-P_W)B\big).
                                                                        \tag{2}
   \]

Every height in 2 is submodular, in the sense that
\[
             h(W+V)+h(W\cap V)\le h(W)+h(V)                        \tag{3}
\]
in a common ambient space.
It gives a choice in 3 for all \(M>1\) by the formula
\[
              L_M(W)=\inf_{V\supseteq W}\big(h(V)+d(V)\log M\big).     \tag{4}
\]
There is no assertion that the infimum is attained.
Also for each \(B\) as in (2) we have
\[
  h(W+\operatorname{im}B)-h(W)
      + h(\ker((1-P_W)B))\le\mathcal P((1-P_W)B).                    \tag{5}
\]
Hence if \(D(G)\) holds, for any finite list of rectangular integral matrices \(A_i\) with the same number of columns and \(Z_{i-1}\) the joint kernel of all previous ones, one has
\[
                          \sum_i\mathcal P(A_iP_{Z_{i-1}})\ge0 .    \tag{6}
\]

The heights of 2 form a compact convex set for pointwise convergence when \(D(G)\) holds.
The restriction of such a height to a subgroup is a height.
In 2, and for the particular choice (4) in 3, the function is invariant under every integral permutation of coordinates followed by multiplication of each coordinate by an arbitrary group element and a sign.
In particular inner automorphisms preserve every height in 2.
Invariance under every outer automorphism is not asserted.

## Argument

### Subspaces and the dimension formula

For a finite matrix over \(R\), the orthogonal projections of its kernel and closed image are over \(R\) by [regularity and relative inverses](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions).
This covers sums by concatenation and intersections by taking complements.
The trace dimension of a domain is the sum of those of kernel and image by polar decomposition.
Addition on \(W\oplus V\) thus gives the ordinary dimension formula for \(W+V,W\cap V\).
All singular logarithms of matrices over \(R\) in the following construction under \(D(G)\) are finite by [C516](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension).

### Finite systems of linear inequalities

Assume \(D(G)\).
First require only additivity on direct sums, permutation invariance, zero on zero subspaces and (1), allowing signed values for now.
Every finite subsystem has a real solution.
Indeed otherwise one can combine the inequalities, using each equality in either direction, with nonnegative integer coefficients so that all variables cancel and the sum of the right sides is negative.
For a direct proof, eliminate one real variable at a time by keeping constraints with zero coefficient there and comparing every lower bound with every upper bound.
These conditions are necessary and sufficient for that step since there are finitely many bounds, with an absent side imposing no restriction.
Every resulting inequality is obtained by addition with nonnegative rational factors, since the variable coefficients are integers initially.
At the end a negative right side with zero left side gives the asserted combination after clearing denominators.

We spell out the meaning of cancellation.
Take the commutative monoid of subspaces up to coordinate permutation and padding by zero subspaces, with coordinate direct sum as addition.
The integral combination of (1) gives a list of maps \(T_i\) and subspaces \(W_i\), with repetitions.
The two direct sums in [C675 (2)](Yin_C_A0675_v1.md#combining-several-subspaces) have equal classes in the group completion of this monoid, since the other equalities used in cancellation already hold there.
Equality of two classes of monoid elements in the group completion means equality after adding the same monoid element to both.
Indeed the group completion uses pairs \((a,b)\) under the relation \(a+d+u=c+b+u\) for some \(u\) when comparing to \((c,d)\).
Thus the direct sums agree after adding a common subspace, padding by zeros and permuting individual coordinates.
C675 (2) rules out a negative right side.

Without affecting (1), additivity, the zero values on zero spaces or permutation invariance, we may now normalize the value on \(H^1\) to zero.
Subtract the value there times the dimension at every subspace.
The coefficients of this change cancel by the dimension formula.
To normalize each full space in a finite list, include the finitely many direct sum identities expressing it as a sum of copies of \(H^1\) before solving.
This proves finite solvability including normalization on full spaces.

### Complementing the height inequalities

We next give a finite argument to arrange symmetry and nonnegativity.
For each instance of (1) there are finitely many inequalities (1) and additive identities which imply the desired instance for
\[
                               h^\circ(W)=h(W^\perp)
\]
using a signed normalized assignment \(h\) as above.
Write \(K=\ker(T|_W)\), \(V=TW\), and let \(T:H^n\to H^m\).
Use the integral map
\[
             \Psi:W^\perp\oplus H^m\to H^n,\qquad
                                (x,y)\mapsto x+T^*y .
\]
Its image is \(K^\perp\).
Its kernel \(L\) is the graph of \(-T^*\) on \(V^\perp\), with the original variable \(y\) second.
Let \(g\) be the logarithm of the isomorphism \(V^\perp\to L\), \(y\mapsto(-T^*y,y)\).
Then
\[
                    \mathcal P(\Psi)=\mathcal P(TP_W)+g .           \tag{7}
\]
Here and below the notation for a map on a subspace means extending by zero on the complement.

To verify (7), split the target as \(W^\perp\oplus(W\cap K^\perp)\) and restrict the domain to the orthogonal complement of \(L\).
The first input block is the complement of \(L\) inside \(W^\perp\oplus V^\perp\).
Its map onto \(W^\perp\) is the row \((I,T^*|_{V^\perp})\) on its initial support, with logarithm \(g\).
In fact the nonzero singular values of \(T^*|_{V^\perp}\) and its adjoint have the same trace distribution, and zeros give logarithm zero after adjoining the identity to the Gram matrices.
The remaining input block \(V\) maps to \(W\cap K^\perp\) by \(P_W T^*|_V\), the adjoint of the restriction of \(T\) on its initial support in \(W\).
The first input block has no component in this second output block.
Apply [triangular additivity on the supports](Yin_C_A0675_v1.md#maps-between-subspaces) to obtain (7).

Use (1) for \(\Psi\) and then for the second-coordinate projection \(L\to V^\perp\), whose logarithm is \(-g\).
These give
\[
      h(L)+h(K^\perp)-h(W^\perp)\le\mathcal P(TP_W)+g,\qquad
      h(V^\perp)-h(L)\le -g .
\]
Their sum is (1) for \(h^\circ\).
Complements also preserve the other required equalities by direct sums and the normalizations.
Thus by asking for just the indicated finite enlargements first and averaging \(h,h^\circ\) we can solve every finite subsystem with complement symmetry included.
Here values on the finitely many additional complements are included as variables, and double complementation returns the original variable.

### Submodularity and existence

Apply (1) to the addition map \(W\oplus V\to W+V\).
Its kernel is the copy \(\{(x,-x):x\in I\}\) of \(I=W\cap V\).
The height of this copy is \(h(I)+\tfrac12 d(I)\log 2\), by (1) for the displayed embedding and for its inverse given by the first-coordinate projection.
The logarithm of addition is at most \(\tfrac12 d(I)\log2\).
Indeed the two copies of \(I\) contribute just this term, and the two complements of \(I\) have zero intersection.
On the latter part addition has initial dimension \(d(W)+d(V)-2d(I)\) and the trace of its Gram matrix equals that same number.
The inequality \(\log t\le t-1\) bounds its logarithm by zero.
Together these inequalities prove (3).
Taking \(V=W^\perp\) gives \(h(W)\ge0\) by symmetry.
This argument uses only finitely many constraints per demanded inequality.

For each \(W\) there is a uniform finite upper bound on its height also forced by finitely many of the constraints.
Use [C516 (3)](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) for the projection onto \(W\), giving an integral system \(D\) and a selector \(J\) with \(J\ker D=W\).
Applying (1) on the full domain to \(D\) and on \(\ker D\) to \(J\), using nonnegativity on the image of \(D\) and the kernel of the second restriction, gives
\[
                        h(W)\le \mathcal P(D)+\mathcal P(JP_{\ker D}).
\]
Choose one such bound for each \(W\).
We have proved the finite intersection property for the prescribed equalities and inequalities in the product of those bounded closed intervals with lower endpoint zero.
Indeed the bounds at the coordinates of any given finite subsystem require only the finite enlargements just proved, and unused coordinates can then be set to zero.
Use [product compactness as in C650](Yin_C_A0650_v1.md#choice-and-compactness) to obtain the height in 2.
The set of all such heights is closed in the same compact product and convex by the affine constraints.
This proves \(1\Rightarrow2\).
Conversely (1) on the full domain of a square integral matrix gives \(D(G)\) by nonnegativity, so \(2\Rightarrow1\).

### Adding integral observations

Apply (1) to
\[
          W\oplus H^l\longrightarrow H^n,\qquad
                                (x,y)\mapsto x+B y .
\]
This is the calculation of (7) with \(T=B^*\) and the domain subspace for \(T\) taken to be \(W^\perp\).
The image is \(W+\operatorname{im}B\), and the kernel is the graph of \(-B\) on \(\ker((1-P_W)B)\), with \(y\) as second variable.
The logarithm of the map is \(\mathcal P((1-P_W)B)\) plus that of the graph embedding.
The projection of the graph back to the second variable has logarithm the negative of that last term.
Adding the two instances of (1) gives (5).
For (6) take \(W=Z_{i-1}^\perp\) and \(B=A_i^*\), use equality of the logarithms for a matrix and its adjoint, and drop the nonnegative kernel term in (5).
Sum the resulting inequalities and use \(h(0)=0\) and nonnegativity at the final sum.
This also gives the stronger lower bound in (6) by the final height plus the sum of the kernel terms from (5).

### The increasing functions

Take \(M>1\).
The function in (4) is finite, increasing and normalized as stated, since \(h\) is nonnegative and vanishes on zero and full subspaces.
It is invariant under the stated permutations.
Adding \(d(\cdot)\log M\) preserves submodularity of \(h\) by the dimension formula.
Taking approximate minimizers above two spaces, their sum and intersection are admissible above the sum and intersection of the original spaces.
Apply (3) and let the two errors tend to zero to obtain submodularity for (4).

Using separate superspaces gives the upper bound for additivity on coordinate direct sums.
For the reverse bound take any \(V\supseteq W_1\oplus W_2\) and project to the first coordinate block.
Its image contains \(W_1\) and its kernel contains \(0\oplus W_2\).
The logarithm on \(V\) is at most zero by contractivity.
Thus (1) bounds \(h(V)\) from below by the sum of the heights of the image and the kernel.
Removing a zero block does not change the latter by additivity.
The dimensions add by polar decomposition.
The infimum proves the required lower bound.

For \(V\supseteq W\), the dimension gain on adding the image of \(B\) is the rank of \(D=(1-P_V)B\).
Use \(V+\operatorname{im}B\) as a candidate in (4) for \(W+\operatorname{im}B\), and apply (5) at \(V\).
The increase from the candidate \(V\) is at most
\[
         \mathcal P(D)+\operatorname{rk}(D)\log M
                \le \tfrac12\operatorname{tr}\log(I+M^2D^*D)
                \le \tfrac12\operatorname{tr}\log
                                (I+M^2 B^*(1-P_W)B).
\]
The first inequality is scalar on the positive singular values.
The second follows from \(P_V\ge P_W\) and monotonicity of the trace logarithm on positive invertible matrices.
For example integrate the order-reversing resolvents in the scalar formula for the logarithm by spectral calculus.
Taking the infimum over \(V\) proves (2) and \(2\Rightarrow3\).

Conversely, for a square integral matrix \(B\) of size \(n\), use (2) first at \(W=0\) with \(B\) and then at \(W=\operatorname{im}B\) with \(I_n\).
With \(s=\operatorname{rk}B\) the resulting bound is
\[
     n\log M\le
         \tfrac12\operatorname{tr}\log(I+M^2 B^*B)
                  +\tfrac{n-s}{2}\log(1+M^2).
\]
After subtracting \(n\log M\), the right side is the integral of
\(\tfrac12\log(M^{-2}+t^2)\) over the positive singular values, plus
\((n-s)\log(1+M^{-2})/2\).
It decreases to \(\mathcal P(B)\) along an increasing sequence with \(M\to\infty\), by monotone convergence after subtracting from a constant bound.
Thus \(3\Rightarrow1\).

### Invariance and restrictions

An integral permutation matrix with group elements and signs in its nonzero positions is unitary with integral inverse.
Apply (1) in both directions to see invariance of \(h\).
This also gives invariance of (4), since the unitary permutes the allowed superspaces.
Conjugating all entries of a projection by a group element gives the subspace obtained by that same unitary on every coordinate.

For a subgroup \(H\le G\), the regular representation of \(G\) restricts to copies over the right cosets of \(H\).
Its affiliated inclusion preserves all matrix supports and relative inverses and so maps the corresponding regular closure over \(\mathbb QH\) into \(R\).
The identity coset gives preservation of the group trace and all singular distributions for subgroup matrices.
These are the [subgroup conventions in C417](Yin_C_A0417_v1.md#operations-and-limits).
Restricting a height therefore gives (1) with the other axioms on the smaller group.
No simultaneous invariance of (1) under a prescribed nonamenable group of automorphisms has been used or obtained.

## Current assessment

[Selected decision](#decision-reviewed-heights)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T19:44 |
| status | open |
| reason | A balanced relation among finite systems would give the height inequalities. The construction of one compatible function on the full collection, the conditional estimates and both converses await independent assessment. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence of the three conditions for any discrete group, all subspaces over the stated regular closure, (3)–(6), compactness, invariance and restriction. |
| argument | [Argument](#argument) | Balanced finite systems, complement symmetry, finite bounds, submodularity, conditional comparisons, infimum, converse and restriction. |
| dependency | [C675 (2)](Yin_C_A0675_v1.md#combining-several-subspaces) | Nonnegative total logarithm for a finite collection with equal classes after stabilization. |
| dependency | [C675, subspaces](Yin_C_A0675_v1.md#maps-between-subspaces) | Multiplicativity and triangular decomposition with the original trace on supports. |
| dependency | [C516](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) | Both logarithmic tails on the regular closure and the finite integral system in (3) of its proof. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Regular rank, relative inverses and support projections over the actual ring. |
| dependency | [C650](Yin_C_A0650_v1.md#choice-and-compactness) | Product compactness for arbitrary sets of coordinates. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | The actual subgroup inclusion and spectral and support conventions. |

### Decision reviewed-heights

| Field | Value |
| --- | --- |
| date | 2026-12-15T19:56 |
| status | proved |
| reason | The independent review validates the height and conditional formulations, including integral elimination with real costs, normalization on full spaces, complement symmetry and subgroup restriction. The inequalities retain the analytic cost and do not by themselves resolve the product or stable finiteness tests. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence of the three conditions for any discrete group, all subspaces over the stated regular closure, (3)–(6), compactness, invariance and restriction. |
| argument | [Argument](#argument) | Balanced finite systems, complement symmetry, finite bounds, submodularity, conditional comparisons, infimum, converse and restriction. |
| dependency | [C675 (2)](Yin_C_A0675_v1.md#combining-several-subspaces) | Nonnegative total logarithm for a finite collection with equal classes after stabilization. |
| dependency | [C675, subspaces](Yin_C_A0675_v1.md#maps-between-subspaces) | Multiplicativity and triangular decomposition with the original trace on supports. |
| dependency | [C516](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) | Both logarithmic tails on the regular closure and the finite integral system in (3) of its proof. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Regular rank, relative inverses and support projections over the actual ring. |
| dependency | [C650](Yin_C_A0650_v1.md#choice-and-compactness) | Product compactness for arbitrary sets of coordinates. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | The actual subgroup inclusion and spectral and support conventions. |
| review | [R627](../audits/reviews/Yin_R_A0627_v1.md#finding) | Whole statement and argument. The source checks include the finite-dimensional comparison and the elimination step. |
| support | [Paffenholz](../literature/pdf/Paf10.pdf#page=9) | Fourier–Motzkin elimination in Theorem 1.6 and Remark 1.7. Integral coefficients on the variables suffice for the local integral cancellation. |
| support | [Poëls and Roy](../literature/pdf/PR21--arxiv-v2.pdf#page=5) | Section 2, (2.1)–(2.3) on finite-dimensional lattice heights, as motivation only. |
