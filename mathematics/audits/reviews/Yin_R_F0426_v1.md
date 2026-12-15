---
author: Yin
---

# Signed minors and distance to an odd isotropic subspace

## Finding

At 2026-12-15T17:47 UTC an isolated agent outside proof development checked the complete argument of Yin_C_F0422_v1, including the explicit integer convention for \(k\).
The reviewer formed the mathematical findings from the candidate without prior reviews, development dialogue or author defenses, then checked the proposal for attribution and verified the clarification of \(k\).
Both inequalities in (2) hold with \(L=dM\) and \(p=64d^3L^3\).
This review concerns the finite matrix estimate only and gives no completion judgment for F0012.

The empty minor ensures \(D\ge1\) and \(B\ge2\).
For a square restriction of order \(r>k\), a unit vector in the kernel of the restricted correction witnesses a least singular value at most \(M\).
The inverse norm bound by \(r\) times the largest absolute entry of the inverse then bounds the absolute determinant by \(rM\) times the largest absolute cofactor.
This is trivial for a singular restriction.
Iteration for integral \(k\) gives (3), including the vacuous higher orders at \(k=d\).
At \(k=0\) the empty pivot is available.
Rounding a real rank allowance down before applying (3) would preserve both ranges in (1).

Permuting columns into order \((J^c,J)\) makes the selected graph rows block triangular with diagonal blocks \(I\) and \(A_{I,J}\).
This verifies the sign convention and the common row replacement signs for both graphs.
Normalization divides absolute full column minors by \(D\), giving (4) and the bound \(L^h\) through order \(k+h\).
For \(\rho\le1/4\) the second pivot has modulus at least \(3D/4\).
Each replacement pair satisfies \(|b|\le LD\) and \(|b+b'|\le\rho D\), so the ratio difference is at most \(2L\rho\) entrywise and the frame difference has norm at most \(8dL\rho\).

For invertible \(A\), even \(d\) gives equal output determinants before normalization.
Hence \(\det(Y'Y^{-1})=a/a'\) lies within \(1/3\) of \(-1\).
If \(s_1(Y)\ge32d^2L\rho\), the perturbation of the identity has norm at most \(1/(4d)\), so expansion of the product over eigenvalues bounds the distance of the determinant from one by \(e^{1/4}-1<1/2\).
These disks are disjoint.
For \(s_1(Y)\le1/2\), the identity pivot gives \(\|Xu\|\ge\sqrt{3}/2\) on a unit minimizing vector, so \(Y=AX\) yields \(s_1(A)\le2s_1(Y)\).
Otherwise \(64d^2L\rho>1\).
Singular \(A\) and \(\rho>1/4\) give the first estimate directly.

The input projection of the relation has dimension \(d-h\) and lies in \(\ker U^{\mathsf T}\), so equality holds.
The perpendicular output representative is linear and unique.
The extension by zero on \(\operatorname{ran}\bar U\) is legitimate because this is the Hermitian orthogonal complement of the input space.
Both mixed pairings vanish by \(U^*Y_0=0\) and \(Y_0\bar U=0\), extending skew symmetry from the input space.
Since \(U^{\mathsf T}\bar U=I_h\), the rescaled columns converge to the claimed full frame.
The signed swap on the graph replaces \(s\) by \(-s\).
Multilinearity and rank bound the degree by \(h\), so the common factor \(s^{-h}\det[V,\bar U]\) retains only the coefficient of degree \(h\), with sign \((-1)^h\) even when that coefficient vanishes.
Any further change of frame scales both sides equally.

For projection distance \(\epsilon<1\), projection onto the relation has trivial kernel on the graph and the frame error has norm at most \(2dL\epsilon\).
For \(j\) perturbed rows there are at most \(\binom dj d^j\) terms of size at most \((2dL\epsilon)^j L^{1+j}\), since the replacement coordinate rows occur in the pivot and repeated rows contribute zero.
The sum is at most \(L(e^{2d^3L^2\epsilon}-1)\).
For \(2d^3L^2\epsilon\le1\) the two coordinates therefore cost at most \(8d^3L^3\epsilon\) together, and their signed sum vanishes on the projected frame by (5).
For larger distances, including one, \(\rho\le2L\le4d^3L^3\epsilon\).
Odd relations exist, for example with inputs perpendicular to the first coordinate and outputs in its span.
Taking the infimum requires no closest frame or positive lower bound on the distance.
Finally \(\log p=\log64+6\log d+3\log M=o(N)\) in the stated regime.

The cited proposal contains the signed sums through one order past its singular value cutoff.
Its proposed exterior norm comparison is unused here and was outside this review.
The proof supplies its own estimates by elementary matrix calculations and uses no unresolved external result.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0422_v1.md#statement) | Both inequalities, the integer rank allowance and the logarithmic cost. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0422_v1.md#chart) | Entire proof from adjacent orders and pivot normalization through the infimum. |
| [Finding](#finding) | [Output determinant](../../claims/Yin_C_F0422_v1.md#lower) | Common pivot, determinant sign and least singular value estimate. |
| [Finding](#finding) | [Vertical relation](../../claims/Yin_C_F0422_v1.md#odd) | Complex bilinear pairing, limiting frame and parity of all coordinates. |
| [Finding](#finding) | [Perturbation](../../claims/Yin_C_F0422_v1.md#upper) | Projection, determinant expansion and both distance ranges. |
| [Finding](#finding) | [Proposal](../../ledger/Yin_L_F0080_v4.md#minors) | Attribution of the choice of signed sums only. |
