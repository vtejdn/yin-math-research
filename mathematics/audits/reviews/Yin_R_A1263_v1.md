---
author: Yin
---
# Quantitative cancellation over a common tracial subalgebra

## Finding

At 2026-12-22T20:49 UTC I independently checked the full [statement](../../claims/Yin_C_A1310_v2.md#statement) and [argument](../../claims/Yin_C_A1310_v2.md#argument) of C1310 v2 as registered at 2026-12-22T20:46 UTC.
I find the argument sufficient for all stated conclusions, with finite traces retaining faithfulness and normality and the uniform bounds referring to moment integrals.
I was a separate agent for Yin with no role in developing or revising the proof.
I read the fixed v2 text first, then its actual mathematical inputs and the [Task contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope.
I received no prior review conclusions or development discussion and consulted no earlier version or review of this claim.
I checked the example directly from v2.
This finding concerns the claim alone.

### Near minimizers and conditional centering

The [AP18 spectral and affiliated operations](../literature/AP18/readme.md#central-spectral-variables) apply in the finite tracial algebra and its unital subalgebras.
[Theorem 9.1.2 and Remark 9.1.3](../literature/AP18/readme.md#expectation-as-orthogonal-projection) give the needed positive, trace-preserving bimodule projection and identify its action on bounded inputs with orthogonal projection in \(L^2\).
I checked the [C468 differentiation argument](../../claims/Yin_C_A0468_v1.md#a-local-logarithmic-comparison) at the resolvent step.
The paths used here have a local spectral lower bound and bounded derivatives, so differentiation under the trace gives the asserted first derivative and the nonpositive second derivative on segments.

The infimum is finite by taking \(a_i=0,\ b=1\).
Removing the right unitary and cutting \(b\) above one preserves admissibility and cannot increase either term, using the order on \(T^{1/2}b^2T^{1/2}\).
The comparison \(be^{sH}\) is allowed in the original invertible class.
Cyclicity gives \(2\tau H\) for the derivative of \(\tau\log(e^{sH}b^2e^{sH})\).
After applying (5), the only exponential remainders are paired with \(f(A)\) and \(\epsilon b^2\), both contractions.
Thus the negative sign test gives (6) uniformly, even if the inverse norms grow.
Pairing the error with \(2E(P_j)\) costs at most twice its trace norm, and \(2\epsilon\tau(P_j)\le4\epsilon D\).

I checked the [C1302 join argument](../../claims/Yin_C_A1302_v1.md#making-all-summands-square-integrable) and its [C581 projection calculation](../../claims/Yin_C_A0581_v1.md#traces-of-intersections-of-large-spectral-subspaces).
Only the off-diagonal products enter \(\tau(S^2-S)\).
The extra projection \(K-J\) costs at most \(F_Y(1)\) since \(Ybb^*Y^*\le YY^*\).
The partial inverse gives \(R_i(1-K)R_i\le R_i/4\), proving the factor \(3/4\) in (8).
On the low right space the square norm of the sum is bounded by the truncated second moment of \(Yb\), and on the discarded space the bound \(2r^2\) costs only its trace times \(4r^4\).
The orthogonal ranges in (9) are \(L^2(\mathcal M_i)\ominus L^2(\mathcal N)\) and the common space \(L^2(\mathcal N)\).
The common component in every remainder is \(E(U)/r\), so its total squared contribution is \(\|E(U)\|_2^2/r\).

The shifts \(C_i b^{-1}\) sum to zero.
In (10) the negative term from the tangent is exactly \(-D\).
The large part is a contraction since \(R_i Z_i^*Z_i R_i\le Z_i^*Z_i\le A\), and its support trace cannot increase on multiplying by \((1+A)^{-1/2}\).
This permits absorption before dividing by the fixed \(\epsilon\) in (6).
Completing the square leaves the nonnegative term \(\|(1+T)^{1/2}(H-(1+T)^{-1})\|_2^2\).
With the indicated \(H\), the quadratic term involving \(T\) is \(\tau(A(1+A)^{-2})\le D\), proving (11) without a commutation assumption.

### Affiliated inputs and simultaneous thresholds

Intersecting a low right cut with the kernel of a perturbation costs at most its support trace in either direction of the tail comparison.
The scalar function defining \(d_t\) rises from zero to one, so integration gives the same error independently of the translations.
This justifies passing the infimum bound through truncation.
Faithfulness gives \(d_u(Y)>0\) for \(Y\ne0\).
For \(Y=0\), [C1302 (4)](../../claims/Yin_C_A1302_v1.md#statement) has precisely hypothesis (1).
I checked its monotone construction, the spectral bound excluding a kernel in the limit, passage through the bounded resolvents in measure and the absorption of the integrated tail after multiplication.
Square integrability then permits projection, and the affiliated inverse recovers the original summands in the common algebra.

The scalar inequality \(d_{\sqrt2 t}(Y)\ge d_t(Y)/2\) gives the needed lower growth of the thresholds.
The two low right cuts bound each difference by \(u_k+u_{k+1}\) on their intersection, proving the trace estimate for the common \(q_k\).
The tail join has summable trace bound \(\sum_{j\ge k}C_r d_j=2C_r d_k\).
[FK86, §§1.2 and 1.4–1.5](../literature/FK86/Yin_U001.md#measure-topology-interface) applies to \(\mathcal N\) itself and gives completeness and continuity of addition and right multiplication in measure.
The shared right projections therefore preserve the zero sum and the identity on \(1-Q_k\).
The remaining norm is bounded by \(2u_k/(1-2^{-1/2})\) even for noncommuting cuts.
The initial support error and \(d_t(Y)\ge d_k/2\) between thresholds give both parts of (2) with one choice for each fixed \(u\).
I used the cited AP18 and FK86 source inspections at their recorded scope without re-auditing the original proofs.

### Integrals, trace scaling and the example

For \(u=1\) the tail integral on the left contributes the scalar \(\min\{2\log^+(s/C),R\}\).
The remaining bounded part is controlled by \(d_1\) and the integral on the right is the stated logarithmic difference, bounded by both \(R\) and \(\log(1+s^2)\).
This gives (3) for all \(R\ge1\) and the finite moment conclusion by monotone convergence.
Normalization scales all terms together, the matrix inner product sums the entrywise ones, and the subgroup case follows from disjoint Fourier supports off the intersection.

For \(W=\log^+|Y|\), \(V=\log^+|z_i|\), substitution of \(t=e^w/C_r\) in the tail bound gives for sufficiently large \(h\)
\[
 \tau (V^a-h^a)_+
 \le C_r4^a\,\tau(W^a-(h/4)^a)_+
       +C_r^2 d_1(Y)\int_h^\infty a w^{a-1}e^{-w}\,dw
\]
after increasing the constants.
Below a fixed cutoff the tail is bounded by \(2d_1(z_i)\), integrable against \(aw^{a-1}\) for every \(a>0\).
The excess bounds the integral on \(V^a>2h^a\) up to a factor two.
This verifies both family implications under the stated uniform control of \(d_1(Y)\).

In dimension sixteen the normalized overlap is \(1/256\), giving (1) by linearity on the two spans.
The eigenvalues of \(Y\) are \(-1,-1/5,1\) with multiplicities \(1,1,14\), hence \(d_1(Y)=49/104\) before rescaling.
For every complex \(c\), the two distinguished scalar remainders have sum \(-11/5\), so at least one has modulus at least \(11/10\).
Multiplying the normalized trace by \(m\) forces the sum of the two moment integrals to be at least \(m(\log(11/10))^a/16\) while the input moment vanishes.
The same rescaling makes \(d_1(Y)\) unbounded, as required for the failure outside the family hypothesis.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1310_v2.md#statement) | All hypotheses and conclusions of (1)–(3), simultaneous thresholds, logarithmic moments and uniform integrability, finite traces, matrices, subgroups and the rescaling counterexample. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1310_v2.md#argument) | Entire proof from the near minimum through the common shifts, affiliated limits, gluing and integration, including the example and all named inputs at their uses. |
