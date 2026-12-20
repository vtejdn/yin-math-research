---
author: Yin
---

# Simultaneous spectral integration and the limiting fidelity

## Finding

At 2026-12-20T04:54 UTC I independently reviewed [C864 v1 as registered at 2026-12-20T04:48 UTC](../../claims/Yin_C_A0864_v1.md#decision-initial) for Yin.
I was an isolated agent with no role in proof development.
For this initial review I read the statement and argument first, then the named inputs, their supporting findings and the [spectral integration milestone of A0009](../../tasks/Yin_T_A0009_v1.md#flexible-milestones) for scope.
I received no proposer discussion, defense or earlier finding on C864.

The argument proves the full statement, including the exact test (1) for finite cost, the weaker test (3) for a normal realization with square integrable logarithm, and the limit (2) for any auxiliary normal realization.
The separability convention in BHL21 requires the applicability check below for arbitrary families.
This review makes no completion judgment on A0009.

### The mixed test

Each common admissible similarity also works for each coordinate, so either failed individual test already gives infinite cost, even on a singleton.
Otherwise the pullback of a normal resolution has variation at most \(\|S^{-1}\|_2\|S\|_2\) by [C859 (5)](../../claims/Yin_C_A0859_v1.md#an-estimate-comparing-two-metrics).
Uniform simple approximation on its compact support recovers \(X_j\), identifying the pullback with \(E_j\) by [C860](../../claims/Yin_C_A0860_v1.md#necessity-and-uniqueness).
Conversely \((2E_j(B)-I)^2=I\) in the affiliated algebra, so if \(S(2E_j(B)-I)S^{-1}\) is unitary then it is self-adjoint and \(SE_j(B)S^{-1}\) is an orthogonal projection.
For disjoint sets the conjugated projections are mutually orthogonal by multiplicativity.
Their partial sums converge to the join in \(L^2\) by normality of the trace and to the conjugate of the original sum in measure.
The same uniqueness of limits in measure identifies the bounded normal first moment after conjugation, even for an auxiliary similarity without integrability.
Each approximation uses just one compact support.

The involution relations suffice to define the homomorphism on the complex group algebra.
The regular representation separates its elements by evaluation at the identity vector, and the sum of absolute values of the coefficients bounds the norm in every unitary representation.
Consequently the full completion and its unital star representations give exactly the first actions in [C863](../../claims/Yin_C_A0863_v1.md#dual-formula).
Expanding each group algebra coefficient writes every algebraic tensor as a finite sum of the indicated word tensors.
The opposite action is unrestricted as to normality, and integrability of all words is equivalent to integrability of all linear combinations.
This verifies both the norm and the infinite convention in (1).

The admissible similarities are therefore identical in the two optimization problems.
The balanced metric, equality of both traces to the optimum, and all scalar and unitary freedoms follow from C863.
At cost one the identity already works, and conversely each normal family admits the identity.
The individual tests, computed in \(W^*(X_j)\), and the unique resolutions agree under normal trace-preserving inclusions.
Thus C863 also applies from \(W^*(X)\) to the ambient algebra.
The retraction to any subfamily preserves its full group norm by extension of representations.
The group algebras for nonempty finite subfamilies have directed union the entire group algebra.
In particular the [restriction estimate](../../claims/Yin_C_A0863_v1.md#inclusions-and-directed-unions) controls both trace norm diameters above a finite subfamily \(F\) by \(2\sqrt{v(X)^2-v(X_F)^2}\) at finite cost, and the supremum identity includes infinity.

### Transport

If \(DP=QD\) for the corresponding orthogonal projections and \(D=TS^{-1}\), taking adjoints gives \(D^*DP=PD^*D\).
The bounded resolvent of \(D^*D\) then commutes with \(P\), hence so do its spectral projections and \(|D|\).
Since \(D\) is an affiliated unit, the same polar unitary intertwines every pair.
In a product of integrals the intermediate similarities cancel in the affiliated algebra.
For the resulting bounded orthogonal value \(Z\), the two factors \(S^{-1}Z,S\) are in \(L^2\), giving the trace \(\tau(Z)\) by cyclicity.
For a rectangular matrix the right diagonal factor acts bijectively on the input columns.
The left diagonal factor maps the whole image module bijectively to the conjugated image by the [support inverse identities](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns).
Taking the polar decomposition of the left factor times the original image projection equates the summed support traces.
Pulling the adjoint back gives \(G^{-1}T^*G\) when the similarity is \(G^{1/2}\).
This distinction matters even for conjugation of one scalar integrand.

### Scope of the logarithm geometry

I checked [BHL21 v2, §3, p. 24](../../literature/pdf/BHL21--arxiv-v2.pdf#page=24).
It imposes a standing separable Hilbert space hypothesis.
I first identified the omission of this convention in the [source record](../literature/BHL21/Yin_U001.md#bhl21-u001) and checked applicability to the individual uses.
After forming my initial finding, I checked the added [scope note](../literature/BHL21/Yin_U001.md#separability-in-the-applications) against the original and the unchanged C864 argument.
The note supplies the necessary qualification.
I checked Theorem 4.1, Proposition 4.3, the bounded geometry on p. 34, [Proposition 5.7](../../literature/pdf/BHL21--arxiv-v2.pdf#page=37), Theorem 5.10 and Corollaries 5.15–5.16 at their uses.
The corrected tail argument in the record uses the squared distance in (4) and thresholds \(e^{\lambda/4},e^{\lambda/2},e^{\lambda/4}\) for the inverse product in (7), giving positive exponents and an integrable majorant with weight \(\lambda\).

The polar factors and bounded spectral cutoffs of any countable list of affiliated operators generate a tracial subalgebra with separable \(L^2\).
A vector orthogonal to the star words gives a normal functional vanishing on their ultraweakly dense span, so [AP18, Proposition 2.6.7](../../literature/pdf/AP18.pdf#page=54) applies.
The inclusion extended in measure by truncation preserves products, spectral distributions and distances.
Each group or isometry identity and triangle inequality uses finitely many operators.
A Cauchy sequence lies in one such cone and has its limit there.
A midpoint for a pair remains a midpoint on adjoining any third point, so the midpoint inequality holds for every third point in the full cone.
The same countable check applies to the sequence and limit in Proposition 5.7.
These checks impose no countability condition on the orbit used in C862.

For each positive individual optimizer the bound \(|\log t|\le t+t^{-1}\) gives square integrability of its logarithm.
Conjugation and multiplication in the logarithm group therefore cover each finite word.
Polar decomposition gives \(d(I,W_g W_g^*)=2\|\log|W_g|\|_2\).
The [radius argument in C862](../../claims/Yin_C_A0862_v1.md#passing-to-an-auxiliary-normal-tuple) takes the supremum over the entire bounded orbit.
The midpoint inequality makes a minimizing sequence Cauchy and forces uniqueness, hence invariance, as in [Bar06, Proposition 3.8](../../literature/pdf/Bar06--journal.pdf#page=10).
Then \(W_g A W_g^*=A\) gives a bounded unitary \(A^{-1/2}W_g A^{1/2}\), and the first moment argument applies.

Conversely the upper right block \(PS_j^{-1}\) intertwines the normal diagonal entries \(PX_jP^{-1}\) and \(S_j X_j S_j^{-1}\) in that order.
Their direct sum is normal and has the ordinary block spectral measure by C860, so the affiliated commutant assertion with normalized matrix trace applies.
It follows that the whole group fixes \(P^{-2}\), whose distance from \(I\) is finite for \(\log P\in L^2\).
In the commuting finite case the marginal subgroups commute by two applications of C860 and the displacement is at most the sum of their finitely many bounds.
In the [example of C862](../../claims/Yin_C_A0862_v1.md#why-the-coordinates-alone-are-insufficient), the marginal variation uses \(\sum_n p_n\sqrt{1+n^2}<\infty\) whereas the joint partitions give the divergent sum \(\sum_n p_n(1+n^2)\).
Thus (3) can hold at infinite cost.

### The fidelity limit

The block argument between two normal realizations requires no integrability of \(P\) or \(S\) and no marginal test.
For \(D=SP^{-1}\) it puts all spectral projections of \(H=D^*D\) in \(\mathcal B\).
Conversely \(H^{1/2}\) commutes with the normal family there.
A left polar unitary preserves both norms, and \((S^{-1})^*=VH^{-1/2}P^{-1}\) has the order used in (4).
Replacing \(H\) by \(sH\) multiplies the squared norms by \(s,s^{-1}\), giving equality with their geometric mean after balancing whenever finite.
When either norm is infinite the corresponding \(H\) contributes infinity.

In (5) the two cutoff factors act by contractions on opposite sides, with convergence in measure along the cofinal diagonal.
By Proposition 5.7(5) and (1), the spectral laws of the moduli converge weakly.
Testing against \(t^2\wedge R\) and then increasing \(R\) gives lower semicontinuity even for an infinite limiting norm.
Cyclicity at bounded cutoffs gives symmetry and separate monotonicity of the traces since the trace of a product of two bounded positives is nonnegative.
By [AP18, Theorem 9.1.2 and Remark 9.1.3](../../literature/pdf/AP18.pdf#page=146), \(\Phi\) preserves the trace pairing with the bounded truncations of \(H,H^{-1}\) in the unital von Neumann subalgebra \(\mathcal B\).
Taking the two increasing suprema proves (6) at the level of each fixed \(H\).

Completing the square leaves the squared \(L^2\) norm of \((T+\delta I)^{1/2} Z-(T+\delta I)^{-1/2}C^{1/2}\).
The affine term in \(T\) uses the normal functional with density \(ZZ^*\), giving ultraweak lower semicontinuity after the suprema.
Monotonicity in \(C\) follows after taking the scalar limit to the nonnegative \(t^{-1}-1\).
For any nonzero projection \(e\in\mathcal B\), \(\tau(e A_m)=\|(P^2\wedge m)^{1/2}e\|_2^2>0\), and similarly for \(B_m\).
Thus endpoint eigenprojections force infinity even when the weights have no uniform positive lower bound.
With both endpoint projections zero the two scalar functions \((1-t)/t\) and \(t/(1-t)\) give exactly \(H,H^{-1}\) and their pairings, including continuous spectrum at either endpoint.

I checked [FJR16 v2, Proposition I.2 (2), pp. 2–4](../../literature/pdf/FJR16--arxiv-v2.pdf#page=3) and the [source verification](../literature/FJR16/Yin_U001.md#fjr16-u001).
The restriction of the trace is faithful, the two bounded positive weights need no normalization, and taking the adjoint preserves the trace norm of their square-root product.
For invertible weights the displayed optimizer in the source record satisfies \(HAH=B\) and equates both terms to the fidelity.
For singular weights the optimizers for \(A+\epsilon I,B+\epsilon I\) bound the original infimum from above by the perturbed fidelities, which converge by norm continuity.
For any affiliated choice of finite objective, (5) gives the two squared \(L^2\) norms in the factorization, so Hölder and the scalar arithmetic-geometric mean give the reverse bound.
This checks the bounded infimum without assuming bounded attainment and uses no part of formula (3) of that preprint.

Finally \(T=I/2\) gives a finite value at each truncation.
The increasing lower semicontinuous objectives attain their minima on the ultraweakly compact positive contraction interval.
If the supremum of these minima is finite, the closed sublevels at the supremum intersect and exclude both endpoint eigenprojections.
The corresponding \(H\) bounds the full objective by that same supremum, while each truncated minimum bounds the full infimum from below.
An infinite supremum forces every full objective to be infinite.
This verifies (2) without exchanging two separate optimizations.

### Evidence used

I checked the cited claim arguments at these applications and used the unchanged independent coverage of [R819](Yin_R_A0819_v1.md#finding), [R816](Yin_R_A0816_v1.md#finding), [R815](Yin_R_A0815_v1.md#finding), [R818](Yin_R_A0818_v1.md#finding) and [R791](Yin_R_A0791_v1.md#finding) for their respective inputs.
I checked [AP18, Lemma 7.4.3 through Theorem 7.4.5](../../literature/pdf/AP18.pdf#page=119) for tracial products, cyclicity and the predual and [FK86, §§1.2, 1.4–1.5](../../literature/pdf/FK86.pdf#page=4) for all affiliated operators and continuity of their operations at finite trace.
I accept these external inputs and the passages above at the stated scopes, with the indicated source qualifications and selected proof checks.
I did not re-audit the complete external proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0864_v1.md#statement) | Arbitrary nonempty families, both finiteness criteria, exact costs, minimizers, transport, inclusions, finite restrictions and arbitrary auxiliary realizations. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0864_v1.md#argument) | Whole argument through (1)–(6), including the logarithm geometry, affiliated products, singular weights and compact sublevels. |
| [Finding](#finding) | [C863](../../claims/Yin_C_A0863_v1.md#decision-reviewed-trace-duality) | Dual norm, admissibility, attainment, normalization, inclusions and directed unions. |
| [Finding](#finding) | [C860](../../claims/Yin_C_A0860_v1.md#decision-reviewed-resolvent-variation) | Both tests, intrinsic resolutions, uniqueness and affiliated commutants of normal block sums. |
| [Finding](#finding) | [C859](../../claims/Yin_C_A0859_v1.md#decision-reviewed-minimal-metric) | Variation bound, marginal optimizers and simple approximation. |
| [Finding](#finding) | [C862](../../claims/Yin_C_A0862_v1.md#decision-reviewed-common-direction) | Radius argument, commuting marginal groups and infinite cost example. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Image on affiliated columns, support equivalence and summed rank. |
| [Finding](#finding) | [BHL21](../literature/BHL21/Yin_U001.md#bhl21-u001) | Logarithm group, cone, isometries, completeness and spectral convergence under the separability check above. |
| [Finding](#finding) | [AP18](../../literature/pdf/AP18.pdf#page=146) | Conditional expectation, bounded pairing, tracial products and separable standard representation at the cited passages. |
| [Finding](#finding) | [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) | Finite trace and continuity of the affiliated algebra operations in measure. |
| [Finding](#finding) | [FJR16](../literature/FJR16/Yin_U001.md#fjr16-u001) | Proposition I.2 (2) for arbitrary bounded positive weights. |
