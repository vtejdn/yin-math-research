---
author: Yin
---

# Independent review of ring recognition by simultaneous translations

## Finding

On 2026-12-29T14:19 UTC I found the full [statement](../../claims/Yin_C_A2346_v1.md#statement) proved by the [argument](../../claims/Yin_C_A2346_v1.md#argument) in Git blob `42131676251ad194fb9dfb8700e331a37ca38ac7`.
The duality meets the [base ring criteria](../../tasks/Yin_T_A0009_v6.md#contract) for every unital associative ring and every unital homomorphism.
I performed this initial review as an isolated agent outside proof development, with the fixed mathematics, the contract and the cited source note.
I received no earlier findings, development discussion or author defense.
This finding covers the base only and leaves the extra modules, their compatibility and full Task completion outside its scope.

### Characters and the data retained

Adjoining a generator to the domain of a character requires solving at most one equation in the divisible circle group.
Extension from cyclic subgroups therefore gives discrete character separation even on quotients.
In the finite torus argument the normalized kernels concentrate because the maximum of \(1+\cos(2\pi t)\) off a neighborhood of zero is strictly below its minimum on a sufficiently small arc about zero.
Successive averages preserve the two coset bounds and remove every frequency nontrivial on the subgroup.
Thus a missing point of a compact evaluation image would violate a finite integer relation, impossible for a homomorphism on the given character subgroup.
Applying this also to the full character group justifies the quotient argument for exhaustion and the finite projection test for closed subgroups.

For \(\epsilon(z)=0\), any visible \(w\) gives two visible points \(w+z,w\) with difference \(z\).
This proves uniqueness of both kinds of extension, and openness of subtraction gives the asserted quotient topology.
If there is no such \(w\), separation forces the zero group, as required for the zero ring.
The comparison retains closed subgroups of pairs without labels for the multipliers.
The converse uses only the group, unit test and preorder, with a fixed circle in every characteristic.
It requires no ring-indexed axes, multiplication table or target ring among the probes.

### Recovery in both directions

The simultaneous orbit is additive and its closure is invariant under every \(T_a\) since \(T_aT_b=T_{ab}\).
This gives transitivity even without joint closedness.
The graph of \(L_b\) contains \(P(x,L_bx)\), so every admissible \(T\) commutes with \(L_b\).
If \(\epsilon T\) evaluates at \(a\), then \((Tx)(b)=x(ba)\).
Commutation with the resulting \(T_a\) gives the analogous formula for every member of \(\mathscr L\).
These two computations verify both separations, and commutation transfers the stated relations through the closed orbit.

Conversely the subgroup and preorder axioms give a unital ring \(\mathscr T\) and its commutant.
Each separating family exhausts the characters.
If \(\epsilon T=0\), then \(\epsilon LT=\epsilon TL=0\) for all \(L\), so the second separation forces \(T=0\).
The first separation gives the corresponding injectivity for \(L\).
The resulting bijections give \(T_{\alpha\beta}=T_\alpha T_\beta\) and \(L_{\alpha\beta}=L_\beta L_\alpha\), including the order of composition.
Every character vanishing on the closed orbit has the form \((u,v)\mapsto\epsilon(Lu+Mv)\).
Testing it on all translates forces \(Lx+My=0\) by the first separation.
Transfer makes the character vanish on \(P(x,y)\), proving the missing inclusion by closed subgroup separation.
Thus evaluation preserves the entire structure, and swapping actions recovers the opposite ring up to isomorphism.

### Arrows and separating examples

For an additive unital \(h\) and its dual \(f\), every pair \((v,w)\) in the projected lower set for \(x,L_{h(u)}x\) satisfies \(v(u)=w(1)\).
Inclusion therefore gives \(x(h(ua))=x(h(u)h(a))\) for every \(x\), without assuming multiplicativity.
Conversely multiplicativity intertwines the translations, and compactness allows passage to the closure.
Composition and naturality follow by evaluating pullbacks.
Surjectivity gives equality of the orbits, whereas a nonzero character of the additive cokernel disproves equality at \((x,0)\) for its lift \(x\).
The quantifier over the whole envelope permits this test even though \(\epsilon_Y(x)=0\).
Transpose fails multiplicativity on the two indicated matrix units.

On \(\mathbb F_p^2\) the orbit of a basis under scalars forces every admissible map to be scalar, so only the commutant supplies all first rows.
For full endomorphism orbits the matrix units force the commutant to be scalar, interchanging the separation outcomes.
Scalar commutation gives transfer in both examples.
On \(\mathbb F_p\) no unmodified orbit meets a modified starting pair, preserving transitivity.
Both families still contain the identity and \(\epsilon\) is injective, but the enlarged lower sets violate transfer of \(x=0\).
The cyclic subgroups at \(1/n\) verify the joint closedness obstruction.
For division rings the annihilator of a nonzero character's orbit is zero, so the two countable rational function fields agree on single orbit closures despite differing on a root of \(-1\).
In the triangular example the two annihilators of the nilpotent subspace have dimensions four and three, excluding an anti-isomorphism.

### Boundary tests

Left and right multiplication on sections recover the respective ideal lattices, hence the radical and chain conditions.
The dual numbers retain their nonzero nilpotent section by separation, while the two coordinate kernels in the product intersect trivially.
The matrix unit calculation rules out field targets for the simple matrix example.
The shift example fails direct finiteness, and the even and odd inclusions with their partial inverses factor \(I_2\) through \(I_1\), contradicting the proposed rank bounds.

Each inverse block commutes with every \(L\) by diagonal commutation, hence is a right translation by the evaluation formula.
The two inverse equations determine the adjoined entries uniquely under every admissible ring map, giving the terminal arrow after reversal.
For the Weyl example the commutators extract nonzero factorial multiples in characteristic zero, and leading exponents add because commuting \(D\) past \(t\) lowers the degree of the correction.
The finite antichain argument therefore proves generation on either side.
In the series ring \(t^{-1}zt=z+1\), and the positive-degree geometric inverse is well defined coefficientwise.
The filtration inequality \(2\dim F_n>\dim F_{n+k}\) eventually gives the common multiples needed for fraction operations and equality.
In particular \(bu=cv\ne0\) implies \(b^{-1}c=uv^{-1}\), in the order required for products of right fractions.
The polynomial action and the free algebra augmentation each detect the claimed nonunit before inversion.

For commutative rings the two actions coincide.
Conversely, if the families coincide, uniqueness of the translation with unit evaluation \(\alpha\) forces \(T_\alpha=L_\alpha\), so the product is symmetric.
Field kernels recover primes by passage to the fraction field of each prime quotient.
Contraction of a maximal ideal detects any failure of the required unit condition on smaller basic opens.
In gluing, multiplying each numerator by \(b_i^m\) absorbs the common annihilating powers \((b_i b_j)^m\).
The unit ideal relation for the new powers then gives the common section, with uniqueness extending agreement beyond the finite subcover.
Localization gives the stated stalks and maps, including the zero ring on the empty open.

### Source scope

The [Morris source note](../literature/Mor77/readme.md) identifies Chapter 5, Theorem 15, Corollary 1 and Theorem 16 for the classical duality comparison.
I checked the local proof independently of that comparison.
The reviewed text supplies local arguments for the affine scheme, universal matrix inversion and Weyl algebra results.
I found no unresolved mathematical premise in those arguments.
The text does not give source locators for those classical results, so their attribution remains to be checked separately.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2346_v1.md#statement) | All definitions and conclusions for unital associative rings, including zero, opposite orientation, arrows and boundary tests. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2346_v1.md#argument) | Entire proof from character separation through the affine scheme, including the converse, examples and localization tests. |
| [Finding](#finding) | [Contract](../../tasks/Yin_T_A0009_v6.md#contract) | Base ring reconstruction, intrinsic recognition, exclusions of tautological data, functoriality and the maximal ring class with its boundary examples. |
