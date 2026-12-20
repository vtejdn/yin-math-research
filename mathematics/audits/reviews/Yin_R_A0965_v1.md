---
author: Yin
---

# Conditional atoms and generic rank at a commuting unitary

## Finding

At 2026-12-20T18:48 UTC I independently reviewed for Yin the full [statement](../../claims/Yin_C_A1007_v1.md#statement) and [argument](../../claims/Yin_C_A1007_v1.md#argument) of C1007 v1 as [registered at 2026-12-20T18:44 UTC](../../claims/Yin_C_A1007_v1.md#decision-initial).
I was a separate Codex reviewer with no role in the proof's development.
I received the fixed proposal, the applicable rules, its dependencies and the [Task contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
I formed my findings from the argument and its inputs before comparing the reviews of the dependencies.
I received no proposer discussion, defense or earlier review of this claim.

The argument establishes the full statement, including attainment, generation, (3) and (4) with the summed trace and the generic rank assertion for each fixed expression.
I found one incorrect section locator, identified below, and no unresolved mathematical step.
The result concerns a unitary commuting with the coefficient algebra and does not settle the general spectral problem in A0009.

### Attainment and the independent coordinate

The trace pairing gives a normal faithful expectation at every matrix size.
For \(x\in C\), bimodularity gives \(dE_D(x)=E_D(x)d\) for all \(d\in D\), so all the conditional weights used in the tree lie in \(Z\).
At a fixed node the maximum over descendants is the maximum of the two decreasing child sequences, and this finite maximum commutes with their order limits.
The comparison projection of the two child limits belongs to \(Z\), including on a tie.
Thus the chosen central pieces refine one another and select the root value at each level, while each chosen weight dominates its own limiting value.
Normality then gives \(E_D(q)=b_{\mathbb T}\) by the two bounds on \(E_D(q_l)\).

The error between any two later central representatives is bounded in norm by the largest diameter at the earlier level.
The same bound compares the representative to \(u\) on \(q\), giving \(q\le e1_{\{u=z\}}\).
For each central \(w\), on \(e1_{\{u=w\}}\) the two arc projections coincide even at half-open endpoints.
Summing the expectations on the central cuts \(1_I(w)\) bounds this event's weight by the level maximum and hence by \(b_{\mathbb T}\) in the limit.
This proves attainment even if some nested half-open arcs have empty intersection.
Only countably many levels and spectral operations enter.
On successive remainders the maxima decrease and \(j a_j\le I\), so the residual maximum is zero, including after finite exhaustion.
For \(i<j\) the cut \(1_{\{z_i=z_j\}}\) annihilates \(e_j\) and therefore \(s(a_j)\).

With zero maximum the widths \(\max_I p_I\) decrease to zero in order.
The cumulative left endpoints increase under refinement on the corresponding spectral pieces and stay below the old right endpoints.
The Lipschitz sum error therefore tends to zero in trace, and normality applied to continuous approximation and then bounded monotone limits gives (2).
For any central endpoint \(s\) the event \(V=s\) has trace at most the mesh by summing (2) against the disjoint central cuts of \(s\).
This includes \(0\) and \(1\).
Removing both endpoints on each piece leaves disjoint open intervals in the joint calculus, so each arc projection is recovered, including zero-width pieces.
The arcs generate the circle Borel sets.
The trace inner product on products \(d g(V)\) factors by (2), and their linear span is dense in the trace Hilbert space of the generated algebra.
The resulting unitary intertwines both left representations and gives the tracial spatial product.

Conversely, multiplication by \(e_z\) on \(Z\) is a normal star homomorphism into the corner.
After removal of its central kernel its unit ball has compact ultraweak image and the map is isometric.
Bounded strong density thus gives weak closure of the range.
It contains the restrictions of both generators of \(C\).
A selfadjoint lift of \(Ve_z\) clipped to \([0,1]\) gives a central endpoint, so \(e_z\) is null under (2).
Attainment now forces \(a=0\).

### The affiliated equation

In \(D\vee C\) the diagonal \(u\) is central, and the corner kernel \(P\) commutes with it.
For \(p=s(H)\), faithfulness and the trace pairing give
\(\|(I-p)P\|_2^2={\rm t}((I-p)H)=0\), hence \(P\le p\le L\).
In the affiliated ring \((TP)(TP)^*=uPu^*=P\).
For \(d_n=1_{[0,n]}(|T^*|)\) the bounded matrix \(d_nT\) has norm at most \(n\) by polar decomposition.
The bounded identity \((d_nT)P(d_nT)^*=d_nPd_n\) therefore gives
\[
             d_n T H T^* d_n=d_n H d_n
\]
by bimodularity.
The trace of \(I-d_n\) tends to zero.
Continuity of products in measure gives (5) without applying the expectation to an unbounded factor.

With \(H^{-1/2}\) supported on \(p\), (5) gives \(SS^*=p\) and \(S=pSp\).
Polar decomposition gives boundedness and an initial projection under \(p\) of the same trace as \(p\), hence \(S^*S=p\).
For \(J=H^{-1/2}P\) one has \(H^{1/2}J=P\) and \(JP=J\), so the initial support is exactly \(P\).
Also \(SJ=H^{-1/2}TP=uJ\).
Consequently the range support \(l=JJ^\dagger\) lies in \(p e_\infty\), is killed by \(S-u p\) there and has trace \({\rm t}(P)\).
In the commuting spectral calculus of the two corner unitaries their equality projection is bounded by the matching arcs at every level.
Writing \(m_j=\max_{I\in\mathcal I_j} E_D(e_\infty 1_I(u))\), the trace pairing bounds the sum on these arcs by
\({\rm t}(m_j\sum_I 1_I(S))={\rm t}(m_j p)\le b\,\tau(m_j)\).
Normality makes this tend to zero.
The case \(p=0\) follows already from \(P\le p\).

On \(e_j\) central cutting preserves the kernel, giving precisely \({\rm t}(a_j K_j)\) by the trace pairing.
For a finite list, split the center by the supports of the \(a_j\).
On each piece all active differences \(z_i-z_j\) have zero kernel and hence an affiliated inverse.
Applying the product of the other eigenvalue factors to a dependence isolates one vector with an invertible central coefficient.
Thus the row adding the active kernel modules has full initial support on their external direct sum and final support under \(L\).
Its polar part identifies the traces on every central cut, including after weighting by \(a\).
Using \(a_j\le a\) and normality gives the claimed sum bound \({\rm t}(aL)\) without assuming orthogonality of eigenmodules of a nonnormal operator.
For \(L=I_b\) this is \(b\,\tau(a)\), attained exactly as claimed by \(z_1 I_b\).

### Pencils and expressions

In C993 the leading coefficient is here \(-B\) and the constant coefficient is \(A\).
With its notation \(P_{j+1}=B^{-1}(Q_j)\) denotes the inverse image and \(Q_{j+1}\) is the image of \(A P_{j+1}\).
In the larger algebra \(uB P_{j+1}\) has image in \(Q_j\), since \(u\) commutes with the old projections and affiliated coefficients.
Inductively that whole summand is already attained from \(P_j\) under \(A-uB\).
Thus the next image equals \(Q_{j+1}\), starting with \(Q_0=0\).
The rank distances of the monotone projections to their limits are trace differences.
Continuity of supports in rank gives the limiting image \(Q\) and \(P=B^{-1}(Q)\).
The projection \(I-P\) maps the full kernel onto the compressed kernel since an output in \(Q\) can be cancelled from \(P\).
Its own kernel has dimension \({\rm t}(P)-{\rm t}(Q)\).

The compression of \(-B\) to \(I-P\) and \(I-Q\) has full initial support \(I-P\).
Projection off its image and application of its relative inverse thus give exactly the constraint and \(T_0x=ux\) in C993 (7).
Commutation passes the constraint to every \(T_0^k x\), and the decreasing intersection persists by normality.
On this invariant \(L\) the converse follows by multiplying back by the compressed leading coefficient.
These arguments apply on every central cut for scalar or central substitutions as well.
Scalar interpolation on any finite list gives the same direct sum dimension bound as above, so only countably many scalar eigenmodules are nonzero.
Outside that one set the constant contribution is attained on every cut at once and is minimal on every cut by positivity.
Approximation by positive central step functions identifies its weighted value with \(r_c\).
Subtracting this same contribution at each \(z_j\) gives precisely the nonnegative terms in (3).
The estimate follows from \(L\le I_b\).
If \(a\ne0\), the size-one attaining example in (4) has strictly positive nullity whereas its scalar minimum is zero.
This checks the converse to genericity for pencils.

Clearing Laurent powers preserves the kernel on the circle and at \(u\).
Successive powers of the input give the inverse to first-coordinate projection on the polynomial graph, with constant polynomials covered directly or by a zero leading block.
Although C837 begins with a bounded alphabet, the graph equations used here hold on affiliated columns throughout.
Indeed \(y=X^*w\) puts \(y\) on the initial support and \(X^*(Xy-v)=0\) forces \(Xy=XX^\dagger v\), so the output is \(X^\dagger v\) and such a witness always exists.
Adjoints reverse products, commute with taking relative inverses and replace the unitary by its inverse.
Thus each fixed expression has one finite system with Laurent coefficients for all substitutions.
Projecting its solutions to the output gives rank equal to the nullity of the system minus the nullity with output set to zero.
Both are covered by the pencil argument when \(a=0\), with the union of two countable exceptional sets for this expression.

### Inputs and source checks

In the proposal as first inspected, both references for weak closure point to C911's averaging section.
The proof is in [Normal extension as a central condition](../../claims/Yin_C_A0911_v1.md#normal-extension-as-a-central-condition).
Correcting those two links leaves the argument unchanged.
The [AP18 source unit](../literature/AP18/Yin_U001.md#ap18-u001) supplies the bounded density used there.
I checked the finite trace hypotheses in [FK86, Sections 1.2 and 1.4–1.5](../literature/FK86/Yin_U001.md#measure-topology-interface) at the matrix levels above and the inverse convention in [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions).
The [Del20 inspection](../literature/Del20/readme.md#yin) supports the comparison with Theorem 2 and Lemma 3 about conditional splitting and independent uniform variables.
The generation assertion is proved locally.
I used these retained source checks at their recorded scope and did not re-audit the external proofs.

For the unchanged inputs I compared [R793](Yin_R_A0793_v1.md#finding), [R868](Yin_R_A0868_v1.md#finding) and [R939](Yin_R_A0939_v1.md#finding) on expectations, normal images and supports.
I also checked [R951](Yin_R_A0951_v1.md#finding) on the pencil reduction, [R359](Yin_R_A0359_v1.md#rank-filtrations) on rank continuity and [R430](Yin_R_A0430_v1.md#transcendental-rank-finding) on scalar interpolation.
For graph operations I compared [R959](Yin_R_A0959_v1.md#finding), [R791](Yin_R_A0791_v1.md#finding) and [R172 v2](Yin_R_A0172_v2.md#whole-finding).
The commuting substitution and the central weighted bounds were checked here.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1007_v1.md#statement) | All quantifiers, (1)–(4), absence of a separability hypothesis, generation, converse, rectangular affiliated pencils and generic ranks for fixed expressions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1007_v1.md#argument) | Whole proof including the dyadic choices, endpoints, (5), both supports, all central cuts, the commuting substitution and the relative inverse systems. |
| [Finding](#finding) | [C839](../../claims/Yin_C_A0839_v1.md#gluing-the-tracial-data) | Normal faithful expectation, bimodularity and trace pairing on matrices. |
| [Finding](#finding) | [C911](../../claims/Yin_C_A0911_v1.md#normal-extension-as-a-central-condition) | Closed image of the normal representation on an equality event. |
| [Finding](#finding) | [C981](../../claims/Yin_C_A0981_v1.md#subspaces-and-the-upper-bound) | Domination by the support of the expectation. |
| [Finding](#finding) | [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) | Finite trace and continuity of multiplication for the truncated identity. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Support calculus, images on affiliated columns and the inverse graph with its adjoint. |
| [Finding](#finding) | [C993](../../claims/Yin_C_A0993_v1.md#decision-reviewed-corner-pencil) | The construction in (4)–(7), the scalar minimum and the limits underlying the commuting extension. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Formula (8) and support continuity in rank. |
| [Finding](#finding) | [C488](../../claims/Yin_C_A0488_v1.md#other-matrices-fields-and-eigenvalues) | Scalar interpolation on finite lists of eigenmodules. |
| [Finding](#finding) | [C1001](../../claims/Yin_C_A1001_v1.md#two-tests-after-any-number-of-steps) | The successive-power graph and first-coordinate isomorphism. |
| [Finding](#finding) | [Del20](../literature/Del20/readme.md#yin) | Scalar comparison only at the retained statement level. |
