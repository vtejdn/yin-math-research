---
author: Yin
---

# All maximal Sylvester rank extensions over a field

For arbitrary unital algebras over a field there is a distinction between the choice on the separable algebraic part and the behavior past it.
We compare **all** extensions with the normalized finite-dimensional construction of [Jiang and Li](../audits/literature/JL21/Yin_U002.md#jl21-u002).
In particular, over any algebraically closed ground field that construction gives the greatest extension to every larger field.
This is a pointwise order on matrix ranks, with no regularity assumption.

## Statement

### Maximal extensions

Let \(k\subseteq L\) be fields of any characteristic, \(R\) a unital \(k\)-algebra with a normalized Sylvester matrix rank \(r\), and \(R_H=H\otimes_k R\) for any intermediate field \(H\).
Let \(k_s\) be the subfield of \(L\) consisting of the elements separably algebraic over \(k\).
Order the extensions of \(r\) on each algebra by comparison on **every** finite matrix, and give them the topology of pointwise convergence.
Write \(N_{L/H}\) for the [natural extension](../audits/literature/JL21/Yin_U002.md#jl21-u002) from \(R_H\) to \(R_L\).

1. Distinct extensions to \(R_{k_s}\) are incomparable.
2. For every extension \(\rho\) to \(R_{k_s}\), the rank \(N_{L/k_s}(\rho)\) is the **greatest** extension of \(\rho\) to \(R_L\).
   Each extension \(\sigma\) to \(R_L\) is dominated by exactly one maximal extension of \(r\), namely
   \[
                   N_{L/k_s}\big(\sigma|_{R_{k_s}}\big).            \tag{1}
   \]
   Restriction gives an affine homeomorphism of the maximal extensions onto the whole space of extensions at \(k_s\).
   Formula (1) is a continuous affine retraction onto a closed face of the space of extensions of \(r\) to \(R_L\).
3. There is a greatest extension of \(r\) to \(R_L\) exactly when the extension of \(r\) to \(R_{k_s}\) is unique.
   In particular the natural extension is greatest if \(k_s=k\), including arbitrary purely inseparable extensions and arbitrary fields over algebraically closed \(k\).

### The case of complex scalars

Suppose \(L=\mathbb C\), and consider an extension \(\sigma\) to \(\mathbb C\otimes_k R\).
Then \(\sigma\) is maximal among the extensions of \(r\) if and only if it is invariant under every automorphism of \(\mathbb C\) fixing the algebraic closure of \(k\) in \(\mathbb C\), acting on the first tensor factor.
Equivalently, writing \(a\) for that algebraic closure, for each matrix polynomial \(D\) with coefficients in \(R_a\) and each \(z\in\mathbb C^s\) one has
\[
             \sigma(D(z))=\sup_{u\in V_z\cap a^s}\sigma(D(u)),       \tag{2}
\]
where \(V_z\) is defined by all polynomials over \(a\) vanishing at \(z\).
The maximal extension above \(\sigma\) takes the value on the right, also when \(\sigma\) is not maximal.

## Argument

### No comparison on separable algebraic extensions

Suppose \(\rho_1\le\rho_2\) over \(k_s\) with the same restriction to \(R\).
For a matrix \(A\) there choose a finite separable \(M/k\) in \(k_s\) containing all scalar coefficients involved.
Take a finite normal separable extension \(P/k\) containing \(M\), allowing it outside \(L\).
Extend the two restrictions on \(R_M\) to \(P\otimes_k R\) by restriction of scalars on an \(M\)-basis of \(P\), dividing ranks by \([P:M]\).
This operation is order preserving since it tests the same matrix over \(R_M\).
It preserves the original ranks there by diagonal repetition.

Represent \(A\) now by multiplication on a \(k\)-basis of \(M\), obtaining a matrix over \(R\).
After extension to \(P\) its scalar multiplication matrices are simultaneously diagonal with blocks indexed by the embeddings of \(M\) into \(P\) over \(k\), up to a change of basis.
Indeed the distinct embeddings give a basis of evaluations by the Vandermonde matrix on the powers of a primitive element.
Thus the two ranks on this restriction of scalars are the respective sums of ranks of the conjugate blocks.
Their sums agree since the matrix is over \(R\).
Every summand is ordered the same way, forcing equality at the original embedding.
This proves part 1.

### Localization at the diagonal

For this step suppose that \(k_s=k\).
We claim that any element of \(L\otimes_k L\) whose image under multiplication
\[
                           \mu:L\otimes_k L\longrightarrow L
\]
is nonzero is a non-zero-divisor.
We give details including imperfect \(k\), where the tensor product can have nilpotents.

In an algebraic closure \(\Omega\) of \(L\), let \(\bar k\) be the algebraic closure of \(k\) there, and \(k^{\rm sep}\) its separable closure of \(k\).
The ring \(k^{\rm sep}\otimes_k L\) is a field.
Indeed the minimal polynomial over \(k\) of any separable algebraic element remains irreducible over \(L\), since the coefficients of a monic factor lie in \(L\) and are separably algebraic over \(k\) as symmetric functions of roots.
They must lie in \(k\).
Apply this to each finite separable extension via a primitive element and take the union.
For the primitive element fact used here and above, over an infinite field a linear combination of a finite generating list can be chosen to separate all its finitely many distinct embeddings by avoiding finitely many proper hyperplanes.
There are as many embeddings as the degree by counting roots in successive simple extensions.
Over a finite field the multiplicative group of the extension is cyclic, since its exponent is attained in this finite abelian group and bounds its order by counting polynomial roots.

In \(\bar k\otimes_k L\) any element with nonzero image in \(\Omega\) under multiplication is a unit.
In positive characteristic some common \(p\)-power of its finitely many algebraic coefficients is separable over \(k\), by removing successive characteristic powers in their minimal polynomials.
The corresponding power of the element is thus nonzero in the preceding field.
In characteristic zero the field already suffices.

Suppose \(x y=0\) in \(L\otimes_k L\), \(\mu(x)\ne0,\ y\ne0\).
Extend the first factor to \(\Omega\).
Take the finitely generated \(\bar k\)-subalgebra of \(\Omega\) generated by the first coefficients of these two tensors, using a common finite list of \(k\)-independent second coefficients in \(L\).
It can be specialized into \(\bar k\) retaining both the nonvanishing of \(y\) as a tensor and the nonvanishing of the product image of \(x\) in \(\Omega\).
To retain \(y\), preserve one nonzero first coefficient.
For \(x=\sum c_i\otimes u_i\), expand the \(u_i\) in a basis of their **\(\bar k\)-span in \(\Omega\)**.
Some corresponding linear combination of the \(c_i\) over \(\bar k\) is nonzero since \(\sum c_i u_i\ne0\).
Keep that combination nonzero.
After specialization the coefficients are in \(\bar k\), so independence of that basis now ensures a nonzero product image.
Both conditions are obtained by inverting the product of the two nonzero elements and applying the [weak Nullstellensatz](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras).
The tensor identity persists since tensoring inclusions of \(k\)-vector spaces is injective.
This gives a unit killing a nonzero tensor in \(\bar k\otimes_k L\), a contradiction.

### Every finite restriction bounds the competitor

Still suppose \(k_s=k\).
Let \(\sigma\) be any extension to \(R_L\).
Take \(D\) with \(m\) rows and \(n\) columns over \(R_L\).
For a nonzero finite-dimensional \(k\)-subspace \(W\subset L\), take a finite-dimensional \(W'\) containing \(W\) and its multiples by all the scalar coefficients used to display the entries of \(D\).
Use the matrix \(D_W\) over \(R\) for right multiplication of rows
\[
           (W\otimes_k R)^m\ \longrightarrow\ (W'\otimes_k R)^n
\]
on the indicated left \(R\)-modules.
Then
\[
                            r(D_W)\ge (\dim_k W)\sigma(D).          \tag{3}
\]

In \(L\otimes_k L\) take the finitely generated \(L\)-algebra \(T\) over the first copy of \(L\) generated by the second copies of a basis of \(W'\) and of the scalar coefficients.
The kernel \(\mathfrak m\) of \(\mu|_T\) is maximal.
The preceding step proves that \(T\to T_{\mathfrak m}\) is injective.
This is the only point requiring the condition on separable elements.
The local ring is Noetherian by finite generation and localization.
Filter \(L\otimes_k W'\) inside it by intersection with powers of its maximal ideal.
The filtration terminates by finite dimension and [Krull intersection, The26b, Lemma 51.4, Tag 00IP](../literature/pdf/The26b--algebra-20261002.pdf#page=121), as in [C1022](Yin_C_A1022_v1.md#interpolation-at-a-point).

Take an \(L\)-basis adapted to the filtration and to \(L\otimes_k W\), by extending bases of the graded subspaces.
For each scalar coefficient \(c\), multiplication by \(1\otimes c\) from \(L\otimes W\) into \(L\otimes W'\) takes a basis member \(u\) to \(cu\) plus terms of strictly higher filtration order since \(1\otimes c-c\otimes1\in\mathfrak m\).
Consequently, viewing \(D_W\) over \(R_L\) and using these basis changes on rows and columns, retain just the output coordinates for the chosen basis of \(L\otimes W\).
Ordering by filtration gives a block triangular matrix with \(\dim_k W\) diagonal blocks \(D\).
All basis changes use the first scalar field, commuting with the entries from \(R\).
The triangular axiom gives (3), since deleting columns cannot increase rank.

The [Jiang–Li formula, equation (5) and Theorem 6.7](../audits/literature/JL21/Yin_U002.md#jl21-u002) gives a Sylvester extension with value
\[
                      N_{L/k}(r)(D)=
                          \inf_{0\ne W}\frac{r(D_W)}{\dim_k W}
\]
over these finite-dimensional subspaces.
Its hypotheses apply since a normalized rank forces invariant basis number and the field extension supplies the specified normal approximation system.
Thus (3) proves greatestness.

### Returning to all fields

For general \(k_s\), every element of \(L\) separably algebraic over \(k_s\) already lies in \(k_s\).
Indeed the finitely many coefficients of a separable annihilating polynomial lie in a finite separable extension of \(k\), and separability is transitive by counting embeddings.
Apply (3) with \(k_s\) as ground field and \(\rho\) as rank.
Every extension of \(\rho\) is therefore dominated by (1).
Any further increase among extensions of \(r\) would have to fix the restriction at \(k_s\) by part 1, hence is impossible.
This gives uniqueness of the maximal element above each extension, as well as part 3.
In particular when the intermediate extension is unique the natural rank from \(k\) is the same one by [composition, JL21, Proposition 9.1](../audits/literature/JL21/Yin_U002.md#jl21-u002).

Restriction is continuous and affine.
The inverse on maximal extensions is continuous and affine by [JL21, Example 7.5 and Theorem 7.8](../audits/literature/JL21/Yin_U002.md#jl21-u002).
Its composite with restriction is a retraction by the extension property.
The fixed points are closed and form a face, since for each matrix the gain under this affine retraction is nonnegative, so a strict mixture with zero gain forces zero gain at both endpoints.
This proves part 2.

### Invariance and order

For \(L=\mathbb C\), \(k_s=a\).
The greatest extension over \(a\) is fixed by all automorphisms over \(a\), since they permute its competitors in order.
Conversely let \(\sigma\) be invariant as in the statement.
By [C1022](Yin_C_A1022_v1.md#polynomial-sublevels) its rank sublevels for \(D\) are Zariski closed.
They are defined over \(a\) since the reduced echelon bases of the spaces of equations at each degree are fixed under all these automorphisms, as in [C1024](Yin_C_A1024_v1.md#rank-invariance-and-fields-of-definition).
In particular \(V_z\) lies in the sublevel at the rank at \(z\).
The points of \(V_z\) over \(a\) are Zariski dense even for equations over \(\mathbb C\).
Indeed any polynomial with complex coefficients nonzero at some point of \(V_z\) can be expanded in a basis of the finite-dimensional \(a\)-span of its coefficients.
At least one component over \(a\) is nonzero at that point, hence also at \(z\) by definition of \(V_z\).
Specialize the finitely generated algebra of the coordinates of \(z\) over \(a\) keeping this component nonzero, by the weak Nullstellensatz.
Independence gives the desired nonvanishing at the resulting \(a\)-point.
Closedness of the sublevel at the supremum in (2) now gives (2).

The same density and closedness show that **every** rank extending the restriction to \(a\) is bounded above at \(D(z)\) by the right side of (2).
Every matrix has such a presentation.
Thus equality for all these tests gives greatestness over \(a\) and therefore maximality over \(k\).
This also proves the value formula for (1) at any starting rank.

## Current assessment

[Selected decision](#decision-reviewed-maximal-extension)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T20:54 |
| status | open |
| reason | Verify the comparison with the natural extension, particularly localization at a possibly nonreduced diagonal and the classification of every maximal rank. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Parts 1–3 for arbitrary characteristics, the face, retraction, and the invariant and scalar-locus descriptions over the complex numbers. |
| argument | [Argument](#argument) | Finite normal comparison, specialization retaining a nonzero diagonal, filtered matrix multiplication, the normalized infimum and continuity, and scalar automorphisms. |
| dependency | [JL21](../audits/literature/JL21/Yin_U002.md#jl21-u002) | Extension by the normalized infimum, continuity, affinity and composition of the natural maps. |
| dependency | [C1022](Yin_C_A1022_v1.md#interpolation-at-a-point) | Filtration calculation, Noetherian localization and Krull intersection, and closedness for arbitrary Sylvester ranks. |
| dependency | [The26b](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Specializing finitely many scalar coefficients with prescribed nonvanishings. |
| dependency | [C1024](Yin_C_A1024_v1.md#rank-invariance-and-fields-of-definition) | Descent of equations under coefficient change by the fixed-field argument alone. |

### Decision reviewed-maximal-extension

| Field | Value |
| --- | --- |
| date | 2026-12-20T21:01 |
| status | proved |
| reason | The diagonal localization retains every finite subspace even with purely inseparable coefficients. Its filtration compares all competitors with the normalized infimum. Separably algebraic restrictions are pairwise incomparable. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Parts 1–3 for arbitrary characteristics, the face, retraction, and the invariant and scalar-locus descriptions over the complex numbers. |
| argument | [Argument](#argument) | Finite normal comparison, specialization retaining a nonzero diagonal, filtered matrix multiplication, the normalized infimum and continuity, and scalar automorphisms. |
| dependency | [JL21](../audits/literature/JL21/Yin_U002.md#jl21-u002) | Extension by the normalized infimum, continuity, affinity and composition of the natural maps. |
| dependency | [C1022](Yin_C_A1022_v1.md#interpolation-at-a-point) | Filtration calculation, Noetherian localization and Krull intersection, and closedness for arbitrary Sylvester ranks. |
| dependency | [The26b](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Specializing finitely many scalar coefficients with prescribed nonvanishings. |
| dependency | [C1024](Yin_C_A1024_v1.md#rank-invariance-and-fields-of-definition) | Descent of equations under coefficient change by the fixed-field argument alone. |
| support | [The26b](../audits/literature/The26b/readme.md#yin-on-finite-field-extensions) | Attribution for the primitive element and separability facts also derived in the argument. |
| review | [R987](../audits/reviews/Yin_R_A0987_v1.md#finding) | Maximality in arbitrary characteristic, diagonal injection, the closed face, continuity and the complex formula. Includes the source-specific degree and index readings. |
