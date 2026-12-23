---
author: Yin
---

# Independent review of the finite subtree test for rank denominators

## Finding

At 2026-12-23T05:29 UTC I checked the complete [statement](../../claims/Yin_C_A1356_v1.md#statement) and [argument](../../claims/Yin_C_A1356_v1.md#argument) of C1356 v1 for Yin.
I worked as a separate agent outside proof development, with the fixed claim, its mathematical inputs and the review instructions.
I formed my findings without development discussion, author defenses or prior review conclusions on this claim.
I find the proof valid in the stated scope.

### The two tree actions

For \(N=\ker p\), each stabilizer in the original Bass–Serre tree lies in \(N\).
Thus the fibers in the orbit graph are indexed by \(J/N\), with the endpoint translations prescribed by the edge letters.
The projection preserves reduced paths and a closed lift has trivial label, so this connected cover is the ordinary universal cover.
With the [edge convention](../../claims/Yin_C_A0398_v1.md#coefficients-and-edge-supports), the conjugators \(g\) and \(gt_e\) identify the two copies of the edge group by \(t_ec_2t_e^{-1}=c_1\).
One lift of this entire tree therefore gives compatible subgroup copies.
Reduced words stay reduced on enlarging a subtree, and finite connecting paths suffice to contain every finite collection of words.

At a strict interior local maximum of root distance along the projected walk, the two distinct lifts give different cosets of the same predecessor incidence.
This is exactly where [almost malnormality](../../claims/Yin_C_A0036_v2.md#statement) applies, even with repeated images at different incidences.
Without an interior peak there are at most two monotone runs of length at most \(\operatorname{diam}T\) each.
For a singleton \(T\) the segment condition is vacuous.

The enlargement \(V\subset V*F_2\) preserves the old tree by the normal form and the injections on incident coset sets.
The convex factor copies meet along cut vertices, so hyperbolicity and quasiconvexity persist and each old edge image is now proper.
At each turn distinct \(V\)-cosets give trivial stabilizer intersection by free product reduction.
Otherwise, after translating the first edge into the old tree, the incoming representative lies in \(V\) in old vertex coordinates, forcing the outgoing one into \(V\) as well.
Induction places the segment in the old tree, where its first edge already has its entire enlarged stabilizer in \(J_T\).
This also handles \(k_T=1\).
The pointwise stabilizer has index at most two in the setwise stabilizer.
Thus Dahmani applies with empty peripheral families separately for each \(T\).

### Subgroup conclusions

A nontrivial image of a finitely generated \(D\le K\) in the free quotient would give a surjection of \(D\) onto \(\mathbb Z\).
Every test group of C821 v2 therefore lies in a single \(K_T\), including each finite subgroup.
Conversely the right coset decomposition preserves matrix ranks, so any finite common denominator on \(K\) works at every stage.
This proves both equalities even for infinite least common multiples, with the [rank normalization of C399 v4](../../claims/Yin_C_A0399_v4.md#rings-rank-groups-and-filtrations).

Each \(K_T\) is countable and acts freely on vertices of the ambient hyperbolic Cayley graph.
For torsion-free \(K\), C1165 gives integral ranks there and (1) gives them on \(K\).
The division-ring criterion in C399 v2 now applies to the division closure inside the affiliated algebra.
This closure contains the group algebra faithfully, inherits adjoint stability from it and contains all relative inverses since nonzero elements have ordinary inverses.
This gives the domain and closure assertions and permits C131 with existential fractions on each finite generating tuple.
The free quotient \(p(K)\) is locally indicable, and integrality on \(K\) supplies the other hypothesis of C1346.
In its kernel each matrix has support in one stage, with the same spectral measure by right cosets, including the mass omitted at zero.
This gives both directions of (2).

Restriction of a proper model preserves the fixed sets for finite subgroups and replaces open cell stabilizers by subgroup intersections.
For either choice of models let \(a_T=\ell(K_T)\) and let \(q_T\) be the two-cell least common multiple.
Then \(a_T\mid a\) and \(q_T\mid q\), so the bound \(a_T\operatorname{lcm}(\gcd(2,a_T),q_T)\) divides the proposed upper bound.
Finite support meets the exponential summability hypothesis of C1173.
Only upper divisibility is needed from that theorem, since averaging over each finite subgroup gives the lower divisibility directly.

In the example, \(\langle z^m\rangle\) has finite index \(|m|\) in \(\langle z\rangle\), and every interval can put the latter image at all farther ends.
Finite subgroups fix a vertex by the center argument without inversions.
The conjugation identity iterates with either sign of \(m\), giving the advertised length bound for \(|m|>1\).
The comparison of determinant classes supplies no unconditional determinant conclusion for the stages.

### Source scope

I found the cited inputs adequate for these uses.
I checked the published Dahmani article on pp. 935, 939 and 942–943 for Theorem 0.1(1), the ordinary case, Definition 1.6 and Proposition 1.11.
I accept those results and the fixed project inputs below at their checked statements and applications, without a fresh proof audit of the source theorem or of the imported results.
This review covers C1356 v1 only and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1356_v1.md#statement) | Both tree hypotheses, the root criterion, all subgroup conclusions and the scaling example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1356_v1.md#argument) | Complete proof including the enlargement, both model hypotheses and all theorem applications. |
| [Finding](#finding) | [C399 v2](../../claims/Yin_C_A0399_v2.md#inputs-and-the-induction) | Tree actions, cosets, subgroup traces and the division-ring criterion. |
| [Finding](#finding) | [Dah03](../literature/Dah03/readme.md#yin) | Acylindrical combination for proper quasiconvex edge images in enlarged vertices. |
| [Finding](#finding) | [C821 v2](../../claims/Yin_C_A0821_v2.md#decision-reviewed-common-denominator) | Formula (2) for discrete groups with or without torsion. |
| [Finding](#finding) | [C1165](../../claims/Yin_C_A1165_v1.md#decision-reviewed-graph-ranks) | Part 1 for torsion-free subgroups acting freely on vertices. |
| [Finding](#finding) | [C131](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Unrestricted equation for a finite marking when the closures agree. |
| [Finding](#finding) | [C1346](../../claims/Yin_C_A1346_v1.md#decision-reviewed-logarithmic-extensions) | Transfer (1) with integral ranks and locally indicable quotient. |
| [Finding](#finding) | [C1173](../../claims/Yin_C_A1173_v1.md#decision-reviewed-cyclic-tests) | Part 2 for countable stages with proper models of dimension at most three. |
