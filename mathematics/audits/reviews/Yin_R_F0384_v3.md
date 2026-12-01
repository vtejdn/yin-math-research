---
author: Yin
---

# Independent review of the smooth-upper-edge original determinant criterion

<a id="marked-edge-coordinate-velocity"></a>
## Finding on the original-law whole-size determinant

Review performed on 2026-12-01T20:09 UTC for Yin.
The reviewer worked outside development of this version, having previously reviewed the individual-coordinate coarea argument.
This inspection used the fixed v3 statement, proof and necessary fixed dependencies, with no working draft, development correspondence or prior finding on this revision.
Both stated channel conditions imply the claimed polynomial least-value floor at any prescribed confidence exponent and almost-sure ordinary logarithmic convergence through every size under every allowed coupling.
Only the selected upper laws need positive absolutely continuous components, on the real line or complex plane as specified; the other parts and all original diagonals retain just their stipulated moment assumptions.

### Rectangles under the original coordinate laws

The rank-one real trace-pairing test gives \(\sum_c\|A_cw\|^2\ge c\|w\|^2\) by fixing the right channel vector, and the adjoint inequality by fixing the left one.
In the Hermitian case the absolute pure-state expectation suffices for both, on the real sphere when the entire model is real.
For each fixed \(S\) of \(k=\lfloor hN/\log N\rfloor\) sites, the rows on \(S^c\) against an \(S\)-supported unit vector involve independent unordered edges, with the appropriate depending-on-order conjugation and no diagonal term.
Their raw squared norms have uniformly bounded means above and below by the two channel inequalities and unit upper variance.
Truncating and centering the whole raw complex variable approximates each row in squared mean uniformly, because the coefficient squared norms sum to a bounded constant.
At each fixed cutoff the bounded independent centered row summands have a uniform fourth moment for their sum, so Cauchy–Schwarz and the uniform second-moment tail probability imply uniform integrability of the original squared norms.
Each row consequently has a fixed positive probability of fixed positive raw norm.
The independent row count gives the fixed-vector rectangular lower bound with exponentially small failure, for \(T\) and separately \(T^*\).

The finite second moment gives \(\mathbb E\|T\|_{\rm HS}^2=O(N)\), hence the guard \(\|T\|\le N^M\) can be taken with arbitrary polynomial confidence by fixing \(M\) sufficiently large.
The real dimension of each complex unit-vector net is at most \(2mk\); its log cost at mesh \(cN^{-M}\) is \(O(mhMN)\).
The log cost for all the supports is \(O(k\log(N/k))=o(N)\).
Taking \(h\) small after \(M\) therefore gives the two uniform rectangular floors.
The outside-row equation applied to a unit near-null vector then gives outside norm at least \(N^{-M-1}\) on every \(S\), since a smaller outside norm forces the inside norm close to one.
There are at least \(k\) sites above \(\tau=N^{-M-2}\), on each of the relevant two sides.
None of these bounds conditions the original rectangle on which of its coordinates receives a smooth label.

### Graph intersection, detection and integration

Each selected law has a positive bounded subdensity on a bounded set.
For a planar component one may further restrict to a positive-mass set of imaginary coordinates on which the integral of the subdensity in the real coordinate exceeds a fixed positive number.
The resulting active real coordinate has uniformly bounded conditional density given its imaginary coordinate.
The common smooth-edge graph from the independently sampled original mixture labels is an independent-edge graph of fixed positive density.
For each specified set or pair of disjoint sets of size at least \(c_4k\) its relevant missing-edge event costs \(e^{-c k^2}\).
The union over at most \(4^N\) choices preserves exponential confidence.
This simultaneous graph event works for the data-selected sets of eigenvectors, whether or not they depend on the labels or on the graph.

For a balanced dilation eigenvector write \(u,v\) for its two unit components, including the permitted choice in the left and right kernels at zero.
Both satisfy the appropriate near-kernel residual bound.
If at least \(k/2\) sites have both component norms at least \(\tau^3\), a fixed cap on a product of complex spheres retains \(c_4k\) of them, including their phases.
One coefficient works on the center pair by condition (1), and the real parts of its two reflected evaluations on any edge in this cap have the same sign and magnitude at least a constant times the corresponding norm products.
An internal marked edge therefore gives magnitude \(\ge c\tau^6\).
In the complementary case there are two disjoint sets of at least \(k/2\) sites with opposite large components of norm \(\ge\tau\) and small other components \(<\tau^3\).
Choose a marked edge between the sets, then its detecting original color; the main real trace has modulus \(\ge c\tau^2\) and the reflected term costs \(O(\tau^6)\).
In the Hermitian case a cap on one sphere gives the same-sign cross expectations by continuity of the real part from the Hermitian center.
The traceless example follows since the real-trace annihilator of the whole complex traceless space consists of scalar matrices, which have rank at least two whenever nonzero for \(m\ge2\).

The real component of each marked planar entry varies its two reflected positions with the same sign.
Conditional on all labels, the needed imaginary part and all other raw coordinates, its real density bound applies directly to the one-variable Hermitian deformation of rank at most \(4m\).
The fixed coarea argument counts inverse levels with multiplicity; simultaneous differentiability in the active coordinates forces the derivative compression scalar on every repeated eigenspace and thus permits the above eigenvector choices.
The normalized derivative floor is \(c\tau^6/\sqrt N\), giving the unconditional union bound \(O_D(N^{-D})+C N^{5/2}\tau^{-6}\eta\) after summing the fixed-coordinate derivative events.
This step does not condition the variable on any good matrix or selected-edge event.
An inverse-polynomial \(\eta=N^{-K_D}\) with \(K_D\) sufficiently large gives the floor.
The original finite-variance polynomially clipped log theorem at finite free value and the regularized upper bound at value minus infinity therefore give the full-size ordinary conclusion with the original \(mN\) normalization.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Marked-edge determinant criterion](#marked-edge-coordinate-velocity) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Marked-edge determinant criterion](#marked-edge-coordinate-velocity) | [Exact v3 theorem](../../claims/Yin_C_F0378_v3.md#statement) | Original two-moment, arbitrary-diagonal real or planar mixture model, both channel tests and all-size conclusions. |
| [Marked-edge determinant criterion](#marked-edge-coordinate-velocity) | [All rectangles](../../claims/Yin_C_F0378_v3.md#argument) | Fixed input row tests, all supports and both singular directions, without preliminary smooth-label conditioning. |
| [Marked-edge determinant criterion](#marked-edge-coordinate-velocity) | [Actual smooth graph](../../claims/Yin_C_F0378_v3.md#graph) | Conditioning planar components, common independent labels and every large pair of site sets. |
| [Marked-edge determinant criterion](#marked-edge-coordinate-velocity) | [Derivative detection](../../claims/Yin_C_F0378_v3.md#detection) | Balanced dilation vectors, complex caps with phases, disjoint supports and shared reflected coordinates. |
| [Marked-edge determinant criterion](#marked-edge-coordinate-velocity) | [Ordinary limit](../../claims/Yin_C_F0378_v3.md#ordinary) | Multiple eigenvalues, true conditional density, polynomial floor and every size coupling. |
| [Marked-edge determinant criterion](#marked-edge-coordinate-velocity) | [Two-moment row calculation](../../claims/Yin_C_F0378_v2.md#rectangle) | Actual complex coordinates and uniform integrability for fixed-vector rectangular outputs. |
| [Marked-edge determinant criterion](#marked-edge-coordinate-velocity) | [One-variable coarea](../../claims/Yin_C_F0378_v1.md#argument) | Root multiplicity bound and repeated-eigenspace derivative compression. |
| [Marked-edge determinant criterion](#marked-edge-coordinate-velocity) | [Second-moment ordinary return](../../claims/Yin_C_F0378_v1.md#ordinary) | Fixed polynomial clip and unrestricted coupling at finite or extended free value. |
