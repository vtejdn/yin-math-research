---
author: Yin
---
# Independent review of the five-dimensional obstruction to logarithmic limits

## Finding

At 2026-12-22T03:40 UTC I found that the [argument of C1217 v1](../../claims/Yin_C_A1217_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1217_v1.md#statement), including the uniform bound (2) and the affine separation (3).
I inspected the working file with Git content hash `a6919a27f12dc80824e791fedabfda9634f6cd66` for Yin in a separate agent context with no role in proof development or repair.
I received the fixed claim, access to the mathematical inputs, the applicable rules and the human scope.
I formed my initial findings before reading assessments or prior reviews and received no proposer discussion or defense.
This review makes no Task completion judgment.

### The module, its rank and the iterates

Each \(N\) maps the top into the last three coordinates and kills the last two.
Only \(N_t\) reaches the middle coordinate or acts nontrivially on it, so \(N_t^2\) is the sole nonzero quadratic product and all cubic products vanish.
The inverse polynomial in the claim therefore gives the stated actions of the three selfadjoint letters.
Multiplication by the displayed form matrix on the left makes each \(N\) Hermitian.
The form is invertible, so each generator preserves it and the rectangular adjoint is the ordinary conjugate transpose up to invertible factors.
This proves symmetry of rank without requiring positivity of the form.

The images span \(JM\) and the joint kernel is \(K\) as stated.
Adding the two diagonal matrix unit relations gives \(S=R\), and commuting with the first diagonal unit and the exchange matrix forces a scalar.
The surjection induced by \(t\) propagates the scalar to \(JM/K\).
An idempotent with scalar zero has cube zero, and the same argument applies to its complement when the scalar is one.
Thus \(M\) is indecomposable.
The generators and inverses give finite presentations on both the module and its right dual as in C990, so its affine weight exposes \(r\).

The four nonconstant actions are independent, and their coefficients transform under the adjoint by conjugate transposition.
In particular the compressed \(t\)-coefficient for \(X^*\) is the adjoint of the one for \(X\).
In the Schur correction for \(X^*X\) both off-diagonal factors already have degree at least one.
Only their linear terms and the constant part of the pivot inverse can survive, cancelling \(B^*B\) because \(P_0\) is square and invertible.
The remaining \(D_F^*D_F\) has rank \(k_X\) and \(t^2\) has rank one.
The formula also holds with no pivot or with an empty remaining block.

On \(JM\) the three diagonal copies of the scalar matrix contribute \(3p_X\), and the only additional image modulo the bottom range comes from the middle kernel via the compressed \(t\)-coefficient.
The projection of \(\operatorname{im}Y\) to the top costs at most \(2p_Y\) further dimensions after applying \(X\).
Adding the estimate for \(Y^*X^*\) gives \(10r(XY)\le5p_X+5p_Y+k_X+k_Y\), exactly (1) by (4).

C1213 applies to the pullback along \(A\to A/J^3\) since the Gram identities are imposed in \(A\).
For the first iterate the dual numbers retain just \(P\) and \(D\) with \(t\) acting by \(s\).
Their rank \(2p_X+k_X\) plus \(3p_X\) from the trivial summands gives \(5r_1(X)\).
This module is killed by \(J^2\), and the symmetry of \(p_X,k_X\) verifies the hypothesis of the realization in C1213.
The linear term \(P^*D+D^*P\) compresses to zero on \(\ker(P^*P)=\ker P\), giving augmentation from the second iterate onward.
Every fixed group algebra matrix has uniformly bounded norm on unitary triples.
Thus C1212 applies to the realized ranks, including both Gram comparisons and the product inequality at each halving of the scale.

### The common projection

The three maps from top to bottom have image lines spanned by \(b'\) and \(a'\pm b'\).
Each misses the range of \(t\) except at zero and is killed by \(t\) on the left.
This gives all of (5), and cancellation of \(y,z\) in (6) holds before representation.

I checked C1146 (9) with summed trace.
Intersecting the low singular subspaces gives the sum estimate and taking the kernel of a perturbation gives the rank error.
Positive tails agree under adjoint, so a one-row matrix costs at most \((\log 2)/L\) per shifted tail integral even with two input columns.
The product estimate follows by restricting the right factor to its low subspace and using the norm of the left factor, with adjoints for the reverse order.

For \(T\) the three powers give exactly the three integrals of \(\phi_j\), including order infinity on the kernel.
The nonnegative function \(g\) has integral at most \(5\epsilon\).
Below and at \(\alpha\) the error in replacing \(\phi_1\) by \(2/3\) equals \(g/3\).
On \((\alpha,1/2]\) the ratio \(\phi_1/g\) is bounded by \(197/9<22\), and above \(1/2\) the two functions agree.
Hence \(|\tau(\pi)-3/5|\le(333/2)\epsilon\), sufficient for (7).

The part of \(TH\) with singular values strictly above \(e^{-\gamma L}\) has rank at most \(100\epsilon\).
Two applications of the inverse on \(\pi\) increase the norm of the remaining part by a factor of at most \(e^{2\alpha L}\), which leaves \(W\) contractive since \(2\alpha<\gamma\).
The row factor has norm at most \(\sqrt2\).
Using the tests for \((T\ \ H)\) and \(T\) in (9) loses at most \(102\epsilon+3(\log 2)/L\).
Selfadjointness gives \(\int_0^{1/2}N_H=B_L(H^2)/2\).
The deficit from \(\tau(Q)\) on the upper half for \(QH\) is therefore at most \((100+105+1/2)E\), while the total tail difference for \(H,QH\) is at most \(106E\).
On \([1/2,\beta]\) the first integral bounds \(\delta(\tau(Q)-N_{QH}(\beta))\) from above.
On \([\gamma,1]\) the second integral bounds \(\delta(N_H(\gamma)-\tau(Q))\) from above because \(N_H\) is increasing and \(N_{QH}\le\tau(Q)\).
Since \(N_{QH}(\beta)\le N_H(\beta)\), these give the bound \(31600E\) in (10).

The part of \(H-HDH\) above the small norm cutoff has precisely the band \(e^{-\gamma L}<|H|\le e^{-\beta L}\), matching the strict tails in (10) even at atoms.
On compressing \(HDH\), the two terms containing \(R\) after grouping cost at most \(200\epsilon\) in rank.
The norm of \(VDV^*\) is bounded by \(e^{-[2(\gamma-\alpha)-\beta]L}\).
The three compressions use the same \(\pi\), so (6) costs at most \(96000E\) in rank and \(4e^{-\lambda L}\) in norm.
Here \(\lambda-2\alpha=29/300\), and \(20(29/300)>\log4\).
The lower bound on \(\pi T^2\pi\) excludes a nonzero meet of \(\pi\) with the kernel of the rank term.
The trace dimension bound gives \(3/5\le96200E\) for \(L\ge20\), which implies (2).
For smaller \(L\) the term \(1/L\) alone suffices.

### Convex separation and evidence

Finiteness of the tests permits passing their maximum to a pointwise limit along any defining net.
By C990 the residual rank has mass \(1-w_M(s)\), so on every one-row test both that residual and \((1-w_M(s))r\) lie in the same interval of this length.
Thus (2) bounds the weight away from one on each limit.
Continuity and affineness extend the weight bound to the closed convex hull, where \(r\) cannot occur since \(w_M(r)=1\).

I checked the four input arguments at these uses and compared the coverage in [R1163](Yin_R_A1163_v1.md#finding), [R1164](Yin_R_A1164_v1.md#finding), [R1098](Yin_R_A1098_v1.md#finding) and [R948](Yin_R_A0948_v1.md#finding).
For C1212, C1213 and C1146, restoring the initial selector and omitting the later decision in memory reproduced the reviewed hashes.
In C990 the [dimension identities for projected equations](../../claims/Yin_C_A0982_v1.md#dimension-calculus-on-all-modules) apply on all modules, so the composition series estimate gives the residual rank on the full rank space.
I reused the source evidence for the [rank axioms](../literature/JZLA20/Yin_U001.md#rank-and-closures), [bounded determinant multiplicativity](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) and [rectangular singular value estimates](Yin_R_A1164_v1.md#finding) without a fresh inspection of the original works.
I found no unresolved mathematical or source issue at these uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1217_v1.md#statement) | All module and rank assertions, every rectangular product test and iterate, the uniform finite obstruction and separation from the closed convex hull. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1217_v1.md#argument) | Whole proof including the radical calculation, realization of the first iterate, tail bounds, common compression, constants and residual rank estimate. |
| [Finding](#finding) | [C1212](../../claims/Yin_C_A1212_v1.md#statement) | The two zero-cost spectra, unitary growth bound, rank axioms, adjoint symmetry, product inequality and change of scale for limits along nets. |
| [Finding](#finding) | [C1213](../../claims/Yin_C_A1213_v1.md#statement) | Both Gram comparisons on the free group algebra for the pullback through the third power of augmentation and the square-zero realization of the first iterate. |
| [Finding](#finding) | [C1146](../../claims/Yin_C_A1146_v1.md#decision-reviewed-logarithmic-orders) | Tail integral (9), low spectral projections, rank perturbations, threshold shifts and bounded products for the scalar and one-row tests. |
| [Finding](#finding) | [C990](../../claims/Yin_C_A0990_v1.md#decision-reviewed-finite-weights) | Finite presentations, exposure, continuity and affineness of the weight and positivity and mass of the residual on arbitrary normalized ranks. |
