---
author: Yin
---

# Independent review of the regular rank comparison in C930

## Finding

At 2026-12-20T11:06 UTC I completed an initial independent review of the entire [statement](../../claims/Yin_C_A0930_v1.md#statement) and [argument](../../claims/Yin_C_A0930_v1.md#argument) in the version registered at [2026-12-20T11:02 UTC](../../claims/Yin_C_A0930_v1.md#decision-initial).
I was the separate reviewing agent for Yin and took no part in developing the proof.
I read the claim first, then checked the dependencies at their uses and the relevant Task scopes.
I received no proposer discussion, defense or earlier review of this claim.

Both inequalities in (1), the affiliated estimate (2) and its stated consequences hold.
The equality criterion concerns a fixed pair \(A,B\) and its given finite list, with the auxiliary data allowed to change at each tolerance.
The comparison alone gives no quantization of either rank.
I consulted [A0009](../../tasks/Yin_T_A0009_v1.md#contract), [A0004](../../tasks/Yin_T_A0004_v2.md#contract) and [A0005](../../tasks/Yin_T_A0005_v1.md#contract) only to check scope and the unnormalized matrix trace convention.
This finding addresses no Task completion decision.

### Compressions and the two directions

In (3) the meet is dominated by \(LHL\) since compressing \(L\wedge H\le H\) by \(L\) fixes the meet.
The common restriction to \(K\) lands in that meet, and \(I-K\) has trace equal to the rank of the difference by polar decomposition.
The row of the two range projections has the join as its range support and initial support below their direct sum, which justifies the subadditivity used here.

For the slice trace on \(N\bar\otimes D\), \(E Z F\) and its adjoint have equal squared tracial \(L^2\)-norms in the finite corner \(E\vee F\).
In passing to the limit one can take the trace of the outer compression of any positive slice \(C\) as \(\eta(ECE)=\eta(C^{1/2}EC^{1/2})\).
This explains monotonicity of the traces even for noncommuting projections.
Independent increasing nets of finite projections suffice.
For the group slice, \(Z_{e,h}=Z_{h^{-1},e}\) by right translation, so the two positive sums give the same trace after reindexing, also for uncountable \(G\) by normality over finite subsums.
The slices are faithful and normal, and the finite corners exhaust the product.

In the amplification of [C674](../../claims/Yin_C_A0674_v1.md#testing-a-compression), the shift from \(h\) to \(sh\) picks up \(u_{sh}u_h^*=u_s\).
The unitary fixes the identity coordinate, giving (4) for either support after summing the matrix diagonal.
The argument applies independently to \(v\).

The two products \(X_1,Y_1\) have ranks bounded by \(pa,qa\) from their output and input corners, respectively.
The initial support of \(T_p\) gives \(\ker X_1=\ker(PA_u)\), and \(PH_A P\) for the output support \(H_A\) is a positive contraction supported on the closure of the range of \(PA_u\).
Hence (4) gives the lower bound \(a\operatorname{rk} A\).
With \(L=P'\), the range of \(Y_1\) lies in the output support of \(B_v\), giving the upper term \(a\operatorname{rk} B\) in (3).
For the opposite direction the first product is \(T_q^*B_v^*\), with kernel equal to that of \(P'B_v^*\), and the containing projection is \(L=P\).
The second range lies in the input support of \(A_u\) because the second product is \(A_u^*T_p^*\).
The difference has unchanged rank under adjoint and sign reversal.
These arguments require only the prescribed supports, even when the ranges are nonclosed and \(p=q\) with distinct maps.
Tensoring each error with its unitary shift preserves its rank, giving the last bound in (1).

### The action and the affiliated limit

The entry covariance gives \(Z_y(h,e)=Z_{hy}(e,h^{-1})\).
After integration this exchanges the squared column and row norms, and positivity and countability propagate a zero identity diagonal to all entries almost everywhere.
The diagonal slice is normal and integration is normal by exhaustion with sets of finite measure.
For the corresponding projections \(E_n\uparrow I\), the trace of \(C^{1/2}E_nC^{1/2}\) is at most \(\|C\|\eta(E_n)\), as needed for semifiniteness.
The covariance on the generated algebra suffices throughout, with no freeness assumption or need to identify a larger algebra of fields.

Putting \(x=hy\), left translation takes \(h\) to \(sh\), so moving the shift to the left evaluates the output multiplier at \(sx\) and the input multiplier at \(x\).
Thus the surviving ranks on \(s^{-1}F\setminus F\) and \(F\setminus s^{-1}F\) are those of \(A_s\) and \(B_s\), respectively, by invertibility.
The diagonal at \(e\) integrates each pointwise range projection with the stated trace.
Dividing by \(\mu(F)\) yields equality when the simultaneous relative errors tend to zero, since there are finitely many terms with ranks at most \(\min(p,q)\).

I checked the finite-trace hypotheses of [FK86, §§1.2 and 1.4–1.5](../literature/FK86/Yin_U001.md#measure-topology-interface) on the coefficient and regular product algebras and their finite matrix amplifications.
The resolvent identity with uniformly bounded inverses and polynomial approximation of the square root on \([0,1]\) give measure continuity of the bounded transform.
On norm balls, convergence in measure also gives convergence in the tracial square norm by splitting at a fixed small spectral threshold.
This gives strong convergence for both an operator and its adjoint on the tracial space.
Separability makes the bounded fields approximable by simple fields, and strong limits in the bounded spectral calculus give measurable cuts, polar parts and support traces.
This justifies both the multiplication operators and the measurability of the rank integrands.

The errors of the coefficient cuts are supported on the right above \(j\), and clipping an invertible field adds only the lower tail below \(1/j\), whose trace vanishes in the limit because the kernel is zero.
In the affiliated ring, the left support of a product is bounded by that of the first factor and the right support by that of the second.
Expanding a product difference as in [C766](../../claims/Yin_C_A0766_v1.md#families-of-affiliated-matrices) therefore bounds its rank by the sum of the two error ranks.
Subadditivity and invariance under tensoring by a shift give convergence in rank for the finite group sums, hence convergence of the numerical ranks.
The bound \(\min(p,q)\) on each set of finite measure justifies dominated convergence without a growth condition.
Finally the subgroup generated by \(S\) is countable and restriction to the identity coset preserves the group trace.
Tensoring with the coefficient algebra preserves the product trace, so [C836](../../claims/Yin_C_A0836_v1.md#inclusions) applies to spectral supports and affiliated operations.

### Source coverage

I found no unresolved source dependency at these uses.
I accepted the primary statements at the recorded scope of FK86, printed pp. 271–272, without rechecking the foundational proofs.
For the attribution in C674 I checked the retained text of [Bekka, de la Harpe and Valette, Proposition E.2.5 and Corollary E.2.6(ii), p. 413](../../literature/pdf/BHV08--draft-2007.pdf#page=419).
The conjugation in C930 is the inverse direction of the displayed intertwiner for the trivial subgroup.
[Blackadar, III.2.2.32, p. 275](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=283) concerns normal semifinite product weights.
The trace calculation here supplies traciality.
The covariance and trace agree in the probability case with [Anantharaman and Popa, §1.4.2](../../literature/pdf/AP18.pdf#page=19) and [§5.2, p. 68](../../literature/pdf/AP18.pdf#page=74).
The sigma-finite case is verified directly above.
I checked the last three references in extracted text without auditing the whole sources.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0930_v1.md#statement) | Both bounds in (1), the measurable affiliated estimate (2), equality at vanishing relative error and subgroup reduction. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0930_v1.md#argument) | Whole proof, including (3) and (4), both directions of the comparison, action trace, field measurability and limits. |
| [Finding](#finding) | [C674](../../claims/Yin_C_A0674_v1.md#testing-a-compression) | Regular amplification and trace of a finite compression. |
| [Finding](#finding) | [C766](../../claims/Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Rank control of affiliated product errors. |
| [Finding](#finding) | [C836](../../claims/Yin_C_A0836_v1.md#inclusions) | Normal trace-preserving inclusion, support and affiliated operations. |
| [Finding](#finding) | [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) | Finite-trace affiliated algebra and continuity in measure. |
