---
author: Yin
---

# Independent exact review of the single-edge cubic and its Fock-space certificate

<a id="single-edge-cubic"></a>
## Finding on the limiting resonances

Review performed on 2026-12-01T20:49 UTC for Yin.
The reviewer worked outside development of the six-channel representation, Fock residual and integer witness and had earlier inspected separate critical-tail results.
This review used the fixed v1, its fixed witness and verifier, and the preceding original-edge identification, without the working draft, developer discussion or a prior finding on this revision.
The displayed coefficient intervals, strict monotonicity of the limiting cubic and exactly two simple, oppositely signed reflected real roots all hold.
This certifies the exponent one for the homogeneous limiting lattice comparison; distances for the actual progressively restored original integer entries remain a separate question.

### Actual edge and six-channel reduction

At the two-channel level the genuine update of \(X\) by \(t vv^{\mathsf T}\) yields a change in \(B\) by \(t(vv^{\mathsf T}Y+Yvv^{\mathsf T})\) and in \(A\) by \(t vv^{\mathsf T}\).
Thus the correct feature order is \((v,0),(Yv,0),(0,v)\) with the fixed exchange of the first two, and a single reflected edge has both endpoints with their physical exchange.
Diagonalizing that exchange in the limiting endpoint scalar blocks gives \(Q(t)=p(t)p(-t)\).
The lower four-channel pivot of \(L\) has inverse blocks equal to the negative exchange and \([ -y,-I;-I,0]\).
Eliminating them adds \(xy+yx+zyz\) to its first physical diagonal and leaves the other physical entries \(I,iI,2+x\).
In the inverse, the first auxiliary coordinate inserts \(y\) on the right or left in the appropriate block and has zero bare pivot diagonal.
Equivalently the \(x\) coefficient in \(L\) has the two entries \((1,3),(3,1)\) and the diagonal \((2,2)\); its physical compression orders these three coordinates as \((1,3,2)\).
This yields exactly the stipulated \(G\).
The block inverse of the two-channel pivot follows by solving for the second physical variable and using \(BRA=I+iR'\).
With \(\|B\|\le16\), \(A\ge0\), \(\|A\|\le4\), the cyclic identity at \(i\) gives \(\|R\|,\|R'\|\le65\) without lower invertibility of \(A\).
The block norm sum for \(K^{-1}\) is at most \(260+65+65+1040<1600\).
Each unit triangular elimination multiplier of the six-channel matrix has norm at most \(1+4\cdot3=13\); hence \(\|L^{-1}\|<300000\).

### Independent integer computation

I ran the fixed verifier and independently read its two witness matrices as data only.
For the second calculation I used six-by-six Gaussian-integer pairs with exact complex multiplication and conjugate transpose, reconstructing \(L_0,A_x,A_y,A_z\) directly from the displayed affine pencil.
I used principal minors for the three coefficients and Sylvester leading minors for the three Hermitian tests, rather than the verifier's doubled real arithmetic, Gershgorin tests and Newton identities.
In particular, writing \(m=10^{12}W,\ t=10T\), the integer residual was \((10^{12}L_0-\sum A_jm A_j)m-10^{24}I\).
The exact squared Hilbert鈥揝chmidt norms were
\[
 \|W\|_{\rm HS}^2=3985461373488192198876437/10^{24},\qquad
 \|D_WW-I\|_{\rm HS}^2=5827831573924103983884009/10^{48}.
\]
All six leading principal minors were strictly positive and real for each of \(t,\ 310I-t,\ 10^{24}(t-10I)-\sum(m A_j)^*t(m A_j)\).
The sum of the three coefficient squares is diagonal with entries \(3,1,1,1,1,1\).
The principal-minor sums of the complex matrix with rows \((3,1,2)\) and columns \((1,3,2)\) of \(W\) were real, with decimal centers approximately \(0.567375657793,\ 0.262236249461193,\ 0.161077972959986\).
Only exact comparisons with the stated rational margins are needed.

### Vacuum residual and simple roots

For \(v_{\varnothing}=We\), \(v_{jw}=-WA_j v_w\), the witness inequality telescopes over complete finite generations to give \(\sum_w\|v_w\|^2\le124\) for every unit channel \(e\).
The Fock vector is therefore in the actual Hilbert space.
At the vacuum, applying \(L\) subtracts \(\sum A_i W A_i\) from \(L_0\) and leaves \((D_WW-I)e\) as error.
At \(jw\) each child contributes \(-A_iWA_i v_{jw}\) and its parent contributes \(A_jv_w\), so the error is \(-(D_WW-I)A_jv_w\).
The summed squared residual is bounded by \(\|D_WW-I\|^2(1+3\cdot124)\); the resulting norm is \(<6\cdot10^{-11}\).
The unconditional \(L^{-1}\) norm estimate and vacuum projection therefore give \(\|M-W\|<2\cdot10^{-5}\).
For the compressed three features, taking the coefficient as the trace of the appropriate exterior power gives errors at most \(3\varepsilon,13\varepsilon,13\varepsilon\) at \(\varepsilon=2\cdot10^{-5}\), by the tensor-power telescoping bound and \(\|W\|<2\).
The earlier fixed pulse formula gives reality of the true coefficients, independently of the real witness traces.
The lower bound for \(3c_3c_1-c_2^2\) is strictly positive, so \(p'\) is positive everywhere.
The worst upper value at \(-1.72\) from the stated coefficient ranges is \(-17707/1562500\) and the worst lower value at \(-1.68\) is \(55711/3906250\).
This proves the bracket and uniqueness, with \(p(0)=1\) separating its root from its reflected one and proving both of \(Q\)'s real roots simple.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Single-edge cubic](#single-edge-cubic) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Single-edge cubic](#single-edge-cubic) | [Exact v1 theorem](../../claims/Yin_C_F0380_v1.md#statement) | Limiting critical pulse coefficients, unique negative cubic root and two simple reflected resonances. |
| [Single-edge cubic](#single-edge-cubic) | [Physical feature representation](../../claims/Yin_C_F0380_v1.md#argument) | Six operator blocks, pivot signs, actual original rank-one edge and unconditional inverse bounds. |
| [Single-edge cubic](#single-edge-cubic) | [Fock word certificate](../../claims/Yin_C_F0380_v1.md#certificate) | Generation summability, vacuum and nonvacuum errors, matrix norm comparisons and physical solution. |
| [Single-edge cubic](#single-edge-cubic) | [Coefficient stability and roots](../../claims/Yin_C_F0380_v1.md#roots) | Principal-minor coefficients and exterior error margins, derivative and endpoint signs, homogeneous exponent. |
| [Single-edge cubic](#single-edge-cubic) | [Exact witness source](../../computations/programs/Yin_J_F0011/verify.py) | Reran verifier and independently recomputed from its data in Gaussian integers using principal minors. |
| [Single-edge cubic](#single-edge-cubic) | [Computation scope](../../computations/programs/Yin_J_F0011/readme.md) | Reproduction, normalization and separation of rational witness from floating-point discovery. |
| [Single-edge cubic](#single-edge-cubic) | [Actual edge update](../../claims/Yin_C_F0373_v12.md#edge) | Endpoint features, the true simultaneous reflection and the normalized raw amplitude. |
| [Single-edge cubic](#single-edge-cubic) | [Real free cubic](../../claims/Yin_C_F0373_v12.md#cubic) | Original limiting reality and factorization into opposite rank-one pulses. |
| [Single-edge cubic](#single-edge-cubic) | [Limiting lattice comparison](../../claims/Yin_C_F0373_v12.md#square-size-phases) | Maximum real-root multiplicity in the homogeneous bound. |
