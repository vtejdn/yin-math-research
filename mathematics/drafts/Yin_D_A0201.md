---
author: Yin
---

# DoS on mixed ranks beyond finite rank denominators

For [A0006](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route) I am testing the missing mixed rank equality of [C2499](../claims/Yin_C_A2499_v1.md#statement).
Equality rules out the cheap divided residual by [C2496](../claims/Yin_C_A2496_v1.md#statement).
The cases of [C2497](../claims/Yin_C_A2497_v1.md#statement) and [C2502](../claims/Yin_C_A2502_v1.md#statement) use finite rank denominators for group quotients or special assembly operations on the other factor.
The new test should allow arbitrary tracial coefficient algebras and groups constructed by actions on trees or on sets with finite subsets of small relative boundary.
Both sides must be allowed to play the group role.
The method is a comparison of all Sylvester ranks above the analytic rank, not an appeal to integrality.

## Returning a finite kernel

In a tracial crossed product let \(X\) be a matrix over the bounded coefficient algebra and group elements, \(F\) a finite set of left cosets of a subgroup, \(C\) the section over the stabilizer with just these input sites and all outputs, \(J\) the horizontal row of the representative unitaries on the input coordinates.
Then \(XJ=K C\) for the corresponding output row.
The three block rows \([C,0],[J,I],[0,X]\) bound from below the nullity of \(X\) at any rank by the rank of the stack of \(C,J\) minus that of \(C\).
At the analytic rank this last difference is the rank of \(J\pi_{\ker C}\), at least \(\nu(C)/|F|\) by taking traces on the cosets.
This adapts [C1384](../claims/Yin_C_A1384_v1.md#recovering-the-trace-of-the-kernel-on-cosets) to ranks without a state on the graph projections.
Agreement on \(C\) suffices up to the relative boundary times the analytic rank of \(X\).

## Copies at one subgroup

Call the relative maximality property of a group the implication, for every tracial twisted crossed product, that a rank above the analytic rank agreeing on the coefficient algebra equals it everywhere.
For a group \(G\) with normal subgroup \(N\) and quotient \(Q\) having that property, consider \(H\le G\) and \(K=N\cap H\).
Suppose the projection filtrations of [C987](../claims/Yin_C_A0987_v1.md#an-estimate-at-one-trial) agree for \(K\le N\), with coefficients.
Use the amalgam \(\Omega\) of countably many copies of \(G\) over \(H\), folded to \(G\) and then sent to \(Q\) as in [C1443](../claims/Yin_C_A1443_v1.md#passing-to-the-copies-at-a-fixed-quotient).
Pull back the action and cocycle by the fold.
Any dominating rank agreeing on each copy agrees on the kernel over \(Q\), by the graph formula over its conjugated vertex and edge groups and the hypothesis on \(K\le N\).
Relative maximality applied with this kernel gives equality on the amalgam.
The same is true on its double over \(H\).
No stable flatness or common rank denominator is available here.

For a projection in the rank closure of the regular closure over \(\Omega\) that lies in the von Neumann algebra of \(H\) with coefficients, approximate it in rank by a projection \(X\) over the regular closure.
Realize the image of \(X\) by finite equations \(A y+B z=0\) over the original algebra, retaining \(y\).
In the double use one common \(y\) and two private lists \(z_i\).
Treat the private lists as identity edges to extra leaves with zero map on the leaf side.
The greatest rank formula permits the full spaces for the private variables.
If it equals the analytic rank, the trace dimension of the meet of the two copies of \(X\) must equal
\[
       \max_W\big(2\mathrm t(X\wedge W)-\mathrm t(W)\big)
\]
over projections in the rank closure on \(H\).
This gives rank approximation of \(X\) by such \(W\) as the two copies approach one another.
Thus the original projection belongs to the smaller closure.
The largest filtration maximizer for an input on \(H\) is fixed by all finite permutations of the copies.
Fourier support puts it on \(H\), hence the preceding argument gives agreement for \(H\le G\).
This should permit the full graph induction for relative maximality, allowing all edge inclusions and actions with a Følner condition in place of finite extensions.
The main checks are the two formulas for the double, the twisted graph presentations and the absence of a finiteness hypothesis in the permutation argument.

## Uniform comparison with growing matrix order

After [C2578](../claims/Yin_C_A2578_v1.md#statement), use an arbitrary tracial coefficient tuple converging with all matrix ranks, and group unitaries converging jointly to the tensor product with the regular trace of a group in the indicated class.
Require relators and commutations in vanishing rank.
Any upper limit of ranks factors through the tensor presentation, dominates the analytic rank, and equals it on the coefficients.
Use bounded representatives of the affiliated tuple and [C972](../claims/Yin_C_A0972_v1.md#statement) for uniform moving scalar slots.
This would rule out a proportional rank defect of \(X\otimes I+dY\) with \(d\to\infty\) and bounded mean logarithmic volume for the integral coefficients of \(Y\), on all marked families whose limits have that class.
The chain of C2496 handles the possible kernel of \(Y\).

In the original matching law the marked limits are fully residually free by C2125, and [C1584](../claims/Yin_C_A1584_v1.md#groups-with-a-free-action) puts them in this class through actual simplicial splittings.
Use the same lifts at arbitrarily slowly growing word radii from C2133.
Coefficient orders can be unrestricted, and bounded mean absolute coefficient sum with a coercive word length weight permits even unbounded support by truncation in rank.
The positive logarithm is uniformly integrable there.
At bounded coefficient sum per row the cyclic shift on any growing relator costs one null direction, and a chain of scalar pivots of size two can change this to one exponentially small direction.
Thus equality of ranks and comparison at infinite logarithmic depth must be tested separately.

## Quantitative test at a group with no short relations

For the original free alphabet there is a stronger comparison.
Make every coordinate in a linear system carry one of the indices \(0,1,\ldots,d\) with \(g_0=1\).
The ordinary matrix algebra and its conjugate by the diagonal of the assigned \(g_i\)'s agree on the block diagonal algebra by index.
An alternating product of centered elements of length at most \(2L\) has zero expectation onto that base if there is no nontrivial word through length \(2L\).
Expand the matrix product.
The conjugated steps give successive pairs \(g_i g_j^{-1}\), with consecutive indices different even at adjacent pairs.
Deleting zero indices causes no free cancellation.
With the free letters the two algebras are free over the base.
Factor each occurrence of \(g_i\) into the passage from index zero to \(i\) in the conjugated algebra and the return to zero in the ordinary one, and reverse this for inverses.
This permits the two-measurement bounds of C2264 and C2275 with one cost per intermediate coordinate, independent of the number of labels and the outer matrix order.
The uncorrected upper logarithmic comparison survives at every depth.
After correcting for the kernel, a uniform lower bound through sublinear logarithmic depth is sought at linear total cost.
The relator example above tests sharpness at linear depth in the torsion-free family.

## Arbitrarily many labels in one lift

The order-free comparison also admits a different argument for mean absolute coefficient sum bounded, allowing any number of labels captured by the same section of C2133.
Let \(2R\) be the number of factors whose identity tests agree.
Deleting rows and columns of absolute sums above \((\log R)^3\) costs \(O((\log R)^{-3})\) in normalized rank and leaves matching moments through \(R\) for the Grams.
Relative Chebyshev approximation compares all slopes up to \(s=\log R-5\log\log R\).
Integrate from \(-\log R\), controlling the preceding interval by the trace norm.
The true rank cannot exceed the free rank for any order by the polynomial factorization in C2126 (7).
The free determinant sign then bounds the normalized derivative loss after this depth by \(O(1/\log R)\), using a chord of the convex logarithm.
This gives a one-sided lower bound through \(\log R+o(\log R)\) and comparisons at every depth with linear cost.
Apply the uniform radius test of C2579 separately when the number of names is fixed and only the mean logarithmic volume is bounded.
