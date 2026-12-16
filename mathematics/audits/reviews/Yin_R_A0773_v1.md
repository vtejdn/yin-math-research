---
author: Yin
---

# Independent review of the greatest Sylvester rank on a ring coproduct

## Finding

At 2026-12-16T18:48 UTC I independently checked the full [statement](../../claims/Yin_C_A0820_v1.md#statement) and [argument](../../claims/Yin_C_A0820_v1.md#argument) for Yin at Git blob `4af189c1b8691be9dfa658b853448d7c030158b0`.
All three parts hold.
The algebraic construction allows noninjective scalar maps and arbitrary compatible normalized ranks.
I worked in an isolated agent context, without participation in the proof or access to development discussions.
I first checked the proof and its mathematical inputs, then consulted the assessment tables and the [earlier independent finding on the two vertex ranks](Yin_R_A0020_v13.md#whole-finding).
This review concerns the coproduct theorem and leaves the general bounded-torsion question open.

### Computation over the factors

I checked the [rank conventions](../literature/JZLA20/Yin_U001.md#rank-and-closures) against [JZLA20, arXiv v4, Section 2.4, p. 8](../../literature/pdf/JZLA20--arxiv-v4.pdf#page=8).
The four matrix axioms apply to rectangular blocks, and reversing both block orders gives the lower triangular inequality as well.
For a matrix \(C\) over \(S\) with \(CDC=C\), the idempotents \(CD\) and \(1-DC\) have images \(\operatorname{im}C\) and \(\ker C\), respectively.
This also gives finite generation for a cut of a summand \(eS^N\), since the cut by \(H\) is \(e(\ker He)\).
Lifting the columns of a projection onto the projected module gives a section by restriction.
The resulting triangular generators split the scalar dimension by a shear, and applying the split to a graph accounts for exactly the dimension lost on a kernel cut.

For an assignment of \(k\) new coordinates, adjoining all of \(S^k\) adds \(k\) to both dimension and the rank of the corresponding factor block by the identity pivot.
In the reverse direction the vertical kernel of any test module contributes at least its dimension to that block by triangularity.
For a scalar consequence \(H\), stacking it under the relevant block on a test module \(V\) costs no rank because the old scalar rows vanish there.
Generators of \(V\cap\ker H\) and lifts of generators of \(HV\) together generate \(V\), so triangularity saves at least \(p_0(HV)\) in the factor rank upon restriction.
That covers the entire lost dimension, with all other ranks nonincreasing.
This verifies the two invariances and the transfer of scalar rows.

In the quotient of scalar rows, the class of a representative of \(ah\) is independent of choices because a difference of representatives is a scalar consequence in the same factor.
If \(h\) changes by a derived row, that row can be imposed first, so multiplication descends to the quotient even if the scalar map has kernel.
Left combinations of the defining rows of a fixed factor are stable under left multiplication in that factor.
This gives the multiplication law, and addition, the unit and agreement on \(S\) follow by taking scalar representatives of the corresponding expressions.
The coproduct therefore acts, and a word applied to an input class gives its named word coordinate.
Equality of outputs over the coproduct puts each expanded difference in the submodule of finitely derived consequences.
Only finitely many derivations and suffixes are needed, so both computations can be enlarged by assignments before imposing these identities and exchanging their output constraints.
This proves independence without a normal form or an infinite system of rank equations.

### Rank, comparison and lattice

Unconstrained assignments have value \(n\), and the zero test gives the other bound on nullity.
For a stack, vanishing of the computed coordinates leaves exactly the test modules of (1), with the rows of each factor grouped together.
In a single factor the complementary columns bound the possible gain from shrinking the full test module by the dimension lost.
This proves restriction and normalization.

In the triangular test the projection to the second input group preserves the lower vanishing equation, while its kernel satisfies the first diagonal equation.
The assignment rows split by input group, so the triangular generators give the needed lower bound on each restricted rank, even when the two systems use the same factor.
Taking direct sums of near-optimal tests supplies equality for diagonal blocks.
For \(XY\), setting the entire \(X\) system to zero embeds each test for \(Y\).
Alternatively the unconstrained \(Y\) and constrained \(X\) systems have combined value \(b+\nu(X)\), and identifying their \(n\) intermediate coordinates loses at most \(n\) by the scalar kernel cut.
These bounds give \(p(XY)\le p(Y)\) and \(p(XY)\le p(X)\), respectively.
The arguments include empty blocks and require no maximizing test.

For any competing extension, pivoting on all \(N-n\) auxiliary coordinates gives total equation rank \(N-n+q(X)\).
The test generators together with complementary generators have a right inverse over \(S\), hence after passage to the coproduct as well.
The complementary contribution is at most \(N-\dim V\), yielding the bound by \(n-d(Z,F)\) on taking the supremum in (2).
For ordered families both ranks of a complementary pair of scalar idempotents are nondecreasing and their sum is fixed, so both ranks are constant.
Every scalar matrix factors both ways with its image idempotent, so the scalar dimensions in (2) agree.
This proves monotonicity, and a bounded nonempty set of candidates in the common discrete lattice has a largest member.

### Complex free products and source scope

I rechecked [C7 v13, equation (4)](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) for the trivial edge and arbitrary rectangular vertex blocks.
For common kernel projection \(P\) and \(Q=s(E(P))\), faithfulness gives \(P\le Q\).
After right multiplication by \(Q\) the common kernel is \(e=P+1-Q\), whose expectation is invertible because it has full support in the finite-dimensional scalar matrix algebra.
The individual kernel projections \(e_j\) belong to the two amplified vertex algebras, free over the matrix base by entrywise expansion and the free product normal form.
Thus \(1-e_j\) are bounded free selfadjoints with sum kernel \(e\).

I checked [BBL21, arXiv v2, Theorems 3.2 and 3.5(vii), pp. 6–8](../../literature/pdf/BBL21--arxiv-v2.pdf#page=6) with the [source corrections](../literature/BBL21/Yin_U001.md#trace-calculation-in-the-preprint).
At zero the shifted kernels contain \(e\), forcing \(b_j E(e)=0\) and hence \(b_j=0\).
The trace identity also follows from (iv) and (v) since \(\beta_j^{1/2}\) maps the unweighted kernel bijectively onto the weighted one, preserving its dimension by polar decomposition.
I accept the subordination results at their stated hypotheses without a full audit of their analytic proofs.
Restoring the unnormalized trace and subtracting \(\operatorname{tr}(1-Q)\) gives (4).
For every other scalar projection the stacked rank is at most the sum of the two restricted ranks, proving maximality.

Scalar projections and generating matrices of their ranges factor through one another, so this maximum is exactly (1).
Left convolution gives a Sylvester rank by polar decomposition and range and kernel inclusions.
For the triangular inequality, project the kernel of the triangular matrix onto the second input space.
The kernel of this map is the first diagonal kernel, and the closure of its image lies in the second diagonal kernel.
The common scalar image commutes with each factor image, giving the ring coproduct property of the complex group algebra.
Moving scalar rows into one block and pivoting now identifies the ranks on arbitrary matrices.
Monotonicity handles smaller restrictions in the induction, and finite matrix support and the right coset decomposition give the result for arbitrary families.

[Li21, arXiv v2, p. 27](../../literature/pdf/Li21--arxiv-v2.pdf#page=27) indeed describes the two-by-two amplification of an amalgamated coproduct as a universal localization.
I checked this comparison only as background.
I found no outstanding source issue for the stated uses and made no priority assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0820_v1.md#statement) | Greatest extension, order, common lattice, stack and computation formulas, and the regular rank and domination assertions for complex free products. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0820_v1.md#argument) | Entire proof from scalar splittings and finite word derivations through all Sylvester axioms, comparison, discreteness and the two-factor and arbitrary-family applications. |
| [Finding](#finding) | [Rank conventions](../literature/JZLA20/Yin_U001.md#rank-and-closures) | Rectangular matrix axioms and normalization. |
| [Finding](#finding) | [Vertex ranks](../../claims/Yin_C_A0007_v13.md#decision-vertex-graph-ranks) | Equation (4) and maximality for trivial edge, with the free projection input at invertible expected kernel. |
| [Finding](#finding) | [Li21](../../literature/pdf/Li21--arxiv-v2.pdf#page=27) | Amplified coproduct comparison only. |
