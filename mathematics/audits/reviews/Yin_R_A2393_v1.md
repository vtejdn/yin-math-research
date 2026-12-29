---
author: Yin
---

# Lifting convex decompositions of limiting ranks at a prescribed trace

## Finding

At 2026-12-29T19:17 UTC a separate agent for Yin independently reviewed the entire [statement](../../claims/Yin_C_A2422_v1.md#statement) and [argument](../../claims/Yin_C_A2422_v1.md#argument) of C2422 v1, Git blob c1fe1c2657f3393584fac487f33cb4c5e22700a9.
The reviewer had no part in development and received the fixed Claim, its mathematical inputs, applicable rules and the [A0009 v6 contract](../../tasks/Yin_T_A0009_v6.md#contract) for scope, without prior verdicts on C2422, development discussions or author defenses.
After forming initial findings, the reviewer compared the earlier inputs with [R940](Yin_R_A0940_v1.md#finding), [R949](Yin_R_A0949_v1.md#finding), [R935](Yin_R_A0935_v1.md#finding) and [R2389](Yin_R_A2389_v1.md#finding).

**The proof establishes (1), (2) and all their stated consequences for both model classes.**
The comparison concerns tracial laws and Sylvester ranks on the specified free group algebras.
Completion of the Task lies outside this finding.

### Topologies and normalization

Word moments determine a tracial state by linearity and norm density, and their topology on states is the weak-star topology by the uniform state norm bound.
The tracial conditions are closed, and the tracial GNS representation supplies a faithful normal trace on its von Neumann closure since the commuting right action has a cyclic trace vector.
The rank axioms are closed conditions in the product of intervals bounded by the smaller matrix size.
This proves compactness, including for uncountable \(I\) and \(k\).

For each fixed \(X\) the summed traces of \(h_m(X^*X)\) are continuous in moments by polynomial approximation on \([0,\|X\|^2]\) using the full group norm at matrix level.
Normality gives the support trace as their increasing limit.
This proves lower semicontinuity and the closed inequality \(r_\tau(X)\le r(X)\) on \(K\).
It also identifies ranks in every realization of a law and gives affinity on direct sums.
Repeating two matrix models of sizes \(a,b\) gives weights \(ha/(ha+lb)\) dense in \([0,1]\) as positive integers \(h,l\) vary.
Thus each joint closure is convex, and both projections are compact convex sets.

### The quotient and the two rank components

The neighborhood filter with the extra integer coordinate gives both limits without a countable neighborhood basis.
Each entry rank is bounded by the matrix rank, which is bounded by the sum of the entry ranks.
Together with the product bound these inequalities give the quotient operations, faithfulness and continuity at all finite sizes, even for unbounded representatives.
For the chosen subsequence every finite prefix of length \(n\) survives on a set in the ultrafilter, and the distance from its last term to the selected representative there is at most \(\sum_{l\ge n}2^{-l}\).
This gives completeness.

In (3) the first and last terms become \(aa^*(X^*-Y^*)(1-Yb)\) and \((aX-1)(Y^*-X^*)b^*b\), since \(Y^*(1-Yb)=(aX-1)X^*=0\).
Each term costs at most the rank of \(X-Y\).
The inverse equations therefore pass to the quotient and the rank closure.
Two projections with the same image fix one another's images and hence coincide by taking adjoints.
This gives uniqueness of the inverse between supports and shows that taking supports of representatives lifts projections.

For \(S=[B\ C]\) the full kernel has projection \(1-S^\dagger S\).
The kernel of projection to the retained coordinates on this summand is the embedded kernel of \(C\).
Subtracting dimensions gives \(\#x-d(S)+d(C)\), with the projected image obtained by taking a left support.
Conversely the two inverse graph equations prescribe \(y\) on the initial support and \(Xy=XX^\dagger x\).
They give a unique output with witnesses on \(D\).
Conjugation stability of \(k\) allows adjoints in every finite expression to be moved back to \(A\).
Thus projection images and restricted graphs over \(D_0\) have the required formulas.

The universal module calculation in C982 gives monotonicity under formal inclusion, and the witness ranks cancel in the projection and kernel identity.
Scaling uses \(n s(1)\) for \(n\) free variables, with mass zero forcing the zero rank.
For an inclusion on \(D\) alone, intersecting with the larger formula has zero dimension cost for \(r\).
The separate costs for \(s\) and \(r-s\) are nonnegative and sum to zero.
This gives well-defined dimensions on actual images even when \(A\to D\) has a kernel.
Projecting a restricted graph in both directions gives the image and kernel identity, hence both product bounds.
Direct products give block additivity.
Projecting the image of an upper triangular block matrix onto its lower output gives the second diagonal image with kernel containing the first.
The resulting ranks extend the original ones by the unrestricted image formula, and their variations are bounded by \(d(X-Y)\), so they extend to \(E\) with sum \(d\).

### Comparison and realization of the cuts

The proof reestablishes the needed comparison from C991 inside \(E\).
For two finite joins above a fixed finite join, comparison with their common join bounds their distance by twice the remaining gap to the supremum of ranks.
The limit is the least upper bound by continuity of multiplication.
The kernel of \((1-z)L\) contains each range defining the central support \(z\), hence their join.
Applying this also to \(L^*\) gives commutation, and matrix units force a repeated central entry.

In the maximal matching each nonzero pair has a positive common rank and the finite sums are bounded by the ambient size.
Thus only countably many nonzero pairs occur.
The tails of both maps tend to zero in rank and the cross products vanish by orthogonality.
The limits remain inverses on the sums.
A nonzero residual corner would match its two supports, so the residual \(q_0\) vanishes on the central support \(z\) of \(p_0\).
Every Sylvester rank respects these equivalences by factorization and adds on orthogonal idempotents by mutual factorization with their block diagonal.
On \(1-z\) the matched part of \(p\) embeds in \(q\) and exhausts \(p\), so \(\widetilde s((1-z)p)\le\widetilde s((1-z)q)\).
On \(z\) the reverse embedding gives \(\widetilde s(zp)-\widetilde s(zq)\le d(zp)-d(zq)\) by the complementary rank.
This tests every rational functional after clearing denominators and passing to supports.
Strict separation from the closed convex hull would already occur on finitely many coordinates, where uniform size bounds allow rational approximation preserving the gap.

For each generator the two off-diagonal ranks tend to zero separately.
The initial and final projections of the isometry on the indicated kernel have equal traces after every central cut of the corner.
So do their complements, which are equivalent by comparison and faithfulness.
Extending on both corners changes the unitary by rank at most the sum of the two off-diagonal ranks.
Freeness of the generating group permits these choices independently for all letters.
Telescoping bounds every fixed word error in rank, also for inverse letters, and its trace norm is at most twice that rank.
The two normalized corner models have limits along the ultrafilter in \(K\) whenever the respective limiting weights are positive.
Vanishing weights contribute zero in every coordinate.
Thus the moments add to the original \(\tau\) and the ranks restrict to the two cuts.

The multiples of \(K\) by weights in \([0,1]\) form a compact convex set by continuity and weighted averaging.
Intersecting it with its reflection about \((\tau,r)/2\) gives exactly the subpairs.
Their rank projection is closed and convex, so it contains \(s\), with weight \(s(1)\).
This proves (1).
Any face containing \((\tau,r)\) contains both lifted components, proving the face projection assertion.
A nontrivial rank decomposition therefore excludes extremality of the pair, while for an extreme rank all decompositions remain in its fiber.
The character at \(2\) is allowed in \(P\) and kills \(u-2\), invertible at every unitary model, proving properness.

### The greatest rank and both approximation arguments

The existence of a normalized rank implies invariant basis number by testing inverse rectangular matrices.
The extension theorem of Jiang and Li therefore applies to the unital \(k\)-algebra \(A\) and \(\mathbb C\otimes_k A=\mathbb C F_I\).
Every extended rank agrees on scalar matrices with ordinary rank by elimination.
C977 uses unit pivots even for inverse letters, and its free Haar rank thus dominates every competitor on each finite alphabet.
The group trace restricts to that same trace on the subgroup.
This gives \(g\) on the whole algebra, and pointwise maximal values force equality in both components of any proper decomposition.

For the general case the scalar free product with \(L(F_2)\) preserves the input law.
On the reduced tensors involving the nonscalar second algebra, conjugation by powers of a Haar unitary in the first algebra tends weakly to zero by the outside tensor factors.
A central element therefore lies in the first algebra.
Its centered part commutes with any nonzero centered second letter, yet the two ordered products are orthogonal in \(L^2\) with norm the product of the two \(L^2\) norms.
This proves factoriality as in C2419, including the construction of \(L(F_2)\) from two circle algebras for scalar input.
The complex coefficient ring in C975 and C976 already contains all scalars with the generating list consisting of \(1\).
Thus C977 gives norm approximation in this factor with simultaneous equality of ranks on the finite alphabet.
Every basic neighborhood uses finitely many letters, and unused letters can be set to one.

For the matrix case each partial generator action along the finitely many paths is injective and extends to a permutation of their union.
Every specified nonidentity word moves the identity in this action, so the regular representation of the finite image has the required zero moments.
Lower semicontinuity and the upper bound \(g\) give simultaneous rank approximation on finite lists.
Amplification to a common size preserves normalized ranks and moments.
The product of witnessing minors along the unitary exponential paths is analytic and nonzero at the first tuple, so it stays nonzero at points arbitrarily close to the second.
Zero rank thresholds require no minor.
This gives both approximations together and proves (2).
The fiber over \(g\) is a closed face by extremality, with inverse to trace projection given by \(\tau\mapsto(\tau,g)\).
For a generator \(u\), the regular shift has no nonzero invariant square-summable vector, so \(g(u-1)=1\) while the trivial character gives zero.

The reviewer checked the applicable statements in Jiang–Li arXiv v2 and the undated Anantharaman–Popa draft and accepts them at the uses below.
The other textbook and relative inverse inputs were checked against the cited source records.
This review uses the earlier Claims at the stated interfaces and does not re-audit the original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2422_v1.md#statement) | Both joint closures, all fields and index sets specified, decompositions in the full rank space, faces, extremality, greatest rank, fibers and pointwise inequality. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2422_v1.md#argument) | Whole proof including (1)–(4), the quotient, formula dimensions, comparison, separation, corner corrections, topology and both simultaneous approximations. |
| [Finding](#finding) | [A0009 v6](../../tasks/Yin_T_A0009_v6.md#contract) | Analytic and tracial comparison of free unitary laws with algebraic ranks only. |
| [Finding](#finding) | [C982](../../claims/Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Dimensions on projected systems, formal inclusions, projection kernels and matrix images. |
| [Finding](#finding) | [C991](../../claims/Yin_C_A0991_v1.md#decision-reviewed-tracial-interval) | Transport of both cone components and comparison by matched pieces, checked anew in the rank quotient. |
| [Finding](#finding) | [C977](../../claims/Yin_C_A0977_v1.md#decision-reviewed-internal-free-ranks) | Scalar coefficients, greatest rank on finitely generated free group algebras and simultaneous norm-dense realization in a factor. |
| [Finding](#finding) | [C975](../../claims/Yin_C_A0975_v1.md#maximizing-all-ranks-at-once) | Unitary norm domain and quantification over complex scalar coefficients. |
| [Finding](#finding) | [C976](../../claims/Yin_C_A0976_v1.md#a-pencil-with-coefficients-on-the-left) | Common pencil minimum for free Haar letters and simultaneous factor realizations used by C977. |
| [Finding](#finding) | [C2419](../../claims/Yin_C_A2419_v1.md#decision-reviewed-rank-cost) | Reduced word test with a diffuse first algebra and the extension to a nonscalar second algebra. |
| [Finding](#finding) | [C839](../../claims/Yin_C_A0839_v1.md#gluing-the-tracial-data) | Trace-preserving free product over scalars and orthogonality of centered tensors. |
| [Finding](#finding) | [JL21](../literature/JL21/Yin_U002.md#jl21-u002) | Examples 3.5 and 5.5, Remark 5.6 and Theorem 6.7 for normalized field extension. |
| [Finding](#finding) | [AP18](../../literature/pdf/AP18.pdf#page=44) | Theorem 2.4.8 for subequivalence after central cuts of the original corners. |
| [Finding](#finding) | [AP18 free products](../../literature/pdf/AP18.pdf#page=80) | Lemma 5.3.6 and Corollary 5.3.8 on PDF pages 80–81 for the factoriality argument. |
| [Finding](#finding) | [Con90](../literature/Con90/readme.md#yin) | Convex separation, state space, polynomial approximation and continuous functional calculus. |
| [Finding](#finding) | [Mun00](../literature/Mun00/readme.md#yin) | Product compactness and pointwise convergence for arbitrary index sets. |
| [Finding](#finding) | [JZ19 U001](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Relative inverses, adjoints and support conventions. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Inverse graph and projection identities on columns. |
