---
author: Yin
---

# Physical singular values in the critical integer-tail Wigner product

<a id="physical-tail-whole-proof"></a>
## Independent whole-proof finding

At 2026-12-01T19:23 UTC a separately assigned reviewer for Yin checked the [fixed ninth version](../../claims/Yin_C_F0373_v9.md#statement).
I did not develop this version, see its draft, receive its development discussion or receive an author's mathematical explanation.
My previous independent reviews concerned earlier versions, including the original critical input model.
I reconstructed the current physical inverse and determinant comparisons from the fixed text and its necessary fixed dependencies.
I find the assertions on the original critical model supported at each prescribed nonreal point, with the marginal and dyadic quantifiers as stated.

### From the truncated Cayley factor to the physical inverse

The critical raw magnitude has second moment \(\zeta(2)/\zeta(4)=15/\pi^2\); the displayed factor \(\sigma\) gives the unit variance first color.
The [reviewed small-cutoff estimates](../../claims/Yin_C_F0373_v7.md#critical-recurrence) take \(K_z\) fixed, positive and sufficiently small after fixing \(z\).
The symmetric core and the intermediate strip bound both \(A_0,B_0\) in norm, with \(\|(A_0)_-\|\le 2K_z/\sigma+o(1)\).
The count of flagged unordered upper pairs is binomial with mean \(O_z(\sqrt N)\), and a sufficiently large constant multiple of \(\sqrt N\) fails with exponentially small probability on that scale.
The bounded-core and strip guards hold in marginal probability and eventually almost surely along the dyadics under every coupling.
Their ordinary starting log converges to the same finite \(u(z)\) in those two senses; the positive-recurrence assertion for the fully restored law is not needed here.

Let \(S=|A_0|^{1/2}\), \(Q=\mathbf1_{(-\infty,0)}(A_0)\), \(J=I-2Q\), \(C=SB_0S\), \(R=(C-zI)^{-1}\).
Since \(I+zR=RC\), the difference from \(-I\) of the compression \(D=I_Q+2z QRQ\) has norm at most \(2\|B_0\|\sqrt{\|A_0\|\|(A_0)_-\|}/|\Im z|\), at most \(1/2\) by this choice of cutoff on the guards.
Consequently \(D^{-1}\) has norm at most two, also allowing a zero-dimensional negative subspace.
The block matrix \(I+2zRQ\) has first diagonal block \(D\), second diagonal block the identity and lower-left block \(2z(I-Q)RQ\) of norm at most \(2|z|/|\Im z|\).
Block inversion gives a uniform inverse norm even when \(Q\) fails to reduce \(C\).
Multiplying on the left by \(C-zI\) gives \(C-zJ\), and multiplying by \(J\) gives \(JC-zI\).
Both inverses are uniformly bounded on the same event, since \(C\) is Hermitian and \(J\) is an isometry.
For \(U=S,V=JSB_0\), \(UV=A_0B_0=P_0\) and \(VU=JC\).
Multiplying out \((UV-zI)^{-1}=-I/z+U(VU-zI)^{-1}V/z\) verifies the finite identity; the bounds on the two original factors control \(U,V\).
This gives a fixed positive least-singular-value floor for the actual starting \(P_0-zI\), without an assumption of invertibility of \(A_0\) or \(S\).

### Original rank, moving logarithmic depth and the small matrix

Write \(\Delta=X-X_0\) and \(B=B_0+\Delta Y+Y\Delta\).
Expanding \((A_0+\Delta)B-A_0B_0\) places every summand's column space in the sum of the three ranges of \(\Delta,A_0\Delta,A_0Y\Delta\).
Repeated occurrences of the same tail entry need no independent copies.
Each flagged unordered pair contributes rank at most two, so this sum has dimension at most \(6J_T\) even if some endpoints coincide.
The singular-value rank interlacing inequality therefore leaves at most \(6J_T\) singular values below the same fixed starting floor.
This count is for the original \(N\)-dimensional physical matrix and concerns a constant threshold depending on \(z\).

For every given deterministic \(b_N\to\infty\), \(b_N=o(\sqrt N)\), clip the singular logarithm to the interval \([-b_N,D_z\log N]\), using the lower endpoint at zero.
It is an increasing function of total variation \(b_N+D_z\log N\), so the normalized rank comparison costs at most \(6J_T(b_N+D_z\log N)/N=o(1)\) on the count guard.
The lower clipping is inactive for the reference on its physical floor, and the original upper clipping is inactive eventually outside summable full-input exceptions: the second moments give \(\mathbb E\|X\|_{\rm HS}^2+\mathbb E\|Y\|_{\rm HS}^2+\mathbb E\|Z\|_{\rm HS}^2=O(N)\), hence cutoff \(N^2\) for each norm has \(O(N^{-3})\) failure, and the polynomial norm grows at most as a fixed power there.
This proves the claimed finite clipped limit and both probabilistic modes.
Subtracting the nonnegative excess below the clipping threshold from that finite statistic gives the extended-value ordinary log exactly, including value \(-\infty\) when the matrix is singular.
The vanishing remainder in the displayed ordinary-log formula is precisely the finite clipped statistic minus the finite \(u(z)\); at a zero no infinite values are subtracted from each other.

With \(E^\mathsf TE=I_s\) and \(\Lambda=E^\mathsf T\Delta E\), I expanded all three block products in \(\mathcal U\mathcal V\).
They yield \(\Delta B_0+\Delta^2Y+\Delta Y\Delta\), \(A_0\Delta Y\), and \(A_0Y\Delta\), respectively.
The determinant identity then follows from \(\det(I+AB)=\det(I+BA)\) on the invertible original starting guard, with no restriction on the invertibility of the restored matrix.
The dimension is \(3s\le6J_T\); for \(s=0\) the ratio is one.
On the polynomial input bound, all factors in the smaller matrix have polynomial norms, using the uniform physical resolvent bound at the start.
Its normalized positive log is thus at most \(O_z(J_T\log N/N)=o(1)\) on the good guards.
None of these bounds controls the negative log of the ratio at order \(N\) when its smallest factors are much below the allowed clip.
I found no implication of ordinary marginal convergence or of the unrestricted-coupling almost-sure limsup at \(i\) from this comparison alone.
I reused the fixed starting-cutoff estimates at their reviewed scope and did not re-audit the external inputs behind their norm or free-law estimates.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole-proof finding](#physical-tail-whole-proof) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole-proof finding](#physical-tail-whole-proof) | [Physical singular values](../../claims/Yin_C_F0373_v9.md#statement) | Original critical law, prescribed nonreal point, both probability modes, sub-square-root depths and remaining ordinary loss. |
| [Whole-proof finding](#physical-tail-whole-proof) | [Full proof](../../claims/Yin_C_F0373_v9.md#argument) | Transfer of the bounded inverse, rank comparison, moving logarithmic depth and original finite identity. |
| [Whole-proof finding](#physical-tail-whole-proof) | [Physical inverse and rank](../../claims/Yin_C_F0373_v9.md#physical-tail-space) | The actual \(N\)-dimensional starting product, the three ranges, count and finite remainder. |
| [Whole-proof finding](#physical-tail-whole-proof) | [Flagged-site ratio](../../claims/Yin_C_F0373_v9.md#flagged-determinant) | Full quadratic tail terms, correct size, guards, singular and empty cases and one-sided log. |
| [Whole-proof finding](#physical-tail-whole-proof) | [Critical small-cutoff estimates](../../claims/Yin_C_F0373_v7.md#critical-recurrence) | Specific fixed small \(K_z\), starting log, operator and negative-space controls and square-root edge count. |
| [Whole-proof finding](#physical-tail-whole-proof) | [Cayley compression](../../claims/Yin_C_F0358_v3.md#argument) | Exact sign-factor finite identity and its transfer to the true reference resolvent. |
