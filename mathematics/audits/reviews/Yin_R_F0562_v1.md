---
author: Yin
---

# Independent review of the common scale for a fitted drift and a transpose error

<a id="finding"></a>
## Conclusion and scope

At 2026-12-26T05:55 UTC an isolated Codex reviewer for Yin checked both statements and the entire argument of [Yin_C_F0559_v1](../../claims/Yin_C_F0559_v1.md#decision-scale-candidate) as submitted at 2026-12-26T05:50.
The reviewer had no part in developing the proof and received the fixed candidate, its input locators and the review instructions without prior findings or proposer discussion.
The inspection covered the invoked arguments and hypotheses at their points of use, including the linked conventions for the graph, exterior tests, polynomial observations and algebraic sheets.
No earlier review was used.

**Verdict.** The proof establishes the preparation and comparison with no remaining mathematical gap at the stated scope.
Independence from the off-diagonal inputs applies to the auxiliary span \(\mathcal L\) and to \(G_*\).
The full output space \(\mathcal D\) can depend on \(B_0,T\) and \(\mathcal J\).
The [polynomial test](../../claims/Yin_C_F0539_v1.md#statement) uses the original coefficients at fixed width and degree, with the area qualification there and in (3).
It does not settle planar convergence in the full Task.

### Removing the arbitrary constants

For \(r_n<n\), the objective in (4) dominates \(\max_\nu(\|H_\nu\|-\|F_\nu\|)\) by the \(n\) repeated largest singular values of each constant term.
In the switching test, condition on both versions, the matching and the outside bits.
The row and column endpoints of the oriented matching are disjoint, so restriction kills every fitted constant separately.
The changed blocks form a direct sum up to row and column permutations.
In each coefficient at most \(2r_n\) blocks can have norm strictly above \(2u_n\), since subtracting the two restricted approximants costs rank at most \(2r_n\) and error at most \(2u_n\).
The union over coefficients gives the required Hamming radius even for \(u_n=0\).
If the asserted small set \(I\) did not exist, the vertex-cover estimate would give a linear matching outside exponentially small probability on a subsequence.
The conditional Hamming ball bound would then contradict the \(n^{-4}\) quantile.

The center failures off \(I\) are independent over unordered pairs with total mean \(o(n)\).
In the [mark construction](../../claims/Yin_C_F0441_v1.md#sampling) used on color \(d\) alone, write \(b_n/n\) for the marking probability.
If either candidate on an eligible edge fails, the conditional probability of a failed center test is at least \(b_n/n\).
Thus the expected loss off \(I\) is \(o(n^2)\), and discarding edges meeting \(I\) has the same order.
Independence across pairs preserves the fixed-fraction cut margins by the cited concentration argument.
The upper counts decrease under thinning.
Since \(\sigma_d=-1\), the two passing candidates differ in the evaluated block by the sum of the directed increments times \(e_1e_1^{\mathsf T}\), bounded in norm by \(4u_n\sum_\nu |b_\nu|\) at any one fixed regular evaluation.

### The fitted shifts and the exposure order

In (5) the failed blocks are supported on \(B_0\times B_0\) and the missing constant on \(I\times I\).
Their combined rank cost is at most \(q(|B_0|+|I|)\).
Even after doubling the resulting rank in either Hermitian part of a scalar block, it is below \(n/2\) eventually.
Hence the median reads the scalar shift with error \(O(ne)\).
For a common real right null vector the total codimension cost is at most \(2p q^2r_n=o(n)\).
Compression then puts \((-H_\nu)_\nu\) within \(O(e)\) of the real range of \(\Phi\), because the positive-sign terms vanish and the negative-sign forms are real.
The least-squares residual for the medians is consequently \(O(ne)\).

At fixed tolerance the off-diagonal singular count has mean \(o(n)\) by the squared Hilbert–Schmidt assumption.
Changing one independent strict upper row and its reflection costs at most \(2q\) in the count.
Bounded differences thus give summable tails for every fixed positive fraction of \(n\), as do independent threshold counts for the diagonals by (D-trunc).
Slowly decreasing the tolerances yields the stated deterministic \(\lambda_n\) under arbitrary coupling.
Subtracting the two rank approximations to isolate \(I_n\otimes H_\nu\) costs total rank below \(n\), so \(\|H_\nu\|\le e+\lambda_n\).
When the cutoff acts, \(C_0(\lambda_n+ne)>2C_0\lambda_n+n^{-1}\) implies \(\lambda_n<ne\).
This verifies (6) also in the cutoff case and leaves the shifts determined by diagonal data and deterministic choices.

The number of retained singular vectors per coefficient covers (5), and taking their channel components and conjugates costs at most a fixed dimension factor.
Compression to \(O\) takes their ranges into \(\pi_O\mathcal L\).
The coordinate directions of \(B_0\) absorb every failed remaining block, giving (7) by the block row and column sums and \(u_n\le e\) eventually.
The exceptional probabilities here are summable.

For the first exterior range ending at \(m=\lfloor\theta n\rfloor\), the [combination argument](../../claims/Yin_C_F0419_v1.md#exterior) works on simultaneous tests of final supports of size at most \(6m\) and their subsets.
It therefore accommodates the random initial \(T_0\cup I\) once its size, including the required diagonal sites, is at most \(m/2\).
The original deterministic rates allow this and \(A_0\subseteq A\) at each sufficiently late stage.
The first test uses only \(B_0\cap A\), diagonal data and edges meeting \(A\).
After also exposing edges meeting \(T\), the interior edges retain their product law.
Testing both candidates before thinning preserves the remaining independent marks.
This reasoning never conditions those laws on the full \(B_0\) or on the value of \(e\) in (4).
In the polynomial argument the initial erasure absorbs \(B_0\), the extra old output dimensions are \(O(\dim\mathcal L+|T|)=o(n)\) at fixed width, and enumeration of \(T\) costs \(\exp(o(n))\).
Thus the original fixed positive dimension margins survive, including the degree-one case with bounded sources outside \(A\).

### The field system and area comparison

At zero shifts, a homogeneous difference \(X\) satisfies \(Xe_1=0\) and intertwines the tuple with itself through \((X^{\mathsf T},X)\).
[Strict expansion on regular sheets](../../claims/Yin_C_F0493_v1.md#statement) forces this pair to be scalar, so \(X=0\).
This gives rank \(q(q-1)\) on the free entries, with the empty system giving \(G_*=I\) for \(q=1\).
The chosen determinant and the determinant of the solution numerator are nonzero at zero shifts as field elements.
Their zeros and poles exclude only finitely many base points by the [field zero test](../../claims/Yin_C_F0423_v1.md#curve).
On compact regular sets the cutoff forces uniform convergence to the zero-shift formulas, giving bounded degrees and uniformly controlled denominators for both matrices.
One can include the finitely many coefficient entries among the fixed field generators, so the cleared residuals lie in a fixed finite complex span and (8) holds up to \(O(h)\) there.
Subtracting the shifted noise equations from the drift equation gives \(G_*^{-1}K_0G_*^{\mathsf T}=K_0-\phi+O(h)\).
The off-diagonal norm bound \(n^2\) fails with probability \(O(n^{-3})\) by the second moments.
The bounded ordinary diagonals and (7) now give (1) after right multiplication by \(G_*^{-\mathsf T}\).

On one chart and sheet with a fixed positive lower bound on bad area, a unit combination of the basis functions cannot approach zero uniformly on sets of that area.
Otherwise compactness would give a nonzero combination vanishing on a positive-area set, contrary to the field zero test.
Successive choices against unit annihilators of the previous evaluation rows give a uniformly bounded inverse.
The first interpolation combines at most \(p\) rank-\(s_n\) matrices per coefficient and allows arbitrary constant matrices, proving \(e\le C L_n h_0\).

At each point of that same set, subtracting the approximation to \(F-I_n\otimes\phi\) from the last test in (2) costs rank at most \(p r_n+s_n<n\) eventually.
With \(U=G^{-1}K_0R-K_0\), this gives \(\|U+\phi\|\le C n L_n h_0\).
The exact identity
\[
 D_1R-G\widetilde D_1
   =G(U+\phi)+\sum_j d_j(K_jR-GK_j)
\]
bounds this residual by \(C n L_n^2 h_0\).
Transposition interchanges the pair with the indicated signs.
For \(Q=(G+R^{\mathsf T})/2\), replacing \(Q\) by \(Q+(e_1-Qe_1)e_1^{\mathsf T}\) costs at most \(L_n h_0\) and enforces both normalizations in the transposed pair.
The square inverse transfers the residual bound to \(G_*\), and interpolation in the cleared basis gives \(h\le C n L_n^2 h_0\).
For \(\epsilon>0\) this forces \(1\le C n L_n^2 e^{-\xi n}\), impossible for each fixed \(\xi>0\).
For \(\epsilon=0\) the comparison is automatic.
No lower bound on \(\theta\), regularity of the trial fits or choice of sites depending on \(s_n,L_n\) enters this argument.

### Source check

I checked and accept Coste's Theorem 2.6 in the [October 2002 text](../../literature/pdf/Cos00--october-2002.pdf#page=29), printed p. 28, for the first-order descriptions with real parameters.
Real and imaginary coordinates, ordered singular values via unitary decompositions, compact minimization with lexicographic ties and existence of admissible fits all use finite real formulas at each size.
Projection of each selected coordinate test gives Borel choices, and the fit tests pull back measurably along the sheet evaluations.
I checked the statement and its local application, without re-auditing the underlying projection theorem.
I found no unresolved source issue in the inspected uses.
The earlier project proofs were checked at the interfaces used here, without a new full-chain review of their other conclusions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Preparation](../../claims/Yin_C_F0559_v1.md#statement) | All assumptions, field transform, sites, visibility, projected defect and marked graph. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_F0559_v1.md#comparison) | All quantifiers of (2) and (3), including arbitrary pointwise fits and the exceptional base area. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0559_v1.md#argument) | Complete proof through the area comparison, including the minimum, switching and (5). |
| [Finding](#finding) | [Shifts](../../claims/Yin_C_F0559_v1.md#shifts) | Median and real fit, cutoff, independent span, enlargement and (7). |
| [Finding](#finding) | [System](../../claims/Yin_C_F0559_v1.md#system) | Square subsystem, coefficient residual, denominators and (10). |
| [Finding](#finding) | [Area](../../claims/Yin_C_F0559_v1.md#area) | Both interpolations, transpose averaging, measurability and contradiction. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, off-diagonal and diagonal conditions, arbitrary coupling. |
| [Finding](#finding) | [Planar objective](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of this preparatory result only. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0502_v1.md#statement) | Original size and revelation guarantees. |
| [Finding](#finding) | [Numerical preparation](../../claims/Yin_C_F0545_v1.md#statement) | Exact graph and observation requirements. |
| [Finding](#finding) | [Switches](../../claims/Yin_C_F0545_v1.md#argument) | Matching probability and conditional Hamming bound. |
| [Finding](#finding) | [Centers](../../claims/Yin_C_F0545_v1.md#centers) | Endpoint count, range formula and candidate thinning. |
| [Finding](#finding) | [Enlargement](../../claims/Yin_C_F0545_v1.md#sites) | Simultaneous exterior estimates, schedule and exposure. |
| [Finding](#finding) | [Visibility](../../claims/Yin_C_F0545_v1.md#visibility) | Original polynomial test with extra output directions. |
| [Finding](#finding) | [Pairs](../../claims/Yin_C_F0424_v1.md#pairs) | Scalar kernel at zero shifts. |
| [Finding](#finding) | [Square system](../../claims/Yin_C_F0421_v3.md#basis) | Selection over the field and compact inverse bounds. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_F0550_v1.md#threshold) | Uniform evaluation on sets of positive area. |
| [Finding](#finding) | [Coste](../literature/Cos00/readme.md#ordered-real-field) | Theorem 2.6 and its application to measurability. |
