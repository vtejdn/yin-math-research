---
author: Yin
---

# Unique extension of rank over every field extension of the center

A construction of natural ranks over general field extensions is already available in [Jiang and Li](../audits/literature/JL21/readme.md#comparison-for-field-extensions).
Here simplicity and completeness of the original regular ring give uniqueness among **all** normalized Sylvester ranks.
The regular ring needed at the next extension has exactly the new field as center.

## Statement

Let \(E\) be a simple unital von Neumann regular ring complete for a faithful normalized Sylvester rank, \(K=Z(E)\), and let \(F/K\) be any field extension.
There is exactly one normalized Sylvester matrix rank on
\[
                            A_F=E\otimes_K F .                     \tag{1}
\]
It is faithful.
There is a simple regular ring \(B_F(E)\) complete in a faithful normalized rank and containing \(A_F\) with
\[
                            Z(B_F(E))=F .                          \tag{2}
\]
It has the following universal property.
Every unital homomorphism of \(A_F\) into any regular ring complete for a faithful normalized Sylvester rank extends uniquely to a unital homomorphism of \(B_F(E)\) into that ring.
The maps preserve rank.
The range of the extension is the smallest rank-closed subring containing the original image and closed under inverses of its elements which are units in the target.

In particular \(B_F(E)\) is canonical up to a unique isomorphism over \(A_F\).
For \(K\subseteq F\subseteq L\) the natural identifications give
\[
                         B_L(B_F(E))\cong B_L(E)                  \tag{3}
\]
over \(E\otimes_K L\), extending the same maps on the indicated generators.
In the left side \(B_L\) uses the center \(F\) of \(B_F(E)\).
If \(E\) is non-discrete, \(B_F(E)\) is just the rank completion of (1).

## Argument

### One generator

For finite extensions take \(B_F(E)=A_F\) by [C1021](Yin_C_A1021_v1.md#statement).
For \(F=K(t)\) uniqueness is in [C1020](Yin_C_A1020_v1.md#central-restriction).
For non-discrete \(E\) take the rank completion by [C1022](Yin_C_A1022_v1.md#center-of-the-completion).
Any unital map to a ring of the stated kind preserves rank by uniqueness of the pullback.
A rank-preserving map extends uniquely to the metric completion by continuity, and addition and multiplication commute with these limits.

For discrete \(E=M_b(D)\) with \(D\) a division ring by [BS24, Remark 4.5](../audits/literature/BS24/Yin_U001.md#bs24-u001), take
\[
                             B_{K(t)}(E)=M_b(D(t)).
\]
Here \(D(t)\) is the ring of fractions of \(D[t]\) with central variable.
Recall [the common denominator calculation of C778](Yin_C_A0778_v1.md#central-variables-and-common-denominators).
For nonzero polynomials \(f,g\) of degrees at most \(h\) the left \(D\)-linear map \((u,v)\mapsto uf-vg\) on degrees at most \(m\) has nonzero kernel for \(2(m+1)>m+h+1\).
There are no zero divisors by leading terms, giving a nonzero common left multiple.
Right multiples work as well.
Hence the left fractions inside the division ring of Laurent series \(D((t))\) form a division ring.
For instance to multiply \(f^{-1}a\) by \(g^{-1}b\) for \(a\ne0\), use \(u a=v g\ne0\) to write \(a g^{-1}=u^{-1}v\).
Sums and equality are handled by passing to a common left denominator.
In the series ring one inverts by extracting the initial term and expanding the remaining inverse by a geometric series.

The center of \(D(t)\) is \(K(t)\).
Indeed a central fraction \(z=f^{-1}a\) has Laurent coefficients in \(K\) by commutation with \(D\).
Apply a \(K\)-linear functional on \(D\) coefficientwise to \(fz=a\), choosing it nonzero on some coefficient of \(f\).
It gives \(f_0 z=a_0\) for polynomials over \(K\) with \(f_0\ne0\).
The converse follows by centrality.
Thus this discrete simple Artinian ring has the required center and is complete in normalized division ring rank.

Each nonzero \(f\in D[t]\) gives a full rank matrix \(f I_b\) in \(A_{K(t)}\) by the displayed embedding and uniqueness.
A full rank element in a faithful regular target is invertible.
Indeed the two products with an inner inverse are idempotents of full rank and hence identities.
Thus these denominators map to units.
The map extends over the fractions since expressions \( (f I_b)^{-1}X\) with \(X\in M_b(D[t])\) are compared and added by common left denominators, and \(X(g I_b)^{-1}\) is converted to a left fraction by the same calculation simultaneously on its entries.
In detail choose \(u_{ij}X_{ij}=v_{ij}g\) with \(u_{ij}\ne0\) at each entry, allowing \(v_{ij}=0\) at a zero entry, and pass to a common left multiple of the \(u_{ij}\).
All these polynomial identities persist under the map.
The extension agrees on \(A_{K(t)}\) by clearing central denominators and is forced by inversion.

In each case \(B_F(E)\) has a unique rank by [C1020](Yin_C_A1020_v1.md#subspaces-over-the-coefficient-ring).
The embedding into any such target preserves rank and has closed range by completeness.
Its range is closed under the indicated inverses, since invertibility in the target gives full rank, hence invertibility in the domain.
It is generated as asserted by the explicit constructions.

### Passing between successive fields

Suppose (1), (2) and the mapping and generation assertions hold at \(F/K\), and also at \(L/F\) starting from \(B=B_F(E)\).
Put \(C=B\otimes_F L\).
The map from \(A_L\) to \(C\) is injective by tensoring \(A_F\to B\) over the field \(F\).
Existence of a rank follows by restriction from \(C\).
To prove uniqueness, take any rank \(\sigma\) on \(A_L\), even without a specified regular realization.
It and the rank on \(B\) pull back to the same rank on \(A_F\).
By [C982](Yin_C_A0982_v1.md#the-extension) they extend simultaneously to a rank on the ring coproduct
\[
                                A_L*_{A_F} B .
\]
Quotient by its ideal of rank-zero elements, so that the resulting rank is faithful.
This quotient preserves matrix ranks because any matrix of rank-zero entries has rank zero by summing the entry bounds.

The image of \(L\) in this quotient commutes with the image of \(A_F\).
It also commutes with that of \(B\).
Indeed the elements of \(B\) whose images commute with \(L\) form a rank-closed subring by the product bounds and faithfulness in the quotient.
They are closed under all inverses available in \(B\) since invertible images retain the commutation on inversion.
Apply the generation assertion with target \(B\) itself.
The two maps from \(B\) and \(L\) now give a map from \(C\) to the quotient whose rank pulls back to \(\sigma\) on \(A_L\).
Uniqueness on \(C\) proves uniqueness on \(A_L\).

Take \(B_L(B)\) for \(B_L(E)\) at this step.
It has center \(L\).
Given a unital map from \(A_L\) to a complete faithful regular target, extend first from \(A_F\) to \(B\).
The image of \(B\) still commutes with \(L\) by the same generation argument.
This gives a map on \(C\) and then a unique extension to \(B_L(B)\).
Uniqueness at both steps forces uniqueness for \(A_L\).
Generation follows in the same order, since the rank-closed subring closed under available inverses and containing the image of \(A_L\) must first contain the image of \(B\), then that of \(C\), then the whole extended image.
As before the extended image has both closure properties.

When \(E\) is non-discrete and both previous constructions are completions, this construction is again the completion of \(A_L\).
Indeed every element of \(C\) is a finite sum of \(b_i\otimes u_i\), and approximating \(b_i\) by members of \(A_F\) gives rank error at most the sum of the coefficient errors.
The starting ring remains isometrically embedded, so non-discreteness persists.
This proves all assertions except the general tower identification for finitely generated field extensions, by adding generators one at a time.

### An arbitrary union

For general \(F\) let \(F_i\) run over its finitely generated subfields over \(K\).
The ranks on \(A_{F_i}\) agree by uniqueness and thus give the only possible rank on \(A_F\), since every finite list is contained in some stage.
They are faithful by simplicity of the tensor products as in [C1021](Yin_C_A1021_v1.md#scalar-extension-and-completeness).
For \(F_i\subseteq F_j\) the embedding into \(B_{F_j}(E)\) extends uniquely from \(A_{F_i}\) to \(B_{F_i}(E)\).
These embeddings preserve rank and compose by uniqueness.
Take the resulting directed union \(U\) of the \(B_{F_i}(E)\).
It is a regular ring since every element admits an inner inverse at its own stage.
Its completion \(B_F(E)\) is regular by the [small defect correction of C1021](Yin_C_A1021_v1.md#correcting-small-defects).
The extended rank is faithful.
The union of the fields \(F_i\) is central in the completion by directedness and continuity.

Here is the bound needed to exclude an enlargement of the center.
In any one of the simple complete regular stages, suppose \(0<\epsilon<1/40\) and every commutator with \(v\) has rank less than \(2\epsilon\).
In a non-discrete stage [the matrix approximation argument of C1022](Yin_C_A1022_v1.md#small-commutators-give-a-scalar) gives an element of its center within rank \(10\epsilon\) of \(v\).
In a discrete stage \(M_n(D)\), take a maximal collection of independent pairs \(u_i,vu_i\) over the division ring as there, of cardinality \(m\).
The same projection gives \(m/n<2\epsilon\).
For \(n=1\) every commutator must vanish, giving the conclusion.
Otherwise the complement has dimension \(n-2m>n/2\), hence at least two.
The compression preserves every right line.
In a basis it is diagonal, with entries equal by testing sums of two vectors.
Testing \(e_i+e_j a\) for distinct basis vectors and arbitrary \(a\in D\) forces the common entry to commute with \(a\).
It is therefore central, and the same row and column bound gives normalized distance at most \(4m/n<10\epsilon\).

Given a central element of the completion, approximate it within \(\epsilon\) by \(v\) from a stage.
All its commutators there satisfy the hypothesis.
Thus it is approximable within \(11\epsilon\) by a member of \(F\).
Distinct members of \(F\) have distance one, so \(F\) is closed.
This proves (2), and the complete faithful regular ring is simple by [BS24, §§3–4](../audits/literature/BS24/Yin_U001.md#bs24-u001).

Any prescribed map from \(A_F\) to a target as in the statement extends uniquely on each stage compatibly, by the mapping assertion for finitely generated extensions.
It therefore extends isometrically on \(U\) and continuously on the completion.
Uniqueness follows from the same argument.
The asserted generation holds stage by stage and hence on taking the closure.
As in the one-generator case the extended image is closed and closed under inverses in the target.
For non-discrete \(E\), \(A_{F_i}\) is dense in each stage, so \(A_F\) is dense in \(B_F(E)\).

### Canonicity

Applying the mapping assertion in both directions gives mutually inverse maps by uniqueness.
The argument for successive fields now applies to arbitrary \(F,L\).
It identifies \(B_L(B_F(E))\) as another ring with exactly the mapping property of \(B_L(E)\), which proves (3).
The same uniqueness makes the identifications consistent in longer towers.

## Current assessment

[Selected decision](#decision-reviewed-all-fields)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T20:26 |
| status | open |
| reason | Verify the transfer of arbitrary competing ranks between successive fields, regular completion of the directed union and its center. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All fields, uniqueness on the original tensor product, the complete simple regular extension, its mapping and generation properties and transitivity. |
| argument | [Argument](#argument) | Discrete polynomial fractions, passing a competitor across a ring coproduct, compatible embeddings and the center bound at every stage. |
| dependency | [C1020](Yin_C_A1020_v1.md#central-restriction) | Unique transcendental extension and uniqueness on a simple complete regular ring. |
| dependency | [C1021](Yin_C_A1021_v1.md#statement) | Finite extension, simplicity of tensor products with fields, regularity of completions by correction. |
| dependency | [C1022](Yin_C_A1022_v1.md#center-of-the-completion) | Exact center and simplicity in the non-discrete transcendental step and scalar approximation by small commutators. |
| dependency | [C982](Yin_C_A0982_v1.md#the-extension) | Combining two Sylvester ranks with identical restriction over an arbitrary base ring. |
| dependency | [BS24](../audits/literature/BS24/Yin_U001.md#bs24-u001) | Discrete alternative and simplicity with field center for a complete rank ring. |
| support | [C778](Yin_C_A0778_v1.md#central-variables-and-common-denominators) | Common multiples in a central polynomial ring over a division ring. |
| support | [JL21](../audits/literature/JL21/readme.md#comparison-for-field-extensions) | Previous construction of extensions of ranks to general fields. |

### Decision reviewed-all-fields

| Field | Value |
| --- | --- |
| date | 2026-12-20T20:31 |
| status | proved |
| reason | Combining competing ranks on the coproduct forces the new scalars to commute with the first completed extension modulo the null ideal. The center estimate is uniform over the finitely generated stages. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All fields, uniqueness on the original tensor product, the complete simple regular extension, its mapping and generation properties and transitivity. |
| argument | [Argument](#argument) | Discrete polynomial fractions, passing a competitor across a ring coproduct, compatible embeddings and the center bound at every stage. |
| dependency | [C1020](Yin_C_A1020_v1.md#central-restriction) | Unique transcendental extension and uniqueness on a simple complete regular ring. |
| dependency | [C1021](Yin_C_A1021_v1.md#statement) | Finite extension, simplicity of tensor products with fields, regularity of completions by correction. |
| dependency | [C1022](Yin_C_A1022_v1.md#center-of-the-completion) | Exact center and simplicity in the non-discrete transcendental step and scalar approximation by small commutators. |
| dependency | [C982](Yin_C_A0982_v1.md#the-extension) | Combining two Sylvester ranks with identical restriction over an arbitrary base ring. |
| dependency | [BS24](../audits/literature/BS24/Yin_U001.md#bs24-u001) | Discrete alternative and simplicity with field center for a complete rank ring. |
| support | [C778](Yin_C_A0778_v1.md#central-variables-and-common-denominators) | Common multiples in a central polynomial ring over a division ring. |
| support | [JL21](../audits/literature/JL21/readme.md#comparison-for-field-extensions) | Previous construction of extensions of ranks to general fields. |
| review | [R982](../audits/reviews/Yin_R_A0982_v1.md#finding) | All field extensions and all competing ranks, maps into complete faithful regular rings, discrete denominators, directed limits, exact center and iteration. |
