---
author: Yin
---

# Independent review of the joint minimum for cyclic tuples

## Finding

On 2026-12-27T05:45 UTC an isolated agent for Yin reviewed the entire [candidate of 2026-12-27T05:43](../../claims/Yin_C_F0693_v2.md#decision-joint-minimum-candidate).
The reviewer took part in neither proof development nor repair.
The initial inspection used the fixed candidate, its mathematical inputs and necessary definitions, the stated Task scope and the applicable rules.
The candidate identifies an earlier objection.
I formed my findings on the new proof before consulting the old comparison and the prior finding to test closure.
I received no development discussion or author defense and relied on no prior verdict for the new proof.

**The complete v2 claim holds, and the repair closes the identified gap.**
The [old minimization](../../claims/Yin_C_F0693_v1.md#second) only controls \(\partial J'-\partial H'\) by \(c\dim(H'/J')\), with a strictly positive difference possible in the [prior finding](Yin_R_F0697_v1.md#finding).
The new proof compares the two actual pairs of spaces in a single objective.
It needs neither that failed comparison nor the old loss bound on arbitrary subspaces.
The earlier negative finding stands at v1.

### The two row spaces and the projections

Generic \(A_0\) embeds each \(R_s\) in \(Q_s\) over \(\mathbb C\), so only finitely many values of the objective occur.
The trial with both spaces full beats every pair with \(Q_0=0\), since a generic \(A_1\) is invertible and \(l(h_{r+1}/h_r-1)=la/(r+1)<\nu\) for the chosen \(r\).
Thus the eventual evaluation space contains nonzero rows.
In reducing \(Q_0\) to \(N\) or \(Q_1\) to \(N+S\), all the old noise images survive in the intersection.
Only the drift of the changed type can impose new conditions, of rank at most the dimension removed from that type.
The equal weight on that dimension and its row loss makes the objective nonincreasing.
Least total dimension among minimizers forces both equalities in (6).
Now the drift targets are nested, hence \(R_0\subseteq R_1\) and \(N=\sum_{j>0}R_1 A_j\).

The two decompositions \(Q=N+R_1A_0=N+S'\) imply that \(D_0\) and \(T\) are both injective on \(K=\operatorname{ann}_V N\).
Restriction \(V\to N^*\) has kernel \(K\), so the restriction of \(E_0\subseteq K^\perp\) retains its dimension.
Also \(Q_1=Q+S\) and \(S\cap Q=S'\) is killed by \(E_1\).
Consequently \(Q_1/Q'_1\simeq Q/\operatorname{ann}_Q E_1\) and \(Q'_1\cap Q=\operatorname{ann}_Q E_1\).
These facts give the exact changes in both target dimensions even if \(S\) extends outside \(Q\).

For each \(s\), put \(W_s=D_0E_s+\sum_{j>0}D_j(E_0+E_1)\).
Inside \(R_s\) the new space \(R'_s\) is precisely the annihilator of \(W_s\), since the drift tests one input and each noise tests both.
The rank lost is the dimension of \(W_s\) restricted to \(R_s\).
On type one this is \(\dim W_1\).
On type zero it is \(\dim P_0 W_0\), since \(w A_0\in N\) characterizes \(R_0\) inside \(R_1\), making the kernel of \(H\to R_0^*\) exactly \(D_0K\).
The complex linear dual and Euclidean projection give the same rank through this common kernel.
This verifies (8) even when the input spaces overlap.
The smaller pair is admissible without a nesting constraint.
Its objective difference is exactly \((1-\nu)d_0+\nu d_1\), strictly positive by the choice of total dimension whenever at least one input is nonzero.

### Weights, specialization and cyclicity

For nonzero \(E\subseteq\ker T\), take \(E_1=E\) and \(E_0=\pi_{K^\perp}E\).
They have equal dimension, equal noise images and equal drift images modulo \(D_0K\).
Hence \(G_0=P_0G_1\) and \(d_1\ge d_0\), proving (9).
Arbitrary pairs then have \(d_1\ge0\), including \(E_1=0\).
Interpolation from \(\nu\) to one gives strict gain on the entire requested interval.

For \(E\not\subseteq K\) of dimension at most \(l\), take \(E_0=\pi_{K^\perp}E\), \(E_1=0\) and \(W=\sum_jD_jE\).
Here \(G_0=P_0W\) loses at least \(\dim(E\cap K)\) dimensions by injectivity of \(D_0\) on \(K\).
A deficit for \(W\) would give \(d_0\le-1\) and \(d_1\le l\), contradicting \(\nu<1/(l+1)\).
For \(E\subseteq K\) the drift alone suffices.
This proves (10) at precisely the scale needed for the rank argument.

The multiplier in \(fb\in S'\) is unique before evaluation.
Finitely many denominators and one nonzero entry of a row in \(Q\) suffice for a dense set with a nonzero triple satisfying both identities.
Joint normalization and compactness preserve the identities and maximum norm one in the limit, including at a pole.
No hypothesis on the approximating numerical tuples is required.

The invertible substitution restricts injectively to \(E\) tensored with the auxiliary space, with image in \((\sum_j A_jE)\) tensored with that space.
This proves the dimension inequality for every \(E\).
If equality holds with \(E\subseteq\ker b\), the annihilators of \(\sum_j A_jE\) and \(E\) form the source and target row pair.
Conversely the annihilator of the target of an equal pair has its images in the annihilator of the source, forcing equality.
The full input space rules out \(b=0\).

For any normalized solution the substitution on \(\ker Y\) and (10) on \(\operatorname{ran}Y\) give opposite rank inequalities for \(Y,Z\).
If \(u=0\), (9) excludes positive rank and normalization excludes zero rank.
Thus \(\ker Y\subseteq\ker b\), and \(\sum_j A_j\ker Y\subseteq\ker Z\) with equal kernel dimensions forces \(\ker Y=0\) by cyclicity.
Injectivity of \(Z\) gives the precise noise preimage identity.
All normalized solutions over a compact family form a closed subset of a compact product, so the positive least singular values have uniform lower bounds.
The projected \(Y\) has this property exactly when the original noise stack is injective throughout.

### Simultaneous all-site estimate

I checked the application of the fixed array estimates under (L-off), (D-trunc), arbitrary cross-size coupling and the same preparation, including auxiliary independence, endpoint exposure, omissions and sparse support restrictions.
The first inverse uses only the fixed auxiliary maps and common site data.
Projection off \(K\) preserves the noise terms, and \(P_0\) kills the discarded drift.
Spanning over channel matrix units for the transported discrepancies and the final left inverse yields a common \(V'_0\) of dimension at most \(C(\dim U+\dim Z')\).
Consequently choices of coefficients based on the array require no union over parameters.

In both exterior ranges the output rows miss the sparse forces and the translations are projected out by common site maps.
Each step leaves fewer than \(\lceil |R|/2\rceil\) sites.
The initial \(Cn^2\epsilon\) error and the recurrence \(Cn^6(\epsilon+\delta)\) over at most \(1+\log_2 n\) steps yield the claimed \(e^{C(\log n)^2}\epsilon\) for the sum \(\epsilon\) of both discrepancies.
Compactness bounds the coefficients and supplies a bounded left inverse of the noise stack at each tuple.
Keeping that inverse fixed across steps gives at most \(p=(2g+1)l^2\) formal scalar entries counting it and all \(A_j\).
After \(s\) steps the matrix on \(V'_0\oplus U\) has degree at most \(2s\), so at most \(\binom{p+2s}{p}\) coefficient images suffice.
This proves (4), including the case of two zero extra spaces.
The single logarithm uses the original common one-variable degree and regular chart assumptions on the family.

I found no remaining gap in this claim.
The underlying probability estimates were checked at their use here, without a new audit of their full proofs.
The conclusion leaves coordinate recovery with a nonzero common noise kernel and the general singular evaluation problem outside its scope.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0693_v2.md#statement) | Full tuple hypotheses, finite system, all normalized triples, compact bounds and simultaneous recovery. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0693_v2.md#argument) | Whole proof from the joint minimum to the error and dimension bounds. |
| [Finding](#finding) | [Minimum](../../claims/Yin_C_F0693_v2.md#boundary) | Trial, nonvanishing and both minimizer reductions. |
| [Finding](#finding) | [Duals](../../claims/Yin_C_F0693_v2.md#dual) | Kernels, restriction and projected drift. |
| [Finding](#finding) | [Gain](../../claims/Yin_C_F0693_v2.md#gain) | Both codimensions, cross terms and strict weighted gain. |
| [Finding](#finding) | [Weights](../../claims/Yin_C_F0693_v2.md#weights) | Interpolation, observation kernel and images through dimension \(l\). |
| [Finding](#finding) | [Specialization](../../claims/Yin_C_F0693_v2.md#specialization) | Poles, equality of ranks, cyclicity and uniform injections. |
| [Finding](#finding) | [Application](../../claims/Yin_C_F0693_v2.md#array) | Sample-dependent choices, common site operators, errors and dimension. |
| [Finding](#finding) | [Old comparison](../../claims/Yin_C_F0693_v1.md#second) | Failed step replaced by the joint objective. |
| [Finding](#finding) | [Original objection](Yin_R_F0697_v1.md#finding) | Scope and closure of the previous gap only. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluation motivation only. |
| [Finding](#finding) | [Row spaces](../../claims/Yin_C_F0622_v1.md#statement) | Source and target convention for the cyclicity equivalence. |
| [Finding](#finding) | [Weighted inequality](../../claims/Yin_C_F0493_v1.md#statement) | Exact two-space formula required by the projected test. |
| [Finding](#finding) | [Projected test](../../claims/Yin_C_F0494_v1.md#statement) | Admissible spaces, projections and interval of weights. |
| [Finding](#finding) | [Array bound](../../claims/Yin_C_F0680_v1.md#statement) | Common preparation, quantifiers, two discrepancies and admissible choices. |
| [Finding](#finding) | [Finite criteria](../../claims/Yin_C_F0680_v1.md#criteria) | Auxiliary system and uniform bounds, separating the one-variable condition. |
| [Finding](#finding) | [First inverse](../../claims/Yin_C_F0680_v1.md#first) | Dependence only on the fixed finite maps and common preparation. |
| [Finding](#finding) | [Initial recovery](../../claims/Yin_C_F0680_v1.md#initial) | Matrix units, projected left inverse and first error. |
| [Finding](#finding) | [Exterior iteration](../../claims/Yin_C_F0680_v1.md#exterior) | Both ranges, common inverses, iteration length and error. |
| [Finding](#finding) | [Dimension](../../claims/Yin_C_F0680_v1.md#dimension) | Formal domain, coefficient images and sharper one-variable count. |
