---
author: Yin
---

# Review of the drift and variance criterion with invariant parameters

## Finding

At 2026-12-25T02:58 UTC I independently checked the full statement and argument of [C1842 v1 through its initial decision](../../claims/Yin_C_A1842_v1.md#decision-initial) for Yin.
I find (1)–(3) valid, including the zero variance convention, with no required correction.
I worked in a separate agent context and took no part in developing the proof.
I received the fixed proposal and access to its mathematical inputs without proposer discussion, defenses or prior findings on the proposal.
I checked the cited arguments at the interfaces below and consulted the corresponding portions of the prerequisites' reviews after forming my findings.
This inspection concerns the criterion itself and does not assess Task completion.

### Conditioning and summability

The restriction to \(H_0\) pushes Haar measure to Haar measure by the character integrals.
Fourier restriction on these coordinates uses exactly the intersection of the original polynomial subgroup with \(H_0\).
The invariant projection also agrees, since every finite time average already agrees.
The countable extension by roots separates every nonzero quotient label, so averaging over the annihilator of \(P\) gives the asserted conditional law.
The action permutes its phase laws cyclically.
Averaging these laws projects onto the invariant functions because those functions belong to the factor and the action there has period dividing \(m\).
Shorter cycles simply repeat with equal multiplicity.

If a nonzero integer multiple of a label belongs to \(P\), the same annihilating operator kills the label by torsion-freeness.
If \((\alpha^a-I)x\) belongs to \(P\), a common multiple of the two periods and one further power kill \(x\).
Thus C1834 (1) applies to the projected labels.
For (4) I checked the integration in \(p\) term by term in the dyadic argument.
For integer \(s\ge1\) and scale indices \(l_1,\ldots,l_k\) with maximum \(L\), the conditional cumulant norm in \(L^s(x)\) at each tuple is bounded by
\[
 C_{k,s}(1+|\log(p(1-p))|)^k 2^{-c_{ks}\sum_i l_i}.
\]
The connected paths restrict all anchored times to \([-C_k(1+L),C_k(1+L)]\), independently of \(p\).
Taking the \(L^s\) norm in \(p\) therefore leaves a summable bound even after counting the tuples and multiplying by \(1+\Delta\), at total polynomial cost \(O((1+L)^k)\).
The next integer norm controls every intermediate order.
This common bound matters because a bound only on the sum of the norms at each \(p\) would not by itself give (4).

### Mixing the phases

In a fixed phase, the centered mean over a complete cycle vanishes, and subtracting the deterministic phase values leaves every cumulant of order at least two unchanged.
For a single interval the allowed translations lose \(\min(n,\Delta)\) positions.
The incomplete cycle contributes at most \(2m\) times the maximum absolute phase coefficient to the error at each tuple.
For distinct disjoint intervals a specified second interval leaves at most \(\Delta\) choices for the first time, also with repeated slots.
These estimates yield the asserted remainders, and the averaged second coefficient is \(V\) by \(E_I E_P=E_I\).

In the square-zero variables the same polynomial of length-dependent terms occurs in every phase logarithm.
Its exponential factors out before taking the logarithm of the mixture, so even products of lower order phase errors introduce no length dependence in the bounds.
The coefficients left over have invariant majorants polynomial in the \(R_j\) and the maximum cycle mean deviation, all with every finite moment.
For each fixed norm order \(s\) the terms of the defining series for \(R\) with \(k\ge s\) have norms at most \(2^{-k}\).
The component cumulants scale by \(\sigma^k/R^k\), making both hypotheses of C1841 uniform and giving bounded \(v=V/R^2\ge0\).
In particular \(\nu\) is finite.

### Gain and moments

Complementation on positive drift subtracts the full sum up to one run cost and gives the increment \(\sigma(f-\mu)-d\) on both signs.
The error \(t/n\) in C1830 (3) allows integration of the component limits.
Scaling the cost gives \(tK(t)=R^2s k_s(G-d/R)\) and \(s(d/R)/v=td/V\) for \(V>0\).
The second term of (5) integrates to \(t^{2-q}\mathbb E R^q\) before the constant, covering also \(V=0\).
The discarded \(V\)-mass on \(R>\sqrt t\) is at most \(C t^{-N}\mathbb E R^{2N+2}\).
Elsewhere \(v<s^{-2N-2}\) implies \(V\le t^{-N}\).
On the retained set C1841 (4) applies with exponent \(2N+2\) and \(s\ge\sqrt t\).
Compactness of bounded drift ratios \(w\) and continuity of \(\Phi\) give uniform convergence there, while \(q/2-1>j\) controls the complementary tail relative to \((1+w)^{-j}\).
This proves (2) and permits \(c=\Phi(1)/2\) in (3).

The bounded-period estimate applies since \(\Lambda\cap P\) is fixed by \(\alpha^m\).
For the higher moments C1840 gives the two product comparisons after normalization by \(b\).
Its (4) bounds \(M(t)\) by \(D_{t/2}(f)+e^{-t/2}\) and \(D_t(f)\) by \(M(3t/4)+e^{-t/2}/2\).
The first moment is finite, so the integrated tail identity and these dilations give the claimed equivalence with integrability of \(t^{k-2}D_t(f)\).
Integrating the lower bound against \(t^{k-3}\) gives \(\log(1/z)\) at \(k=2\) and \((z^{2-k}-1)/(k-2)\) at \(k>2\) for \(0<z\le1\), infinite in the limit at zero.
The upper integral past \(1/z\) for \(0<z<1\) is \(O(z^{2-k})\) by substitution, and for \(z\ge1\) it is bounded on the entire range.
All error terms are integrable at the chosen orders.
Thus order three tests \(V^2/d\) precisely on \(V>0\).

### Examples and sources

In the direct sum example the component without nonzero periodic characters has zero polynomial subgroup by taking the last nonzero iterate before annihilation.
For scalar weights the extra letter cancels in each surviving moment because the total shift exponent vanishes.
As a check on simultaneous zeros, take a fixed circle coordinate \(z=e^{i\theta}\), a bilateral shift of independent Haar circle coordinates \(y_j\), and scalar weights \(B=1+(z-1)(i+y_0)/8,\ C=1\).
The uniform expansion of \(-\log|B|\) near \(\theta=0\) is \(\theta(1+\operatorname{Im} y_0)/8+O(\theta^2)\).
Conditional independence then gives \(d\sim|\theta|/8\) and \(V\sim\theta^2/128\), both zero at \(z=1\) with unbounded ratio nearby.

I found no missing source obligation at the inspected scope.
The invariant averaging uses the mean ergodic theorem recorded in [Tao, Lecture 8, Theorem 2 (5)](../literature/Tao08b/readme.md) through C1839 on the separable cyclic span.
I checked the recorded statement and its applicability without auditing the lecture proof.
C1835 supplies the stated ergodic comparison only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1842_v1.md#statement) | All hypotheses, (1)–(3), orders and constants, simultaneous zeros, direct sums and scalar weights. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1842_v1.md#argument) | Whole proof including (4)–(5), mixing, scaling, uniformity and both directions of the moment criterion. |
| [Finding](#finding) | [C1840](../../claims/Yin_C_A1840_v1.md#decision-reviewed-factor-reduction) | Operator conventions, approximation, period bound, product and cutoff comparisons and scalar cancellation. |
| [Finding](#finding) | [C1839](../../claims/Yin_C_A1839_v1.md#decision-reviewed-conditional-blocks) | Fourier restriction, invariant projection, connected conditional cumulants and dyadic norm bounds. |
| [Finding](#finding) | [C1834](../../claims/Yin_C_A1834_v1.md#decision-reviewed-zero-variance) | Fixed-label span bound (1) on the quotient. |
| [Finding](#finding) | [C1829](../../claims/Yin_C_A1829_v1.md#decision-reviewed-cumulant-sums) | Multilinearity, constant slots and formal logarithm and exponential identities. |
| [Finding](#finding) | [C1841](../../claims/Yin_C_A1841_v1.md#decision-reviewed-small-variance) | Uniform cumulant hypotheses, gain bound (3) and varying-law limit (4). |
| [Finding](#finding) | [C1824](../../claims/Yin_C_A1824_v1.md#decision-reviewed-free-quotient) | Transform and sign change by complementation on positive drift. |
| [Finding](#finding) | [C1830](../../claims/Yin_C_A1830_v1.md#decision-reviewed-interval-gain) | Stationary finite interval optimum and component-independent error in (3). |
| [Finding](#finding) | [C1835](../../claims/Yin_C_A1835_v1.md#decision-reviewed-moment-test) | Comparison with the single ergodic drift test only. |
