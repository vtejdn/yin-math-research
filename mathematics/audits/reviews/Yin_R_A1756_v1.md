---
author: Yin
---

# Uniform logarithmic tails and the cost of a finite cyclic quotient

## Finding

At 2026-12-24T23:06 UTC I found that the full argument of [C1794 v1 through its initial decision](../../claims/Yin_C_A1794_v1.md#decision-initial) of 2026-12-24T23:04 UTC proves (1), both bounds in (2) and the stated consequences.
I performed this initial independent review for Yin as a separate agent with no role in proof development.
I received the fixed proposal, its mathematical prerequisites and the governing rules in isolation, without development dialogue, defenses or prior findings on the submission.
I checked the proposed argument and its cited inputs, then consulted the relevant findings on those inputs.

### The independent shift and the two traces

Each \(x_i\) has infinite order, so its character value has Haar circle law by vanishing of every nonconstant Fourier moment.
If a product of \(s\) factors has modulus at most \(e^{-t}\), some factor has modulus at most \(e^{-t/s}\).
The arc bound therefore handles either single weight and gives an exponential lower tail for the weight with prefactor of modulus \(M\).
After division by \(2^s M\) both weights have modulus at most one, and integrating the shifted tail gives the required exponential excess with a positive rate depending only on \(s\).
For two nonzero weights the centered log difference is a signed sum of \(2s\) centered binomial logarithms.
Applying the \(L^2\) triangle inequality to the estimates from C1792 (3) gives (3) here, also for periodic actions and parameters of modulus one.
Thus C1789 (3) applies with \(\beta=1/2\) and logarithmic exponent zero, using reversal if necessary.
Its threshold before division is \(2^sM e^{-t}\), which covers (1).
When \(d=\infty\), the powers of \(u\) split the quotient and this is the original operator.

For finite \(d\), conjugation has period dividing \(d\) since \(v=u^d\in H\).
The averaging projection sends \(H\) onto \(\mathbb Z w\) and fixes the nonzero vector \(v\) in the rationalization.
Thus \(w\ne0\), the integer coefficient of \(w\) is well defined, and \(k\ne0\).
The projection argument also applies before the case split on vanishing weights.
Left multiplication uses \(xu^i=u^i x_i\) and inserts \(v\) only at the wrap.
The averaged diagonal vanishes on each nonidentity group element since a fixed coset with zero translation would fix a group element.
For the independent shift the subgroup used for Fourier transformation is \(H\times\langle\widetilde u^d\rangle\), giving exactly the independent phase.
Both normalized traces and the determinant formula include \(d=1\), where the single entry is \(f_0-\chi(v)g_0\).

### Cancellation and the inverse

Haar translation by \(z^h\) gives the constant \(A=\chi(v)(b/a)^d\), exponent \(k\) and \(2sd\) factors of the two allowed signs in C1793.
The order at zero is \(k\), excluding identical cancellation even for repeated factors.
The bounds hold conditionally on the original character and survive integration.
The independent phase has mean logarithm \(\log\max(1,|Y|)\) for the cancellation factor, including \(|Y|=1\).
The positive part is bounded by \(\log 2+\log^+|Y|\), so this mean also controls integrability of the negative part.
The original phase is covered by (4).
Subtracting normalized log determinants gives \(\mathbb E B/d\) in the stated order.
The signed estimate divided by \(d\) gives \(O(s\log(K/(sd))/K)\) for \(K\ge2sd\), sufficient for (2).

The norm of each power of the weighted shift is the largest modulus of the corresponding cyclic products.
The centered sum on each such interval is a difference of two prefix sums, even across the wrap, and \(d\mu=\log|Y|\).
This yields (5) with the diagonal inverse on the left.
Multiplication by \(-U^{-1}\) gives \(D_g-U^{-1}D_f\), reversing the intervals and inverting \(Y\) without changing \(B\).
The diagonal maximum has tail at most \(\min(1,C_s d e^{-t/s})\), hence the asserted second moment.
For the prefix maximum each dyadic scale contributes at most \(C_s\sqrt N\) in \(L^2\) by summing (3) over disjoint blocks.
Since \(N<2d\), the triangle inequality and (4) give (6).

Intersecting the small singular subspace of the original matrix with the kernel of the phase change loses at most one dimension and preserves the closed threshold.
Any excess count requires the original least singular value to meet that threshold.
Dividing its probability by \(d\) cancels the factor \(d\) in (6), and splitting at \(d=t^2\) gives (1).

### Consequences and source scope

The trace bound excludes a kernel by faithfulness.
For each fixed \(0<p<2\), the tail contribution to the \(p\)-th moment above log level \(T\) is \(O_{s,p}(T^{p-2}(1+\log T)^2)\), including the boundary term.
The coefficient sum bound \(2^{s+1}M\) suffices for renormalization even when labels coincide, using the probability bound one for bounded \(t\).
For three distinct labels the alternate pair has conjugates \(x_i^{-1}\) and exchanges the two shifted coefficients, giving \(s=1\) whenever either is nonzero.
In the integral Heisenberg example the conjugates are central multiples of \(a^{-1}b\), and sending both generators to one kills \(H\) while mapping the quotient onto \(\mathbb Z\).
C1206 applies with weight \(1-z\) and scale one, giving a strictly positive limit of \(t^2\) times the spectral tail and hence divergence at \(p=2\).

I found the source identifications adequate.
The circle identity in [C1793](../../claims/Yin_C_A1793_v1.md#controlling-the-logarithmic-derivative) matches [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure), Section 1, pp. 1–2, with Haar probability and boundary roots allowed.
I used the accepted inputs at the scopes below with [R1755](Yin_R_A1755_v1.md#finding), [R1754](Yin_R_A1754_v1.md#finding), [R1751](Yin_R_A1751_v1.md#finding) and [R1157](Yin_R_A1157_v1.md#finding).
This review covers their applications in C1794 and makes no fresh whole-proof assessment of the prerequisites or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1794_v1.md#statement) | All hypotheses, uniform tail, moment and normalization consequences, trinomial endpoint and both finite quotient estimates. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1794_v1.md#argument) | Whole proof including both traces, (3)–(6), the phase comparison, degenerate cases and the sharpness example. |
| [Finding](#finding) | [C1793](../../claims/Yin_C_A1793_v1.md#decision-reviewed-winding) | Both moment bounds and signed decay with \(m=2sd\), and the circle mean identity. |
| [Finding](#finding) | [C1792](../../claims/Yin_C_A1792_v1.md#decision-reviewed-local-levels) | Centered binomial estimate (3) for the individual factors. |
| [Finding](#finding) | [C1789](../../claims/Yin_C_A1789_v1.md#decision-reviewed-stationary-blocks) | Stationary tail (3), positive exponential rate, trace and reversal for the independent shift. |
| [Finding](#finding) | [C1206](../../claims/Yin_C_A1206_v1.md#decision-reviewed-rotation-tail) | Positive spectral tail asymptotic and second moment failure at scale one. |
