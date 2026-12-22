---
author: Yin
---

# Independent review of attainment and projection distance for bounded matrix size

## Finding

At 2026-12-22T09:08 UTC I found that the [argument of C1262 v1](../../claims/Yin_C_A1262_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1262_v1.md#statement).
Both logarithmic orders hold with absolute comparison constants.
The argument makes no assertion of optimal constants.
I reviewed Git blob fe8ec97071a771fb6bedca63e40e689d161de10e for Yin as an isolated agent with no role in proof development.
I formed my initial findings from the statement, argument, necessary mathematical inputs and source passages before consulting assessments or prior proof reviews.
I then checked the selected decisions and the coverage of [R1212](Yin_R_A1212_v1.md#finding), [R1208](Yin_R_A1208_v1.md#finding), [R1207](Yin_R_A1207_v1.md#finding) and [R1204](Yin_R_A1204_v1.md#finding).
I used those findings for the supporting results at the scopes below and checked their applications here.
This review makes no Task completion judgment.

### Matrix units

If the diagonal sum misses part of the central support, a polar part from the first diagonal into the remainder gives one more equivalent projection after restricting and copying its initial projection.
If the first corner is nonabelian the same copying procedure gives \(2k>k\) equivalent projections.
These contradictions prove that a largest system fills a central summand with abelian coefficient algebra.
The argument applies to every nonzero central remainder, and the bounded product at each fixed \(k\) combines even uncountably many summands.
Conversely a character detecting a nonzero entry of the first diagonal projection preserves a nonzero system, since its image still satisfies the matrix unit identities.

If the finite matrix summands have unbounded sizes, one can select distinct summands of increasing size and restrict to the required number of units in each.
On the residual part without abelian projections each split leaves one nonzero projection for the next stage while the other can be split repeatedly to obtain arbitrarily many equivalent subprojections.
In the abelian projection case any central part missed by the support of the complement of finitely many copies would be an excluded finite matrix summand.
The orthogonal sum of partial isometries converges strongly since the squared norms on each vector sum to at most its squared norm.
The missing initial part has central support orthogonal to that of the used initial part by abelianness, hence also to that of the used final part.
Full central support of the complement therefore gives an extension if the initial projection is incomplete.
These alternatives give the required countably many disjoint corners without a countability hypothesis on the algebra.

### The fitting bound and its necessity

The entrywise minimum in (3) uses finite densities, as needed for the bounded approximants.
At a zero denominator every choice minimizes the term.
Sorting \(tc a_i\) and \((1-t)b_j\) in increasing order with columns first at ties implements the strict comparison, including the zero pair.
Every retained pair separates at precisely one depth, where disjoint row and column sets give one contraction on the operator norm unit ball.
Integration gives the bound independently of \(c\).

On the active central support the inequality \(H\le k\operatorname{diag}(H_{ii})\) gives domination by \(k\sigma\), since each diagonal contribution is bounded by the corresponding central evaluation.
The order and inverse in C1256 give \(0\le b\le k/(1+k)\) and thus a density bounded by \(k\).
The inactive part contributes zero, including when both functionals vanish.
Common central partitions approximate all the entries in norm by refinement.
Finiteness of the trace gives convergence of the functionals in predual norm, and the approximating marks and fitted elements have bounded norms on a tail.
Consequently the cost errors on this tail tend uniformly to zero on bounded balls.
For each vector the norm squares of \((y-x)\zeta\) and \(x^*\zeta\) are weak operator lower semicontinuous in \(x\).
The vector sum formula gives this property for both terms of the cost by finite subsums.
Thus each fixed competitor, approximated on the same partitions, bounds the cost of the cluster point from above.
Weak operator closed balls also give the limiting norm bound.

For general normal weights the two nets from C1253 are jointly directed by the product order.
Every approximate minimum is at most the original finite infimum.
An upper index for any finite list gives a minimizing point in all the corresponding closed sublevels inside the same compact ball, even for radius zero.
At a common point the supremum of the approximate costs equals the original cost.
No density assumption on the finite ideals enters this argument.

Integration by parts gives Fourier coefficient \(1/l\) at \(l\ne0\) and the multiplier has mean zero, so the compression bound for \(Y\) has the stated sign and normalization.
Opposite diagonals in the constant-vector pairing have net magnitude \((4^l-1)/(4^l+1)\ge3/5\) times the harmonic factor, all with the same sign.
Restricting to \(l\le k/2\) gives the asserted logarithmic growth.
Compression to the orthonormal family satisfies the square inequality for both \(x\) and \(x^*\), with equality for embedded matrices.
The faithful matrix density makes the minimum unique, so every global minimizer must compress to that matrix and obey the same lower norm bound.

### Projection distances and failure of attainment

For a step density, C1257 gives the scale \(a_i\) at translate \(-\log a_i\) whenever \(a_i>0\).
The projection of the extended trace and all its translates commute with the algebra.
In (4) the summands are orthogonal and decreasing, and trace compression gives exactly the desired functional.
In the overlap the smaller translate contributes \(\min(a_i,b_j)\) times the trace of the product of the two spectral projections, using cyclicity with finite trace projections.
Zero eigenvalues contribute no overlap.
The predual distance and the squared projection distance therefore have the same central trace factors in their respective matrix sums.
C1261 (7) applies on each piece, with \(D^2=\delta\) for scalar pieces.
C1261 (1) gives convergence of each approximating projection in trace \(L^2\), since the masses are bounded and \(t\log(1/t)\to0\) as \(t\downarrow0\).

For the corner lift, contractivity and the isometric right inverse give equality of predual distances.
Faithfulness of the core trace forces the vector state's projection under \(e_{11}\), which is fixed by the flow.
The identity \(w_u^*w_v=\langle u,v\rangle e_{11}\) gives orthogonality within one eigenbasis and the factor \(|\langle u,v\rangle|^2\) in a mixed trace.
Nesting gives the same minimum coefficient as for matrix states, so C1261 (2) transfers at each exact distance, including \(2\).
For unbounded size one can take \(n\ge 2/\delta\) within this one algebra.
The resulting ratio diverges as \(\delta\downarrow0\), ruling out item 4.
For finite \(d\) taking the better of the dimension and general bounds gives (2).

The orthogonal sum of marks is bounded by \(\pi\) and the state sum is normal of mass one.
The first \(N\) minimizing blocks attain their individual minima and the remaining cost is bounded by \(\pi^2 2^{-N}\).
Thus the weighted sum of minima is the infimum.
Every coefficient is positive, so equality forces all the compressions to be the unique optimizing matrices, contradicting their unbounded norms.
On the product every nonzero positive element has a nonzero coordinate, which proves faithfulness there.

### Sources and attribution

I verified the declared external statements and their applicability and found no unresolved source issue at these uses.
I accepted established results without re-auditing their full proofs.
In the undated AP18 author draft, Propositions 2.2.1 and 2.2.4, Corollaries 2.2.2 and 2.3.2, Proposition 2.4.2 and Lemma 2.4.6 cover the spectral, polar, compactness and central support steps.
In Hiai's arXiv v1, [Theorem 7.2 (i), (v) and (vi)](../../literature/pdf/Hia20--arxiv-v1.pdf#page=63) applies on the given concrete algebra even without semifiniteness.
In Blackadar's author revision of 8 February 2017, II.2.2.4 applies to each abelian coefficient algebra.

For attribution, [Blackadar III.1.5.12 and Proposition III.1.5.14, p. 250](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=258) give the equivalence within item 1, explicitly allowing nonunital matrix inclusions.
[AP18, Proposition 5.5.2](../../literature/pdf/AP18.pdf#page=83) gives the subequivalence of the abelian projection to a projection of full central support.
The proof of [Proposition 5.5.8](../../literature/pdf/AP18.pdf#page=85) uses the same splitting of a nonabelian corner.
For the finite discrete Hilbert transform I checked the Fourier calculation against [F0131 (24)](../../claims/Yin_C_F0131_v1.md#5-a-uniform-bound-for-the-input-matrices).
In [MV74, p. 73](../../literature/pdf/MV74.pdf#page=1) Montgomery and Vaughan give \(2\pi\) in (1.1) and credit Schur with \(\pi\) in the following sentence.
Their Theorem 2, (1.6) on p. 74, also gives \(\pi\) for consecutive integers of spacing one.
The skew-adjoint matrix has the same norm as its self-adjoint multiple by \(\mathrm i\), so the bound for the quadratic form gives precisely the norm estimate.
These comparisons identify results proved locally in C1262.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1262_v1.md#statement) | All four conditions, the norm and distance bounds, both sharp orders and the single-state examples. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1262_v1.md#argument) | Whole argument including disjoint corners, bounded approximations, compact intersection, lifted projections and nonattainment. |
| [Finding](#finding) | [C1261](../../claims/Yin_C_A1261_v1.md#decision-reviewed-logarithmic-modulus) | General modulus for bounded functionals, exact-distance matrix examples, overlap formula and dyadic operator bound. |
| [Finding](#finding) | [C1257](../../claims/Yin_C_A1257_v1.md#decision-reviewed-decreasing-projection) | Unique decreasing projection, trace criterion, compression and translation sign. |
| [Finding](#finding) | [C1256](../../claims/Yin_C_A1256_v1.md#decision-reviewed-bounded-densities) | Order and regularized inverse for domination by a multiple of the active finite trace. |
| [Finding](#finding) | [C1253](../../claims/Yin_C_A1253_v1.md#decision-reviewed-weights) | Common pointwise approximation from below by bounded normal positive functionals. |
| [Finding](#finding) | [Hia20 U001](../literature/Hia20/Yin_U001.md#dominated-normal-functionals) | Positive vector sums and weak operator lower semicontinuity of the two squares. |
| [Finding](#finding) | [AP18, Sections 2.2–2.4](../../literature/pdf/AP18.pdf#page=38) | Bounded spectral calculus, polar parts, compactness, joins and central support, printed pp. 32–37. |
| [Finding](#finding) | [Blackadar II.2.2.4](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=70) | Separation by characters for abelian coefficient algebras. |
| [Finding](#finding) | [Blackadar III.1.5.14](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=258) | Attribution only, bounded matrix size and type I summands of bounded degree. |
| [Finding](#finding) | [AP18, Section 5.5](../../literature/pdf/AP18.pdf#page=83) | Attribution only, abelian subequivalence and the splitting step on pp. 77 and 79. |
| [Finding](#finding) | [F0131 (24)](../../claims/Yin_C_F0131_v1.md#5-a-uniform-bound-for-the-input-matrices) | Comparison only, Fourier normalization and source identification for the finite Hilbert inequality. |
| [Finding](#finding) | [MV74](../../literature/pdf/MV74.pdf#page=1) | Attribution only, discussion following (1.1) and Theorem 2, (1.6), pp. 73–74. |
