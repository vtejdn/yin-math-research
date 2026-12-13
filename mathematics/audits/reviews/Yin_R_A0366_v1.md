---
author: Yin
---

# Independent review of formal vertex localization and the cyclic denominators

## Formal vertex localization

At 2026-12-13T02:32 UTC I completed the independent mathematical inspection for Yin of the [working-tree candidate dated 2026-12-13T02:29](../../claims/Yin_C_A0424_v1.md#decision-formal-vertex-localization).
I received the fixed candidate, the review assignment and the human objective.
I had no role in proof development or repair and saw no drafts, development discussions, proposer defenses or previous verdict on this candidate.
I reconstructed the argument from the candidate and its inputs and reported my initial finding before consulting the earlier fixed reviews of the inputs.

The [argument](../../claims/Yin_C_A0424_v1.md#argument) establishes the entire [statement](../../claims/Yin_C_A0424_v1.md#statement).
I found no unresolved mathematical dependency.
The exclusion of odd solutions applies to the formal localization at the cyclic denominators in the arithmetic family.
It leaves open the equation with all vertex matrices and the [unrestricted Atiyah question](../../tasks/Yin_T_A0001_v1.md#contract).

### The map out of the cokernel

For both thick inclusions the quotient followed by idempotent completion gives an exact sequence of small stable categories.
I checked [Blumberg, Gepner and Tabuada, arXiv:1001.2282v4, Propositions 5.13–5.15](../../literature/pdf/BGT13--arxiv-v4.pdf#page=35), [Definition 8.1 and pp. 52–53](../../literature/pdf/BGT13--arxiv-v4.pdf#page=52) and [Theorem 9.8](../../literature/pdf/BGT13--arxiv-v4.pdf#page=58).
Nonconnective \(K\)-theory therefore gives natural connecting maps and exactness at the two terms used in the proof.
For \(K_0\) the alternating sum on bounded complexes of finite projectives is additive on cones and vanishes on acyclic complexes by splitting backwards from the last term.
Filtering by terms gives the inverse to the map from projective classes.
This calculation with finitely generated projective left modules works over arbitrary rings, as it uses no commutativity.
Compare the commutative formulation in [Stacks, Tag 0AFY](https://stacks.math.columbia.edu/tag/0AFY).

Write \(L=P_\Phi\).
In the homotopy category of \(\mathcal Q\), maps of copies of \(qP\) implement the matrix inversions, with the opposite endomorphism ring required for left rows.
The resulting \(L\)-action by right multiplications gives an additive assignment on finite free modules.
Idempotents split in this homotopy category, and isomorphic splittings represent the same class.
All exact sequences of projectives split, so this suffices for a homomorphism \(j:K_0(L)\to K_0(\mathcal Q)\).
Extension on perfect complexes factors through the quotient and its completion and gives a homomorphism \(b\) in the reverse direction.
On the free generator, the composite induces the identity on the coefficient ring by uniqueness of the extension to \(L\).
This yields \(bj=1\) on projective classes as well.
For scalar extension \(i_*\) from \(P\), the same matrix and summand calculation gives \(ji_*=q_*\).
Thus \(\partial j(x)=0\) exactly when \(j(x)=q_*(y)\), which forces \(x=i_*(y)\) by applying \(b\).
This proves (2), including empty inversion sets and zero targets, without a ring embedding or stable flatness.
Transport of the free generator and its endomorphisms gives the same construction under an automorphism preserving \(\Phi\), hence equivariance.

For a left hereditary \(P\), every differential image is finitely generated projective.
The split projections onto the images exhibit the kernels as finite projectives.
In these coordinates the complex is the finite sum of shifted resolutions of its cohomologies, including zero cohomologies.
Every thick subcategory therefore contains the ordinary truncations of its objects.
It is idempotent complete and the restricted \(t\)-structure is bounded.
The identity functor meets both hypotheses of [Burklund and Levy, arXiv:2112.14723v1, Theorem 1.3](../../literature/pdf/BL23--arxiv-v1.pdf#page=2), giving the required \(K_{-1}\) vanishing and surjectivity.

### The crossed product and parity

I checked [C407](../../claims/Yin_C_A0407_v1.md#decision-reviewed-simultaneous-localization) with [R349](Yin_R_A0349_v1.md#simultaneous-localization) and [C399 v4](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) with [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations).
Subdivision retains trivial tuple stabilizers by the finite permutation action on endpoints and torsion-freeness.
These results supply the one-coordinate hereditary graph ring \(A\), the universal localization from \(R_0\) to \(A\) and to \(D_K\), and the unit isomorphism \(K_0(A)\to K_0(D_K)\).
They require no local finiteness for this step.
Inverting both lists successively gives \(U_0\) by the universal property.
The multiplication and first Tor assertions of [Neeman and Ranicki, Corollary 3.27](../literature/NR01/Yin_U001.md#first-tor-vanishing) apply even to a noninjective universal localization.
Multiplication identifies \(L\otimes_P-\) on \(L\)-modules with the identity, and the first Tor vanishes on free \(L\)-modules by direct sums.
The kernel inclusion in a free presentation remains injective, so the first Tor vanishes on the quotient.
Extending a length-one projective resolution proves heredity on the relevant side.
The opposite argument gives the other side.
This matches [Bergman and Dicks, (0), p. 293 and Theorem 3.3, p. 314](https://msp.org/pjm/1978/79-2/pjm-v79-n2-p02-s.pdf), whose semisimple Artinian base in Theorem 3.3 can be taken to be \(\mathbb C\).
By (2) the map from \(K_0(A)\) to \(K_0(U_0)\) is surjective, and its composite to \(K_0(D_K)\) is the unit isomorphism.

Conjugation permutes the two vertex lists, so uniqueness extends \(\alpha\), \(\alpha^2=\operatorname{Ad}_h\) and \(\alpha(h)=h\).
The crossed product on the two free summands then satisfies exactly the localization property of \(U\).
In the averaging of a \(U_0\)-linear section the second conjugation acts by \(h\) on both modules, recovering the section.
This proves projectivity over \(U\) for modules projective on restriction.
Since free \(U\)-modules restrict to free \(U_0\)-modules, applying this to their submodules on each side proves heredity.
The same uniqueness extends maps inverting all the indicated \(R_0\)-matrices to \(D_K\) compatibly with the outside unit.
The actual coset decomposition therefore identifies this further localization with \(D_G\), giving the second surjection by (2).

The regular module of the single matrix block \(D_G\) has restricted dimension two and splits into \(d(G)\) isomorphic simple summands.
Multiplication identifies \(D_K\otimes_{U_0}U\) with \(D_G\) on the two coset bases.
Consequently the restricted dimensions of projectives generate \((2/d(G))\mathbb Z\).
For \(d(G)=2\) at least one actual projective has odd restricted dimension, since differences of even dimensions remain even.
Equality with a free class on restriction gives stable freeness by adjoining a common summand and its complement.
Increasing the added rank to an even integer realizes the stabilization by a free \(U\)-module.
On free rows the squared action is \(v\mapsto hvh^{-1}\alpha(X)X\), so the equation has precisely the order and square in (1).
Conversely it defines the action, averaging proves projectivity and odd dimension excludes \(d(G)=1\).
This proves existence in the formal ring without lifting a prescribed solution in its image.

For the trace I used [Ope26g, Corollary 1.2(i)](../literature/Ope26g/Yin_U001.md#ope26g-u001) in the 24 September 2026 edition with the [independent support review](Yin_R_A0308_v1.md#support-theorem) and the [self-reviewed consequence](Yin_R_A0308_v1.md#torsion-free-consequences).
Torsion-freeness leaves only the identity coefficient in the class trace, so the unnormalized trace equals the integral rank after augmentation.
The involution interchanges the module sides and preserves this real value.
Coset restriction multiplies the dimension by two, hence parity passes to the cokernel and is onto when \(d(G)=2\).
In coset coordinates induction after restriction sends \((p,q)\) to \((p+tq,p-tq)\) in the original and twisted modules.
This is invertible, and the induced class is a multiple of the free class by the calculation for \(U_0\).
Thus the twist acts by negation on the cokernel and its image in (2).

### Cyclic denominators

I used [C410](../../claims/Yin_C_A0410_v1.md#decision-reviewed-tree-exchange-family) with [R352](Yin_R_A0352_v1.md#tree-exchange-family) for every stipulated prime power and norm label.
In the notation of C410, conjugation by the projective class of \(Z\) fixes \(L\) and negates \(F\), realizing \(\beta^2\).
Its order two separates the extra coset from \(\Gamma\), giving the claimed embedding on restriction to \(K\).
In positive characteristic a repeated eigenvalue would give finite projective order, as would a root of unity for the eigenvalue ratio.
Every nonidentity element thus determines its diagonal centralizer in \(K\) uniquely from its two eigenlines.
An interchange has projective order two and cannot occur in \(K\).
This proves self-normalization and the trivial intersection of distinct centralizers.
Squaring a nonidentity member of \(J_C\cap zJ_{C'}z^{-1}\) gives a nonidentity member of \(C\cap zC'z^{-1}\).
Equality of the centralizers forces the same representative and the identity double coset.

After subdivision a nontrivial vertex element must translate on the other tree.
The translates of a minimum displacement path concatenate without backtracking, and the displacement off the line increases by twice the distance to the line.
This agrees with [Wilton, Lemma 2.2](https://www.dpmms.cam.ac.uk/~hjrw2/Talks/trees.pdf#page=2) since absence of inversions rules out interior fixed points without fixed vertices.
The centralizer acts by shifts, since a reflection reverses a nonzero translation.
The shift kernel acts freely on the other tree by tuple freeness.
If nontrivial it injects into the integer shifts on the axis of any of its nonidentity members by commutativity and freeness.
The original shift image is nonzero and cyclic, so lifting a generator gives rank one or two for \(C\).

Every listed scalar denominator is nonzero in its cyclic Laurent ring.
Factorization and the adjugate invert all full matrices there, since elements commuting with a unit also commute with its inverse.
Each product over \(J_C/C\) is nonzero, invariant, divisible by the original element and still in \(\Xi_C\).
The Laurent coefficient ring is Noetherian by the leading coefficient argument, also covered by [Stacks, Tag 00FN](https://stacks.math.columbia.edu/tag/00FN).
Finiteness on the left gives the ascending chain condition for left ideals of the group ring.
The tensor resolution is exact over the field, and untwisting the diagonal action makes its terms free even for arbitrary vector spaces.
Induction preserves projective resolutions, and the averaged section splits the induced restriction since \([J_C:C]\le 2\).
Thus projective dimension is at most two and finite modules have finite projective resolutions with finite terms.
Truncations stay perfect, and products of the central annihilators handle extensions and the finitely many cohomology groups.

Right freeness over the Laurent ring makes each scalar cone a cokernel, annihilated by its central product.
Conversely the composition triangles give every central product cone on the free generator.
Taking the cofiber of central multiplication is exact on perfect complexes.
On a module killed by that product it splits as the module and its suspension.
These summands and the truncation triangles prove generation in both ranks.

Induction preserves perfect objects and takes the generating cones to the required cones up to conjugacy.
In the double coset calculation every other summand is free because the two group coordinates are unique.
A central product killing the source acts injectively on the entire free part by left freeness over the Laurent domain.
The identity summand gives the induction adjunction unit, hence the induced Hom map is bijective.
Negative Ext vanishes for modules, so the mapping spaces are discrete and this proves full faithfulness on the source heart.
The finite-support sum is idempotent complete with bounded componentwise truncations.
Shifts already belong to the image up to shifting the input, so generation uses finite colimits and retracts as in [Section 3, Definition 3.4 and Remark 3.7](../../literature/pdf/BL23--arxiv-v1.pdf#page=8) and the [published Theorem 1.3](https://link.springer.com/article/10.1007/s00029-023-00833-2).
This proves (3) by Theorem 1.3 and (2).
An odd solution would now give a projective over the cyclic localization with actual dimension \(n/2\), contradicting the integral trace on all classes from \(R\).
The second localization sequence injects \(K_{-1}(\mathcal T)\) into \(K_{-1}(\mathcal V)\) equivariantly since both lists are fixed by the twist.
The parity quotient belongs to the indicated subgroup, with no assertion of an element of order two in the ambient group.

### Both flatness tests and the scalar sign

For every outside \(g\), exchange conjugates the components of \(g^2\), so both translate by tuple freeness and torsion-freeness.
On their axes each moved vertex pair has the same displacement pair.
After moving to finitely many orbit representatives, local finiteness bounds the possible endpoints and freeness determines the conjugate from its endpoint.
Equal representative and conjugate identify a centralizer orbit.
Its translation action is faithful and has finitely many orbits on the original integer grid, hence its image has finite index in \(\mathbb Z^2\).
This yields \(a\) and \(b\) translating independently, interchanged by \(g\) because \(a\) commutes with \(g^2\).
At odd finite index an outside \(g\) still exists and common positive powers put both translations in the subgroup, without normality.

Right translation by \(b\) has infinite orbits on \(G/\langle a\rangle\), so \(u\) is injective on finite support.
Applying Hom to the stated free resolution gives the vector space quotient by \((a-1)R+R(a-1)\).
Augmentation detects the class of \(g\).
Postcomposition sends it to \(g(b-1)=(a-1)g\), while the lifting of precomposition gives \((b-1)g=g(a-1)\).
Thus this nonzero class in \(eWe\) dies on both sides.
Postcomposition is injective on \(eE\) since \(u\) is injective.
For precomposition on \(Ee\), a kernel vector gives a map determined by a common \(a,b\)-fixed vector of \(N\).
Every summand is induced from a vertex group, and its nonempty finite support would give a finite orbit in the disjoint union of the trees, impossible in either direction.
This proves injectivity also on \(Ee\) for every indicated finite sum containing \(M\).
Tensoring gives the two failures of injectivity on \(eW\) and \(We\), so the corresponding cokernels exhibit nonzero first Tor.
The matrix presentations are injective before and after induction, hence \(N\) has projective dimension at most one.
The negative truncation is consequently \(W[-1]\) in homotopy grading, putting that Tor in degree zero.
This violates the right-module hypothesis of [Theorem 1.1](../../literature/pdf/BL23--arxiv-v1.pdf#page=1) for either endomorphism convention.
Failure of a sufficient condition gives no nonvanishing conclusion.

I checked [C36](../../claims/Yin_C_A0036_v1.md#decision-prime-index-witness) with [R67](Yin_R_A0067_v1.md#whole-argument-finding) at index two with \(d(K)=1\).
In the failure case both odd components of the involution are nonzero by the degree-zero equation and are units by the division property for \(\Gamma_0\).
If \(AB=BA\), their product is \(1/2\), forcing \(A^4=-1/4\).
The central polynomial splits over \(\mathbb C\), so \(A^2\in D_K\) would be scalar, contrary to its nonzero degree-two component.
Since \(A^2=-B^2\) commutes with \(B\), conjugating \(AB-BA\) by \(A\) negates it.
Writing \(A=d g\) with \(d\in D_{\Gamma_0}^\times\) removes the inner conjugation on abelianization.
But the independent translations already give \(w=ab^{-1}\) of infinite order inverted by \(g\), so \(w-w^{-1}\) supplies this reversal unconditionally as in [C129](../../claims/Yin_C_A0129_v1.md#a-torsion-free-calibration-for-multiplicative-commutators).
This says nothing about a solution of the norm equation or invertibility of that difference in \(S\).

### Source coverage and limits

I found the source coverage adequate for these uses.
I checked the cited Blumberg–Gepner–Tabuada and Burklund–Levy passages and the Bergman–Dicks statements at statement and applicability depth.
I used the existing source evidence for first Tor and the September preprint and the identified fixed findings for unchanged project inputs only.
I did not re-audit the external proofs or establish priority.
Same-direction vertex stabilizers are commensurable by finiteness of the spheres in these locally finite trees.
The double coset argument therefore gives no corresponding fully faithful heart for general vertex groups or their images after quotienting.
No conclusion about the remaining negative group or either denominator follows beyond the conditional obstruction.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Formal vertex localization](#formal-vertex-localization) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Formal vertex localization](#formal-vertex-localization) | [Statement](../../claims/Yin_C_A0424_v1.md#statement) | All rings and inversion sets, tree hypotheses, arithmetic family, both flatness tests and sign conclusions. |
| [Formal vertex localization](#formal-vertex-localization) | [Argument](../../claims/Yin_C_A0424_v1.md#argument) | Entire proof of (1)–(4), both localization sequences, induction, finite sums containing the specified module, scalar calculation and limits. |
| [Formal vertex localization](#formal-vertex-localization) | [Simultaneous localization](../../claims/Yin_C_A0407_v1.md#decision-reviewed-simultaneous-localization) | Graph ring, one-coordinate and division localizations, averaging, stabilization and restricted ranks. |
| [Formal vertex localization](#formal-vertex-localization) | [Arithmetic family](../../claims/Yin_C_A0410_v1.md#decision-reviewed-tree-exchange-family) | All parameters, quaternion splitting, action, torsion, finite quotient and odd indices. |
| [Formal vertex localization](#formal-vertex-localization) | [Group denominators](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Product actions, coset decompositions, single block, subgroup and unnormalized trace formulas. |
| [Formal vertex localization](#formal-vertex-localization) | [First Tor](../literature/NR01/Yin_U001.md#first-tor-vanishing) | Corollary 3.27 without injectivity for two-sided matrix localization. |
| [Formal vertex localization](#formal-vertex-localization) | [Integral traces](../literature/Ope26g/Yin_U001.md#ope26g-u001) | Theorem 1.1 and Corollary 1.2(i) for algebraic idempotents of torsion-free groups. |
| [Formal vertex localization](#formal-vertex-localization) | [Prime-index criterion](../../claims/Yin_C_A0036_v1.md#decision-prime-index-witness) | Homogeneous involution from a failure over an index-two integral subgroup. |
| [Formal vertex localization](#formal-vertex-localization) | [Localization](../../literature/pdf/BGT13--arxiv-v4.pdf#page=35) | Propositions 5.13–5.15, Definition 8.1, pp. 52–53 and Theorem 9.8 for both exact sequences. |
| [Formal vertex localization](#formal-vertex-localization) | [Bounded t-structures](../../literature/pdf/BL23--arxiv-v1.pdf#page=2) | Theorem 1.3 and generation in Section 3, applied to the identity and (4). |
| [Formal vertex localization](#formal-vertex-localization) | [Tor amplitude](../../literature/pdf/BL23--arxiv-v1.pdf#page=1) | Theorem 1.1, second hypothesis in the two conventions. |
| [Formal vertex localization](#formal-vertex-localization) | [Heredity](../literature/BD78/readme.md#yin-edition) | Published (0) and Theorem 3.3 for two-sided localization, also proved using first Tor. |
| [Formal vertex localization](#formal-vertex-localization) | [Klein bottle](../../claims/Yin_C_A0129_v1.md#a-torsion-free-calibration-for-multiplicative-commutators) | Comparison for the unconditional sign reversal only. |
