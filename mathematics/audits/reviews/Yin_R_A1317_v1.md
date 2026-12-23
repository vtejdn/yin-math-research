---
author: Yin
---
# Extreme weights on a set minimizing the exterior rank

## Finding

**Independent review, 2026-12-23T06:22 UTC.**
I checked the full statement, argument and scope of [C1361 v1, initial decision of 2026-12-23T06:10](../../claims/Yin_C_A1361_v1.md#decision-initial) as a separate agent for Yin with no role in developing the proof.
I received the fixed claim and consulted its dependencies and source evidence without development discussion or any prior verdict on this claim.
I find the argument valid, including the case of one intermediate coordinate.

### The minimum and the two counts

The sign alternative of [C1092](../../claims/Yin_C_A1092_v1.md#consequences-of-least-support) applies with \(y=x\).
The diagonal twist carries \(A\) to \(A^\perp\) while preserving every coordinate space, so the two admissibility tests and the two restriction ranks in [C1357](../../claims/Yin_C_A1357_v1.md#finite-vectors-and-restrictions) agree.
On \(S\) each space has dimension one by the support minimum and the two witnesses.
Thus equality \(\ell=m-2\) forces \(N=m\) by the size tie break and \(d=1\) by the same dimension argument.
Conversely \(d=1\) gives \(\ell=N-2\ge m-2\).
In the strict case \(k=2d\), so C1357 gives C1361 (5) and \(2r_I>|I|\) for \(0<|I|<2d\).
The singleton inequalities allow a common full-support vector over \(\mathbb C\).
Both parities occur since the odd unitary exchanges the two components of any such vector.

For an opposite-parity pair of subsets with the stated restriction on representations, the \(2ab\) ordered pairs account for all occurrences of every difference in the union \(D\).
This gives \(ab\ge d|D|\) even when the two orientations overlap.
The first product bound gives \(a\ge d+1\) after sorting the sizes, and the sole remaining case with \(b<4\) would require \(9\ge5d\).
The stronger bound applies to \(P^{-1},Q\) if \(P\) lies in no right coset of a cyclic subgroup.
When \(P\subset Cp\), splitting \(Q\) over at least two right \(C\)-cosets gives the same bound since \(a\ge3\).

In the single-coset case the least and greatest exponents of \(c^nt\) each have one forward representation, so both inverses must occur forward.
If the inverse of \(c^nt\) is \(c^{n'}t\), its square before inversion is \(c^{n-n'}\ne1\), which commutes with \(t\).
For the other extreme \(k\) with inverse exponent \(k'\), raising \(t^{-1}c^{k-n}t=c^{n'-k'}\) to \(n-n'\) therefore gives \(k-n=n'-k'\).
The images span the same interval in reverse order, so each extreme has just one reverse representation too.
This contradicts \(2d\ge4\) without assuming that \(t\) commutes with \(c\).
The resulting \(ab\ge d(a+b+1)\) gives the claimed product and sum bounds.

For a left order on \(L\), the largest nonidentity difference in \(L\), when present, is positive and all its endpoints are distinct coset maxima.
For the total coset count, a collision \(fh=f'h'\) at a chosen maximum with \(h'\ne h\) would give \(f^{-1}f'<1\) and hence \((h')^{-1}=h^{-1}f^{-1}f'<h^{-1}\).
Choosing the least inverse therefore proves finite injectivity using only left invariance.
The [matrix kernel argument](../../claims/Yin_C_A1092_v1.md#densities-of-finite-solutions-and-outputs) applies since \(L\) is amenable.
The closure of the range of the resulting column matrix lies in the eigenspace of the compression at one, and its projection has summed trace \(r_I\) by polar decomposition.
The [boundary formula](../../claims/Yin_C_A1357_v1.md#dense-ranges-after-a-deletion) gives \(r_I\le r/2\), strictly for a proper union since the projection support generates \(H\).
The restriction inequality rules out \(r<2d\), and any \(2d-1\) of the maxima already give \(r_I=d\) when \(r=2d\).

### Separating the levels

The two mixed identities follow from \(u=u^*=u^{-1}\) and \(up(w)=q(w)\) as convolution operators.
Condition (2) separates their coefficients by even increments and odd sums, respectively.
Unequal widths would give a zero product with disjoint nonzero end supports, one of size less than \(m\) since \(N<2m\).
This factor has an affiliated inverse by the finite kernel criterion.
The common positive width permits the stated normalization, since the two shifts add to one fixed shift for odd sums.
The sums zero and two isolate the two pairs of extreme sets, so the preceding count applies separately to each.
Removing either pair leaves at most \(N-(4d+1)=\ell-2d-1<m\) points.
This also bounds each opposite end term, making the nonzero factors from the full-support vector invertible in the affiliated algebra.
The even increments \(1,-1\) therefore force vanishing on one extreme set to imply vanishing on its partner, hence vanishing of the vector.

If a nonzero \(w\) has no intermediate term, the top odd and cross-level even equations give \(V=V^*\) and \(p_0=Vq_0\) for \(V=q_1p_1^{-1}\).
In \(w=(1+V)(p_1+q_0)\) the last factor has at most \(\ell-2<m\) terms and is nonzero.
Right cancellation and the sign twist give \((1-u)(1+V)=(1+u)(1-V)=0\), forcing \(V=u\).
Then \(p_1+q_1\) is a nonzero vector in \(A\) on fewer than \(m\) points.

With one intermediate monomial \(z\), the two nonzero interior increments must coincide, so its level is \(1/2\).
Their cancellation gives \(p_1z^{-1}=-(p_0z^{-1})^*\) even if the two parities have been exchanged.
Thus \(pz^{-1}\) is the identity plus a skew-adjoint element and is invertible in \(C_r^*(H)\).
It follows that \(u=qp^{-1}\) belongs to that algebra, where the trace of \((1+u)/2\) cannot be \(1/2\).
Deletion of any one intermediate site now leaves an injective restriction, yielding \(|M|\ge d+1\).
Summing the disjoint bounds gives \(N\ge9d+3\), \(\ell\ge7d+3\), then \(8\ell\ge7m-4\) by (5) and \(m\ge20\) by \(d\ge2\) and \(\ell\le m-3\).

Finally the [height calculation](../../claims/Yin_C_A1098_v1.md#heights-and-the-distribution-of-the-unitary) uses finite abelianization to kill the invariant sum of a character and its odd conjugate.
For a height constant on each parity of \(F\), the composition law on \(FF^{-1}\) propagates the values zero on even elements and \(c_--c_+\) on odd ones to all of \(H\) by C1357 (4) with empty deletion.
This contradicts surjectivity on the kernel even when \(1\notin F\).

### Sources and limits

I checked [Böröczky, Pálfy and Serra, arXiv:1009.6140v1, p. 2, (4) and (5)](../../literature/pdf/BPS12--arxiv-v1.pdf#page=2) directly.
The Kemperman and Hamidoune–Lladó–Serra estimates there agree with [C103 v2](../../claims/Yin_C_A0103_v2.md#torsion-free-product-sets-and-coset-regularity), including the left coset condition on the first factor and the threshold four on the second.
For the reduced algebra I checked the statements recorded for [HK97, Corollary 1.3](../literature/HK97/Yin_U001.md#amenable-assembly) and [BCM04, Theorem 6.3](../literature/BCM04/Yin_U001.md#assembly-trace) used in C1098.
Finite generation gives countability, amenability gives surjectivity of assembly and torsion-freeness makes the trace range on its image integral.
I accept these external inputs at statement level and found no missing substantive source at the uses checked.
I did not re-audit their original proofs.
The stronger rank bound requires the varying weight on \(F\).
The claim leaves the existence of the sign pair and the general zero-divisor question open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1361_v1.md#statement) | Both unweighted restrictions, weight hypothesis, extreme sets, injectivity, intermediate support, bounds and subgroup corollary. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1361_v1.md#argument) | Whole proof, including both orientations, left order, compression, affiliated cancellation, reduced algebra and height. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_A1361_v1.md#scope-for-the-zero-divisor-question) | Location of the weight and remaining cases. |
| [Finding](#finding) | [C1357](../../claims/Yin_C_A1357_v1.md#decision-reviewed-exterior-ranks) | Admissibility, finite support minimum, restriction and overlap bounds, positive boundary and generation. |
| [Finding](#finding) | [C1092](../../claims/Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Sign alternative, finite kernel criterion and finite abelianization. |
| [Finding](#finding) | [C1098](../../claims/Yin_C_A1098_v1.md#decision-reviewed-sign-cosets) | Summed coset trace, trace integrality, weighted identities, two levels and index-two height. |
| [Finding](#finding) | [BPS12](../../literature/pdf/BPS12--arxiv-v1.pdf#page=2) | Exact product estimates (4) and (5), hypotheses and factor order. |
| [Finding](#finding) | [C103 v2](../../claims/Yin_C_A0103_v2.md#torsion-free-product-sets-and-coset-regularity) | Comparison of cyclic coset orientations. |
