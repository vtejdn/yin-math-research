---
author: Yin
---

# Greatest Sylvester ranks over an arbitrary base ring

## Finding

At 2026-12-20T16:20 UTC I independently checked the full [statement](../../claims/Yin_C_A0982_v1.md#statement) and [argument](../../claims/Yin_C_A0982_v1.md#argument) for Yin in the revision registered at 2026-12-20T16:17 UTC.
The dimension calculus and the greatest extension theorem hold at the stated generality, including arbitrary unital structure maps and the order comparison with the base rank fixed.
I conducted this initial review in an isolated agent context and took no part in developing the proof.
I read the claim, its mathematical inputs and the relevant [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) without development discussions or prior reviews of this claim.
After forming my findings I compared the corresponding algebraic steps with the [independent review of C820](Yin_R_A0773_v1.md#finding).

### Dimensions and transport

Deleting columns cannot raise rank by the product bound, and concatenation factors through a block diagonal.
Thus the rank increment on adjoining \(B\) to \(C\) lies in \([0,n]\).
In the conjunction of \(V,W\), reversing the two row and column groups gives the triangular bound with diagonal blocks \([B_V\ C_V]\) and \(C_W\).
The witness block has rank \(\rho(C_V)+\rho(C_W)\).
This proves the upper bound by \(d_\rho(V)\), and interchanging the formulas gives the other upper bound.
For \(V\subseteq W\), the quotient of the free left module by the rows of \(V\) provides witnesses for \(W\) on the universal tuple.
Lifting those witnesses gives a matrix \(T\) for which \([B_W\ 0]+C_WT\) is a left multiple of \([B_V\ C_V]\).
The indicated invertible column shear followed by row elimination attains the triangular lower bound exactly.
Consequently the conjunction has dimension \(d_\rho(V)\), proving monotonicity and equality for equivalent presentations.

The two projection formulas cancel the intermediate rank \(\rho([G\ C])\), and independent products add by block diagonality.
Applying the projections to the graph gives (2), since appending \(H\) on the free coordinates leaves the witness rank unchanged.
These calculations also cover zero coordinates and empty witness blocks.
On restricting a target module to the source ring, the same tuples and witnesses solve the transported equations.
Inclusions, projections, intersections and the images used here therefore agree pointwise on the target modules.
Pullback of ranks preserves the dimension expression, even when the map has a kernel.

### Systems and independence

For a new assignment of width \(k\), allowing all new coordinates adds \(k\) to the test dimension and exactly \(k\) to the one affected image dimension.
Indeed for each old solution of the test the new residual \(y-Tx\) is arbitrary.
Conversely projection of a new test loses the dimension of its vertical kernel.
The affected image projects onto the old image, and setting \(x=0\) embeds the vertical kernel in the kernel of this projection.
The other images are unchanged, proving the reverse comparison of suprema.

For a scalar consequence \(H=LZ_i+MF\) in one factor, \(L\) maps \(Z_iV\) onto \(HV\) with kernel \(Z_i(V\cap\ker H)\) on that factor's modules.
By (2) and transport, the resulting loss in image dimension equals the base dimension lost on the cut.
All other images can only shrink.
The smaller test family gives the reverse inequality.
Moving a scalar row now adds only a zero image coordinate on constrained tests, and deleting an implied factor row projects its block image with zero kernel.

In the quotient of scalar rows by finite consequences, representatives of \(ah\) differ by a scalar consequence in the factor of \(a\).
If \(h\) changes by a derived row, one may impose that row first and use its left multiple in the same factor.
This handles even scalar coefficients killed by the structure map.
Left multiplication preserves the span of defining rows in each factor, so successive representatives give the multiplication law in that factor.
Addition of representatives gives additivity, and scalar multiplication itself represents the action of the base, including the unit.
The resulting actions agree in the endomorphism ring of the underlying abelian group.
Applying the coproduct action to the input classes sends each word to its named coordinate.
Thus output equality yields finite derivations, including when the canonical factor maps fail to be injective.
The finitely many words and suffixes can be appended in increasing length before imposing the derived equations.
Each assignment agrees with its expansion by substitution in its own factor.
One can then exchange the output conditions and undo the additions in reverse order.
No test on infinitely many coordinates is needed.

### Rank and comparison

The zero test and the unconstrained computation bound \(\nu(X)\) between zero and the input width.
For a stack, fixing its computed output coordinates at zero gives exactly the input tests with those zeros appended.
For one block (2) reduces the trial value to the dimension of the intersection with its kernel, maximized at the full input.
This also verifies zero and normalization, including the empty matrix conventions.

In the triangular computation projection onto the second group gives a test for \(Z\) with the extra \(Y\) assignments harmless by rule 1.
The kernel test satisfies the \(X\) constraints.
Each factor image projects onto the second image with kernel containing the first image on the kernel test.
Subtracting the image dimensions therefore bounds the nullity above by \(\nu(X)+\nu(Z)\).
Products of tests approaching the two suprema give equality for direct sums.
The same reasoning gives \(b+\nu(X)\) before identification in the product computation.
The \(n\) scalar identifications become assignments by rule 3 and cost at most \(n\) by (2), while each zero-output test for \(Y\) extends by zeros on the \(X\) system.
These two bounds give both product inequalities without assuming attainment.

For a competitor \(\sigma\), the assignment pivots in \(K\) eliminate to an identity of size \(N-n\) and the matrix \(X\).
On every transported test the difference \(d_\sigma(V)-d_\sigma(KV)\) equals \(d_\sigma(V\cap\ker K)\).
The simultaneous image lies in the product of the separately transported factor images with zero scalar component.
Their dimensions are the prescribed factor dimensions, so \(n-\sigma(X)\) dominates every trial value and hence \(\sigma(X)\le \rho(X)\).
With fixed base rank the subtracted rank of \([B\ C]\) in (2) is fixed, giving monotonicity.
The set of trial values contains zero, is bounded above and lies in the common lattice, so its maximum is attained in that lattice.

### Source scope

The [JZLA20 source audit](../literature/JZLA20/Yin_U001.md#rank-and-closures) supplies the normalized rectangular axioms from arXiv:1810.12135v4, Section 2.4, with the page 8 convention checked in R773.
I used this existing source inspection and checked the elementary inequalities and finite word argument directly in [C820](../../claims/Yin_C_A0820_v1.md#decision-reviewed-coproduct-ranks).
Neither its splitting argument over a regular base nor its analytic free product identification is needed here.
I found no unresolved source dependency in this proof.
Identifying the greatest extension with a prescribed tracial rank and assessing Task completion lie outside this algebraic result.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0982_v1.md#statement) | All formula dimensions, greatest extension for arbitrary compatible ranks, stack evaluation, lattice and fixed-base order assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0982_v1.md#argument) | Whole proof including transport, three system rules, finite derivations, rank axioms and comparison on arbitrary matrices. |
| [Finding](#finding) | [Rank conventions](../literature/JZLA20/Yin_U001.md#rank-and-closures) | Section 2.4 normalization and rectangular Sylvester axioms as recorded in the source audit. |
| [Finding](#finding) | [C820 rank inequalities](../../claims/Yin_C_A0820_v1.md#right-submodules-and-the-value-of-a-system) | Elementary matrix inequalities before any use of inner inverses. |
| [Finding](#finding) | [C820 computation](../../claims/Yin_C_A0820_v1.md#independence-of-the-computation) | Quotient action and finite comparison of computations under the three rules verified here. |
| [Finding](#finding) | [C820 predecessor](../../claims/Yin_C_A0820_v1.md#decision-reviewed-coproduct-ranks) | Scope of regular-base comparison and separation from the analytic application. |
