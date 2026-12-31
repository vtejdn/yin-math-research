---
author: Yin
---

# Splitting a triangular presentation of cyclic differences

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md), an upper triangular presentation could have larger rank at augmentation than the sum of the ranks of the diagonal blocks.
We exclude this excess for a finite sum of cyclic differences under a local condition on the commensurators.
Besides the support of maps on permutation modules, we use the projective dimension of the image of the relevant map.

## Statement

Let \(G\) be any discrete group and put \(R=\mathbb QG\).
Take finitely many elements of infinite order \(z_i\in G\), with repetitions allowed.
For each such element \(z\) require the following condition.

* For any finite subset of \(\operatorname{Comm}_G\langle z\rangle\) and any integer \(m\ge1\), there is a subgroup \(K\) of this commensurator containing the subset and \(z\), with a positive multiple \(p\) of \(m\) such that \(Z_p=\langle z^p\rangle\lhd K\) and \(K/Z_p\) has finite rational cohomological dimension.

Finite rational cohomological dimension means that the trivial right module over the rational group algebra has a projective resolution of finite length, without a finite generation requirement.
There is no uniform dimension bound.

Suppose a square matrix \(T\) over \(R\) is upper triangular in square blocks \(D_1,\ldots,D_l\) and equivalent by invertible matrices over \(R\) on the left and right to a direct sum of \(1-z_i\) and an identity block.
Allow identity stabilizations on either side, with any added identity on the triangular side treated as another diagonal block.
Then the filtration of \(\operatorname{coker}T\) by the leading blocks splits over \(R\), using columns as right modules.
In particular
\[
           \operatorname{coker}T\simeq\bigoplus_j\operatorname{coker}D_j,
                \qquad
           \operatorname{rank}\epsilon(T)=
                            \sum_j\operatorname{rank}\epsilon(D_j),       \tag{1}
\]
where \(\epsilon\) is augmentation and ranks are rational.
The assertion needs no assumption on integral representatives for the changes or diagonal blocks.

## Argument

### Projective dimension at one cyclic subgroup

We use the following elementary dimension arguments also employed in [C2178](Yin_C_A2178_v1.md#finite-resolutions-and-evaluation) and [C656](Yin_C_A0656_v1.md#classes-of-cyclic-subgroups).
For a module of projective dimension at most \(j\ge1\), the kernel of any projective surjection to it has projective dimension at most \(j-1\).
Also the bound on projective dimension passes to direct summands.
Indeed the second assertion is immediate in degree zero.
Given two projective covers in the sense of surjections, their pullback splits over each source.
Thus each kernel plus the other source is isomorphic to the other kernel plus the first source.
Comparing to the beginning of a resolution proves the kernel assertion using the summand assertion in degree \(j-1\).
Applying this to a direct sum of free surjections onto two summands proves the summand assertion in degree \(j\), again using degree \(j-1\).
No finite generation is needed.

If a group has finite rational cohomological dimension, all its right group algebra modules have finite projective dimension.
Tensor the given resolution of the trivial module over \(\mathbb Q\) with the module using the diagonal action.
This preserves exactness and projectivity.
For the latter use direct summands and the change \(g\otimes v\mapsto g\otimes v g^{-1}\) on a free summand to make the action on the first factor alone.
A subgroup inherits finite rational cohomological dimension by restriction, since the group ring is free over the subgroup ring.

Take \(K,Z_p\) as in the condition of the statement and \(S=\mathbb Q[K/Z_p]\).
We claim that any right \(S\)-module \(W\) of projective dimension at most one over \(\mathbb QK\) is projective over \(S\).
One can first restrict to the centralizer of \(z^p\) in \(K\), of index at most two.
The hypothesis on projective dimension persists on restriction.
Projectivity over the smaller quotient group ring implies it over the larger one by averaging lifts.
Indeed for a subgroup-linear lift \(\phi\) of a module map through a surjection, average the maps \(v\mapsto\phi(vg^{-1})g\) over representatives \(g\) of the right cosets of the subgroup.
This is well defined and equivariant by reindexing.

We may therefore suppose \(d=1-z^p\) central in \(\mathbb QK\), so that \(S=\mathbb QK/(d)\).
Take a free surjection \(F\to W\) over \(\mathbb QK\) with projective kernel \(P\).
We have \(Fd\subseteq P\), and hence an exact sequence of right \(S\)-modules
\[
             0\longrightarrow W\longrightarrow P/Pd
                     \longrightarrow F/Fd\longrightarrow W
                     \longrightarrow0 .                               \tag{2}
\]
Indeed \(Fd/Pd\simeq F/P\) by multiplication by \(d\), injective on the free module since \(z^p\) has infinite order.
The two middle terms are projective by reducing free splittings.
The projective dimension of \(W\) over \(S\) is finite.
If it were positive, taking two successive kernels in (2) would strictly decrease it, yet return the same module.
Here after reaching dimension zero any further kernel in a projective presentation stays projective by splitting.
This proves the claim.

### Finite sums of permutation modules

For an infinite cyclic subgroup \(U\) put \(P(U)=\mathbb Q[U\backslash G]\) with its right action.
Consider a map between finite sums of such modules for infinite cyclic groups commensurable up to conjugacy with the subgroups \(\langle z_i\rangle\).
Suppose the image has projective dimension at most one over \(R\).
We show that the surjection onto the image has a right module section.

Use the [finite support principle of C656](Yin_C_A0656_v1.md#splitting-the-maps-supported-on-commensurable-subgroups), with the following specific argument.
A map from \(P(U)\) into \(P(V)\) is determined by the image of the basis vector at \(U\), which is fixed by \(U\).
A coset \(Vg\) in its support has finite orbit, so \(g U g^{-1}\) and \(V\) have a common nonidentity power and are commensurable.
Thus there are no maps between different conjugacy orbits of commensurability classes.
Treat one orbit at a time, retaining the projective dimension bound on each image by the summand property.

Fix a corresponding \(z=z_i\).
Conjugate the subgroups so each is commensurable with \(Z=\langle z\rangle\), using the isomorphism \(Ua\mapsto (g U g^{-1})g a\) under conjugation by \(g\).
For a common \(m>0\), \(Z_m=\langle z^m\rangle\) has finite index in all these subgroups.
Each module is a summand of \(P(Z_m)\) using projection of the cosets and the section averaging each finite fiber.
Extend the map to sums of \(P(Z_m)\) by projection on its source and this section on its target.
The image is unchanged up to isomorphism.
A section for the extended surjection gives one for the original by projecting the source.

All coset representatives in the images of the generating basis vectors at \(Z_m\) belong to the commensurator of \(Z\) by the same orbit argument.
Choose \(K,p\) for those finitely many representatives and \(m\).
Extend the map once more in the same way, this time to sums of \(P(Z_p)\).
The new representatives in the images can still be taken in \(K\), since the averaging uses only powers of \(z^m\) before the old representatives.
On the \(K\)-span of the generators the new map therefore restricts to a map \(f\) of finite free right \(S\)-modules by normality of \(Z_p\) in \(K\).
The full map is induced from it, since
\[
                        P(Z_p)=S\otimes_{\mathbb QK}R
\]
via the coset bases, and the two maps agree on generators.

Its image is \(W\otimes_{\mathbb QK}R\) for \(W=\operatorname{im} f\), since \(R\) is free as a left \(\mathbb QK\)-module.
On restriction to \(K\), the component on the identity coset \(K\) is a direct summand isomorphic to \(W\).
Indeed \(K\) and its complement in \(G\) are separately stable under left and right \(K\)-multiplication.
The full image has projective dimension at most one over \(R\), hence on restriction to \(K\).
So \(W\) has projective dimension at most one over \(\mathbb QK\), and (2) makes it projective over \(S\).
Inducing a section of the surjection onto \(W\) proves the desired splitting.
The same result holds if the source is just a summand of a finite sum of the \(P(U)\), by precomposing with a retraction and projecting back.

### Embedding the diagonal cokernels

Pass to the left regular affiliated algebra of \(G\), with matrix trace summed on the diagonal.
Each difference \(1-z_i\) is invertible there, so \(T\) is invertible there as well.
All its diagonal blocks have two-sided inverses there.
Indeed the first block column of the inverse identity \(T^{-1}T=I\) gives a left inverse for the first diagonal block.
A square with a left inverse has full initial support and hence full final support by finiteness of the trace.
It is invertible by its polar decomposition.
Clear the first block row and continue.
Thus the inverse of each \(D_j\) is the corresponding diagonal block of \(T^{-1}\).

By the given equivalence every entry of such an inverse is a rational group sum plus a finite sum of rational multiples of
\[
           a(1-z_i)^{-1}b=(1-a z_i a^{-1})^{-1}a b,
                                           \qquad a,b\in G .
\]
For a diagonal block \(D\), send \(v\) to \(D^{-1}v\) modulo columns over \(R\).
This gives an injection of \(\operatorname{coker}D\), since a finite rational inverse image \(w\) gives \(v=Dw\).
Group the finitely many displayed left cyclic directions by commensurability and choose for each class a generator \(t\) of their common intersection.
Every denominator in that class can be replaced by \(1-t\) using a finite signed geometric sum, since \(t\) is a nonzero power of the direction.
Thus apart from the finite input we obtain a sum
\[
                              \sum_t (1-t)^{-1}L_t v
\]
with \(L_t\) finite rational matrices.

This sum is over \(R\) exactly when each \(L_t v\) has zero coefficient sum on every right coset of \(\langle t\rangle\), separately in each coordinate.
Indeed within a class this is consecutive summation.
For separation of classes use [C2797 (1)](Yin_C_A2797_v1.md#coefficients-and-intersections) with rational coefficients on each coordinate.
The support cosets for the fractions are right cosets \(\langle t\rangle g\), also left cosets of \(g^{-1}\langle t\rangle g\).
Across distinct classes any two of the right cosets meet in at most one element, since two common elements would give a common nonidentity power by taking their ratio on the left.
Apply the intersection formula to one class against all the others and the finite terms.
The denominators are primitive and singleton intersections contribute only finite rational sums.
This proves separation.
Consequently the maps \(v\mapsto L_t v\) followed by right coset summation together embed the cokernel into a finite sum of the required permutation modules.
They are right linear because right multiplication carries each such coset to a coset of the same left subgroup.

### The diagonal filtration

The full cokernel is a finite sum of the \(P(\langle z_i\rangle)\) by the given equivalence and consecutive summation.
Each diagonal cokernel has projective dimension at most one, since its square presentation is injective over \(R\) by the affiliated inverse.
Project onto the last diagonal cokernel and follow by the embedding just proved.
The projection is surjective, and its kernel is the cokernel of the leading submatrix.
In fact the last output can be eliminated whenever it lies in the image of the last block.
A column mapping to a vector with last output zero itself has last entry block zero by injectivity, so the relations left on the earlier rows are exactly those of the leading submatrix.
The map to the embedded image admits a section by the permutation module argument.
Thus the leading cokernel is a summand of the original sum.
Continue with the remaining blocks using their already established embeddings and the summand version of the argument.
This proves the splitting.
Taking coinvariants over \(G\) gives the rational cokernel at augmentation because it imposes precisely \(v g=v\) on the generators and relations.
Dimensions add under the splitting, proving the rank assertion.

## Current assessment

[Selected decision](#decision-reviewed-filtration-splitting)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T21:02 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Splitting of the filtration and equality of augmented ranks under the local cohomological dimension condition. |
| argument | [Argument](#argument) | Projectivity after reduction, finite coset maps, separation of cyclic fractions and the diagonal filtration. |
| support | [C2178](Yin_C_A2178_v1.md#decision-reviewed-commensurator-resolutions) | Comparison of projective covers and closure under summands, with details for unrestricted module sizes. |
| support | [C656](Yin_C_A0656_v1.md#decision-reviewed-formal-localizations) | Support on commensurable subgroups, tensoring a resolution and finite-index averaging, supplied directly for the modules here. |
| dependency | [C2797](Yin_C_A2797_v1.md#decision-reviewed-primitive-denominators) | Separation into singleton intersections for the finite list of cyclic fractions with rational coefficients. |

### Decision reviewed-filtration-splitting

| Field | Value |
| --- | --- |
| date | 2026-12-31T21:07 |
| status | proved |
| reason | I accept the proof. Restriction after induction retains the component supported on the subgroup as a summand, so the one-step projective dimension bound descends to the image before induction. The comparison of presentations uses both projective sources, as I checked separately in Cohn. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Splitting of the filtration and equality of augmented ranks under the local cohomological dimension condition. |
| argument | [Argument](#argument) | Projectivity after reduction, finite coset maps, separation of cyclic fractions and the diagonal filtration. |
| support | [C2178](Yin_C_A2178_v1.md#decision-reviewed-commensurator-resolutions) | Comparison of projective covers and closure under summands, with details for unrestricted module sizes. |
| support | [C656](Yin_C_A0656_v1.md#decision-reviewed-formal-localizations) | Support on commensurable subgroups, tensoring a resolution and finite-index averaging, supplied directly for the modules here. |
| dependency | [C2797](Yin_C_A2797_v1.md#decision-reviewed-primitive-denominators) | Separation into singleton intersections for the finite list of cyclic fractions with rational coefficients. |
| support | [Cohn, Lemma B.5](../literature/pdf/Coh06.pdf#page=557) | I checked the last assertion on printed p. 533 for the comparison of the two projective presentations, as in C665. The pullback proof is given here. |
| review | [R2805](../audits/reviews/Yin_R_A2805_v1.md#finding) | Independent review of the splitting, its projective dimension input and all rank comparisons, with C2797 (1) as given. |
