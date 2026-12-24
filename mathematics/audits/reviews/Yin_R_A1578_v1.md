---
author: Yin
---
# Small singular spaces for affine derivatives and the relation Jacobian

## Finding

At 2026-12-24T09:12 UTC I independently checked the full statement and proof of [C1618 v1 as submitted](../../claims/Yin_C_A1618_v1.md#decision-initial).
I find (1)–(4), the sharpness example and the stated consequences proved.
I was a separate reviewing agent with no role in developing the proof.
I read the fixed submission and then the cited mathematical interfaces in isolation, without proposer discussions, defenses or prior findings on this submission.
This review covers the uses of the three prerequisites listed below and makes no assessment of Task completion.

### The interval estimate and the two axes

The affine law gives the product rule on composable arrows, and reversing an arrow sends its displacement to \(-\pi(g^{-1})d_e\).
Together with the normal commuting actions this justifies both the adjoint symmetry and the use of the joint spectral measure.
For \(f(x)=x^m\), \(m\ge1\), the product rule contributes \(\sum_{j=0}^{m-1}x^jy^{m-1-j}\), including \(mx^{m-1}\) on the diagonal.
Fourier orthogonality pairs this derivative against \(\delta H\) with precisely the weights in \(\Psi(H)\).
Constants give zero on both sides of (5).
For any polynomial \(p\) take \(f(x)=\int_c^x p(a)\,da\) with \(c<-\|H\|\).
Exchanging the finite integrals gives the tail \(\rho((a,\infty))\) with positive sign.
Polynomial density identifies the measures on the whole bounding interval, so endpoints carry no mass for \(\lambda\).
The zero total mass of \(\rho\) bounds either sign of any tail by half its variation, which is controlled by tracial duality.
Segments with both endpoints in \(I\) contribute their full mass to \(\lambda(I)\), including for a singleton.

Write \(I_s=[-s,s]\) and let \(F(s)\) be the sum in (2).
In the dilation the adjoint isometry exchanges both blocks and reverses the order of compression.
Consequently
\[
 \gamma(I_s^2)=2\|Q_s\cdot\delta(T)P_s\|_2^2,\qquad
 \gamma\big((I_s\times\{0\})\cup(\{0\}\times I_s)\big)=2F(s).
\]
The second equality counts each mixed squared norm once on each axis and uses \(\gamma(\{(0,0)\})=0\).
The two blocks also double the trace norm of \(\Psi(T)\), giving the constant in (1).
Each matrix unit times a group element has trace norm one.
In the cyclic example, for \(0\le s\le2\) the arc \(|1-e^{i\theta}|\le s\) has normalized measure \(2\arcsin(s/2)/\pi\sim s/\pi\) as \(s\downarrow0\), while \(\|\Psi(T)\|_1=1\).

At an axis point of radius \(r=|x|+|y|>0\), the segment fraction divided by \(a\) increases to \(1/r\) as \(a\downarrow0\).
This equals \(\int_r^\infty s^{-2}\,ds\).
Thus monotone convergence and Tonelli give \(2\int_0^\infty F(s)s^{-2}\,ds\le\|\Psi(H)\|_1\).
Nested projections make \(F\) nondecreasing, so \(F(s)/(2s)\) is bounded by the integral over \([s,2s]\), which tends to zero.

### The Jacobian estimates

For each relator the two-sided row equals the diagonal image of its one-sided Fox row times \(U\).
The normal embedding preserves kernel projections and their meet, giving \(K=U^*\Delta(K_0)U\) even for infinitely many rows.
The real Fox equations make the projection commute with Fourier conjugation, so applying it to the real coordinate vectors at the identity gives real cocycles.
The row norm identity follows from \(K_0K_0^*=K_0\) and traciality.
Inverse letters have the same bound by isometry, giving the length bound in the direct sum over all columns.

Under the basis change, simultaneous left translation leaves \(h^{-1}g\) fixed and right translation by \(z\) acts by left multiplication by \(1\otimes z^{\rm op}\).
The generator derivatives therefore form \(U^*\Delta(K_0)\), and the two-sided word rule supplies \(J_T\) on the left.
The transposed second matrix index in \(\mathcal P_s\) implements right compression.
Summing (1) before collecting lifted terms and restoring the unitary \(U\) on the right proves (3) without any factor depending on the number of columns or the relators.
For finite \(J\) the affiliated product \(J^\dagger J=I-K\) gives the stated bounded error.

For the linear lift with nonzero coefficient span, \(L\) factors through \(I-K\), bounding its range trace by \(d-\mathrm t K\).
The contraction \(\mathcal P_s D\) contributes at most that trace on the range.
On the orthogonal complement its squared norm is bounded by \(\|\mathcal P_sJ_TK\|_2^2/\sigma^2\).
Taking the product trace of \(D\mathcal P_s\) gives (4) with the indicated transpose.
At zero \(L=\mathcal P_0D\) has the same closed range as \(\mathcal P_0J_T\), recovering the intermediate rank in C923 as well.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1618_v1.md#statement) | All thresholds, arbitrary affine actions, optimal power, mixed integral and limit, finite generation with arbitrary relators, finite factorization error and linear rank estimate. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1618_v1.md#argument) | Entire proof including the signed measure, dilation, cyclic example, axis counts, all cocycle columns and trace estimates. |
| [Finding](#finding) | [Affine derivative](../../claims/Yin_C_A1600_v1.md#decision-reviewed-affine-kernels) | Disjoint coordinate assignments, product rule and commuting normal actions. |
| [Finding](#finding) | [Coarse derivatives](../../claims/Yin_C_A0923_v1.md#decision-reviewed-coarse-extension) | Fourier coordinates, vectorized two-sided compression, Jacobian convention and rank comparison at zero. |
| [Finding](#finding) | [Fox rows](../../claims/Yin_C_A0841_v1.md#decision-reviewed-conormal) | Inverse letters, descent of cocycles, normal trace-preserving diagonal embedding and unitary change of coordinates at relators. |
