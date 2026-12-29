---
author: Yin
---

# Independent review of rank recovery and logarithmic volume in C2460

## Finding

At 2026-12-29T21:24 UTC an isolated Codex reviewer for Yin found the full statement of C2460 v1 proved by its argument through the initial decision, Git blob `dba15b662fc771e86743c952aaffce9f4421b20a`.
The reviewer had no role in developing the proof and read the proposal and its mathematical inputs without proposer discussion, defenses or prior findings on the proposal.
This checks the intermediate result only.
The [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) still asks for conclusions beyond these hypotheses.

### Boundary and rank

For \(j\ge1\) the inverse coordinate change in the delay argument is \(y_i=Qx_i+(I-Q)x_{i+1}\) for \(0\le i<j\), with \(v=Qx_j\).
It preserves the norm because \(x_0=Qx_0\).
The unused term has zero output through degree \(j\), so each step preserves the positive singular distribution of the restricted row.
Each finite iteration is bounded analytic with the same boundary law by right unitarity.
The trace calculation of C512 with \(\epsilon=1/t\) gives the submean inequality for \(\Phi\) after adding the constant from the input trace.
Boundedness at fixed \(t\) permits passage to the boundary, and division by \(\log t\) gives the rank inequality in the limit.
The shift includes the previous image, and the dimensions of consecutive kernels telescope.

For each fixed \(0<s<1\), invertible degree scalings preserve section rank even for rectangular maps.
The cyclic replacement of a degree \(d\) polynomial affects at most \(d\) input and \(d\) output positions, giving the smaller of the two dimension bounds, also when \(n\le d\).
Intersecting either upper spectral subspace with the kernel of the difference bounds the change in its count by the rank of the difference.
After division by \(n\) the error vanishes.
Absolute norm summability at \(s\) gives uniform approximation in the sections and on the circle.
Positive mass on \((0,\infty)\) is lower semicontinuous under both weak limits, first in section length and then as \(s\uparrow1\) by bounded moment convergence.
Thus \(r(A)\le\liminf_n r(W_n)/n=\lim_j r_j\le r(A)\).
For polynomials the common boundary moments extend to every root of unity, so the same rank estimate bounds the total deficit.
Counting each jump at \(i\) in the \(i\) preceding deficits gives (3).
The square output construction in C1514 serves as a comparison only.

### The two decompositions

For \(j\ge1\) the first projection has kernel \(zK_{j-1}\) on \(K_j\).
Solvability on \(E_j\) is understood on affiliated columns as stipulated in (4), with no surjectivity assertion on Hilbert space vectors.
Two lifts differ in \(zJ_{j-1}\), which contributes only to \(R_{j-1}\).
Splitting \(J_j=zJ_{j-1}\oplus V_j\) and removing \(zK_j\) leaves exactly the domain on which \(F_j\) has diagonal blocks \(C_{j-1}\) on its supports and \(P_j\).
Both are affiliated isomorphisms.
Equation (9) then gives full range support for \(M_j\) and sends the remaining kernel \(V_{j+1}\) by \(F_j\) onto \(0\oplus\ker M_j\).
The restriction there is first projection, identifying that second component with \(E_{j+1}\).

The base case has \(M_0=C_0\) and \(P_1=I\) on \(K_1\).
Finite tails for \(C_{j-1}\) and \(P_j\) put \(F_j\) and its inverse in the logarithmic ring by the first triangular form.
In the kernel splitting the inverse maps the corresponding kernel back, so its diagonal compressions invert \(P_{j+1}\) and \(D_j\).
They retain finite positive logarithmic tails.
On the complements the active part of \(C_j\) factors as \(D_j\) followed by the identity summed with the active part of \(M_j\).
Multiplication by \(D_j\) and by its inverse thus gives both directions of the finiteness assertion.
The two diagonal sums give (5) with the contractive projection on the left.
This uses C675's polar identifications and the shear calculation with the inherited trace, including zero corners.
The explicit tail assumptions supply the integrability used there.

At fixed \(t>1\), take the limsup of the lower bounds \(r_j\log t+2\sum_{i\le j}\mathcal P(M_i)\) before subtracting \(r(A)\log t\).
The remaining integrand on positive singular values decreases to \(2\log x\) with a uniform upper bound.
The same subtraction at equal rank works directly with \(C_k\), allowing the logarithm to be \(-\infty\).
For a polynomial the sum of \((1+j)r(M_j)\) is finite by (3), giving the stated sufficient estimate and divergence alternative.

### Prices and weights

Under C2356 (1), relative inverses keep the restricted supports in the regular closure.
Applying (4) of C2356 to the row on \(K_j\oplus U\) and the free coordinate projection on \(K_{j+1}\) gives finite lower bounds for both bounded maps.
The heights of \(K_{j+1}\) cancel, as do those of \(K_j\) and \(zK_j\) by zero padding.
Only the charge for \(T_j\) remains, proving (7).

Stationarity gives the expected summed trace of C512.
The finite sum of absolute coefficients bounds the disk family even with unbounded integer marks, and rootwise domination gives radial trace \(L^2\) convergence.
Closed walks cancel phases in every Gram moment at every cyclic frequency.
For each edge the exceptional input projection has trace \(\mathbb E\min(n,b_e)\) on the \(n\) copies.
Rank subadditivity and monotone convergence give (8), allowing an infinite bound.
In the example, projecting \((0,u)\) onto \((-a,1)\) gives multiplier \(u/(1+a^2)\).
Its logarithm cancels \(\log(1+a^2)\), and the two unit rank increments exhaust the input before \(D\) enters.

The cited source unit identifies the needed logarithmic ring and multiplicativity in HS07, Propositions 2.5–2.6, author edition p. 7.
The reviewer accepted these at the recorded scope and checked their applicability after corner normalization.
The review found no missing substantive source input and did not re-audit the original external proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2460 statement](../../claims/Yin_C_A2460_v1.md#statement) | All hypotheses and conclusions (1)–(8), finiteness alternatives, prices, stationary weights and example. |
| [Finding](#finding) | [C2460 argument](../../claims/Yin_C_A2460_v1.md#argument) | Whole proof including both rank limits, the two decompositions in and after (9), tail equivalence, height cancellation and cyclic comparison. |
| [Finding](#finding) | [C512](../../claims/Yin_C_A0512_v1.md#decision-reviewed-matching-bounds) | Covariant tracial fields, closed walks, regularized subharmonicity and continuity on bounded sets. |
| [Finding](#finding) | [C675](../../claims/Yin_C_A0675_v1.md#decision-reviewed-formal-compression) | Polar identifications on supports and triangular additivity with explicit tail control. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring, inversion on supports and multiplicativity under finite corner normalization. |
| [Finding](#finding) | [C2356](../../claims/Yin_C_A2356_v1.md#decision-reviewed-iterated-cost) | Price assumptions (1), existence of the height and both uses of (4) on regular subspaces. |
| [Finding](#finding) | [C1514](../../claims/Yin_C_A1514_v1.md#decision-reviewed-substitution-sections) | Output delays and square polynomial section rank as supporting comparison only. |
