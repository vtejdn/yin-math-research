---
author: Yin
---
# Affine displacements on the kernel of a finite system

## Finding

At 2026-12-24T07:08 UTC I found the full statement of [C1600 at its initial decision](../../claims/Yin_C_A1600_v1.md#decision-initial) proved, including the constants in (1)–(3).
I was an isolated reviewing agent with no role in the proof's development.
I read the fixed proposal and the invoked portions of C923 and C1599, then checked the standard bimodule construction against the reference below.
I received no development discussion, defense or earlier review of this proposal.
This finding covers the claim alone.

### Circuits and the upper estimate

Eliminating a term of a relation by a circuit in its support gives a sum of circuit relations by induction.
Consequently each component of each row kills \(P\), and summing the split rows back proves equality of the two kernels.
The differences within a component are products along paths in \(T\).
The weak closure of the resulting unital star algebra still has zero coefficients off the subgroupoid, so it contains the kernel projection with this support restriction.
Conversely, the nonorthogonality graph of a circuit is connected by minimality, and \(\tau(u_gP_{jk}u_h^*)=P_{(j,g^{-1}h,k)}\) gives the correct orientation along its paths under [C1599's conventions](../../claims/Yin_C_A1599_v1.md#arrows-and-coefficient-pairings).
Subtracting one transported point per component costs at most \(sD\) per term before weighting by \(|A_e|\), since \(\|r_e\|_2^2=\tau(P_{jj})\le1\).

### Differentiation and the spectral cut

The cocycle identity gives the product rule on composable matrix units.
The disjoint coordinate sets permit an arbitrary extra output point, and moving it adds a multiple of \(CP=0\) after compression.
Each Fourier coordinate tests closability even for an unbounded cocycle.
The diagonal unitary in the proof intertwines the twisted left action with a normal amplification, while commutation with right multiplication holds on group elements and passes to the normal extensions.
For attribution, [Anantharaman and Popa, *An introduction to II₁ factors*, draft, §13.1.3, pp. 219–220](https://www.math.ucla.edu/~popa/Books/IIun.pdf#page=225) give these actions and the intertwiner with tensor factors reversed for countable groups.
The direct calculation in C1600 works for arbitrary discrete groups because the unitary acts separately on each Fourier coordinate.

I checked [C923's resolvent calculation](../../claims/Yin_C_A0923_v1.md#the-two-kernel-projections), including the bound \(t\|f_t\|^2\le1/4\) on the multiplier in the second term.
The weakly closed graph forces every weak limit of the derivatives over zero to vanish, while compression between the two kernels is constant.
The stacked input kernel is exactly \(P\) and the bounded row \(H\) kills the range, so multiplication by \(H\) gives (4) without differentiating it.
For the chosen \(H\) the residual is \((1-R)C(P+Q)=0\), since \(Z\) inverts \(A\) on the whole spectral subspace \(|A|\ge t\).
Polar decomposition of \(CQ\) bounds the scalar trace of \(R\) by the summed trace of \(Q\).
The inverse norm bound gives (5).
For (6) the intertwiner gives \(\|R\cdot(\xi\otimes u_g)\|=\|\xi\|\sqrt{\tau(R)}\) before the contractive right compression.

Removing a coefficient of modulus less than one leaves an independent list with coefficient norm at least one, proving the claimed lower bound \(\sigma\) on each coefficient.
After setting one endpoint displacement to zero, the tensor extension of the remaining singular value estimate gives
\[
 \sigma^2D\le\|\delta(C)P\|_2\le (s/t)\sqrt E+sD\sqrt{b_A(t)}.
\]
The last term is at most \(\sigma^2D/2\), and the open positive spectral projections decrease to zero.
Thus no spectral gap is needed.
Transport along products and inverses extends the zero condition from \(T\) to \(\Gamma(P)\).

### Signs and full positivity

With the first variable linear the row pairing contributes \(A_e\overline{A_f}P_{e^{-1}f}\), whereas \(B_{e^{-1}f}\) collects \(\overline{A_e}A_f\).
The row relation cancels the two single-point squares in the distance expansion, so taking real parts and counting both orders yields exactly (1).
The identity coefficients of \(BP\) and self-adjointness give zero row and column sums for \(L\).
On the underlying real space of each unitary representation its quadratic form is therefore \(E\).
The form of \(\Delta_T\) lies between \(D^2\) and \(\max(1,|T|)D^2\), giving (3) by the universal representation.
Singleton zero circuits contribute nothing, and empty \(T\) forces both forms to vanish.
For the separately excluded zero system \(P=1\) and all displacements on its identity subgroupoid vanish, without evaluating any quotient by \(s=0\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1600_v1.md#statement) | All discrete groups, circuit generators, affine estimates and vanishing, and the full group algebra order. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1600_v1.md#argument) | Whole proof, including (1)–(6), the extra output coordinate, spectral endpoints, constants and degenerate cases. |
| [Finding](#finding) | [C923](../../claims/Yin_C_A0923_v1.md#decision-reviewed-coarse-extension) | The two kernel projections for a closable derivation into a normal Hilbert bimodule, including the proof of that step. |
| [Finding](#finding) | [C1599](../../claims/Yin_C_A1599_v1.md#decision-reviewed-negative-arrows) | Arrow and coefficient conventions and the exact kernel question only. No detection estimate is needed. |
