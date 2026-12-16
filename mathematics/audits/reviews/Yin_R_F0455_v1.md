---
author: Yin
---

# The bordered scalar and the common disks for a Schur complement

## Finding

At 2026-12-15T21:23 UTC I independently reviewed the entire [F0451 v1 candidate of 2026-12-15T21:21 UTC](../../claims/Yin_C_F0451_v1.md#decision-mesh-candidate) for Yin.
I was an isolated Codex reviewer with no role in developing the proof.
I formed my initial findings from the candidate, the relevant Task contracts and the necessary mathematical inputs, without earlier review conclusions, development dialogue or proposer defenses.
I then compared the applicable independent findings on those inputs.

The proof establishes (1), the bounds on \(a_n\), (2)–(3) and the deterministic list count.
Each fixed normalized complex coefficient tuple and each coupling admit one probability-one event for all the stated radii and powers.
The modification of the potential subtracts \(a_n\) and adds \(L_h/n\).
Neither of these terms is shown to vanish here.
This is an intermediate result for F0012, with no Task completion verdict.

### Size estimates

The average truncated square of the combined diagonal tends to zero almost surely.
Indeed the normalized coefficient vector gives \(\min(1,|X_{ii}|^2)\le\sum_j\min(1,|W_{j,ii}|^2)\), and bounded independent averages have summable fixed deviations.
The site events in F0450 have summable failures, so eventually \(k=|T|=o(n)\), the ordinary diagonal is bounded by one and \(N>m+1\).
The same sites work at every level.
The squared Hilbert–Schmidt expectation \(n-1\) gives summable failure for the norm test on \(X^\circ\).
The half-power estimate of F0393 applies to the zero-diagonal colors before any weak eigenvalue limit, and passes to a fixed sum by the singular value inequality.

For any error matrix with \(\sum_i\sqrt{s_i}\le C_R n\), the top \(q\) terms of \(\log(1+s_i)\) sum to at most
\[
 q\log(1+B)+C_R n\sup_{t>B}\frac{\log(1+t)}{\sqrt t}.
\]
This is \(O_R(n)\) for \(q\le n\) and \(o(n)\) for \(q=o(n)\) by taking \(B\) large after the size limit.
Thus F0398 v2 (7) gives \(|J^+(M)-nd_n|=O_R(n)\) with no condition on diagonal logs.
In the homotopy from the full diagonal, the closed radius \(n^2\) disks contain every eigenvalue by the diagonal inverse bound.
Each component retains its multiplicity and has diameter at most \(2n^3\).
Only \(o(n)\) initial entries have positive logs, so matching and shifting can lose at most \(o(n)\log(1+4n^3+R)=o(nb)\) from \(nd_n\).
The integral of the \(p\)-th power of each scalar negative log is bounded by \(2\pi\int_0^1t|\log t|^p\,dt\).
Consequently the determinant identity bounds the nonnegative \(J^-(M)\) by \(o(nb)\) in every indicated disk norm and gives \(\|U_n-d_n\|_p=o(b)\).
Outside the two finite spectra the singular values of \(S^{-1}\) in decreasing order are bounded termwise by those of \(M^{-1}\), proving the second estimate of (1).

### The limit and its scalar

For each fixed \(z\) the zero-diagonal comparison in F0397 uses the averaged (L-off) and tolerates all the stated entry directions.
At any fixed positive cutoff the combined diagonal splits into a norm error at most that cutoff and a rank error \(o(n)\).
Zero padding the compression costs rank at most \(2k\), and the correction costs at most \(k\).
Fubini thus gives the common weak singular limit almost everywhere on the disk, almost surely.
For negative logs clipped at \(L>0\), padding and deleting the first \(h\) terms change normalized clipped sums by at most \(L(k+h)/n\).
Bounded convergence gives the free clipped limit in disk \(L^1\).
The difference for two clips above \(L\) is bounded in the limit by the limsup in F0450 (4) at \(L\).
This tends to zero, so monotonicity gives an integrable free limit and the same excess bound removes the finite-matrix clip after index \(h\).

The half-power bound for \(P\) follows by compression and the bounded diagonal shift.
Since \(\operatorname{rank} K\le k\), F0398 v2 (7) with error \(P\) replaces the top \(k\) positive logs of \(S\) by \(J^+(K)\) with uniform \(o(n)\) error.
For decreasing singular values, \(s_{i+k}^\downarrow(S)\le s_i^\downarrow(P)\) whenever the left side exists.
The half-power bound therefore controls the upper tail of the remaining logs uniformly, while deleting \(k\) terms at fixed clip costs \(o(n)\).
This proves the claimed positive limit in disk \(L^1\).

For a border of size \(j\), the determinant equals \((-1)^j\det H\) times the corresponding minor of \(K\) off the poles.
Maximizing the exterior norm uses at most \(k\) singular values above one, and the norm differs from the largest entry by a factor at most \(\binom Nj\), with logarithm \(o(n)\) uniformly for \(j\le k\).
The unit-circle errors in the bordered matrices are sums of finitely many restricted off-diagonal blocks and a bounded shift.
Their half-power sums are \(O(n)\) uniformly, so the perturbation bound with \(q\le2k\) gives the coefficient upper bound by circle integration.
The leading coefficient of \(\det H\) gives the lower bound, including \(k=0\) with polynomial one.
For the polynomial attaining the maximum coefficient, the product of the leading modulus and the factors \(1+|a|\) over its roots bounds that coefficient above.
The disk \(L^1\) norm of \(\log|z-a|-\log(1+|a|)\) is uniformly bounded by polar integration for bounded roots and direct comparison for distant roots.
Together with the upper bound from the \(k+1\) coefficients, this costs \(O_R(1+k)\) in the log of the maximum value.
Thus \(n a_n\) accounts for \(\log|\det H|+J^+(K)\) up to \(o(n)\) in disk \(L^1\).
Factoring \(\det M\) now gives exactly the signs in (1).

### The simultaneous disk estimates

The matrix \(\det H\bigwedge^{N-j}S\) extends polynomially by taking the minors of \(M\) retaining \(T\) on both sides.
Moving \(T\) first gives separate row and column signs, so the restricted norm is bounded by the full exterior norm.
At points of nonzero norm a maximizing scalar matrix coefficient gives submean for the log norm, and zeros cause no difficulty.
Thus \(f_j\le J^+(M)/n-d_n=O_R(1)\).
The half-power bound leaves at most \(n/4\) singular values of \(P\) above a large fixed constant, and the correction can add at most \(k\) more.
Hence \(s_{m+1}(S)\) is bounded above eventually.
The increments \(-\log s_j(S)/n\) give \(f_j\ge f_0-O_R((m+1)/n)\) almost everywhere, enough for uniform \(o(b)\) disk \(L^1\) norms.

Here \(v=n^{-1/1600}\) and \(r^{1/2}=v^4\).
Submean gives a nonnegative smoothing error, whose integral on the enlarged region is \(O_R(bv)\) by moving the radial convolution onto a fixed cutoff.
The kernel derivative has sup norm \(O(v^{-3})\), so oscillation over \(D^+\) costs \(O_R(bv)=o(b^{-40})\).
The union over \(m+2\) errors above \(b^{-40}/4\) has area \(O_R((m+2)b^{41}v)\).
Bounded overlap of the original disks and division by \(b^{-60}\) give the stated vanishing discarded area without any overlap requirement on \(D^+\).
For the second exclusion, the proposed \(\epsilon_n b\ge1\) dominates the oscillation and the smoothed \(L^1\) norm divided by \(\epsilon_n b\) tends to zero.
One can take the tail supremum of \(\epsilon_n\) for a monotone choice.
The smoothed comparison with \(f_0\) and the upper bound then give uniform \(o(b)\) at the retained centers.
Rounding costs at most \(w/8\), so the oscillation, rounding and allowed error \(w/4\) fit inside \(w\).
Subtraction and the Lipschitz positive part give (3).
Grid spacing \(r/4\) gives coverage, bounded original overlap and order \(r^{-2}\) centers for fixed \(R>0\).
Each of a fixed number of indices and lattice values has polynomially many choices in \(b\), giving \(n^{1/100+o(1)}\) before any sample-dependent choices.
Integer enlargements suffice for all radii and finite powers by restriction and Hölder.

### Source scope

I found no unresolved substantive source dependency.
I compared the findings on [common sites and the integrated tail](Yin_R_F0454_v1.md#finding), [input tails and kernels](Yin_R_F0397_v1.md#power-tests), [weak singular convergence](Yin_R_F0401_v1.md#finding), [positive logs](Yin_R_F0402_v2.md#finding), [bordered minors](Yin_R_F0407_v2.md#finding), [component matching](Yin_R_F0437_v1.md#finding) and [smoothing](Yin_R_F0440_v1.md#finding) at the interfaces above.
Only deterministic parts of the earlier bordered, matching and smoothing arguments are needed.
I checked their use here without importing stronger diagonal hypotheses, transferring an in-probability conclusion to sample paths or re-auditing the underlying external literature.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Potential and initial losses](../../claims/Yin_C_F0451_v1.md#statement) | Both limits, scalar bounds, fixed coefficients, all couplings, radii and finite powers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0451_v1.md#proof) | Entire proof starting with the positive and negative log comparisons. |
| [Finding](#finding) | [Disk statements](../../claims/Yin_C_F0451_v1.md#disks) | Enlarged upper bounds, joint relative area, increments and fixed-length list count. |
| [Finding](#finding) | [Scalar and free limit](../../claims/Yin_C_F0451_v1.md#potential) | Clipping, rank shifts, exterior powers, polynomial bounds and signs. |
| [Finding](#finding) | [Smoothing](../../claims/Yin_C_F0451_v1.md#mesh) | Holomorphic extension, both scales, exclusions, rounding and simultaneity. |
| [Finding](#finding) | [Common sites](../../claims/Yin_C_F0450_v1.md#statement) | Same sites for every level, bounded ordinary diagonal and negligible removed fraction. |
| [Finding](#finding) | [Bordered coefficients](../../claims/Yin_C_F0403_v2.md#minors) | Coefficient definition, deterministic exterior comparison (7) and disk error. |
| [Finding](#finding) | [F0012 Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scalar intermediate scope and coupling quantifier. |
| [Finding](#finding) | [Perturbation](../../claims/Yin_C_F0398_v2.md#proof) | Zero-diagonal path bounds and (7) for full and sublinear ranks. |
| [Finding](#finding) | [Matching](../../claims/Yin_C_F0433_v1.md#compression) | Component displacement using only the off-diagonal norm bound. |
| [Finding](#finding) | [Singular comparison](../../claims/Yin_C_F0397_v1.md#weak) | Fixed-level zero-diagonal limit and arbitrary coupling. |
| [Finding](#finding) | [Integrated tail](../../claims/Yin_C_F0450_v1.md#tail) | Integrated excess for indices above \(\lceil200\log n\rceil\) on the same sites. |
| [Finding](#finding) | [Earlier mesh](../../claims/Yin_C_F0436_v1.md#mesh) | Exterior restriction, submean and smoothing with the changed norm and radius bounds. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling and averaged off-diagonal and diagonal assumptions. |
| [Finding](#finding) | [Half-powers](../../claims/Yin_C_F0393_v1.md#paths) | Zero-diagonal color estimate independent of any weak eigenvalue conclusion. |
| [Finding](#finding) | [Log kernel](../../claims/Yin_C_F0393_v1.md#kernel) | Uniform disk integrability after the bounded change in centering. |
