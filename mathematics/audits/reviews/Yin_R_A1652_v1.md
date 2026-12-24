---
author: Yin
---

# Uniform integral polynomial shears for the trace logarithm

## Finding

At 2026-12-24T14:49 UTC I independently checked the full statement and argument of [C1692 v1 at its initial decision](../../claims/Yin_C_A1692_v1.md#decision-initial), including the specialization to fixed \(M\).
I was the reviewing agent for Yin in a separate context and took no part in developing the proof.
I received the fixed proposal and its mathematical prerequisites without development discussion, defenses or prior findings on the proposal.
I checked the cited results at the interfaces below, including the continuous formula in C1691 whose statement and argument are unchanged in its reviewed decision.

**The proof establishes both estimates with one computable amplification, uniformly over the stated groups and inputs.**
The result concerns each fixed regularization separately and gives no bound independent of \(M\).

### The target blocks

In the basis supplied by C1691, taking half logarithms of the individual pivot bounds costs at most \(\epsilon/8\) relative to \(\tfrac12\tau(\log H)I\).
The normalized trace is preserved by amplification and subgroup inclusion.
At fixed size the bound in C1687 (3) decays as \(O((1+l)e^{-l})\), so an integer spacing with error strictly below \(\epsilon/8\) can be certified by rational enclosures.
Reversal pairs entries of \(D_l\) with product \(\lambda\), including a possible middle entry paired with itself.
Thus \(C_F C_F^*=Z\), \((C_F^*C_F)^{-1}=\lambda^{-1}Z\), and \(C_E^{-1}=\lambda^{-1}ZV^*\).
The scalar factors cancel in the logarithmic differences and the right unitary factors only conjugate them.

### Eliminating trace inputs

On a word outside the initial \(u_i\) cylinder, left multiplication by \(u_i g u_i^{-1}\) for a nonidentity old group element \(g\) retains the initial \(u_i\).
The resulting zero compression passes to centered norm limits.
In each sum the summands have pairwise orthogonal ranges once the second sum is replaced by its adjoint.
This gives \(2\|x-\tau(x)I\|/\sqrt{s}\) for the average.
Taking the diagonal mean before this operation supplies the matrix normalization and does not increase norm.
The joint free embedding in C1685 preserves all these bounds, even if the original basis formula has already used two letters.

C1691 gives bounded exact arguments and effective scalar polynomial approximations, including the clipped functions used where a score vanishes.
Approximating each outer function first leaves a finite polynomial whose sensitivity on the enlarged ball is controlled by telescoping in the original factor order.
The resulting recursive accuracy choices apply also to the trace replacements, which need not be central.
All constants and the substitution \(P/d\) can therefore be handled before the group is specified.

### Scaling and the fixed template

Write \(\alpha\) for the larger uniform approximation error for the two matrices.
For \(\alpha<1/(2K)\) the inverse bounds follow by a Neumann series.
In the two eliminations of C1688 the unscaled diagonal factors and their inverses have norm at most \(\sqrt Q\).
The left error gives relative order factors \(1\pm x\) even after the remaining congruence, and the two inputs for the right error have condition numbers at most \(Q^2/b\).
Thus the total cost of the outer factors tends to zero effectively as \(O((1+\log r)/r)\) with \(K,b\) fixed.

For the rescaled blocks, both the blocks and their inverses have norm at most \(R\), since \(C'_F(C'_F)^*\) and \((C'_F)^*C'_F\) have lower bound \(1/(4K^2)\).
The product and inverse difference identities give block error at most \(R^2(3\alpha+r^{-2})\).
The two half logarithms together therefore cost at most \(2R^5(3\alpha+r^{-2})/b\), using the lower edge \(b/R^2\).
One can first make the contribution of \(\alpha\) arbitrarily small, then increase a common denominator multiple \(r\) until both remaining error tests hold.
The three error allowances of \(\epsilon/4\) suffice since the direct sum norm takes the maximum.

For integral input the inverses are the integral matrices \(S(-E)\) and \(S(-F)^*S(-F)\).
For the marked template, \(r_0^{2M}\) clears all powers of \(A\) and the spectral bounds of C1686 include the kernel and \(M=1\), where \(D_1=I\).
The shear uses the general congruence in (1), while \(B(F)\) also fits the positive multiplier convention of C1686.

### Source check

The local proof of (2) is complete.
For attribution, the averaging estimate is an instance of [Ilijas Farah, Combinatorial Set Theory of C*-algebras, Springer, 2019, Lemma 4.3.1(2)](https://www2.mathematik.tu-darmstadt.de/~herrmann/cstern.pdf#page=156).
Indeed, take the common projection \(p\) onto words beginning with any \(u_j^{-1}\).
The centered old operator has zero compression to \(p\), and the ranges of \(u_i(1-p)\) lie in disjoint initial \(u_i\) cylinders.
This identifies the known estimate for the centered operator after normalization.
The proposal omits that attribution, which is independent of the validity of its direct argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1692_v1.md#statement) | All parameters, both integral polynomial families, norm estimates, inverses and fixed regularizations. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1692_v1.md#argument) | Whole proof including free averaging, effective approximation, perturbations and specialization. |
| [Finding](#finding) | [C1685](../../claims/Yin_C_A1685_v1.md#decision-reviewed-ordered-spectra) | Simultaneous free embedding preserving norm and trace. |
| [Finding](#finding) | [C1686](../../claims/Yin_C_A1686_v1.md#decision-reviewed-integral-shifts) | Positive polynomial bounds and fixed regularization convention. |
| [Finding](#finding) | [C1687](../../claims/Yin_C_A1687_v1.md#decision-reviewed-block-pivots) | Quantitative estimates (1) and (3) with the actual condition numbers and spacing. |
| [Finding](#finding) | [C1688](../../claims/Yin_C_A1688_v1.md#decision-reviewed-integral-shears) | Block eliminations, reciprocal metrics, rescalings and logarithm continuity bound. |
| [Finding](#finding) | [C1691 as cited](../../claims/Yin_C_A1691_v1.md#decision-initial) | Uniform effective real basis, pivot bounds and finite scalar trace inputs. |
| [Finding](#finding) | [C1691 reviewed](../../claims/Yin_C_A1691_v1.md#decision-reviewed-continuous-pivots) | The same statement and argument at the proved decision. |
