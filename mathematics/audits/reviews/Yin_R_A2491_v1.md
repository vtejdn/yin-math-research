---
author: Yin
---

# Independent review of the splitting estimate with arbitrary stabilizers

## Finding

At 2026-12-30T06:56 UTC an isolated agent for Yin reviewed the complete statement and argument of the uncommitted [C2516 v2](../../claims/Yin_C_A2516_v2.md#statement) dated 30 December 2026, including the example and the application to a relative inverse.
The reviewer had no role in developing the proof and examined the fixed claim followed by the relevant mathematical passages of the inputs below, without proposer dialogue, later arguments or earlier review findings.
The estimate holds with the stated dependence on \(h,m,d,b,j\), including the measure closures and the per-coset cancellation of the changes.
The example and the conditional inverse application are valid.

### The example and the space of changes

In \(H*\langle c\rangle\) all \(H\)-syllables of elements of \(K\) lie in \(L\).
In \(HK\) only an initial \(H\)-syllable can escape \(L\), which excludes \(c^{-1}h_0\) for \(h_0\in H\setminus L\) and gives the asserted overlap.
The two amalgam descriptions give the individual tree colorings, and alternating nonidentity elements of \(H\) and \(cHc^{-1}\) remain reduced after expanding the conjugates.
Thus the free product coloring applies on each right coset of the generated subgroup.
The stabilizers at \(K\) are \(L\) and \(cLc^{-1}\).
The normalized difference column compresses the defect to \(p/2\) of norm \(1/2\) while the defect trace tends to zero with the arc length.
Fourier restriction fixes \(p\) itself, so the two failures described for the old method occur within the new hypotheses.

For (2), C2156 (6) applies to \(p_i p_l\) with the two factors over the indicated subgroups.
Trace duality against a group unitary times a scalar rank-one contraction bounds the norm of each matrix coefficient by the projection trace.
Summing over the finite intersection bounds the two conditional squares and hence every off-diagonal block of the Gram matrix.
On the zero-sum subspace the sum of the \(f_i w_i\) is the negative of the sum of the complementary vectors.
The Gram lower bound therefore forces at least \(1/(1+2h)\) of the squared norm into the complementary ranges.
There \(A_i\ge I/2\), and the isometry of \(V\) on the subgroup space gives (3) without any estimate on \(H_i\cap xKx^{-1}\).

### Minimization and the spectral cuts

The conditional normal equation in (5) makes both mixed traces vanish for every right weight \(B\) by the \(M_K\)-bimodule property.
Each column of \(V\) changes only the indices containing its coset and sums to zero there, so the corrections preserve the supports and \(F\).
Orthogonality to every scalar zero-sum column gives equality of the weighted restrictions on a shared coset.
With no shared coset the correction vanishes and the agreement condition is empty.
The functional \(-\mathrm t\log D\) has the stated second derivative by the norm series and cyclicity, with the lower bound following by multiplying the weighted direction on both sides by the contraction \(D^{1/2}\).
The right gradient vanishes at the proposed inverse.
For the left update the negative part of the gradient after subtraction of \(\lambda I\) is supported where \(\widehat A_i=I\), and the scalar part pairs nonnegatively by the trace constraint.
Continuity in the common multiplier gives the required trace when the constraint binds.
The squared distance estimate thus follows by integration along a feasible segment.
The preliminary cycle bounds the inverses for fixed data by (3), (5) and the weight updates, and the remaining possible decrease is at most the excess over the infimum.
This proves (7) without assuming convergence of the weights.

The conditional error in (8) tends to zero in trace Hilbert norm by the bound on \(T_i\).
Cutting only its spectrum above one suffices for the upper estimate, and the loss in each left square has trace at most \(M^2\mathrm t q_0\).
For (9) the right conditional square is at most \(4I\), while the left one is at most \((1+\lambda)I\) since \(I-g_i\) restricts \(M_i\) to this interval.
C2159 (1) applies on the original double cosets after both multiplications.
In the sum the large part has rank at most \(a+2\alpha\) and its norm is bounded by the norm of the sum plus \(\epsilon\).
The small part costs at most \(m\epsilon^2\) in squared trace Hilbert norm.
Each shared restriction has operator norm at most two by conditional compression, hence squared trace Hilbert norm at most \(4m\).
Fourier orthogonality leaves at most \(h(h-1)b\) such ordered pair contributions, proving (9) independently of the column count.

The factor on \(T_i'\) in \(S_i\) is \((\kappa I+M_i)^{-1/2}\), whose square is bounded by \(\widehat A_i\).
The left square before the right cut has expectation \(I-B_i^0\), and the trace loss after the cut is \(o(1)\) since \(\kappa\ge1\).
On \(p_i^+(I-g_i)\) the lower bound \(\kappa/(2\eta)\) for \(M_i\) and (9) give the asserted estimate of \(e_+\).
The factor \((1+\lambda)/\kappa\le 2/\delta\) permits first fixing \(\eta\) and \(\delta/\eta\) small and then decreasing \(\alpha\) and the upper bound on \(a\).

In (10) the skew part on \(P\) comes from commuting \(U_0\) past \((J^*J)^{-1}-I\), of respective norms at most \(\sqrt\delta\) and \(O(\sqrt{e_+})\).
The Gram lower bound and the left squares of \(S_i\) give the claimed lower bound for \(\|D\|_2^2\).
The cost of replacing \(R^*D\) by \(RD\) uses rank at most \(e\), and the norm of \(L'\) cancels the factor \(\sqrt\delta\) in (10).
For \(RD_i\) the pairing on its own index vanishes by orthogonality of \(p_i\) and \(I-p_i\).
On another index the \(p_l^+\) part gains \(\|p_i p_l^+\|\) from (2), while the complement costs \(O(1/\sqrt\eta)\) against \(O(\sqrt\delta)\).
Summing with ranks at most \(\mathrm t p_i\) gives (11).

### Recovering the counts

Pairing with the two parts of \(W\) costs \(O(\epsilon e+a)\) since \(W_1\) has bounded norm by \(D+RL'\) and the bound on \(W_0\).
In (12) the two errors \(-D\) and \((I-R)L'\) share the range bound \(P\), so the total exceptional rank is at most \(a+e\).
The small part after right compression has rank at most \(\min(m,\mathrm t Q)\), and restoring \(q_0\) costs \(o(1)\) uniformly over \(Q\).
If \(\lambda\ge1/\delta\), the entire defect \(\rho(\widehat A)=\alpha\) lies on the \(p_i\), contradicting \(e<\alpha\) for small \(a\) and late terms.
This yields \(\kappa=1\) before the pairing with \(UQ\).

Right multiplication by \(Q\) preserves each left \(K\)-coset, so the common restrictions define \(UQ\) with squared trace Hilbert norm at most \(\rho_Q\) by \(A_i^2\le A_i\).
Replacing \(A_i\) by \(\widehat A_i\) in the subtracted pairings costs \(o(1)\) uniformly by (7) and the fixed bound on \(T_i\).
Commutation with \(p_i\) permits discarding \(Q\) in the upper bound and using the stated scalar inequality for \(\widehat A_i M_i\).
Absorbing \(\sqrt{\rho_Q}\|LQ\|_2\) gives (13).
Taking \(Q=I\) forces strict slack and \(\lambda=0\) since \(I-\widehat A_i\le\widehat A_i M_i\).
For \(Q=q\) the term proportional to \(\epsilon^2\mathrm t q\) can be absorbed into \(\mathrm t q/2\).
Restoring \(q_0\) between the two powers of \(B\) costs at most its trace in rank even when it does not commute with \(B\).
C1867 then gives the strict counts after restoring \(p_i,q\) as well.
The choice of a late term may depend on the input and the positive count, whereas the threshold and count constants after rescaling do not.
The trivial bound \(hm\) covers counts above the fixed cutoff.

### Zero counts, limits and inverse application

C2161 (5) and its support assertion use only the individual colorings here.
For bounded \(F\), joining the right cuts leaves a bounded sum of the exceptional left pieces, so the Gram left inverse recovers each such piece in the affiliated algebra.
The right cut sums converge to \(F\) in trace Hilbert norm since \(\|Fq_0\|_2^2\le r^2\mathrm t q_0\) in the zero-count case.
Equal division costs the full restriction bound \(2\sqrt d\) and at most \((h-1)b\) contractive coset corrections per index.
The differences after the common cut are supported on the shared cosets with zero sum there.
For the trivial first subgroup each vertex on the first side has degree at most the size of that finite coset list, so C2159 (2) passes the separate restrictions and their zero sums to the measure limit.
For polynomial inputs the resulting coefficients are bounded by direct restriction of the bounded differences.
For positive counts the rank truncations at \(r\) and \(r/h\) give the stated bound at \(2r\) for the approximating sum, including the possibility of zero count there.
Restoring the errors leaves the changes intact and gives the factor \(2C+1\).

In the notation of C2164, translation identifies \(H_i x\) with \(H a_i^{-1}x\) in the original graph and sends the supported products to the required measure closures.
Distinct \(a_i H\) ensure \(a_i^{-1}a_l\notin H\), so conjugation transfers the pair hypotheses, and inversion sends a shared \(xK\) to a common neighbor \(Kx^{-1}\).
Since \(AA^\dagger\) is a projection, removing the tail of \(E\) above \((r-1)/\max(1,\|A\|)\) leaves \(F\) of norm at most \(r\) up to that discarded rank.
Writing \(u=(r-1)/\max(1,\|A\|)\) gives \(dr/r\le du/u\), so the integral of the count bound for \(u\ge1\) is at most the positive logarithm integral of \(E\).
This gives a common majorant for the counts attainable at each level, with no assertion of a single splitting across levels or of existence of the approximation.

The listed project inputs cover the mathematical uses checked here.
The minimization is proved locally.
The literature comparisons supply no premise, and the review did not independently verify their bibliographic scope, re-audit the external foundations of the project inputs or assess completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2516_v2.md#statement) | All graph and intersection hypotheses, arbitrary shared stabilizers, the example, both input classes, threshold dependence and uniformity in the width. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2516_v2.md#argument) | Entire proof through (2)–(13), recovery of the counts, zero counts, measure closures and the conditional inverse application. |
| [Finding](#finding) | [C2156](../../claims/Yin_C_A2156_v1.md#decision-reviewed-coset-comparison) | Pair coloring, tree coloring and the product norm estimate (6) on two left projections. |
| [Finding](#finding) | [C2159](../../claims/Yin_C_A2159_v1.md#decision-reviewed-double-coset-multipliers) | Single double coset coloring, conditional norm estimate (1) and continuity from (2) on a finite union of shared cosets. |
| [Finding](#finding) | [C2161](../../claims/Yin_C_A2161_v1.md#decision-reviewed-inverse-equations) | Common right cuts from (5), bounded support, subgroup stability and the three graph hypotheses. |
| [Finding](#finding) | [C1867](../../claims/Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Spectral truncation and rank comparisons for rectangular bounded and affiliated matrices. |
| [Finding](#finding) | [C2516 v1](../../claims/Yin_C_A2516_v1.md#decision-reviewed-threshold-splitting) | Former intersection hypothesis and estimate (2), coefficient columns and the passage to measure closures. |
| [Finding](#finding) | [C2164](../../claims/Yin_C_A2164_v1.md#decision-reviewed-relative-inverses) | Rectangular relative inverse setting, distinct coset decomposition of \(A\) and projection \(AA^\dagger\). |
