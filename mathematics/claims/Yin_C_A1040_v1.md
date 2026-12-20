---
author: Yin
---

# Rank comparison through a ring epimorphism and a dense extension

[Li, Theorems 8.1 and 8.2](../audits/literature/Li21/readme.md#yin-on-ring-epimorphisms) give injectivity of rank pullback for a ring epimorphism and characterize the image using extended map ranks.
The matrix difference formula for a regular target is due to [Jaikin-Zapirain, Proposition 5.11 and Corollary 6.2](../audits/literature/JZ19/Yin_U001.md#epic-rank-linearization).
We give a finite equation test for the image without regularity.
The same equations compare arbitrary changes of the other factor in a coproduct or tensor product while holding the base rank fixed.

## Statement

### A closed face given by finite equations

All rings and maps are unital.
Use normalized Sylvester matrix ranks with the topology of convergence on finite matrices, and pointwise order on their values.
Let \(f:R\to D\) be a ring epimorphism, meaning that two maps out of \(D\) agreeing after \(f\) are equal.
For finite projected homogeneous equations over \(R\) use the dimensions \(d_u\) of [C982](Yin_C_A0982_v1.md#dimensions-of-projected-equations).
Then a rank \(u\) on \(R\) comes from \(D\) if and only if
\[
                       d_u(V)=d_u(W)                             \tag{1}
\]
whenever \(V\subseteq W\) on all left \(R\)-modules and \(V=W\) on restricting to left \(D\)-modules.
Use every finite width and allow arbitrary finite witness columns.
Pullback identifies the space of ranks on \(D\) affinely and homeomorphically with this closed face of the space on \(R\).

### Arbitrary other factors

Let \(D\to E\) be any map and \(r\) a normalized rank on \(E\).
Assume the image of \(D\) is dense in the pseudometric \(r(a-b)\) on \(E\).
This includes the identity on \(D\), as well as passage to its completion for a faithful rank.
Use \(u=r|_R\) for the composite pullback.
For any map \(R\to T\), restriction induces an affine homeomorphism **preserving and reflecting pointwise order**
\[
 \left\{\text{ranks on }E*_R T\text{ restricting to }r\text{ on }E\right\}
    \ \longrightarrow\
 \left\{\text{ranks on }T\text{ restricting to }u\text{ on }R\right\}.       \tag{2}
\]
Suppose in addition that all rings and maps are over a common field \(k\), and take \(T=R\otimes_k B\) with the canonical map \(a\mapsto a\otimes 1\) for an arbitrary unital \(k\)-algebra \(B\).
Then the same conclusion holds with the ring on the left replaced by \(E\otimes_k B\).
All ranks here can be abstract Sylvester ranks.

More precisely, for each fixed matrix \(H\) using only the two images of \(D,T\) in the coproduct, there are a matrix \(W\) over \(T\) and a matrix \(C\) over \(R\) independent of the ranks such that for any corresponding pair \(\widehat\rho,\rho\),
\[
                         \widehat\rho(H)=\rho(W)-u(C).             \tag{3}
\]
An arbitrary \(H\) has such approximations to any prescribed error, uniformly over the corresponding pairs.
These assertions hold also in the tensor case, using the images of \(D\) and \(T\) there.
For a corresponding pair the additive rank groups are identical if \(D=E\) with the identity map, or if the rank group of \(\rho\) is discrete.
In general their closures in \(\mathbb R\) agree.

## Argument

### Graphs over the original ring

Fix \(a\in D\).
On all left \(D\)-modules the graph \(y=ax\) is given by finite projected equations with coefficients from \(R\).
Indeed the [tensor criterion for an epimorphism](../audits/literature/JZ19/Yin_U001.md#epic-rank-linearization) gives \(1\otimes a=a\otimes1\) in \(D\otimes_R D\).
Present the second copy of \(D\) as a left \(R\)-module by the free module on symbols \([b]\), \(b\in D\), with all relations among their values.
Right exactness of tensor product expresses
\[
                     1\otimes[a]-a\otimes[1]
\]
in the tensor product with the free module as a finite sum of tensors \(d_i\otimes l_i\), with \(d_i\in D\) and \(l_i\) relation rows over \(R\).
For the finitely many symbols involved impose the rows \(l_i\) on the variables \(v_b\), and set \(v_1=x,\ v_a=y\).
If \(a=1\) these two equalities use the same variable.
Multiplying the relation rows by \(d_i\) on the left and adding gives \(y=ax\).
Conversely \(v_b=bx\) supplies witnesses for every \(x\).
These two checks use no regularity of \(D\).

For a matrix \(Z\) over \(D\) this gives a system \(C v=0\) over \(R\) with input and output coordinates so that each input is allowed and the output is \(Z\) times that input.
More generally any finite projected system over \(D\) translates to one over \(R\) with the same solution subsets on all \(D\)-modules, by supplying these graphs and keeping all hidden coordinates existential.
Projection, conjunction, products of formulas on disjoint tuples and setting coordinates to zero can be performed before or after this translation, up to agreement on \(D\)-modules.

### Proof of the face test

Necessity of (1) follows from dimension under pullback in C982.
Suppose (1) holds.
The dimensions of two formulas over \(R\) agreeing on \(D\)-modules are equal, by comparing their intersection with each.
Likewise if one is included in another on \(D\)-modules, intersecting them and using monotonicity on all \(R\)-modules gives the corresponding inequality.
Consequently translation defines a dimension on formulas over \(D\) by using \(d_u\) on their translations.
It is well defined, monotone and additive for direct products.
Dimension adds under projection to coordinates and passage to the kernel of projection by the compatibility just proved and [C982](Yin_C_A0982_v1.md#dimension-calculus-on-all-modules).

Take the dimension of the image formula of each \(D\)-matrix as its rank.
The graph of a matrix map restricted to a formula projects onto that formula with zero kernel and also onto its image with kernel the restricted nullspace.
This gives the image and kernel identity.
The two product bounds follow by restricting the second map to an image and by inclusion in its whole image.
The image of a block diagonal sum is a product.
The image of an upper triangular block matrix projects onto the lower diagonal image with kernel containing the upper diagonal image.
The identity and zero have the required dimensions, so this gives a normalized Sylvester rank.
It pulls back to \(u\), since for matrices over \(R\) the original image formula is already a translation.

For every extending rank, the dimension of each translated formula must agree with the original \(d_u\) there.
In particular the image ranks are forced, in agreement with Li's injectivity theorem.
The pullback is continuous affine between compact Hausdorff spaces, and each required equality is the vanishing of a nonnegative continuous affine difference.
This proves the assertion about the closed face.

### A fixed rank subtracted after adjoining a second ring

For a rank \(\rho\) in the range space of (2), existence of a common rank on \(E*_R T\) follows from [C982](Yin_C_A0982_v1.md#the-extension).
Consider any such common rank.

A given finite expression for \(H\) in the images of \(D\) and \(T\) can be evaluated by assignments using sums and left multiplications from the two rings.
Adjoin a separate coordinate for each assignment.
The matrix of the assignment equations together with the output rows is, up to permutations, of the form \(Z_D+Z_T\) with entries from the two rings.
The assignment columns in the assignment equations have unit triangular coefficient matrix by the order of the assignments.
Eliminating these columns gives the output on the inputs, so
\[
                  \widehat\rho(Z_D+Z_T)=b+\widehat\rho(H)
\]
for the number \(b\) of assignments, as in [C982](Yin_C_A0982_v1.md#a-system-of-assignments).

Use the graph system \(C_0 v=0\) over \(R\) for \(Z_D\) from above.
Call its input \(x\) and output \(y\).
Append the rows \(y+Z_Tx\), forming \(W\) over \(T\) via the given map from \(R\).
On every left module over the coproduct, restriction to \(D\) gives the graph identities, so the image of those appended rows on the kernel of \(C_0\) is exactly the image of \(Z_D+Z_T\).
By [the projected image formula, C982 (2)](Yin_C_A0982_v1.md#dimensions-of-projected-equations),
\[
                  b+\widehat\rho(H)=\rho(W)-u(C_0).
\]
Use \(C=C_0\oplus I_b\) in (3).
This argument also gives the matrix difference for an epimorphism alone, with no regularity assumption.

For arbitrary \(H\) in the coproduct, approximate its finitely many \(E\)-operands by elements in the image of \(D\).
In any common rank the difference of the evaluations of a word is bounded in rank by the sum of the errors at its occurrences, by telescoping and the product bounds.
Sum over words and entries.
Subadditivity bounds the absolute difference of the two matrix ranks by the rank of the difference.
This proves the uniform approximation.
It gives uniqueness of the common rank and preservation of order in the inverse direction, since \(u(C)\) is the same in both comparisons.
Restriction itself preserves order and is continuous and affine.
Compactness gives (2).
Formula (3) and its uniform approximation give the statements on additive groups since \(u\) already comes from \(\rho\) and a discrete additive subgroup of \(\mathbb R\) is closed.

### Imposing commutation

In the tensor case use the quotient of the coproduct by the ideal of elements of rank zero in its common rank.
The rank descends since changing entries by rank-zero elements changes the matrix rank by zero.
Fix the image \(b'\) of any \(b\in B\) in this quotient \(Q\).
It commutes with the image of \(R\).
For the induced map \(g:D\to Q\), compare the homomorphism
\[
                       a\longmapsto
                       \begin{pmatrix}g(a)&0\\0&g(a)\end{pmatrix}
\]
with its conjugate by the upper unitriangular matrix with off-diagonal entry \(b'\).
They agree on \(R\), hence on \(D\) by epicity.
Thus \(b'\) commutes with the image of \(D\).
It commutes with the image of \(E\) as well, since the rank of a commutator with an approximation error is at most twice the error rank and the quotient rank is faithful.
The commuting maps of \(E\) and \(B\) agree on \(k\), since these scalars already come from \(R\).
They give a unital map \(E\otimes_k B\to Q\) whose pullback has the required restrictions.

Conversely every rank with these restrictions on the tensor product pulls back to a common rank on the coproduct.
The coproduct maps onto the tensor product by the two prescribed maps, so equality and comparison can both be tested on lifts of matrices there.
Lifting expressions in \(D,T\) by the same expressions gives (3) and completes the proof.

## Current assessment

[Selected decision](#decision-reviewed-base-change)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T21:50 |
| status | open |
| reason | Check the finite equation test and the order comparison for an arbitrary second algebra and arbitrary ranks. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Pullback onto a closed face, the two affine order isomorphisms, the finite matrix difference and uniform approximation, and the rank groups. |
| argument | [Argument](#argument) | Finite graphs from tensor relations, transport of dimensions, assignment equations with a fixed subtracted rank, and commutation in the faithful quotient. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#epic-rank-linearization) | Epimorphism criterion, Proposition 4.1. Comparison with Proposition 5.11 for regular targets. |
| dependency | [C982](Yin_C_A0982_v1.md#statement) | Dimensions on all modules, the projected image formula and existence of a common Sylvester rank on the ring coproduct. |
| support | [Li21](../audits/literature/Li21/readme.md#yin-on-ring-epimorphisms) | Prior injectivity and image theorem in terms of extended map ranks. |

### Decision reviewed-base-change

| Field | Value |
| --- | --- |
| date | 2026-12-20T21:54 |
| status | proved |
| reason | The tensor relations give a finite graph for each coefficient. The fixed subtracted rank in (3) and uniform approximation then preserve the order. The tensor specialization uses the canonical structure map from R to its tensor product, as in the proof. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Pullback onto a closed face, the two affine order isomorphisms, the finite matrix difference and uniform approximation, and the rank groups. |
| argument | [Argument](#argument) | Finite graphs from tensor relations, transport of dimensions, assignment equations with a fixed subtracted rank, and commutation in the faithful quotient. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#epic-rank-linearization) | Epimorphism criterion, Proposition 4.1. Comparison with Proposition 5.11 for regular targets. |
| dependency | [C982](Yin_C_A0982_v1.md#statement) | Dimensions on all modules, the projected image formula and existence of a common Sylvester rank on the ring coproduct. |
| support | [Li21](../audits/literature/Li21/readme.md#yin-on-ring-epimorphisms) | Prior injectivity and image theorem in terms of extended map ranks. |
| review | [R999](../audits/reviews/Yin_R_A0999_v1.md#finding) | The full proof with arbitrary maps for the coproduct, the canonical maps in the tensor case, and the rank group and source comparisons. |
