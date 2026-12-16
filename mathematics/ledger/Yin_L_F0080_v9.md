---
author: Yin
---

# What the first singular logarithm measures when a small block has large entries

<a id="results"></a>
## The scalar affine case

On 2026-12-15 UTC Yin's lead agent and strategy agents pursued [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) after the [common compression and central cube proposal](Yin_L_F0080_v8.md#cube).
The [first-index proof](../claims/Yin_C_F0446_v1.md#decision-affine-reviewed), [independently checked](../audits/reviews/Yin_R_F0450_v1.md#finding), uses a pair of applications of the same cube estimate.
An excess of large two-site minors would give many usable external rows.
After excluding this excess, a positive fraction of actual marked edges violating a skew relation would give a central change on which that relation is forced at all removed marks.
The resulting deterministic phase contradicts the equations on a compact annulus.
This gives weak convergence and the offset formula under (L-off), (D-trunc) and almost-sure negligibility of the combined diagonal positive logs truncated at \(\log n\).

The [random star](../claims/Yin_C_F0447_v1.md#decision-star-reviewed) from the diagonal strategy investigation has [independent review](../audits/reviews/Yin_R_F0451_v1.md#finding).
At \(O(n/\log n)\) exceptional sites it rules out removing the last hypothesis for a universal almost-sure diagonal offset whenever the coefficient directions span the complex plane over the reals.
At the exceptional sizes the ordinary square can even split off as a direct summand, leaving its weak limit unchanged.
In particular we have a reason to compare **differences** of logarithms in the spectral parameter.
Requiring every small physical compression to have a small negative singular log sum would exclude this example.

<a id="two"></a>
## Measuring only the variation of a loss

The lead proposes using the [local Schur estimate](../claims/Yin_C_F0435_v1.md#statement) with a sharper target.
Eliminate the exceptional sites \(T\) and write \(S=P-K\) on the ordinary sites, where \(P\) has polynomial norm and \(K=B H^{-1} C\) with \(H=X_{T,T}-zI\).
The [bordered coefficients](../claims/Yin_C_F0403_v2.md#minors) already control the variation of \(\log|\det H|+\sum\log^+s_i(K)\) in terms of \(|T|\).
Try to control the negative singular logs of \(S\) by measuring their variation on two further small spaces.

A useful bounded representation should be
\[
     G=\binom{I}{K^*},\qquad A=G(I+KK^*)^{-1}S .
\]
Use \(\operatorname{ran}G\) as its target.
The norm of \(A\) is at most \(1+\|P\|\).
The inverse on its range is the restriction of \(S^{-1}G^*\), whose second block is \(S^{-1}P-I\).
Thus the first \(O(\log n)\) negative logs should be comparable with those of \(S\) up to a total \(O((\log n)^2)\).

Take a small ordinary space \(V\) approximating right vectors.
Measure the first logarithms on \(A|_V\), then use the map from \(V^\perp\) to the orthogonal complement of \(AV\) in the target, with output projected there.
Use its adjoint on the projection of \(GW\) for a second small space \(W\) containing \(\operatorname{ran}B\).
If the first loss is \(t\) and \(A|_V\) records \(r\), a left bottom vector at precision \(e^{-t}\) projects onto \(AV\) with norm at most \(e^{-t+r}\).
Consequently when \(r\ge t/2\), approximation on the left with error \(e^{-t/2}\) could suffice to measure the missing \(t-r\).
An upper bound on the combined loss should follow from a triangular inverse in exterior powers.
For both measurements try to represent the norms by quotients of minors of polynomial matrices in \(z,\bar z\) of degree \(O(|T|+\dim V+\dim W)\).
This would allow arbitrary sizes of the corrections and require no lower bound relating their coefficients to the diagonal.

<a id="precision"></a>
## The accuracies to test

The [removal of variable exceptional coordinates](../claims/Yin_C_F0434_v1.md#statement) would still allow \(n^{1/50}\) families with initial subspace dimension \(n^{1/10}\).
Use disks of radius \(n^{-1/200}\) and a much larger concentric disk on which the relevant normalized minors have small upper exponents.
If a holomorphic function bounded on the larger disk has size at most \(e^{-t}\) on a fixed fraction of the small one, its Taylor polynomial at order \(O(1+t/\log n)\) should suffice for a bound on the small disk with additive loss \(O(1+t/\log n)\) in the exponent, apart from the original normalization error.
The sum of such losses can be negligible as the crude total negative log sum should be \(o(n\log n)\) in area even without the truncation at \(\log n\).

In the [graph recovery](../claims/Yin_C_F0429_v1.md#formulas) use a much lower log threshold for small multipliers than in the fixed-exponent proof.
The short propagation paths then cost little.
In the branch using many small multipliers one can iterate for a larger power of \(\log n\).
There are no selected roots in that branch.
Count signs separately per sample after fixing the common lists, so its higher degree is paid only for pool variables.
This might give the full precision of each singular scale from the second onward, up to an admissible additive error.

For the leading loss \(t>2b\) with \(b\) the second loss, try to get half the exponent on **both** sides of the [two-class argument](../claims/Yin_C_F0437_v1.md#classes).
The common minor \(d H_{ii}\) is independent of changes at the external row.
If \(|H_{ii}|\) is at least subexponential, the square-root loss from matching two factors may be compensated by division by \(H_{ii}\) in the two change equations.
For small \(|H_{ii}|\) use a separation of the two factors at scale \(e^{-t/2}\).
When both tests fail the error from proportionality in the [two-site argument](../claims/Yin_C_F0440_v1.md#minor) would have to absorb \(e^b\), while terms from a determinant of size \(e^{-t}\) can cost \(e^{2b}\).
If \(t\le2b\), the second-index approximation might already supply the required half precision.
These are proposed tests, with the choices of the ordinary square and the quantitative estimates still to verify.

<a id="channel"></a>
## An alternative proposal for matrix coefficients

A second strategy agent proposes observing one rank-one noise coefficient in a matrix affine form
\[
                 X=A_0+\sum_j B_j x_j,\qquad B_1=a b^{\mathsf T}.
\]
Assume [strict expansion](../claims/Yin_C_F0424_v1.md#statement) for \((A_0-zI,B_1,\ldots,B_g)\) at generic \(z\).
Independent channel bases on source and target turn this mark into a one-coordinate change in each orientation.
One would first need visibility for each scalar functional of a flattened frame.
In the [rectangular test](../claims/Yin_C_F0417_v2.md#flat), constrain the input at a set of sites to the kernel of one such functional and use a much smaller disjoint test set for the random cross term.
The additional codimension should pay for the selection of the constrained sites and the net of functionals.
This requires quantitative uniformity after erasures.

A way to lift a compression of \(b^{\mathsf T}y\) to one for \(y\) would be to study the matrix \(O\) with rows \(b^{\mathsf T}X^j\), \(0\le j<q\), at channel size \(q\).
The right kernel over the free field is \(X\)-invariant by stabilization of the left row spans.
Try to find a nonzero scalar polynomial \(p\) with \(p(X)\ker O=0\).
For a rational column \(U\) of that kernel, evaluate \(b^{\mathsf T}X^j U=0\) at upper triangular pairs of matrix tuples with fixed first tuple \(A\), variable second tuple \(Y\) and a single rectangular input on the upper right.
The corresponding upper block of \(U\) is a finite sum of terms with the rectangular input between a fixed left factor and one right factor depending on \(Y\).
In the series with variable \(t\), try to solve for \((1-tX(Y))^{-1}U(Y)\) over \(\mathbb C(t)\) in terms of those finitely many right factors.
To get full rank on the left, first use nilpotent word shifts for \(A\) to obtain the rows from the normalized coefficient tuple, then pad and perturb into the rational domain.
A common denominator could give \(p\).

For the finite matrices compare the low space of \(O_N\) at \(\sqrt{\epsilon_N}\) with that of the stack of \(O_N,p(X_N)\) at \(\epsilon_N\).
For a slowly decreasing cutoff these should have the same dimension up to \(o(N)\), and projection from the latter to the former loses at most \(\sqrt{\epsilon_N}\) in norm.
Truncating \(p(X_N)\) at \(\epsilon_N^{-1/4}\) should then make its action on the former small up to rank \(o(N)\).
An approximate eigenvector with observed part in a small space \(V\) would lie near the sum of this low space and the inverse image of \(V^q\) under the truncated inverse of \(O_N\).
On this sum one could test \(p(X_N)-p(z)\) by compressing, taking \(p\) scaled so \(|p(z)|>1\) on a compact disk avoiding its roots.
The transfer would still need control over the growing list of indices, a treatment of compatible skew phases and a replacement for rank-one noise in the general case.
