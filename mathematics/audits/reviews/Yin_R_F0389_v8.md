---
author: Yin
---

# Independent review of the simultaneous original tall-matrix lower bound

<a id="tall-deletions"></a>
## Finding on the entire domain and all allowed output removals

Review performed on 2026-12-01T22:59 UTC for Yin.
I had audited earlier physical projection and rectangular Gram material but did not develop this drift elimination, row deletion, or whole-domain proof.
I used the fixed v8, its supported raw projection input and its free and physical log-transfer inputs.
For \(k>\ell\) and the displayed pointwise \(\ell+1\) complex direction condition, the least singular value after every deletion of at most \(\delta_0 N\) whole output sites exceeds a fixed constant outside \(Ce^{-cN}\), conditionally on every independently fixed drift of arbitrary norm.
The floor is on the full complex \(\ell N\)-dimensional input space, including for atomic or line-supported true upper laws.
For the repeated fixed drift \(D\otimes I\) in the stated accretive Schur model, both ordinary normalized logarithms converge almost surely through all sizes with only the original second moments.

### Physical conditioning and dimension count

Continuity on the complex unit sphere gives a uniform lower bound \(\kappa\) on the \((\ell+1)\)-st eigenvalue of \(\sum A_c uu^* A_c^*\).
For \(Q\ge0\) of trace one a top eigenvector has eigenvalue at least \(1/\ell\), so positivity gives the stated \(\kappa/\ell\) bound with \(Q\) in place of \(uu^*\).
Fix the independent shift before performing the physical sampling.
For a deterministic input-site block \(J\), its complement \(I\) and a predetermined \(S\subset I\), the rank of the column space of \(V[I',I]\), \(I'=I\setminus S\), is at most \(\ell |I|\).
The entire remaining drift block \(F[I',J]\) costs at most \(\ell |J|\) more dimensions, regardless of its singular values.
Projecting off their joint range kills the contribution from every input outside \(J\) and every shift contribution inside \(J\).
This projection is determined by the shift and the \(I\)-by-\(I\) input arrays, so the \(I'\)-by-\(J\) rectangle still consists of independent original site and color coordinates, each in its appropriate upper or conjugate orientation.
Each raw edge can occur several times in the matrix coefficients of one such block, and is counted once in its formal domain.
Its Hermitian reflected physical edge is outside that entire tested rectangle and outside the conditioned \(I\)-by-\(I\) arrays.

For a fixed complex block vector \(g\) of norm one, the raw map at one row site has Gram matrix \(\sum_c A_c(\sum_{j\in J}g_j g_j^*)A_c^*\).
Disjoint input raw coordinates across row sites give at least \((\ell+1)|I'|\) complex singular values of the stacked unnormalized map above \(\sqrt{\kappa/\ell}\).
The projection removes at most \(\ell N\), leaving at least \(N-(\ell+1)(|J|+|S|)\ge N/2\) by the preliminary choices.
The actual supported real restriction keeps a fixed fraction: on a rotated coordinatewise real form the real part of a rank-\(d\) complex orthogonal input projection has trace \(d\), real rank at most \(2d\), and norm at most one.
There are thus order \(N\) true supported real singular values of constant order before the \(N^{-1/2}\) normalization.
The independent original block projection estimate gives a constant-width failure \(Ce^{-cN}\), with its constants uniform in the predetermined \(J,S\), the drift and its conditioned entries.
Full planar coordinates remain joint raw blocks, and taking a real support direction for a lower singular-count argument does not condition one component on the other.

### Entire complex sphere and selected deletions

For fixed \(J\), the distinct row energies in the cross rectangle are independent under the same conditioning, with mean \(|J|\sum\|A_c\|_{\rm HS}^2/N\) by the moments of the original colors.
Choose \(K\) so that Markov bounds each excess probability by \(\delta/8\); the independent indicator estimate then gives exponentially small probability of more than \(\delta N/2\) excess rows.
First union the fixed-vector estimate over all predetermined \(S\) of size at most \(\delta N\), whose entropy is at most \(cN/8\) for the chosen small \(\delta\).
Only after this uniform event do we choose \(S\) to include the actual excess rows and the desired \(R\cap I\), retaining every output used in the test outside \(R\).
This explains why the eventual data-dependent deletion does not change the conditional law used earlier.
On the retained rows \(\|L[I',J]\|_{\rm HS}^2\le K|J|\), even if the original operator, the shift or deleted entries are arbitrarily large.

In \(m=\ell |J|\) complex coordinates the real grid step is \(\epsilon/\sqrt{2m}\).
Rounding each real coordinate independently between its two neighbors with the correct mean gives total Euclidean error at most \(\epsilon\), so its possible normalized inputs lie within the retained annulus.
For any fixed retained projected complex matrix \(A\), the centered coordinate errors give \(\mathbb E\|A(g'-g)\|^2\le(\epsilon^2/m)\|A\|_{\rm HS}^2\), using \(\|A_{\mathbb R}\|_{\rm HS}^2=2\|A\|_{\rm HS}^2\).
At least one deterministic grid choice therefore has image error at most \(\epsilon\sqrt{K/\ell}\), uniformly for the actual norm-bounded retained rows.
Comparing disjoint grid cubes with the encompassing Euclidean ball gives at most \((C/\epsilon)^{2\ell|J|}\) points.
Choose \(\epsilon\) after \(K\), then the fixed number \(M\) of partition blocks after \(\epsilon\), so both deletion and net entropies fit the initial exponential estimate without a norm bound on \(F\) or the full noise.
Every unit vector has a block of norm at least \(M^{-1/2}\), and its projected output on \(I'\) equals that block's projected genuine cross image for the actual \(S\).
This gives \(c_0=a/(4\sqrt M)\) after every admissible \(R\), with at most a fixed \(M\) multiplier on the exponential exceptional probability.
Taking expectations over a random independent shift and then first Borel--Cantelli requires no cross-size independence.

### Free and physical Schur conclusions

The original weak polynomial law and eventual lower bound imply \(V^*V\ge c_0^2 I\) by free trace faithfulness for \(F=D\otimes I\).
The phase-adjusted skew-Hermitian terms of \(B_N\) drop from the Hermitian real part even when the same colors occur in \(V_N\).
Both free and eventually physical \(-e^{i\theta}S\) have real part at least \((\gamma c_0^2-b)I>0\).
This supplies the lower singular floor and bounded negative log; matrix polynomial weak convergence and the fixed-block positive-log tail control give the claimed ordinary all-size limit.
Schur elimination has constant pivot contribution \((k+\ell)^{-1}\log|\det J|\) and multiplies the normalized lower-block log by \(\ell/(k+\ell)\) at finite and free sizes.
For \(J>0\), the Gram floor is \(c_0^2/\|J\|\).
Finally the alternating example has diagonal Gram entries \(1-|z_i|^2\) and off-diagonal entries \(-z_j\bar z_i\), giving exactly \(I-\bar z(\bar z)^*\).
It has \(k-1\ge\ell+1\) positive output directions and a point-dependent deficient line when \(\ell\ge2\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Tall physical deletions](#tall-deletions) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Tall physical deletions](#tall-deletions) | [Exact statement](../../claims/Yin_C_F0385_v8.md#statement) | All complex inputs, all allowed deleted physical rows, conditional exponential tail for arbitrary independent shift and square Schur conclusions. |
| [Tall physical deletions](#tall-deletions) | [Cross rectangle](../../claims/Yin_C_F0385_v8.md#projection) | Physical conditioning, elimination of the full shift, dimension surplus and real-supported input. |
| [Tall physical deletions](#tall-deletions) | [Row energies and rounding](../../claims/Yin_C_F0385_v8.md#rounding) | Uniform over predetermined deletion sets before observing excesses, complex sphere net and selection of the witness block. |
| [Tall physical deletions](#tall-deletions) | [Schur log return](../../claims/Yin_C_F0385_v8.md#schur) | Accretivity gap, repeated colors, free trace faithfulness and both determinant normalizations. |
| [Tall physical deletions](#tall-deletions) | [Zero-frame example](../../claims/Yin_C_F0385_v8.md#example) | Alternating rectangular coefficients and moving deficient complex line. |
| [Tall physical deletions](#tall-deletions) | [Original supported projection](../../claims/Yin_C_F0367_v7.md#support) | Restricted complex map tested on genuine independent phase lines or real planes. |
| [Tall physical deletions](#tall-deletions) | [Weak polynomial limit](../../claims/Yin_C_F0186_v4.md#statement) | Fixed amplified polynomial under original finite-variance laws. |
| [Tall physical deletions](#tall-deletions) | [Positive logarithmic tails](../../claims/Yin_C_F0186_v4.md#positive-tail) | Removing the upper clip on original pathwise log integrals. |
| [Tall physical deletions](#tall-deletions) | [Free determinant normalization](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded unitriangular Schur factors and constant pivot in amplified free trace. |
