---
author: Yin
---

# Independent review of products of vertex localizations

## Finding

At 2026-12-15T18:15 UTC I reviewed the [statement](../../claims/Yin_C_A0664_v1.md#statement) and [whole argument](../../claims/Yin_C_A0664_v1.md#argument) of C664 v1 for Yin at Git blob `b2e1e7333456bba8521c772ba43cf68467911cb6`.
I was a separate agent with no role in development or repair.
I received the fixed input, the scope and the applicable rules in isolation from development discussions, drafts and defenses.
I formed and reported my initial mathematical findings before reading the earlier independent reviews of the inputs.
I then checked their bindings and reused the unchanged arguments only at the scopes specified below.

The proof establishes all the stated conclusions, including the distinction between the formal localization on arbitrary trees and its identification with the actual ring under local finiteness.
I found no unresolved mathematical dependency.
The [A0005 contract](../../tasks/Yin_T_A0005_v1.md#contract) uses the same complex group rings, left regular representations and group traces with unnormalized matrix trace.
The surjection on projective classes comes from the second inclusion in (12).
The proof leaves surjectivity of \(K_0(\mathbb CG)\to K_0(\Lambda)\) open and does not decide the unrestricted denominator question.
This review covers the Claim only.

### Arbitrary trees and the two changes of rings

For \(r\) midpoint coordinates the subgroup fixing the endpoints individually has index at most \(2^r\) in the tuple stabilizer and lies in an original tuple stabilizer.
After subdivision the bound thus passes to all subgroups and, on dropping a tree, to its vertex and edge stabilizers acting on the remaining trees.
The [tree presentation in C399 v2](../../claims/Yin_C_A0399_v2.md#inputs-and-the-induction) applies without faithfulness or a finite quotient graph.
I checked [Diekert and Weiß, arXiv v3, Theorem 3.19, p. 30](../../literature/pdf/DW13--arxiv-v3.pdf#page=30) for this use of Bass–Serre theory.
The one-vertex case is allowed, and at zero factors the group is finite.

I checked [C399 v4](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) with [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations) and [C398 v1](../../claims/Yin_C_A0398_v1.md#decision-reviewed-graph-localization) with [R340](Yin_R_A0340_v1.md#whole-finding).
The tree induction of C399 puts every subgroup in its hierarchy with finite denominator, giving semisimple Artinian regular closures equal to the division closures and agreement at each incidence.
Its subgroup support assertion supplies (H) of C398.
By [matrix regularity](../literature/JZ19/Yin_U001.md#regular-closure-definitions), an ambient inverse of a square matrix over such a closure is already its relative inverse there.
Thus the localization lists agree with those required in the composite localization of C398.
The extensions on the vertex groups agree on each edge closure after conjugation since they agree on the group algebra and the edge localization is epic by induction.
Translated vertices impose the same conditions by conjugation.
This identifies the intermediate ring with the actual \(A\) and gives the asserted universal property for \(D_J\).

I checked the use of [C398 (8)](../../claims/Yin_C_A0398_v1.md#a-flat-resolution-for-graph-rings) before and after extension of the coefficients.
The retraction uses only the incidence relations and finite paths in the spanning tree.
The quotient is free on either side, so both versions split separately as left and right module sequences.
For \(A\), induction from semisimple Artinian rings gives projective terms on either side, as in [C657](../../claims/Yin_C_A0657_v1.md#vertex-and-graph-localizations) and [R607](Yin_R_A0607_v1.md#finding).
This argument only needs semisimplicity at the vertices and edges.

For \(\mathbb CJ\), a free resolution over the stabilizer ring induces an exact free resolution since the group ring is free over it.
At an edge the first restriction is along incidence 1 and induction is along incidence 2.
The induction hypothesis (9) for the corresponding stabilizer therefore kills positive Tor on every induced term, including for arbitrary direct sums.
The balancing isomorphisms preserve the two terms \(v\otimes t_e w\) and \(v t_e\otimes w\) with their signs.
The cokernel and kernel compute degrees zero and one over both rings, and all higher groups vanish.
In degree zero this is precisely the natural balancing map.
Taking \(A\) on both sides gives the first stable flatness assertion for the intermediate map.
Taking \(D_J\)-modules and using C398 (5) with the multiplication isomorphism for the localization gives (9), completing the induction.

For any nonempty collection of lists, inverting one first and the images of the others next has the same universal property as inverting their union.
The [heredity proof in C424](../../claims/Yin_C_A0424_v1.md#application-to-the-crossed-product), checked against [R366](Yin_R_A0366_v1.md#formal-vertex-localization), applies to the second map even if it has a kernel.
Indeed multiplication identifies scalar extension on target modules with the identity, so the inclusion of the kernel of a free target presentation stays injective.
First self-Tor vanishing and the exact sequence then give first Tor vanishing with any target module, allowing extension of length-one projective resolutions on either side.
Heredity of the source kills higher Tor, and the preceding comparison carries the self-tensor and self-Tor assertions back to \(R\).

### The obstruction in degree two

For \((A,D),(D,B),(D,D)\) multiplication identifies the tensor with \(D\) and every positive Tor vanishes by the comparisons above.
Thus \(D/A\) against \(D\) gives zero also in degree zero since the map \(A\otimes_R D\to D\otimes_R D\) is the identity under multiplication.
The sequence of \(B\subseteq D\) shifts \(\operatorname{Tor}_q^R(D/A,B)\) up one degree against \(D/B\) for \(q\ge0\).
In the sequence of \(A\subseteq D\) against \(B\), the map out of \(A\otimes_R B\) is multiplication into \(D\), with kernel \(\operatorname{Tor}_1^R(D/A,B)\).
The shift for positive degrees gives the second identity in (8).

The product of the tree chain resolutions over the field resolves the trivial module, as each augmented tree complex is exact and splits as a complex of vector spaces.
After tensoring with the given module, each cell orbit gives induction from its stabilizer by the stated diagonal action formula.
There are no orientation inversions and each cell stabilizer fixes an endpoint tuple, so averaging over this finite subgroup gives projectivity before induction.
This bounds global dimension by \(d\) even for infinitely many orbits.
At \(d=2\) it kills the groups in degrees \(q+2\) for \(q>0\), leaving the degree-two obstruction itself.

### Commensurated pairs

I compared [C436 (2)–(3)](../../claims/Yin_C_A0436_v1.md#the-two-rings-as-modules) and [its alternating product argument](../../claims/Yin_C_A0436_v1.md#passing-from-arbitrary-words-to-a-linear-span-of-two-factors) with [R378](Yin_R_A0378_v1.md#two-factors).
Their trivial-intersection hypothesis is unnecessary for the coset separation step.
For \(H\) commensurated, [the finite-index expansion](../../claims/Yin_C_A0399_v4.md#coset-matrices-and-finite-index) inside \(gHg^{-1}\), with adjoints for left coefficients, puts \(gD_Hg^{-1}\) in \(D_H R\).
This proves multiplicative closure and also gives equality of the rings for commensurable subgroups by expanding both over their intersection.
The [bounded multipliers](../literature/Lin00/Yin_U001.md#bounded-fractions-and-common-denominators) are units in the affiliated algebra, so separation on disjoint cosets gives (10) on both sides.

In (11) the left \(H\)-action on \(K/J\) has stabilizer \(L_g\) at \(gJ\), acting on the original coefficient by \(\ell\mapsto g^{-1}\ell g\).
The copy \(D_{J_g}\) implements exactly this action after conjugation.
Thus \(h\otimes d\mapsto h d g\) is balanced and bijective onto the orbit summand by choosing representatives of \(H/L_g\).
This is the left-module Mackey decomposition.
I checked [Nucinkis, pp. 26–27, Propositions 4.8–4.10](../../literature/pdf/Nuc18.pdf#page=26) with the [right-module corrections](../literature/Nuc18/Yin_U001.md#nuc18-u001).
Inverting representatives converts that convention to the one here, and the coset proof works directly over \(\mathbb C\).
Restricting the free resolution to \(\mathbb C L_g\) now computes (11), so (9) applies to \(D_H,D_{J_g}\) as right and left modules over \(D_{L_g}\).
The zero-degree change of balancing therefore preserves the actual multiplication map.

Clearing on the left in \(H\) and on the right in the original \(J\) separates different double cosets.
For bounded factors the two \(L^2\) approximations are valid because multiplication by the fixed factor is bounded on the trace Hilbert space at each step.
After undoing the multipliers within a single relation, \(vw=0\) gives \(pw=0\) by multiplying by the relative inverse of the row.
Here \(p=v^{[-1]}v\) belongs to the matrix ring over \(D_H\), and C399 v4 (3) puts \(q=s(\mathbb E_{L_g}(p))\) over \(D_{L_g}\).
Faithfulness on the positive compression gives \(p(1-q)=0\), hence \(v=vq\).
The two expectations of \(p\) agree because restricting its Fourier support from \(H\) to \(J_g\) retains exactly \(L_g\).
Choose a unit \(b\) in \(U_{J_g}\) making the column \(wb\) bounded.
Bimodularity gives \(\mathbb E_{L_g}(p)wb=0\), so the range of \(wb\) lies in the kernel of the positive matrix.
Consequently \(qwb=0\) and \(qw=0\).
Balancing \(q\) across the tensor kills the relation without requiring a single simple block.

In each component put \(F=D_{L_g}\), \(P=\mathbb CH F\) and \(Q=F\mathbb C J_g\).
The images from the two rings are \(D_H\otimes_F Q\) and \(P\otimes_F D_{J_g}\), since any intersection coefficient can be moved to the opposite leg.
Splitting \(P,Q\) on their respective sides over \(F\) gives intersection \(P\otimes_F Q\).
Its product with the final \(g\) belongs to \(R F R\).
Commensurability of \(J_g,J\) persists after intersection with \(H\), and the intersection of two commensurated subgroups is commensurated by the same finite-index argument.
This gives containment in \(A(H\cap J)\), with the reverse containment by inclusion.
The calculation also permits coincident subgroups and the trivial subgroup.

### Words, actual localizations and finite extensions

Finite spheres give finite-index intersections of any two vertex stabilizers in one direction, so the pair result applies to the vertex rings.
Let \(X\) be the product space for a word ending in a vertex ring \(A\), and append \(B=A(J)\) with \(J\) commensurated.
The pair result makes the extended free resolution of \(B\) a free \(A\)-resolution of \(Y=AB\).
Thus the required groups are \(\operatorname{Tor}^A_q(X,Y)\).
Heredity makes first Tor injective under inclusions in either variable by the vanishing of the second Tor of the quotient.
It follows that \(\operatorname{Tor}_1^A(X,Y)\) embeds in \(\operatorname{Tor}_1^A(D,D)=0\).
This verifies the homological induction since a derived product concentrated in degree zero is represented by its degree-zero bimodule.

Contracting each letter against \(D\) uses (9)–(10) on the relevant side, so \(X\otimes_A D\to D\otimes_A D\) is an isomorphism and \(D\otimes_A Y=D\).
The first isomorphism and vanishing of the first self-Tor give \(\operatorname{Tor}_1^A(D/X,D)=0\).
Injectivity in the second variable now gives \(\operatorname{Tor}_1^A(D/X,Y)=0\), which proves the desired injection into \(D\otimes_A Y\).
Only the interior letters need heredity, and the two arbitrary end rings are covered directly at length two.

Unit padding puts all summands of any finite relation in one tensor in their prescribed orders.
Its injectivity makes the balanced evaluation independent of expressions, and concatenation makes it multiplicative.
This proves the universal property of \(S_I\).
The products of word spaces form a directed system under inclusion within each block.
Resolving the opposite variable gives complexes whose filtered unions compute Tor because any finite cycle or boundary relation occurs at a common stage.
The two-block assertion follows by taking these colimits on both sides and using the derived tensor of the concatenation.
Repeating with the preceding product as the first block gives the full assertion, including repeated lists and empty blocks.
For nonempty \(I\) heredity follows by localizing one \(A_i\) further.
For \(S_I\to D\) uniqueness on \(R\) and then on the vertex lists gives the asserted localization, with stable flatness from heredity and first Tor, or from (9) for \(I=\varnothing\).

In (12) preservation of the specified classes permutes the actual vertex rings by (10), making \(S\) invariant without any assumption that conjugation permutes the matrix lists themselves.
Normality and the finite-index expansion make the coset summands independent with coefficients on either side.
Both covariance checks compare maps agreeing on \(R\), first from \(S\) and then from \(D\).
Uniqueness gives their equality, and the products of representatives already have their prescribed multipliers in \(K\).
No splitting of \(G\to G/K\) is required.
Under \(\Gamma\otimes_R S\simeq\Lambda\), restriction of a free right \(\Gamma\)-resolution computes the self-Tor by a finite sum of copies of the calculation for \(S\) over \(R\), including multiplication in degree zero.
An \(S\)-linear splitting is fixed by conjugation by units of \(S\), so the coset average gives a \(\Lambda\)-linear splitting on either side.
The factor \(1/\lvert G/K\rvert\) exists over \(\mathbb C\).
Thus \(\Lambda\) is hereditary and its injective universal localization to \(T\) is stably flat.
The [lifting argument of C407](../../claims/Yin_C_A0407_v1.md#hereditary-rings-and-the-two-maps-on-projective-classes), checked with [R349](Yin_R_A0349_v1.md#simultaneous-localization), now applies to this last inclusion.
It gives each finite projective class over \(T\) as a difference of extended classes.

### Source coverage

I found the source evidence adequate for these uses.
I checked [Neeman and Ranicki, arXiv v1, pp. 2–4](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/noncomm.pdf#page=2) and [Corollary 3.27, p. 25](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/noncomm.pdf#page=25) against [NR01](../literature/NR01/Yin_U001.md#first-tor-vanishing).
Inverting square matrices is the finite free case, with no injectivity assumption for multiplication and first self-Tor.
I accept that corollary at statement and immediate deduction depth.
Example 0.4 also identifies the hereditary case, with the Bergman–Dicks attribution checked in R366.
For the last map in (12) I checked the two-sided hereditary convention and embedding hypothesis of [Schofield, arXiv v1, pp. 2–4](../../literature/pdf/Sch07--arxiv-v1.pdf#page=2) and [Lemma 4.1, p. 9](../../literature/pdf/Sch07--arxiv-v1.pdf#page=9).
The right-module formulation gives the left-module version over the opposite ring.
The local arguments supply the hereditary and lifting steps, and the Mackey calculation is proved with the required sides in (11).
I used the cited inspections for the affiliated-ring foundations and earlier graph results.
I did not re-audit the complete external proofs or assess priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C664 v1 statement](../../claims/Yin_C_A0664_v1.md#statement) | All quantifiers, tree and subgroup assumptions, formal and actual rings, word and extension conclusions. |
| [Finding](#finding) | [C664 v1 argument](../../claims/Yin_C_A0664_v1.md#argument) | Whole proof including (8)–(12), all degree-zero maps, higher Tor, the two ends of a word and the last projective map. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Hierarchy, finite denominators, equality of closures, incidence and subgroup supports and finite-index expansion. |
| [Finding](#finding) | [C398 v1](../../claims/Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Actual graph rings, composite localization, split sequence (8), its presentation argument before regularity and (5). |
| [Finding](#finding) | [C436 v1](../../claims/Yin_C_A0436_v1.md#the-two-rings-as-modules) | Induced modules and separation by cosets, with the extension to nontrivial intersections checked directly. |
| [Finding](#finding) | [C436 v1 words](../../claims/Yin_C_A0436_v1.md#passing-from-arbitrary-words-to-a-linear-span-of-two-factors) | Contraction and heredity in the alternating case, with the new word argument checked in C664. |
| [Finding](#finding) | [C424 v1](../../claims/Yin_C_A0424_v1.md#application-to-the-crossed-product) | Heredity for a possibly noninjective formal universal localization. |
| [Finding](#finding) | [NR01](../literature/NR01/Yin_U001.md#first-tor-vanishing) | Universal matrix localizations, multiplication and first self-Tor only. |
| [Finding](#finding) | [C407 v1](../../claims/Yin_C_A0407_v1.md#hereditary-rings-and-the-two-maps-on-projective-classes) | Averaging and projective lifting for the injective last localization of (12). |
| [Finding](#finding) | [C657 v1](../../claims/Yin_C_A0657_v1.md#vertex-and-graph-localizations) | Projective graph resolution with semisimple Artinian coefficients and comparison to formal inversion. |
| [Finding](#finding) | [Tree presentations](../../claims/Yin_C_A0399_v2.md#inputs-and-the-induction) | Bass–Serre presentation of an action without inversions. |
| [Finding](#finding) | [Regular closures](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Relative inverses, supports and matrix regularity. |
| [Finding](#finding) | [Common denominators](../literature/Lin00/Yin_U001.md#bounded-fractions-and-common-denominators) | Clearing finite lists on either side in the relevant subgroup. |
| [Finding](#finding) | [Mackey comparison](../literature/Nuc18/Yin_U001.md#nuc18-u001) | Orbit indices, conjugation and module sides for (11). |
