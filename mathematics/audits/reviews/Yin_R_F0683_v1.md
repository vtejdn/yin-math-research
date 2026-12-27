---
author: Yin
---

# Independent review of finite equations for variable upper triangular couplings

## Finding

At 2026-12-27T04:00 UTC I checked the full [statement](../../claims/Yin_C_F0679_v1.md#statement) and [argument](../../claims/Yin_C_F0679_v1.md#argument) of the [03:56 candidate](../../claims/Yin_C_F0679_v1.md#decision-common-equations-candidate) as an isolated Codex reviewer for Yin.
I took no part in development and received the fixed candidate, its scoped inputs and the review instructions without development discussion, author defenses or prior findings.

**Verdict.** The proof establishes both systems and the simultaneous bounds as stated.
I found no mathematical gap or missing source input requiring correction.
The argument uses finite-dimensional linear algebra and the rational specialization of the cited row construction.
F0494 supplies the form of the weighted test.
F0495 and Axis B of F0012 explain the intended application.
This finding covers neither probabilistic reconstruction for the enlarged tuples nor convergence or well-posedness in Axis B.

### The weighted test and a new column

I checked the amplification argument by projection to one copy and restriction to the kernel of that projection.
In equality the remaining constrained columns are graphs whose two maps intertwine every coefficient.
Strict expansion applied to the image and kernel forces any nonzero intertwining pair to be invertible, so subtracting an eigenvalue times the identity pair forces a scalar pair.
This gives the asserted equality spaces.
A common noise kernel line would have full coefficient image of dimension at most one, impossible in order above one.
The transpose argument gives full noise span, and in order one both facts use the nonzero noise.
For the first block a nonzero equality space contains \(c\otimes\mathbb C^p\) for some \(c\ne0\), on which \(b\) acts by \(c^{\mathsf T}\).
Thus equality is impossible for a nonzero observed test space.
If only the unobserved space is nonzero, its noise gives positive observed gain.

In the kernel of (5), projection to \(K^\perp\) preserves the dimension of \(\operatorname{ran}X\) because \(TX=0\) and \(K\cap\ker T=0\).
The noise ignores the discarded vectors and \(P_0\) kills their drift.
Consequently \(G_1=\operatorname{ran}Y'\) and \(G_0=P_0\operatorname{ran}Y'\).
The images of \(\ker X\) under \(U_j\) lie in \(\ker Y'\), giving \(\operatorname{rank}Y'\le\operatorname{rank}X\) by nonshrinkage.
This contradicts (2) unless \(X=0\), which forces \(Y'=0\).
For a pushed column \((\widetilde C_j)_{j=0}^g,\widetilde a\), the unique decomposition gives \(D_jX+\sum_t c_t C_{j,t}=\widetilde C_j+Y'U_j\) and \(TX+\sum_t c_tD'_t=\widetilde a\), the required signs for (3).

In (6) the new joint noise kernel is \(K\oplus0\), so the output projection on unobserved sites is \(P_0\oplus I\).
Writing \(W_s\) for the projection of \(\widehat G_s\) to the added coordinates gives
\[
 \dim\widehat G_s-\dim\widehat E_s
 \ \ge\ \dim G_s-\dim E_s+\dim W_s-\dim F_s .
\]
The last difference is nonnegative.
The old gains need only be positive in weighted sum for a nonzero old pair.
Failure therefore forces both old intersections to vanish.
Both weights are positive, so each projected gain and each image intersection with the old output must then vanish.
Amplification gives \(F_s=W_s=L_s\otimes\mathbb C^q\), and the cross terms from the noises force \(L_0=L_1\).
Over a nonzero \(c\) in this common space the observed input and output graphs give \(-\sum_t c_t((C_{j,t})_{j=0}^g,D'_t)=\partial_{D,T}(X,Y')\), impossible for the chosen quotient basis.
This step uses \(P_1=I\) even when \(K\ne0\).

### Exactness of the enlargement

Postcomposition commutes with (5), and maps from a fixed finite-dimensional space lift through surjections.
If a first representative maps to a boundary in the middle, its defining pair projects into \(\ker\partial_3=0\).
It thus comes from a pair in the first domain, proving injectivity on the quotients.
Subtracting the boundary of a lifted pair gives exactness in the middle, and lifting representatives gives surjectivity.

For a map \(f\) write \(c_f\) for the induced quotient matrix and \(X_f,Y'_f\) for the upper right blocks of the enlarged maps.
For a subsequent map \(d\) with input and output maps \(F_d,E_d\), pushing the first decomposition through \(d\) gives
\[
 c_{df}=c_d c_f,\qquad
 X_{df}=F_d X_f+X_d(c_f\otimes I_q),\qquad
 Y'_{df}=E_dY'_f+Y'_d(c_f\otimes I_q).
\]
Uniqueness gives these identities and zero blocks for the zero map.
Thus the enlarged composite in (7) vanishes, including its upper right blocks.
The two exact diagonal sequences give injection, surjection and the dimension sum on inputs and outputs, with observations unchanged.
No compatibility of the three choices of representatives is needed beyond using the same \(U\) in that step.

### The two adjacent orders

I checked F0493 with \(F=\mathbb C(w)\), its \(q=p\) and its repeated size \(P=p^2\) in the candidate's notation.
As a direct check of nonnegative row boundary in this case, choose a regular point for \(Q,R(Q)\) and the coefficients with strict expansion there.
Filter each finite row space by order of vanishing at that point.
Let \(J_k(W)\) be the space of Taylor coefficients of degree \(k\) of rows in \(W\) vanishing to order at least \(k\) at this point \(z\).
Since \(\sum_{j=0}^g J_k(R(Q))C_j(z)\subseteq J_k(Q)\), transpose amplification gives \(\dim J_k(R(Q))\le\dim J_k(Q)\).
Summation gives \(\dim R(Q)\le\dim Q\) since the filtrations terminate.
This verifies the needed bound independently of the generic matrix evaluation in the cited minimum argument.

The common denominator bound makes the integer minima bounded above, so a maximizing scalar space \(U_*\) exists.
Submodularity preserves the boundary \(b_*\) on adding translates since the intersection contains the corresponding translate of \(U_* b\).
For a space containing \(S_m\), each strict addition has intersection containing the translate of \(U'b\), so minimal dimension of \(Q_*\) gives the extra unit of boundary used in F0493 (4).
For bounded codimension on \(S_m\), the polynomial in F0493 (5) exists once \(m+1>t\dim U_*\).
These bounds apply at every sufficiently large order.

In F0493 (6) the two rational spans have equal dimension by constant boundary and the degree bounds, using \(\sum_{j=0}^g C_j H_j=I_P\) to bound the degrees for \(R_m\).
At a generic specialization equality for transpose amplification and the identity matrix corresponding to \(b\) force full dimension \(P\).
Noise alone spans the target there, so translates of a rational basis in some \(N_{m_0}\) give bounded \(\dim K\) as in (8).
For the dual spaces the gain on \(E\) equals the boundary of its annihilator minus \(b_*\).
This gives strict gain on nonzero subspaces of \(\ker T\) and nonnegative gain on bounded-dimensional spaces for sufficiently large \(m\), yielding \(K\cap\ker T=0\) and injectivity of the drift on \(K\).
The unobserved gain is at least the gain on \(E_0+K\).
The observed gain dominates both \(\dim E_1/h_*\) and \(\dim E_0/g-\dim E_1\) by the annihilator bound and joint noise injectivity on \(E_0\).
When \(\dim(E_0+K)>t\), their maximum is at least \(\dim E_0/[g(h_*+1)]\), so \(t>c_0+g(h_*+1)b_*/\rho\) makes the weighted observed gain exceed \(b_*\).
For smaller dimensions the unobserved gain is nonnegative and the observed gain is positive for every nonzero pair.

Multiplication by \(w\) maps \(Q_m/Q_{m-1}\) onto \(Q_{m+1}/Q_m\) since \(Q_{m+1}=Q_m+wQ_m\), and likewise for \(S_m\).
Their nonincreasing integer increments stabilize at \(P\) and \(1\) by the full rational span and scalar denominator bounds.
Constant boundary gives increment \(P\) for \(R_m\).
Choose both orders beyond all thresholds.
The inclusions under multiplication by \(w-z\) commute with right multiplication and with inclusion of the scalar rows.
Their complex linear duals are surjective.
The three evaluations are injective away from finitely many poles and rank losses and are killed by these dual maps.
The increments give the exact kernel dimensions in (9), with quotient \(M_{m-1}\) independent of \(z\).

### Iteration and uniformity

Repeated enlargement preserves (9) in all three coordinates.
If \(Yx\in K\), then \(ZB_jx=0\) for all noise indices, so injectivity of \(Z\) and the first system's trivial noise kernel give \(x=0\).
The maps in (3) instead use successive pushes of the entire next column, including every earlier coupling, keeping the scalar map equal to the identity.
They may lose rank even for admissible stars.
The empty list gives the initial maps, and repeated tuples require no separation.

At the prescribed lower tuples each coordinate complement is selected once at a regular level, giving a nonzero rational determinant.
The middle and quotient systems use complements independent of the level.
Their kernels and drift images on those kernels stay fixed.
After finitely many exclusions, each fixed compact set of levels admits closed small neighborhoods of all lower tuples on which the determinants stay separated from zero.
Compactness of the Grassmannians preserves the required lower bounds on the ranks under these small perturbations, and nonzero noise persists by continuity.
These choices precede any bound on the stars.
Continuity and injectivity give positive uniform least singular values for \(\pi_{K^\perp}Y,Z,u\).
Only the pushed columns in (3) depend on the stars, and the finite successive inversions have denominators independent of them.
This gives the claimed bounded degrees and uniform estimates even at zero coupling.
Rationality is joint in the displayed parameters and imposes no regularity on an arbitrary level-dependent assignment of the stars.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0679_v1.md#statement) | Both systems, all map identities, projected injection and simultaneous parameter bounds. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0679_v1.md#argument) | Whole proof from the column quotient through weighted gain, exactness, evaluation and iteration. |
| [Finding](#finding) | [Strict expansion](../../claims/Yin_C_F0424_v1.md#statement) | Square coefficient test including drift and noisy order one. |
| [Finding](#finding) | [Pairs](../../claims/Yin_C_F0424_v1.md#pairs) | Transpose, noise ranks and scalar endomorphisms. |
| [Finding](#finding) | [Amplification](../../claims/Yin_C_F0424_v1.md#amplification) | Nonshrinkage and equality spaces of repeated tuples. |
| [Finding](#finding) | [Trace equations](../../claims/Yin_C_F0493_v1.md#statement) | Rational specialization, trace and two projections. |
| [Finding](#finding) | [Minimum](../../claims/Yin_C_F0493_v1.md#minimum) | Boundary bounds and submodularity for rational rows. |
| [Finding](#finding) | [Translates](../../claims/Yin_C_F0493_v1.md#saturation) | Constant boundary and both estimates on subspaces. |
| [Finding](#finding) | [Spans](../../claims/Yin_C_F0493_v1.md#noise) | Equations (6)–(8) over the rational field, including full ranks and growth. |
| [Finding](#finding) | [Dual systems](../../claims/Yin_C_F0493_v1.md#dual) | Weighted gain and both kernel conditions at all sufficiently large orders. |
| [Finding](#finding) | [Two site types](../../claims/Yin_C_F0494_v1.md#statement) | Definition of the weighted hypothesis only. |
| [Finding](#finding) | [Common reconstruction](../../claims/Yin_C_F0495_v1.md#statement) | Motivation for a level-independent system only. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Context of singular evaluations only. |
