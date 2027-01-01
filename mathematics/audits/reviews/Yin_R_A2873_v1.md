---
author: Yin
---

# Review of support descent and the free product obstruction in C2884 v1

## Finding

At 2027-01-01T06:13 UTC I independently reviewed the full [statement](../../claims/Yin_C_A2884_v1.md#statement) and [argument](../../claims/Yin_C_A2884_v1.md#argument) for Yin.
I was an isolated agent with no role in developing the proof.
I received the fixed claim, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the mathematical inputs identified below, without prior findings, development discussion or author defenses.
I found the argument sufficient for the stated necessary condition and exclusions.
The determinant questions in the contract remain open under this argument.

### Compression and the quantifier over labels

The [placements in C2882 v1](../../claims/Yin_C_A2882_v1.md#setup) give the same common kernel on the first fifteen coordinates as in [C2532 v2, (2) and (3)](../../claims/Yin_C_A2532_v2.md#intersecting-the-three-eigenspaces).
The two entries of \(D(a)u_*\) are nonzero and \(a>4\), so the upper spectral bound forces both remaining top equations after the first one.
The isometry \(W\) has real group-ring entries and maps \(K_G\) onto that eigenspace.
Commutation with \(C\) therefore permits inserting \(WW^*\) between the two occurrences of \(T_0\) on \(WK_G\), giving the asserted negative scalar square.

For each nonzero component of \(Mf\) outside \(E\), with \(f\in K_D\), choose a **support label** \(g\) from its double coset.
The component on \(Dgv\) is in the kernel because the equations preserve right cosets.
Right multiplication by \(v^{-1}g^{-1}\) takes the contribution of every label \(ugw\) there into \(D\cap ugDg^{-1}=uL_g\).
There are finitely many labels, and this translation preserves nonvanishing of the entire component even if some contributions cancel.
If no such component exists, boundedness and right translation through \(E\) give invariance of \(K_E\).
Compression to \(E\) then agrees there with deletion of all outside labels, including on the second application.

The [rank comparison](../../claims/Yin_C_A2532_v2.md#a-rank-comparison-independent-of-the-embeddings) uses only commutation within each row.
The four diagonal blocks of rank \(\delta\) in the triangular matrix give \(4\delta\le 3\) by successive kernel projections.
Coset decomposition preserves the two stack ranks with the stipulated trace, so integrality over \(E\) forces equality and odd nullity of \(P\).
The distinct roots of the scalar square split this kernel by bounded polynomial projections.
The addition map from the external sum is invertible onto the kernel, so its polar decomposition gives dimension additivity without orthogonality.
Conjugation preserves trace and exchanges the summands, making each stacked complex nullity half an odd integer.
This contradicts integral ranks, including when there are no outside labels.

### Localization and bounded syllable length

For an amenable \(L\), the finitely many input cosets and all incident output cosets give a finite rectangular system over \(\mathbb CL\).
The coefficient \((x_i')^{-1}t x_j\) acts by left translation, so at least one right coset of the finitely generated coefficient subgroup carries a nonzero kernel component.
This subgroup is amenable and [C1 v2, (3)](../../claims/Yin_C_A0001_v2.md#rational-kernel-localization) gives a nonzero finite vector there.
Reinsertion satisfies every output equation because the incident list was exhaustive.

For bounded syllable length a maximum is attained even with infinite support.
Multiplication of a maximal word on the left by any nonidentity element of the chosen other factor increases length, also when the maximum is zero.
On that right coset the placed equation would kill a single coefficient, contrary to the identity augmentation of [the top equations](../../claims/Yin_C_A2532_v2.md#a-positive-matrix-with-a-prescribed-kernel).
Repeated placements do not affect this test.
Finite unions of translates preserve bounded length, so the same witness \(g\) must give both unbounded length and nonamenability.

### Integral ranks and the example

The [lifted presentation in C560 v1](../../claims/Yin_C_A0560_v1.md#a-relator-matrix-with-unimodular-augmentation) and [Mil75, Lemma 3.1 and quotient](../literature/Mil75/Yin_U001.md#lifted-triangle-presentation) give the torsion-free lift with infinite cyclic central kernel.
In the quotient the third rotation is \((\bar\gamma_1\bar\gamma_2)^{-1}=\bar\gamma_2^{-1}\bar\gamma_1=ba\), as the first is an involution.
Thus the indicated generators give the required orders and cone cycles.
I checked the permutation cycles and modular matrix products by direct evaluation using inline arithmetic.
In degree 28 the transpositions connect the triple orbits and the singleton, and \(ba\) has the four displayed seven-cycles.
Modulo 29 the three powers are \(-I\), and the displayed word has rows \((3,19),(19,24)\).
Its nontrivial projective translation has a unique fixed point moved by \(B\), since the latter's eigenvalues would need order six in a group of order 28.
The 29-cycle then gives double transitivity.
The involution fixes one pair pointwise and interchanges fourteen others, while the odd orders fix zero and one pairs respectively.
Capping the lifted boundary cycles adds their number to \(-n\), giving Euler characteristics \(0,-2\).

Both stabilizers have finite index in the cocompact oriented triangle group, so [C1170 v1, (1)](../../claims/Yin_C_A1170_v1.md#geometry-of-the-parameter) applies with the computed genera and cone orders.
The positive genera allow the cyclic cover, where each eliminated handle generator is recovered in finitely many steps from level zero.
Only independent cone powers remain.
The lifted powers and centrality suffice by reduced words and infinite central order, so the rational character detects every nontrivial central intersection.
Its image on a finitely generated subgroup is cyclic.
With trivial central intersection the subgroup embeds torsion-freely in the free product, acts freely on the described tree and is free.
Projection to the cyclic quotient and then the factor projections for direct powers justify local indicability in both uses.

Consequently [C399 v3, conclusion 1](../../claims/Yin_C_A0399_v3.md#conclusions) applies with trivial kernel.
By [C399 v4, (4)](../../claims/Yin_C_A0399_v4.md#the-two-operations) each rank in \(\Gamma^6\) becomes integral after multiplication by either \(28^6\) or \(435^6\).
Their gcd is one, with no normality requirement.
In [C1026 v1, (2)](../../claims/Yin_C_A1026_v1.md#free-products) the field enlargement leaves \(\mathbb C\) unchanged, so the free product has integral ranks.
Finally, in \(J*J\) a shortest outside representative has end syllables outside the corresponding \(D_i\).
An adjacent \(D_i\)-syllable cannot cancel such an end, and a syllable from the other factor separates the two ends even for a representative of length one.
Applying this to the inverse double coset gives the asserted conjugate containment.

The cited inputs suffice at the interfaces checked.
I used the specified group identification in the placement data and checked the rotation convention from C560 and Mil75, without separately inspecting C2013.
I treated the supplied results as inputs and did not re-audit their full proofs or the original literature.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2884 v1 statement](../../claims/Yin_C_A2884_v1.md#statement) | All hypotheses, the existential support condition, both intersection restrictions and the canonical example. |
| [Finding](#finding) | [C2884 v1 argument](../../claims/Yin_C_A2884_v1.md#argument) | Entire proof including the compression, localization, both covers, integral ranks, free product normal forms and cited interfaces. |
