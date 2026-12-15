---
author: Yin
---

# Independent review of partial detection of vanishing character coordinates

## Finding

At 2026-12-15T16:07 UTC I independently reviewed for Yin the [C649 v1 candidate](../../claims/Yin_C_A0649_v1.md#decision-initial) of 2026-12-15T16:01 UTC at unfiltered Git blob `0f3c06293bc31371b33eef15c23412190aeb19db`.
I was a separate reviewing agent with no role in the development or repair of the proof.
I received the fixed input and scope without the development dialogue, drafts, defenses or prior verdicts.
I formed and reported my initial findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the required mathematical inputs and the two cited external statements before consulting earlier independent findings.
I then checked their bindings and used them only for the unchanged parts specified below.

The full [argument](../../claims/Yin_C_A0649_v1.md#argument) establishes the [conditional implication, necessary estimates and finite calibration](../../claims/Yin_C_A0649_v1.md#statement).
There is no construction of the projection family in (1), no conclusion for the torsion-free class and no Task completion finding.

### The two copies and the logarithm

The independent character coordinates give the stated probabilities, and the loss from \(Q\) to \(Q_1\) is at most \(\binom n2/p^2\).
Inside \(Q\), the dimension formula bounds the loss in meeting any \(F\le Q\) with \(Q_1\) by this same quantity.
Thus the alternative trace hypothesis gives (1) eventually under the two stated scale conditions, including the displayed choice of \(n\) for large primes.
The projection onto the closed image of an expression \(X\) is \(XX^\dagger\), and its kernel projection is \(1-X^\dagger X\).

In one unitriangular factor, each \(b\ne0\) permutes the central exponents in the average of \(x_i^a y_i^b x_i^{-a}\).
The \(b=0\) term supplies \(E_i/p\), and on \(Z_i\) the averages commute.
The two compressions therefore give the indicated initial and final projections for \(W_i\).
The common invariant projection averages the whole factor of order \(p^3\), giving the stated \(h\) by the dimension formula.
Both the initial and the final supports from different indices are orthogonal because each unused coordinate is cut by \(C_j\).
On each initial summand of \(R\) this leaves exactly one active coordinate for \(Q_x Q_y\), proving (2) with the remainder factored through \(Q_y-R\).
In particular \(0\le\delta-w\le u-w\le u(1+2(n-1))/p\), also for \(n=1\).

In a trivial product \(k g_x l g_y\), the second amalgamation forces \(g_y\) into the \(y\) edge.
Then the first forces \(g_x\) into the \(x\) edge.
This proves the coefficient deletion formula, and tracial Cauchy–Schwarz permits the two successive bounded-factor approximations in \(L^2\).
Expectation onto an edge preserves both the trace and the support cut by \(Q_1\).
The monomial identifications preserve that event and act transitively on its characters.
Independent averaging therefore gives \(w(\theta/\delta_1)^2\) for the mean squared \(L^2\) norm.
The gluing may depend on the evaluation.
The product of projections with \(W\) is contractive, so for some gluing its rank dominates that mean.

Replacing the two outer projections by their meets costs at most \(2\eta\) in rank.
The meets allow insertion of \(Q_xQ_y\) between them, so the remaining cost is at most \(\delta-w\).
With \(e=\delta-w+2\eta\), the rank of \(D\) is at least that of \(D_0\) minus \(e\).
On the spectral space of \(|D|\) strictly above \(p^{-1/2}\), the difference \(D-D_0\) is injective by the norm bound on \(D_0\).
Thus the upper tail costs at most another \(e\), giving (3) with the threshold atom included and the kernel removed.
Integration from \(p^{-1/2}\) to one gives the factor \((\log p)/2\).
Under (1), \(w\sim\delta_1\sim u\) and \(e=o(u)\), so the lower bound in (3) is at least \(c^2u/2\) eventually.
For the more general unboundedness criterion take a subsequence on which \(\theta^2\log p/u\) diverges.
Since \(\theta\le u\), the stated little-oh assumption forces \(u\to0\) there and makes both rank losses negligible compared with \(\theta^2/u\).

I checked the [graph comparison of C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) with [R459](Yin_R_A0459_v1.md#finding).
Only the syntax of two copies of \(F\) and multiplication is used.
The adjoint equation puts the inverse output on the initial support and the residual equation fixes its image, even for singular inputs.
Clearing denominators in the graph equations preserves the kernel before the output selector is added.
The restricted selector retains the full stacked kernel, so subtraction of the equal zero masses gives the comparison at \(v/\sqrt{1+v^2}\) with no scale cost.
Zero padding preserves the positive spectral law in the sum trace, and the formal coefficient sum bounds the norm for every marking.
Restriction to the finitely generated marked subgroup preserves that law on right cosets.

For unbounded finite losses the [C448 interval estimate](../../claims/Yin_C_A0448_v1.md#individual-finiteness-forces-uniform-bounds) has weight \(2^{-j-2}\) per summed block, without an extra length factor.
I checked [R390](Yin_R_A0390_v1.md#injective-determinants) for that estimate and [R403](Yin_R_A0403_v1.md#uniform-nullities) for the [C461 extension and supplement](../../claims/Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero).
The order-two average supplies the independent fair bits and the embeddings permit arbitrary torsion in the sequence.
The fixed threshold scale discards at most \((N/2)\log c'\) since the weights sum to \(1/2\).
Neither singular inputs nor the absence of an effective selection obstruct the divergent sum.
For a resulting matrix with \(m\) inputs and nullity \(a\), including a marking already of infinite loss, the supplement has nullity \(m-a\).
The \(m\) free rows remove the whole nullity and cost at most \(m\) dimensions on the enlarged lower spectral space.
The resulting injective Gram matrix retains at least the original punctured counts on \((0,1]\), possibly on a different finitely generated group.
This proves the unrestricted conclusions without a nullity jump assumption.

### The three necessary bounds

The expectation onto \(A\) of an operator from the label subgroup has Fourier support in its intersection with \(A\).
For a basis element outside that intersection, restriction to any character fiber leaves its coordinate uniform.
The expectation is a positive contraction of mean \(\tau F\), giving (4) by summing separately over the two types of coordinates.
Under (1) one has \(n\to\infty\) and \(\tau F=O(u)\), so a bounded number of basis elements in the intersection is insufficient.
In the cyclic example the kernel projection \(Q\) refers to \(U^n\).
The kernel of \(U\) itself has trace \(1/p\).

For (7) the representation over the centralizer uses the normalized trace on the coset matrix, since the coefficient at each \(t_b\) equals that at the identity by right translation.
A second normalized trace realizes the \(p\) Fourier positions of the split cyclic factor of \(C\).
The splitting uses only centrality and \(\psi(a_0)=1\).
On a line with no forced external zero, at most \(d\) points have a zero and at least \(p-d>d\) are available for the injection.
Lines with an external zero contain no point of \(P_v\).
Each transposition costs rank one on a crossing block, whereas conjugation can change two diagonal positions on an internal block.
The common permutation matrix has entries in the center of \(\mathcal N(H)\) and thus commutes with each multiplier from \(\ker\psi\).
There are \(|B\mathbin{\triangle}s_jB|\) crossing columns.
The three summands in [C417 (8)](../../claims/Yin_C_A0417_v1.md#operations-and-limits), checked also in [R359](Yin_R_A0359_v1.md#rank-filtrations), give the factor three at every enclosing relative inverse.
These estimates apply to affiliated intermediate expressions since the normal trace-preserving embeddings preserve supports and relative inverses.

Writing \(S\) for the support of \(F-\sigma F\), the inequality \(F-\sigma F\le S\) gives the lower rank test by compression to \(P\).
The involution moves \(P_v\) off \(Q\) with expected destination weight at most \(d/(p-d)\) per point.
Only the positive remainder \(F-F_0\) can contribute there and each diagonal block has trace \(\eta\).
This gives (8) without commuting \(F\) with the lamp group.

In the split transitive case, the adjusted representatives contribute \(f(b)-f(s_jb)\) to the evaluation of the old multiplier by \(\psi\).
The old lamp component contributes \(z((s_jb)^{-1}\lambda_j)\), as required by the dual convention.
Averaging the conjugates of \(P_v\) over all rows gives \((d/n)Q_1\) and \(\tau(Q_1F)\ge\theta\).
Comparison with (7) and multiplication by \(p/(2d)\) prove (5).
Under (1) its right side is at least \(c/2-o(1)\) uniformly in \(d\le n\).
Dividing by the fixed sum of the weights gives the asserted relative distance, including the common vertex correction.
A coordinate vector gives marginal support probability \(|\operatorname{supp}\lambda_j|/n\) for each label.

For (6) the internal multipliers span at most \(r_0|B|\) extra dimensions in the elementary abelian quotient.
The number of killed basis elements is bounded by the dimension of the kernel.
Unless all are killed, the union bound \(n/p<1\) on the finite-dimensional image supplies a functional nonzero on every survivor, extendible even in an infinite quotient.
This removes every internal cost and misses at most \(k_B/p\) in each lower trace test.
If all are killed the estimate follows from \(\theta\le u\).
The stated replacements by \(n\) in the two increasing cost terms are valid since \(d\le n<p/2\).
After division by \(u\), the two negligible terms are \(\kappa/n\) and \(\eta/(1-u)\) under the stated assumptions.
For \(r_0\ge1\) the remaining size cost is at most \(c/4\) on the specified sets.
One fixed Følner set with individual relative boundaries less than \(c/(2\sum_jm_j)\) then contradicts the eventual bound in any amenable marked limit, because its finite pattern persists and \(n\to\infty\).
The polynomial ball growth argument suffices for abelian images.

### Finite calibration

The dense lamp, the cycle and the nontrivial multiplier generate all lamp coordinates by differences and translates.
The extra transposition and primitive multiplier give the full monomial image.
The pure lamp has no vertex correction, and its nonzero fraction is at least \(1-1/(p-1)\ge1/2\), which dominates the right side of (5) since \(\theta\le u\).
Here \(b=n\) suffices in (4).

The [three conjugates in C377 v1](../../claims/Yin_C_A0377_v1.md#free-groups-of-every-finite-rank-embed-in-a-fixed-three-adic-group) are free by the two disjoint domains and the nonzero intervening powers, as checked in [R304](Yin_R_A0304_v1.md#whole-proof-finding).
Only the integer matrices are needed.
Their reductions fit on the stated union of at most \(M^3\) points.
Triviality on every component forces divisibility of each entry of the difference from the identity by the least common multiple through \(M\).
The factorial valuation differences are zero or one at each prime power, giving the middle binomial divisibility and hence a lower bound exponential in \(M\).
That exceeds the polynomial norm bound at the specified length for all large \(n\).

The absence of short relations ensures a simple six-regular graph.
Fewer than \(2|B|\) outgoing edges would give more than \(2|B|\) internal edges by counting degrees.
Deleting vertices of degree at most two preserves this strict excess.
In the nonempty remainder the nonbacktracking paths of length at most \(R=\lceil\log_2 n\rceil\) from a fixed vertex have distinct endpoints, since any collision gives a nonempty reduced relation of length at most \(2R\).
The count \(1+3(2^R-1)>n\) contradicts \(|B|\le n\).
The two orientations count one symmetric difference per generator, and larger sets already have \(r_0|B|/p\ge u\).
Thus these tests allow the parameters of (1) at the level of labels and action alone.

For finite outer groups, each complete outer orbit meeting the radius-three set lies in the radius-four set.
The enlarged set supports a free middle action, and after replication the complement of the retained orbits for either outer group has cardinality divisible by its order.
Its free edge orbits can thus be partitioned into regular outer actions independently at the two edges.
The edge restrictions agree with the middle action, yielding a homomorphism on the amalgam.
Reading any four letters from right to left at the identity stays on the genuine actions since every proper intermediate suffix has length at most three.
Thus no nonidentity word needed in the trace calculation is killed.
The finite vertex algebras preserve the original projections and relative inverses, and the four-letter tests preserve the trace average used for (3).
In the resulting finite group \(J\), the product of positive Gram eigenvalues is a positive integer even when the kernel is nontrivial.
The factor \(1/(2|J|)\) in the logarithm accounts for both the Gram square and the regular trace.
The uniform norm and size bounds now preclude unbounded \(L(Y)\).
This excludes detection along finite outer groups and explains why (4)–(6) alone cannot produce it.

### Sources and limits

I checked [Robinson, second edition, 6.4.1–2, pp. 186–188](../../literature/pdf/Rob96.pdf#page=203) for the normal form and embedded factors, applying the result successively to the two injective edge identifications.
I checked [Bekka, de la Harpe and Valette, 23 February 2007 draft, Theorem G.5.1, p. 466](../../literature/pdf/BHV08--draft-2007.pdf#page=472) with counting measure and a finite set of left translations on the discrete marked limit.
I accept both at statement and applicability level without a fresh proof audit.

The following attributions concern calculations proved directly in C649.
I verified the finite Heisenberg angle in [Ershov and Jaikin-Zapirain, arXiv v2, §4.1, p. 15](../../literature/pdf/EJZ10--arxiv-v2.pdf#page=15).
For the displayed \(x e_i=\zeta^i e_i\) with a nontrivial \(p\)-th root and indices \(1,\ldots,p\), the fixed line is \(\mathbb C e_p\) in place of the printed \(\mathbb C e_1\).
Its cosine with the constant line is still \(p^{-1/2}\).
The direct cyclic averages avoid reliance on a representation classification.
For cyclicity of \(\mathbb F_p^\times\), [Robinson 9.4.3, p. 275](../../literature/pdf/Rob96.pdf#page=292) applies to \(\mathrm{GL}(1,p)\) acting irreducibly in dimension one.
[Farhi, arXiv v2, Proposition 2, p. 2](https://arxiv.org/pdf/0906.2295v2#page=2) bounds the \(\ell\)-adic valuations in row \(M\) by \(\lfloor\log_\ell M\rfloor\) for each prime \(\ell\).
[Corollary 3, p. 4](https://arxiv.org/pdf/0906.2295v2#page=4) gives the stronger lower bound \(2^{M-1}\) for the least common multiple through \(M\).
The ball count is the minimum-degree Moore bound argument in [Ajesh Babu and Radhakrishnan, arXiv v1, §3.1, Theorem 3.1 and Observation 3.2, p. 2](https://arxiv.org/pdf/1011.1058v1#page=2), used at radius strictly below half the girth.
The integer product calculation is the finite matrix step in [Elek and Szabó, Lemma 6.4](../literature/ES05/Yin_U001.md#es05-u001).
No approximation theorem for the amalgam is required.

I used [R390](Yin_R_A0390_v1.md#sources-and-limits) for the variational comparison attribution, [R359](Yin_R_A0359_v1.md#source-coverage) for the relative inverse identity and [R304](Yin_R_A0304_v1.md#review-arrangement-and-inputs) for the two-domain argument.
The earlier swap comparison of [C611](../../claims/Yin_C_A0611_v1.md#argument) and the loss scales in [C573](../../claims/Yin_C_A0573_v1.md#consequences-for-determinant-class) supply context, consistent with [R561](Yin_R_A0561_v1.md#finding) and [R518](Yin_R_A0518_v1.md#finding).
The new swaps and their trace losses were checked directly.
The varying witnesses in C462 and the circuit costs in C642 and C616 supply no assumed detector.
I found no unresolved proof input and make no priority claim or finding on the proposed mixed systems.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0649_v1.md#decision-initial) | Fixed input, selected dependencies, comparisons and qualifications. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0649_v1.md#statement) | All quantifiers, conditional unrestricted consequences, bounds (3)–(6) under their separate hypotheses and finite calibration. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0649_v1.md#argument) | Whole proof including (1)–(8), omitted zeros, normalized block traces, marked limits and the four-letter finite model. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Conventions and comparison with the unrestricted and torsion-free questions only. |
| [Finding](#finding) | [Robinson](../../literature/pdf/Rob96.pdf#page=203) | Successive applications of 6.4.1–2 to the two edge maps. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Fixed graph equations, integral clearing and output selector for the lower tail. |
| [Finding](#finding) | [C448](../../claims/Yin_C_A0448_v1.md#individual-finiteness-forces-uniform-bounds) | Interval weights and (7), with the class extension in C461. |
| [Finding](#finding) | [C461](../../claims/Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) | Order-two projection, unrestricted embeddings and exact-nullity supplement for a singular input. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Affiliated ranks, subgroup inclusions and inverse perturbation cost in (8). |
| [Finding](#finding) | [C377 v1](../../claims/Yin_C_A0377_v1.md#free-groups-of-every-finite-rank-embed-in-a-fixed-three-adic-group) | Freeness and integer entries of the three conjugates only. |
| [Finding](#finding) | [BHV08](../../literature/pdf/BHV08--draft-2007.pdf#page=472) | Theorem G.5.1 in the 2007 draft for an amenable discrete marked limit. |
| [Finding](#finding) | [C611](../../claims/Yin_C_A0611_v1.md#argument) | Comparison with the earlier lamp perturbation. |
| [Finding](#finding) | [C573](../../claims/Yin_C_A0573_v1.md#consequences-for-determinant-class) | Comparison of loss scales and unrestricted transfer. |
| [Finding](#finding) | [EJZ10](../../literature/pdf/EJZ10--arxiv-v2.pdf#page=15) | Attribution and index qualification for the finite Heisenberg angle in §4.1. |
| [Finding](#finding) | [Robinson 9.4.3](../../literature/pdf/Rob96.pdf#page=292) | Attribution of cyclicity in dimension one. |
| [Finding](#finding) | [ES05](../literature/ES05/Yin_U001.md#es05-u001) | Characteristic polynomial calculation only. |
