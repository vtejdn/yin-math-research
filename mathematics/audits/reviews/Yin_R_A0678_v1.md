---
author: Yin
---

# Independent review of optimization over limits of integral matrices

## Finding

At 2026-12-16T01:35 UTC I independently reviewed for Yin the [statement](../../claims/Yin_C_A0727_v1.md#statement) and full argument of the [initial C727 v1 candidate](../../claims/Yin_C_A0727_v1.md#decision-initial), Git blob `3183fb09cd0c05a32ad198e47d15f29ec210a6ba`.
I worked in a separate context with no contribution to development or repair.
I received the fixed input, the three relevant Task versions and the scope of review.
I read the applicable rules, mathematical inputs and original finite-orbit comparison without drafts, development dialogue or proposer defenses.
I formed and reported my initial findings before consulting the independent reviews of the upstream arguments.

The proof establishes (3) and its group consequence for all the stated sizes, inputs and parameters.
The common supremum permits comparison of two near maximizers inside one enlarged limit even when their joint distribution is unknown.
The second enlargement needs only lower semicontinuity of rank.
I found no unresolved mathematical dependency in this scope.

### The trials and the parameter

For a fixed word from \(H\), inverse permutations agree with the models of inverse elements off a negligible fraction by the multiplication tests.
The coefficient of the word is exactly the image under \(\psi\) of its product.
The group trace vanishes unless that coefficient is the identity.
In that case a nonidentity product has nontrivial \(\theta\)-image by injectivity, and its limiting fixed fraction is zero.
An identity product fixes an asymptotically full fraction.
Thus the subgroup marginal is the regular trace, including for finite \(A\) or trivial \(\theta\)-image.
The class of models is nonempty since a left translation can be completed from a partial bijection of a Følner set and the finitely many required translations work together away from their boundaries.
Disjoint repetitions allow the sizes to diverge even for finite \(A\).

The limiting positive tracial functional has bounded left and right multiplication by each fixed letter, by the corresponding norm inequalities on the models.
The right polynomial vectors are dense, so the trace vector separates the left algebra.
Equality of joint moments identifies the two polynomial Hilbert spaces and intertwines the generators, giving a trace-preserving normal isomorphism of their generated algebras.
For a marginal one uses its own cyclic subspace, where the representation is still faithful by the trace.
Normal inclusions preserve the support projections of bounded matrices, hence kernels, closed coordinate images and intersections.
This applies in each finite amplification and preserves the same \(p\) over \(M_H\) even if \(p\) has no model among the finite systems.

I checked the [tracial rank theorem](../../claims/Yin_C_A0726_v1.md#statement) for bounded tuples with nonnegative integral logarithms.
An integral linear test of outer size \(k\) is a test of size \(kN_i\) over \(\mathbb ZB\), with the omitted-zero logarithm divided by \(N_i\).
This gives C726 (1) with \(C=0\) even after replication and adjoining a permutation with trivial \(B\)-labels.
No higher direct power of the coefficient group is needed.
Each coordinate image has projection \((LQ)(LQ)^\dagger\), where \(Q=I-D^\dagger D\) for the system matrix \(D\).
On affiliated columns this image equals its support module, so equating or summing two outputs gives the meet or join even when the Hilbert images are nonclosed.
The relative inverse graph equations in [C726](../../claims/Yin_C_A0726_v1.md#images-of-kernels-and-intersections) realize the regular expressions, and taking left supports of matrix approximants gives rank density by [C417 (8)](../../claims/Yin_C_A0417_v1.md#operations-and-limits).
Each such expression involves a finite sublist.
This proves the required approximation both for \(E_H\) and for \(E\) with countably many extra letters.

The projection dimension formula gives \(\rho(Q,Q')=d(Q\vee Q')-d(Q\wedge Q')\).
For nested projections the increase in intersection dimension with \(p\) is bounded by the dimension increment.
Comparison with the meet then gives the rank continuity used in (4), with Lipschitz constant at most \(1+t\) for \(F_t\).
The subgroup maximum exists by [C417](../../claims/Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) with [R359](Yin_R_A0359_v1.md#rank-filtrations).
Approximating subgroup projections by trials gives \(\Phi\ge\phi_H\), and the same approximation works within every fixed limit.
Both value functions are suprema of affine functions with slopes in \([-n,0]\).

At a differentiability point of \(\Phi\), the two bounds on \(d(Y)\) follow by testing \(Y\) at \(t+h\) and \(t-h\) respectively.
At zero error both tend to \(-\Phi'(t)\).
For \(Q,Q'\) in the same limit, supermodularity follows since the join of their intersections with \(p\) lies below the intersection of their join with \(p\).
The meet and join of two trials with loss at most \(\epsilon\) therefore each have loss at most \(2\epsilon\) relative to the global supremum.
Choosing the zero-error width below \(\alpha/2\) and then \(4\epsilon/h<\alpha/2\) gives (5) uniformly in the limit.
No lattice operation across different tracial realizations is used.

### The two sizes and the permutation

For fixed \(j\) I used the [partition argument of C454](../../claims/Yin_C_A0454_v1.md#finite-partitions-along-the-subgroup) with [R396](Yin_R_A0396_v1.md#sofic-descent).
A fixed list of label locations is distinct outside a negligible set, and each such neighborhood overlaps boundedly many others by bijectivity.
The pattern frequencies have variances tending to zero, so countably many finite tests can be accommodated by a diagonal choice of labels.
The tie rule fixes the position even at erroneous sites.
The anchor and position determine a unique site, giving exact partitions, with the finitely many zero-frequency shapes occupying a vanishing fraction.
The least label on the two candidate lists lies in their overlap except for the indicated symmetric difference ratio and a tie probability bounded by \(2|F_j|^2/q_j\).
Inversion gives the left Følner estimate for the ratio.
The exceptions at \(x\) and \(Sx\) together bound the commutation error because on the other sites the change \(f\mapsto\theta(h)f\) commutes with the position-preserving permutation.
The coefficient \(\psi(h)\) is unchanged.

On the disjoint union every original word trace and every error fraction before conjugation is the average for the two halves.
Here the site divisor is \(2N_iN_l\) and the outer trace is still summed.
If (6) fails, the strict excess can be retained first along a subsequence of \(j\) meeting successively longer commutation tests and then at pairs with arbitrarily large minimum index for each such \(j\).
Along these choices the original marginal is fixed in the limit, and countability and the per-letter bounds permit extraction of all mixed moments with the offending \(S\).
The commutator squared \(2\)-norm on a generator is at most four times its exceptional fraction.
Thus the limiting unitary commutes with \(M_H\) and its diagonal amplification commutes with \(p\).
The original trial keeps its value and the conjugate is another trial of the same value, obtained by imposing multiplication of the output by this extra letter.
Applying (5) in this common limit contradicts the strict excess by C726 for the two fixed systems on the joint integral tuple.
The proof never requires the limit to be a group double or the extra letters to act by permutations.

### An invariant approximation at all large indices

Equation (6) allows a choice of one sufficiently large \(j\) and then a threshold beyond which every pair has maximum displacement below \(2\alpha\).
I read the competitors for orbit minimization as **all** projections over \(E_B\) in the amplified size, as in [C459](../../claims/Yin_C_A0459_v1.md#repeating-one-choice-at-different-sizes) with [R401](Yin_R_A0401_v1.md#coefficient-descent).
This is a complete lattice by C417, whereas the fixed polynomial trials in (4) need only be closed under finite joins and meets.
The negative distance to an orbit member \(Q\) at \(V\) equals \(2d(V\wedge Q)-d(V)-d(Q)\).
Its average over the orbit is supermodular and continuous along monotone nets.
A sequence with summable losses has tail joins with losses bounded by the corresponding tails, so their meet attains the optimum.
The join of all optimizers is again optimal and is fixed by the permutation group.
Its distance to the original projection equals its average distance to the orbit, bounded by the value at the original projection, which is over \(R_B\).

There are at least two blocks of every positive shape at all sufficiently large pairs.
The common diagonal block minus the common off-diagonal block acts on the sum-zero space, since the maps to all other shapes annihilate that space.
Applying selfadjointness and idempotence to \((v,-v,0,\ldots,0)\) shows this difference is a projection over \(E_B\).
The replacement only changes the constant directions and the exceptional sites, costing at most \(\sum_{p_T>0} n|T|/(2N_iN_l)\) plus \(n\) times the exceptional fraction.
Making this less than \(\alpha\) gives the bound \(6\alpha\) for the sum of the two original distances.
At \((i,i)\) the two errors coincide and are each below \(3\alpha\).
For a list from \((i,l)\) the distance to that reference list at \(i\) is below \(9\alpha\).
Every nonnegative term is multiplied by at most four on changing to \(l\), since the counts per site for a positive shape lie between \(p_T/2\) and \(2p_T\).
Adding the error at \(l\) yields (7) for a single fixed list.
This projection calculation needs neither countability of \(B\) nor the stronger model hypotheses in the statement of C459.

### The two marginals and the group conclusion

I checked the [lamp representation](../../claims/Yin_C_A0454_v1.md#reading-the-finite-blocks-in-a-wreath-product) and its [coefficient version](../../claims/Yin_C_A0459_v1.md#passing-to-the-subgroup) at the scopes of R396 and R401.
Allowing all lamp values on a finite support containing the required translates of the multipliers' supports leaves only the Følner boundary of the positions, proving amenability of \(J\).
Writing group elements in position-then-lamp order, a lamp at \(y\) at position \(x\) reads the character coordinate \(x^{-1}y\).
Inverting the indices yields the independent labels at \(y^{-1}x\).
Finite character expansions implement the pattern test, followed by the translation \(f'f^{-1}\).
These two operations need not commute.
The \(B\)-entries are bounded as entries of projections, commute with the \(J\)-operators and lie in \(E_{B\times J}\) by subgroup inclusion.
The resulting operator is a projection block by block.
For each fixed mixed word the finitely many path tests have converging frequencies, and the coefficient trace on each return is taken in its original order.
This identifies the joint moments with \(V^\infty\), including arbitrary scalar outer matrix units.

Taking a further subsequence of mixed moments of all the entries of \(W_l,V^0[l]\) and the subgroup generators preserves this marginal.
C726 already identifies the other marginal with \(W,U(h)\) using the original integral tuple.
Normal identification of the subgroup algebra in both marginals gives a common \(p\) without any finite-site approximation of its intersections.
For the selfadjoint contraction \(D=W-V^\infty\), the traces of \(I-(I-D^2)^k\) increase to its rank and each is the limit of traces bounded by the ranks of the model differences.
This proves (8) from (7), with no logarithm hypothesis on the coefficient projections.
In particular the common limit need not contain the whole of \(M_{B\times J}\), since the comparison of the objective uses only the marginal generated by \(H,V^\infty\).

The copy of \(H\) in \(B\times J\) meets \(B\) exactly in \(\psi(\ker\theta)\).
Thus (1) and the amenable quotient case of [C417 (6)](../../claims/Yin_C_A0417_v1.md#conclusions) give \(F_t(V^\infty)\le\phi_H(t)\) for every \(t\), including ties.
Equation (8) costs at most \(42(1+t)\alpha\) in the objective, so
\[
     0\le \Phi(t)-\phi_H(t)\le\epsilon+42(1+t)\alpha\le85\alpha.
\]
Letting \(\alpha\) decrease to zero gives equality at the differentiability points of \(\Phi\).
The one-sided slopes of a convex function can differ at only countably many points, since the nonempty intervals between them are disjoint.
Continuity now gives equality throughout \((0,1)\).
In a fixed tuple the trials approach all projections over its rank closure and include the subgroup trials, giving both inequalities in (3).

For the group consequence, word traces include adjoints as in the hypotheses on tuples.
The error on a fixed word from replacing the models of subgroup letters is bounded by the sum of their \(2\)-norm errors times the corresponding products of the other norm bounds.
The regular group moments then identify the generated pair with \(M_H\subseteq M_G\), hence the actual closures with \(E_H\subseteq E_G\).
By inclusion and uniqueness outside the countable exceptional set for each input, equality of value functions gives equality of filtrations.
The largest maximizer at a tie is also determined by the decreasing limit from smaller parameters, by monotone continuity.
The expected support, intersection and algebraic tensor conclusions are precisely [C417 (3)](../../claims/Yin_C_A0417_v1.md#conclusions), covered by R359.

### Source coverage and limits

I checked [Polishchuk and Ryan, arXiv:2612.00906v1, Lemma 2.1(iv) and Theorem 3.1 with proof, pp. 5–7](../../literature/pdf/PR26--arxiv-v1.pdf#page=6).
They minimize the orbit sum of symmetric interval lengths and use integer ranks on a finite-length interval.
This is the attribution for the method.
The real-valued trace argument above obtains existence and invariance from completeness and monotone continuity and uses no integer rounding.

I checked the [adopted C726 argument](../../claims/Yin_C_A0726_v1.md#decision-reviewed-tracial-limits) against [R677](Yin_R_A0677_v1.md#finding).
Removing the new assessment and restoring the original selector recovers the exact C726 blob `c45fc7a395cad170023dc44d58cccd10dae36400` that I read before R677.
I used its independent coverage of the complex rank theorem and source checks, including the tracial construction in Anantharaman and Popa, §2.6.1 and Remark 2.6.3, the affiliated operations in their Theorem 7.2.8 and the regular closure in Jaikin-Zapirain, Proposition 3.4.
I found the source coverage sufficient at these uses.
I did not re-audit the complete external works or assess priority.

This is a proof review of C727 alone.
The proof does not establish the denominator lattice of [A0005 v1](../../tasks/Yin_T_A0005_v1.md#contract), a passage from general hyperlinear models to integral tests in [A0007 v4](../../tasks/Yin_T_A0007_v4.md#contract), or direct-product permanence or an intrinsic characterization for [A0008 v2](../../tasks/Yin_T_A0008_v2.md#contract).
I make no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0727_v1.md#decision-initial) | Fixed input and selections of 2026-12-16T01:30 UTC. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0727_v1.md#statement) | All assumptions, arbitrary coefficient group cardinality, finite and countable extra lists, all projections, sizes and parameters, and the group consequence. |
| [Finding](#finding) | [Supremum](../../claims/Yin_C_A0727_v1.md#a-common-supremum) | Tracial identification, trial representations, rank approximation, both value functions and uniformity of (5). |
| [Finding](#finding) | [Conjugation](../../claims/Yin_C_A0727_v1.md#comparing-two-sets-of-sites) | Replication, finite patterns, commutation, joint integral tests and (6). |
| [Finding](#finding) | [Repetition](../../claims/Yin_C_A0727_v1.md#a-fixed-list-of-projections-over-the-coefficient-group) | Invariant minimizer, sum-zero spaces, common list and constants in (7). |
| [Finding](#finding) | [Limit](../../claims/Yin_C_A0727_v1.md#the-limiting-block-projection) | Lamp action, joint moments, lower semicontinuity in (8), amenable quotient and the conclusion for all parameters. |
| [Finding](#finding) | [Group](../../claims/Yin_C_A0727_v1.md#application-and-scope) | Replacement in tracial norm, regular trace identification, filtration equality and its scope. |
| [Finding](#finding) | [C726](../../claims/Yin_C_A0726_v1.md#statement) | Fixed complex systems, distances and mixed moments for bounded integral tuples, including adjoined permutations. |
| [Finding](#finding) | [C726 limits](../../claims/Yin_C_A0726_v1.md#passage-to-an-arbitrary-limit-trace) | Lower semicontinuity (3) without determinant tests. |
| [Finding](#finding) | [C726 approximation](../../claims/Yin_C_A0726_v1.md#uniform-control-for-fixed-systems-and-their-rank-limits) | Tracial realization and finite-system approximation of projections on finite sublists. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#conclusions) | Complete lattice, supermodular extrema, equality of values, amenable quotient in (6) and all three assertions in (3). |
| [Finding](#finding) | [C454](../../claims/Yin_C_A0454_v1.md#finite-partitions-along-the-subgroup) | Label frequencies, positions, positive shapes and uniform commutation. |
| [Finding](#finding) | [C454 lamps](../../claims/Yin_C_A0454_v1.md#reading-the-finite-blocks-in-a-wreath-product) | Amenability and character representation of pattern tests. |
| [Finding](#finding) | [C459](../../claims/Yin_C_A0459_v1.md#repeating-one-choice-at-different-sizes) | Invariant projections and two-size comparison after the displacement estimate. |
| [Finding](#finding) | [C459 coefficients](../../claims/Yin_C_A0459_v1.md#passing-to-the-subgroup) | Fixed coefficient lists and subgroup word moments in the wreath product. |
| [Finding](#finding) | [Polishchuk and Ryan](../../literature/pdf/PR26--arxiv-v1.pdf#page=6) | Lemma 2.1(iv), Theorem 3.1 and proof on pp. 5–7 as attribution for finite-orbit minimization. |
