---
author: Yin
---

# Independent review of trace identities at bounded group support

## Controlled trace

At 2026-12-12T22:36 UTC I reviewed for Yin the [working-tree candidate dated 2026-12-12T22:30](../../claims/Yin_C_A0400_v1.md#decision-controlled-trace).
I received the fixed candidate, review assignment and human objective in a separate context and took no part in proof development.
I read no drafts, development dialogue or author defenses.
I reconstructed the obligations and formed my initial findings before consulting the earlier reviews used below.
I then checked their exact inputs and reread the clarification following (6) that the construction makes no assertion of division-closure membership.
This clarification leaves the argument unchanged.

The [proof](../../claims/Yin_C_A0400_v1.md#argument) establishes all four parts of the [statement](../../claims/Yin_C_A0400_v1.md#statement) with that scope.
I found no unresolved mathematical dependency.

### The class sum and the exterior cycle

I checked [Theorem 2.1, pp. 6–7](../../literature/pdf/Ope26g.pdf#page=6) and [Sections 7–9 through the proof of Theorem 1.1, pp. 22–28](../../literature/pdf/Ope26g.pdf#page=22) in the 33-page OpenAI preprint of 24 September 2026.
I accept the geometric theorem using the [independent support-proof review](Yin_R_A0308_v1.md#support-theorem) for its unchanged proof in Sections 2–6.
I checked the change from matrix traces to arbitrary linear traces directly.

Every linear functional on the vector space of classes pulls back to a cyclic functional, and these functionals separate classes even in infinite dimension.
The finite support generates a countable group.
For each ambient class one sums over all subgroup classes it meets on that support, choosing a representative in the subgroup for each summand.
Orders are unchanged.
If there is no such summand the sum is zero.

The product of the increments fixes the conjugate of \(g\), so starting points for that product differ by left multiplication by the centralizer \(J\).
The remaining points are then fixed by the increments.
This gives finite sums and identifies the length-one total with the required class sum after applying the functional.
The twisted rotation is invertible and cycles the ordered factors because the simultaneous left translation by \(g\) leaves the first increment unchanged.
The last deletion sums the two factors meeting at the deleted vertex with endpoint \(gh_0\).
The same convolution applies at interior vertices, and the first deletion is the last deletion after twisted rotation, including for two entries.
Fixing the retained tuple removes the simultaneous translation freedom.
This uses only finite sums, cyclicity and the coefficient equations in their original order.

Take the degree bound to be at least two, fixed independently of \(m\).
The right steps give a simple connected graph on \(\langle g\rangle\backslash G\), and the reduced centralizer acts freely since a lift fixing a vertex is a power of \(g\).
In the exterior coinvariants, rotation of an even number of entries has sign \(-1\), so the corresponding chain vanishes.
The boundary of the odd-length chain is that even-length chain.
Every surviving path connects its vertices, and finitely many top simplex orbits give finitely many face orbits as well.
The complementary span of the other oriented simplices is invariant degree by degree, so the boundary vanishes in the smaller coinvariants.
An empty chain already has zero evaluation.

A change of the common centralizer lift shifts both exponents equally.
Antisymmetrization over the reals therefore preserves the difference law, including when a group element interchanges the vertices.
With positions numbered from one, the last-column correction has signs \((-1)^{i+1}\) for \(1\le i\le 2m-1\).
Each minor deletes the old first entry and one further entry.
Its weighted sum is \(q_{m-1}\), using the constant minor and the total weight for \(m=1\).
The signs sum to one, and ordinary rotation has sign \(-1\), giving \(2q_m=q_{m-1}\).
In the alternating deletion sum the added two-form \(\omega\wedge v\) is killed by the outside factor \(\omega\).
Thus the sum descends to the vertices, vanishes on repetitions by taking equal lifts, and is invariant by simultaneous translation.
Two deletions cancel in pairs and the one-deletion signs sum to one.
The evaluation is \(2^{-m}\lambda\), so the geometric theorem for one sufficiently large even dimension forces \(\lambda=0\).
It needs neither a bounded cocycle nor a cycle before coinvariants.
The grading map preserves products by matching degrees.
Summing (1) over the finitely many contributing infinite-order classes gives the claimed equality modulo additive commutators.

### Rational and modular identities

For a realized pattern the free algebra modulo the coefficient equations carries the generic idempotent.
Applying (1) in this quotient is legitimate because it allows arbitrary associative coefficients.
The inverse image of the commutator span is the sum of the ideal and the commutator span upstairs, by lifting each pair of factors.
Rotating \(aF_hb\) to \(baF_h\) uses only the vector space quotient.
A bound \(d\) on multiplier length requires cyclic word coordinates only through degree \(d+2\).
Every word rotation differs from the original by a commutator and expanding arbitrary commutators gives the converse.
The finite linear combination over \(\mathbb C\) supplied by the ideal and commutator calculation makes this rational system consistent for some \(d\).
Elimination then gives a rational solution.

The subgroup obtained by all finite deductions is normal and root closed, so its quotient is torsion-free.
Every homomorphism to a torsion-free group respecting the equalities kills each deduction, including each root step.
A collapsed inequality therefore certifies impossibility, and if none collapses the quotient realizes every required distinction.
The two searches can be interleaved since each individual step is finite.
A certificate may appear even on an impossible pattern.
Taking the first success for each of finitely many partitions still covers every realizable pattern.
Rounding the maximal coefficient sum upwards and making both bounds at least one works even for a zero certificate.
After clearing denominators the coefficients of the residual words sum to zero in each cyclic orbit, hence are integral combinations of differences from one representative.
Reduction modulo any prime avoiding the common denominator preserves (2) at the given support bound.
This proves termination and the total identity without asserting an efficient search or modular vanishing in each separate conjugacy class.

### Traces, the order relation and the approximation bound

Compression at the identity after a unitary translation contracts the operator norm.
For every coefficient test contraction \(b\), the trace pairing with the coefficient at \(g\) equals the full pairing with \(b\otimes g^{-1}\), again a contraction.
Taking the supremum gives the trace norm bound with the same unnormalized matrix trace.
For this pairing I also checked [Anantharaman and Popa, Theorem 7.4.5(i), printed p. 114](../../literature/pdf/AP18.pdf#page=120) in the 338-page draft.
Rescaling a normalized trace multiplies both norms in its identity (7.10) by the same factor.
In each term of (2) the multiplier has norm at most \(\max(1,\|X\|)^{b_s}\), and taking traces removes the commutators.
The nonidentity sum gives the augmented trace minus the group trace, proving (3).

For the complex augmentation I checked [Meckes, 27 April 2019, Theorem 2.16, p. 15](../../literature/pdf/Mec19.pdf#page=15).
Unitary triangularization allows arbitrary complex square matrices.
The smaller of the two distances from a diagonal entry to zero and one is at most twice their product, since the larger distance is at least \(1/2\).
Pairing the triangular defect with the diagonal phases giving nonnegative diagonal entries bounds the sum of the products by its trace norm.
The sum of the chosen endpoints is an integer from zero through \(n\).
The augmented defect has at most \(s^2+s\) coefficient terms, each bounded in trace norm by the original defect.
Thus the increase of \(C_s\) in (4) is independent of \(n\).
The zero matrix gives both estimates directly.

In the average of the first \(p\) powers only the constant term contributes to the trace.
The union of the supports has size at most \(S\).
Each residue occurs \(p\) times among the \(p^2\) sums of two indices.
When a sum crosses \(p\), the remaining exponent lies between zero and \(p-2\), also for \(p=2\).
Thus the defect costs at most a factor \(M^{p-2}\), and the norm of the average costs at most \(M^{(p-1)b_S}\) in (4).
This gives (5) since the distance to all integers is bounded by the distance to the finite set in (4).
The absolute defect is at most \(M^p+1\) times its right support.
These statements also cover a zero \(U\) or a trivial character, and the bound is vacuous for \(p\mid n\).

The [prime-index criterion and its independent review](Yin_R_A0067_v1.md#whole-argument-finding) apply with normal subgroup \(\ker\chi\) satisfying complex strong Atiyah, quotient of prime order and lift of grade one.
Each \((u^i)^*u^i\) belongs to the kernel subgroup algebra of affiliated operators by homogeneity and normality.
Multiplication by \(u^*\) on the left and \(u\) on the right shifts the sum cyclically.
Since \(a\ge I\), the inverse square root is bounded and the square root is affiliated to the same subgroup.
The identities \(V^*V=I\) and \(V^p=I\) give boundedness by polar decomposition and surjectivity by the power identity.
The bounded operator \(Vt^{-1}\) is affiliated to the subgroup and hence belongs to its von Neumann algebra.
No closure under square roots of the division closure is required.

For \(W:=I_n\otimes V\), the difference of the powers is the sum of \(U^j(U-W)W^{p-1-j}\) for \(0\le j<p\).
This contributes \(p M^{p-1}\), and \(p\nmid n\) gives distance at least \(1/p\).
Together these yield the precise denominator and exponent in (6).
On the circle the sign function changes sign under the half turn, and convolution preserves that symmetry.
The kernels have integral one and are bounded by \(4/(m|1-e^{it}|^2)\) away from the identity.
This proves convergence at continuity points and contraction, hence convergence in trace norm and vanishing square defect already at \(n=1\).
Every nonzero Laurent polynomial vanishes only on a null set there, so the division closure is the rational function field, in which the only square roots of one are constant.
The example concerns growing support for the graded unitary relations alone.

### Kernel projections and the two limits of the assertion

I checked [Jaikin-Zapirain, GAFA 2019, pp. 476–479](../../literature/pdf/JZ19.pdf#page=13), especially Propositions 3.2 and 3.4 and the matrix observation in Section 3.4.
Regularity passes to finite matrices, and positive definiteness inherited from the affiliated algebra gives properness there.
All relative inverses agree with the ambient ones by their support identities.
For arbitrary groups the directed union on p. 479 agrees with the concrete closure because each expression involves finitely many group elements and right coset decomposition preserves supports and relative inverses.
I also checked [Anantharaman and Popa, Proposition 7.2.3 and Theorem 7.2.8, printed pp. 103 and 105](../../literature/pdf/AP18.pdf#page=109) for spectral supports and affiliated products with closure in finite tracial algebras.
These external operator and matrix facts are accepted at statement and applicability depth without a new full audit of their proofs.

The positive matrix defining \(b^{-1}\) dominates the identity, so its relative inverse is the actual inverse.
Multiplication by this unit preserves the right annihilator and hence the kernel projection even before boundedness is obtained.
Summing the positive products \((bY_t)(bY_t)^*\) gives \(b-b^2\), proving boundedness for each new coefficient.
For these coefficients the restricted system on \(S\) has all its outputs in \(TS\), so its kernel is exactly the intersection of the full kernel with the restricted input space.
The block from input \(h\) to output \(a\) is indexed by \(ah^{-1}\) in left convolution.
Regularity applied to the Gram matrix puts the restricted kernel projection over \(R_J\).
For a vector in the identity summand, (7) puts its full projection in that intersection, and the residual is orthogonal to the intersection.
Thus the entire identity column agrees on all vectors in \(\ell^2(J)^n\), recovering every coefficient.
There is no claim of equality for the other columns.
The zero input has full kernel, and a zero projection poses no support restriction.

The identity column determines the coefficients of any finite Fourier sum, so the projection identities hold in the algebraic group ring.
Augmentation therefore gives a projection over \(R_J\) and (3) gives equality of traces.
At the identity input in [the independently reviewed formula (8) of C399 v4](Yin_R_A0341_v4.md#regular-graph-filtrations), the image dimension is the full nullity minus the auxiliary nullity, so it lies in \(\Lambda(J)\) without a denominator assumption.
When \(J\) satisfies the torsion-free conjecture this group is \(\mathbb Z\).
In one input coordinate trace one would give the identity projection by faithfulness, forcing \(Y=0\).
Thus nonzero scalar input has zero kernel.

For a general finite-support projection the trace equality still follows from (3).
By [the fixed-group countability finding](Yin_R_A0201_v2.md#all-real-nullities), complex matrix nullities for any fixed countable \(J\) form a countable set, so their additive span over the integers is countable.
In [the reviewed length selection](Yin_R_A0176_v2.md#decorated-lamps) take the lamp \(C_2\), its averaging projection, and \(l=1\) with the first length selected.
Formula (10) gives \(\tfrac14\sum_{j\in A}2^{-j}\), filling \([0,1/4]\).
Formula (9) places each start projection in the regular closure of the product while it acts in the fixed first factor alone.
The torsion-free solvable second factor varies with \(A\).
A trace outside the countable group gives the claimed failure with support exactly \(\{1\}\).

If both factors are torsion-free, universal integrality gives \(\Lambda(J)=\Lambda(J\times G)=\mathbb Z\) and the projection trace belongs to this group by the same coordinate formula.
Conversely a hypothetical failure of [A0001](../../tasks/Yin_T_A0001_v1.md#contract) restricts to a finitely generated torsion-free group \(H\) by the matrix support, already violating the direct-power condition at exponent one.
Use [the reviewed projection assertion of C248 v4](Yin_R_A0201_v4.md#fixed-nilpotent-kernel) at \(k=0\) with \(J:=H\wr\mathbb Z\) fixed and \(G:=L_\theta\) varying.
The projection in \(U_J\) is bounded and the rational regular closure is contained in the complex one.
The nondegenerate interval again provides a trace outside \(\Lambda(J)\).
This is a conditional implication and supplies no actual torsion-free failure.

The inspected sources cover the uses above.
The earlier independent findings apply only to their unchanged inputs.
Neither finite support for a general kernel nor support control along approximations follows, so this finding gives no completion of the universal conjecture.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Controlled trace](#controlled-trace) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Controlled trace](#controlled-trace) | [Statement](../../claims/Yin_C_A0400_v1.md#statement) | All four assertions through (8), the clarified scope after (6), the graded consequence, both projection cases and both directions under torsion-freeness. |
| [Controlled trace](#controlled-trace) | [Argument](../../claims/Yin_C_A0400_v1.md#argument) | Whole proof, including arbitrary cyclic functionals, the interleaved searches and their termination, reduction of certificates, norms, exponents, the circle control, bounded coefficients, the finite window and both projection examples. |
| [Controlled trace](#controlled-trace) | [Sparse chains](../literature/Ope26g/Yin_U001.md#the-complete-support-proof-mechanism) | Theorem 2.1 and the original ordered paths and detector in the 24 September 2026 edition, with the change of coefficients inspected here. |
| [Controlled trace](#controlled-trace) | [Source proof](Yin_R_A0308_v1.md#support-theorem) | Existing independent coverage of the geometric proof in Sections 2–6 of that edition. |
| [Controlled trace](#controlled-trace) | [Prime-index criterion](../../claims/Yin_C_A0036_v1.md#decision-prime-index-witness) | Implication from failure to an affiliated homogeneous element of order \(p\) for the chosen generator. |
| [Controlled trace](#controlled-trace) | [Matrix regularity](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Positive definite involution, support projections and relative inverses in finite matrices. |
| [Controlled trace](#controlled-trace) | [Dimension groups](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Formula (8) at the identity projection for arbitrary discrete groups. |
| [Controlled trace](#controlled-trace) | [Length selections](../../claims/Yin_C_A0177_v2.md#decision-reviewed-decorated-lamps) | Assertion 2 with the order-two lamp, its averaging projection and one varying solvable factor. |
| [Controlled trace](#controlled-trace) | [Countability](../../claims/Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Complex coefficients and a fixed countable group, allowing all matrix sizes and finite supports. |
| [Controlled trace](#controlled-trace) | [Fixed kernel](../../claims/Yin_C_A0248_v4.md#decision-reviewed-fixed-nilpotent-kernel) | Projection in (4) at index zero from failure of the finite direct power test. |
