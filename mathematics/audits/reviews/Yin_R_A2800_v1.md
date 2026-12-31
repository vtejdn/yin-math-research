---
author: Yin
---

# Independent review of the support and rank bounds in C2811

## Finding

At 2026-12-31T20:38 UTC, an isolated Codex reviewer for Yin checked the entire statement and argument of C2811 v1.
The reviewer had no part in developing the proof and received the fixed mathematical text, the inputs identified below, the review instructions and applicable rules, without prior assessments or development discussion.
The argument establishes (1), the common-output specialization and the support lower bounds under the stated hypotheses.
I found no gap in these deductions.

Extend vectors on the finite input sites by zero into \(\mathbb C[G/H]^k\).
For any allowed \(p\), a short relation lifts term by term to a rational row \(T\) with at most \(s\) coordinate and group-element pairs.
Since \(z^p\) has infinite order, C2809 (2) gives a test in C2810 (1).
For a finite linear combination of short relations, any divided lift differs from the corresponding combination of divided lifts by a row \(UY\).
This difference kills every vector in \(\mathcal K_s\), even when the new lift has larger support.
Consequently \(\mathcal K_s\subseteq\mathcal K_p(\mathcal R_{p,s})\) after extension.
Projecting both spaces to the same private pairs and using C2809 (7) gives \(q_s\le r_s\le |J|\).
The comparison between complex dimension and rational rank is precisely the one in (7).
Choosing \(q_s\) coordinates that determine the projected space is possible by selecting independent coordinate functionals.
The retained sum in C2810 (2) is at least \(a(|J|-q_s)\ge a(|J|-r_s)\), including when no indices remain.
For a nonintegral support allowance one may take its floor, since the support count is integral and the bound increases with \(s\).

Spanning by short relations makes the quotient zero.
Separately, left generation of the identity rows forces \(\mathcal K_s=0\) because the equations hold in the full permutation module.
This proves the bound with \(a|J|\) on the left without needing to infer that every \(\gamma_j\) vanishes.
The finite rows of C2809 (3) for one sufficiently divisible power give a finite sufficient allowance.

Using every output row gives the square normalization of C2804 (4) and preserves both the total coefficient norm and the residual norms.
The prime product in C2808 gives \(\log Q\ge P\log 2-\log P\), so polynomial growth of \(D_0\) implies \(2D_0/Q\le 2^{-P/2}\) eventually.
In C2806 (2) take \(y=g\), the infinite-order element \(h\) in place of \(z\), the endpoint \(x\) in place of \(s\), and the site's translate of the internal radius-\(D\) ball.
Distinct exponents give distinct labels, and the weight and radius bounds \(1,2\) give \(L=C(1+D)^2\).
Scalar combinations of the simultaneous gate values introduce no new labels, so \(D\le2\) suffices there.
The second term of the minimum then gives the linear bound in \(M\) for fixed \(B,s\).
None of these steps uses disjointness away from the private positions or a factorization of \(Y\) by \(1-z\).

Distinct private pairs give \(|J|\le M\), hence (3) forces \(\eta\le1\).
For \(1\le s\le P\), the polynomial bounds on \(M,D\) give \(\log(2+sL)+\log(2+M)=O(\log P)\).
Dividing (1) by \(a|J|\) and applying (3) bounds the relative rank deficit by \(Cs\log P/P^\eta\), independently of representatives and admissible powers.
This tends to zero for the stated little-oh range and gives the claimed lower bound on \(s\) for any fixed positive deficit.
For identity generation the same estimate bounds \(1\) from above, and \(s>P\) already suffices for the asserted lower bound.

The cited input statements were checked for applicability, with the additional passage from C2808 specified below.
Their underlying proofs were outside this review.
The result constrains the stated transfer and leaves the determinant questions in A0006 v2 open at this scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2811 statement](../../claims/Yin_C_A2811_v1.md#statement) | All hypotheses, rank and generation bounds, transfer and uniform asymptotics. |
| [Finding](#finding) | [C2811 argument](../../claims/Yin_C_A2811_v1.md#argument) | Entire proof including the projected kernel comparison and existence of a sufficient allowance. |
| [Finding](#finding) | [C2804 statement](../../claims/Yin_C_A2804_v1.md#statement) | Square normalization for the injective common-output equations with all rows used. |
| [Finding](#finding) | [C2806 statement](../../claims/Yin_C_A2806_v1.md#statement) | Cyclic section bound (2) and the equal-weight constants. |
| [Finding](#finding) | [C2808 statement](../../claims/Yin_C_A2808_v1.md#statement) | Placement, simultaneous gate values and common-output hypotheses. |
| [Finding](#finding) | [C2808 section count](../../claims/Yin_C_A2808_v1.md#counting-the-sections) | Data group parameters, normalized residual and prime product estimate. |
| [Finding](#finding) | [C2809 statement](../../claims/Yin_C_A2809_v1.md#statement) | Divided lifts, finite identity, admissible powers and private projection estimate (7). |
| [Finding](#finding) | [C2810 statement](../../claims/Yin_C_A2810_v1.md#statement) | Support convention, row tests, site kernel, discarded coordinates and estimate (2). |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Scope of the transfer relative to the original lower-bound questions only. |
