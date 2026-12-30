---
author: Yin
---

# Full and restricted determinant changes for the free trinomial

## Finding

At 2026-12-30T06:24 UTC I independently checked the entire statement and argument of the uncommitted 30 December version of [C2514 v1](../../claims/Yin_C_A2514_v1.md#statement) for Yin.
I worked as an isolated review agent outside proof development, reading the fixed claim followed by the mathematical inputs used below, without proposer discussion or prior review findings.
The proof establishes all the stated conclusions, including uniformity in the finite set of centers.

### The tree calculation and the rational spaces

Inverting both generators in the [tree calculation](../../claims/Yin_C_A2170_v2.md#carry-floor-exact-kesten-mckay-tree-evaluation-on-f_2-and-c1114-torsion-blindness) gives \(X=(s_1+s_2+s_3)s_1\), so \(XX^*\) is the square of the adjacency on the even vertices.
The root equation \((iy-3w)G_{iy}(0)=1\) and the decaying root of \(2w^2-iyw+1=0\) give (1) by taking the negative imaginary part divided by \(y=\sqrt t\).
In particular \(tg(t)\to0\) excludes a kernel projection of positive trace, and the polar decomposition then gives injectivity on both sides.
I checked the integral in C2170 by \(y=\sqrt8\sinh u\), which gives \(2\log R-\log(4/3)+o(1)\) up to \(R\).
The integrand is bounded at zero, so the trace logarithm has the stated finite limit and equals twice the omitted-zero logarithm of \(X\).
The expansion \(g(t)=\sqrt2/(3\sqrt t)+O(1)\) yields (2).
For \(s=1+c\), differentiating the negative trace logarithm gives \(g(1/s)/s^2\), and \(s(H+1)-M(c)=c\) gives the formula with \(\psi\).
Only the pencil notation comes from L169.

The leading sphere of \(H^j\delta_e\) has coefficient one, and squaring the adjacency before truncation retains the outward contribution even at the last sphere.
The trailing determinants satisfy the stated recurrence, and taking their ratio gives (3), including \(D_1(t)=3+t\).
In (4) the denominator lies between one and two, and energy orthogonality identifies the relative squared residual with \(1-g_n/g\).
The normal equations are rational for rational \(t\), and right translation preserves the energy norm.
Enlargement preserves the upper error estimate, and at \(t_k\) the translated approximants at \(t_k\) alone suffice for the capture hypothesis.
For (5), \(n_k\theta(u)\ge k+1\) on the whole indicated interval, so \(2e^{-2(k+1)}<1/2\) suffices also at \(k=0\).
The lower error bound concerns the one-center spaces.
Factoring \(e^{n\theta}\) in (3) gives the error term in (6), and \(\theta(t)/\theta(t/2)\to\sqrt2\) gives the first asymptotic there.
The second follows from \(g(t/2)/g(t)\to\sqrt2\) with relative error \(O(\sqrt t)\) and (4).
The normalized full change is summable along (5), whereas the normalized log determinant tends to \(\log 2\).
The nonnegative off-identity coefficients of the sphere autocorrelations include a strictly positive one for \(n>1\), which right translation leaves unchanged.
Thus these blocks alone fail the tight frame identity in C1203.

### The estimate for arbitrary overlap

With \(N=|F|\), the isometry onto \(B\) identifies the captured sum with \(\operatorname{Tr}(\pi_B Q)\ge\eta N\).
At distance \(2j\) one endpoint has at least \(j\) steps of ascent, so for each of the \(2j+1\) path types the shorter descending part permits at most \((3/2)2^j\) choices from the determined turning vertex.
This also bounds the diagonal term, and \((3/2)\sum_{j\ge0}(2j+1)2^{-j}=9\) proves (8).
For \(L=64/\eta^2\), (1) gives \(g(Lt)/g(t)\le L^{-1/2}\).
Splitting each \(b_f\) at \(Lt\) and squaring costs at most \(4N/\sqrt L=\eta N/2\) in the tail, leaving \(\operatorname{Tr}(\pi\pi_B\pi Q)\ge\eta N/4\).
The positive contraction \(\pi\pi_B\pi\) has squared Hilbert–Schmidt norm at most \(\operatorname{Tr}(\pi_B\pi)\), so (8) gives \(\operatorname{Tr}(\pi_B\pi)\ge\eta^2 N/144\).
Pulling \(tA_t^{-1}\) back by the isometry gives \(tA_t[W]^{-1}\), and on the low spectral subspace \(tA_t^{-1}\ge1/(1+L)\).
The scalar lower bound for the negative logarithm therefore yields exactly (7) for all \(t>0\), without a coordinate containment hypothesis.

### Refinement, index and coordinate subtraction

In (9) the factor multiplying \(2^{n-1}\) increases weakly with \(n\), with limit value \(3\) at \(u=0\) for each fixed \(n\).
The Schur complement for new directions is bounded above by \(K-1/2\) when \(0\le u\le1/2\), giving the sign and constant in (10).
If the spanning tree has \(l\) leaves and \(N>1\), at most \(\min(l-2,N-l)\) centers have degree three.
At each new degree the endpoints in the unused branches isolate at least \(N/2\) columns modulo lower powers, also for a singleton.
This proves (11) and the additive cost formula follows by subtraction.
Over each prime field the two shifts in \(X^*\) lower height, so \(X^*\) preserves the top nonzero layer of any nonzero finitely supported column.
Taking a prime divisor of a putative least denominator greater than one would contradict this injectivity after clearing denominators.
Rational solvability follows from the finite rational column system.
Comparing a lattice basis and its image thus gives index one and the reciprocal determinant in [C1894 (3)](../../claims/Yin_C_A1894_v1.md#a-necessary-cost-for-a-family-of-translates).
The comparison uses its right side alone and assumes no frame deficit.

Under coordinate containment the rectangular determinant identity gives (12), with the matrix inside its logarithm bounded below by \(I_F/2\).
For each unit eigenvector of \(G_{t,W}\), energy projection bounds its eigenvalue by the quadratic form of \(A_t^{-1}\) at that vector.
Scalar monotonicity and Jensen then bound the sum by the trace on \(F\) of the compression of \(\log A_t-\log A_{t/2}\), equal to \(N\delta(t)\).
The opposite bound uses the captured sum, and \(\delta(t)\le t g(t)\) gives the required lower bound in units of \(\delta(t)\).
Along the segment of compressed inverses the derivative is nonnegative and at most \(u/N\) times the trace of the increment.
Each diagonal increment is at most \(g(u)-g_n(u)\) under the containment in (14), giving the uniform summable bound.
By (2), (7) and (13) the discarded full change per translate still has a positive lower bound for small \(t\) at fixed \(\eta\).

### Sources and limits

I found no missing substantive source for these deductions.
At \(s=2^k\), \(k\ge0\), both scaled forms on an integral basis have positive integer determinants, with equal basis and scaling factors in the ratio.
The [prime weight argument](../../claims/Yin_C_A1203_v1.md#computing-the-prime-weights) counts a diagonal valuation \(b\) once for each \(1\le a\le b\), so the signed differences weighted by \(\log p\) give (12) after division by \(N\) independently of tightness.
The fixed-radius comparison in E6 supplies no uniform control over the growing supports.
The review covers the cited interfaces only and makes no finding on an independent arithmetic bound across scales, other cancellation arguments or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2514 v1 statement](../../claims/Yin_C_A2514_v1.md#statement) | All hypotheses and conclusions for the free trinomial, both determinant changes, approximation, refinement and index. |
| [Finding](#finding) | [C2514 v1 argument](../../claims/Yin_C_A2514_v1.md#argument) | Whole proof through (14), the integral interpretation and the limits of the comparisons. |
| [Finding](#finding) | [L169 v1 Proposition 1](../../ledger/Yin_L_A0169_v1.md#subordination-collapse-to-g) | Definition of the pencil only. |
| [Finding](#finding) | [C2170 v2](../../claims/Yin_C_A2170_v2.md#decision-reviewed-markov-wreath-profiles) | Definition of the resolvent trace, the radial tree computation and its trace logarithm after inversion of both generators. |
| [Finding](#finding) | [C1203 v1](../../claims/Yin_C_A1203_v1.md#decision-reviewed-integral-frames) | Omitted-zero normalization, condition (5) and the prime valuation identity for nonsingular integral matrices. |
| [Finding](#finding) | [C1894 v1](../../claims/Yin_C_A1894_v1.md#decision-reviewed-translated-frames) | Comparison with (1) and the dimension and discriminant terms on the right of (3) for one row. |
| [Finding](#finding) | [E6 v1](../../claims/Yin_C_E0006_v1.md#marked-and-uniform-observations) | Fixed word radius in the comparison of Gram pairings and losses. |
