---
author: Yin
---

# Independent review of the uncut critical determinant away from both axes

<a id="off-axis-whole-proof"></a>
## Finding on the original integer law

Review performed on 2026-12-01T20:59 UTC for Yin.
The reviewer had independently inspected the geometric comparisons in earlier critical-tail claims and did not develop the present single-pulse, symmetry, or leading-coefficient argument.
The inspection used the fixed v2 and the fixed inputs below, without the working draft, developer discussion or a prior review of this version.
For each fixed \(z\) with \(\Re z\,\Im z\ne0\), the ordinary normalized logarithm for the stated original uncut \(k^{-4}\)-mass model converges to \(u(z)\) in probability at all dimensions and almost surely along the whole dyadic sequence under each coupling.
Under every allowed coupling its full dimensional almost-sure limsup equals the same value.
The proof gives a separate probability-one event for each fixed point.
It leaves the imaginary-axis resonances and the full scalar-polynomial Task open.

### The real perturbation on the full Fock space

The operators \(x,y,w\) in the word basis are the corresponding real prefix-creation operators plus their adjoints.
A rank-one real perturbation of \(A=2+x\ge0\) has at most one negative direction since the codimension-one subspace perpendicular to the vacuum retains a nonnegative form.
This statement also bounds the rank of the negative spectral projection in infinite dimension by testing any two vectors in its range.
Take \(S=|A_t|^{1/2}\), the involution \(J=I-2{\bf1}_{(-\infty,0)}(A_t)\), and \(C=SB_tS\).
The factors \(S,JSB_t\) have products \(A_tB_t,JC\) in the two orders.
At a nonzero eigenvalue the second factor acts injectively on its eigenspace and sends it to the eigenspace of the reversed product.
The form \([v,u]=\langle v,Ju\rangle\) makes \(JC\) selfadjoint for this form.
Eigenvectors at any two upper-half-plane eigenvalues, including the same eigenvalue, therefore pair to zero since \(\bar\lambda-\mu\ne0\).
The projection of their span to the negative subspace is injective, as a vector in its kernel has \([v,v]=\|v\|^2\).
Thus there cannot be two distinct upper-half-plane eigenvalues.
Complex conjugation fixes the real factors.
Parity of the count of the letter \(y\) in a word leaves \(x,w,P_\Omega\) fixed and conjugates \(B_t\) to \(-B_t\), with \(A_t\) fixed.
The spectrum of eigenvalues off both axes would consequently contain \(\lambda,-\bar\lambda\) in one half-plane and their conjugates in the other, distinct by the two strict assumptions.
This excludes precisely the point eigenvalues needed for the finite-rank determinant test.

### Physical compression and degree at infinity

Cyclic exchange with \(A^{1/2}BA^{1/2}\) gives bounded inverses for \(AB-z,BA-z\) even though \(A\) reaches zero.
Writing these as \(R,R'\), direct multiplication in the two equations gives the four blocks \(RA,-R,-zR',BR\) for the inverse of \(\left(\begin{smallmatrix}B&I\\zI&A\end{smallmatrix}\right)\).
The features \(U=((\Omega,0),(y\Omega,0),(0,\Omega))\) are independent.
A pulse changes the upper-left block by \(t(P_\Omega y+yP_\Omega)\) and the lower-right by \(tP_\Omega\).
So the exact update is \(tU J_3 U^*\), with \(J_3\) the exchange of the first two features and the identity on the third.
If \((I+tJ_3G_z)a=0\) for \(a\ne0\), then \(K_z^{-1}Ua\ne0\) is killed by the perturbed \(K_z\).
Its upper coordinate \(f\ne0\) since \(g=-B_t f\), and \(A_tB_t f=zf\).
An off-axis center therefore excludes every real root of \(p_z\), without an assertion about invertibility on the continuous spectrum of a perturbed operator.

Independently, if \(G_z a=0\), then \(K_z(f,g)=Ua\) has \(f\perp\Omega,y\Omega\) and \(g\perp\Omega\).
The first component paired against \(f\) gives \(\langle f,g\rangle\in\mathbb R\) because \(B=B^*\).
The second component paired against \(g\) has zero right-hand side and gives \(z\langle g,f\rangle+\langle g,Ag\rangle=0\) in the convention conjugate-linear in the first variable.
Since the first scalar product is real and \(\Im z\ne0\), both terms vanish.
Zero quadratic form for \(A\ge0\) implies \(g\in\ker A\).
The kernel projection is zero by the atomless semicircle and the faithful vacuum trace of its von Neumann algebra in this representation.
Then \(zf\in\mathbb C\Omega\), whence \(f=0\) and \(a=0\).
The cubic coefficient \(\det(J_3G_z)\) is nonzero at every nonreal center.
For two reflected endpoints the feature exchange diagonalizes to signs \(+1,-1\) on identical triples in the limiting compressed matrix.
Consequently \(Q_z=p_z(t)p_z(-t)\) has exact degree six and its quotient in modulus by \((1+|t|)^6\) has a positive infimum over the whole real axis at each off-axis center.
No coefficient certificate at \(i\) enters this argument.

### Independent base and uniform endpoints

The critical flag above \(T=K_z\sqrt N\) has probability \(O_z(N^{-3/2})\).
Choosing all independent conditional-small integers, independently of the flag graph and flagged tails, realizes the given law and the independent base on every size marginal.
The conditional variance below \(\sqrt N/\log^3 N\) is at most \(1+o(1)\) after scaling.
The norm of that part is at most \(2+o(1)\) at each fixed tolerance, and the strip above it has maximum degree at most two outside \(O_z(N^{-1/2}\log^{27}(N+3))\).
Thus \(A_{0,-}\) has arbitrarily small fixed upper norm by choosing \(K_z\) small.
The two sign colors have the stated bounded norm guards.
The cyclic negative-subspace inverse argument of v9 works for every nonreal \(z\) at this cutoff and gives uniform physical and two-channel inverse norms.
One can also transfer the ordinary starting log from the zero-at-flag comparison in v7: both backgrounds satisfy the inverse and norm guards, while they differ in the physical polynomial by rank at most six times \(O_z(\sqrt N)\) on the flag-count guard.
A fixed clipped log on the common compact singular range then changes its normalized integral by \(O_z(N^{-1/2})\).
The free target is finite by its bounded inverse.

Suppressing all collisions keeps a uniform isolated endpoint set conditional on size by permutation invariance.
The expected number of suppressed edges there is \(O_z(1)\) by the count \(O(N^3 N^{-3})\).
The entire original flag count is \(O_z(\sqrt N)\) with exponentially small failure.
For the nine matrices in the feature formula, all norm guards at general \(z\) hold with constants depending on it.
Approximating the rational inverse via the positive singular square uses complex coefficients and its adjoint.
At a fixed tolerance each approximating word still has fixed degree.
Truncation at \(N^\alpha\) costs \(O(N^{-\alpha})\) in expected normalized squared Hilbert--Schmidt error, and the rooted-word mean and variance errors are \(O_d(N^{-1/2+2d\alpha})\), with \(\alpha>0\) chosen small after the degree.
These are the fixed-accuracy marginal estimates for an independent uniform pair; they give some strictly positive power at each prescribed accuracy after Markov and the finite union.
Count failing pairs before the further geometry selection, when a uniform matching edge indeed has that marginal.
The fourth-trace proof for principal restrictions of bounded complex matrices uses absolute squares for the two- and three-site terms.
At threshold \(N^{-1/8}\) it discards \(O_z(N^{1/4})\) edges in expectation and leaves off-diagonal operator norm \(O_z(N^{-1/32})\) except with probability \(O_z(N^{-1/8})\).
Further restriction can only decrease this norm.
In combination these give \(\mathbb E[{\bf1}_{\rm guards} B_N]/T=O_z(N^{-c_z})\) for some \(c_z>0\), with \(B_N\) counting suppressed edges.
Every choice here precedes the draws of all actual tail amplitudes.

### Restoring all original signed integers

At each retained pair the exact on-site coefficient error on division by \((1+|t|)^6\) is at most seven times its prescribed tolerance, uniformly over all real \(t\).
Choose that tolerance using the strictly positive infimum above.
The rescaled block has a bounded norm and determinant bounded away from zero, hence a positive least singular value by the product of its six singular values.
The matrix determinant lemma on all genuine pairs gives \(F=I+(J_3\otimes\Lambda)G_E\) and each pair of \(S=I_3\otimes(I+|\Lambda|)\) is \((1+|t_e|)I_6\), where \(t_e=(M_e-M_e^0)/(\sigma\sqrt N)\).
The factor \(S^{-1}(J_3\otimes\Lambda)\) is a contraction.
The full scaled matrix thus differs from the block diagonal comparison by \(O_z(N^{-1/32})\), whatever the sizes of the actual retained integers.
Its determinant has downward log cost \(O_z(\sqrt N)\) and \(\det S\ge1\).

On the good starting state expose the other actual integer tails one by one in a predetermined order.
Their conditional laws stay independent of all retained values and selections.
The ratio polynomial in the next raw integer has degree \(d\le6\) and value one at the previous base integer \(m^0\).
If \(d=0\) there is no failure.
Otherwise a modulus below \(N^{-24}\) implies for some root \(w\) the inequality \(|m-w|<N^{-4}|w-m^0|\), also accounting for an exact new zero.
Using \(|m^0|\le T<|m|\) implies \(|m-w|\le4N^{-4}|w|\) and \(|w|\ge T/(1+4N^{-4})\) for large \(N\).
There are at most \(O(1+N^{-4}|w|)\) integers in this complex disk, each with conditional signed-tail mass at most \(C T^3 |w|^{-4}\).
The first-failure union probability is bounded on average by \(C(N^{-4}+T^{-1})\mathbb E[{\bf1}_{\rm guards} B_N]\), which decays by a power and is summable on all dyadic dimensions.
On success the original normalized downward cost is \(O_z(N^{-1/2}\log N)\).
The base convergence, directly summable dyadic guard failures and Borel--Cantelli require no independence across sizes.
The established regularized finite-variance upper bound applies almost surely to the actual original sequence under each coupling, and hence to its upper marginal deviations as well.
These comparisons prove the stated three assertions for the true ensemble.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Critical off-axis determinant](#off-axis-whole-proof) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Critical off-axis determinant](#off-axis-whole-proof) | [Exact v2 statement](../../claims/Yin_C_F0380_v2.md#statement) | Original critical model, each fixed off-axis center, marginal convergence, whole dyadic convergence and full limsup. |
| [Critical off-axis determinant](#off-axis-whole-proof) | [Single-pulse symmetries](../../claims/Yin_C_F0380_v2.md#argument) | Negative index, cyclic eigenvector transfer and two involutions in the full Fock representation. |
| [Critical off-axis determinant](#off-axis-whole-proof) | [Compressed leading coefficient](../../claims/Yin_C_F0380_v2.md#pulse) | Actual update, absence of real zeros, faithful positive form and exact cubic and sixth degrees. |
| [Critical off-axis determinant](#off-axis-whole-proof) | [Independent selection](../../claims/Yin_C_F0380_v2.md#geometry) | General-center base, fixed coefficient confidence, true normalization and uniform all-amplitude comparison. |
| [Critical off-axis determinant](#off-axis-whole-proof) | [Stopped recovery](../../claims/Yin_C_F0380_v2.md#return) | Remaining genuine integer tails, inclusive zero failure and every-coupling consequences. |
| [Critical off-axis determinant](#off-axis-whole-proof) | [Small fixed base](../../claims/Yin_C_F0373_v7.md#critical-recurrence) | Choice of cutoff depending on the point and the ordinary background convergence in both modes. |
| [Critical off-axis determinant](#off-axis-whole-proof) | [Physical inverse](../../claims/Yin_C_F0373_v9.md#physical-tail-space) | Bounded cyclic inverse without a lower spectral gap for the first factor. |
| [Critical off-axis determinant](#off-axis-whole-proof) | [Matching restriction](../../claims/Yin_C_F0373_v11.md#geometry) | Uniform independent sample, fourth trace for complex entries, suppressed count and preserved norm. |
| [Critical off-axis determinant](#off-axis-whole-proof) | [Pulse features](../../claims/Yin_C_F0373_v12.md#edge) | Genuine reflected update and two-channel ratio. |
| [Critical off-axis determinant](#off-axis-whole-proof) | [Uniform sampled accuracy](../../claims/Yin_C_F0373_v13.md#uniform-pair) | Fixed polynomial approximation in the inputs and adjoints, rooted word rates at an independent pair. |
| [Critical off-axis determinant](#off-axis-whole-proof) | [Preselection](../../claims/Yin_C_F0373_v13.md#selection) | Tail-independent masks and expectation estimates. |
| [Critical off-axis determinant](#off-axis-whole-proof) | [All-amplitude scaling](../../claims/Yin_C_F0373_v13.md#all-amplitudes) | Matrix determinant and singular-value comparison on true pairs at unrestricted magnitude. |
| [Critical off-axis determinant](#off-axis-whole-proof) | [Original upper bound](../../claims/Yin_C_F0186_v4.md#statement) | Upper limit at every size and coupling for the stated fixed polynomial. |
