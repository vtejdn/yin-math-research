---
author: Yin
---

# Independent review of the scaling HNN separation obstruction

## Review arrangement and inputs

This review was performed for Yin at 2026-12-02T09:14 UTC by an agent outside the substantive development of [Yin_L_A0088_v1](../../ledger/Yin_L_A0088_v1.md).
The fixed ledger text and its necessary exact mathematical and source inputs were supplied.
No exploration draft, development dialogue, strategy summary or previous verdict about this example was supplied or consulted.
The reviewer had previously checked the cited general normal-form and tree interfaces, but independently checked every new application to the scaling HNN group.
The reviewer reported one scope-description defect, supplied no substantive repair and did not edit the ledger.
The present finding covers the current ledger text after the coordinating authoring agent corrected that description, as checked below.

The entire ledger was read, including the defining presentation, all three separation obstructions, the explicit linear image and the remaining-comparison boundary.
The normal-form and Bass--Serre inputs are the [DW13 v3 original](../../literature/pdf/DW13--arxiv-v3.pdf), Corollary 3.9 on p. 23, Example 3.12 and Remark 3.13 on pp. 24-25, and the vertex-coset tree action on p. 26.
Their actual previous inspections underlying the cited C377 v3 and v4 interfaces are reused only at those general-group scopes.
The compatible-ambient strong-Atiyah conclusions of those Claims are not applied to this example.
The level-three torsion and closure calculations are supplied by the corresponding exact sections of C377 v1.
No established positive group-class comparison beyond these necessary inputs was performed in this review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Separation-obstruction finding](#separation-obstruction-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Separation-obstruction finding](#separation-obstruction-finding) | [Complete L88](../../ledger/Yin_L_A0088_v1.md) | Entire current ledger, definitions, all mathematical arguments and the corrected linear-image description inspected on 2 December 2026. |
| [Separation-obstruction finding](#separation-obstruction-finding) | [Torsion and the mixed word](../../ledger/Yin_L_A0088_v1.md#torsion-freeness-and-an-explicit-nontrivial-word) | Injective edge maps and vertex inclusion, finite tree-action argument, commuting matrices and all three Britton exclusions proving w is nonidentity. |
| [Separation-obstruction finding](#separation-obstruction-finding) | [All finite images](../../ledger/Yin_L_A0088_v1.md#every-finite-image-kills-the-same-word) | The order argument, the root inside the cyclic subgroup, annihilation of the same w in every finite target and its extension to all residually finite targets. |
| [Separation-obstruction finding](#separation-obstruction-finding) | [Every pro-p image](../../ledger/Yin_L_A0088_v1.md#every-pro-p-image-already-kills-the-edge-generator) | Both prime cases, finite quotient separation in any pro-p target and failure of vertex-injective whole maps at every prime. |
| [Separation-obstruction finding](#separation-obstruction-finding) | [The explicit linear image](../../ledger/Yin_L_A0088_v1.md#a-torsion-free-linear-ambient-map-does-not-repair-the-missing-separation) | Matrix relation, faithful vertex map, determinant kernel, torsion-freeness, residual finiteness, failure of incident closure separation and the corrected scope description. |
| [Separation-obstruction finding](#separation-obstruction-finding) | [Conclusion and remaining comparison](../../ledger/Yin_L_A0088_v1.md#consequence-and-remaining-comparison) | Failure of residually finite homomorphic separation only, with no strong-Atiyah counterexample or completed positive-class comparison inferred. |
| [Separation-obstruction finding](#separation-obstruction-finding) | [General HNN normal-form interface](../../claims/Yin_C_A0377_v3.md#matching-both-possible-britton-pinches) | Only the cited arbitrary-group normal form and the orientation of its two pinches; the compatible-ambient embedding theorem is not a premise. |
| [Separation-obstruction finding](#separation-obstruction-finding) | [Canonical tree interface](../../claims/Yin_C_A0377_v4.md#the-specified-finite-index-kernel-is-free-of-finite-rank) | Only the cited Bass--Serre tree, conjugate vertex stabilizers and absence of inversion; no special finite-index kernel conclusion is applied to G_sc. |
| [Separation-obstruction finding](#separation-obstruction-finding) | [Congruence torsion calculation](../../claims/Yin_C_A0377_v1.md#free-groups-of-every-finite-rank-embed-in-a-fixed-three-adic-group) | The explicitly stated size-d level-three congruence-group torsion calculation, used in size three for V and the determinant kernel. |
| [Separation-obstruction finding](#separation-obstruction-finding) | [Actual congruence vertex and closure](../../claims/Yin_C_A0377_v1.md#the-original-congruence-double) | The faithful embedding of Gamma(3), powers of b and its one-parameter three-adic closure with intersection equal to the original cyclic subgroup. |
| [Separation-obstruction finding](#separation-obstruction-finding) | [General-prime theorem hypotheses](../../claims/Yin_C_A0377_v5.md#statement) | Comparison with its required vertex-injective whole map and incidence conditions only; the theorem is not applied to this HNN group. |

<a id="separation-obstruction-finding"></a>
## Finding: the stated separation obstruction is valid

No unresolved mathematical gap remains in the current ledger's stated failure comparison after the scope correction described below.
The group is torsion-free; its explicit nonidentity word \(w\) is killed by every homomorphism to a residually finite group; and every homomorphism to any pro-\(p\) group kills the nonidentity vertex element \(b\).
The explicit torsion-free linear image is correctly shown to lose the relevant edge separation.
None of these conclusions settles strong Atiyah for this group.

### The group and the nonidentity mixed word

Both \(b\) and \(c\) lie in the stated congruence subgroup \(V\).
The formula \(b^m=I+3mE_{12}\) proves that \(b\) has infinite order, so the two edge maps from \(\mathbb Z\), with images generated by \(b\) and \(b^2\), are injective.
The general HNN vertex-injection theorem therefore embeds the original \(V\) in \(G_{\mathrm{sc}}\).

The level-three congruence group in size three is torsion-free, hence so is \(V\).
The canonical tree action has no inversion and has vertex stabilizers conjugate to \(V\).
For a finite-order element, the convex hull of a finite cyclic orbit is a finite invariant subtree.
Its center is preserved; if the center is an edge, no inversion permits an exchange of its endpoints.
Thus the element fixes a vertex, lies in a conjugate of \(V\), and is trivial.
This checks the torsion-free argument for the whole HNN group.

The products \(E_{12}E_{13}\) and \(E_{13}E_{12}\) both vanish, so \(b\) and \(c\) commute.
The nonzero \(13\)-entry excludes \(c\) from \(\langle b\rangle\).
The formula for powers of \(b\) excludes both \(b\) and \(b^{-1}\) from \(\langle b^2\rangle\).
For the relation \(t^{-1}bt=b^2\), the negative-positive pinch subgroup is \(\langle b\rangle\), and the positive-negative pinch subgroup is \(\langle b^2\rangle\).
In the displayed word \(w=tbt^{-1}ctb^{-1}t^{-1}c^{-1}\), the three opposite-sign pairs have coefficients \(b,c,b^{-1}\), in precisely that order.
Each is outside its corresponding pinch subgroup.
The nonempty word is therefore Britton-reduced and nonidentity.
Commutativity of \(b,c\) in the vertex supplies no additional relation that would erase this reduced mixed word.

### The same word is killed by every finite or residually finite target

In any finite image, conjugacy of \(\beta\) and \(\beta^2\) forces the order \(n\) of \(\beta\) to be odd.
It follows that \(\langle\beta^2\rangle=\langle\beta\rangle\), and the displayed conjugacy relation makes \(s\) normalize that cyclic subgroup.
The element \(s\beta s^{-1}\) belongs to that subgroup and has square
\(s\beta^2s^{-1}=\beta\).
Squaring is a bijection of a finite cyclic group of odd order, so this element is \(\beta^u\) for \(2u\equiv1\pmod n\).
The case \(n=1\) gives the same conclusion directly.

Because \(\gamma\) commutes with \(\beta\), it commutes with every such power and hence with \(s\beta s^{-1}\).
This proves that the image of the specified \(w\) is the identity for every homomorphism to every finite group.
The word used is fixed independently of the target or homomorphism.
Its already verified nontriviality proves non-residual-finiteness.

If a homomorphism to a residually finite target had nonidentity image of \(w\), a finite quotient of that target would detect it.
Composition would contradict the preceding finite-image calculation.
Thus every homomorphism to every residually finite target kills the same word.
This is the claimed obstruction to any family of whole-group residually finite image maps, including a tail-separating family.
It imposes no such conclusion on approximation maps that are not group homomorphisms from \(G_{\mathrm{sc}}\).

### All pro-p targets kill the vertex generator

For a finite two-group image, the odd-order conclusion forces \(\beta=1\).
For an odd prime \(p\), suppose \(\beta\) has order \(p^k\) with \(k>0\), and \(s\) has order \(p^a\).
Iterating the conjugacy relation \(p^a\) times gives \(\beta^{2^{p^a}}=\beta\).
Hence \(2^{p^a}\equiv1\pmod p\).
The order of \(2\) in \(\mathbb F_p^\times\) would divide both \(p^a\) and \(p-1\), so would be one, contradicting \(2\not\equiv1\pmod p\).
This also handles \(a=0\).
Thus every finite \(p\)-group image kills \(b\), at every prime.

Finite continuous \(p\)-group quotients separate points of any pro-\(p\) target.
Composing an arbitrary homomorphism from the discrete source with each of them gives one of the finite images just treated.
Its image of \(b\) must therefore be the identity in the target.
No continuity requirement on the source homomorphism is needed.
Since \(b\ne1\) in the embedded vertex, a whole map to such a target cannot be injective on that vertex.
This checks the precise incompatibility with the whole-map hypothesis of C377 v5.

### The actual linear image and its lost incidence condition

For \(d=\operatorname{diag}(1,2,1)\), direct matrix conjugation gives
\(d^{-1}bd=I+6E_{12}=b^2\).
Consequently the vertex inclusion and \(t\mapsto d\) define the stated whole homomorphism into \(P=\langle V,d\rangle\), with a faithful restriction to the original vertex.

The matrix entries of \(P\) lie in \(\mathbb Z[1/2]\subset\mathbb Z_3\), and its determinants are powers of the three-adic unit \(2\).
Thus reduction modulo \(3^l\) gives group homomorphisms into finite invertible matrix groups.
The determinant equals \(2^j\), where \(j\) is the total exponent of \(d\) in a word.
In the determinant kernel this exponent is zero.
Reduction modulo three sends every vertex factor to the identity and the remaining product to \(\bar d^j=I\).
Hence the actual kernel \(N\) lies in \(I+3M_3(\mathbb Z_3)\) and is torsion-free.
A finite-order element of \(P\) has determinant one, because the group of powers of \(2\) is torsion-free, and then lies in \(N\).
This proves torsion-freeness of \(P\).

The reductions modulo \(3^l\) separate distinct actual matrices, since \(\mathbb Z[1/2]\) embeds faithfully in \(\mathbb Z_3\).
Thus \(P\) is residually finite.
It kills \(w\) by the earlier general result, and the separate direct calculation
\(dbd^{-1}=I+\tfrac32E_{12}\) commuting with \(c\) confirms that image.

The displayed one-parameter closures are the closures in the three-adic matrix ambient group.
They agree for \(\langle b\rangle\) and \(\langle b^2\rangle\), because \(2\mathbb Z\) and \(\mathbb Z\) are both dense in \(\mathbb Z_3\).
Intersection with the integer congruence vertex gives exactly \(\langle b\rangle\).
Thus the second incident subgroup \(\langle b^2\rangle\) is not relatively closed in that vertex for these quotients.
At every level, the order of the image of \(b\) is a power of three, so squaring is bijective on its cyclic subgroup and its image lies in the image of \(\langle b^2\rangle\).
The original nonedge label \(b\) therefore loses exactly the exclusion needed for a positive-negative pair in \(w\).
The failure is identified at an actual normal-form interface, rather than inferred only from a change of ambient vocabulary.

### Scope correction and remaining limits

Initial inspection found that the earlier extension-class wording could assert that the determinant kernel itself was analytic, whereas the proof established only its embedding in a torsion-free analytic pro-three group.
That inference was unjustified: with the inherited three-adic topology, \(N\) is countable and contains the nonidentity sequence \(b^{3^r}\) converging to the identity, so it is not itself a \(p\)-adic analytic manifold.
The coordinating authoring agent replaced the sentence by a statement about this particular torsion-free linear image and explicitly disclaimed analyticity of \(N\).
The corrected paragraph and its consequences were then read and checked.
They use only the proved embedding of \(N\), the proved residual finiteness of \(P\), and the demonstrated failure of the edge exclusion.
No unresolved extension-class assertion remains in the current text.

The accepted DW13 inputs are used only for general HNN normal forms, vertex injections and the canonical tree action.
Their existing inspection limits remain unchanged, and the finite-orbit fixed-vertex deduction and all calculations for this example were independently checked here.
The positive compatible-ambient theorems are not invoked outside their hypotheses.

This review establishes the failure comparison and its exact limits.
It provides neither a strong-Atiyah counterexample nor a zero-divisor counterexample, and it does not determine whether another established positive group-class theorem already covers this group.
That comparison remains unperformed by this review and is correctly left outstanding in the ledger.
The source and proof checks here make no Claim assessment or Task-completion adoption.
No structural check, numerical computation or proof-assistant run supplies the mathematical verdict.
