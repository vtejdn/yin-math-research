---
author: Yin
---
# Uniform complex coefficient tests for sofic approximations in C974

## Finding

At 2026-12-20T15:27 UTC I completed an initial independent review for Yin of the full [statement](../../claims/Yin_C_A0974_v1.md#statement) and [argument](../../claims/Yin_C_A0974_v1.md#argument) of [C974 v1 as registered at 2026-12-20T15:24 UTC](../../claims/Yin_C_A0974_v1.md#decision-initial).
I worked in a separate agent context and took no part in developing the proof.
I read the claim, its mathematical inputs and the applicable rules, then compared my findings with the reviews of the dependencies and checked the [A0009 scope](../../tasks/Yin_T_A0009_v1.md#scope-and-exclusions).
I received no proposer discussion, defense or earlier review of C974.

**Mathematical finding.**
The argument establishes parts 1–4 at fixed shapes, word lengths, templates and continuous test functions.
The suprema allow unrestricted common coefficients and positive scales.
The rational constants qualification in part 3 applies to the linear and polynomial parametrizations alike.
This review makes no Task completion judgment.

### General approximation and trace conventions

Write \(d=|H\backslash D|\) and choose representatives \(x_i\).
For a word \(w\) the unique decomposition \(x_iw=h_i x_{\sigma(i)}\) gives the entry \(h_i\) in column \(\sigma(i)\) of row \(i\).
The index map is a permutation and the group labels multiply in word order by commutation, giving a unitary representation in \(M_d(\mathcal N(H))\).
Changing representatives is unitary conjugation.
The normalized trace counts precisely \(\sigma(i)=i,\ h_i=e\), since a nonidentity label on a fixed orbit has group trace zero.
On an agreement ball the trace error on every word is at most the bad orbit fraction.
This gives joint star moment convergence, including the inverse letters.

Row adjoint takes right multiplication by a rectangular matrix to left multiplication by its adjoint, preserving the summed trace dimensions by the identity vectors in the group coordinates.
Polar decomposition equates the two support traces, so this gives the column rank of the original matrix.
Only the factor \(d\) divides the group rank, including when further matrix indices occur.
The trivial left group gives ordinary rank divided by the number of sites, and the one-orbit group model gives the regular trace and rank.

### Unrestricted coefficients and singular scales

The fixed ranks from Theorem 10.1 apply to every fixed affine test in the doubled list of generators and inverses at every size.
For such a pencil the norm is bounded by the sum of its coefficient norms at every model and at the limit, so moment convergence gives the fixed slope by polynomial approximation of the regularized inverse.
Thus [C972](../../claims/Yin_C_A0972_v1.md#a-pointwise-criterion) applies with the actual regular tuple as target.
The coefficient systems there use fixed affine stacks after subsequence extraction, and the two ranks required by [C964](../../claims/Yin_C_A0964_v1.md#pointwise-tests-and-graphs) reduce to ranks of those stacks and fixed dimensions.
Both ranks converge to the specified target values.
The common interval for the two input traces shrinks with the polynomial degree parameter, which can increase since all fixed sizes are available.

In [C958](../../claims/Yin_C_A0958_v1.md#a-uniform-test) the common scalings of the equation and witnesses are allowed at each index.
The fixed amplifications recovering words of projection entries use only finitely many copies at each order.
The alphabet supplies all adjoints required in the [graph induction](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns), including for singular rectangular relative inverses.
Repeated scalar slots and the restriction to positive real scales only restrict the choices in these estimates.
The graph of \(hA\) therefore gives uniform comparison of every fixed power trace of \(T=(I+h^2 A^*A)^{-1}\) by expanding its input block products in entries.
The map \(x\mapsto(1+x^2)^{-1}\) takes the compactified half-line homeomorphically to \([0,1]\), with zero going to one and infinity to zero.
Approximating \(g_0\) by a polynomial \(p\) on this interval costs at most \(2b\|g_0-p\|_\infty\) in the trace difference for input width \(b\), independently of \(h,A\).
This also covers unbounded affiliated outputs and nonzero kernels.
The finite maximum preserves convergence.

### A common radius and discrete ranks

In a hypothetical sequence of failures of part 2 the free group is fixed and countable.
After diagonal extraction the membership bits stabilize on each finite ball, and the subgroup and conjugation axioms pass to the limit because each instance uses finitely many bits.
For a fixed ball both sequences eventually satisfy the limiting relations and nonrelations there on a fraction at least \(1-1/l\) of their respective orbits.
Part 1 applies to each with that single limit.
The triangle inequality holds before taking the parameter supremum, so neither a converging choice of parameters nor attainment of the supremum is needed.
Two one-orbit models agreeing on the chosen ball have error zero there against the first kernel.

For the projected system \(Bv+Cw=0\) projection to \(v\) has kernel \(0\oplus\ker C\) within \(\ker[B\ C]\).
Subtracting dimensions gives \(\operatorname{width}(B)-\operatorname{rk}[B\ C]+\operatorname{rk}C\).
Projecting the graph to its output implements the image, so the grid applies even to expressions using relative inverses.
The bound \(1/(3D_0)\) forces equality between grid values and guarantees unique nearest-grid rounding from one finite approximation without any grid assumption on the approximation.
Soficity supplies that model for the chosen ball independent of the coefficients.
There are finitely many ball patterns, hence finitely many entire rank functions for the template.
For group-ring matrices polynomial over \(\mathbb Q\) the finite permutation substitutions preserve that coefficient field.
The ordinary ranks are distinguished by minors, and each rounded stratum is a finite union of these constructible sets.
This last conclusion uses no conjugation of the variable coefficients.

### Exact representations

In [C962](../../claims/Yin_C_A0962_v1.md#fixed-ranks-and-separation) the full permutation rank divided by \(2n\) is the mean of the two ranks divided by \(n\).
Their difference tends to zero on each fixed group-ring matrix by the balanced comparison and the image test.
Thus each half has the required regular ranks separately, and the character-space trace estimate gives all word moments by unitarity.
Applying C972 to each half against the regular tuple proves the asserted new comparison for every fixed list.
No permutation action on a half is presumed.
The displacement estimate still concerns the pair of finite representations.
For an invertible intertwining candidate \(S\) it bounds the maximum relative defect rank below by \(c^2/(4\|S\|^2\|S^{-1}\|^2)\), uniformly positive for bounded condition numbers.

### Source completeness and limits

I checked [Section 6.3, pp. 493–494](../../literature/pdf/JZ19.pdf#page=30) and [Theorem 10.1, p. 530](../../literature/pdf/JZ19.pdf#page=67) in the GAFA edition of Jaikin-Zapirain, including the rendered fixed and nonfixed conditions on p. 494.
I accept the theorem for fixed rectangular matrices with \(K=\mathbb C\).
It requires the countable sofic left groups with free cofinite actions and convergence on the orbits, with no separate soficity hypothesis on the target.
I used the [source inspection](../literature/JZ19/Yin_U001.md#jz19-u001) at its stated depth, including the [constant-function qualifications](../literature/JZ19/Yin_U001.md#constant-function-defect) and the [cutoff completion](../../claims/Yin_C_A0002_v1.md#argument) checked in [R3](Yin_R_A0003_v1.md#whole-argument-finding).
The distinct parameters and full tensor codomain supply the centralizer bound in the summed convention without using the later approximation theorem.
I did not re-audit the complete original proof or its external foundations.

I checked the pertinent arguments and reused unchanged coverage in [R930](Yin_R_A0930_v1.md#finding), [R922](Yin_R_A0922_v1.md#finding), [R916](Yin_R_A0916_v1.md#finding), [R791](Yin_R_A0791_v1.md#finding) and [R920](Yin_R_A0920_v1.md#finding) at the interfaces above.
The [Boij–Smith source note](../literature/BS15b/readme.md#yin) identifies the finite dimension estimate proved within C972.
I found no missing substantive source or unresolved mathematical step at these uses.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0974_v1.md#statement) | All four assertions, model and trace conventions, common parameters, finite shapes, rank grid and exact representations. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0974_v1.md#argument) | Whole argument including the fixed source input, uniform comparisons, compactified singular tests, varying kernels, rounding, constructibility and separate limits for the two halves. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Section 6.3 and Theorem 10.1 for general approximations and fixed complex rectangular matrices. |
| [Finding](#finding) | [Source inspection](../literature/JZ19/Yin_U001.md#jz19-u001) | Recorded corrections, accepted foundations and limits for Theorem 10.1. |
| [Finding](#finding) | [C2](../../claims/Yin_C_A0002_v1.md#decision-reviewed-tensor-completion) | Corrected cutoff and centralizer step used in the source inspection. |
| [Finding](#finding) | [C972](../../claims/Yin_C_A0972_v1.md#decision-reviewed-pointwise-uniformity) | Fixed moments and ranks to a common bounded tuple imply unrestricted comparison at each fixed shape. |
| [Finding](#finding) | [C958](../../claims/Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) | Joint projected systems, relative inverse templates, ranks and graph input moments. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Support inverses, graph systems and projected image dimensions over the group ring. |
| [Finding](#finding) | [C962](../../claims/Yin_C_A0962_v1.md#decision-reviewed-disjoint-comparison) | Conventions, both exact representations, their separate fixed rank and trace limits and their pairwise displacement bound. |
