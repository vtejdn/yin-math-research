---
author: Yin
---

# Independent proof review of the principal trims for two powers of independent Wigner matrices

<a id="two-powers-trims-whole-proof"></a>
## Finding for both cuts and the adjacent loss

Review performed on 2026-12-01T18:54 UTC for Yin.
A separately assigned reviewer outside development of this proof checked the fixed [statement](../../claims/Yin_C_F0367_v4.md#statement), complete [argument](../../claims/Yin_C_F0367_v4.md#rectangles) and the precise interfaces listed below.
Before receiving this assignment the reviewer had seen the beginning of a working draft on the different commutator cubic \([x,y]x\), concerning its four-channel border and sign panels, while locating unrelated working material.
The reviewer received no development argument, working draft, author explanation or previous review for the present two-power extension, and did not use an earlier review finding to evaluate it.
The two trimmed-log conclusions and the adjacent singular-value estimate hold for every fixed \(p,q\ge2\) at the stated scopes.
The pointwise assertion is for each prescribed sequence converging to a nonreal point.
The planar assertion is local \(L^1\), and leaves the ordinary bottom log loss open.

### Two power tests and the small scalar spaces

On the original \(N^2\) norm guard, for an adjoint near-vector write \(t=\|X^p f\|\).
Taking the imaginary part and using \(\|Xf\|\le t^{1/p}\) gives the displayed \(K^q t+K t^{1/p}\) bound.
At \(t\le N^{-3D}\) this tends to zero, contradicting the nonreal separation; the right side works with \(Y^q f\) and interchanged powers.
The guard follows from the second moment once for both full input matrices, and need not be imposed on any future random rectangle.

For fixed \(f\) conditional on its frozen color, one real component of \(X^pf\) retains at least a fixed proportion of its norm on \(I_0\).
A \(q\)-fold rectangle difference annihilates the constant and linear terms even when \(q=2\).
A surviving word in \(Y^q\) must traverse each of the \(q\) distinct consecutive rectangles exactly once.
A trail of this length ending at the chosen terminal panel must start at the opposite end and traverse them in order.
Consequently the tested vector is a product of the fresh independent real difference rectangles with the same \(N^{-1/2}\) factors.
At each stage the fixed nonzero input gives \(|I_j|\) equally large nonzero singular values in the raw-to-output map.
The fixed finite-variance differences and the projected-input estimate give an exponential probability bound for failure to preserve a fixed norm fraction.
Successively exposing the independent blocks and then using the Cartesian small-event inequality (iterated Cauchy--Schwarz) gives the \(2^q\)-power comparison and the exponential fixed-direction small-ball bound.
The proof for \(X^pY^qf\) freezes \(Y\) and uses \(p\) rectangles.
Neither side assumes identical color laws or independence of reflected physical entries.

For a polynomial of degree at most \(d\) with unit coefficient norm, \(m+1\) well-separated small values would bound every coefficient by \(C_m(1+N^2)^m N^{\gamma m-4D}=o(1)\) through Lagrange interpolation.
This justifies at most \(m\) mesh intervals also when a leading coefficient is small.
The referenced uniform real-center count on these near-full principal restrictions uses the original normalization and row-rank concentration; the polynomial mesh and at most \(N\) nested sets keep the exceptional series summable.
Projection outside the resulting spectral space costs \(N^{-16D}\).
Conditioning on the appropriate frozen input makes its complex sphere net and the parameter net legitimate before applying the fixed-vector estimate.
Their logarithmic size, including the choice of at most \(d\) intervals, is \(O_d(l/\log N)\).
Propagating their errors through \(\|P\|\le C_d N^{2d}\) preserves a residual smaller than the \(cN^{-3D}\) testing scale.
The old directional assertion is about each old minor alone and can be used without conditioning a new column on later success.

### Physical border and gain in retained factors

The triangular auxiliary equations recover the right long-path components \(c_{j+1}\cdots c_d f\) and the left components \(c_j\cdots c_1g\), in the indicated order, together with the short components \(Xf,Yg\).
The accumulated back-substitution error in the physical residual adds at most one factor of the polynomial norm to the graph-coordinate error.
At \(\tau=N^{-100D}\) the unit pencil vector has physical component of norm at least \(N^{-3D}\), and normalization leaves its scalar residual within the claimed earlier tolerance.
For incoming indices \(1,\ldots,p,p+1,d\), the two groups give \((g,\ldots,X^{p-1}g)\) and \((X^pg,g)\).
For outgoing rows \(p,\ldots,d-1,p-1,d\), they give \((Y^{q-1}f,\ldots,f)\) and \((Y^qf,f)\).
All selected indices within either list are distinct when either exponent takes its endpoint value two.
For any unit channel direction one of its two coefficient subtuples has norm at least \(1/\sqrt2\); rescaling its polynomial and physical vectors gives the raw coefficient lower bound \(N^{-25D}\), including the graph errors.
This treats a single arbitrary vector of the low singular space and does not assume a joint minimum over unrelated left and right vectors.

In the retained-product inequality the added rectangular dimensions are \(p+2,q+2\), with the adjoint taken as needed to put the larger one on the incoming side.
Compressing the actual full addition to those row and column coordinates only decreases its singular products.
When the old deficit \(s\) is at least \(4(d+4)\), the few-low-values alternative supplies the extra \(d+4\) factors above \(\tau\).
Otherwise each relevant projected low space contains at least \(\lfloor s/4\rfloor\) vectors in dimension, so min-max gives this many usable singular directions for each fixed fresh-input map.
The input-projection argument applies to two independent original real color columns and also to their complex output maps.
The separate normalized image floor is \(cN^{-25D}\sqrt{s/N}\).
A fixed-channel mesh \(N^{-30D}\) absorbs the \(O_d(N^{3/2})\) direction Lipschitz bound, and the raw-norm guard costs \(O(N^{-3})\) conditionally.
Union of left and right failures suffices even though the same entries occur on both borders.
The old retained index gains \(d+4\) while the square dimension gains \(d+1\), so starting from \(3b+j\) ends exactly at \(j\).
The logarithmic cost is \(O_d(b\log N)=o(N)\).
Since \(s\ge h_n\), \(h_n/\log N\to\infty\), the polynomially weighted exponential tails and the \(bN^{-3}\) terms are summable over \(N\).

### Initialization, moving nonreal shifts and the planar limit

For the starting minor \(l=n-b\), the matrix pencil is canonically normalized at size \(l\) with both variable coefficients multiplied by \(\sqrt{l/N}\).
The word-chain pivot is triangular with diagonal \(-I\); its scalar Schur polynomial \(1+a^{p+q}x^py^q+a^2yx-w\) is nonzero even at an exceptional constant \(1-w=0\).
Thus the compact coefficient family with \(1/2\le a\le2\) and bounded \(w\) is full over the free field.
The compact-family free singular estimate, bounded-background Wigner comparison, and row-rank concentration yield the polynomial singular-count window uniformly on this family.
At a sufficiently small inverse-power clip the expected count below it is \(o(l/\log^3N)\) and exceedance of the actual initial deficit has summable probability.
Fixed-clip convergence for varying \(a,w_N\) uses the Hilbert--Schmidt continuity of the normalized affine inputs and their fixed-coefficient weak limit.
Layer integration and row concentration then handle the lower clip, with positive logs controlled by the original finite-variance tails.
The free auxiliary log equals \(u(w)/(d+1)\); the physical normalization multiplies it by \((d+1)l/N\to d+1\).
Thus the retained initial lower bound propagates to the target, whose fixed clip gives the upper bound.
These probability estimates are indexed by \(N\) and do not require its deterministic principal size \(n\) to be injective as a function of \(N\).

The unit triangular elimination and its inverse have polynomial norms on the stated guard, so comparison of the omitted \(j\) singular values costs \(O_d(j\log N)\), including at singular shifts by continuity of singular products.
This proves the two pointwise trim limits for a prescribed nonreal limiting parameter under each coupling.
For the planar result, Fubini uses fixed nonreal shifts and the real line has zero area.
On any compact disk the normalized positive logs have a uniform pathwise envelope: spectral cutoff of the selfadjoint inputs costs a rank bounded by the sum of their tails, telescoping costs a fixed degree multiple, and the principal-input singular values are dominated by those of the full inputs.
The negative log of the scalar characteristic determinant has a uniform local \(L^2\) bound by summing the translated negative logarithmic kernels with total weight \(n/N\le1\).
Together these bounds give uniform integrability of both retained potentials.
Finally the two nested cuts bound \(h_n\log^-t_{2h_n+1}\) by their signed log difference plus the positive logs of the intervening \(h_n\) terms, which cost \(O_d(h_n\log N)\).
This gives the stated adjacent local \(L^1\) estimate without controlling the ordinary bottom \(h_n\) factors.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Two-power trims](#two-powers-trims-whole-proof) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Two-power trims](#two-powers-trims-whole-proof) | [Exact v4 result](../../claims/Yin_C_F0367_v4.md#statement) | All fixed powers, principal sizes, real Wigner laws, arbitrary coupling, both trims and adjacent loss. |
| [Two-power trims](#two-powers-trims-whole-proof) | [Full v4 argument](../../claims/Yin_C_F0367_v4.md#rectangles) | Independent-color power rectangles, numerical range and full retained-product proof. |
| [Two-power trims](#two-powers-trims-whole-proof) | [Directional estimates](../../claims/Yin_C_F0367_v4.md#directions) | Polynomial interpolation, spectral counts, conditional sphere nets and residual tolerances. |
| [Two-power trims](#two-powers-trims-whole-proof) | [Physical channels](../../claims/Yin_C_F0367_v4.md#channels) | Long and short paths, graph errors, selected original row/column coordinates and ranks. |
| [Two-power trims](#two-powers-trims-whole-proof) | [Assembly](../../claims/Yin_C_F0367_v4.md#assembly) | Gain \(d+4\), deficit three, initial scaling and target, planar integrability and adjacent loss. |
| [Two-power trims](#two-powers-trims-whole-proof) | [Input projection](../../claims/Yin_C_F0186_v41.md#flattening) | Finite second moments, a fixed difference law, real inputs with complex projected images. |
| [Two-power trims](#two-powers-trims-whole-proof) | [Cartesian word rectangles](../../claims/Yin_C_F0186_v42.md#word-spread) | Independent original-law rectangles and alternating-difference probability comparison. |
| [Two-power trims](#two-powers-trims-whole-proof) | [Real spectral slices](../../claims/Yin_C_F0351_v12.md#real-trim) | Uniform expected count for near-full principal Wigner inputs and central rank concentration. |
| [Two-power trims](#two-powers-trims-whole-proof) | [Unequal border volumes](../../claims/Yin_C_F0366_v1.md#statement) | Tied singular bases, arbitrary lower corner, two different border dimensions and compression. |
| [Two-power trims](#two-powers-trims-whole-proof) | [Fresh-column meshes](../../claims/Yin_C_F0367_v1.md#rectangular-step) | Original two-color columns, joint event and conditional exponent. |
| [Two-power trims](#two-powers-trims-whole-proof) | [Initial compact family](../../claims/Yin_C_F0367_v1.md#trim) | Applying the initialization with the actual new Schur polynomial and physical trace. |
| [Two-power trims](#two-powers-trims-whole-proof) | [Uniform initial logarithm](../../claims/Yin_C_F0186_v42.md#old-trim) | Varying coefficient and shift limits, window count and directly summable concentration. |
| [Two-power trims](#two-powers-trims-whole-proof) | [Free compact-family bound](../../claims/Yin_C_F0352_v1.md#statement) | Fullness, coefficient compactness and uniform singular-tail input. |
| [Two-power trims](#two-powers-trims-whole-proof) | [Gaussian comparison](../../claims/Yin_C_F0195_v4.md#free-background) | Uniform bounded-background-to-free comparison in the finite-variance initialization. |
| [Two-power trims](#two-powers-trims-whole-proof) | [Omitted-factor transfer](../../claims/Yin_C_F0186_v41.md#assembly) | Polynomial triangular factors, auxiliary unit values and determinant-preserving comparison. |
| [Two-power trims](#two-powers-trims-whole-proof) | [Positive tails](../../claims/Yin_C_F0186_v4.md#positive-tail) | Local planar upper envelope together with the pathwise positive-log control. |
