---
author: Yin
---
# Extension of Sylvester ranks over a truncated valuation ring

## Finding

At 2026-12-21T18:29 UTC I independently checked the [statement](../../claims/Yin_C_A1136_v1.md#statement) and [argument](../../claims/Yin_C_A1136_v1.md#argument) for Yin at Git content hash `a51a0d39dfb5d82810d6b6c944eebef10dae1460`.
I reviewed the fixed text and its mathematical inputs in an isolated agent context, with no role in proof development and no access to the proposer's discussions.
I formed my findings before reading the assessments and comparing the dimension argument with [R940](Yin_R_A0940_v1.md#finding).

The proof establishes (1) and the uniform assertions (2)–(3) for regular \(E\).
It also establishes existence for every normalized rank on a unital \(k\)-algebra with central \(k\).
This finding concerns the scalar extension theorem alone and makes no decision about applications or Task completion.

### Dimensions and disjoint intervals

I checked [C982's dimension calculus](../../claims/Yin_C_A0982_v1.md#dimension-calculus-on-all-modules) from the rectangular rank axioms.
The triangular bound on stacked equations gives monotonicity on adjoining a conjunct.
For an implied conjunct the universal quotient of the free left module provides a witness lifted to a column shear, after which row elimination leaves just its witness block.
This gives equality in that case, so dimensions respect inclusions on all modules.
The intermediate witness rank cancels under coordinate projection and passage to the kernel.
In particular the kernel of addition on two images is a copy of their intersection, and the graph calculation applies even when the column maps are only additive on the underlying groups.

In C1136 the first coordinate image of a finitely generated right submodule is a summand by the successive principal ideal splittings.
A section of this projection and the indicated shear split off the image and leave a finitely generated kernel, which validates the induction and the rectangular inner inverse identities on all left modules.
For (4) successive powers of the grid multiplier have the prescribed grid values and so give the same images as the chosen representatives.
Each drop on \(\operatorname{im}P\) is the dimension of the current image intersected with the kernel of the grid multiplier.
The images decrease, so these drops and those on \(\operatorname{im}(1-P)\) are nonincreasing.
Their sum is \(n/q\) at each step by centrality and the prescribed scalar ranks.
The endpoint zero forces drops \(r(P)/q\) on the first summand, and divisibility gives the squeeze at every real \(t\).

Write \(G=\operatorname{im}Y\) and \(H_t=\operatorname{im}(a_t I_n)\).
Then \(D(t)=d_\rho(G)-d_\rho(G\cap H_t)\).
On the preceding kernel the earlier terms vanish and all later terms land in \(H_{t+\delta}\).
The leading term has image \(a_t\operatorname{im}Q_i\) since equal values give associates.
It lies in \((G\cap H_t)+H_{t+\delta}\), and applying \(Q_i\) identifies its intersection with \(H_{t+\delta}\) as \(a_{t+\delta}\operatorname{im}Q_i\).
The dimension gain is therefore at least \(\delta r(Q_i)\), including when \(t+\delta=1\).
Disjointness permits summing these gains, and the dimensions of the successive common kernels telescope to give (5).

The vertically stacked blocks of a projection onto \(\ker X_L\) have rank \(bm-r(X_L)\).
Their weighted sum lands in \(\ker X\) by the multiplication identity, giving the upper estimate.
Killing the final \(a(\ell-m)\) rows costs at most their number in rank, and the remaining stack retains the whole restricted rank.
Weighting that stack gives an image in \(\operatorname{im}X\), proving the lower estimate.
Since \(r(X_L)\le bm\), the absolute error divided by \(\max(a,b)>0\) is bounded by \(1-m\delta+\delta(\ell-m)\).
This is independent of \(E,r,X,a,b\) and includes matrices with one empty side.

### Packing and truncation

The residue field hypothesis permits cancellation at a represented value.
Vectors of distinct values are independent, so the cancellation terminates in each finite space and also justifies extending a value basis from \(U^j\) to \(U^{j+1}\).
Polynomial growth allows the relative increment over the chosen fixed number of steps to be arbitrarily small at arbitrarily large indices.
For (6) one can sum the individual translation errors over the finite union of all earlier sets, since adding a previous value lands in that enlargement and subtracting it has the same error.
Repeated visits to one box give unbounded return differences \(q\).
The rounding error on a difference is less than \(2\eta<1/2\), and the fixed finite list and the choice of \(D\) prevent collisions between distinct differences modulo \(qD\).

At each stage the union before trimming equals the union after trimming because each removed site is already covered.
Thus the translates from earlier stages bound the outer difference of \(C\) by (6), with total untrimmed size at most \(qD/(1-\eta)\).
Each new site is counted at most \(|F_i|\) times in the sum over centers.
This gives the claimed recurrence and the terminal uncovered fraction at most \(\eta+\eta/(1-\eta)\).
A uniform shift gives each of the \(q-2\) interior sites the same coverage probability.
The errors in their values leave gaps at least \((1-2\eta)/q\) and room for the last interval.

Negative center values cause no problem since the selected vectors themselves lie in \(O\).
Within each expanded translate a combination has the least value used, so intersection with \(O\) and reduction retain precisely the span of basis classes with values in \([0,1)\).
Their sites lie between \(0\) and \(q\) inclusive.
Counting discarded and new sites with multiplicity bounds the additional dimension even if distinct expanded translates overlap.
The three remaining boundary sites contribute at most three retained vectors.
Averaging therefore gives the stated bound on \(\ell-m\), and a single shift controlling the sum of the two nonnegative errors gives \(m/q\to1\) and \(\ell/m\to1\).

### Existence, uniqueness and order

For \(c=1-\nu(z)\), the proportion of basis values below \(c\) tends to \(c\) because the total uncovered length tends to zero and at most one interval crosses the cut, with \(\delta\to0\).
The strict cut handles annihilation at equality and includes \(z=0\).
The kernel of the projection restricted to \(BL\) has dimension \(\ell-m\), controlling both the rank loss and the multiplicative error.
After tensoring, the product inequality and scalar elimination bound the rank of each elementary error by the field rank of its scalar factor.
For each fixed product the normalized rank of the finite sum of errors still tends to zero.
The block diagonal and triangular rules hold before the limit, and subadditivity gives the product bounds in the ultralimit.
The restriction is \(r\) by direct sums.
For regular \(E\), the same finite tests for both ranks give uniqueness and order reflection.
Restriction itself preserves order, convex combinations and pointwise convergence, and the closed rank conditions in the compact product give the homeomorphism.

### Sources

I checked [matrix regularity in Section 2.1](../../literature/pdf/JZLA20--arxiv-v4.pdf#page=6) and [the Sylvester axioms in Section 2.4](../../literature/pdf/JZLA20--arxiv-v4.pdf#page=8) in the rendered pages of Jaikin-Zapirain and López-Álvarez, arXiv:1810.12135v4.
The former records the square matrix result for regular rings without an involution assumption and cites its reference [12], Lemma 1.6 and Theorem 1.7.
It supplies attribution for the splitting proved locally, with no reliance on a further check of that book.
I checked the elementary inequalities from [C820](../../claims/Yin_C_A0820_v1.md#right-submodules-and-the-value-of-a-system) used in C982.
I used [the JL21 source inspection](../literature/JL21/Yin_U002.md#degree-convention-in-the-tiling-argument) for comparison with the field construction and its corrected degree convention in arXiv v2, Lemma 7.4.
The field result supplies no step of the valuation packing or the uniqueness proof.
I found no unresolved source dependency in this scope.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1136_v1.md#statement) | All scalar, regularity, topology, order, general existence and uniform finite test assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1136_v1.md#argument) | Whole proof of (1)–(6), including the projections, valuation packing, averaging, compression and limits. |
| [Finding](#finding) | [C982](../../claims/Yin_C_A0982_v1.md#dimensions-of-projected-equations) | Dimension on all modules, image, kernel, inclusion and projection formulas and transport under restriction of ranks. |
| [Finding](#finding) | [JL21](../literature/JL21/Yin_U002.md#degree-convention-in-the-tiling-argument) | Small boundary spaces over fields and the degree convention for comparison only. |
| [Finding](#finding) | [C820](../../claims/Yin_C_A0820_v1.md#right-submodules-and-the-value-of-a-system) | Elementary rank inequalities in the dimension argument. |
| [Finding](#finding) | [JZLA20](../literature/JZLA20/Yin_U001.md#rank-and-closures) | Regularity convention and normalized rectangular Sylvester axioms. |
