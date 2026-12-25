---
author: Yin
---

# Small singular values from averaged powers and the radial logarithm

## Finding

At 2026-12-25T04:49 UTC I independently checked the complete [proposal of C1863](../../claims/Yin_C_A1863_v1.md#decision-initial) dated 2026-12-25T04:48.
I find (1)–(5) and the stated consequences valid under their respective hypotheses.
I worked in a separate agent context and took no part in development.
I received the fixed proposal, access to the cited mathematical inputs at their invoked scope and the review rules, without development dialogue, defenses or prior findings on the proposal.
I checked the trace calculation directly before consulting the corresponding estimate in [R409](Yin_R_A0409_v1.md#lamp-comparison) for C468.
This finding covers C1863 alone.

### The contraction and the subspace estimate

For fixed \(N\) the growth assumption gives both \(\sup_L\tau(D_L^2)<\infty\) and \(\tau(E_L)\le r^{2L}\|X^L\|_2^2\to0\), the latter by cycling \(D_L^{-2}\le I\) in the trace.
Compressing \(Y_L^*Y_L-I\le E_L\) to its positive spectral subspace bounds the squared \(L^2\) error of the polar truncation because \((s-1)_+^2\le(s^2-1)_+\) for \(s\ge0\).
In the telescoping trace each error term is bounded by \(\|Y_L^i\|_2\|Y_L-Z_L\|_2\) for some fixed \(i\), since the remaining factor is a power of the contraction.
Similarity gives the required uniform bound \(\|Y_L^i\|_2\le\|D_L\|_2\|r^i X^i\|\) and the exact trace \(r^i\tau(X^i)\).
Thus the geometric expansion of \(P_L\) has trace limit \(J_X(r^2)\), with a summable majorant independent of \(L\).
Multiplication by \(W^*\) and \(W\) gives \(I-r^2 Z_L^* Z_L\ge(1-r^2)I\), proving positivity.

Restricting the map \(1_{(d,\infty)}(D_L)(I-X)\) to the small singular subspace costs at most the trace of the target projection when taking its kernel, by polar decomposition.
For \(L\ge N\) the first \(N\) weighted powers there differ from \(r^j\xi\) by at most \(\sqrt N dh\|\xi\|\) each.
Since \(r^{N-1}\ge e^{-1}\), each has norm at least \(\|\xi\|/4\), giving the factor \(\sqrt N/4\) for \(D_L\).
The relative error for \(I-Y_L\) is therefore at most \(1/N+4dh/\sqrt N\le4/(3N)\).
The second restriction costs at most \(N^2\|Z_L-Y_L\|_2^2\to0\).
On the intersection the norm bound for \(W\) is \((1+4r/3+r)/N\le4/N\).
Both invertible maps \(D_L,W\) preserve projection traces, again by polar decomposition.
On the image under \(W\), the compression of \(P_L\) dominates \(N/16\) times the image projection, whose trace is thus at most \(16\tau(P_L)/N\).
These estimates hold for each \(L\ge N\), justifying the lower limit in (1) including \(h=0\).

### Distribution and logarithm

The measure \(U\mapsto\tau(e1_U(|X^j|))\) is positive and dominated by the full trace measure by cyclicity, even when the projections do not commute.
Scalar Hölder gives the claimed power of \(\tau(e)\), including exponent zero at \(p=2\).
With \(d=\epsilon^{-1/p}\sqrt N A_N\) this gives \(\tau(e)\le\epsilon\) for finite \(p\), while at \(p=\infty\) the operator bound gives a zero tail.
The argument of \(F_X\) in (2) saturates the condition on \(hd\) in (1).
Under (3), blocks numbered \(m\ge0\) contribute at most \(A^2 N^{2\alpha} e^{-2m}(m+1)^{2\alpha}\) each to \(A_N^2\).
For \(h>0\), \(b=1+\alpha+\delta/p\) and \(R=(c_\alpha B^{1/p}/(Ah))^{1/b}\), the choice \(N=\lfloor R\rfloor\) when \(R\ge2\) yields the factor \(BR^{-\delta}\), with \(B\)-exponent \(1-\delta/(pb)=(1+\alpha)/b\).
The mass bound covers both \(R<2\) and \(BN^{-\delta}>1\).
The estimates hold uniformly for \(uX\) since \(1-ut\ge1-t\) and \(\delta\le1\).
Normality and faithfulness give injectivity at zero.

At fixed \(\lambda>0\), the trace derivative follows by cyclicity on powers of \(T_u^*T_u\) and uniform approximation of \(1/(s+\lambda)\) on the common spectral interval.
The regularized inverse factor is \(f_\lambda(T_u^*T_u)S_u\) in \(L^2\), with \(f_\lambda(s)=s/(s+\lambda)\).
Injectivity gives convergence to \(S_u\) by bounded approximation in \(L^2\) and normality.
On \(0\le u\le a<1\), \(\|X\|_2\sum_{k\ge0}a^k\|X^k\|_2\) dominates the absolute derivative, allowing passage to the limit and termwise integration with the stated minus sign.
The logarithms decrease from a common upper bound as \(\lambda\downarrow0\).
At the radial endpoint the error of clipping below \(q\) is \(\int_0^q F_{uX}(h)\,dh/h=O(q^{\delta/b})\) uniformly, while the clipped trace is norm continuous.
This proves (5), which scales by the matrix size on passing from the normalized matrix trace to the sum.
If all positive powers have zero trace, the series vanishes and \(J_X=1\).
Then \(p=2,\alpha=0,\delta=1\) give the exponent \(2/3\) in (4) for uniformly bounded \(L^2\) powers.

### Source scope

The [resampling argument of C468](../../claims/Yin_C_A0468_v1.md#resampling) supplies precisely the polynomial approximation method used above.
Here the trace is finite and \(T_u^*T_u\) has bounded norm derivative, so the approximation error after differentiation is bounded by the uniform scalar derivative error times that norm bound.
The [free pencil comparison of C1818](../../claims/Yin_C_A1818_v1.md#statement) motivates the positive resolvent estimate only.
No free generators or coefficient symmetry enter this proof.
I found no missing substantive source input and did not reassess either comparison theorem in full.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1863_v1.md#statement) | All hypotheses and conclusions of (1)–(5), including endpoints, zero power traces and matrix normalization. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1863_v1.md#argument) | Complete metric, trace, dimension, tail, optimization and logarithmic arguments. |
| [Finding](#finding) | [C468](../../claims/Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Cyclic polynomial trace differentiation and uniform approximation of the derivative in the resampling section. |
| [Finding](#finding) | [C1818](../../claims/Yin_C_A1818_v1.md#decision-reviewed-sharp-resolvent) | Positive resolvent comparison in (1) as motivation only. |
