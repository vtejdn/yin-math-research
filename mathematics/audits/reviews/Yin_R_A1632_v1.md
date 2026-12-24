---
author: Yin
---
# The logarithmic deficit and negative moments for interval sampling

## Finding

At 2026-12-24T13:38 UTC I independently checked the full [C1672 proposal](../../claims/Yin_C_A1672_v1.md#decision-initial) for Yin.
I had no part in developing the proof.
I received the fixed proposal through its initial decision and inspected the mathematical inputs at their cited scope in isolation, without proposer discussions, defenses or prior findings on the submission.
The argument establishes every stated conclusion **conditional on the single-site upper tail in C1671**.
I found no mathematical correction needed in C1672.
This review uses the accepted results in C1663, C1665 and C1670 and does not certify the proof of C1671 or a wider task.

### Complement and endpoints

Writing \(Q=1-Y\), multiplication gives \(AB=YPYPQ=BA'\), \(BB^*=A-A^2\) and \(B^*B=A'-(A')^2\).
The last operator commutes with \(A'\), so the regularized polar factors intertwine, and their strong limit has initial and final projections \(\mathbf1_{(0,1)}(A')\) and \(\mathbf1_{(0,1)}(A)\).
All these fields are covariant, so this partial isometry preserves the [expected trace](../../claims/Yin_C_A1414_v1.md#diagonal-traces-of-closed-paths) of each corresponding spectral projection.
Using the corner masses \(x\) and \(1-x\) without normalizing is essential here.
The translate of the complementary interval agrees up to null sets, and diagonal modulation commutes with the masks and preserves the root diagonal.
Thus complementing both parameters preserves the measure on \((0,1)\), the gap and the compact range of lengths.
Mass at zero is omitted and mass at one contributes only a finite constant to each inverse moment and zero to the deficit.
This transfers both off-critical conclusions, including finiteness away from the small-gap regime, without transferring any assertion about the root cost above criticality.

### Costs and deficit

The root is forced in C1670 and the Fourier constraints in its equation (4) agree exactly with those for \(m=0\) in C1671, regardless of the initial root bit.
The logarithm of the infimum is nonnegative since \(\int_{S_p}f=1\) requires norm at least \(p^{-1/2}\).
The two tail estimates give the bounds in (2) for every \(b>0\) by integrating \(bt^{b-1}\) and changing variables to \(\delta t\).
For all \(0<r<x<p\) the upper estimate alone gives \(\mathbb E Z_{p,r}\le C/(p-r)\) with an absolute constant.
By C1665 the compression has no kernel for \(x\le p\), so the increasing limit of the shifted trace in C1670 equals \(D_{p,x}/2\), allowing infinity.
Integrating yields the claimed upper bound \(C\log(p/(p-x))\).
Taking \(\delta_0\le1\) and \(\delta\le\delta_0^2\) makes the logarithmic factor in the lower estimate of C1670 at least \(\tfrac12\log(1/\delta)\), uniformly in the stated range.
At equality C1670 gives infinite deficit, and the stated scalar inequality then rules out every finite inverse moment.

### Threshold

For \(K=P_p\) the hypotheses of C1663 hold with one site type and a deterministic shift-invariant positive contraction.
For \(x<p\) its shifted moments increase to the stated positive-spectrum trace moment and to \(x\mathbb E\exp(2bZ_{p,x})\) respectively, using injectivity and conditioning on root selection.
For \(0<b<1\), \(F_b(x)\le M_b(x)\) gives finiteness whenever \(2b<c\delta\), hence positivity for every \(x<p\) and a uniform lower bound of order \(\delta\).
For the other direction take \(x'=p-2\delta>0\) with \(2\delta\le\delta_0\), \(C_0>C\) for the lower-tail exponent, and \(b=C_0\delta<1\).
All three restrictions on the gap can be imposed uniformly since \(p\ge a\).
Then \(\mathbb E\exp(2bZ_{p,x'})\ge c\exp((2b-2C\delta)t)\) for every \(t\ge0\), forcing infinity.
If \(F_b(x)\) were finite, the comparison in C1663 at \((x',x)\) would bound \(M_b(x')\) by \(x'F_b(x)/\delta<\infty\).
The contradiction and monotonicity in the order on \((0,1]\) give the asserted upper bound on the supremum, with no assertion about attainment.

### Source scope

The cited project statements match the uses above.
The complementary-corner calculation is self-contained.
For attribution, the equivalence on the generic part of two projections suggests checking Halmos's *Two subspaces* against this step.
I did not inspect that external source within the assigned inputs, so its precise attribution remains to be checked separately.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1672 statement](../../claims/Yin_C_A1672_v1.md#statement) | All parameters, both sides of the threshold, the critical case and the lower-side root estimates. |
| [Finding](#finding) | [C1672 argument](../../claims/Yin_C_A1672_v1.md#argument) | Full proof including the corner equivalence, tail integration and transfer of divergent moments, conditional on C1671. |
| [Finding](#finding) | [C1663](../../claims/Yin_C_A1663_v1.md#decision-reviewed-inverse-transfer) | Inverse trace and inverse diagonal comparison for orders strictly between zero and one with the two retention probabilities in increasing order. |
| [Finding](#finding) | [C1665](../../claims/Yin_C_A1665_v1.md#decision-reviewed-integer-frequencies) | Injectivity on the selected sites for fixed interval and retention at most its length. |
| [Finding](#finding) | [C1670](../../claims/Yin_C_A1670_v1.md#decision-reviewed-critical-logarithm) | Root normalization, interpolation formula, integrated cost, uniform lower tail and divergence at equality. |
| [Finding](#finding) | [C1671](../../claims/Yin_C_A1671_v1.md#decision-initial) | Conditional use of the uniform single-site upper tail at every subcritical retention. |
