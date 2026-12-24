---
author: Yin
---
# Invariance of the two power growth spaces and convergence of the positive roots

## Finding

At 2026-12-23T23:57 UTC I independently checked the full statement and argument of [C1506 v1 as submitted](../../claims/Yin_C_A1506_v1.md#decision-initial).
The argument establishes (1)–(4) with the stated hypotheses, including the finite case of Question A.10.
I found no gap or source correction needed.
I was an isolated reviewing agent uninvolved in development and received the fixed proposal, its required mathematical inputs and the review instructions.
I consulted no proposer discussion, defense or earlier review of this submission.
This finding covers the cited results at their uses here and makes no Task completion assessment.

### Iterated domains

I checked [DSZ17, arXiv v1](https://arxiv.org/abs/1509.03358v1), p. 3 and pp. 44–45.
Affiliation includes closedness and dense definition.
The induction in Lemma A.1 uses \(x\in D(T^{n-1})\) and \(T^{n-1}x\in D(T)\) for \(x\in D(T^n)\).
Proposition A.9 invokes this lemma on the sequences in Definition A.8.
Thus (1) correctly tests ordinary iteration, with the reciprocal bound on the inputs for \(F\).
Definition A.4 and the invariance condition after Proposition A.5 agree with the two distinct requirements in the statement.
Question A.6 about general hyperinvariant subspaces remains outside this conclusion.

Each kernel cut is used on the domain of the corresponding \(T_j\), where the closed product agrees with actual composition.
The finite sum of trace losses tends to zero for fixed \(n\), and the output cuts ensure every next operation is defined.
The closed span of the restricted graphs lies in the closure of the linear graph of ordinary iteration.
Its projection has summed trace at least \(\sup_k\tau(a_k)=1\) and is dominated by the full graph projection of trace one.
This proves graph density even without monotonicity of the cuts.
The simultaneous approximation errors have \(n\)-th roots tending to zero.

The polar decomposition gives the high input and low output estimates in (5).
For the converse, the positive threshold on the output side removes the kernel of \(T_n^*\) and bounds the inverse there by \(s_k^{-n}\).
Taking successive tails preserves the required root bounds as \(s_k\to r\).
Uniform contractivity gives closed linear spaces, and applying a bounded permuting operator to the original witnesses gives hyperinvariance, including for operators outside \(M\).
Both a commutant unitary and its adjoint permute with \(T\), giving the asserted projection membership.

### Intertwiners and invariance

In the first estimate \(H_n^S(a)\) lies in the initial support of \(S_n\), whereas in the second \(1-L_n^T(s)\) lies in the final support of \(T_n\).
These support identities justify the inverse insertions even with kernels.
The outside factors have norm bounds \(a^{-n},s^n\) and \(a^n,s^{-n}\), respectively.
For fixed \(K\) each product with the bounded part of \(D\) therefore tends to zero in norm.
The discarded rank is uniformly small as \(K\to\infty\), using one ambient trace for the rectangular products.
The initial errors tend to zero in measure since multiplication by fixed \(D\) is continuous and the varying left projections are contractions.
Right multiplication by the fixed inverse between the supports of \(Dp\) leaves products of projections, for which the bounded strong convergence criterion applies.
This proves (2), including \(Dp=0\).

Taking \(D=T=S\) makes the actual off-diagonal composition zero on its domain, and the meets with \(b_k\) exhaust \(p\) by trace comparison.
The central state supports give tracial summands by faithfulness and normality of the center-valued trace.
Finite central truncations approximate both coordinates of any graph vector.
For (5) they also control the tails uniformly in \(n\), so no countability of the central family is needed.
Bounded permutation on the whole Hilbert space follows directly from (1) even if the bounded operator mixes summands.

### Brown projections and limits

The corner law from C1505 has total mass \(\tau(p)\) with the inherited trace.
Since \(T_np=(pTp)^n\), the bound on \(T_nu_n\) gives the claimed high projection estimate without assuming that \(p\) reduces \(T\).
In particular
\[
 \|(1-d_n)p\|_2\le (b/s)^n\sqrt{\tau(p)}+\sqrt{\tau(p-u_n)}.
\]
The closed upper tail bounds \(\limsup_n\tau(p-u_n)\), and the corner has no mass at or above \(s\).
Letting \(b\uparrow s\) and using \(\tau(d_n)\to\tau(p)\) gives (6), also for \(p=0\).
The moving threshold equality has trace tending to zero by the weak law for the roots at the singleton \(\{s\}\).

The lattice identities give right continuity at zero as well as positive radii.
The first step interval can include zero, so its possible atom needs no separate convergence theorem.
The two discarded tails have small combined rank for convergence in measure, and each resolvent restricted to its own spectral tail above \(K\) has norm at most \(1/K\).
The test for \(E\) intersects closed disks from above.
For \(F\), \((T^*)_n=T_n^*\), and conjugation preserves the continuity radii.
The orthogonal complement of the increasing open-disk limit for the adjoint gives the closed exterior for \(T\) by the adjoint splitting in C1505.
At \(T=\lambda I\) with \(|\lambda|=r\), both spaces are the whole Hilbert space, as these endpoint choices require.
Shifts preserve the logarithmic class and the permuting operators.
The countable joins and meets for sets and their complements therefore give bounded hyperinvariance on all Borel sets, and the affiliated corner identity gives domain invariance as before.

I checked the cited AP18 statements in the Anantharaman–Popa draft, pp. 102–105 and 142, and used them as established inputs without auditing their original proofs.
I checked the truncation argument in C1504 and the radial, corner, lattice, affine and adjoint interfaces of the accepted C1505, without repeating its determinant proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1506_v1.md#statement) | Both tests for every positive radius, domain and bounded invariance, rectangular covariance, Brown identification and both root limits. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1506_v1.md#argument) | Whole argument from the graph core through the Borel extension, including general finite algebras and the extra logarithmic hypotheses. |
| [Finding](#finding) | [AP18 on affiliation](../literature/AP18/readme.md#central-spectral-variables) | Proposition 7.2.3 and Theorem 7.2.8 on polar data and closure products, with spectral calculus. |
| [Finding](#finding) | [AP18 on the central trace](../literature/AP18/readme.md#central-averaging) | Remark 9.1.7 for the reduction of a finite algebra to tracial summands. |
| [Finding](#finding) | [C1504](../../claims/Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Rank truncation and continuity of multiplication in measure. |
| [Finding](#finding) | [C1505](../../claims/Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Weak radial law in the algebra and corners, invariant splitting, lattice, shifts and adjoint complement. |
| [Finding](#finding) | [DSZ17 U001](../literature/DSZ17/Yin_U001.md#powers-on-the-hilbert-space) | Power domains, both growth bounds, permutation, hyperinvariance and the finite case of Question A.10 in the preprint. |
