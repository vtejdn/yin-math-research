---
author: Yin
---

# Independent review of sharp rank denominators on trees with finite-by-cyclic vertices

## Finding

At 2026-12-23T06:29 UTC I independently reviewed for Yin the entire [statement](../../claims/Yin_C_A1366_v1.md#statement) and [argument](../../claims/Yin_C_A1366_v1.md#argument) of C1366 v1 at its [initial decision](../../claims/Yin_C_A1366_v1.md#decision-initial) of 2026-12-23T06:26 UTC.
I worked in a separate agent context outside proof development, with the fixed claim, relevant mathematical inputs and review instructions.
I received no development discussion, author defense or prior verdict on this claim.
I find the proof valid for the stated bipartition, including either kind of singleton tree.

### Geometry and torsion

At an ordinary vertex, thinness places each geodesic vertex \(y\) within bounded distance of a point on the translated geodesic, since the two joining sides have bounded length.
The parameters differ by at most that bound plus \(|a|\), so \(y^{-1}ay\) lies in a fixed finite ball.
Two vertices yielding the same conjugate differ by left multiplication by an element of \(C_A(a)=\langle a\rangle\), giving the required bounded distance to that subgroup.
At \(W\) the absolute height difference differs from the word distance by at most one, and an incident subgroup has index \(|F|\,|b(u)|\).

A nonidentity element fixing both edges at an ordinary turn forces equality of the two conjugate cyclic subgroups by the cyclic centralizer property.
Nonconjugacy then forces the same incidence and malnormality forces the same edge coset.
Every three-edge segment contains an ordinary turn, irrespective of repeated images at \(W\).
This bound persists on each subtree, so the enlargement in C1356 applies even for surjective incidences.
Finite subgroups fix vertices without inversions, giving exactly the asserted least common multiple since the kernels \(F\) embed.
For trivial kernels both factors of each enlarged vertex are torsion-free and their free product is torsion-free by reduced words.
The integer quotient at a cyclic leaf excludes \(t\) from every conjugate of the incident image for either sign of \(k\) with \(|k|\ge2\).
If \(x^m=t\), then \(x\) preserves the unique fixed vertex of \(t\), so applying the integer quotient shows that \(m\) divides \(1\).

### The two assembly domains

The cylinders over a finite subtree give a contractible space by attaching one leaf at a time along a contractible edge space with a cylinder.
Every sphere map into the CW union meets only finitely many cells and is thus contained over some finite subtree.
This gives contractibility of the union.
Nontrivial finite subgroups can fix only one vertex, of type \(W\), and they fix its whole height line.
All cell stabilizers in the second model are finite.
The comparison can be the identity at the middle of every cylinder with the attachment homotopies confined to the two ends.
Thus the map of Mayer–Vietoris sequences respects both halves and is the identity on the edge term.

In [Lück and Reich, §2.7.1](../../literature/pdf/LR05.pdf#page=89), induction is natural, compatible with boundaries and functorial when the relevant kernels act freely.
This applies to subgroup inclusions and to passage from a free action to its quotient.
Consequently the free edge map after induction is the map on quotient spaces taking the oriented circle to the loop \(u\) in \(BW\).
The two collapses of the wedge after pinching both have degree one, so the loop assignment is additive and factors through \(W_{\rm ab}\).
The integral equality in (1) therefore gives exactly the signed sum in the proof, even for negative heights.

For the height line relative to its vertices, suspension gives \(R_{\mathbb C}(F)\) in degree one and zero in degree zero.
The free translation line of \(\langle t\rangle\) has relative generator \(1\), since its quotient circle has one vertex and one oriented edge.
After induction to \(W\), the map on an open edge is the orbit projection \(W/1\to W/F\) with degree one along the interval.
Grouping the fibers gives \(\operatorname{Ind}_1^F 1=\mathbb C[F]\), of dimension \(|F|\) and invariant under the automorphism induced by \(t\).
This relative image proves infinite order of the proper image of the loop, without a triviality assumption on that automorphism.
Hence vanishing on the proper side forces each signed integer sum to vanish.
The ordinary components are unchanged, and naturality gives the reverse inclusion of kernels.

### Trace and ranks

Exactness now lifts the proper boundary to a free class.
Subtracting its image leaves vertex contributions, and the zero relative group in degree zero at \(W\) makes its vertex orbit sufficient.
The free trace comparison in [LR05, (2.7)–(2.8)](../../literature/pdf/LR05.pdf#page=25) applies to any group on the free domain, identified in [Remark 61](../../literature/pdf/LR05.pdf#page=34).
It gives the integer ordinary index without requiring surjectivity from that domain.
On \(P/F\) the regular trace of the averaging projection in C1171 retains just the identity term, giving \(\dim(V)/|F|\) with the summed matrix trace.

The Cayley graph supplies the free vertex action, convertible to a right action by inversion without changing orbit length.
C1162 (5) gives the rapid decay required for C1163, so ordinary reduced assembly is onto even with torsion.
For an \(n\)-column finite group-ring matrix with \(n>0\), C1162 (2) applies with trivial multiplier, exponent one and rank bound \(n\).
The resulting reduced projection has exactly the required trace.
The support projection of a matrix over \(R_P\) is over the same regular closure, so C399 v4 (8) at the identity puts its trace in the group of differences of group-ring nullities.
The averages over all kernels give the reverse denominator divisibility, with the identity supplying rank one in the empty case.

### Source scope

I found the source identifications adequate for these uses.
I checked [JMN08 v3, p. 3](../../literature/pdf/JMN08.pdf#page=3), [DW13 v3, p. 26](../../literature/pdf/DW13--arxiv-v3.pdf#page=26), Dahmani's [Theorem 0.1(1)](../../literature/pdf/Dah03--published.pdf#page=3) and [Proposition 1.11](../../literature/pdf/Dah03--published.pdf#page=10), and the cited handbook passages including [the proper theory and assembly identification](../../literature/pdf/LR05.pdf#page=100).
Only finite stabilizers are used in the representation-ring calculation.
I used the existing checks of the project inputs in [R304 v5](Yin_R_A0304_v5.md#general-prime-finding), [R1311](Yin_R_A1311_v1.md#finding), [R1122](Yin_R_A1122_v1.md#finding), [R1116](Yin_R_A1116_v1.md#finding), [R1114](Yin_R_A1114_v1.md#finding) and [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations) at the interfaces below.
I accept those inputs and the external statements for these applications without re-auditing their full proofs.
This finding concerns C1366 v1 alone.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1366_v1.md#statement) | Both vertex types, admissibility, embedding, trace and rank conclusions, enlargement and maximal cyclicity. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1366_v1.md#argument) | Whole proof, including both models, (3) and (4), the index and orbit conventions and the passage to the regular closure. |
| [Finding](#finding) | [C377 v5](../../claims/Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | Normal forms, edge cosets and the tree action without inversions. |
| [Finding](#finding) | [L99](../../ledger/Yin_L_A0099_v1.md#the-orbits-of-the-two-cyclic-subgroups) | JMN08 on cyclic centralizers and malnormality under torsion-freeness. |
| [Finding](#finding) | [C1356](../../claims/Yin_C_A1356_v1.md#decision-reviewed-finite-subtrees) | Acylindricity, quasiconvexity and the enlargement by free products. |
| [Finding](#finding) | [LR05](../literature/LR05/readme.md#yin) | Diagram (2.8), Remark 61, induction in §2.7.1 and proper equivariant homology and assembly in §§2.8.1–2.8.2. |
| [Finding](#finding) | [C1171](../../claims/Yin_C_A1171_v1.md#decision-reviewed-character-test) | Finite orbits, induction and the reduced trace on a representation. |
| [Finding](#finding) | [C1165](../../claims/Yin_C_A1165_v1.md#assembly-and-ranks) | Assembly surjectivity and ordinary ranks for actions free on vertices. |
| [Finding](#finding) | [C1163](../../claims/Yin_C_A1163_v1.md#decision-reviewed-graph-assembly) | Finite stabilizers and rapid decay for ordinary assembly. |
| [Finding](#finding) | [C1162](../../claims/Yin_C_A1162_v1.md#decision-reviewed-projection-tests) | Polynomial estimate and projection traces for finite support and trivial multiplier. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Summed matrix trace and the dimension group of the actual regular closure. |
