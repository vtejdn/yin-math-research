---
author: Yin
---

# Coordinate velocities at nonzero levels of a homogeneous Wigner polynomial

<a id="statement"></a>
## Prescribed real centers with one smooth scaling group

Use any finite family of independent Hermitian Wigner colors in the original [scalar determinant contract](../tasks/Yin_T_F0014_v1.md#contract), with only the fixed second moments and arbitrary size coupling.
Let \(H=H_0+Q\) be a fixed scalar formally selfadjoint noncommutative polynomial, where \(H_0\) is independent of a selected nonempty group of colors and \(Q\) has positive homogeneous degree \(d\) under simultaneous real scaling of the selected colors.
Here independence of \(H_0\) means its polynomial uses only other colors.
Fix a real center \(E\).
Assume for some \(\epsilon>0\) that the distance of \(E\) from the numerical range interval of \(H_0(W)\) exceeds \(\epsilon\), except with \(O_D(N^{-D})\) probability for each \(D>0\).
For \(H_0=0\) every fixed \(E\ne0\) satisfies this condition.

Each selected raw strict upper law has an \(L^p\) density for some common \(p>1\), either on a fixed real line through the origin in \(\mathbb C\), with its real coordinate, or on \(\mathbb R^2\), with both coordinates.
A selected raw diagonal is either identically zero or has an \(L^p\) real density.
Bounded densities are included and planar real and imaginary parts may be dependent.
All other upper and diagonal laws can be atomic with just the original moments.
Then for every \(D>0\) some fixed \(K_D<\infty\) gives \(\Pr(s_{\min}(H(W)-E)\le N^{-K_D})=O_D(N^{-D})\).
The ordinary \(N^{-1}\log|\det(H(W)-E)|\) converges almost surely through all sizes under each coupling to \(\log\Delta_\tau(H(s)-E)\).

In particular for \(H=i(XY-YX)\) it suffices to have the indicated densities for one of the two colors, with the other color arbitrary in the complex finite-variance model.
This gives the ordinary scalar log for \(XY-YX\) at each prescribed nonzero imaginary point.
At shifts off the imaginary axis it also follows directly by skew-adjointness and the weak law.
The [central result for two real Wigner colors](Yin_C_F0376_v11.md#statement) has different hypotheses and sequence conclusions.

<a id="argument"></a>
## Homogeneity supplies a detectable original coordinate

Write \(x_a\) for the actual independent raw real coordinates in the selected colors, using the two real components in a planar entry without imposing independence within the pair.
Line coordinates use a fixed unit complex phase and its correct conjugate in the reflected entry.
A deterministic zero diagonal contributes nothing.
The number of entries and real coordinates is \(O(N^2)\).
Choose \(M\) so large that \(\max_a |x_a|\le N^M\) fails with probability \(O_D(N^{-D})\), by their uniform second moments and a union bound.

For fixed other entries \(H(W)\) is a Hermitian polynomial in these real coordinates, locally Lipschitz on finite parameter boxes, with locally Lipschitz ordered eigenvalues.
For almost every point of the selected product law all of those eigenvalues are two-sided differentiable along each selected coordinate, by Fubini applied also to jointly absolutely continuous planar coordinates.
As in the [coordinate variation proof](Yin_C_F0378_v1.md#argument), at such a point the coordinate derivative compressed to a repeated eigenspace is scalar.
The same first-order projection of the nearby cluster eigenequations applies to a differentiable polynomial matrix curve.
For an eigenvalue \(\lambda\) take any unit eigenvector \(w\) in its eigenspace.
Euler's identity for the actual selected variables is
\[
           \sum_a x_a\,\partial_a\lambda
              = \big\langle w,\sum_a x_a(\partial_a H)w\big\rangle
              = d\big(\lambda-\langle w,H_0(W)w\rangle\big).
\]
The right side has modulus at least \(d\epsilon/2\) whenever \(|\lambda-E|\le\eta\le\epsilon/2\) on the numerical-range guard.
Thus at least one of the actual coordinates has \(|\partial_a\lambda|\ge c N^{-M-2}\) on the raw magnitude guard, at every such size and root.

<a id="length"></a>
## Measuring the velocity in the true one- or two-dimensional law

At fixed remaining coordinates the determinant \(\det(H(W)-u)\) as a polynomial of one real coordinate has degree at most \(kN\), where \(k\) is the degree of the fixed polynomial \(H\).
For almost all \(u\) it is not the zero polynomial (exclude the finitely many eigenvalues at the tested coordinate value zero).
For each root \(t_0\) its order in \(t\) is at least the nullity of \(H(t_0)-u\), since, in an adapted fixed basis, that many columns vanish at \(t_0\).
The [one-coordinate length argument](Yin_C_F0378_v1.md#argument), applied on bounded intervals and then by exhaustion, gives length at most \(2kN\eta/\gamma\) for the event that some ordered eigenvalue belongs to \([E-\eta,E+\eta]\) and its coordinate speed is at least \(\gamma=cN^{-M-2}\) in absolute value.
Local Lipschitz continuity suffices on every bounded interval.
For a real draw its \(L^p\) density gives probability at most \(C(2kN\eta/\gamma)^{1-1/p}\).

For a planar draw, keep the other component inside \([-N^M,N^M]\) when bounding this event after conditioning only on the other original entries.
Integrating the uniform length bound over that other component gives planar Lebesgue area at most \(4kN^{M+1}\eta/\gamma\).
Apply the *joint* density by Hölder's inequality to this area, and use the same argument if the imaginary component is the one with detectable speed.
No bounded conditional density is needed.
Combining with the at most \(O(N^2)\) actual choices and adding the two original guard failures gives \(O_D(N^{-D})\) at a sufficiently large fixed \(K_D\) for \(\eta=N^{-K_D}\).

<a id="ordinary"></a>
## The finite-variance ordinary log

Use the [exact word-chain pencil](../ledger/Yin_L_F0058_v2.md#exact-linearization) at the prescribed center.
It has unit triangular auxiliary pivot, whose inverse is a fixed polynomial in the Wigner entries.
Block triangular elimination makes it equivalent to the diagonal with physical block \(H(W)-E\) and this auxiliary pivot.
On a polynomial bound for all physical input norms (the Hilbert--Schmidt second moment gives arbitrary inverse-power failure by increasing the fixed exponent), the elimination matrices, their inverses and the pivot inverse all have polynomial norm bounds.
Hence the original physical least-value estimate implies a polynomial floor for the affine linearization with summable failure through all sizes.
The [finite-variance clipped affine logarithm](Yin_C_F0186_v40.md#determinant) and the [physical and tracial determinant identities](../ledger/Yin_L_F0061_v2.md#linearization-transfer) give the asserted full-sequence ordinary convergence, undoing the channel normalization of that pencil.
If the free logarithm is minus infinity the fixed regularized upper bound for the original polynomial already implies convergence in the extended sense.

## Current assessment
[Selected decision](#decision-homogeneous-velocity-reviewed)

## Assessment history

### Decision homogeneous-velocity-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T20:26 |
| status | open |
| reason | Euler's identity prevents all original coordinate velocities from vanishing at a separated level. The polynomial coordinate length bound then yields a summable physical floor. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Prescribed levels](#statement) | A homogeneous smooth group, arbitrary original two-moment remaining colors, a selfadjoint scalar output and full ordinary convergence. |
| argument | [Raw coordinate velocity](#argument) | Exact real scaling of complex or real Wigner entries and repeated ordered eigenvalues. |
| support | [One-dimensional and planar measures](#length) | Fiberwise polynomial degree, joint planar density and the original-law probability bound. |
| support | [Scalar logarithm](#ordinary) | Physical least value, unit auxiliary pivot, polynomial norm guards and tracial normalization. |

### Decision homogeneous-velocity-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T20:28 |
| status | proved |
| reason | Euler scaling detects a physical coordinate at every separated real level of the selfadjoint polynomial, and fiberwise integration supplies the summable ordinary floor. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Homogeneous group at a prescribed level](#statement) | Real-line or planar densities on the selected colors, original second moments, arbitrary other colors and the numerical-range separation. |
| argument | [Euler scaling of the real coordinates](#argument) | Both real components of a selected complex entry or its fixed line, true normalization and multiple eigenvalues. |
| support | [Fiberwise integration](#length) | Polynomial degree in one raw coordinate and the original joint planar density. |
| support | [Affine comparison](#ordinary) | Norm of the unit auxiliary factors, physical logarithm and channel normalization. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0384_v4.md#homogeneous-coordinate-velocity) | Precise smooth group, cutoffs, diagonal scope, full-sequence ordinary logarithm and nonzero commutator levels. |
