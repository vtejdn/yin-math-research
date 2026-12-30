---
author: Yin
---
# Measured determinants for graphs with amenable edge groups

## Finding

At 2026-12-30T11:10 UTC an isolated agent independent of proof development reviewed the entire statement and argument of C2536 v1 in the working revision identified below.
The reviewer received the fixed mathematical texts, the contract and the applicable rules, without development discussions, author defenses or prior review conclusions.
I find the proof valid, including the equivalence for a single action, the two group closure assertions and the examples.

### Common forms at the two incidences

Countability permits a common invariant conull set for freeness and point separation.
The finite coloring separates every pair of distinct candidates in the union of the two center lists.
Under a uniform ordering of colors the first point in this union is uniform, so the probability of separation is the size of the symmetric difference divided by the size of the union.
Inversion reduces the required estimates to the left Følner condition with the inverse test elements.
The small sum of the expected boundary measures gives a single ordering for every element of the finite test.
The sets \(aE_I\) partition by the chosen center and the label of the point relative to it, whether or not a center chooses itself.

In the resulting mask coordinates the trace of the unit for width \(a_0\) is \(a_0\sum_I |I|\mu(E_I)=a_0\).
The columns identify disjoint final supports, and diagonal expectation in each shape keeps exactly the pairs inside the same part.
For a fixed Fourier label, the squared norm lost is the integral of the squared coefficient on the separated pairs.
This tends to zero by absolute continuity, and contractivity permits truncation before taking the limit.
The finite nets for real forms preserve both spectral bounds, hence also convergence of the logarithmic traces by polynomial approximation.

The full corners in C2534 require a further check.
For a finite Fourier approximation the additional coloring annihilates each term with \(a^{-1}g b'\ne 1\) between two copies of the same center mask.
Every surviving label lies in the edge subgroup, so the diagonal compression of the exact inverse block is determined by its edge expectation.
Refining the masks leaves the previously assigned forms unchanged.
Pulling the second finite list back by conjugation imposes both tests in one coloring.
The error between full and diagonal compressions is at most twice the trace square approximation error, independently of the number of pieces.
The transported bases match column by column, so the largest lattice minimizers for the same constant forms give identical projections in global coordinates.

### Freeness and the determinant estimate

In a centered alternating product of length at least two every interior change of color uses a shared input.
An immediate reversal uses the same lifted incidence and thus a block centered over its edge algebra, including for loop edges.
Equal endpoint colors already give a closed path.
Different endpoint colors require a shared compression, and its coordinate change closes the path.
An edge test preserves centering at a return by bimodularity.
Moving diagonal coefficients to the left leaves the group labels unchanged, so the reduced path rule kills every resulting trace.
Truncation after centering works one factor at a time with the other factors bounded.
Any alleged identity uses finitely many relations and can be tested after adjoining finitely many tree paths.

This verifies the hypotheses of the general finite trace identity C1287 (3).
On \(E_i\) the vanishing rows of \(A_{1-i}\) force \(H_i=sI\) and \(H_{1-i}=C\), giving precisely the private cancellation in (7).
The inverse expectation supplies the same real form at both ends with lower bound \(b=(\|T_*\|+s)^{-1}\).
The local rings meet the hypotheses of C2534 by the vertex action assumption, essential freeness, and the inclusion of all bounded integer diagonal functions.
Only integral partial isometries within each vertex are needed after choosing local coordinates.
For a shared block of width \(a_0\), its contribution to the error in C2534 (4) is at most \(b^{-1}\sqrt{a_0}\) times the norm in C2536 (4), by the two square roots of the metric and trace Cauchy–Schwarz.
The private contribution is zero since \(s(A_i+H_i)^{-1}\le I\).

For \(0<t<L\) the private minimum uses all private coordinates.
The kernel of \(Z\) restricted to \(U(t)\) has dimension at most \(\nu\).
Consequently the integrated sum of ranks is at least \(L(n_0+n_1-\nu)-\ell c'\) by C2534 (5).
Combining with (7) leaves \(\ell c'-\ell c-o(1)\) after subtracting \(\nu\log s\).
Only the error and the scalar logarithm need converge at fixed \(s\).
The projections need no limit, and no uniform estimate as \(s\downarrow0\) is used.
The remaining limit is monotone off the kernel after subtraction from an upper bound and gives \(2\mathcal P(Z)\).
With no shared inputs the rows split directly by vertex.

### Passage to arbitrary matrices and examples

Every identity term in a Gram moment has even crossing count by successive reductions.
The two lifts preserve the ordered diagonal coefficients, so the whole singular law doubles, including its zero atom.
Self-adjoint dilation doubles the positive law once more.
The chain has nullity \(\nu(Y)\) because \(\ker Y^l=\ker Y\).
On that kernel the shift contributes zero logarithm, and on the complementary support the bounded triangular formula gives \(4l\mathcal P(T)\) for the chain with the inherited trace, even allowing divergence.
The successive auxiliary equations evaluate the path in the required order, so elimination has this chain as Schur complement.
The pivot and both couplings repeat without the shifts, bounding both shear norms and inverse norms independently of \(l\).
C726 (4) thus bounds the total loss by a fixed multiple of \(\nu(Y)\), proving finiteness and the sign upon division by \(4l\).
Padding and the bounded finite translation approximation of C2535 cover the full rectangular groupoid ring.

Restriction is trace preserving, and the restricted Bernoulli shift has one independent base per subgroup orbit of sites.
The countable product identification in C2535 applies also to finite index.
Constant coefficients recover the regular trace and give zero as a uniform lower bound for both questions on the indicated class.
The finite products in the examples are covered by the simultaneous family choice in C2535 (3), followed by subgroup inheritance and the stated closure operations.
Cyclic shortening puts torsion in a conjugate of a vertex group since a cyclically reduced positive length path has reduced positive powers.
Nonzero powers of the specified word define injective cyclic incidences, and finitely many pairs add finitely many generators and relations.
The vertex embeds, and its image under any map to a sofic group is sofic by restriction of finite tests, so the specified word remains undetectable by such maps.

### Sources and limits

I found no missing proof input at the inspected interfaces.
The bounded triangular identity in the HS07 unit applies after normalizing each nonzero corner and multiplying the logarithms back by its mass.
I used the supplied source unit and the cited project results at their indicated scopes, without a new audit of the original papers, the searches in C2535 or the full upstream chains.
C2519 v4 supplies a comparison only.
The proof gives no implication from the ordinary group sign alone to the vertex action assumption and leaves the unrestricted A0006 contract open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2536 v1 statement](../../claims/Yin_C_A2536_v1.md#statement) | All hypotheses, quantifiers, conclusions and examples. |
| [Finding](#finding) | [C2536 v1 argument](../../claims/Yin_C_A2536_v1.md#argument) | Whole proof, including both limits, direct dependency uses and scope. |
| [Finding](#finding) | [C2534 v1 blocks](../../claims/Yin_C_A2534_v1.md#the-estimate-on-blocks) | Ring and mask hypotheses, common projections, inverse error and integrated rank estimates. |
| [Finding](#finding) | [C2535 v1 definitions](../../claims/Yin_C_A2535_v1.md#definition-of-the-measured-determinant-condition) | Action and group quantifiers, ring conventions and Bernoulli base. |
| [Finding](#finding) | [C2535 v1 action rings](../../claims/Yin_C_A2535_v1.md#action-rings-and-moments) | Conditional expectations, real structure, diagonal algebra, finite approximation and constant coefficients. |
| [Finding](#finding) | [C2535 v1 conclusions](../../claims/Yin_C_A2535_v1.md#conclusions) | Subgroups, selected family, finite products and word detection. |
| [Finding](#finding) | [C839 v1](../../claims/Yin_C_A0839_v1.md#a-loop-and-a-graph) | Reduced paths, vertex embeddings, parity and cyclic shortening. |
| [Finding](#finding) | [C2354 v2 rows](../../claims/Yin_C_A2354_v2.md#two-colors-of-vertex-rows) | Lifted incidences, coordinate changes and alternating products. |
| [Finding](#finding) | [C2354 v2 paths](../../claims/Yin_C_A2354_v2.md#lifting-and-eliminating-a-path-matrix) | Lifted moments and auxiliary equations with diagonal coefficients. |
| [Finding](#finding) | [C1287 v1](../../claims/Yin_C_A1287_v1.md#the-cost-of-the-shared-inputs) | Identity (3) over a general von Neumann base with finite trace. |
| [Finding](#finding) | [C736 v1](../../claims/Yin_C_A0736_v1.md#eliminating-the-word-variables) | Chain and shear calculation as used through the path argument. |
| [Finding](#finding) | [HS07 bounded formula](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Triangular logarithms on the complementary support and invertible pivots. |
| [Finding](#finding) | [C726 v1](../../claims/Yin_C_A0726_v1.md#changes-of-metric) | Formula (4) for both shears, including singular matrices. |
| [Finding](#finding) | [C2519 v4](../../claims/Yin_C_A2519_v4.md#statement) | Comparison with the earlier vertex tests. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and restricted scope of the common bound only. |
