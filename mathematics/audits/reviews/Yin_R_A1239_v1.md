---
author: Yin
---

# Independent review of the groups with abelian edges in C1288

## Finding

At 2026-12-22T17:23 UTC I independently reviewed for Yin the [initial C1288 v1](../../claims/Yin_C_A1288_v1.md#decision-initial) registered at 2026-12-22T17:20 UTC.
I worked in a separate agent context and took no part in development or repair.
I received the statement, proof, necessary inputs and review scope without development discussions, author defenses or prior findings on this claim.
I checked the argument and its interfaces before consulting the independent findings on the supporting results cited below.

The full argument establishes the statement, including nonprimitive edge images and the two independently chosen embeddings of a loop.
The quantitative bound is for integral matrices.
The extension to algebraic coefficients gives individual determinant class.
This review makes no determinant sign assertion for mixed matrices and no completion assessment of [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).

### The coordinate and the axis

I used the single group of C590 obtained from a looping machine, with its presentation, torsion-freeness, fixed word and estimates on every positive finite power as checked in [R536](Yin_R_A0536_v1.md#finding) and [R537](Yin_R_A0537_v1.md#finding).
By the shift in C589 (3), checked in [R535](Yin_R_A0535_v1.md#finding), \(d(t)=a(t+1)\).
The only ordered pair of occupied positions differing by one modulo \(M\) in C590 (4) is \(1,0\).
Thus the overlap at zero has entries \(v,u\) in the order of the commutator.
The relation \(vuv^{-1}=hu\) gives \(w(0)=h\), so \(c\) is trivial off zero and \(c(0)=z=v^2hv^{-2}h^{-1}\).
Killing \(w\) kills \(c\).

I checked the normal form and tree inputs of C377 v4 and [R304 v4](Yin_R_A0304_v4.md#finite-graph-finding) against [DW13, arXiv v3, pp. 23–26](../../literature/pdf/DW13--arxiv-v3.pdf#page=23).
Proposition 3.7 and Corollary 3.9 identify the two presentations and embed vertices.
Remark 3.13(ii) and the left cosets in Section 3.3 give the reduced path and preserve the oriented edge names under left multiplication.
These facts apply to both graphs here with injective incidences, independently of the finite quotient hypotheses used elsewhere in C377.

In \(z^n\) for \(n>0\), the possible reversals have middle labels \(h\) within each copy and \(h^{-1}\) across a join.
Neither label lies in either cyclic image since its \(u\)-exponent is zero and it is nontrivial.
The distance from \(V\) to \(z^nV\) is therefore \(4n\), giving the asserted line by translation.
The first three vertices become \(v^{-1}V,V,vV\) after multiplication by \(v^{-1}\).
For \(x\in V\), membership of \(vxv^{-1}\) in \(V\) requires \(x\in\langle u\rangle\), and membership of \(v^{-1}xv\) requires \(x\in\langle hu\rangle\), by the two pinch tests.
In their intersection \(u^j=(hu)^k\) forces \(j=k\) and \(h^k=1\), hence \(k=0\).
This checks triviality of the pointwise stabilizer.

For \(r\ne0\) the nearest points of an off-axis vertex and its \(z^r\)-translate are distinct and \(4|r|\) apart.
The unique path through those points gives precisely the claimed excess displacement.
A commuting element thus preserves the minimizing line, and a reflection would reverse the nonzero translation.
The oriented sequence \(v,v,v^{-1},v^{-1}\) repeats with no smaller period, so the signed displacement is \(4j\) for some integer \(j\).
Composing with \(z^{-j}\) fixes the line pointwise, proving \(C_{W(K)}(z^r)=\langle z\rangle\).

In the ambient semidirect product, centralizing \(c^r\) forces displacement zero modulo \(M\) by its singleton support.
The zeroth coordinate then commutes with \(z\), sufficing for commutation with \(c\).
For \(x^m=c^r\) with \(m>0\), projection to \(\mathbb Z\) forces the actual integer displacement of \(x\) to vanish.
Thus powers are coordinatewise, with all other coordinates trivial by torsion-freeness of \(W(K)\).
At zero the centralizer formula applies when \(r\ne0\), since \(x\) commutes with its power.
For \(r=0\) torsion-freeness gives \(x=1\).
This proves isolation in \(J\).

### The graph conclusions

Each incidence map is injective by infinite order and full column rank.
A finite orbit gives a stabilizer of finite index in the image \(A\).
For every nonzero row of the embedding matrix, choose an element of \(A\) nontrivial in that coordinate.
Some positive power belongs to the stabilizer and still projects to a nonzero power of \(c\).
The centralizer equality therefore gives commutation with the whole projected image, while zero rows require nothing.
The finite-conjugacy-class subgroup in the centralizer is torsion-free as a subgroup of the vertex.
These are exactly C1286 (2), as used in [R1237](Yin_R_A1237_v1.md#finding), with trivial edges allowed separately in C1287.

C590 (1) supplies the required vertex sign with the summed trace and zero omitted.
Thus C1287 (1), reviewed in [R1238](Yin_R_A1238_v1.md#finding), applies to the rectangular matrices including \(B_0\).
It charges each traversal with multiplicity and rational coefficient rank at cost \(\log 2\).
Tree paths represent every support element by a loop.
For algebraic coefficients I checked the scalar extension in C516 and [R459](Yin_R_A0459_v1.md#finding), where clearing denominators and invertible changes to the conjugate blocks preserve finiteness.

Finite presentations of the vertex factors and commutation of their generators present the vertex products.
A finite spanning tree and the relations on edge bases suffice for the graph presentation.
In the coset tree the center of the finite subtree spanned by a finite orbit is fixed, including both endpoints in the central-edge case by absence of inversions.
Finite order therefore reduces to the torsion-free vertex groups.
Restriction of finite sofic approximation tests to subgroups gives heredity.
The embedded copy of \(J\) excludes soficity, and the image of each copy under any map to a sofic group is a sofic quotient, killing \(c\) and hence all edge images.
For \(tc^rt^{-1}=c^s\) the terminal and initial images in C1287's crossing convention are generated by \(c^r\) and \(c^s\), respectively, with either sign allowed.

Finally C590 (1) gives \(\Lambda(J^{m_v})=\mathbb Z\), since the identity has rank one.
Subgroup restriction preserves ranks by the right coset decomposition, so each incidence also has denominator one.
C724 and [R675](Yin_R_A0675_v1.md#finding) give equality of complex filtrations for every such abelian inclusion.
By C417 and [R359](Yin_R_A0359_v1.md#rank-filtrations), the finite denominators make the regular closures rank closed, and almost everywhere agreement gives agreement on each interval of generic parameters.
Thus C399 v4 (2), checked in [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations), gives \(\Lambda(G)=\mathbb Z\) with the same unnormalized trace.

I found the source identifications adequate at these uses.
I checked the cited DW13 statements and conventions directly and relied on the indicated fixed reviews for the supporting theorems at their recorded scopes.
I did not re-audit the underlying external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1288_v1.md#statement) | Word (1), isolation and centralizers, all finite graph hypotheses and conclusions, including the loop example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1288_v1.md#argument) | Whole proof from the shift and axis through all incidence, presentation, determinant, quotient and complex rank assertions. |
| [Finding](#finding) | [C590](../../claims/Yin_C_A0590_v1.md#decision-reviewed-finite-presentation-separation) | Single group, (1) on its powers, the positions (4) and detection with the fixed word. |
| [Finding](#finding) | [C589 (2)](../../claims/Yin_C_A0589_v1.md#making-each-generator-a-commutator) | Cyclic images, commutator and torsion-freeness of the multiple HNN extension. |
| [Finding](#finding) | [C589 (3)](../../claims/Yin_C_A0589_v1.md#a-finite-cyclic-set-of-coordinates) | Infinite shift acting on a finite cyclic index set and the coordinate convention. |
| [Finding](#finding) | [C377 v4 normal form](../../claims/Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) | Path and tree presentations, vertex inclusions and reduced crossings. |
| [Finding](#finding) | [C377 v4 tree](../../claims/Yin_C_A0377_v4.md#the-specified-finite-index-kernel-is-free-of-finite-rank) | Left cosets, stabilizers, oriented edges and absence of inversions in DW13 v3. |
| [Finding](#finding) | [C1286 (2)](../../claims/Yin_C_A1286_v1.md#metrics-over-a-subgroup) | The two centralizer hypotheses at each nontrivial incidence. |
| [Finding](#finding) | [C1287](../../claims/Yin_C_A1287_v1.md#decision-reviewed-path-bound) | Path convention, rectangular bound (1) with a vertex term, trivial incidences and determinant class. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#scalar-and-matrix-logarithms) | Passage to algebraic coefficients for individual determinant class. |
| [Finding](#finding) | [C724](../../claims/Yin_C_A0724_v1.md#statement) | Complex filtrations of abelian subgroups in vertices satisfying the determinant bound. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#comparing-two-projection-lattices) | Equivalence of filtration conventions at finite denominator. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#the-two-operations) | Formula (2) for the actual rank groups under incidence agreement. |
