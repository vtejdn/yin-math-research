---
author: Yin
---

# Independent review of the flag formula for truncated nullities

## Finding

At 2026-12-20T07:09 UTC a separate agent for Yin independently checked the full statement and argument of [C889 v1](../../claims/Yin_C_A0889_v1.md#decision-initial) registered at 2026-12-20T07:06 UTC.
The reviewer had no part in proof development and received the fixed claim, its mathematical inputs, the applicable rules and the [Task contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
This initial review used no development discussion, author defense or prior review finding.
The mathematical conclusion holds at the stated affine scope.

### Formal commutators

For the Brownian products the decreasing simplex estimate in [C887](../../claims/Yin_C_A0887_v1.md#an-entire-product-limit) bounds every unscaled consecutive subproduct minus the identity by the same \(O(|z|)\).
Both right actions in \(\mathcal T_N\) are complex linear in the corresponding multiplier.
Thus \(zD_N\) is holomorphic and uniformly bounded on a common smaller disk by the Neumann expansion.
Cauchy bounds and compactness of the product of the coefficient balls give one subnet converging in the weak operator topology at all Taylor orders simultaneously.
In each coefficient of the commutator the other factor converges in norm, so each finite sum passes to the limit with right side \(zP_\Omega\).
The [angular integral operator](../../claims/Yin_C_A0887_v1.md#angular-variables-and-the-initial-marks) equals the identity at zero and likewise has a holomorphic inverse nearby.
The circle commutator has the required positive vacuum sign.

In the terminal decomposition, multiplication from the distinguished factor cannot cancel a whole nonempty prefix ending elsewhere.
Other factors act on the prefix alone, including transitions to or from the empty prefix.
Consequently the sole surviving commutator acts at the global vacuum.
Traciality gives \(P_\Omega v_i\rho(v_i^*)=P_\Omega\) without any commutation hypothesis on the marks.
Right creation already commutes with the initial factor in the additive case and the scalar \(z\) comes from the increment.

### The extremum and the flag

Faithfulness identifies \(e=s(E(K))\) as the least scalar projection carrying the kernel.
The scalar kernel of \((I-e)Z\) carries \(K\), hence contains \(e\).
This gives \(Ze=eZe\), sufficient for every positive shift power in the dual and in the competing series.
No invariance under the adjoint shift is used.
The loss in (6) is the sum
\[
  \mathrm t(K)-\mathrm t(K\wedge f)
       +\operatorname{rk}H_f-\operatorname{rk}(Tf).
\]
Both differences are nonnegative by restriction and the asserted range inclusion, which uses only finitely many coefficients.
Normal trace-preserving inclusion preserves the original range dimensions.

For the three minimizing paths, \(D_i(Z)K\) lands in \(e\), giving the two zero products in (7).
The middle rank-one vacuum projection separates the two outside compressions.
Passing from \(E(C)(Z\otimes A_i)E(K)=0\) to supports is valid since \(C\le s(E(C))\otimes I\).
This kills all shifted terms on \(e\) and then the original block by \(CTe=0\).
Thus the closed ranges coincide and both losses vanish at \(e\).
Every maximizer carries \(K\) by the first loss, so \(e\) is least.

Rotation and its inverse preserve the objective by simultaneous input and output conjugation and scalar phases on the shifted blocks.
They therefore fix the least maximizer even though the kernel itself need not be rotation invariant.
Distinct level characters force diagonal blocks, increasing by forward invariance.
At level \(j\), subtracting the marked summands from \(Bp_{j-1}\) recovers \(A_0p_{j-1}\).
The orthogonal decomposition into \(F(p_{j-1})\) and the closed projected image of \(B(p_j-p_{j-1})\) yields precisely (1) and (2) with the summed trace.

### Order and sharpness

The scalar free Haar calculation gives the integer \(\beta\).
The injective projections between successive column kernels in [C886](../../claims/Yin_C_A0886_v1.md#right-division-of-the-regularized-column) give decreasing increments.
An increment below \(\beta\) would eventually violate the constant flag bound.
If \(d_l>\beta\), deleting a repetition would lose at most \(\beta\), and deleting the first space loses at most \(c(0,p_0)\) because the next output can only shrink.
Thus \(\dim p_0\ge\beta+1\), also for \(l=1\), and strict growth gives \(l\le R\).
The first contribution is at most \(\dim p_0\) and each later one at most the dimension gain plus \(\beta\).
This gives the bound \(R\) on total excess, while at most \(R\) positive excesses bounded by \(d_1-\beta\) give the other upper bound.
The first excess gives the lower bound.
For \(R=0\) necessarily \(F(I_n)=0\).
In the triangular example the degree \(R\) coefficient is injective, forcing exactly the first \(\max(0,l-R)\) coefficients of the first input to vanish.
Projection onto that input identifies the kernel with the remaining free coefficients, giving \(\min(l,R)\).

For the logarithmic interpretation in [C888](../../claims/Yin_C_A0888_v1.md#comparing-two-regularizations), the [affine estimate](../../claims/Yin_C_A0884_v1.md#constants-and-estimate) with dual bound \(O(1/h)\) gives error \(O(h^{\alpha/N-1})\) at \(h=|z|\), \(N=2^{n-1}\).
For \(\alpha>N\) the [real slopes](../../claims/Yin_C_A0832_v1.md#all-finite-orders) apply to the norm Taylor expansion.
At \(\alpha=N+1/2\) the [column bounds](../../claims/Yin_C_A0886_v1.md#a-perturbation-estimate-for-full-columns) give an error \(o(|\log h|)\) in the divided logarithm uniformly in angle since the limiting column has no zero atom.
Thus the coefficient is the same supremum in (3) for both analytic paths, with \(\log h=\tfrac12\log t\) in Brownian time.
This check concerns only \(J\) and gives no improved order for the constant term or singular tail estimate.

At length two enlarging the last input adds at most its dimension gain to the output rank.
Taking it full, the extra output beyond the closed image of \(B\) has dimension \(\operatorname{rk}(QF(p))\).
Subtracting \(b_1\) leaves (4), with value \(n-\dim F(I_n)\le\beta\) at the full first input.
Monotonicity and the lower bound on increments justify both stated tests for vanishing further excess.

### Source scope

The [semicircular conventions](../literature/Miy22/Yin_U001.md#mathematical-setting), [Haar deletion sign in the check of Proposition 6.3](../literature/MSY23/Yin_U005.md#msy23-u005) and [Brownian normalization](../literature/Voi99/Yin_U002.md#unitary-free-brownian-motion) match the inputs used here.
The [full Fock construction](../../claims/Yin_C_A0880_v1.md#realizing-a-hilbert-norm) supplies the tracial representation for the interval model.
I found no missing source input at these uses.
The review accepts the recorded foundational results at their inspected scope, without a new audit of the original external proofs.
It establishes no Task completion or priority claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C889 statement](../../claims/Yin_C_A0889_v1.md#statement) | All affine pencils, arbitrary initial unitaries, three attaining paths, all formal competitors, sharp stabilization and the two-step criterion. |
| [Finding](#finding) | [C889 argument](../../claims/Yin_C_A0889_v1.md#argument) | Whole proof including compatibility at all orders, forward invariance, the least maximizer, rotation, dimension estimates and sharpness. |
| [Finding](#finding) | [C887](../../claims/Yin_C_A0887_v1.md#decision-reviewed-analytic-brownian-laws) | Entire models, common disk for the scaled finite product duals, angular inverse and first coefficients. |
| [Finding](#finding) | [C885](../../claims/Yin_C_A0885_v1.md#extending-through-a-free-product) | Terminal action and right correction by the mark, with the preceding Haar circle calculation. |
| [Finding](#finding) | [C883](../../claims/Yin_C_A0883_v1.md#decision-reviewed-largest-tensor-rank) | Least scalar support, vacuum compression, semicircular dual and free Haar rank. |
| [Finding](#finding) | [C886](../../claims/Yin_C_A0886_v1.md#a-finite-construction) | Truncated recurrence, kernel projection injectivity and the divided column for the logarithmic ratio. |
| [Finding](#finding) | [C888](../../claims/Yin_C_A0888_v1.md#a-finite-order-calculation) | Identification of the supremum with the logarithmic coefficient for the two analytic affine paths only. |
