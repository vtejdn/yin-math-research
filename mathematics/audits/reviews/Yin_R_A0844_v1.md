---
author: Yin
---

# Independent review of the analytic realization of free unitary Brownian marginals

## Finding

At 2026-12-20T07:01 UTC I completed the initial independent review for Yin of the entire statement and argument of [C887 v1 as registered at 2026-12-20T06:58 UTC](../../claims/Yin_C_A0887_v1.md#decision-initial).
I worked in an isolated agent context outside proof development.
I read the claim, then the relevant dependency arguments, source units and [Task scope](../../tasks/Yin_T_A0009_v1.md#contract).
I received no development discussion, author defense or earlier review of this claim.

**Mathematical finding.**
The full claim is supported.
The coupling realizes the laws for each real parameter separately, including the joint law with the initial marks at that parameter.
There is no assertion of a Brownian process law across parameters or of holomorphic dependence of the duals.
This review covers the intermediate result only.

**The common tracial space and norm convergence.**
In C880 the noncrossing pairings are cyclically invariant, and the right semicirculars commute with the left algebra and have dense vacuum orbit by induction on tensor length.
This gives a faithful normal tracial vacuum state, and the same induction on the left identifies the whole Fock space with its tracial Hilbert space.
The normalized indicators \(\sqrt N f_j\) are orthonormal for each \(N\) in that one space.
In a strictly ordered word every adjacent annihilation followed by creation vanishes by orthogonality.
For a surviving split with \(l\) creations and \(r=k-l\) annihilations, the matrix from \(r\) to \(l\) letters has entries \(F_{\alpha,\operatorname{rev}\beta}\) in a real basis.
The Hilbert–Schmidt norm equals the tensor norm, also for differences across partitions.
Tensoring with the identity on the remaining letters preserves the bound, and distinct tail lengths give orthogonal outputs.
This includes the empty input or output block.
The decreasing simplex indicators converge almost everywhere off the diagonals and in \(L^2\).
Their squared norms, including for consecutive subproducts, are bounded by \(\binom Nk N^{-k}\le 1/k!\).
The sum over the \(k+1\) splits therefore gives the locally summable majorant \((k+1)|z|^k/\sqrt{k!}\) and a uniform \(O(|z|)\) bound after deleting the constant term near zero.
Multiplying by the entire scalar preserves convergence and gives the stated constant and linear terms.

**Real laws.**
For either sign of \(h\) the centered approximate increment gives \(m^2\delta\) in opposite adjoint orders, within \(O(\delta^2)\) of \(1-m^2\).
For \(c=b-mI\), the bounds \(\|c\|=O(\sqrt\delta)\) and \(\|c+c^*\|=O(\delta)\) give
\(\tau(c^2)=-\tau(c^*c)+O(\delta^{3/2})\) and its adjoint counterpart.
In a word of length \(q\) there are at most \(q\) occurrences of the replaced index and at most \(qN\) remaining increment factors, with combined norm bound \(e^{2qh^2}\).
Freeness kills the single centered terms and reduces two centered occurrences to the product of the intervening block traces and the centered pair trace, including empty blocks.
The higher terms cost \(O_{q,h}(\delta^{3/2})\) per replacement.
Thus the total error tends to zero as \(N\delta^{3/2}=|h|^3/\sqrt N\), with \(h=0\) immediate.
Decreasing order composes the free left increments correctly.
Norm convergence transfers every star moment, so both unitary defects have zero tracial squared norm and vanish by faithfulness.
Both product identities with the entire reflected adjoint extend from the real line by analytic uniqueness.

**Duals.**
Right creation by the constant function gives the positive vacuum commutator \(P_\Omega/N\) with each semicircular increment by direct deletion of the first letter.
For the corresponding subproducts \(L,R\), both \(LP_\Omega R\) and \(\rho(L)P_\Omega\rho(R)\) take \(y\) to \(L\tau(Ry)\) by traciality.
If the subproducts differ from the identity by at most \(a=O(|z|)\), then \(\|\mathcal T_N-I\|\le 2a+a^2\).
The right multipliers commute with left multiplication, so the inverse also commutes with the derivation by \(U_N\).
The proposed dual has the stated sign and norm bounded by \(2e^{|z|^2/2}/|z|\) on a common punctured disk.
At fixed \(z\), the weak operator limit along a subnet preserves the commutator since replacing \(U_N\) there by \(U\) costs at most \(2\|U_N-U\|\|D_N\|\).

For the angular variable the commutator of the Haar coordinate with the truncated backward shift of C885 fixes the constant Fourier mode and kills every other mode.
Differentiation in the integration variable gives the factor \(iz\) in the exponential commutator.
Thus \(i\mathcal L_1(V)\) has commutator \(P_\Omega\) with \(H_0\) and norm at most one.
The bound \(\|\mathcal L_z-I\|\le e^{\pi |z|}-1\) and commutation with the derivation by \(H_0\) justify the second inverse.
In the free product the terminal decomposition works with the whole tracial space of factor \(i\).
Left multiplication by that factor cannot erase a nonempty prefix ending outside \(i\), so the only commutator contribution comes from the empty prefix.
All other factors act on the prefix alone.
This uses boundedness even at nonreal parameters.
The right correction preserves norms and gives \(P_\Omega v_i\rho(v_i^*)=P_\Omega\) because \(\tau(v_i y v_i^*)=\tau(y)\).
The estimates are independent of the number and relations of the marks, and freeness gives the asserted real joint laws.

**Sources.**
The recorded source units suffice for the uses below.
Miy22 supplies finite-family conventions, with the full-space argument checked in C880.
I accept the stationary free left increments, mean \(e^{-t/2}\) and small-time norm bound from the inspected Voi99 edition as recorded in its source unit.
I did not re-audit the original external proofs.
I found no unresolved source or applicability issue at these uses.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0887_v1.md#statement) | Entire realization, inverse identities, real marginals and both punctured-disk dual systems with arbitrary initial unitaries. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0887_v1.md#argument) | Whole proof, including tensor differences, all adjoint patterns, the weak limit, angular integral and simultaneous extension. |
| [Finding](#finding) | [C880](../../claims/Yin_C_A0880_v1.md#realizing-a-hilbert-norm) | Tracial full Fock construction for the real space used here. |
| [Finding](#finding) | [Miy22](../literature/Miy22/Yin_U001.md#miy22-u001) | Published edition, Section 2.1, pp. 3–6, creation and deletion, variance and freeness for finite orthonormal families. |
| [Finding](#finding) | [Voi99](../literature/Voi99/Yin_U002.md#unitary-free-brownian-motion) | Published edition, Section 1, normalization, increment law and operator-norm bound at zero. |
| [Finding](#finding) | [C885](../../claims/Yin_C_A0885_v1.md#decision-reviewed-positive-time) | Use of the first two argument sections only. |
| [Finding](#finding) | [Circle dual](../../claims/Yin_C_A0885_v1.md#a-dual-for-a-single-circle-density) | Haar case with unit density. |
| [Finding](#finding) | [Terminal factor](../../claims/Yin_C_A0885_v1.md#extending-through-a-free-product) | Reduced words, full terminal space for bounded complex evaluations and right multiplication by the adjoint mark. |
