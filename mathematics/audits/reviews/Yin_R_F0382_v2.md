---
author: Yin
---

# Independent proof review of the zero-energy logarithm for the three-channel alternating sign pencil

<a id="alternating-ordinary-whole-proof"></a>
## Finding for the full even-dimensional determinant

Review performed on 2026-12-01T19:13 UTC for Yin.
A separately assigned reviewer outside v2 proof development examined the fixed [statement](../../claims/Yin_C_F0376_v2.md#statement), complete [argument](../../claims/Yin_C_F0376_v2.md#argument) and necessary mathematical inputs.
The reviewer had independently checked v1 on parity-dependent exact rank but had no working draft, development dialogue, author explanation or previous conclusion on this terminal argument.
The even ordinary normalized log converges in probability, the full dyadic sequence converges almost surely under every coupling, and the unrestricted almost-sure limsup equals the stated free logarithm.
Odd physical sizes remain exactly singular, and this result gives no polynomial floor on the least nonzero singular value.

### Physical guards and the fresh frame

Contraction of the three alternating tensors in the Hermitian covariance gives \(\mathcal S(T)=(\operatorname{Tr}T)I-T^{\mathsf T}\), and \(I+\mathcal S/2\) has eigenvalues \(2,1/2,3/2\) on the three stated summands.
The shift to a prefix of physical size \(M\sim N\) multiplies the native matrix by \(\sqrt{M/N}\), so the constant multiple of \(a_M\) gives the needed local projection and count bounds also on the original scale.
The scalar free law has variance two and its normalized logarithm at zero is \((\log 2-1)/2\).

For a unit channel \(e\), its orthonormal complement \(a,b\) gives the two Wigner linear forms in the squared norm of \(K(e\otimes h)\).
Orthogonality of the two left-creation ranges yields the free stacked norm lower bound \(\sqrt2-1\).
I inspected Theorem 2 and its five Wigner hypotheses on printed p. 4 of Anderson's arXiv-v3 PDF.
Real symmetric strict signs and zero diagonals satisfy those assumptions; the sum of squares is evaluated as one polynomial of the original three independent colors, without requiring the rotated forms to be independent.
The nested source theorem is used first for marginal probability.
The normalized trace bounds the finite minimum \(f\) by a constant and its minimizer has \(\|(W_a h,W_b h)\|=O(1)\).
At this minimizer the positive flip increment has a linear and a quadratic bound; the squared sums are \(O(M^{-1})\) by \(\|a_cW_ah+b_cW_bh\|=O(1)\) and \(\sum h_i^2=1\).
Flip symmetry then gives Efron--Stein variance \(O(M^{-1})\).
The fixed channel net, the full norm guard and the projection outside \(e\otimes\mathbb R^M\) yield the quantitative channel mass on every actual low vector.

For a fixed predictable orthonormal frame of size \(l=2,3\) and a fixed unit input direction, the covariance in every unit output direction is the cross-product mass of the corresponding frame combination.
Every coefficient has length \(O_l(M^{-31/64})\).
The cosine product therefore gives Gaussian decay throughout the Fourier support required at scale \(M^{-1/8}\).
The compact-Fourier smoothing kernel bounds a directional concentration probability by \(O_l(M^{-l/8})\).
A sphere net, of exponent \(l-1\), on the logarithmic norm guard gives the conditional least-value error \(O(M^{-1/8}\log^2 M)\).
Only the predictable two- or three-frame is tested.

### Initial mesoscopic comparison

The count at \(C_0 a_n\) is \(O(n^{1/32})<2h\).
If there is a gap, its largest index \(r\) is even by alternating pairing at the even initial size, and \(t_{r+1}>0\).
The consecutive lower ratios after this gap cost at most \(O(Ah^3\log N)\) on the initial retained log, also when the no-gap case takes \(r=0\).
Projecting successive fresh columns orthogonally to the previously spanned old bottom directions gives the volume bound before the corresponding signs to the original sites are drawn.
A remainder of two uses an actual two-direction principal restriction of the new physical site.
After zeroing the old bottom, its comparison complement has determinant modulus \(p_{3n-r}(K_0)\operatorname{vol}(L_b)^2\); its only exact kernel directions are the old bottom vectors perpendicular to the chosen columns.
Solving its bottom, top and auxiliary equations in that order uses \(T^{-1}\) only once.
Thus the inverse on the complement is bounded by \(N^{Ch}(1+t_{r+1}^{-1})\) with \(C\) independent of \(A\).
Restoring the old bottom perturbs by at most \(t_r<N^{-Ah}t_{r+1}\), costing at most a factor two across the at most \(3N\) positive singular factors after \(A\) is chosen sufficiently large.
Remainder zero supplies the full even determinant, remainder one the leading product omitting one singular value of the full odd prefix, and remainder two an invertible even principal minor of codimension one in the true odd prefix.
Both odd comparisons force a simple kernel for the next physical transition.

### Actual cubic and quadratic transitions

Elimination of the old invertible complement in an odd prefix gives the four-channel alternating corner.
Its Pfaffian is linear in the kernel observation \(\ell=X^{\mathsf T}u\) and quadratic in the pseudoinverse observation.
Three powers of the original normalization give \(F/N^{3/2}\), whose square multiplies the previous retained product.
In the anchor argument, \(\ell\ell^{\mathsf T}\) denotes the Gram matrix of the *linear map* from border variables to these three outputs.
Deleting \(O(\sqrt M)\) sites costs \(O(\sqrt M\,a_M)=o(1)\) in this Gram matrix.
Cauchy--Binet yields three columns with determinant at least \(cM^{-3/2}\); an anchor of norm \(O(M^{3/2})\) can realize each required axial vector.

The balanced cross block of the old \(K\) has squared Hilbert--Schmidt norm \(6|B|(M-|B|)/N\) and bounded operator norm, hence macroscopic rank at a fixed positive singular threshold.
Multiplication on both sides by the inverse of \(J=K+uu^{\mathsf T}\) preserves this lower count via the upper bound on \(\|J\|\).
Taking commutators and passing back to \(G=K^+\) costs only fixed ranks, and deleting the anchor and \(O(\sqrt M)\) sites leaves the asserted cross-panel count.
On the kernels of the two remaining linear observations, the trilinear part is exactly the tested axial component of the two-panel inverse block.
Small three-site coefficients would give norm \(O(M^{-3/2})\) there after contraction of the anchor.
The two removed kernel codimensions are at most three each.
Expanding the third axial component in the indicated coordinate order gives \(-T_{33},T_{23},T_{31},-T_{13},-T_{32}\); cyclic permutations recover all nine channel subblocks.
Their rank-six approximants would yield a rank-at-most-54 approximant for the entire cross block, contradicting its macroscopic singular lower bound.
This greedy argument survives the required site deletions and yields \(c\sqrt M\) disjoint original degree-three coefficients, unaffected by reducing powers of any sign.
The normalized interval satisfies \(2N^{-6}<M^{-4}N^{-3/2}\) eventually, so the real matching theorem gives \(M^{-1/4+o(1)}\) conditional failure.

On an even prefix the same commutator calculation needs no kernel correction; small entries of every axial bilinear form would imply cross-block norm \(O(M^{-1})\).
A fixed positive fraction of the disjoint pairs belong to one axial component, selected before the fresh draw.
The degree-two sign theorem applies at \(N^{-4}\) after the \(1/N\) quadratic normalization.
Omitting the complementary new physical direction gives the actual even principal minor with that component squared as its multiplier, and its compression bounds the leading product of the true odd matrix.
Neither transition needs an upper bound on the old inverse.

### Normalization, probability and cutoff removal

Union of the old guards costs \(O(k/n)\).
Conditional projection and matching failures over the \(O(h)\) predictable transitions cost \(O(h n^{-1/8}\log^2 n)+k n^{-1/4+o(1)}\).
With \(h=\lceil N^{1/25}\rceil\) these give a polynomially decaying total, summable on all dyadic dimensions.
The additive loss \(O(h^3\log N+k\log N)\) is \(o(N)\).
Padding the initial block changes fixed clipped logs by \(O_d(k/N)\) under the norm guard, and the \(2h\) omitted clipped logs cost \(O_d(h/N)\).
For the remaining singular values the integral of the count bound \(Cnt/t\) from \(C_0 a_n\) up to \(d\), divided by \(3N\), is \(O(d)\).
This justifies removal of that clip for the initial product with the required physical trace.
The full-size clipped upper bound and the dyadic lower bound use no cross-size independence; the odd parity is maintained throughout.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Ordinary alternating determinant](#alternating-ordinary-whole-proof) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Ordinary alternating determinant](#alternating-ordinary-whole-proof) | [Exact v2 theorem](../../claims/Yin_C_F0376_v2.md#statement) | Original zero-diagonal signs, \(3N\) normalization, even full sequence, dyadic coupling and odd parity. |
| [Ordinary alternating determinant](#alternating-ordinary-whole-proof) | [Whole proof](../../claims/Yin_C_F0376_v2.md#argument) | Guards, mesoscopic gap, both terminal comparisons and ordinary logarithm. |
| [Ordinary alternating determinant](#alternating-ordinary-whole-proof) | [Physical and channel guards](../../claims/Yin_C_F0376_v2.md#guards) | Root stability, scaling, free lower bound, strong-convergence input, variance and channel net. |
| [Ordinary alternating determinant](#alternating-ordinary-whole-proof) | [Predictable small frames](../../claims/Yin_C_F0376_v2.md#balanced) | Real two- and three-coordinate observations, characteristic functions, smoothing scale and sphere nets. |
| [Ordinary alternating determinant](#alternating-ordinary-whole-proof) | [Old gap restoration](../../claims/Yin_C_F0376_v2.md#gap) | All three remainders, volumes, actual channels, inverse estimate and relative singular-product loss. |
| [Ordinary alternating determinant](#alternating-ordinary-whole-proof) | [Full alternating border](../../claims/Yin_C_F0376_v2.md#cubic) | Pfaffian normalization, inverse commutator, coefficient recovery, disjoint supports and both real sign tests. |
| [Ordinary alternating determinant](#alternating-ordinary-whole-proof) | [Ordinary statistic](../../claims/Yin_C_F0376_v2.md#ordinary) | Near counts, removed cutoffs, predictable budget and dyadically summable return. |
| [Ordinary alternating determinant](#alternating-ordinary-whole-proof) | [Physical resolvents](../../claims/Yin_C_F0374_v1.md#statement) | Native and rescaled near projections and counts for strict signs and zero diagonals. |
| [Ordinary alternating determinant](#alternating-ordinary-whole-proof) | [Real sign matching](../literature/MNV16/Yin_U001.md#matching-rank) | External fixed-degree real Rademacher interval bound with \(c\sqrt M\) disjoint normalized monomials. |
| [Ordinary alternating determinant](#alternating-ordinary-whole-proof) | [Anderson fixed-edition theorem](../literature/And13/Yin_U001.md#and13-u001) | ArXiv-v3 Theorem 2 and assumptions (1)--(5), printed p. 4, for the squared sum of the two rotated physical forms. |
| [Ordinary alternating determinant](#alternating-ordinary-whole-proof) | [Wigner weak law and log control](../../claims/Yin_C_F0186_v4.md#log-statistics) | Fixed clips and the upper bound under the original sign law. |
