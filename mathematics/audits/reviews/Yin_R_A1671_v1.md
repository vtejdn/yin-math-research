---
author: Yin
---

# Critical two-factor determinants and inverse tails in C1711

## Finding

At 2026-12-24T16:39 UTC an isolated agent for Yin independently checked the full statement and argument of C1711 v1 through its [initial decision](../../claims/Yin_C_A1711_v1.md#decision-initial).
The reviewer had no part in proof development and received only the fixed proposal, the necessary mathematical inputs and the applicable rules, without development dialogue, defenses or prior findings on the submission.
The argument passes at the stated scope conditional on the cited C1710 v1 theorem.
This review checks the application of that theorem and does not establish its general proof or Task completion.

### Alternating products and inversion

The two block rows of \(KP\) are \([M,-Ma]\) and \([-Nb,N]\).
Multiplication by the last block column of \(P^{-1}\), with the sign reversed for the second row, gives both inverse formulas in (3).
Thus square integrability follows before using the spectral radius.

Centering removes the identity syllables.
For finite Fourier sums the squared norm of the product is \(\sum_{g,h}\|a_g b_h\|_{\rm HS}^2\le\|a\|_2^2\|b\|_2^2\) by uniqueness of the reduced pairs.
The same estimate on differences gives the square norm limit, which agrees in measure with the affiliated product.
Each word of length \(k\) in the pairs has \(2k\) syllables, and appending a letter from the support of \(a\) gives \(2k+1\) recoverable syllables, including at \(k=0\).
Reversing the factors gives the corresponding property for \(b\).
Summation of \(b_h^*a_g^*ca_g b_h\) gives the claimed order of the maps, whose reversed product has the same nonzero spectrum.
Consequently C1710 at \(z=1\) applies in both directions, including to the terminal products \(Sa,Ub\).
The relations \(Sa=aU\) and \(Ub=bS\) follow by intertwining the two pencils and confirm the two-sided block inverse.
Embedding the four entries in their corners preserves each positive-threshold tail, so the sum inequality retains exponent \(1/n\).

### Determinants and transfer

Right multiplication by a unit lower shear with entry \(B\) for \(K\) or \(b\) for \(F\), followed by a unit upper shear on the left with entry \(I\) or \(a\), gives respectively \(\operatorname{diag}(T,-I)\) and \(\operatorname{diag}(I-ab,I)\).
Since (3) makes \(K\) invertible in the affiliated ring, \(T\) is injective.
The shears and their inverses lie in the HS07 logarithmic ring by square integrability.
Conjugating by \(\operatorname{diag}(I,-I)\) inverts each shear, forcing its finite logarithm to vanish.
The inverse bounds for \(M,N\) give finite logarithms, and C1710 gives \(\ell(I-ab)=0\).
With the summed trace the constant block contributes \(\log|\det P|\), so multiplicativity gives exactly (1).

Adding the two rows gives \(TV=M,\ TV'=N\), whence \(Mu+Nv-TXu=Yu+Wv=I\) by \(Xu=Zv\).
Only constant multipliers and a bounded summand occur in the resulting expression for \(T^{-1}\).
The tail comparisons preserve the power, and the reciprocal spectral law bounds the closed count at \(s\) by the open inverse tail at \(1/(2s)\), enlarging the constant away from zero.
The inverse moment integral at infinity is then bounded by a constant times \(\int_1^\infty t^{p-1-1/n}\,dt\) for \(0<p<1/n\).
Conversely the bounded shears for \(K\) and the bounded factors \(P^{-1},M,N\) would transfer a finite inverse second moment to \(S\), contrary to C1710 at equality.

### Sharpness and source scope

The cyclic example gives \(M=a^{-1},N=I\) and centered data.
The map \(c\mapsto J_n(1)^*cJ_n(1)\) is triangular with unit diagonal in the lexicographically ordered matrix units, hence has radius one.
The inverse Jordan block is integral by the finite geometric sum.
The element \(gh\) has infinite order, so its trace law is Haar.
At angle zero the rank is \(n-1\), and the determinant vanishes to order \(n\), giving the claimed lower count also when \(n=1\).
On the spectral space of \(|I-ab|\) below \(s/\|a^{-1}\|\), the norm of \(T\) is at most \(s\), which transfers that lower count by the dimension inequality.

The cited HS07 unit identifies Lemma 2.3 and Propositions 2.5–2.6 in the author edition and supplies the needed finite trace conventions.
I used that recorded source inspection without a separate audit of the original proofs.
The C1709 identities are direct algebra and require no strict radius assumption.
I found no missing source at the invoked scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1711 statement](../../claims/Yin_C_A1711_v1.md#statement) | All critical hypotheses, determinant, integrability, power estimate and optimality for every size. |
| [Finding](#finding) | [C1711 argument](../../claims/Yin_C_A1711_v1.md#argument) | Full proof including the two terminal products, block operations, moment transfer and integral examples. |
| [Finding](#finding) | [C1710 statement](../../claims/Yin_C_A1710_v1.md#statement) | Conditional use at radius one and parameter one in each direction, including the terminal tail and the second moment criterion. |
| [Finding](#finding) | [C1710 comparisons](../../claims/Yin_C_A1710_v1.md#elementary-tail-comparisons) | Sum and bounded multiplier estimates with the summed trace. |
| [Finding](#finding) | [C1710 example](../../claims/Yin_C_A1710_v1.md#failure-of-the-second-moment-and-sharpness) | Single Jordan block lower count for an infinite order generator. |
| [Finding](#finding) | [C1709 identities](../../claims/Yin_C_A1709_v1.md#inverting-the-block-equations) | Equations (4) and (5) alone. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Applicable logarithmic ring, inversion and product formulas with trace rescaling. |
