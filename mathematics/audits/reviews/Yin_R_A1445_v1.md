---
author: Yin
---
# Fixed inverse entries and the three tests on cubic covers

## Finding

At 2026-12-23T22:01 UTC I independently reviewed for Yin the complete [C1488 v1 proposal](../../claims/Yin_C_A1488_v1.md#decision-initial) of 21:59 UTC.
I find the finite comparison and all three equivalences proved, including the prescribed losses on one sequence of bases and the density conclusion.
I worked in a separate agent context outside proof development, with the fixed proposal, the relevant contracts, mathematical prerequisites and applicable rules.
I received no development discussion, defense or earlier assessment of this proof.
I checked the cited results at their uses and consulted the corresponding prerequisite findings after forming my own conclusions.

### The two volume corrections

The three entries summed across each row of the \(b\)-th block of \(W\) give the selected coordinates of \(C^{-1}Ce_{j_b}\).
This also works when different selected columns share neighbors.
For \(M=I\oplus S\) and the displayed right shear \(R\), the map \(y\mapsto(-Ty,y)\) identifies \(\ker S\) with \(\ker(MR)\) by a bounded isomorphism.
In C347 take \(D=R^{-1}\) and \(p=0\oplus K\).
The right correction is \(H_{1-p}(D^{-*})=H_p(D)\) because the shear has logarithm zero.
On the kernel the squared norm becomes \(\|y\|^2+\|Ty\|^2\), giving exactly the nonnegative trace in the argument.
The complementary range projection for \(MR\) has trace \(\nu(S)\) by polar decomposition.
On it the compression of \((C^{-*})^*C^{-*}\) is bounded below by \(1/9\) since the row and column sums of \(C\) are three.
This proves (2), including \(k=N\), without requiring closed range.
Both corrections are finite and vanish in the injective case, so divergence causes no subtraction of infinite terms.

For a common denominator \(d\ge1\), the integral coefficient sum of \(dS\) is at most \(d\sum_{a,b,l}|W_{a,(b,l)}|\), even after labels coincide.
Rescaling costs \((k-\nu(S))\log d\).
Thus the uniform lower bound depends only on \(W\), and fixed labels need only individual finiteness of this one integral matrix.
The two diagonal blocks of the absolute adjacency have the same law, so the tree upper bound in trace units \(2N\) gives the claimed upper bound in units \(N\).
The vanishing normalized atom at zero justifies using it for singular covers.

### Keeping the same inverse entries

In C1483 the identity pairs connect all vertices even in size one, and splitting and the positive paths preserve these connections and each generator occurrence.
Identity attachments at the degree completion blocks still give zero Schur correction since \((D^{-1})_{11}=0\).
The signs return by path parity, and the only nonunit absolute pivot determinants at this stage are the \(p\) factors of nine.
These operations commute with augmentation.
They require no free letters for connectivity, since the two generators of \(V_*\) occur on edges whose endpoints are reached by identity paths.

At a substituted edge the row attachment extracts the link's deficient column coordinate, and the column attachment inserts the old label at the deficient row.
The transfer \(1/2\) therefore multiplies the old label on the left.
A unit right side at that row contributes \(-e_i/2\) after elimination, so solving with \(-C_0/2\) gives \(C_0^{-1}e_i\) for each occurrence separately.
Fresh copies separate parallel edges and preserve identity connectivity.
Each cycle inside a copy has length at least \(g\), and traversing a copy between the two attachments takes at least \(g+1\) steps.
The subsequent join subdivides no distinguished edge.
All right sides used for \(W\) vanish on the new rows of the join.
Thus its zero block corrections and unit path pivots restore the direct sum with these right sides unchanged.

The pivots have bounded inverses at each finite stage.
C347 therefore preserves divergence and gives the full pivot logarithms for injective inputs even without bounded inverses for those inputs.
The link determinants, the scalar cost \(k\log 2\) and the four joining determinants cancel in the comparison with the ordinary system, giving (5).
A ball of radius \(\lfloor(bg-1)/2\rfloor\) in the added component gives the asserted lower size bound.
Thus \(e^{ag}=o(2^{bg/2})\) makes the first graph and the join negligible in both size and ordinary logarithm.
The exponential upper size bound gives \(\log N=O(g)\), proving all of (3).

### Quantifiers and source scope

If the uniform bound fails, C1397 part 3 supplies injective witnesses at bounded complexity in either rank alternative.
C560 at \(t=2\) preserves the nullity and doubles the logarithm up to a uniformly bounded additive term at that complexity.
Its triangle lift is finitely presented and torsion-free, so C561 applies to the whole product and right cosets preserve the regular law.
Among finitely many signed position patterns one retains infimum \(-\infty\) on the injective witnesses.
It fixes the graphs and \(W\) before \(a_j\) is specified.
The identity augmentation and \(\log|\det C_j|\le N_j\log 3\) now give the required inequalities even if the infimum is never attained.

For individual failure the whole finitely presented input group can be used in the product, and one divergent matrix suffices even with a kernel.
For the rank test C781 gives determinant \(\pm1\) at \(X=Y=1\) and dense nullities under failure of the complex assertion.
Each pencil gives one constant nullity on its own sequence.
Conversely the ambient \(V_*\) itself satisfies the group hypotheses of A0004.

I found no missing source for the new deductions.
I used the established inputs below at their stated scopes, without a fresh audit of their underlying literature.
These reductions concern existence of finite bounds and the specified tests only.
They decide neither Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1488_v1.md#statement) | Entire finite comparison and all three tests with their restrictions, failure assertions and quantifiers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1488_v1.md#argument) | Whole proof through (5) and all three converses, including singular cases, connectedness and the constant submatrix. |
| [Finding](#finding) | [C347 v7](../../claims/Yin_C_A0347_v7.md#decision-intrinsic-complementary-determinants-on-the-time-chains) | One-sided and complementary volume formulas including divergent logarithms. |
| [Finding](#finding) | [C1483](../../claims/Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Summed traces, signed splitting, identity connections, zero inverse entry and pivot determinants. |
| [Finding](#finding) | [C1484](../../claims/Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Deleted-edge transfer, size and distances, tree value and upper bound with zero omitted. |
| [Finding](#finding) | [C1485](../../claims/Yin_C_A1485_v1.md#decision-reviewed-cubic-limits) | Ordinary components in (2), exact direct sum after the join and bounds in (5). |
| [Finding](#finding) | [C1397](../../claims/Yin_C_A1397_v1.md#decision-reviewed-injective-reduction) | Unconditional injective test of part 3 at bounded size and coefficient sum. |
| [Finding](#finding) | [C560](../../claims/Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | Product group and (1) at size factor two for injective and singular matrices. |
| [Finding](#finding) | [C561](../../claims/Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Two generators, finite presentation, torsion-freeness and universality of \(V_*\). |
| [Finding](#finding) | [C781](../../claims/Yin_C_A0781_v1.md#decision-reviewed-fixed-sparse) | Part 2 of the sparse tests, commuting determinant and density in the finitely presented case. |
| [Finding](#finding) | [A0006](../../tasks/Yin_T_A0006_v2.md#contract) | Uniform finiteness over torsion-free groups and individual finiteness restricted to the finitely presented class. |
| [Finding](#finding) | [A0004](../../tasks/Yin_T_A0004_v2.md#contract) | Group class, complex coefficient scope and unnormalized kernel dimension. |
