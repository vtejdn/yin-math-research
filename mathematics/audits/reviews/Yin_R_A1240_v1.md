---
author: Yin
---

# Finite indices at the ends of an edge

## Finding

At 2026-12-22T17:30 UTC I independently reviewed the full statement and argument of [C1289 v1 as registered at 2026-12-22T17:27 UTC](../../claims/Yin_C_A1289_v1.md#decision-initial) for Yin.
I was the separate initial review agent and took no part in developing the proof.
I read the claim, then the mathematical inputs at their uses and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope.
I received no development discussion, author defense or earlier review conclusion on this claim.
I find the proof complete for the stated graph class, including the cost with different indices on the two incidences of a loop.

### Restriction to a subgroup

An \(A\)-orbit is a union of at most \(q\) translates of the corresponding \(A'\)-orbit.
Thus the two conditions of [C1286 (2)](../../claims/Yin_C_A1286_v1.md#metrics-over-a-subgroup) apply to \(A'\) as stated.
If \(A'\) fixes every finite orbit pointwise, each such orbit has size at most \(q\).
Conversely an action on at most \(N\) points kills all \(N!\)-th powers, and \(A/A^{N!}\) is finite for finitely generated abelian \(A\).
Torsion-freeness of the vertex then supplies the second condition.

The cosets give independent vectors over \(K'\) after a common denominator is cleared.
Their span contains \(\mathbb QA\) and is closed under inversion of nonzero elements by finite dimension.
The same basis in the regular representations gives a normal star embedding with the summed trace multiplied by \(q\), since each diagonal coefficient of a group element has trace zero off the identity.
It preserves supports, inverses on supports and integral entries.
Thus the kernels and images in [C676 (1)](../../claims/Yin_C_A0676_v1.md#statement) pass through \(\rho\), and the omitted-zero logarithm multiplies by \(q\) by spectral calculus.
Complementation, direct sums and permutations also pass through, so \(q^{-1}h(\rho\,\cdot)\) is a height.
Uniqueness in [C1286 (1)](../../claims/Yin_C_A1286_v1.md#value-of-every-height-on-an-abelian-subgroup) proves (2).

The minimum for \(\rho C\) on \(A'\) is attained and has a unique minimizer at every differentiability point by C1286 applied to \(A'\) itself.
The simultaneous monomial unitaries preserve the height by [C676](../../claims/Yin_C_A0676_v1.md#invariance-and-restrictions) and commute with \(\rho C\).
Each block of the unique projection therefore commutes with the multiplications by \(A\), hence with their field of fractions.
Evaluation at \(1\) identifies the block with multiplication by an element of \(K\).
Faithfulness and preservation of adjoints give a projection over \(K\) before amplification.
All three objective terms scale by \(q\), so the minimum functions agree up to \(q\) on a dense set and then everywhere by continuity.
Consequently any chosen decreasing family on \(A\) lifts even at breakpoints.
The block minimum in C1286 transfers these lifted choices to \(J\), using the one [C731 fixed height](../../claims/Yin_C_A0731_v1.md#statement) there if real scalar blocks occur.

### Cost for mixed trials

In row \(i\) of \(\rho(a)V\) the unique summand is \(a_i^{-1}a a_j a_j^{-1}\), which gives (3) by normality.
Since \(Q\ge I\), the map \(V\) is bounded below.
The intertwining of projections identifies the intersection in the enlarged problem with \(V(W\cap S_t)\), of the original dimension by polar decomposition.
The integral map \(V\) sends allowed trials to allowed trials and has doubled logarithm \(\ell_W(Q)\) on \(W\).

By the [metric composition calculation](../../claims/Yin_C_A0730_v1.md#changing-the-inner-product), the Gram operator of \(\widetilde C^{1/2}V|_W\) gives \(\ell_W(QC)=\ell_W(Q)+\ell_{VW}(\widetilde C)\).
Factoring \(Q^{1/2}C^{1/2}|_W\) through \(C^{1/2}W\) gives the other difference in (4) because \(Q\) commutes with \(C\).
No commutation with \(P_W\) is required.
For \(D=Q-I\) and \(P=P_{C^{1/2}W}\), interchanging the Gram operators replaces \(PDP\) by \(D^{1/2}PD^{1/2}\le D\) in the trace of \(\log(I+\cdot)\).
This bounds the remaining term by \(\sum_i n_i\log q_i\) even for a trial mixing blocks of different indices.
The height inequality therefore gives \(J_{\widetilde C}(VW)\le J_C(W)+L\), yielding (5) from the [integrated bound](../../claims/Yin_C_A1286_v1.md#common-minimizers-and-integration).

The equality for \(J_C(S_0)\) adds over the original blocks by height restriction and the integral of the minimizing dimensions there.
The [compression and kernel pivot](../../claims/Yin_C_A0730_v1.md#the-integral-inequalities) needs only a trial at \(S_0\).
The inverse of the compressed metric extended by zero is dominated by \(C^{-1}\), and the Schur complement after removing \(K_0=S_0\cap\ker T\) dominates the Gram operator off \(K_0\).
C676 (1) on \(S_0\) then gives the first inequality in (6).
Applying (5) to \(K_0\) subtracts \(L\) once, since \(d(S_t)-d(K_0\cap S_t)=r(TP_{S_t})\) for \(t\ge0\).

### The stack and the chain

The [incidence placement and freeness](../../claims/Yin_C_A1287_v1.md#algebras-on-the-inputs) use the original edge images throughout.
Passing to \(A'\) only inside the vertex estimate leaves the return centering, the base expectation and [C1287 (3)–(4)](../../claims/Yin_C_A1287_v1.md#the-cost-of-the-shared-inputs) unchanged.
The input conjugation transports the original metric and family to the full abelian edge, where the integral estimate has zero extra cost.
Private blocks and trivial incidences use \(q_i=1\).
For \(0<s<1\) the rank sum on \(0\le t<-\log s\) dominates \(n_1+d(S_t)-\nu\).
After cancellation of the private term and subtraction of \(\nu\log s\), the lower bound is \(\ell_{E_0}(g)-\ell_{E_0}(c)-L\ge -n_0\log 2-L\), since \(g=(c+sE_0)/2\).
The loss is independent of \(s\), so the limit off the kernel proves the doubled stack estimate.

For a traversal of coefficient rank \(r\), the [chain](../../claims/Yin_C_A1287_v1.md#two-inputs-per-traversal) contributes \(4hr\) to \(n_0\) and \(2hr(\log q_{e,0}+\log q_{e,1})\) to \(L\), including the adjoint.
This gives \(4hr l_e\) in total in the doubled inequality.
Zero ranks, the base term and length-zero paths cost nothing.
With no incidence inputs the vertex sign suffices.
The repeated auxiliary pivots and shears have uniformly bounded norms and inverse norms for fixed \(B\).
The shift leaves nullity \(\nu(Y)\) even for singular \(Y\), so the [shear error](../../claims/Yin_C_A0726_v1.md#changes-of-metric) stays bounded while the doubled chain logarithm is \(4h\mathcal P_G(B)\).
Division and passage to the limit prove (1).

Each individual matrix uses only finitely many paths.
[Scalar extension](../../claims/Yin_C_A0516_v1.md#scalar-and-matrix-logarithms) gives individual finiteness for algebraic coefficients.
For a fixed tuple of \(m\) loops each of cost at most \(M\), the integral pencil bound is at least \(-2mMk\) in size \(k\) including adjoints.
This meets [C726 (1)](../../claims/Yin_C_A0726_v1.md#statement) under the joint moment hypothesis of C1287.
The proof gives no estimate uniform over unrestricted indices and this review makes no Task completion assessment.

### Source scope

I found no missing source input at these uses.
I checked the cited project arguments and the recorded interfaces for [interior subordination](../literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis), [the abelian edge sign](../literature/ES05/Yin_U001.md#es05-u001), [bounded trace calculus](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) and [triangular determinants](../literature/HS07/Yin_U001.md#bounded-triangular-factorization).
The subordination step uses bounded free Gram operators over the full base at fixed positive regularization, and triangular multiplicativity applies off the kernel with the inherited trace.
I used the established project inputs at their stated scopes without a new audit of the original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1289_v1.md#statement) | All incidence hypotheses, finite orbits, weighted estimate, individual finiteness and tracial consequences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1289_v1.md#argument) | Whole argument including (2)–(6), the stack, both ends of each traversal and singular elimination. |
| [Finding](#finding) | [C1286](../../claims/Yin_C_A1286_v1.md#decision-reviewed-abelian-metrics) | Abelian height, minimizers, block and scalar choices, integration and pivot at use. |
| [Finding](#finding) | [C676](../../claims/Yin_C_A0676_v1.md#statement) | Height axioms, restriction, invariance and integral maps. |
| [Finding](#finding) | [C730](../../claims/Yin_C_A0730_v1.md#changing-the-inner-product) | Composition and compression with inherited corner traces. |
| [Finding](#finding) | [C1287](../../claims/Yin_C_A1287_v1.md#decision-reviewed-path-bound) | Freeness, regularization, shared ranks, chain and consequences with the new costs. |
