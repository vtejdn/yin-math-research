---
author: Yin
---

# Poisson sweeping for singular evaluations and the range of deterministic limits

<a id="finding"></a>
## Independent finding

On 2026-12-27T22:00 UTC a separate agent for Yin independently reviewed the entire [candidate of 2026-12-27T21:57](../../claims/Yin_C_F0835_v1.md#decision-sweeping-candidate).
The reviewer took no part in development and received the fixed candidate, its specified inputs and the review instructions, with no development discussion, author defenses or prior review conclusions.
I checked the statement and all five argument sections against the inputs below, using the established project results at their indicated interfaces.
This review does not repeat the underlying random matrix proofs or assess completion of the full Task.

**Verdict.** The proof is valid at the stated scope.
I found no mathematical gap requiring repair and no unresolved source attribution.
The sharpness concerns the deterministic data in (3) and (4), with the additional restriction (5) when imposed.
The constructions do not establish failure for any specific independent array model.

### Sweeping and necessity

The moment computation includes the zeroth moment, so the positive kernels are probabilities.
Conjugation supplies negative Fourier coefficients on the boundary, and uniform trigonometric approximation gives both uniqueness there and weak continuity of sweeping on the closed disk.
The admissible constants defining \(c\) form a closed subset of \([0,1]\) containing zero.
The interior density is bounded below by \((1-|w|)/(1+|w|)\) in every direction.
Thus any positive interior mass forces \(c>0\), whereas an available uniform component can be moved to zero without changing the sweep.
The same lower bound on \(|w|\le r<1\) gives the claimed upper bound on its mass, with a maximizer by compactness of the fiber and upper semicontinuity on a closed set.
The boundary Jacobian \(|\kappa'(x)|=2/(1+x^2)\) transports the specified Cauchy probability to normalized arc length.
Only a point mass at \(1\) can supply an atom there after sweeping.
This excludes escape to infinity in the inverse change of variables, even when the real law has unbounded support.

For contractions the normalized traces of powers are exactly the holomorphic moments of the empirical laws, including defective eigenvalues.
For dissipative matrices the imaginary part of the quadratic form of \(D+\mathrm iI\) dominates the squared norm of the vector.
Subtracting the two squared moduli of \(D\pm\mathrm iI\) gives \(4K\) in the order used in (6).
The resolvent identity and the split at \(t>0\) bound the normalized trace norm of the difference of the Cayley transforms by
\[
  2t+(2+2t)N^{-1}\#\{\lambda_j(K)>t\}.
\]
The count divided by \(N\) tends to zero at each fixed \(t\), despite arbitrary growth of the largest eigenvalue.
Taking \(t\) down to zero and telescoping fixed powers identifies the sweep of every subsequential disk limit.
The spectrum transforms by the scalar Cayley map with multiplicities, as can be seen in triangular coordinates.
Each disk limit avoids an atom at \(1\), so each subsequence has a further weakly convergent subsequence in the half-plane.
This proves tightness.
The nonnegative imaginary parts of the eigenvalues average to \(\operatorname{tr}_N K\), giving (5) by lower semicontinuity.

### Sufficiency and integrability

In the displayed triangular construction the off-diagonal entries of \((D-D^*)/(2\mathrm i)\) are \(\sqrt{y_jy_k}\) on both sides.
Hence the rank is at most one even with repeated points, real points or a wholly real list.
Equation (6) transfers this bound to the defect of \(C\).
Replacing its exceptional singular value by one works also when that value vanishes.
The rank and norm bounds give the stated \(2l/N\) error for any word of length \(l\).
The positive moments of \(C\) follow directly from the approximating lists and the defining sweep equality.
Conjugation and reduction of words for the unitary replacement then give all star moments.
Boundedness gives weak convergence for the singular laws of each shift by polynomial approximation on a compact interval.

One may round cell counts by distributing the missing units among the largest fractional parts, with each count error at most one.
The total variation bound applies to these cell weights.
Movement to representatives is controlled separately by the mesh for weak convergence, including approximation of the boundary point \(1\) from inside.
On the half-plane the two extra integrands are nonnegative, vanish at zero and are continuous on each truncated disk.
Truncation therefore recovers their finite integrals, and sufficiently slow refinement and growth give both approximations along every required size.
The resulting trace bound includes equality at the budget.
Comparing \(\kappa(D)\) with \(\kappa(H)\) costs rank at most one and norm at most two, recovering the full real law by Fourier uniqueness and inverse transport.
Rank interlacing between \(D-zI\) and \(H-zI\) gives the asserted singular limits.
At zero budget the limiting law is real and equal to its sweep.
At any positive budget an available Cauchy component of mass at most the budget can be moved to \(\mathrm i\), which sweeps back to that component.

For (7), the difference \(|1-rw|^2-r|1-w|^2=(1-r)(1-r|w|^2)\) is nonnegative.
The regularized integrands thus admit the stated upper bound when \(r\ge1/2\), and their common integrals follow from the absolutely convergent harmonic series for fixed \(r<1\).
Dominated convergence on either finite side and Fatou on the other first give simultaneous finiteness, then equality by domination on both sides.
This also covers the extended equality when neither is finite.
The logarithms of the singular values of \(D+\mathrm iI\) are nonnegative.
Their means converge by the list approximation and determinant identity to the mean of the weak limit by (7).
Subtracting bounded truncations gives vanishing excess tails and hence uniform integrability.
The singular value shift inequality bounds \(\log^+s_j(D)\) by \(\log 2+\log s_j(D+\mathrm iI)\) in decreasing order.

### Application to the arrays

For each coupling, the simultaneous selfadjoint input covers the real and imaginary parts of every fixed power, with the original nested evaluations at singular nodes and normalized trace on \(mn\) dimensions.
Its coefficient extension by clipping and small rank comparison precedes the pathwise use of the hypotheses.
No intersection of uncountably many expression-dependent probability-one events is required.
The norm bound gives convergence of first moments for each such part in the unitary case.
The scaling changes the eigenvalues by at most \((\|A_n\|-1)_+\).
In the real case the scalar correction tends to zero, leaves the real part unchanged and gives positive imaginary parts with spectral limit \(\delta_0\).
It also preserves a zero limiting normalized imaginary trace when assumed.
The adjoint reflects the spectrum and preserves the real target.

The free positive logarithm is finite by the affine representation in the cited nested result.
For a normal free evaluation its spectral law therefore satisfies both conditions in the Brown characterization, by spectral integration even at shifts with infinite negative logarithm.
Subtracting the unit disk average is bounded on any larger disk in each finite \(L^q\).
Applied to the continuous bounded kernel with its value zero at infinity, this yields pathwise convergence and a deterministic bound for every centered norm error on a fixed disk.
Consequently all stated positive moments converge, and bounded continuous tests give the weak mean conclusion whenever the path hypotheses hold almost surely.
In the first case the missing scalar \(\int\log^+|z|\,d\nu_n(z)\) tends to zero by the norm bound, as required for ordinary potentials.

The finite tests preserve a strict violation because compression retains both vectors in the action and their inner products.
The three child equations at a Moore–Penrose node retain the orthogonal residual and the solution in the range of the adjoint, justifying the stated cost even at a rank change.
At each tested size the graph equations and witness inequalities are polynomial in real coordinates.
These tests impose no conclusion on the free law.
In the examples \(P\) projects onto the finite kernel and vanishes at the injective free evaluation.
The two tests follow from positivity of \(XPX^*\) and multiplication of a unitary by a projection.
The reciprocal semicircular law has the stated gap and divergent absolute first moment, and the imaginary sign example forces a kernel in odd order.
A boundary gap excludes any positive dominated reference component, as does a finite absolute first moment on the line.
The full-support density example has inverse-square tails and density ratio to the Cauchy law tending to zero at the origin.

### Source check

I checked the normalized sphere measure and [ABR01, pp. 12–13](../../literature/pdf/ABR01.pdf#page=20), equations (1.15)–(1.16) and Theorem 1.17, directly in the linked second edition.
The dimension-two formula agrees, and the local moment proof supplies the needed assertions independently.
I also checked [AT06, Theorem 2.7, p. 10](../../literature/pdf/AT06.pdf#page=10) in the author version.
Its diagonal \(\alpha_j+\mathrm i\beta_j^2/2\) and upper entries \(\mathrm i\beta_j\beta_k\) give exactly the stated form.
The construction verifies its own properties and needs no inverse spectral existence theorem.
I checked and accepted the characterization in [Haagerup and Schultz, Theorem 2.7, pp. 7–8](../../literature/pdf/HS07--author.pdf#page=8) for the normalized finite tracial amplification and the indicated logarithmic class.
I did not re-audit the external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0835_v1.md#statement) | Both pathwise tests, event, potential and mean conclusions, examples and deterministic scope of sharpness. |
| [Finding](#finding) | [Sweeping](../../claims/Yin_C_F0835_v1.md#sweeping) | Moment characterization, domination, interior mass bound and half-plane transfer. |
| [Finding](#finding) | [Classification](../../claims/Yin_C_F0835_v1.md#classification) | Exact sets of limits, tightness, Cayley estimates and trace budget. |
| [Finding](#finding) | [Realization](../../claims/Yin_C_F0835_v1.md#realization) | Realization in all sizes, rank, star and shifted singular laws, logarithmic identity and uniform integrability. |
| [Finding](#finding) | [Arrays](../../claims/Yin_C_F0835_v1.md#arrays) | Simultaneity, pathwise reductions, trace alternative, Brown law and convergence modes. |
| [Finding](#finding) | [Finite tests](../../claims/Yin_C_F0835_v1.md#expressions) | Witness compression, finite polynomial conditions and examples. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Full sequence, normalization and singular evaluations at the stated partial scope. |
| [Finding](#finding) | [Expression convention](../../claims/Yin_C_F0799_v1.md#statement) | Rectangular nesting, actual inverses, free algebra and triangular inputs. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#yin) | Edition and direct check of (1.15)–(1.16) and Theorem 1.17 for attribution. |
| [Finding](#finding) | [AT06](../literature/AT06/readme.md#yin-triangular) | Triangular coefficients in Theorem 2.7 for attribution. |
| [Finding](#finding) | [Selfadjoint limits](../../claims/Yin_C_F0477_v1.md#arrays) | One event under the qualitative hypotheses, all fixed expressions and free positive log finiteness. |
| [Finding](#finding) | [Brown characterization](../../claims/Yin_C_F0394_v1.md#proof) | Normal spectral law in the affiliated logarithmic class. |
| [Finding](#finding) | [Centered kernels](../../claims/Yin_C_F0510_v1.md#centering) | Continuity, boundedness and subtraction of the disk average. |
| [Finding](#finding) | [Cost](../../claims/Yin_C_F0615_v1.md#statement) | Recursive site bound with three child costs at inverse nodes. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_F0615_v1.md#argument) | One action with input and image preserved, including at singular nodes. |
