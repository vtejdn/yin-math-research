---
author: Yin
---

# Independent review of the rectangular Gram ordinary determinant theorem

<a id="rectangular-gram"></a>
## Finding on the original rectangular and lower-block colors

Review performed on 2026-12-01T22:48 UTC for Yin.
I had audited the earlier three-condition degenerate-frame bulk theorem but did not develop this rectangular Gram family or its support and noise verifications.
I checked the fixed v6 and its directly needed fixed results.
The stated pencil and Schur-complement conclusions hold, with a deterministic witnessing dyadic subsequence and both almost-sure limsups under the bare original second moments.
For a common strict upper absolute moment \(s_0>2\), the actual determinants converge in probability through all dimensions and almost surely along all dyadics, under every size coupling.
These are individual fixed model and fixed energy conclusions.

### Dyson derivative and common-sign inverse poles

For \(A_{i\alpha}=E_{i,k+\alpha}+E_{k+\alpha,i}\), summing \(A_{i\alpha}BA_{i\alpha}\) yields the two opposite-block unnormalized traces on the diagonal and transposed rectangular blocks off diagonal.
At \(M=\operatorname{diag}(P,Q)\) the two traces are precisely the specified scalars, and \(\Im P,\Im Q>0\).
In separate real orthonormal eigenbases, a fixed off-diagonal derivative pair at \((i,\alpha)\) must be its own multiple by \((p_iq_\alpha)^2\); the imaginary-part equations give \((\sum|p_i|^2)(\sum|q_\alpha|^2)=1\) and each single product has modulus strictly below one.
The trace pair would require \((\sum p_i^2)(\sum q_\alpha^2)=1\).
For a nonscalar drift its distinct inverse eigenvalues lie in the open upper half-plane with distinct arguments modulo \(\pi\), giving strict triangle inequality.
For both scalar pivots \(\Im(pq)=j\Im(q)/|j-\ell q|^2\ne0\), precluding the required positive real square.
The remaining traceless parts are then zero, giving full complex derivative invertibility.

For equal nonzero quadratic values \(c=\xi^{\mathsf T}J\xi=\eta^{\mathsf T}H\eta\), the chosen rank-one rectangular substitution has lower Schur complement \(H-\lambda^2 H\eta\eta^{\mathsf T}H/c\).
Its inverse principal part at 1 is a nonzero multiple of \(\eta\eta^{\mathsf T}\); restoring the top gives the pole vector \((-\xi,\eta)\).
The images of this vector under all cross matrices span \((\xi,\eta)^\perp\) by equating the ratios at every edge with nonzero input coordinates, also allowing zeros by the full rectangular adjacency.
A vanishing test forces every such hyperplane compression of \(C\) to vanish.
This forces rank at most two, and at rank two every admissible normal belongs to the fixed image of \(C\); at rank one it belongs to its image line or coimage line.
The common strict sign allows open cones of directions on both blocks; normalizing the two quadratic values and using independent sign reversal spans both whole blocks.
Since \(k+\ell\ge4\), these tests force \(C=0\).
The conclusion needs only the indicated common sign directions and the separate invertibility and root assumptions.

On the free low space the rectangular observations are \(\bar v_\alpha f_i+\bar u_i g_\alpha\).
When both auxiliary pieces are nonzero these force all components into the stated common proportionality pattern.
Two different top rows then select nonconstant affine scalar polynomials with independent free row algebras and no kernel, even at complex coefficients.
Their low projections of sufficiently small traces have product norm bounded by the sum of their trace square roots: split at the words starting in the first algebra and use orthogonality with words starting in the second.
Thus no unit vector can approximate both low projections.
When one auxiliary piece vanishes, invertibility of the corresponding opposite residual pivot gives the same contradiction.
Compactness of the eligible channel sphere supplies the uniform gap needed for the original finite-prefix theorem.

### Added noise, the positive bulk, and genuine support choices

For scalar pivots the equation \(\ell a b^2+(k-\ell-a)b+1=0\) has negative discriminant exactly between \((\sqrt k-\sqrt\ell)^2\) and \((\sqrt k+\sqrt\ell)^2\).
There \(b\in\mathbb C^+\) gives \(p=(1-\ell b)^{-1}\in\mathbb C^+\).
At \(k<\ell\) the extra zero nullity is a separate exact observation; neither endpoint is supplied by the strict stability test.
For the bottom noise the imaginary part yields \(k\ell|pb|^2+\sigma^2|b|^2=1\).
The completely positive map \(\Phi(C)=\sum B_j CB_j\) has norm at most \(\sigma^2\) and preserves both the scalar and trace-zero spaces by \(\sum B_j^2=\sigma^2 I\).
The traceless bottom derivative is strictly contractive, the off-diagonal derivatives again contract in pairs, and the remaining scalar multiplier \(k\ell(pb)^2+\sigma^2 b^2\) cannot be one since \(\Im(pb)>0\).
For \(b=iy\) the left side of \(\sigma^2y^2+k\ell y^2/(1+\ell^2 y^2)=1\) increases from zero to a value strictly above one, including at \(\sigma=0\) by \(k>\ell\).
This gives \(a=k/(1+\ell^2y^2)>0\) and stability gives a neighborhood.
When all top physical components vanish, the top residual needs a lower bound for \(Vg\) independently of the noise in the lower block.
The creation part in the \(k\) rows has norm \(\sqrt k\|g\|\) because its ranges at distinct input labels are orthogonal; Cauchy--Schwarz in the \(\ell\) annihilators and the orthogonal initial projections give an upper bound \(\sqrt\ell\|g\|\) for the annihilation part.
The positive difference handles this last case, and the rank-one substitution remains legal with all additional color variables set to zero.

For the pure Gram matrix, if one top physical component were negligible, the row \(r\) there and the remaining free rectangle \(V'\) would require an approximate common vector for the low projections of \(r^*r\) and \(|V'^*V'-aI|\).
The former has trace strictly below one at a sufficiently small threshold, the latter trace tends to zero by the invertible zero evaluation of its defining pencil or polynomial.
Both have scalar expectation over constant matrices by sign changes and permutations of columns.
Their row algebras are free over those constants, making the projections scalar-free because every centered polynomial of one projection has zero conditional expectation.
This excludes a common vector; the removed-column argument uses \(a>0\) and the top-side Gram matrix instead.
Thus on a connected spanning set of planar positions a zero coordinate of the tested auxiliary direction forces a forbidden vanishing component at the first crossing of that partition.
With every coordinate nonzero the ratios propagate along the tree, and the two free row tests apply.
The same propagation at generic common-sign normals proves rectangular residue detection on the tree even with all other colors inactive in the tests.
All these other colors remain present in the free and original pencils.

For the mixed axial real gauge an edge on different binary labels has \(\gamma=i\), and \(\gamma U^*A_jU\) is real skew; an equal-label real edge stays symmetric.
On the true reflected block the matrix is exactly its real transpose, and a real diagonal on a real-edge color stays real under this unitary.
The zero-diagonal requirement for an imaginary-edge color is essential to this exact gauge as stated.
For real symmetric functionals, conjugation carries the true contracted kernels to the same full rectangular Hermitian coefficient test, up to the nonzero phases \(\bar\gamma_j\gamma_n\).
On two distinct panels this is a real matrix after the phases are restored, so real physical probes see its full singular norm.
The positive-height estimates on the actual original colors transfer unitarily.

For one plane or oblique upper law, the actual Hermitian two-panel trace is the supported real part of \(2\bar\gamma_j\gamma_n\operatorname{Tr}(CA_jG A_n)\).
On the ordered original and conjugate fields, a vanishing actual corner thus puts the unbarred term in the common standard-color affiliated algebra, by the fixed signed-field intersection.
Duplicating the nonstandard letters and expanding at the invertible real drift forces every coefficient containing the chosen nonzero nonstandard letter to vanish.
In eigenbases of \(J,H\) the rectangular coefficient span yields \(p_iE_{i,k+\alpha}+q_\alpha E_{k+\alpha,i}\) with nonzero real factors.
Two such generators with a shared opposite endpoint give every off-diagonal unit in either block; multiplying within each block gives the diagonal units and isolates the directed cross units.
Thus the words in the full algebra which contain the chosen generator span a nonzero two-sided ideal of \(M_q(\mathbb C)\), hence the whole algebra, even when only an additional lower noise color is nonstandard.
Contraction of all words then gives \(M^{-1}A_nCA_j=0\) by trace duality.
The rectangular coefficient ranges already span the entire space and their kernels have zero intersection, forcing \(C=0\).
Original linear observations require only independence across raw colors and their true squared-modulus means; the joint physical two-copy tests use the positive covariance on the actual supported real coordinates.
The established stable positive-bulk comparison therefore supplies the stated two moment regimes, even with zero global coefficient frame, for exactly these support classes.

Finally the physical \(J\)-pivot contributes \(N\log|\det J|\), while its two block triangular correction determinants have modulus one.
The faithful free determinant gives the identical shift, so \((\ell N)^{-1}\log|\det S_N|=(q/\ell)U_N-\ell^{-1}\log|\det J|\), including the stipulated logarithm at zero.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Rectangular Gram family](#rectangular-gram) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Rectangular Gram family](#rectangular-gram) | [Actual model and regimes](../../claims/Yin_C_F0385_v6.md#statement) | Genuine laws, fixed energies, free and finite log normalization, bare and surplus probability conclusions. |
| [Rectangular Gram family](#rectangular-gram) | [Full Dyson root](../../claims/Yin_C_F0385_v6.md#dyson) | Opposite-block traces, stability on every complex block and trace direction. |
| [Rectangular Gram family](#rectangular-gram) | [Rectangular low space](../../claims/Yin_C_F0385_v6.md#low) | Two free nonconstant row polynomials, projections and compactness. |
| [Rectangular Gram family](#rectangular-gram) | [Hyperplane tests](../../claims/Yin_C_F0385_v6.md#poles) | Common-sign norms, rank-one poles, whole family of normals, MP interval. |
| [Rectangular Gram family](#rectangular-gram) | [Independent lower noise](../../claims/Yin_C_F0385_v6.md#noise) | Every intensity, explicit positive energy, full derivative and the tall-rectangle Fock bound. |
| [Rectangular Gram family](#rectangular-gram) | [Planar tree](../../claims/Yin_C_F0385_v6.md#tree) | Removed row or column, scalar-free projections, connected active test edges. |
| [Rectangular Gram family](#rectangular-gram) | [Real finite gauge](../../claims/Yin_C_F0385_v6.md#gauge) | Genuine transpose, diagonal condition and real supported bilinear probes. |
| [Rectangular Gram family](#rectangular-gram) | [One nonstandard color](../../claims/Yin_C_F0385_v6.md#one) | Common field, simple ideal and arbitrary other original colors, including lower noise. |
| [Rectangular Gram family](#rectangular-gram) | [Positive bulk with degenerate frame](../../claims/Yin_C_F0385_v3.md#statement) | Original two-moment finite realization and both probability schedules. |
| [Rectangular Gram family](#rectangular-gram) | [Physical bulk restoration](../../claims/Yin_C_F0385_v3.md#return) | Genuine old low vectors, sparse targets, actual original lattice or complex sites. |
| [Rectangular Gram family](#rectangular-gram) | [Ordered shared field](../../claims/Yin_C_F0385_v5.md#panels) | True reflected observations and the standard-color intersection. |
| [Rectangular Gram family](#rectangular-gram) | [Duplicate letters](../../claims/Yin_C_F0385_v5.md#ideal) | Invertible expansion and nonstandard-word ideal. |
| [Rectangular Gram family](#rectangular-gram) | [Supported observations](../../claims/Yin_C_F0385_v5.md#return) | Real line and plane physical witnesses without artificial independent components. |
