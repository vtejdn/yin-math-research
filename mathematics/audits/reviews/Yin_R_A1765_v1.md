---
author: Yin
---

# Conditional drift and common approximation of sparse logarithms

## Finding

At 2026-12-24T23:48 UTC I independently checked the full [C1803 proposal](../../claims/Yin_C_A1803_v1.md#decision-initial) dated 2026-12-24T23:46 UTC.
I was a separate reviewing agent with no role in developing the proof.
I read the fixed proposal and then its mathematical inputs at the uses below, including only the [initial C1802 proposal](../../claims/Yin_C_A1802_v1.md#decision-initial) for its relative bound.
I received no development discussion, defense or earlier review of this submission.
The argument establishes (1)–(3) with the stated uniformity.

### Normalization and conditional moments

Equality of two labels, including the constant, is tested by a difference of length at most two.
Normalization presupposes a nonzero combined coefficient.
After discarding zero coefficients, the remaining \(s\le r+1\) characters are distinct on both groups.
Connectedness excludes torsion in each dual, so C1790 (4) gives the claimed exponential lower tail even when the characters satisfy further relations.
This yields all logarithmic moments and suffices for independent sampling and \(P=0\) over the bounded range of \(N\).
A single normalized term gives \(F=0\).

For large \(N\), multiplying the kernel by either \(D\) or \(D^2\) costs at most four additional units of Fourier length, with \(rq(m-1)+4\le N\).
In integrating a surviving character over \(G'\), the factor from \(-y\) is one by the common tests.
Thus C1798 (5) applies with the new fixed power \(q\), including to the kernel alone, in either order and for coincident groups.
Only after this transfer to \(G\) does evenness replace the integral of the signed \(D\) by that of \(S/2\).
All these tests are finite for fixed \(A(y)>0\).
The conditional density is bounded by \(1/Z\), so the logarithm is integrable there as well.

### Uniform tails

The cube covering in C1801 works also when the larger ball fills the group.
Together with the positive lower bound on the inner ball it gives the normalized annular factor \(O_r(2^{-(2q-r)j})\).
The determinant argument in C1798 (6) uses a basis after restriction to each compact ball, so degeneracies can only reduce the number of sample points.
It bounds both \(S\) and \(D\) using the same points independently of \(y\).

At each such point \(|S|+D^2\) is exactly the variable in C1802 (2), and the retained character distances are at most \(2^j/m\).
I checked the relative estimate at this use.
In C1802 the bounded frequencies after interval rescaling give uniform derivative and sublevel bounds by compactness of the normalized derivative states and the divided difference estimate.
The monotonicity count from C1798 then confines \(B>t\) for \(t\le1\) to \(O_s(t^{-1/2})\) integer positions near interval ends.
For large \(t\), \(B>t\) forces one of the forward or backward modulus ratios to exceed \(c t^{1/4}\).
The relative sublevel argument charges each maximal passing interval with failing parent to a fixed fraction of its length where a coarse jump occurs.
For a passing whole interval, separation across the frequency gap and fixed grid sampling reduce a small supremum ratio to one on a shorter list.
The resulting dyadic sum converges since \(1/(s-2)>1/(s-1)\) for \(s>2\), and two singleton lists exclude arbitrarily small ratios for \(s=2\).
The integer averaging contributes the translation length factor.

Weakening the large threshold exponent to \(\gamma=1/(4r)\) is valid since \(s-1\le r\).
The union bound at thresholds \(c_r2^{(\kappa-1)j}t\) costs a geometric series with ratio \(2^{1-(\kappa-1)\gamma}<1\), where \(\kappa=2q-r\).
This proves (6) without requiring an integrable majorant for \(H\).

### Drift, jumps and approximation

Concavity controls the positive part of the conditional mean by \(\tfrac12\log(1+H)\), whose expectation is \(O_r(1/N)\) since both ends of the integral of (6) against \(dt/(1+t)\) converge.
Reversal preserves the joint kernel and negates the increment.
After applying \(|b|=2b_+-b\) to the two oriented conditional means, the signed terms cancel upon integration.
The second moment test at threshold \(e^{2x}-1\) gives (7) by averaging the truncated bound in both orders.
At zero the exponential cost has derivative \(O_r(x)\), and at infinity \(\eta<4\gamma\).
The power integrals converge for \(p>1\), with the logarithmic loss at \(p=1\) obtained by splitting at \(1/N\).

With the second point always in \(G_1\), the same convolution polynomial works on both groups by the drift bound for \(p=1\) and conditional Jensen for \(p>1\).
Its real values and Fourier support follow from the kernel.
The constant Fourier coefficient dominates each nonnegative coefficient, so \(Z\ge(2N+1)^{-r}\).
Integrating the conditional lower tail capped at one therefore costs only \(O_r(\log(2N))\) uniformly in the first point.

The cited project arguments supply the required interfaces.
C1802 gives its own interval proof, so the comparison there with Nazarov is unnecessary for this deduction.
I did not audit that attribution, C1802's sharpness example or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1803 statement](../../claims/Yin_C_A1803_v1.md#statement) | All of (1)–(3), including a coupling independent of the coefficients and one polynomial for both groups. |
| [Finding](#finding) | [C1803 argument](../../claims/Yin_C_A1803_v1.md#argument) | Entire proof, including normalization, repeated groups, conditional moments, annular summation and all integrability bounds. |
| [Finding](#finding) | [C1802 initial](../../claims/Yin_C_A1802_v1.md#decision-initial) | Relative bound (2) for the retained characters and its use at each fixed translation. |
| [Finding](#finding) | [C1798](../../claims/Yin_C_A1798_v1.md#decision-reviewed-log-coupling) | Conditional test (5), restricted evaluation sets (6) and the monotonicity count used in C1802. |
| [Finding](#finding) | [C1801](../../claims/Yin_C_A1801_v1.md#decision-reviewed-three-per-level) | Comparison of Haar ball measures on arbitrary image subgroups. |
| [Finding](#finding) | [C1790](../../claims/Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Sublevel estimate (4) for normalized sums on torsion-free character groups. |
