---
author: Yin
---

# Mass and logarithmic bounds in general approximation

<a id="jz19b-u001"></a>
## The estimate in Proposition 10.8

On 15 December 2026 UTC the reviewer of [C695](../../../claims/Yin_C_A0695_v1.md#statement) identified an issue with the normalization in the [author manuscript](readme.md).
I checked the following passages there directly.
[Section 2.6, p. 9](../../../literature/pdf/JZ19b--author.pdf#page=9) uses a free left action of a countable group \(H\) with finitely many orbits and a commuting right action of a finitely generated free group.
Rank and trace are divided by the number of \(H\)-orbits.
On [pp. 33–35](../../../literature/pdf/JZ19b--author.pdf#page=33) a positive matrix \(A=BB^*\) with \(n\) inputs gives the sum of the spectral measures of all \(n\) basis vectors at every orbit representative, divided by the number of orbits.
This has mass \(n\), even though the text calls it a probability measure.
The normalization by orbits alone agrees with the rank and kernel definitions.

For this convention [Lemma 10.6, pp. 35–36](../../../literature/pdf/JZ19b--author.pdf#page=35) gives weak convergence.
Indeed the approximating actions give convergence on every group word by the fixed point test, hence on the traces of powers of \(A\).
Lemma 10.4 gives a common compact spectral interval \([0,a]\), so uniform approximation and the mass bound suffice for every continuous function.

In the proof of [Proposition 10.8, p. 37](../../../literature/pdf/JZ19b--author.pdf#page=37) the upper estimate \(a\log a\) for the integral above a small cutoff can fail.
For \(B=2I_5\), the support parameters of pp. 33–35 give \(a=4\), the measure is \(5\delta_4\), and the lower bound \(C=5\log 4\) holds.
The integral on \((0,\varepsilon)\) for \(0<\varepsilon<1\) vanishes, whereas the claimed lower bound \(C-a\log a=\log 4\) is positive.

Take \(M\ge\max(1,a)\).
The integral of the positive part is at most \(n\log M\).
Writing \(\mu_k\) for the approximating measures, a uniform lower bound \(C\) on the integral with zero omitted gives
\[
             \mu_k((0,\varepsilon))
                   \le\frac{n\log M-C}{-\log\varepsilon}
                    \quad(0<\varepsilon<1).
\]
Weak convergence on the closed set \(\{0\}\) and the relatively open sets \([0,\varepsilon)\) now gives convergence of the mass at zero.
Along cutoffs outside the atoms of the limiting measure, the integral on \([\varepsilon,M]\) converges for each cutoff, with lower bound \(C\) since all omitted terms are nonpositive.
Decreasing the cutoffs to zero gives the asserted lower bound on the limit.
Thus the two conclusions of the proposition hold at the indicated normalization.

[Section 12.1, p. 44](../../../literature/pdf/JZ19b--author.pdf#page=44) constructs such models from a normal subgroup with amenable quotient by retaining finite sets of orbits and completing each partial generator to a permutation on them.
I checked the construction, without auditing the ensuing Theorem 12.1 here.
The [independent review](../../reviews/Yin_R_A0646_v1.md#finding) describes the left and right conventions in C695.
That argument uses the [direct estimate in C641](../../../claims/Yin_C_A0641_v1.md#singular-limits).
I have not compared this wording with the published chapter or audited the entire survey.
