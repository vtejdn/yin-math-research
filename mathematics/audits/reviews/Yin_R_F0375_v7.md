---
author: Yin
---

# Principal ordered-word trims under complex Hermitian input with possible line support

<a id="complex-ordered-trims-whole-proof"></a>
## Independent whole-proof finding

At 2026-12-01T20:27 UTC a separately assigned reviewer for Yin checked the [fixed seventh version](../../claims/Yin_C_F0367_v7.md#statement).
I independently reviewed the real ordered-array predecessor and did not develop or receive the present complex-coordinate and arbitrary-phase extension.
I used the fixed proof and its needed fixed inputs without consulting working material or author explanations.
I find the stated retained products, moving nonreal and local planar limits, weighted adjacent loss and punctured estimates supported for the indicated real coefficient arrays and the full two-color complex Hermitian finite-second-moment Wigner law.
No symmetry of a sampled matrix polynomial across upper and lower planar shifts or independence between the real and imaginary parts of one coordinate is required.

### The real support and the independent-block probability

Centering forces the affine hull of each support to contain zero; its real linear span is the range of its covariance.
Consequently the restriction of its covariance to that actual one- or two-dimensional space is positive definite.
The same is true after conjugation and for independent differences, whose covariance doubles.
There are only finitely many orientations and coordinate laws.
Conditioning on a sufficiently large fixed norm cutoff preserves a fixed lower covariance bound on each actual support by convergence of the two-moment matrices.
The leading real input projection for a map with at least \(s\) singular values \(\ge b\) has block weights \(\|EJ_i\|_{\rm HS}^2\le2\) totaling \(s\).
Independent cutoff indicators retain a fixed weight fraction with exponential probability in \(s\).
After freezing rejected entries, retained bounded real vector blocks remain independent as *blocks*, and the variance contribution of the projection is at least \(cs\) regardless of its additional translation.
The [bounded convex concentration statement](../../claims/Yin_C_F0187_v2.md#argument) explicitly permits independent bounded coordinates in Euclidean spaces, including whole two-dimensional real blocks.
Applying it to the translated norm, and using its second moment and concentration about the median, gives the stated \(Ce^{-c's}\) lower-tail probability after rescaling by \(b\).
For a large deterministic translate this argument only increases the squared moment attributable to the mean and does not increase the norm's Lipschitz constant.

For a complex direction map, conjugate its rank-\(s\) leading input projection by an arbitrary phase diagonal \(D_\phi\).
On real vectors its quadratic form is \(\Re E\), a real positive contraction of trace \(s\).
Writing each of \(s\) orthonormal complex basis vectors in real and imaginary parts shows real rank at most \(2s\).
Thus at least a fixed proportion of \(s\) real eigenvalues are at least \(1/4\); by min--max the restricted map has the corresponding singular values at least a fixed fraction of \(b\).
This holds for independent choices of line in each coordinate, and expanding a domain from the chosen lines to its whole actual real support can only increase the available singular values.
The line restriction is a deterministic calculation on coefficient spaces, not a resampling or conditioning of a complex variable.

### High-degree rectangular differences and the residual affine pair

On freezing \(X\) the adjoint groups as \(f+\sum_bY^bB_b(X)f+XYf\).
The prior descending thresholds bound discarded higher terms relative to the selected vector on the original norm guard.
The consecutive-rectangle difference leaves the single forward path ending in its terminal panel.
One can start with the entire complex vector \(B_j(X)f\) and its largest-magnitude coordinates, with no passage to its real part.
At each stage and for each fixed input \(v\), every output row is a sum of independent centered complex differences with their actual conjugated or unconjugated orientations; its unnormalized squared mean is \(2\|v\|^2\).
Different rows here use disjoint edges.
Uniform integrability of the normalized row squared moduli follows by truncating and centering each whole complex variable in squared mean, followed by the bounded fourth moments of normalized independent weighted sums of the truncated variables.
This gives a fixed nonzero probability of a fixed fraction of \(\|v\|\) in a row, uniformly in \(v\) and the orientations.
Independence gives an exponentially likely macroscopic number of such rows, retaining the correct \(N^{-1/2}\) scale across each step.
The Cartesian resampling transfers the resulting difference estimate to the original input, separately from any future norm guard.

With no usable high-degree vector, project the affine part \(XYf+Yg\), \(g=B_1(X)f\), off \(\operatorname{ran}X_{:,I}\) and the coordinate space on \(I\).
Both reflected terms \(X_{:,I}U^*f_J,\iota_IU^*g_J\) disappear, with \(U=Y_{JI}\) and exactly its conjugate transpose.
A consecutive interval \(I\) of old indices, chosen from a fixed finite partition, captures a fixed fraction of \(\|f\|\).
Taking a real unit \(r\) on \(I\) in the direction of a larger real or imaginary component ensures \(|f_I^\mathsf T r|\ge\|f_I\|/\sqrt2\).
Unlike the real proof \(\lambda=g_I^\mathsf T r/(f_I^\mathsf T r)\) can be complex.
The two disjoint frozen real spectral intervals retain at least \(c_0l\) directions with \(|x+\lambda|\ge c_1\) for any complex \(\lambda\).
For any outside row \(j\) all its edges to this consecutive \(I\) have the same ordering and hence the same conjugation of the original phase line.
Restrict that row in the real coefficient space to \(e^{i\theta_j}a_jr^\mathsf T\), \(a_j\) real; this realizes both surviving occurrences on the same variable.
The resulting map is exactly \((f_I^\mathsf T r)\Pi(X+\lambda I)_{:,J}D_\phi/\sqrt N\) on real \(a\).
Deleting input columns and projecting two output spaces costs at most \(3|I|\) ranks before the real-form restriction.
The real singular-count result above and then actual independent vector-block projection give the required fixed-radius affine test.
On the right all these steps use \(Y\) frozen, the genuine \(X\) rectangles, \(YXf+XG_1(Y)f\), and the corresponding real ordered index interval.
No conjugation-invariant upper law or independent choice for a reflected entry has been introduced.

### Original windows and retained-product assembly

For each frozen Hermitian color the scalar uniform-center argument uses a scalar drift commuting with creation, and the finite column-mask comparison allows arbitrary dependence in the two real components.
The error terms \(N^{-1/2}t^{-3},N^{-1}t^{-4},t^2\) are \(O(t)\) for sufficiently small \(t=N^{-\gamma}\).
Together with the row-group rank change, fixed-interval or polynomial mesh concentration gives the same \(O(l/\log^2N)\) uniformly small spectral slices on all prescribed near-full old minors.
The previous puncture proof only uses these real spectral intervals of a Hermitian matrix, a normalized *complex* test polynomial, the inverse of that polynomial on the spectral complement and the image of the erased coordinate space.
Its nets have subexponential cost and the transferred unit vector is excluded by exactly the complex fixed-vector tests just verified.
This gives the specified \(N^{-12D}\) safeguards down to scalar residual \(N^{-4D}\) in both orientations.

The [previous ordered-array affine realization](../../claims/Yin_C_F0367_v6.md#pencil) and its exact fixed incoming-color cancellation hold for Hermitian \(X,Y\); the adjoint graph uses their Hermitian powers with the real polynomial coefficients.
Every occurrence of an edge in an incoming column uses the same physical orientation; the outgoing map or its adjoint uses the paired reflected orientation.
Viewing its genuine coordinates as complex inputs with the actual mix of conjugated supports, a complex leading count on an old low subspace remains a proportional real leading count on the actual product support.
The weighted estimate supplies both projected directional floors on the original real or complex inputs, the two sides charged by a union bound.
The unchanged \(p+2,q+2\) observation dimensions and \(p+q+1\) new physical dimensions give gain \(p+q+4\), deficit reduction three and summable failures along either near-full principal chain.
The compact native coefficient family and nonzero top word provide the same free fullness and initial count, with both old and full inputs normalized by \(N\).
The finite two-moment complex comparison supplies the clipped weak and positive-log passage; the ordinary lower tail is not asserted.
For planar convergence one applies Fubini at nonreal points in both half-planes, independently of any real-sample conjugation shortcut.
The disk negative-log \(L^2\) bound for the monic polynomial and the positive-log estimate give the same uniform integrability, and the adjacent negative value is bounded by the difference of the two retained logs plus the omitted positive terms.
I did not re-audit the external bounded-product concentration inequality or the source proofs behind the established principal initialization.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole-proof finding](#complex-ordered-trims-whole-proof) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole-proof finding](#complex-ordered-trims-whole-proof) | [Full complex Hermitian inputs](../../claims/Yin_C_F0367_v7.md#statement) | Both original colors, arbitrary supported phase lines or dependent two-dimensional upper coordinates, principal restrictions and the complete stated trim scopes. |
| [Whole-proof finding](#complex-ordered-trims-whole-proof) | [Supported projections](../../claims/Yin_C_F0367_v7.md#argument) | Support covariance, conditional bounded blocks, real singular counts and arbitrary real-phase restrictions. |
| [Whole-proof finding](#complex-ordered-trims-whole-proof) | [True rectangles](../../claims/Yin_C_F0367_v7.md#rectangle) | Entire complex paths, independent oriented edges and one consecutive interval for the surviving affine simultaneous test. |
| [Whole-proof finding](#complex-ordered-trims-whole-proof) | [Hermitian punctures](../../claims/Yin_C_F0367_v7.md#punctures) | Uniform scalar center bounds, frozen polynomial inverses and near-kernel support erasures. |
| [Whole-proof finding](#complex-ordered-trims-whole-proof) | [Actual retained products](../../claims/Yin_C_F0367_v7.md#return) | Shared conjugate occurrences, real support projection, native finite comparison, moving nonreal and local planar limits. |
| [Whole-proof finding](#complex-ordered-trims-whole-proof) | [Ordered affine pencil](../../claims/Yin_C_F0367_v6.md#pencil) | Unchanged algebraic channel counts, basis change and actual incoming and outgoing observations. |
| [Whole-proof finding](#complex-ordered-trims-whole-proof) | [Complex finite comparison](../../claims/Yin_C_F0186_v40.md#argument) | Uniform scalar drift and original dependence allowed inside each upper coordinate. |
