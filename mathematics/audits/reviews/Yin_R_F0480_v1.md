---
author: Yin
---

# Independent review of the additive resolvent and its limiting potential

## Finding

At 2026-12-15T23:18 UTC a separate Codex reviewer for Yin checked the full statement and argument of [Yin_C_F0476_v1](../../claims/Yin_C_F0476_v1.md#statement) at its [candidate decision](../../claims/Yin_C_F0476_v1.md#decision-gradient-candidate).
The reviewer had no part in developing the proof and formed the finding from the candidate, its necessary inputs, the Task and applicable rules without prior review conclusions, development dialogue or proposer defenses.
The finite estimates, comparison of arrays and conditional conclusions for the limiting operator all hold as stated.
This is an intermediate result for F0012 v4.
The existence of the stipulated singular limits and the Brown potential identity almost everywhere remain hypotheses here.

### Conditional equation

The variation of \(L_{n,\eta}\) in direction \(h\in\mathbb C\) is \(-\operatorname{Re}(\overline h q_n)\).
Multiplying the resolvent numerator \(\mathcal H(M)+i\eta I\) by the inverse of \(\mathcal H(M)^2+\eta^2 I\) puts \(M(M^*M+\eta^2 I)^{-1}\) in the upper right.
The singular values give equal diagonal traces and differentiation in height gives \(\alpha_n\).
Conditioning on the deformation at the given size preserves the independence of the strict upper entries.
There are at most \(gn\) independent row blocks, each changing a channel trace by at most \(4(2/\eta)/n\) by rank and norm.
Bounded differences therefore gives the claimed tails and, by integration, the conditional mean error.
For \(\eta,\eta'\ge a>0\) the resolvent variation is bounded by \(a^{-2}(|z-z'|+|\eta-\eta'|)\), also after partial trace and conditional averaging.
Summability on a countable dense set and finite nets give a single event of local uniformity for each allowed coupling.

The centered linear term with the entry removed vanishes.
The resolvent identity leaves the negative quadratic term in the candidate.
The bound \(\|R-R^{(e)}\|\le\min(2/a,|w|/a^2)\) and rank at most four give the first replacement error in normalized trace.
The same independent copy must occur twice in the quadratic term.
Its second absolute moment \(1/n\) factors out of both errors when restoring the original resolvents.
For \(0<\delta<1\), the two summed errors are bounded, up to a constant depending on \(a\) and the test norm, by
\[
 \frac{n-1}{2n}\sum_{j=1}^g\bigl(\delta+\Lambda^{\rm off}_{j,n}(\delta)\bigr)
             +O(g n^{-1/2}).
\]
First let \(n\) tend to infinity and then \(\delta\) to zero.
No third moment or rate of tail decay is required.

Opposite orientations of an edge give the diagonal contribution \(\mathcal S(G)-\mathcal S(R_{pp})/n\).
Equal orientations use \(\mathbb E w^2\) and its conjugate in the two directions.
The Hilbert–Schmidt norm of the off-diagonal block at \(p,l\) is at most \(\|R_{lp}\|_{\rm HS}/n\) since \(\sum_j|c_j|^2=1\).
Summing squares gives a bound \(\sqrt{2n}/(an)\) on the full off-diagonal Hilbert–Schmidt norm.
The missing diagonal term costs at most \(1/(an)\) in operator norm and \(\mathcal S\) has norm at most one.
Thus concentration allows substitution of \(G_0\) in the expected trace.
In particular \((C_j G_0 C_j)_{12}=c_j^2\overline q\), so the shifted point is \(z+\rho\overline q\) and the height is \(\eta+\alpha\).
The test consisting of the channel matrix unit times \(R_0\) in that order is fixed conditionally and bounded by \(1/a\).
The sign in \(R-R_0=-R_0(\mathcal W+I_n\otimes\mathcal S(G_0))R\) gives (3) uniformly in the frozen matrix and \(z\) for \(\eta\ge a\).

### Contraction and comparison

The imaginary part identity for \(R_0\) and equality of the two singular traces give \(\theta=(\alpha+o(1))/(\eta+\alpha)\).
Since \(\alpha\le1/\eta\), the upper bound \(1/(1+\eta^2)+o(1)\) stays strictly below one for \(\eta\ge a\) and large \(n\).
Testing against unit channel vectors produces squared norms \(n\theta,n\theta'\) in the two site sums, exactly canceling the partial trace normalization after Cauchy–Schwarz.
Testing against the identity instead gives \(\|G_0\|^2\le\theta+o(1)\).
This proves the first bound after concentration and gives \(\alpha_n\le1+o(1)\), sufficient for the closed singular interval at height \(r\).

Each difference of the relevant two by two matrices has the form \(itI+H\) with \(t\) real and \(H\) Hermitian with zero diagonal.
Its squared norm is \(t^2+|H_{12}|^2\).
The two squared norms therefore have the same \((\Delta\alpha)^2\) term and the right side uses \(|\Delta z+\rho\overline{\Delta q}|^2\).
All factors are bounded on compact parameter sets at positive heights, so squaring preserves the vanishing error.
The cross term in \(|\beta\Delta q-\rho\overline{\Delta z}|^2\) is \(-2\beta\operatorname{Re}(\rho\overline{\Delta q}\,\overline{\Delta z})\).
This verifies the second bound of (1) even for complex \(\rho\), with equality in the leading terms when \(\beta=0\).

For the two arrays the conditional estimates hold separately on a common event.
Inserting the first deformation into the second frozen resolvent doubles the rank error under Hermitization and preserves the norm error.
Hence the partial trace changes by \(o(1)\), as does \(\theta'\) by division of its imaginary trace by the unchanged height.
With \(\Delta z=0\), the second square root is at most the first even for \(|\rho|=1\).
The strict factor at positive heights proves comparison without conditioning on the two deformations jointly.

### Limits and density

For \(P=1_{[0,t]}(|x-z|)\) and \(Q=1_{[0,t+|z-z'|]}(|x-z'|)\), polar decomposition of \(QP\) gives \(\tau(P\wedge(1-Q))\ge\tau(P)-\tau(Q)\).
The meet vanishes since the first subspace lies in the common domain and the second requires a strictly larger norm than the triangle inequality permits.
Both directions give the quantile bound, including atoms.
Bounded Lipschitz tests thus extend convergence on the dense set of good points to all points of the plane on the same path.
The bounded height kernel passes to these limits and gives \(\sigma_z([0,r])\le2r\).
This controls the negative logarithm by integration, while translation of quantiles preserves the finite positive logarithm.
Tonelli in height gives \(0\le L_\eta-U\le\eta\).

Above the singular cutoff \(K\), the excess regularized logarithm has derivative at most \(1/K\) and vanishes below the cutoff.
Quantile coupling therefore bounds its contribution to each spatial difference by \(|z-z'|/K\), with no positive log tail assumption on the matrices.
Segment integration of the finite gradient bound and the height estimate yield both Lipschitz assertions.
The circular logarithmic mean is obtained by factoring out the larger radius and averaging the power series of the remaining logarithm, with the equal-radius case following by integrable logarithmic domination near the contact angle.
The negative part has disk integral at most \(\pi/2\) for each source point, and the positive part on a fixed disk is controlled by the positive log moment.
The disk averages therefore decrease to the Brown potential as the radius decreases to zero, by the circular formula and monotone convergence after subtraction from an integrable upper bound.
Continuity of \(U\) upgrades agreement to every point.
The right increment of the circular mean includes the entire closed disk at radius \(r\), giving \(\mu(\overline D(z,r))\le r\).

Each diagonal choice fixes a positive height and a compact disk before taking the matrix size large.
The finite gradient bound and finite nets justify the uniform approximation of centered potentials.
For \(\beta>0\), the modulus with additive error \(1/(j\beta)\) makes the gradients uniformly Cauchy on compact sets along a subsequence converging on a countable dense set.
Segment integration identifies the continuous limit with \(\nabla U\).
The minus sign of the finite gradient yields the plus sign in (2), and \((1+|\rho|)/\beta=1/(1-|\rho|)\).
The real matrix of \(z\mapsto\rho\overline z\) has trace zero.
The two diagonal difference quotients of the corrected field each have upper bound one, giving \(\beta\Delta U\le2\,d^2z\) distributionally.
The logarithmic kernel has outward flux \(2\pi\) on every centered circle and is harmonic away from its pole, so integration against \(\mu\) gives \(\Delta U=2\pi\mu\).
This proves the stated density constant.

### Sources and scope

The [bounded differences source record](../../claims/Yin_C_F0186_v4.md#source-scope) identifies Warnke, arXiv:1212.5796v1, Theorem 1, p. 2.
Its independent-block hypothesis and deterministic oscillation bounds hold conditionally here.
I used that recorded statement without a new inspection of the original proof.
The projection estimate was checked directly.
The [BYZ24 record](../literature/BYZ24/readme.md) supports the contextual comparison at circular variance one by Theorem 7.10 in arXiv:2209.11823v3, pp. 42–43.
No free density theorem enters the argument.
I found no outstanding source issue for these uses.
The review gives no estimate uniform down to zero height at finite size and no Task completion finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Finite statement](../../claims/Yin_C_F0476_v1.md#statement) | All hypotheses, derivatives, estimates (1), closed singular intervals and two-array comparison. |
| [Finding](#finding) | [Limit statement](../../claims/Yin_C_F0476_v1.md#limit) | Conditional hypotheses, potential identity, global regularity, mass bound and (2). |
| [Finding](#finding) | [Conditional equation](../../claims/Yin_C_F0476_v1.md#proof) | Hermitization, row bounds, concentration, parameter uniformity and shifted inverse. |
| [Finding](#finding) | [Variance calculation](../../claims/Yin_C_F0476_v1.md#expansion) | Resolvent replacement, averaged tails, both orientations, matrix errors and (3). |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_F0476_v1.md#contraction) | Partial trace contraction, complex cross term, degeneracy and both perturbation tests. |
| [Finding](#finding) | [Limit argument](../../claims/Yin_C_F0476_v1.md#heights) | Quantiles, centered differences, smoothing, disk and circle means. |
| [Finding](#finding) | [Gradient limit](../../claims/Yin_C_F0476_v1.md#density) | Diagonal selection, gradient identification and distributional bound. |
| [Finding](#finding) | [Noise conventions](../../claims/Yin_C_F0475_v1.md#statement) | Fixed normalized coefficients, independent strict uppers and independent deformation only. |
| [Finding](#finding) | [Triangular model](../../tasks/Yin_T_F0013_v2.md#input-model) | Scaling and normalization of the averaged off-diagonal Lindeberg tails. |
| [Finding](#finding) | [Row grouping](../../claims/Yin_C_F0186_v4.md#row-concentration) | Independent row blocks and summability under arbitrary couplings. |
| [Finding](#finding) | [Bounded differences](../../claims/Yin_C_F0186_v4.md#source-scope) | Recorded theorem statement and applicability to the channel traces. |
| [Finding](#finding) | [Projection comparison](../../claims/Yin_C_F0461_v1.md#proof) | Trace inequality for spectral subspaces in the affiliated setting. |
| [Finding](#finding) | [Circular density](../literature/BYZ24/readme.md) | Theorem 7.10 at unit variance for context only. |
| [Finding](#finding) | [F0012 v4](../../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Scope of the potential question only. |
