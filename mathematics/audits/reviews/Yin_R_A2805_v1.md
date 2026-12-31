---
author: Yin
---

# Independent review of the splitting of triangular presentations of cyclic differences

## Finding

At 2026-12-31T21:04 UTC an isolated agent for Yin reviewed the entire statement and argument of [C2816 v1](../../claims/Yin_C_A2816_v1.md#statement).
The reviewer had no part in developing the proof and received its mathematical text, the statement of C2797 v1 as a given input and the A0006 v2 contract for scope.
No prior assessment, review, development discussion or author defense was consulted.

**Mathematical finding.** The proof establishes the splitting of the specified filtration over \(\mathbb QG\) and the augmentation rank equality, assuming [C2797 v1, (1)](../../claims/Yin_C_A2797_v1.md#coefficients-and-intersections).
The local condition suffices separately for each chosen commensurability class up to conjugacy.
The conclusion gives no determinant bound or completion of [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).

### Projective dimension

For two projective surjections onto the same module the pullback is the direct sum of either source and the kernel of the other surjection.
Comparison with the first step of a resolution thus lowers a positive dimension bound \(j\) on passing to a kernel, using the summand assertion in degree \(j-1\).
Taking the direct sum of free surjections onto the two summands then proves that assertion in degree \(j\), with projectivity as the base case.
This induction works for arbitrary modules.
Over a rational group ring, tensoring the trivial resolution over \(\mathbb Q\) is exact, and \(g\otimes v\mapsto g\otimes vg^{-1}\) carries the diagonal right action to the right action on the first factor alone.
Free modules therefore give free modules, and split summands remain projective.

Put \(H=C_K(z^p)\).
Normality of \(Z_p\) gives \([K:H]\le 2\) by the action on the infinite cyclic group, and restriction to \(H\) and to \(H/Z_p\) preserves the respective bounds by freeness.
In the quotient, replacing a representative \(g\) by \(hg\) with \(h\in H/Z_p\) leaves \(\phi(vg^{-1})g\) unchanged by subgroup linearity.
Right translation permutes these cosets, so the normalized average is an equivariant lift.
Thus it suffices to check projectivity over \(\mathbb Q[H/Z_p]\).

In \(\mathbb QH\) the central element \(d=1-z^p\) acts injectively on a free module \(F\), since a finitely supported vector invariant under translation by \(z^p\) vanishes.
For a free surjection \(F\to W\) with kernel \(P\), the map \(x+P\mapsto xd+Pd\) identifies \(W\) with \(Fd/Pd\), exactly the kernel of \(P/Pd\to F/Fd\).
Both middle terms in (2) are projective over the quotient by reduction of projective splittings.
If the finite projective dimension of \(W\) there were \(n>0\), its second kernel would have dimension at most \(\max(0,n-2)<n\), contradicting that identification.

### Passage to permutation modules

The stabilizer of \(Vg\) in \(U\) is \(U\cap g^{-1}Vg\).
Finite orbit gives finite index in \(U\), hence a nontrivial intersection of finite index in both infinite cyclic groups.
This separates the map by conjugacy orbits of classes and makes each image a summand of the whole image.
After conjugation, the finitely many subgroups in one orbit contain a common \(Z_m\) of finite index.
At both enlargements the extended map has form \(i f q\), with \(q\) the source projection and \(i\) the target section given by normalized fiber sums.
If \(s\) splits the extended surjection onto its image, \(qsi\) splits the original one on \(\operatorname{im} f\).
The same calculation applies to a source summand.

The first enlargement has only finitely many representatives on the generators, all in the commensurator.
The local condition supplies a subgroup \(K\) containing \(z\) and those representatives, with \(m\mid p\).
The second enlargement introduces only left factors from \(Z_m\subseteq K\).
Normality makes the \(K\)-span of the generator in each copy free of rank one over \(S=\mathbb Q[K/Z_p]\).
The map on these spans induces the full map by agreement on generators.
Freeness of \(R\) on the left over \(\mathbb QK\) identifies its image with \(W\otimes_{\mathbb QK}R\).
Freeness on the right preserves the dimension bound on restriction.
The decomposition of \(R\) on \(K\) and its complement is a bimodule splitting, so the restricted image contains \(W\) as a summand even when \(K\) is not normal in \(G\).
Projectivity over \(S\) now gives a section which induces to \(G\).

### Diagonal inverses and the filtration

Each \(1-z_i\) has zero kernel by the infinite orbits of \(z_i\).
In a square matrix algebra the polar partial isometry equates the traces of the initial and final supports, so full initial support gives full final support and an affiliated inverse.
The first block column of \(T^{-1}T\) gives a left inverse of \(D_1\), hence full initial support.
Block elimination repeats this argument and identifies the inverse diagonal blocks with \(D_j^{-1}\).
The stabilized equivalence expresses their entries as sums of group ring elements and rational multiples of single cyclic inverses between group elements.
Conjugating the left factor and using the Laurent polynomial \((1-u^a)/(1-u)\) for any nonzero signed exponent \(a\) combines each class of directions with common power \(t=u^a\).

For a fixed column and coordinate, \((1-t)^{-1}g=g(1-g^{-1}tg)^{-1}\) belongs to the space in C2797 for the left coset \(g(g^{-1}\langle t\rangle g)\), with primitive denominator and coefficient group \(\mathbb Q\).
If the total is finite, one class lies in the sum of the \(V\)-spaces of the other classes and finitely many singleton cosets.
Two distinct common points \(x,y\) would give \(xy^{-1}\ne e\) in both direction subgroups.
Thus C2797 (1) leaves only rational singleton terms for that class.
For each coordinate \(x\) of \(L_t v\), finiteness of \((1-t)^{-1}x\) is equivalent to \(x\in(1-t)R\), precisely vanishing of every coset sum by finite consecutive differences.
The joint right linear coset map therefore has kernel exactly \(DR^n\) for a block of size \(n\), since \(D^{-1}v\in R^n\) is equivalent to \(v\in DR^n\).

Projection to the last block gives a surjection on cokernels.
Subtracting a relation eliminates a last output in the image of that block, and injectivity of the block forces every relation with zero last output to come from the leading columns.
The kernel is consequently the leading cokernel.
The embedded quotient has projective dimension at most one by its injective presentation, so the section just proved splits this particular sequence.
Each earlier leading cokernel is then a summand of the original permutation module sum, allowing iteration along the given filtration.
Coinvariants preserve these splittings and take a presentation to its augmented presentation by right exactness.
Subtracting cokernel dimensions from the corresponding sizes gives (1), including repetitions, zero cokernels and identity stabilizations.

**Source scope.** The intersection formula was checked for applicability only.
The dimension and finite support arguments are supplied locally, so the background links supply no additional premise.
The pullback calculation is the usual proof of Schanuel's lemma.
Bibliographic attribution for this standard fact remains outside the isolated inputs and was not verified here.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2816 v1 statement](../../claims/Yin_C_A2816_v1.md#statement) | All assumptions, stable equivalence, filtration splitting and augmentation rank. |
| [Finding](#finding) | [C2816 v1 argument](../../claims/Yin_C_A2816_v1.md#argument) | Whole proof, including both module changes, induced images, cyclic fractions and the successive split sequences. |
| [Finding](#finding) | [C2797 v1 coefficients and intersections](../../claims/Yin_C_A2797_v1.md#coefficients-and-intersections) | Formula (1) taken as given and checked at its use with rational coefficients and conjugated cyclic subgroups. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope only, with no review of Task completion. |
