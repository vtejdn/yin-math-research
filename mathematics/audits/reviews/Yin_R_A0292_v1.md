---
author: Yin
---

# Independent inspection of generator commutation and common-kernel residuals

Review time: 2026-12-02T04:58 UTC.
Human record author: Yin.
The reviewer was outside the substantive development of L84 v3 and read no D32, current development discussion or proposing-author explanation.
The fixed comparison was read in full before forming the findings.
The earlier fixed C193 v9 and v10 proofs and prior independent inspections were available as necessary input context, not as development of this new comparison.
The new equivalences, unbounded interface and residual calculations were checked independently.

## Inputs and scope

The target is the complete fixed [L84 v3](../../ledger/Yin_L_A0084_v3.md), including equations (1)--(14), all hypotheses and the research-scope conclusions.
The inspection covers the complete new mathematical comparison and its actual interfaces to C193 v2, v3, v9 and v10, and to the relevant fixed L84 v1 and v2 calculations.
The A0003 contract was read only to check the distinction between this bounded comparison and complete deletion.
This is not a new whole-proof audit of all earlier materials or a Task-completion review.

## Equivalent conditions and the unchanged residual obligation

The complete comparison is mathematically supported at its stated scope.
No unresolved gap was found in the new derivations or their use of the retained inputs.
The four conditions in (2) are equivalent without a character, the FC hypothesis or an assumption that \(q\ne0\).
With the actual hypotheses (5), they are also equivalent to \(q=0\).
This does not make them equivalent to rationality of the detected element for every witness or basis, and does not provide a weaker recovery condition.

### The fixed module and actual inverses

The common kernel is the actual right \(U_K\)-module of the column formed from the simultaneous first-side fractions.
It is represented by its orthogonal projection \(q\in\mathcal N(K)\).
No independent choice of three fractions, replacement of the original labels or change of the original complex-rank witnesses occurs.

The finite-trace module lemma from C193 v10 applies to actual affiliated units, including unbounded ones.
For such an \(A\), the right support of \(Aq\) is \(q\), while its left support \(p\) satisfies \(p\le q\) under \(AqU\subseteq qU\).
Polar decomposition gives equal traces of the two supports, so faithfulness gives \(p=q\).
Thus the principal right ideal is \(qU\), and the actual inverse also preserves it.
This justifies inverse closure of the stabilizing subring only for actual ambient units.

For a unitary \(x\), the left support is \(xqx^*\).
Consequently \(xqU\subseteq qU\) implies \(xqx^*=q\), hence \(xq=qx\).
The converse is immediate.
This step is valid also for \(q=0\), and it does not extend commutation to an arbitrary module-preserving affiliated unit.

### Every direction of (2)

Under (a), the common-kernel equalities and \(F_3\)-invariance show that all three fractions preserve \(Q\).
The \(B\)-coefficients preserve \(Q\) as well.
The retained ordered label formulas recover \(g\) from \(F_1\) and \(k\) from \(F_3\).
Their denominators are actual units by the nontrivial binomial-fraction input of C193 v3.
For example \(a_1F_1-b_1\) factors as
\[
 a_1(a_0+ga_1)^{-1}
                  (b_0-a_0a_1^{-1}b_1)
\]
when \(a_1\ne0\), with nonzero final \(B\)-factor; when \(a_1=0\), it is \(-b_1\ne0\).
The proof uses the corresponding actual inverses, not a division property of \(D_L\) or \(D_K\).

The stabilizer subring and inverse lemma therefore make \(g,k\), and also \(h\in B\), preserve \(Q\).
Their unitarity gives commutation with \(q\).
They generate \(K\), so this proves (c), and (c) gives (b).

For (b) to (a), the bounded commutant of \(q\) contains \(h,g\) and their adjoints.
Its weak closure therefore contains \(\mathcal N(L)\).
The displayed bounded transform supplies the unbounded step correctly.
For \(X\in U_L\), let
\[
 b=(1+X^*X)^{-1/2},\qquad a=Xb.
\]
Both \(a,b\) lie in \(\mathcal N(L)\), \(b\) is injective, and \(X=ab^{-1}\) in the affiliated ring.
Commutation of \(q\) with \(b\) implies commutation with its actual inverse by multiplication on the appropriate sides.
Commutation with \(a\) then gives \(qX=Xq\).
All equalities concern the associative affiliated ring; they do not assume common pointwise domains for arbitrary unbounded compositions.

In particular \(q\) commutes with \(B\) and \(F_1\).
Thus these operators preserve \(Q\), and \(F_3v=F_1v\) on \(Q\) gives \(F_3\)-invariance.
This proves (a).
The direct implication (c) to (b) completes the first three equivalences.

Finally \(Pq=0\) gives
\[
 [P,x]q=Pxq.
\]
Vanishing is precisely the inclusion \(xqU\subseteq\ker_U P=qU\).
For \(x=h,g\), the unitary case of the module lemma makes this equivalent to commutation with \(q\).
Hence (b) and (d) are equivalent.
No character or nonzero-kernel premise was introduced in any of these directions.

### Exactly where the character is used

Under (5), centrality makes the Fourier coefficients of \(q\) constant on conjugacy classes.
Square summability makes them vanish on infinite conjugacy classes.
The FC-triviality of this actual character therefore fixes \(q\) under \(\alpha_\chi\).

The denominator \(V=d_1F_1-n_1\) in (7) is an actual unit.
When \(d_1\ne0\), right \(B\)-independence of the original numerator and denominator of \(F_1=s^{-1}t\) makes
\(t-sd_1^{-1}n_1\) a nonzero binomial and hence a unit.
When \(d_1=0\), independence of the third coefficient columns gives \(n_1\ne0\).
Subgroup reflection of invertibility puts \(V^{-1}\) in \(D_L\).

The actual third-fraction relation and \(F_3q=F_1q\) give
\(kVq=(n_0-d_0F_1)q\).
Right multiplication by \(V^{-1}\), using the already established centrality, gives \(kq=Tq\) with precisely the order in (7).
The character fixes \(T\in D_L\), fixes \(q\), and negates \(k\).
Therefore \(kq=Tq=-kq\), so \(q=0\).

This derivation did not use nonmembership of the original detected element.
It proves that (2) implies (6) under (5); the reverse direction follows because the zero module satisfies every condition.
Only afterwards is the original-witness implication \(u\notin D_G\Rightarrow q\ne0\) used to obtain recovery.
No converse from \(u\in D_G\) to \(q=0\), or to (2) for arbitrary witnesses or bases, has been proved or claimed.

### The conditional residual equivalences and full commutator

Equation (9) is stated under \(qh=hq\), which is essential to its comparison with \(qg=gq\).
This gives left \(B\)-invariance.
Invariance under \(F_1\) and under \(F_3\) are equivalent because their actions agree on \(Q\).
Invariance under \(F_1\) is equivalent to \((1-q)F_1q=0\).
It is also equivalent to \(PF_1q=0\), since \(\ker_U P=qU\), and hence to \([P,F_1]q=0\).
The label-recovery and unitary argument then gives equivalence with \(qg=gq\).
It is not the false general implication from invariance under an affiliated unit to commutation with its projection.

The full commutator identity has the correct sign and inverse orders.
Since \(sF_1=t\),
\[
 s[F_1,q]=[t,q]-[s,q]F_1.
\]
Under \(qh=hq\), all the displayed \(B\)-coefficients commute with \(q\), so
\[
 [t,q]=[g,q]b_1,\qquad
 [s,q]=[g,q]a_1.
\]
It follows that
\[
 s[F_1,q]=-[g,q](a_1F_1-b_1)=-[g,q]D.
\]
Left multiplication by \(s^{-1}\) gives the first identity in (10); right multiplication by \(D^{-1}\) gives the second.
Both inverses are actual units at the specified fraction.
The calculation transfers a vanishing that has been established elsewhere; it does not establish either vanishing.

### Original tensor, endpoint row and the remaining implication

The balanced tensor in (11) retains the original primitive pairs and label list.
It is the original tensor in the ambient \(U_G\otimes_B U_G\); the subgroup ring \(U_K\) is the ring in which \(P,q\) and their kernel module are formed.
The endpoint relations are interpreted after the subgroup embedding into \(U_G\).
No containment of the primitive legs, endpoint row or detected element in \(U_K\) is inferred.

The simultaneous basis input supplies \(wP=0\), and its actual identity and detected-element coordinates supply \(wc=1\), \(we=u\) with \(c,e\in D_G^2\).
Under provisional nonmembership, the accepted common-kernel argument then gives \(q\ne0\).
These are the exact original interfaces, without cancelling nonunit primitive legs or replacing the tensor by an arbitrary coefficient model.

For either \(x=h,g\),
\[
 w[P,x]q=(wP)xq-w(xI_2)(Pq)=0.
\]
Each term vanishes for the reason stated.
The result places the residual in the kernel of the existing row.
The equality \(wc=1\) gives a right inverse and makes the row split surjective; it does not make the row injective or provide a left inverse.
Thus cancellation of \(w\) would be invalid.
Likewise \(Pq=0\) supplies right multiplication \(Pqa=0\), not the required left action \(Pxq=0\).

The fixed L84 block and coordinate calculations retain both sides of the actual tensor.
They do not supply a proof of the residual vanishings in this comparison.
The first-side compressed label equations under \(qh=hq\) retain the products of the external-label residual blocks.
Treating them as unchanged solutions requires control of those residual products; the inspection does not equate such control with the vanishing of every individual block.
The separate adjoint-side formulas keep their own kernel projection and hypotheses.
The non-\(B\) transport units and the distinction between unstarred and adjoint-side common kernels are not removed.

Accordingly (13) is the missing implication for this specific proposed route.
Neither (14), the right-module property nor the retained finite coefficient identities proves it here.
This is not a theorem that no additional consequence of the full tensor could prove it, or that a nonmember witness exists.

### Result and research boundary

The generator formulation has exactly the strength of the prior sufficient module-invariance condition at these actual inputs.
Under the additional actual character hypotheses, that strength is exactly the vanishing of this common kernel.
Thus this calculation adds a precise comparison, not a weaker sufficient hypothesis or a new original-group recovery case.

The recommendation to defer repetitions of this route is supported as a bounded methodological conclusion.
A genuinely new argument controlling the residuals or additional original tensor information remains possible.
No impossibility theorem, counterexample, arbitrary-rank extension, basis-existence assertion or complete A0003 result is certified.

All new formulas, equivalences, input applications and stated limitations in the fixed comparison were inspected.
The accepted dependencies are reused at their exact retained scopes.
No numerical computation, formal proof verification or new full-chain Task audit is claimed.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Equivalent conditions and the unchanged residual obligation](#equivalent-conditions-and-the-unchanged-residual-obligation) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Equivalent conditions and the unchanged residual obligation](#equivalent-conditions-and-the-unchanged-residual-obligation) | [L84 v3 complete comparison](../../ledger/Yin_L_A0084_v3.md) | Entire fixed new mathematical comparison, equations (1)--(14), all interfaces, equivalent-condition hypotheses, residual interpretation and research limits. |
| [Equivalent conditions and the unchanged residual obligation](#equivalent-conditions-and-the-unchanged-residual-obligation) | [Actual input and equivalent conditions](../../ledger/Yin_L_A0084_v3.md#actual-input-and-the-equivalent-conditions) | Actual simultaneous fractions and kernel; all four conditions, including q=0 and the absence of character/FC assumptions for (2). |
| [Equivalent conditions and the unchanged residual obligation](#equivalent-conditions-and-the-unchanged-residual-obligation) | [Actual affiliated inverse proof](../../ledger/Yin_L_A0084_v3.md#proof-with-the-actual-affiliated-inverses) | Every direction of (2), finite-trace unit inverse closure, unitary commutation, bounded-transform passage to U_L and the column commutator. |
| [Equivalent conditions and the unchanged residual obligation](#equivalent-conditions-and-the-unchanged-residual-obligation) | [Character and zero kernel](../../ledger/Yin_L_A0084_v3.md#the-character-makes-these-conditions-equivalent-to-a-zero-kernel) | Exact use of (5), unit V and ordered T, central Fourier argument, equivalence with q=0 without nonmembership, and one-way original-element recovery. |
| [Equivalent conditions and the unchanged residual obligation](#equivalent-conditions-and-the-unchanged-residual-obligation) | [Residuals after cyclic invariance](../../ledger/Yin_L_A0084_v3.md#exact-residuals-after-cyclic-field-invariance) | Hypothesis qh=hq in (9), all residual equivalences, both full commutator identities and their inverse orders. |
| [Equivalent conditions and the unchanged residual obligation](#equivalent-conditions-and-the-unchanged-residual-obligation) | [Original tensor assembly](../../ledger/Yin_L_A0084_v3.md#assembly-from-the-original-tensor-and-the-first-missing-step) | Original tensor and endpoint interface, subgroup versus ambient rings, missing implication (13), row identity (14), invalid cancellation and retained cross-side limitations. |
| [Equivalent conditions and the unchanged residual obligation](#equivalent-conditions-and-the-unchanged-residual-obligation) | [Further-work boundary](../../ledger/Yin_L_A0084_v3.md#consequence-for-further-work) | Equal strength of the reformulation, no new recovery class, bounded deferral rationale and no impossibility assertion. |
| [Equivalent conditions and the unchanged residual obligation](#equivalent-conditions-and-the-unchanged-residual-obligation) | [Accepted C193 v10](../../claims/Yin_C_A0193_v10.md#decision-reviewed-one-sided-invariant-kernel) | Accepted conditional one-sided recovery at its original rank, basis, binomial, invariance and FC-character scope. |
| [Equivalent conditions and the unchanged residual obligation](#equivalent-conditions-and-the-unchanged-residual-obligation) | [C193 v10 module lemma](../../claims/Yin_C_A0193_v10.md#a-finite-trace-module-lemma-preserves-the-required-inverses) | Actual unit inverse preservation and its explicit limit concerning general commutation. |
| [Equivalent conditions and the unchanged residual obligation](#equivalent-conditions-and-the-unchanged-residual-obligation) | [C193 v10 generator step](../../claims/Yin_C_A0193_v10.md#recovering-the-marked-generators-as-module-preserving-operators) | Ordered label reconstruction and centrality only through actual unitaries. |
| [Equivalent conditions and the unchanged residual obligation](#equivalent-conditions-and-the-unchanged-residual-obligation) | [C193 v10 Fourier step](../../claims/Yin_C_A0193_v10.md#the-finite-conjugacy-hypothesis-fixes-this-actual-central-projection) | Actual character action and central Fourier support; no rationality assumption on q. |
| [Equivalent conditions and the unchanged residual obligation](#equivalent-conditions-and-the-unchanged-residual-obligation) | [C193 v10 contradiction](../../claims/Yin_C_A0193_v10.md#the-common-third-fraction-yields-the-contradiction) | V unit in D_L, T, right multiplication and twist argument, separating the q=0 calculation from the nonmembership contradiction. |
| [Equivalent conditions and the unchanged residual obligation](#equivalent-conditions-and-the-unchanged-residual-obligation) | [Accepted C193 v9](../../claims/Yin_C_A0193_v9.md#decision-reviewed-common-kernels) | Exact original-witness common-kernel dependency, without importing unrelated index-two or infinite-character conclusions. |
| [Equivalent conditions and the unchanged residual obligation](#equivalent-conditions-and-the-unchanged-residual-obligation) | [C193 v9 endpoint input](../../claims/Yin_C_A0193_v9.md#original-simultaneous-data-and-scope) | Actual simultaneous basis and wP=0, wc=1, we=u interface. |
| [Equivalent conditions and the unchanged residual obligation](#equivalent-conditions-and-the-unchanged-residual-obligation) | [C193 v9 common kernel](../../claims/Yin_C_A0193_v9.md#a-nonmember-forces-a-common-kernel-not-just-two-separate-kernels) | Necessary nonzero right kernel under original nonmembership and its subgroup interpretation. |
| [Equivalent conditions and the unchanged residual obligation](#equivalent-conditions-and-the-unchanged-residual-obligation) | [C193 v3 label inverse](../../claims/Yin_C_A0193_v3.md#proof-of-the-rational-inverse) | Actual scalar unit denominators, label multiplication order and subgroup inverse reflection. |
| [Equivalent conditions and the unchanged residual obligation](#equivalent-conditions-and-the-unchanged-residual-obligation) | [C193 v2 original tensor](../../claims/Yin_C_A0193_v2.md#original-input-and-the-balanced-tensor) | Original complex-rank summands, two-sided binomial assumptions and the ambient balanced tensor, not a freely selected model. |
| [Equivalent conditions and the unchanged residual obligation](#equivalent-conditions-and-the-unchanged-residual-obligation) | [C193 v2 simultaneous basis](../../claims/Yin_C_A0193_v2.md#the-remaining-differences-of-two-subgroup-fractions) | Actual projected basis, non-B fractions, denominators, subgroup membership and endpoint relation. |
| [Equivalent conditions and the unchanged residual obligation](#equivalent-conditions-and-the-unchanged-residual-obligation) | [L84 v1 coordinates](../../ledger/Yin_L_A0084_v1.md#the-actual-coordinates-of-the-identity-and-the-detected-element) | Actual two-sided coordinates and coefficient identity retained as fixed tensor information. |
| [Equivalent conditions and the unchanged residual obligation](#equivalent-conditions-and-the-unchanged-residual-obligation) | [L84 v1 label equations](../../ledger/Yin_L_A0084_v1.md#individual-operator-pairings-and-the-retained-label-equations) | Original ordered fractions, adjoint-side identification and actual K_E,K_F operator matrices. |
| [Equivalent conditions and the unchanged residual obligation](#equivalent-conditions-and-the-unchanged-residual-obligation) | [L84 v2 compressed residuals](../../ledger/Yin_L_A0084_v2.md#compressing-the-real-label-equations-leaves-group-commutators) | Exact first-side residual products after cyclic invariance and separately scoped adjoint-side formulas; no assumed block or product vanishing. |
| [Equivalent conditions and the unchanged residual obligation](#equivalent-conditions-and-the-unchanged-residual-obligation) | [L84 v2 inverse transport](../../ledger/Yin_L_A0084_v2.md#the-exact-inverse-transport-still-required) | Non-B transport factors and distinction between transported unstarred kernels and the given adjoint-side kernel. |
| [Equivalent conditions and the unchanged residual obligation](#equivalent-conditions-and-the-unchanged-residual-obligation) | [A0003 contract comparison](../../tasks/Yin_T_A0003_v3.md#contract) | Comparison only with the universal torsion-free deletion/simplification question; no Task-completion or whole-support-chain finding. |
