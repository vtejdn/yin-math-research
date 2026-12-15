---
author: Yin
---

# Independent review of the entropy and lattice estimates for heights

## Finding

At 2026-12-15T21:49 UTC I independently reviewed for Yin the entire [C692 v1 candidate](../../claims/Yin_C_A0692_v1.md#decision-initial) at Git blob `e03a33ed331d8d5ec43e4cacfef5bb09280bbabd`.
I worked in a separate agent context and took no part in developing or repairing the proof.
I received the fixed input and scope without the proposer's discussions, defenses or prior verdicts.
I formed my findings from the candidate, the [A0007 v4 question](../../tasks/Yin_T_A0007_v4.md#upgraded-question) and the necessary mathematical inputs before consulting the earlier independent findings on those inputs.

The proof establishes (3)–(6), including the deletion assertion, for arbitrary discrete groups under the respective hypotheses on the height.
Inequality (3) applies to every restriction of a height from the free product.
Inequalities (4)–(6) require only the height axioms and (3) for all subspaces satisfying (2) in their respective ambient dimensions.
The proof gives no construction of such a height from hyperlinearity alone.
This review concerns C692 and makes no Task completion assessment.

### Domains and metrics

Relative inverses preserve coefficient conjugation by uniqueness, so the fixed real algebra contains the actual regular closure of the rational group algebra.
The operations on which a height is evaluated stay in this closure by [C676](../../claims/Yin_C_A0676_v1.md#subspaces-and-the-dimension-formula).
Intersection with an arbitrary complex scalar subspace, a real metric change, and mixtures with another tracial algebra enter only through dimensions, expectations or logarithms.
The group trace is canonical, the matrix trace is summed, and the zero singular subspace contributes zero.

In (7) the map on \(W\ominus K\) induced by \(C^{1/2}\) has inverse given by applying \(C^{-1/2}\) and projecting off \(K\).
The diagonal logarithms on \(K\) and this complement add to \(\ell_W(C)/2\).
On composing with the transformed restriction, the projection off \(C^{1/2}K\) can be removed because the restriction kills this space.
Thus twice the transformed logarithm equals
\[
  2\mathcal P(TP_W)+\ell_V(D)-\ell_W(C)+\ell_K(C).
\]
The lower bound from (1) and boundedness of \(T\) ensure integrability on the initial support.
The metric factors and their inverses are bounded, so the product rule applies after polar transport to a common finite corner as in [C675](../../claims/Yin_C_A0675_v1.md#maps-between-subspaces).
This also covers an image requiring closure, and an empty corner contributes zero.

### The free letter and the entropy constant

The right coset decomposition in [C676](../../claims/Yin_C_A0676_v1.md#invariance-and-restrictions) preserves the trace, all the relevant projections and their relative inverses.
Let \(\pi\) project onto the last copy in \(W=P\otimes I_n\).
On \(W\cap V\) its kernel is the intersection of the preceding copies with \(V\cap\ker\pi\), and its image lies in \(P\cap\pi V\).
Since \(\dim(V\cap\ker\pi)+\dim\pi V=\dim V\), induction gives (2) for arbitrary complex scalar spaces.
Taking complements gives the coefficient \(1-\rho\) by the dimension formula.
Since \(u\) commutes with the entire scalar base, the two kernel terms for [C515 (2)](../../claims/Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) at \(V\) are precisely \(d(W^\perp\cap V)\) and \(d(W\cap J^*V)\).
The pair is free over \(M_{n^2}(\mathbb C)\) by the reduced words for the two conjugate subgroups and entrywise expansion, with \(J\) in the base.
The defects are nonpositive and zero at \(V=0\).
Thus \(WJuW\) is injective on \(W\).

The integral row \([Ju,I]\) has trivial kernel on \(W\oplus W^\perp\) and dense image by equality of the source and target dimensions \(n^2\).
Its logarithm is finite by (1).
In the \(W,W^\perp\) output decomposition the lower off-diagonal block can be removed by a bounded shear on the input, since the second diagonal block is the identity.
This gives the compression logarithm with lower bound \(-2nh(P)\).
For \(D=B\otimes B^{-1}\), exchanging the indices conjugates \(D\) to \(D^{-1}\).
The congruence by \(D^{1/2}|_W\) preserves injectivity on the corresponding corners and contributes \(n\ell_P(B)-d(P)\log\det B\).
Consequently [C691 (7)](../../claims/Yin_C_A0691_v1.md#a-mixed-compression) applies with both projections equal to \(W[D]\) and the inserted unitary \(J\).
For the comparison without \(J\), [C691 (2)](../../claims/Yin_C_A0691_v1.md#projections) identifies the supremum with the logarithm of \(n\) identical summands using the same letter, so \(a(W[D])=na(P[B])\).
Dividing by \(n\) gives (8) with the indicated sign.

I checked the mixture argument independently of the stability conclusion.
Each mixture with positive masses \(\varepsilon/2\) at zero and the identity has a maximizing trial in the interior.
Those two terms force the value to \(-\infty\) at either spectral extreme because the other term is nonpositive.
The trial \(G=I\) gives a common finite comparison.
For fixed \(\varepsilon\) this confines the maximizers of the transformed projection trials to a common compact interval.
For \(U(K)\) the constraint \(E(Y)=I\) reduces the objective to \(E(Y^*KY)-K\).
For a variation \(Z=QZ\) of expectation zero, the cross term at \(Y_0\) is \(E(Z^*)J(K)^{-1}=0\).
The identity mass makes \(J(K)\) invertible and the zero mass gives \(U(K+L)-U(K)\ge\varepsilon L/2\) for \(L\ge0\).
For two positive stationary points with extremal comparison \(Kv=\lambda Gv\), the vector \(w=Kv\) lies in the kernel of \(\lambda K^{-1}-G^{-1}\).
Homogeneity and the last bound put \(w\) in the kernel of \(\lambda K-G\) as well.
Pairing \(Gw=\lambda Kw\) with \(v\) gives \(\lambda=\lambda^{-1}\), proving uniqueness.
This proof works for complex data and uses no consequence of (9).

If \(E(Q)=\sigma I\) in that mixture, the unique maximizer is the scalar with square \(\sigma/(1-\sigma)\).
Substitution gives \(-nH(\sigma)/2\).
For \(0<\rho<1\) the proposed correction \(C_i\) differs from \(\rho I\) by at most \(\sqrt{\|E(R_i)-\rho I\|}\) eventually.
In an eigenbasis of \(C_i\), diagonal indicators realize it as the expectation of a projection over \(L^\infty[0,1]\).
The correction and the auxiliary masses can be removed by [C691 (13)](../../claims/Yin_C_A0691_v1.md#inversion-and-uniform-bounds), uniformly in the projections.
The scalar trial and zero upper bound squeeze both endpoint limits.

At determinant one, (8) bounds \(\ell_P\) below by \(-2h(P)\).
The penalized minima exist by compactness of the trace sublevels and comparison with each fixed metric gives convergence of the unpenalized values to the infimum.
The traced derivative of the compression pairs \(L\) with the expectation of \(B^{1/2}P(PBP|_P)^{-1}PB^{1/2}=P[B]\).
This expectation is real symmetric, so the real traceless tests bound its spectral spread by \(1/i\).
Its trace is \(d(P)\), including when \(n=1\).
Inserting (9) in (8) along the sequence proves (3) at the infimum.
Rescaling \(B\) by \(t>0\) adds \(d(P)\log t\) to both sides.
Existence under \(D(\Gamma*\mathbb Z)\) follows from [C676, conditions 1 and 2](../../claims/Yin_C_A0676_v1.md#statement).
Conversely the scalar trial at mean \(\rho\) gives (8) from (3) without an extension.

### Coordinate projections

For \(f(S)=d(\pi_S P)\), kernel subtraction gives \(r_j=f(S\cup\{j\})-f(S)\).
The output Gram operator at this step has support trace \(r_j\) and trace at most \(p_j\).
On normalizing by \(r_j>0\), concavity bounds twice the logarithm by \(r_j\log(p_j/r_j)\).
A zero support contributes zero.
The kernel heights telescope, and the image in one coordinate contributes at least \(H(r_j)/2\) to the doubled height by (3).
The orthogonal complement of the image of \(P^\perp\) on \(S^c\) inside those coordinates is \(P\cap\ker\pi_S\).
Thus the reverse increments are \(1-r_j\), and averaging the two bounds cancels the entropy of \(r_j\), giving (10).
Faithfulness at \(p_j=0,1\) forces the corresponding coordinate to be excluded or contained, so these terms vanish.

The compression of \(P\) onto \(S\) has trace \(\sum_{j\in S}p_j\) and is bounded above by its support of trace \(f(S)\).
In decreasing coefficient order each prefix discrepancy of \(r-p\) is nonnegative, and the total discrepancy is zero.
Summation by parts therefore gives the required support function comparison even for negative coefficients and ties.
Separation puts \(p\) in the convex hull, so averaging the linear right side of (10) gives (4).
For (5), (1) on the full domain bounds the sum of the kernel and image heights by \(\mathcal P(X)\).
Strict concavity leaves at most one fractional entry in each minimizing list and the two dimensions sum to the integer number of columns.
This proves the last bound also at integral dimension.
At zero logarithm the two projections have only zero and identity diagonal entries, and idempotence kills all off-diagonal entries.
The kernel contains exactly the zero columns as coordinate directions, and the orthogonal complement of the closed image consists of precisely the zero row directions.
Deleting these gives injectivity and dense image, including the empty matrix case.

### Quotients, stability and flags

The maps \(U,U^{-1}\) in (7) are integral isometries for the respective metrics, giving equality, and the scalar orthogonal transport leaves \(a\) unchanged.
In (11) one may take both block trials real by [C691](../../claims/Yin_C_A0691_v1.md#restriction-to-input-coordinates).
For \(L\) block upper triangular, the lower component of \(Lx\) is exactly \(B_1^{1/2}\pi x\).
Discarding the upper component contracts the block trial norm.
The kernel metric restricts to the first trial and the logarithmic penalty splits, so (7) gives (11) after taking independent suprema.
Successively removing the last coordinate uses the quotient squared length \(c_j\) and the image dimension \(d(P\cap V_j)-d(P\cap V_{j-1})\).
This proves (12) using only the one-coordinate case of (8).

For a shortest vector basis in the successive quotient lattices, rounding a lift along the preceding shortest vector gives \(c_j\le c_j/4+c_{j+1}\).
Since the first pivot is at least one, (12) is bounded below by \(n(n-1)\log(3/4)/2\) for stable metrics.
On a proper primitive block of covolume one the restricted metric is stable and has determinant one.
The same is true in the quotient by adjoining a basis of that block to any lifted independent list and factoring its Gram determinant.
Thus (11) and induction cover every such boundary point.
Near a fixed positive metric each exterior power has a uniform positive lower bound.
Only finitely many integral exterior products can then yield a Gram determinant near or below one.
Each nonzero product determines its span and hence the primitive lattice, justifying the openness needed for the interior argument.

On the determinant-one locus the mixture changes \(\ell_P(B)\) by the factor \(1-\varepsilon\) exactly.
After division the remaining error in \(F_\varepsilon\) is uniform by the clipping estimate and boundedness of \(a\).
A fixed negative value would force the trace-penalized minimum to stay strictly below the boundary estimates for all small \(\varepsilon\).
The stable locus is closed relative to determinant one, so the lower bound and trace penalty ensure attainment.
The unique mixed optimizer is real by conjugation and continuous by the compact comparison above.
Holding \(B^{1/2}GB^{1/2}\) fixed gives the derivative of the penalty with reversed sign as \(\operatorname{Tr}(M(G)L)\) by [C691 (14)–(15)](../../claims/Yin_C_A0691_v1.md#the-metric-of-a-free-sum).
The increments at the old and new optimizers bound that of the supremum and have the same first derivative in the limit.
The traceless tests therefore bound the spectral spread of \(M(G)\) by \(\varepsilon(1-\varepsilon)\).
The stationarity equation gives \(M(G)=E(Q[G])\), with trace tending to \(d(P)\).
At either endpoint of \(\rho\) the projection is zero or full and \(F_P=0\) on this locus.
Otherwise \(G\) tends to a strictly positive scalar, so the inverses of \(QGQ|_Q\) converge uniformly in the moving corners to the reciprocal scalar times the corner unit.
This gives (13).
The image of \(P\cap V\) under \(B^{1/2}\) keeps its dimension and lies in the intersection of the transformed spaces.
For the scalar projection onto \(B^{1/2}V\), the compressed \(P[B]\) dominates that intersection projection.
The error in its trace relative to \(\rho\dim V\) is at most \(\dim V\,\|E(P[B])-\rho I\|\), uniformly even for moving complex spaces.
This proves (2), and (8) contradicts negativity.

The same exterior power bound ensures attainment of the least logarithmic Gram determinant per rank.
Normalizing a minimizing block makes its determinant one and every sublattice covolume at least one by minimality.
A primitive quotient sublattice lifts to a primitive inverse image, whose slope is the rank-weighted average of the two slopes by the Schur complement.
A smaller quotient slope contradicts minimality and an equal one contradicts maximal rank.
At each step the image of \(P\cap V_j\) modulo \(V_{j-1}\) lies in the next block of the projected \(P\).
Both closed spaces have dimension \(r_j\) by subtracting the ranks of the projections modulo \(V_{j-1}\) and \(V_j\).
Passing first to the closed image in the intermediate quotient leaves the final closed image unchanged by continuity.
Faithfulness gives equality of the two spaces.
Applying (11) with the normalized block estimates and reversing each scaling adds \(r_j\lambda_j\), proving (6).
A stable initial metric gives \(\lambda_1\ge0\), so every summand is nonnegative.

### Inputs and attribution

I checked the relationships and bindings in [R458](Yin_R_A0458_v1.md#finding), [R626](Yin_R_A0626_v1.md#finding), [R627](Yin_R_A0627_v1.md#finding) and [R642](Yin_R_A0642_v1.md#finding).
For C515, C675, C676 and C691 respectively, restoring the initial assessment selection and omitting the later decision in memory reproduced each recorded candidate blob.
I reuse independent coverage for the free kernel formula, support products, height criterion and subgroup restriction, and the free compression, clipping and derivative arguments at the interfaces checked above.
For the support products and traced derivatives I checked the finite corner conventions in [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) and [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation).
Normalizing a nonzero corner and multiplying back by its original trace mass gives exactly the scale used here.

I checked [Hungerford, Algebra, GTM 73, II §2, Theorem 2.1, p. 76, PDF p. 102](../../literature/pdf/Hun74.pdf#page=102).
The quotient by a primitive subgroup is finitely generated abelian and primitivity rules out torsion.
I accept the structure theorem for this quotient, which therefore has only infinite cyclic factors.
Lifting its basis splits the quotient map and extends any basis of the primitive subgroup.

I found three established ingredients proved directly in the candidate and checked the following sources for attribution.
The rank function \(f\) above is normalized and submodular because \(W_S\cap W_T=W_{S\cup T}\) and \(W_S+W_T\subseteq W_{S\cap T}\).
Thus the prefix argument is the base polyhedron case of Edmonds' greedy rule as presented in [Bach, arXiv v2, Definition 2.2](../../literature/pdf/Bac13--arxiv-v2.pdf#page=13) and [§3.2, Propositions 3.2(b) and 3.3, pp. 20–22, PDF pp. 22–24](../../literature/pdf/Bac13--arxiv-v2.pdf#page=22).
The uniqueness sentence in the proof of Proposition 3.3 concerns the maximizing vector \(s\) for fixed strictly ordered weights \(w\), as follows from the prefix gaps.
No uniqueness is required in (10).

For the lattice \(B^{1/2}\mathbb Z^n\) of covolume one the squared projected lengths are \(c_j=A_j^2\) in [Shapira and Weiss, arXiv v1, §5.1, p. 13](../../literature/pdf/SW16b--arxiv-v1.pdf#page=13).
Their first inequality in (5.2) is the Korkine–Zolotarev estimate used above.
The stable boundary and the filtration with rescaled stable quotients match [Regev and Stephens-Davidowitz, arXiv v6, §2.4, Proposition 2.5(1)–(3) and (iv), p. 13](../../literature/pdf/RS24--arxiv-v6.pdf#page=13).
Their [lattice determinant](../../literature/pdf/RS24--arxiv-v6.pdf#page=9) is covolume, so C692 uses twice its logarithm per rank.
The largest rank attaining the least slope gives the far endpoint of the first lower edge of their canonical polygon.
The same construction applies to the quotient.
Their definition of stability includes covolume one, as imposed here for the induction and on each normalized block.

These comparisons supply attribution for the local arguments.
I checked the source statements and their applicability without a separate full audit of the source proofs.
I found no remaining substantive source gap in the reviewed argument and make no priority claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0692_v1.md#decision-initial) | Fixed proposal and declared mathematical inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0692_v1.md#statement) | All height and metric hypotheses, (2)–(6), the zero logarithm case and the stable metric consequence. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0692_v1.md#argument) | Whole proof, including (7)–(13), mixtures, changes of metric, all complex tests, the stable boundary and the rational flag. |
| [Finding](#finding) | [C676 v1](../../claims/Yin_C_A0676_v1.md#statement) | Height existence, regular subspaces, all height axioms and trace scale. |
| [Finding](#finding) | [Subgroup restriction](../../claims/Yin_C_A0676_v1.md#invariance-and-restrictions) | Restricting the free product height and preserving subspace operations and traces. |
| [Finding](#finding) | [C675 v1](../../claims/Yin_C_A0675_v1.md#maps-between-subspaces) | Products and triangular maps on supports with logarithmic integrability supplied in C692. |
| [Finding](#finding) | [C515 v1](../../claims/Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) | Kernel dimension in (2) over the enlarged scalar matrix base. |
| [Finding](#finding) | [C691 v1](../../claims/Yin_C_A0691_v1.md#statement) | Real trials, projection compression (2), and comparison (7) for the exchange unitary. |
| [Finding](#finding) | [Positive minimum](../../claims/Yin_C_A0691_v1.md#subordination-and-a-positive-minimum) | Comparison with (9) and the additional projection constraint in the mixed problem. |
| [Finding](#finding) | [Uniform estimates](../../claims/Yin_C_A0691_v1.md#inversion-and-uniform-bounds) | Clipping, bounds on the supremum and mixture errors (12)–(13). |
| [Finding](#finding) | [Metric derivative](../../claims/Yin_C_A0691_v1.md#the-metric-of-a-free-sum) | Fixed trial derivative (14)–(15) and passage to the optimizer. |
| [Finding](#finding) | [Coordinate change](../../claims/Yin_C_A0691_v1.md#restriction-to-input-coordinates) | Polar transport of the trial supremum. |
| [Finding](#finding) | [New letter](../../claims/Yin_C_A0691_v1.md#one-new-group-letter) | Freeness with the same letter on all scalar indices. |
| [Finding](#finding) | [Hungerford](../../literature/pdf/Hun74.pdf#page=102) | Theorem II.2.1 applied to the finitely generated torsion-free abelian quotient. |
| [Finding](#finding) | [Bach](../../literature/pdf/Bac13--arxiv-v2.pdf#page=23) | Attribution for the sorted increments and their convex hull in Propositions 3.2(b) and 3.3. |
| [Finding](#finding) | [Shapira and Weiss](../../literature/pdf/SW16b--arxiv-v1.pdf#page=13) | Attribution for the shortest vector construction and the first inequality of (5.2). |
| [Finding](#finding) | [Regev and Stephens-Davidowitz](../../literature/pdf/RS24--arxiv-v6.pdf#page=13) | Attribution for the boundary and the increasing quotient slopes in Proposition 2.5. |
