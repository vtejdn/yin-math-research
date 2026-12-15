---
author: Yin
---

# Independent review of the determinant criterion for free quotients

## Finding

At 2026-12-15T19:58 UTC I independently reviewed for Yin the entire [C677 v1 candidate](../../claims/Yin_C_A0677_v1.md#decision-initial) at Git blob `10dadea3b10e3c8b4dd56fc85c544b2d2bdeed4d`.
I worked in a separate agent context and took no part in development or repair.
I received the fixed input and scope without the proposer's discussions, working drafts, defenses or prior verdicts.
I formed my findings from the candidate, the two questions below, the necessary mathematical inputs and the indicated source passages before consulting the earlier independent reviews.

The proof establishes all four equivalent conditions and the finite negative witness under \(D(\Gamma)\).
It uses the actual regular closure, left convolution, the sum of canonical traces on matrix diagonals and zero omitted.
The [A0007 v4 contract](../../tasks/Yin_T_A0007_v4.md#contract) concerns every hyperlinear group, and this result supplies neither an invariant height for all relevant actions nor a hyperlinear counterexample.
I read the introductory reference to [A0008 v2](../../tasks/Yin_T_A0008_v2.md#original-question) as bearing on its product question through the trivial action, for which \(D(\Gamma\times F)\) is equivalent to \(D(\Gamma)\).
That contract asks about arbitrary direct factors and modular and \(p\)-adic conditions, with no general extension question as such.
This finding covers the Claim only.

### The action and the finite inequalities

Sending each free generator to a lift gives a homomorphic section since the composite to the quotient fixes the basis.
On the regular representations a group automorphism permutes the basis and fixes the identity vector, so it preserves trace, supports and relative inverses.
Restriction of a height from \(P\) gives the required invariance on \(\Gamma\) by inner invariance under the lifts.
An invariant height respects the formal relations, hence summing C676 (1) gives (2).
The bijection of superspaces preserves both summands in the infimum of C676 (4), yielding invariant \(L_M\) for every \(M>1\).

For the reverse use of (2), write \(K,K'\) for the kernels of \(T,T^*\) on the full spaces.
The two closed images are \((K')^\perp,K^\perp\) by adjunction.
The two addition maps on \(K\oplus K^\perp\) and \(K'\oplus(K')^\perp\) have full images, zero kernels and cost zero.
For these four maps the input and output classes agree by the direct sum and zero relations, without identifying an internal orthogonal sum with a coordinate sum.
Their total cost is \(2\mathcal P_\Gamma(T)\), including the possible value \(-\infty\), proving \(D(\Gamma)\).
Padding by zeros now gives integral determinant class for rectangles, so C516 with \(K=\mathbb Q\) makes every restricted cost finite.

Apply the finite elimination of C676 first to signed values, including the individual generator equations but leaving full-space normalization for later.
The variable coefficients stay rational through elimination even when the costs are irrational.
An infeasible system thus gives an integral nonnegative combination after clearing denominators and writing equalities in both directions.
Only the map inequalities carry cost, and the remaining relations vanish in (1), so the repeated maps satisfy the antecedent of (2) with negative cost.
No realization of a formal equality by a single simultaneous transport is needed.
Subtracting a multiple of dimension preserves each transport equation, as does averaging with the complementary assignment once the equations on the corresponding complements are imposed.
Each finite demand therefore admits the same finite enlargements for normalization, symmetry, nonnegativity and the coordinate bounds as in C676.
The generator equations are closed in that compact product and imply invariance under inverses by substitution, hence under every word.
This proves \(4\Rightarrow2\), and the finiteness just proved makes the negation of 4 under \(D(\Gamma)\) a witness with a real negative sum.

### The two estimates on the tree

For any one matrix only finitely many basis letters occur.
Right cosets preserve its singular law on passing to the smaller semidirect product, and each chosen \(L_M\) remains invariant under the restricted action.
The case of a trivial quotient follows from C676.
In (3) the transition from \(z\) to \(x\) uses \(g=xz^{-1}\), since \(A_g gz\gamma=x\alpha_{x^{-1}}(A_g)\gamma\) on each coefficient.
Right translation by \(s\) fixes \(g\) and applies \(\alpha_{s^{-1}}\) throughout.
This commutes with forming the adjoint image projection, up to a coordinate permutation, so the resulting row values are invariant.
Unused coordinates contribute zero.
For conditioning spaces \(V\subseteq V'\) and new row space \(U\), the intersection of \(U+V\) with \(V'\) contains \(V\).
Submodularity and monotonicity therefore bound the increment at \(V'\) by that at \(V\).

Enlarge the lists in order of increasing word length.
For a reduced word \(ua\) with last letter \(a\), the input at \(uz\) is already present at every \(z\) when the input at \(uax\) is added to each list at \(x\).
Among the \(2b\) increments bounded by \(\delta\), one vanishes in the pair indexed by the positive generator among \(a,a^{-1}\).
The subtraction of \((2b-1)\delta\) therefore prevents any increase.
The enlarged input ball contains every input \(g^{-1}x\) required by the corresponding output indices \(x\), and each input site contributes \(k\log M\).
For a ball of size \(N\), the overlaps with its positive right translates count its \(N-1\) internal edges once, leaving \(2bN-(N-1)-(2b-1)N=1\).
This proves (4), also for one generator.

Both decompositions by random order telescope, the second with all outputs on the set held fixed.
Restricting a uniform order gives a uniform order and can only remove conditioning rows, including the excess outputs in the second decomposition.
Consequently either copy at an overlap bounds the contribution on the union from above.
The two copies correspond to the ends \(x,xs^{-1}\) of one edge of the right multiplication tree.
Discarding the child copy once per edge leaves \(2b-1\) copies at each nonroot vertex and \(2b\) at the root, also when the ball consists just of the root.
Applying the resulting bounds to \(h_1,h_2\) and using \(h_3=h_1+h_2\) gives (5) without assuming submodularity of \(h_2\).

### Trace and logarithmic estimates

For a monomial of degree \(m>0\), the difference of compressed traces retains precisely walks visiting the root with all other sites predecessors.
Each step is left multiplication by a word of bounded length, so every such walk fits once \(r\) reaches \(m\) times that bound.
The distinguished starting point makes the right translation action on walks free.
Each distinct visited site gives exactly one translate meeting the root there, with the same trace weight by (3).
For \(e\) distinct sites the probability of the root being last is \(1/e\), even with repeated visits.
This leaves one weight per orbit, the weight at the unique start at the identity, which recovers the group trace.
The constant term contributes \(k\) for the added site.

Positive invertibility gives \(q=\|I-C/a\|<1\) for the stated scaling and the same norm bound on compressions.
The defect after zero padding is supported on one block row and column, hence has von Neumann rank at most \(2k\) and norm at most \(2q\).
Every term telescoping the powers has rank at most \(2k\) and norm at most \(2q^m\).
Compressing inside the trace to its range projection bounds its absolute trace by \(4kq^m\).
After summing \(m\) terms and dividing by \(m\), this gives a summable majorant independent of the ball, proving (6).

Only the original \(T\) needs to supply the integral adjoint in C676 (2).
Replacing it on the right of that estimate by \(T'\) preserves its restriction to \(W^\perp\).
Since \(D\) kills \(W^\perp\), the inverse of \(I+M^2D^*D\) equals the identity there and is positive on the other summand.
Conjugating this order by \(T'\) and using monotonicity of the logarithm gives the Schur comparison in (7).
Indeed \(I-M^2D^*(I+M^2DD^*)^{-1}D=(I+M^2D^*D)^{-1}\) by multiplication.
The identity shifts give invertible pivots, and bounded elimination yields the difference of summed logarithms, including the empty first block by direct evaluation.

For \(C_1\) the conditioned output rows annihilate the required complement.
For \(C_2\) choose \(R\) to contain \(B_r\) and all output sites used by the rows of \(Q\) there.
Restricting the input order to \(B_r\) while retaining all outputs in \(B_R\) increases or preserves the conditional value.
On the resulting complement each predecessor input vanishes and every row of \(QA\) at the selected sites vanishes.
Thus the predecessor residuals vanish and the root residual agrees with the root input even for complex \(Q\).
In both cases the row products sum over all intermediate input sites before compression.
This proves the bound by the two \(J_r\) for each fixed \(r,M,Q\), with no uniform choice of \(R\) needed.

Take the limit in \(r\) before approximating \(Q_\delta\) in norm, keeping \(M,\delta\) fixed for that approximation.
The residual Gram matrices with the identity added stay bounded below by the identity.
On the spectrum of \(A^*A\), \(\delta/(t+\delta)\) lies in \([0,1]\) and tends pointwise to the indicator of zero.
Bounded convergence gives the correction \(\nu\log(1+M^2)/2\) in (8) without norm convergence to the kernel projection.
Polar decomposition gives both positive singular laws and equal nullities for this square matrix.
After subtraction, the positive singular values contribute the integral of \(\log(t^2+M^{-2})/2\), and the remaining term is \(\nu\log(1+M^{-2})/2\).
Along an increasing unbounded sequence of allowed \(M\), subtracting the integrand from its first bounded value permits monotone convergence even for a potential limit \(-\infty\).
The nonnegative lower bound excludes that limit and gives \(D(P)\), including singular matrices.

### Sources and scope of reuse

Restoring only the initial selection and dropping the later decision reproduced the reviewed candidate hashes for [C676 in R627](Yin_R_A0627_v1.md#finding), [C675 in R626](Yin_R_A0626_v1.md#finding), [C516 in R459](Yin_R_A0459_v1.md#finding) and [C481 in R423](Yin_R_A0423_v1.md#finding).
I reuse their independent coverage for the height criterion and finite constraints, its support and stabilization arguments, the two logarithmic tails and graph construction, and the earlier coset and tree calculations, respectively.
The transported equations, arbitrary free rank, random order identity and residual comparison were checked here.
In particular C675 (2) alone gives no inequality for equality modulo the new transports.

I checked [Haagerup and Schultz, author edition, Proposition 2.24, pp. 22–23](../../literature/pdf/HS07--author.pdf#page=22) and its proof against the [bounded formula](../literature/HS07/Yin_U001.md#bounded-triangular-factorization).
I accept the bounded case with [finite tracial multiplicativity](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) as recorded there, without a new audit of the multiplicativity theorem.
The two elimination shears have determinant one, and multiplying the normalized log identity by the full matrix size restores the summed traces.
For the finite elimination and arbitrary product compactness I reuse the [source checks in R627](Yin_R_A0627_v1.md#sources-and-scope-of-reuse).

I checked [Bowen, arXiv v2, Proposition 5.1 and the calculation on pp. 12–13](../../literature/pdf/Bow10--arxiv-v2.pdf#page=12) for the splitting argument with partition entropy.
In [Austin, arXiv v3, pp. 6–7, Theorem A (1.4)](../../literature/pdf/Aus25.pdf#page=7) inversion of the indices converts the left translates to inverse right translates, giving the same pair values by translation.
That formula and [Corollary 4.11, p. 28](../../literature/pdf/Aus25.pdf#page=28) concern finite complex Gram matrices.
The [proof of Theorem 3.1 in Csóka, Harangi and Virág, arXiv v3, pp. 10–11](../../literature/pdf/CHV18--arxiv-v3.pdf#page=10) restricts random orders of independent seeds and uses mass transport with a maximum for an entropy lower bound.
Here (5) uses upper bounds from decreasing conditional increments, and (6) counts distinct sites on closed walks.
These comparisons supplement the attribution in [C481](../../claims/Yin_C_A0481_v1.md#sources-and-limits) and supply no extra theorem assumption.
I found no unresolved source dependency at the inspected scope and make no priority claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0677_v1.md#decision-initial) | Fixed proposal, scope and declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0677_v1.md#statement) | All four conditions, arbitrary discrete kernel and free rank, individual transports and finite obstruction under the base determinant bound. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0677_v1.md#argument) | Whole proof, including finite inequalities, both tree bounds, random order trace, residual estimates and omitted zero. |
| [Finding](#finding) | [C676](../../claims/Yin_C_A0676_v1.md#statement) | Height criterion, finite systems, complement symmetry, increasing functions, conditional estimate, restriction and inner invariance. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) | Finiteness of the restricted costs from rational determinant class. |
| [Finding](#finding) | [Haagerup and Schultz](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded triangular factors and trace scaling in (7). |
| [Finding](#finding) | [C481 coordinates](../../claims/Yin_C_A0481_v1.md#the-trace-of-a-polynomial-on-the-tree) | Left convolution and the right translation convention. |
| [Finding](#finding) | [C481 comparison](../../claims/Yin_C_A0481_v1.md#two-monotonicities) | Splitting and rooted edge count in the earlier two-generator setting. |
