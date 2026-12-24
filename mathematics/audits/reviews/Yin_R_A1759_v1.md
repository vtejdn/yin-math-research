---
author: Yin
---

# Polynomial weights on two levels with commuting conjugates

## Finding

At 2026-12-24T23:16 UTC I independently checked the full statement, argument and examples of [C1797 as initially proposed](../../claims/Yin_C_A1797_v1.md#decision-initial).
I was an isolated reviewing agent outside proof development and received the proposal and its mathematical prerequisites without development discussions, defenses or prior findings on the submission.
The argument is valid given [C1796 (2) and (3)](../../claims/Yin_C_A1796_v1.md#statement).
I checked their hypotheses and use, leaving the proof of that premise to its separate inspection.
The introductory summary should specify nonzero evaluations and normalization by \(b\) for the moment assertion, as in the numbered statement.
Without that normalization even the constant \(X=e^{-m}\) has negative log equal to \(m\).

**Labels and scale.**
Any collision forces \(u=x^{i-j}\) with \(|i-j|\le s\), which is detected within \(s+1\) letters and fixes the marked infinite cyclic group.
Combining labels there leaves at most \(2s+2\) terms, so C1790 (4) applies at the actual largest coefficient \(b\) unless the evaluation vanishes.
With disjoint lists vanishing requires both polynomials to vanish, and a single nonzero weight has its circle law up to unitary translation.
Right multiplication by a common power of \(x\) preserves the singular law and permutes group labels, so the Laurent extension costs no extra word length.

**Independent shift.**
Factoring at each root gives the stated scalar bounds by expansion and the circle mean, including roots of modulus zero or one.
On the circle \(|1+r z^{-1}|=|1+\overline r z|\).
Hence the centered log difference is a sum of at most \(2s\) centered binomial terms, with squared block norm \(O_s(n)\) by C1794 (3).
After division by \((s+1)b\) both weights have modulus at most one, and C1790 (4) supplies the exponential lower tail for the weight containing \(b\).
C1789 (3) applies with \(\beta=1/2\), \(a=0\) and threshold parameter \(t+\log(s+1)\), allowing reversal.
Only the log moduli enter its determinant formula, so dropping monomials and conjugating the reversed factors gives the same determinant logarithm and meets C1795 (1).
The shift sum test in C1795 preserves agreement through \(R\).

**Finite quotient.**
The average projection sends \(y\) to \(h(y)w\) with \(w\ne0\) since it fixes the nonzero \(v=u^d\).
Thus \(k+dj=0\) would force the invariant element \((ux^j)^d\) to be trivial, contradicting disjointness by torsion-freeness.
This verifies the obstruction for every required integer, including when \(d=1\) or the orbit has smaller period.
With the original phases, the matrix determinant is \((1-Y)\prod_i f_i\).
The integrable loss \(B\) and integrable log weights justify the two normalized traces and the independent wrap mean, giving \(\ell(\widetilde X)-\ell(X)=\mathbb E B/d\).
For \(K<d\) the second moment suffices for (3), and for \(K\ge d\) the signed bound gives the stated gain.
For nonisomorphic markings C1795 (2) bounds the resulting cost times \(\sqrt R\) by \(O_s(L^{5/2}/\sqrt d)\), uniformly bounded.

Putting the weight containing \(b\) on the diagonal can invert \(Y\), which preserves \(B\).
The maximum diagonal loss has second moment \(O_s(L^2)\) by a union bound, and summing the dyadic maxima in \(L^2\) gives squared norm \(O_s(dL^2)\) for the centered partial sums.
Since \(L^4=O(dL^2)\), C1794 (5) yields the latter bound also for the positive log inverse norm at scale \(b\).
The rank one comparison charges at most \(1/d\) and only on the event that the least singular value is at most \(be^{-t}\).
The resulting extra term is at most \(C_s L^2/t^2\) for \(d\le t^2\) and at most \(t^{-2}\) otherwise.
The tail tends to zero, excludes a kernel and has vanishing integrated \(p\)-moment tails for \(0<p<2\), uniformly at fixed \(s,p\).
Taking \(p=1\) and using the stated norm bound gives the claimed absolute bound on the normalized logarithm.

**Endpoints and sources.**
With \(f=1,\ g=1-z\), the Heisenberg marking in C1794 gives \(1-a+b\) with unit coefficient scale and a positive \(t^{-2}\) leading term by [C1206 (2)–(3)](../../claims/Yin_C_A1206_v1.md#three-asymptotics).
For the [lamp comparison](../../claims/Yin_C_A1792_v1.md#reading-short-words) used by C1795, translating the marked lamp places that same weight on the right.
The positions in \([-R,R]\) remain distinct modulo \(2R+1\), and the single lamp logarithm has mean zero and positive finite variance, so [C1216 (1)](../../claims/Yin_C_A1216_v1.md#moving-lamps) gives a positive limit after scaling the gap by \(\sqrt{2R+1}\).
Both examples satisfy the hypotheses with integral coefficients and degree one.
I found no missing source at the invoked scope.
The circle identity matches [Deninger, Section 1, pp. 1–2, as recorded in Den09](../literature/Den09/Yin_U001.md#mahler-measure), including unit-circle zeros.
I used the cited results at their stated scopes without reauditing the earlier proof chains.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1797 statement](../../claims/Yin_C_A1797_v1.md#statement) | Both uniform bounds, vanishing, logarithmic consequences, sharpness and the Laurent extension. |
| [Finding](#finding) | [C1797 argument](../../claims/Yin_C_A1797_v1.md#argument) | Full deduction and examples conditional on C1796 (2) and (3). |
| [Finding](#finding) | [C1796](../../claims/Yin_C_A1796_v1.md#decision-initial) | Hypotheses, second moment and signed comparison as premises only. |
| [Finding](#finding) | [C1795](../../claims/Yin_C_A1795_v1.md#decision-reviewed-cyclic-locality) | Independent shift comparison, identification radius and lamp example. |
| [Finding](#finding) | [C1794](../../claims/Yin_C_A1794_v1.md#decision-reviewed-cyclic-moments) | Variance, projection, traces, cyclic inverse, rank comparison and Heisenberg example. |
| [Finding](#finding) | [C1793](../../claims/Yin_C_A1793_v1.md#decision-reviewed-winding) | Circle mean for polynomial weights and a uniform wrap. |
| [Finding](#finding) | [C1790](../../claims/Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Sublevel bound (4) at bounded support size. |
| [Finding](#finding) | [C1789](../../claims/Yin_C_A1789_v1.md#decision-reviewed-stationary-blocks) | Stationary determinant formula, reversal and spectral tail (3). |
