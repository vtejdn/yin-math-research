---
author: Yin
---

# Independent review of the free sum formula and free unitary compressions

## Finding

At 2026-12-15T21:41 UTC I independently reviewed for Yin the entire [C691 v1 candidate](../../claims/Yin_C_A0691_v1.md#decision-initial) at Git blob `a24e012c72792c78fbaa12529095d8667f858621`.
I worked in a separate agent context and took no part in developing or repairing the proof.
I received the fixed input and scope without the proposer's discussions, defenses or prior verdicts.
I formed my findings from the candidate, the [A0007 v4 question](../../tasks/Yin_T_A0007_v4.md#upgraded-question) and the necessary mathematical inputs before consulting the upstream independent findings.

The argument proves (1)–(22) with the stated hypotheses, real restrictions and trace conventions.
In particular (5) retains any mass at zero, whereas (2), (7) and (19) use the logarithm on the positive singular values.
The integral application assumes \(D(\Gamma*\mathbb Z)\).
This review concerns C691 alone and gives no conclusion about the general hyperlinear question.

### Positive summands

For (8) I checked the passage in [C515 v1](../../claims/Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) from the upper half-plane identity to the norm limit at \(-sI\).
The conditional resolvents stay invertible there, with \(-E_i(({-sI}-T)^{-1})\ge(\|T\|+s)^{-1}I\).
Bimodularity gives \(E(A_iR)=I-H_iC^{-1}\) and hence \(H_1+H_2=C+sI\).
The traced derivatives of the two sides of the logarithmic identity agree and the bounds \(sI\le H_i\le C\le(\|T\|+s)I\) fix the constant at infinity.

In (9) the objective equals \(E(Y^*(A+H)Y)-H\) under \(E(Y)=I\).
The stated \(Y_0\) satisfies this constraint and the cross terms vanish because \((A+H)Y_0\) belongs to the base.
Comparison at the minimizer yields monotonicity and the improvement \((\lambda-1)cI\) in the scaling bound when \(A\ge cI\).
For \(s>0\) the additive \(sI\) already gives a strict improvement for the coupled equations.
At zero the positive lower bound supplies it, and the lower and upper bounds on \(H_i\) keep the limiting subsequence inside the cone.

For (10) the spectral projections at either active endpoint supply feasible inward directions with strictly positive derivative, since \(d\delta<1<cL\).
The order comparison for two stationary points gives both inverse inequalities with a strict common improvement whenever \(\lambda>1\).
Inversion then improves the original two comparisons, contradicting minimality.
This proves uniqueness on the whole cone and gives locally uniform compact bounds on the optimizers after the congruence in (4).
The scalar upper bound for \(m\) follows by squaring the ratio and using \((\|Z\|x-1)^2\ge0\), and scalar trials tending to infinity give the lower bound.

The coercive bound for (5) follows from the two trials \(G=B/c\).
Every divergent eigenvalue of \(B+c^2 B^{-1}\) has a uniformly positive trace weight, while the others are at least \(2c\).
At fixed \(H\), the polar decomposition in (14) reduces the variation of the penalty to \(G'=-(LG+GL)/2\) up to unitary conjugacy.
Cyclicity gives the derivative \(\operatorname{tr}(LM(G))\) of the trial.
Continuity of the unique optimizers makes the upper and lower increment estimates agree to first order.
Faithfulness of the trace pairing then gives complementary \(M(G_i)\), hence inverse \(G_i\).
Conjugating (10) back gives \(E((A_i+H_i)^{-1})=C^{-1}\) for \(C=H_1+H_2\).
The equation \(BH_1^{-1}B=H_2\) fixes \(H_1^{-1/2}BH_1^{-1/2}\) as a positive square root.
The two penalties sum to \(\ell(C)-\ell(B)\), so (8) fixes the minimum and also proves the converse for any inverse optimizing pair.

In (11) determinant multiplicativity preserves the factor order without assuming \(ZG=GZ\).
Raising small eigenvalues and then doing the same for the inverse costs at most \(n\log(1+\delta^2)\).
Passing first at fixed trials to singular \(Z\) preserves the estimate.
On the clipped interval all logarithms of \(Z+G\) have a common lower spectral bound on their arguments, proving uniform convergence and norm continuity of \(m\).
Thus the decreasing regularizations in (5) allow the two infima to be interchanged even for value \(-\infty\).
Conjugation fixes each unique regularized optimizer and minimizer in the real case, and the same limits give the real restrictions.
For (6) commutation with the base preserves the law and the trials under conjugation by \(u\).
The inverse optimizers at \(B=I\) therefore apply to \(Z,uZ^{-1}u^*\).
After congruence the two positive products are opposite Gram operators, and adding \(I\) permits the norm limit even when \(\mathcal P(Z)=-\infty\).

### Projections and the mixed estimate

Schur elimination gives \(\ell_P(G)=\ell(G)+\ell_{I-P}(G^{-1})\), hence the complement symmetry and the same clipping estimate (12).
For \(F=\max(I,G)\) the compression of \(F^{-1}\) on \(I-P\) is at most the corner unit, so the Schur identity gives \(\ell_P(F)\le\ell(F)\).
This and the trial \(I\) yield both bounds in (1).
The penalty is unchanged under a trace mixture, and the clipped corner logarithms differ by at most \(2n|\log\delta|\), proving (13) with the two clipping errors.
Zero weights can be discarded.

In (16) the two scalar values of \(Z_1\) on the complementary corners are reciprocal.
Equality of the base-valued distributions gives the inverse law for \(Z_2\) and equality of the corresponding trial values by continuous functional calculus.
On clipped trials elimination changes the small block from \(PGP\) by \(O_\delta(\gamma+t/\gamma)\) in norm, and the complementary logarithm after removing the scalar term is \(O_\delta(\gamma)\).
The uniform clipping estimates justify taking the supremum before sending \(\delta\) to zero.
The scalar remainder is \(n\log(1+t)\), so the full logarithmic limit is finite.
Faithfulness rules out a nonzero kernel.
The real trial conclusion uses only the law of \(P\), and the scalar maximization gives (3) including \(p=0,1\) by limits.

For (2), \(LL^*=T\) and finiteness give full initial and final support for \(L\).
The bottom corner of its affiliated inverse is the inverse of \(PuP\) on \(P\), with integrable positive logarithm by the logarithmic ring property.
For (7), the partial isometry in the polar decomposition of \(PSuQ\) maps \(Q\) onto \(P\) because its final projection is dominated by \(P\) and has the same trace.
This identifies the two bottom spaces of the triangular addition map without requiring \(P\) and \(Q\) to commute.
Its output Gram operator is \(I-P+SuQu^*S^*\).
The triangular rule gives twice the compression logarithm when finite, and the claimed upper bound is automatic for value \(-\infty\).
The coefficient of \(\log t\) in the trial estimate is \(d(P)+n-d(Q)-n=0\).
Complement symmetry and conjugation by \(S\) give the constant \(a(P)+a(Q)\).

### Coordinates and the new letter

The polar isometry of \(B^{1/2}P\) transports the original corner trace and gives the asserted identity for \(a_P(B)\).
In (17) the normalized column map satisfies \(J^*J=I\) and \(J^*ZJ=B_V^{-1/2}D^*AD B_V^{-1/2}\).
At fixed inner trial the complementary block has inverse of norm \(O(L^{-1})\), and its scalar logarithmic growth cancels the penalty with the same trace mass.
The empty subspace gives \(m(Z)\ge0\).
For (18) the Schur complement of the positive addition on the support of \(Y^*Y\) is positive, leaving at least \(2\mathcal P(Y)\) there by regularization.

Reduced words give freeness on the group algebras.
The alternating centered moment is separately normal in each entry, so the identity extends one entry at a time to the two von Neumann algebras.
In (19), for \(Y=XD^{1/2}\) the output Gram operator of \(YuY^*\) has the positive singular squares in (6) for \(Z=Y^*Y\).
Its zero spectrum contributes nothing after adding \(I\).
The middle map \(R[D]uR[D]\) has full support on \(R[D]\) by (2).
Each outside map is injective with dense image between its supports, properties preserved by composition of these bounded maps.
Thus the product has rank \(d(R)\) for every bounded rectangular \(X\).
When \(X\) is of determinant class each outside map has logarithm \(\mathcal P(X)+\ell_R(D)/2\), giving exactly the last line of (19).
The orthogonal complement of \(D^{1/2}\operatorname{im}R\) is \(D^{-1/2}\operatorname{im}(I-R)\), giving (20) by the same Schur identity.

For (21) each positive singular value contributes \(\tfrac12\log(1+t^2x^2)\ge\max\{0,\log(tx)\}\) for \(t>0\).
The error relative to \(\log(tx)\) tends to zero and for \(t\ge1\) is bounded by \(\tfrac12\log 2+\log^-x\), integrable under the stated finiteness condition.
Otherwise the second entry is \(-\infty\).
In (22) factoring the determinant of \(G\) out of the penalty cancels the congruence term and leaves \(-\ell(K)\).
The eigenvalues of \(K^{1/2}DK^{1/2}\) increase individually in the ordered list, proving monotonicity without an operator monotonicity assertion for the inverse square.
Subtracting \(d(R)\log t\) before taking the limit proves the comparison of constants, including for every group projection by taking \(X=R\).
For integral \(X\), padding by zeros over the larger group preserves its positive singular law, so the assumed determinant bound supplies the required finiteness.
Applying it to the square integral product for an integral lower bound on \(D\) proves the stated test.

### Inputs and attribution

The mathematical texts before the assessment sections of C515 v1 and C675 v1 agree with the inputs of [R458](Yin_R_A0458_v1.md#finding) and [R626](Yin_R_A0626_v1.md#finding), respectively.
I checked the first against its recorded blob and reproduced the second blob hash in memory by restoring only the initial assessment selection and removing the later decision.
I reuse their independent coverage for C515 (4) and the support and shear calculations in C675.
In C675 the regular closure hypothesis together with the group determinant bound supplies logarithmic integrability.
Here boundedness and the separate determinant class checks supply it directly.
Polar transport reduces composition to ordinary multiplication on a common finite corner, and a shear is conjugate to its inverse by a sign, giving logarithm zero.
The original corner mass restores the unnormalized trace in each application.

I checked [BBL21, arXiv v2, pp. 5 and 8](../../literature/pdf/BBL21--arxiv-v2.pdf#page=8) for the bounded pair and the generated-algebra expectation in (3.7).
I accept this interior theorem without re-auditing its analytic foundations.
The later boundary hypothesis on an expected kernel is unnecessary here.
I checked [FK52, pp. 522–524 and 528–529](../../literature/pdf/FK52.pdf#page=3) for the traced derivative and bounded product argument, whose cyclic trace, polar decomposition and positive approximations apply in finite tracial corners.
I checked [HS07, author edition pp. 3–7](../../literature/pdf/HS07--author.pdf#page=3) for the inverse, fraction and ring arguments, using the corrections on pp. 6–7 recorded in the source unit.

[AJ23, arXiv v4, Theorem 1.1 (1.8)](../../literature/pdf/AJ23--arxiv-v4.pdf#page=3) optimizes over couplings at a real argument above the sum of the upper endpoints.
For the scalar comparison in (3), take the laws of \(-(I-P)\) and \(-P'\) and let the argument decrease to zero.
For \(0<p<1\) any limiting optimizing coupling must have zero mass at \((0,0)\), since a positive limiting mass there forces value \(-\infty\) and the coupling avoiding it has finite limiting value.
The marginals then force masses \(1-p,p\) at \((-1,0),(0,-1)\).
The negative relative entropy tends to \(p\log p+(1-p)\log(1-p)\), and the remaining log term has upper limit at most zero with equality in the limit for this fixed coupling.
This recovers the scalar value \(2a(P)/n\).
[BCG25, arXiv v1, (1.6)](../../literature/pdf/BCG25--arxiv-v1.pdf#page=1) gives the semicircular comparison below the lower support edge with a restricted scalar branch.
Both are comparisons only.
I checked their statements without auditing their proofs and found no missing substantive attribution in the argument.
I make no priority claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0691_v1.md#decision-initial) | Fixed proposal and declared mathematical inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0691_v1.md#statement) | All hypotheses and assertions of (1)–(7), including trace, real and singular cases. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0691_v1.md#argument) | Whole proof, including (8)–(16), uniform limits, uniqueness, copies, projection and mixed compression. |
| [Finding](#finding) | [Coordinates](../../claims/Yin_C_A0691_v1.md#restriction-to-input-coordinates) | Transport of the corner and inequalities (17)–(18), including singular Gram matrices. |
| [Finding](#finding) | [New letter](../../claims/Yin_C_A0691_v1.md#one-new-group-letter) | All of (19)–(22), rank, determinant class, asymptotics, monotonicity and the conditional integral test. |
| [Finding](#finding) | [C515 v1](../../claims/Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) | Subordination and (4) at positive regularization only. |
| [Finding](#finding) | [BBL21](../literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) | Interior identity (3.7) with the expectation onto the generated algebra. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Traced derivative, bounded products and Schur complements with trace scaling. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Affiliated inverse and logarithmic ring on finite corners. |
| [Finding](#finding) | [C675 v1](../../claims/Yin_C_A0675_v1.md#maps-between-subspaces) | Composition and triangular arguments on supports with integrability supplied here. |
| [Finding](#finding) | [AJ23](../literature/AJ23/readme.md#yin) | Scalar additive comparison in Theorem 1.1 (1.8), arXiv v4. |
| [Finding](#finding) | [BCG25](../literature/BCG25/Yin_U001.md#checked-statement-and-conventions) | Scalar semicircular comparison in (1.6), arXiv v1. |
