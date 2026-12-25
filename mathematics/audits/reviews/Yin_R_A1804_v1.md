---
author: Yin
---

# Interval gains at small variance

## Finding

On 2026-12-25T02:54 UTC I independently checked the full statement and argument of [C1841 v1 at its initial decision](../../claims/Yin_C_A1841_v1.md#decision-initial).
I was the reviewing agent in a separate context and took no part in developing the proof.
I received the fixed proposal, then examined its mathematical inputs at the uses below, without proposer discussions, defenses or prior findings on the proposal.
The proof establishes (2)–(4) with the stated uniformity.

### Cumulant rates and moments

For \(nv\le1\) the variance bound makes interpolation between orders \(2\) and \(2L\) uniform.
In the logarithm expansion of C1829, a surviving product with \(r\) parts at order \(k\) is \(O_L(X^{(k-2r)/(2L-2)})\).
At \(k=2L\) the single part contributes \(X-1\) with coefficient one, and all other powers are strictly sublinear, including exponent zero for \(L=2\).
Thus (1) gives \(X=O_L(n)\).
With \(\alpha=(k-2)/(2L-2)<\epsilon\) this gives \(|a_k|\ll n^{\alpha-1}\) whenever \(nv\le1\).
For \(0<v\le1\), \(\lfloor1/v\rfloor\ge1/(2v)\), while \(v>1\) uses the uniform bound in (1).
At \(v=0\) all rates vanish, so (1) and the partition formula even give bounded moments as in the comparison with C1834.

For general \(n\), the conjugate exponents used at order \(j\ge3\) give the power \(j\eta/(j-2+2\eta)\) on \(n\), at most \(j\epsilon\) for \(0<\eta\le\epsilon\).
Each cumulant is consequently bounded by a constant times \((\sqrt{nv}+n^\epsilon)^j\), also for \(j=2\) by (1).
The partition expansion at an even order above \(q\) and monotonicity of norms give (2).

### Dyadic estimates and the limit

The two half allocations cover four pieces of each length per original interval.
Disjointness and stationarity permit summing over all aligned candidates even for fragments selected from the observed increments.
The exponent \(q\epsilon-1+(q-1)\eta'\) is negative, so the first class contributes \(O_q(t^{1-q})\) and covers every length at \(v=0\).
On the other lengths the factor \(1/2\) in the cost loses at most \(2^{q-1}\) in the moment estimate.
Extending this numerical majorant to all lengths permits C1830 (4)–(5) with \(B=\sqrt v\), even though the corresponding moment bound is needed only on the second class.
Both choices of \(m_*\) allow \(m_*<1\).
Restricting to \(l\le m\) instead gives (5) with \(m_*=m\).

For fixed \(\delta,L\), \(mv/t^2\to\delta\) and \(md/t\to\delta a\).
Single-block cumulants of orders \(j\ge3\) vanish for \(M\eta<1\), and every mixed term of order \(j\ge2\) is bounded by \(D_j/t^j\), including repeated slots.
The Gaussian moment and characteristic function argument of C1829 applies to each centered linear combination.
The block optimum divided by \(t\) is bounded by the sum of the absolute block sums divided by \(t\), giving uniform integrability by the second moment bounds at fixed \(L\).
The remaining multiplier in \(D(c)\) tends to \(1/(L\delta)\).

In (6) the cut costs \((c+\theta)t^2/(vN)\).
Multiplying (5) at cost \(\theta t\) by \(t/v\) gives the two displayed errors since \(mv/t^2\le\delta\) and \(t^{2-q}/v\le t^{2-q+M}\to0\).
For independent standard normals the block hypothesis of C1830 holds directly with \(V=1\).
The rescaled cost \(s=ct/\sqrt v\) diverges and \(sd/\sqrt v\to ca\), so homogeneity gives \(s k_s(W-d/\sqrt v)/c\to\Phi(ca)/c\).
The upper comparison uses \(c=1-\theta\) for the original sequence and the lower one uses \(c=1\) for the Gaussian sequence.
Taking \(t,L\) to infinity in that order, then \(\delta,\theta\) to zero in that order, removes both errors and gives (4), including \(a=0\).

### Sources and scope

The cited C1829 identities and limit argument require no automorphism hypothesis at these uses.
I checked C1830's gain convention and comparison, including the normalization of its independent example against [C1216 (15)](../../claims/Yin_C_A1216_v1.md#an-independent-weight-with-small-drift).
C1834 supplies a comparison only.
I found no missing substantive source at the inspected interfaces.
This finding covers C1841 and the indicated uses of its inputs, without a separate verdict on the full prerequisite claims or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1841_v1.md#statement) | All assumptions, uniform bounds (2)–(3) and limit (4) for each fixed finite \(M>0\). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1841_v1.md#argument) | Entire interpolation, dyadic allocation, fragment bound and normalized block comparison with independent normals. |
| [Finding](#finding) | [C1829](../../claims/Yin_C_A1829_v1.md#decision-reviewed-cumulant-sums) | Formal logarithm, partition inversion and weak convergence from Gaussian moments. |
| [Finding](#finding) | [C1830](../../claims/Yin_C_A1830_v1.md#decision-reviewed-interval-gain) | Gain definition, cutting, dyadic bounds, complete blocks and (2) at unit variance. |
| [Finding](#finding) | [C1834](../../claims/Yin_C_A1834_v1.md#decision-reviewed-zero-variance) | Comparison with bounded moments in the zero variance case. |
