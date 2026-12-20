---
author: Yin
---

# All maximal complex ranks above the rational rank of an ICC group

There can be three separate sources of nonuniqueness in a coefficient problem.
Different embeddings can permute extreme ranks.
The canonical rank can be strictly below a maximal one.
Even a unique rank can acquire a different denominator on larger matrices of coefficients.
Here the first two issues are determined exactly by a field read from the original group.

## Statement

Let \(G\) be a discrete ICC group.
Use left convolution, canonical matrix rank \(r\) with the group trace summed on matrix diagonals, and its restrictions \(r_k\) to \(kG\) for subfields \(k\subseteq\mathbb C\).
Let \(F=F(G)=E_{\mathbb Q}(G)\cap\mathbb C\) as in [C1025](Yin_C_A1025_v1.md#statement), and \(F_a=F\cap\overline{\mathbb Q}\).
Take the compact space
\[
                        X=\operatorname{Emb}_{\mathbb Q}
                                      (F_a,\overline{\mathbb Q})
\]
with pointwise convergence using discrete values.
Each coordinate takes only finitely many possible values.

1. For every conjugation-stable \(k\), \(r_k\) is extreme among all normalized Sylvester ranks on \(kG\).
   The maximal ranks on \(\mathbb CG\) among those restricting to \(r_{\mathbb Q}\) form a closed face of all normalized Sylvester ranks.
   This face is affinely homeomorphic to the regular Borel probabilities on \(X\) with their weak topology.
   Its points corresponding to unit masses are extreme even in the full rank space.
   For an embedding \(x\) choose a Galois automorphism \(\gamma\) of \(\overline{\mathbb Q}\) extending it.
   The associated extreme point is the natural extension to \(\mathbb C\) of the rank \(r_{\overline{\mathbb Q}}\circ\gamma^{-1}\) acting on coefficients.
2. The unique maximal extension above the canonical rank \(r\) corresponds to the original inclusion \(F_a\hookrightarrow\overline{\mathbb Q}\).
   It equals \(r\) if and only if \(F\) is algebraic over \(\mathbb Q\).
   If \(F\) contains a transcendental \(\lambda\), then for every \(\epsilon>0\) the maximal extension exceeds \(r\) by more than \(1-\epsilon\) at some \(A_0+\lambda A_1\) on \(G\), with \(A_0,A_1\) integral group-ring matrices and \(A_1\) of rank one.
   There is a greatest extension of \(r_{\mathbb Q}\) if and only if \(F_a=\mathbb Q\).
   The canonical rank is itself greatest among these extensions if and only if \(F=\mathbb Q\).
3. For finite Galois \(P/\mathbb Q\), there are exactly
   \([F\cap P:\mathbb Q]\) extreme lifts of \(r_{\mathbb Q}\) to \(PG\).
   Write \(D_k\) for the least common denominator of all ranks of finite matrices over \(kG\), allowing infinity.
   When \(D_{\mathbb Q}<\infty\), for any number field \(L\subseteq\mathbb C\)
   \[
                         D_{\mathbb Q}\mid D_L
                          \mid D_{\mathbb Q}[FL:F].                \tag{1}
   \]
   For \(P\) as above the normalized restriction of scalars rank on \(PG\) from \(r_{\mathbb Q}\) has least denominator \([F\cap P:\mathbb Q]D_P\).
   This separates the conjugate multiplicity from the denominator of the canonical lift.
   No integrality of \(r\) is asserted.

## Argument

### Extreme restrictions over a subfield

Let \(A=kG\) for conjugation-stable \(k\).
Its actual star-regular closure \(R_k\) and its rank closure \(E_k\) are in the affiliated algebra \(U_G\).
By [C1024, (2)](Yin_C_A1024_v1.md#scalar-points-and-coefficients) the latter is simple regular, complete for its faithful rank, hence has a unique normalized rank by [C1020](Yin_C_A1020_v1.md#subspaces-over-the-coefficient-ring).
The same reasoning applies to \(k=\mathbb C\).

We detail the passage to a subfield in [the interval proof of C991](Yin_C_A0991_v1.md#passing-from-the-original-equations-to-the-regular-closure), whose stated algebra there is complex.
Suppose \(r_k=\alpha+\beta\) with both terms unnormalized Sylvester ranks.
Take dimensions of projected equations over \(A\) using [C982](Yin_C_A0982_v1.md#dimension-calculus-on-all-modules), multiplying free widths by the respective masses.
Their sum at each formula is the dimension of the actual subspace of affiliated columns by subtraction of kernel dimensions.
If one such subspace lies in another, intersect the two formulas.
The loss in dimension for the first is zero in the sum and nonnegative for each term, so zero for each.
Thus both dimensions respect all actual inclusions and equalities.

The subspaces are exactly the ranges of projections over \(R_k\).
Indeed the graph of every relative inverse is given by the two equations with the adjoint operand over the same field, by [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns).
Conversely finite kernel projections and projections of their coordinate images use relative inverses over \(R_k\).
Graphs of maps on such spaces are of the same kind.
Consequently dimension of image plus dimension of kernel equals domain dimension for each term, by projection of the graph onto the two coordinates.
Assigning to a matrix over \(R_k\) the respective dimension of its image gives two Sylvester ranks.
The product bounds follow by inclusions and projection, the sum axiom by direct products and the triangular bound by projecting the image to the lower output, with kernel containing the upper diagonal image.
On \(A\) these ranks are \(\alpha,\beta\).
Each rank difference between two matrices is bounded in absolute value by the original rank of their difference.
Both ranks therefore extend continuously to \(E_k\).
Every nonzero term normalizes to its unique rank.
Restricting to \(A\) proves extremality.

### The Galois orbit at every stage

For a finite Galois \(P\), the rank \(r_P\) is extreme by the preceding step, since \(P\) is stable under complex conjugation.
Its stabilizer in \(\Gamma=\operatorname{Gal}(P/\mathbb Q)\) is
\[
                           \operatorname{Gal}(P/P\cap F).         \tag{2}
\]
Indeed each \(\lambda\in F\cap P\) is cut out by a singleton sublevel of a rational pencil on \(G\) by [C1024](Yin_C_A1024_v1.md#a-single-exceptional-point).
An automorphism preserving \(r_P\) fixes it.
Conversely an automorphism of \(P\) fixing \(P\cap F\) extends to \(FP\) fixing \(F\).
To see this take a primitive element of \(P/(P\cap F)\).
Its minimal polynomial remains irreducible over \(F\), since a monic factor has its coefficients in \(P\) as all roots are there, and hence in \(P\cap F\).
Sending the element to its designated conjugate therefore defines the extension.
Extend further to \(\mathbb C\) by a transcendence basis and algebraic closure, and apply [C1025, (1)](Yin_C_A1025_v1.md#one-group-and-one-auxiliary-group).
This proves (2).

The finite orbit of [C1031](Yin_C_A1031_v1.md#lifting-an-extreme-point) thus identifies with the embeddings of \(P\cap F\) into \(\overline{\mathbb Q}\) by
\(\gamma r_P\mapsto \gamma|_{P\cap F}\).
The identification is onto since \(P\) is normal and embeddings extend to an algebraic closure.
It commutes with restriction between finite Galois stages.
Taking their inverse limit gives \(X\), since their intersections with \(F\) exhaust \(F_a\).
By [C1032](Yin_C_A1032_v1.md#statement) this proves the probability description and the formula for a point mass.
In particular the maximal extension above \(r\) has its actual algebraic ranks and corresponds to the original inclusion.

### An exceptional value and a denominator

By [C1028](Yin_C_A1028_v1.md#the-case-of-complex-scalars), \(r\) is maximal exactly when automorphisms fixing \(\overline{\mathbb Q}\) preserve all its ranks.
By C1025 and the fixed-field argument this is equivalent to \(F\subseteq\overline{\mathbb Q}\).
For \(\lambda\in F\) transcendental take \(V\in R_{\mathbb Q}(G)\) with \(r(V-\lambda)<\epsilon\).
Use the finite graph \(S\) of \(V\) on one input \(x\) with output \(y\).
Appending \(y-zx=0\) gives a pencil of rank \(r(S)+r(V-z)\) by the dimension of that output difference on the graph.
The coefficient of \(z\) has just one nonzero entry, also after clearing all rational denominators.
For the maximal lift above \(r\), equation (2) in C1028 gives at \(\lambda\) the supremum of the canonical values at algebraic points.
This is \(r(S)+1\), since for each finite list of distinct scalars the kernels of \(V-z\) are in direct sum by interpolation in \(V\).
Thus the difference is greater than \(1-\epsilon\).
The greatest extension exists exactly when \(X\) has one point by C1028 and part 1, which is equivalent to \(F_a=\mathbb Q\) by separability.
Combining the two tests proves the assertions on greatestness.

Take any number field \(L\) inside a finite Galois \(P/\mathbb Q\).
Use \(S=\operatorname{Gal}(P/P\cap F)\), \(H=\operatorname{Gal}(P/L)\).
The identification of \(S\) with \(\operatorname{Gal}(FP/F)\) just proved identifies \(S\cap H\) with the subgroup fixing \(FL\).
Consequently \([S:S\cap H]=[FL:F]\).
In the orbit calculation [C1031, (3)](Yin_C_A1031_v1.md#the-rank-group), use the orbit of the canonical point \(r_P\) under \(H\).
Its restriction is \(r_L\), even if \(L\) is not stable under complex conjugation.
This gives (1).
The last denominator assertion is (4) there with the size of the full orbit from (2).

## Current assessment

[Selected decision](#decision-reviewed-icc-lifts)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T21:15 |
| status | open |
| reason | Check the two uses of extremality, the actual finite field stabilizers, the one-entry discrepancy and the orbit through a nonnormal subfield. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All ICC statements, extreme restrictions, the probability space and point masses, both kinds of greatestness, the almost unit discrepancy and the denominators. |
| argument | [Argument](#argument) | Subfield version of the cone extension argument, Galois stabilizers and inverse limit, rank of a scalar difference on a graph and the subgroup index. |
| dependency | [C991](Yin_C_A0991_v1.md#passing-from-the-original-equations-to-the-regular-closure) | Cone interval argument for complex algebras, repeated over a subfield. |
| dependency | [C982](Yin_C_A0982_v1.md#dimension-calculus-on-all-modules) | Projected equation dimensions for the summands. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Regular operators and projections by finite systems. |
| dependency | [C1020](Yin_C_A1020_v1.md#subspaces-over-the-coefficient-ring) | Unique normalized rank of a simple complete regular ring. |
| dependency | [C1024](Yin_C_A1024_v1.md#scalar-points-and-coefficients) | Simple completion and the singleton test on the group. |
| dependency | [C1025](Yin_C_A1025_v1.md#one-group-and-one-auxiliary-group) | Automorphisms and scalar intersection. |
| dependency | [C1028](Yin_C_A1028_v1.md#the-case-of-complex-scalars) | Maximal lift and generic value. |
| dependency | [C1031](Yin_C_A1031_v1.md#statement) | Finite extreme orbits and exact lattice contributions. |
| dependency | [C1032](Yin_C_A1032_v1.md#statement) | Inverse limit of the extreme lifts and the regular Borel probabilities. |

### Decision reviewed-icc-lifts

| Field | Value |
| --- | --- |
| date | 2026-12-20T21:23 |
| status | proved |
| reason | The actual scalar test identifies every finite Galois stabilizer. Extreme lift probabilities are therefore indexed by the embeddings of the algebraic scalar intersection, and the index over a number field is the degree after forming the compositum. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All ICC statements, extreme restrictions, the probability space and point masses, both kinds of greatestness, the almost unit discrepancy and the denominators. |
| argument | [Argument](#argument) | Subfield version of the cone extension argument, Galois stabilizers and inverse limit, rank of a scalar difference on a graph and the subgroup index. |
| dependency | [C991](Yin_C_A0991_v1.md#passing-from-the-original-equations-to-the-regular-closure) | Cone interval argument for complex algebras, repeated over a subfield. |
| dependency | [C982](Yin_C_A0982_v1.md#dimension-calculus-on-all-modules) | Projected equation dimensions for the summands. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Regular operators and projections by finite systems. |
| dependency | [C1020](Yin_C_A1020_v1.md#subspaces-over-the-coefficient-ring) | Unique normalized rank of a simple complete regular ring. |
| dependency | [C1024](Yin_C_A1024_v1.md#scalar-points-and-coefficients) | Simple completion and the singleton test on the group. |
| dependency | [C1025](Yin_C_A1025_v1.md#one-group-and-one-auxiliary-group) | Automorphisms and scalar intersection. |
| dependency | [C1028](Yin_C_A1028_v1.md#the-case-of-complex-scalars) | Maximal lift and generic value. |
| dependency | [C1031](Yin_C_A1031_v1.md#statement) | Finite extreme orbits and exact lattice contributions. |
| dependency | [C1032](Yin_C_A1032_v1.md#statement) | Inverse limit of the extreme lifts and the regular Borel probabilities. |
| review | [R992](../audits/reviews/Yin_R_A0992_v1.md#finding) | All tracial subfield and ICC hypotheses, the action and order comparisons, the one-entry discrepancy and the nonnormal field calculation. |
