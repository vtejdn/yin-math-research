---
author: Yin
---

# Independent review of scalar minimizers and the loss on shared coordinates

## Finding

At 2026-12-16T01:46 UTC I independently reviewed for Yin the entire [C730 v1 candidate](../../claims/Yin_C_A0730_v1.md#decision-initial) at Git blob `451f45cec5bcc173345eb36bcb1de37cc9940879`.
I worked in a separate agent context and took no part in development or repair.
I received the fixed input, scope and instructions without proposer dialogue, drafts, defenses or prior verdicts.
I formed my first findings from the candidate, the relevant contracts and mathematical inputs before consulting the earlier reviews of dependencies and checking the additional source locators below.

The argument establishes (2) for every height in the infinite conjugacy class case and for one simultaneous choice over all sizes, metrics and parameters under the stated finite quotient condition.
The common fixed height in (14) needs only \(D(G)\).
The argument proves both inequalities in (3), the lattice and finite subgroup assertions, and (9) under the indicated hypothesis on the two heights.
All ranks and logarithms use the sum of the group traces on the diagonal, with zero omitted for singular logarithms.
This is a Claim review only.
The loss in (9) applies to the specified two rows and depends on their shared coordinates, leaving the general [A0006 v2 bounds](../../tasks/Yin_T_A0006_v2.md#contract) open.
It gives neither the sign for all [A0007 v4 hyperlinear groups](../../tasks/Yin_T_A0007_v4.md#contract) nor the direct product and characterization assertions of [A0008 v2](../../tasks/Yin_T_A0008_v2.md#contract).

### Metric changes and near minimizers

The permitted projections use the actual regular closure, which contains the kernels, closed images, joins and meets by matrix regularity.
For \(A=C^{1/2}\), the induced map from \(W\ominus K\) to \(AW\ominus AK\) is \(P_{AW\ominus AK}A\) there.
Its inverse is \(P_{W\ominus K}A^{-1}\) on the latter space because the discarded pieces go into \(AK\) and \(K\), respectively.
Triangularity gives twice its logarithm as the metric term on \(W\) minus that on \(K\).
The transformed restriction kills \(AK\), so its composition with this induced map equals \(D^{1/2}T\) on \(W\ominus K\).
The logarithm of the original restriction is finite by (1) and boundedness, including for a nonclosed range before taking closure.
After polar identification all changes of metric are bounded with bounded inverses on the respective corners, so the determinant product rule applies even outside the regular closure.
Adding the target term and subtracting the quotient term in twice (1) gives (4) without evaluating a height on a transformed space.

The signed diagonal and its inverse projection contribute opposite doubled logarithms \(\pm d(I)\log 2\).
Since \(AW\cap AV=AI\), addition on the two copies of \(AI\) contributes \(d(I)\log 2\) and its image is orthogonal to the other two summands.
Addition on those summands is injective and the identity diagonal blocks of its Gram operator give trace equal to the initial dimension.
Integration of \(\log x\le x-1\) thus proves (5) after cancellation.
Projection onto the first block of a block diagonal metric stays a contraction after the changes of metric.
Its kernel has the remaining metric and dimensions add, so (4) and separate trials give additivity of the infima even for different blocks.

The slopes of the trial lines belong to \([0,n]\) and the metric has a uniform positive lower bound.
At a differentiability point, testing the same nearly optimal lines at \(t\pm a\) traps their limiting slopes between the two difference quotients as \(a\downarrow0\).
Submodularity bounds the two nonnegative errors at the join and meet by the sum of the original errors.
Both dimensions therefore approach the same derivative, and their difference bounds the rank of the projection difference.
For a subsequence with summable successive ranks, the joins of the tail supports decrease to zero by normality and faithfulness.
On the increasing complementary spaces the projections eventually agree, giving a strong projection limit by the uniform norm bound.
The same supports bound the ranks of the differences to the limit.
Rank convergence of the whole sequence follows by the Cauchy estimate, and interleaving proves uniqueness.
No compactness of the trial lattice or continuity of height in rank is assumed.

### Twists and the real scalar limit

Inner conjugation preserves the objective by (1) applied to a diagonal group unitary and its inverse.
Thus each entry of the limiting projection is central and its square summable coefficients vanish on infinite conjugacy classes.
Complex conjugation fixes the original rational group ring pointwise and preserves relative inverses and strong convergence, so the surviving scalar projection is real.

For any signed permutation representation of degree \(m\ge1\), conjugating by the indicated fiberwise unitary intertwines the amplified regular representation with the twist.
It preserves support operations and relative inverses, and integrality on group matrices ensures that the image of the whole regular closure lies in the corresponding matrix ring over that closure.
The identity fiber is unchanged, so the extra matrix trace multiplies all spectral measures by \(m\).
This proves every height axiom for (14), including the kernel inside the given subspace.
Tensor flips identify the two orders of twisting by coordinate permutation.
The compact convex space of heights has the pointwise topology, and each map is continuous affine there.
For one map the averages have cluster points, interpreted via subnets, and the coordinatewise telescoping error tends to zero.
Each previously imposed fixed set is closed, convex and invariant under the remaining maps.
Finite intersection and compactness therefore give a common height with no countability condition on the group or family.
Precomposition by an automorphism preserves the axioms and permutes the twists, proving invariance of the common fixed set.

For this height the two amplified sequences both attain the infimum asymptotically, since the value function for the amplified metric is \(m j_C\).
At a differentiability point uniqueness gives \(\Delta_\pi P=P\otimes I_m\).
For a coefficient \(a_g\) of any entry this says \(a_g(\pi(g)-I_m)=0\).
The regular action of a finite quotient detecting \(g\) eliminates that coefficient.
Together with centrality this leaves only \(g=e\) in the second case of (2).
The common height is chosen before the metric or parameter.

### Rationality and the scalar flag

For each fixed integer matrix \(B\) in (7), the input singular measures have mass \(n\), common bounded support and convergent Gram moments by rank convergence with bounded norms.
The omitted-zero upper limit gives \(\limsup_i\mathcal P(BP_{W_i})\le\log|\det(B|_V)|\) because \(B|_V\) has full rank on the limiting space.
I checked the sign in (7) by discarding the two nonnegative heights in (1).
The heights along this one sequence are bounded independently of the subsequent choice of \(B\).
In graph coordinates the change to an orthonormal domain divides the determinant by \(\sqrt{\det(I+U^*U)}\).
The row replacement has numerator \(|p-qU_{ij}|\), arbitrarily small and nonzero for an irrational entry, contradicting (7).
The zero and full scalar spaces already have rational bases.

Diagonalizing the integer equations by unimodular operations expresses the integral kernel as a coordinate summand in a lattice basis.
Any other basis of this kernel differs by a unimodular change within the summand, and repeating inside the larger lattice covers nested rational spaces.
For the basis matrix \(D\) and integral left inverse \(B\), the logarithms on the respective supports are \(b(V)\) and \(-b(V)\).
The two applications of (1) force \(h(V)=b(V)\), while (7) bounds the lower limit by the same value.
Extending each metric compression by the identity off its support gives a common compact positive spectral interval, so the traces of the logarithms converge.
This proves attainment at each differentiability point.

Above \(\log\|C^{-1}\|\) the lower eigenvalue bound forces the zero minimizer.
Below \(-\log\|C\|\) the Schur complement on the omitted directions has logarithm at most their dimension times \(\log\|C\|\), forcing the full minimizer.
An empty ambient block has just the zero trial and contributes nothing.
On the intervening compact interval comparison with the zero trial bounds the covolumes, so the integral exterior products give finitely many possible scalar minimizers.
The finite lower envelope agrees with \(j_C\) on a dense set and hence everywhere.
Rational sums stay rational, so (5) gives a largest scalar minimizer at each parameter.
Testing the join at \(s\) and meet at \(t>s\) forces \((t-s)d(S_t\ominus(S_t\cap S_s))\le0\).
Away from the finitely many crossings of distinct lines, differentiability gives uniqueness even among nonscalar trials by the rank argument.

For the lattice calculation, projecting the added basis vectors off the original span gives volume reciprocal to that of the initial basis because the full volume is one.
The dual of this projected lattice is exactly the integral orthogonal complement.
For an integral map the image of the extended basis modulo its kernel spans a sublattice of finite index in the full image lattice.
This index accounts for the nonnegative slack on the right of (1).
The regular and diagonal representations of \(C_2\) are orthogonally equivalent over the reals, and their rational projections are rational matrices in both realizations.
The positive eigenlines have primitive lengths \(\sqrt2\) and \(1\), yielding the stated \(\frac14\log 2\) and zero after dividing by two.
For a finite \(K\) embedded in a finite quotient the restricted permutation representation consists of regular orbits of size \(|K|\).
On each orbit the group diagonal with entries \(x\) conjugates the twist back to scalar left translation by \((gx)^{-1}gx=e\).
This extends to the relative inverses, and (14) cancels the orbit multiplicity, leaving the ordinary lattice height divided by \(|K|\).

### Integration and the shared coordinates

At \(t\ge0\), submodularity and optimality of \(S_t\) show that replacing a trial \(Y\subseteq W\) by \(Y\cap S_t\) cannot increase its objective.
Testing these restricted trials at \(t+a\) gives the upper difference estimate for \(j_W\).
The decreasing integrand vanishes beyond the specified cutoff and the endpoint value there is zero.
Summing gives \(-j_W(0)\le\int_0^\infty d(W\cap S_t)\,dt\), and the reverse difference bound for unrestricted trials gives (8).

The Gram identity replaces the determinant ratio by the trace logarithm of \(I+XC^{-1}X^*\).
Conjugating the extended inverse compression by \(C^{1/2}\) gives the projection onto \(C^{1/2}S\), proving the required order.
On \(S\) the pivot \(K\) sees only the metric and the remaining Schur complement dominates the Gram operator of \(X\) on \(S\ominus K\).
Decreasing a scalar regularization on that injective part is permitted by spectral integration and finiteness from (1).
In particular \(2\mathcal P(XP_S)\ge2h(K)-2h(S)\), giving the bound by \(J_C(K)-J_C(S)\).
Since \(S_t\subseteq S\), subtracting the intersection dimension gives exactly the rank in (3).

For (10) the amplified factors are free over the scalar matrix algebra by entrywise centering and the free product trace.
With \(R=(T+sI)^{-1}\), the order of multiplication matters in \(E(A_iR)C=C-H_i=H_{3-i}-sI\).
The real group matrices and \(R\) preserve real vectors.
The displayed identity thus gives real metrics and forces zero rows and columns on \(E_{3-i}\) for \(H_{3-i}-sI\).
Consequently the two private diagonal pivots of \(C\) have no mutual coupling and cancel separately in (10).
The remaining inverse compressions give (11), with \(c=h_1+h_2-sI\) and all three Schur complements at least \(sI\).
At \(h_i\) the derivative of \(F_i\) pairs the direction with \(c^{-1}\) by (11).
The second derivative is minus the trace of the square of the direction conjugated by the inverse square root.
The two tangent upper bounds cancel their linear parts under the fixed sum constraint, giving the direction of (12).

For the common choice \(g=(c+sI)/2\), the two factors use the same scalar flag on \(E_0\) by (2).
Block additivity permits adjoining the entire private block below \(-\log s\).
Above this endpoint \(g\ge sI\) makes the zero trial optimal in every block.
Ranks on the factor matrices are unchanged in the free product by the right coset decomposition.
The rank of the stacked restriction is at most the sum of its two ranks and at least \(n_1+n_2+d(S_t)-\nu\) on the indicated interval.
Integrating cancels \((n_1+n_2)\log s\) and leaves \(\nu\log s\).
The full scalar trial in (8) gives the remaining lower bound \(\log\det g-\log\det c\), exactly the right side of (13).
Since \(sR\) converges boundedly to the kernel projection, \(sc^{-1}\) converges to its expected common block, whose trace equals \(\operatorname{tr}(P_{E_0}\pi_{\ker T})\) even without commutation.
The chord bound on \([0,1]\) and monotone convergence off the kernel prove (9).
Squaring the singular values doubles the omitted-zero logarithm, so the lower bound for the stacked map is half the one for its Gram operator.
The empty interval at \(s=1\), zero rows and empty private blocks are harmless, and \(n_0=0\) follows directly by rectangular padding and the two factor signs.

### Sources and earlier coverage

Restoring only the initial selection and omitting the later decision reproduced the reviewed candidate blobs for [C676 in R627](Yin_R_A0627_v1.md#finding), [C675 in R626](Yin_R_A0626_v1.md#finding), [C515 in R458](Yin_R_A0458_v1.md#finding) and [C641 in R592](Yin_R_A0592_v1.md#finding).
I checked those independent arrangements and bindings and reuse them only for the indicated height, support, free sum and singular limit inputs.
For [C417 in R359](Yin_R_A0359_v1.md#rank-filtrations) I checked the dated v1 argument and its reviewed dimension comparisons as a precedent.
The present rank limit and integration arguments are checked above without any assumption of order continuity for heights.

I checked [matrix regularity](../literature/JZ19/Yin_U001.md#regular-closure-definitions), [multiplicativity on the supports](../literature/HS07/Yin_U001.md#affiliated-logarithms) and the [finite tracial derivative](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) at the recorded scope.
I also checked [Belinschi, Bercovici and Liu, arXiv v2, pp. 5 and 8, (3.7)](../../literature/pdf/BBL21--arxiv-v2.pdf#page=8) for the normalized trace and expectation onto the generated algebra.
The limit at \(-sI\) is in norm for fixed \(s>0\), and the expected resolvent stays invertible, so no hypothesis on the expected kernel is needed.
I accept these external inputs without a new audit of their foundational proofs.

For attribution I checked [Poëls and Roy, arXiv v2, p. 5, (2.1)–(2.3)](../../literature/pdf/PR21--arxiv-v2.pdf#page=5) for ordinary covolume, duality and Schmidt's inequality.
I checked [Vaughan, Chapter 3, p. 5](../../literature/pdf/VauND.pdf#page=5) for Dirichlet approximation and [Theorem 3.18, pp. 9–10](../../literature/pdf/VauND.pdf#page=9) for rectangular integer diagonalization.
For \(L=C^{1/2}\mathbb Z^n\) and \(L'=C^{1/2}(V\cap\mathbb Z^n)\), the scalar objective is \(2\log\det L'+t\operatorname{rank}L'\).
Saturating a sublattice can only decrease this objective.
Thus slope \(-t/2\) on the canonical polygon selects the scalar flag, taking the larger rank endpoint at a tie, as in [Regev and Stephens-Davidowitz, arXiv v6, §§2.1 and 2.4, Lemma 2.4 and Proposition 2.5(1)](../../literature/pdf/RS24--arxiv-v6.pdf#page=12).
This identification of the ordinary filtration does not establish equality with the infimum over group subspaces.

I checked the class function observation in [Knebusch, Linnell and Schick, p. 668, proof of Lemma 3.4](../../literature/pdf/KLS17.pdf#page=10).
The local square summability argument requires no bound on finite subgroup orders.
The unitary in (14) implements the regular absorption formula in [Bekka, de la Harpe and Valette, 2007 draft, Proposition E.2.5 and Corollary E.2.6(ii), p. 413](../../literature/pdf/BHV08--draft-2007.pdf#page=419), with factors exchanged and the intertwiner inverted.
Their [Theorem G.2.1, p. 450](../../literature/pdf/BHV08--draft-2007.pdf#page=456) gives the averaging argument for abelian group actions.
The exact Markov–Kakutani statement for commuting continuous affine self-maps appears in [Anzai and Ishikawa, Pacific Journal of Mathematics 72 (1977), p. 4, Corollary](https://msp.org/pjm/1977/72-1/pjm-v72-n1-p01-s.pdf#page=5).
The height space lies in a locally convex product of real lines, and the maps need not be invertible.
These references supply attribution for locally proved steps and add no proof dependency.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0730_v1.md#decision-initial) | Fixed input, assumptions, conclusions and declared dependencies. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0730_v1.md#statement) | Both height quantifiers, allowed subspaces, all metrics, parameters and rectangular maps in (1)–(3). |
| [Finding](#finding) | [Scalar minimization](../../claims/Yin_C_A0730_v1.md#proof-of-scalar-minimization) | Whole argument for (2) and (4)–(7), including amplification, rank limits, twists, rationality and ties. |
| [Finding](#finding) | [Integrals](../../claims/Yin_C_A0730_v1.md#the-integral-inequalities) | Both inequalities (3), the cutoff, compression, kernel pivot and (8). |
| [Finding](#finding) | [Shared coordinates](../../claims/Yin_C_A0730_v1.md#a-bound-depending-only-on-the-common-coordinates) | Full proof of (9)–(13) including the two factor hypotheses, cancellations, trace correction and stacked map. |
| [Finding](#finding) | [Integer bases](../../claims/Yin_C_A0730_v1.md#integer-bases-and-a-finite-group-example) | Primitive extensions, lattice duality, image index and both normalized examples. |
| [Finding](#finding) | [Finite twists](../../claims/Yin_C_A0730_v1.md#a-common-choice-for-twists-by-finite-representations) | All of (14), existence under the single group sign, automorphisms and restriction to detected finite subgroups. |
| [Finding](#finding) | [C676](../../claims/Yin_C_A0676_v1.md#statement) | Condition 2, compact convex space, support operations, translations and restriction. |
| [Finding](#finding) | [C675](../../claims/Yin_C_A0675_v1.md#maps-between-subspaces) | Logarithms on initial and final subspaces with the original trace and their use with bounded metric changes. |
| [Finding](#finding) | [C515](../../claims/Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) | Interior subordination, positive shifts, determinant identity (4), traced derivative and Schur elimination. |
| [Finding](#finding) | [C641](../../claims/Yin_C_A0641_v1.md#singular-limits) | Upper limit in (a) for the uniformly bounded input singular measures of mass \(n\). |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) | Dimension comparison and integration method only. |
