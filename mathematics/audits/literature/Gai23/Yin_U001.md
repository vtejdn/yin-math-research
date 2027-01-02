---
author: Yin
---

<a id="gai23-u001"></a>
# Interval normalization and the use of normality for the lower bound

I checked [Gai23](readme.md#yin), printed pp. 33–35 and 37–40 in English, with comparison to the corresponding definitions, estimates and normality step in Russian, on 2 January 2027 UTC.

<a id="normalized-flat-functions"></a>
## Normalized flat functions

**Definition.**
For \(I=[0,1]\), [p. 33](../../../literature/pdf/Gai23--en.pdf#page=3) distinguishes the normalized class from functions with bounds \(c K_f^n M_n\) for variable constants.
In the normalized class both constants are one.
[Page 34](../../../literature/pdf/Gai23--en.pdf#page=4) defines \(J_M(x)\) as the supremum of \(|g(x)|\) for \(g\) in this normalized class with all derivatives, including order zero, zero at zero.
It is enough to use this one endpoint.
The quantity \(P\) on p. 33 and the class \(C_I^0\) on p. 35 impose the extra endpoint one.
The [Russian definition on p. 34](../../../literature/pdf/Gai23--ru.pdf#page=4) has the same bounds and one endpoint for \(J_M\).

The regularity requirements on \(m_n=M_n/n!\) on p. 33 agree with the [conditions in Gai18](../Gai18/Yin_U001.md#normalization-and-weights).
Read the \(1/n\) powers for positive \(n\), since the displayed supremum has no literal term with exponent \(1/0\).
For \(y>0\), the functions \(H_0(y)\) and \(H(y)\) on [pp. 37–38](../../../literature/pdf/Gai23--en.pdf#page=7) are, respectively, the supremum and sum of \(1/(m_n y^{n+1})\) over \(n\ge0\).
Condition (3.7) is \(\int_0^d\log\log H(y)\,dy<\infty\) with \(H(d)=e\).
Immediately before (3.7) the English text refers to quasianalyticity while the [Russian text, p. 38](../../../literature/pdf/Gai23--ru.pdf#page=8) says nonquasianalyticity.
I use the displayed convergence condition.
Condition (4.1) uses \(H_0\) with its corresponding endpoint.

For comparison, [MS02, Section 2.1, pp. 6–7](../../../literature/pdf/MS02--arxiv-v1.pdf#page=6) takes the same derivative bounds and zero jet at zero on the whole real line in its definition of \(\delta_{\{M_n\}}\).
It discusses the different orders furnished by Taylor's formula and by Bang's argument for slowly growing ratios.
The global supremum gives a lower bound for the interval supremum by restriction.
An upper bound on the former alone would not give the needed upper bound on the latter.

## Two lower estimates

[Theorem 3.2, p. 38](../../../literature/pdf/Gai23--en.pdf#page=8) records \(J_M(x)\ge1/(q_1 H(x/2))\) for a fixed positive \(q_1\) under regularity and (3.7), citing [Gai18](../Gai18/Yin_U001.md#theorem-3-and-the-invocation-of-lemma-2).
[Theorem 3.3, p. 39](../../../literature/pdf/Gai23--en.pdf#page=9) gives \(J_M(x)\ge1/(K H_0(x))\) under regularity and the bilogarithmic condition for \(H_0\).
The stated \(K\) is \((1+L)C\) with \(L=\sup_{n\ge1}nM_{n-1}/M_n\) and a finite positive \(C\) independent of \(x\).
Both lower bounds occur on [p. 39 in Russian](../../../literature/pdf/Gai23--ru.pdf#page=9).
The upper estimate of Theorem 3.3 follows directly by Taylor's formula on the segment from zero to \(x\) and taking the infimum of \(M_n x^n/n!\).

## Evaluation versus normality

For \(E=\{0\}\) the space on [pp. 39–40 in English](../../../literature/pdf/Gai23--en.pdf#page=9) and [p. 40 in Russian](../../../literature/pdf/Gai23--ru.pdf#page=10) consists of functions analytic off zero with \(|f(z)|\le C_f H_0(|z|)\) for some finite \(C_f\).
The norm is \(\sup_{\operatorname{Im}z\ne0}|f(z)|/H_0(|\operatorname{Im}z|)\).
The proof uses normality of its unit ball to assert that the least radial constants \(C_f\) are uniformly bounded on that ball.
The local bounds off zero in normality do not by themselves give this assertion with a prescribed weight at the puncture.
The proof then uses that constant for all positive evaluation points \(\delta\le1\) before extending the functional to the space for \(E=I\).
The resulting jet calculation concerns the endpoint zero.
I do not accept the stated uniform bound or either lower estimate as input.

I searched the title and authors, correction notices, estimates for the depth of zero, and related work on nonquasianalytic classes.
This located the comparison with MS02 and the earlier statement in Gai18.
I found no correction resolving these particular lower estimates in that search.
This is a scoped inspection, without a finding on the unrelated results or a claim about all other editions.

[The regular sequence in C3064](../../../claims/Yin_C_A3064_v1.md#a-regular-sequence-with-long-constant-intervals-of-ratios) disproves the two lower bounds under the printed hypotheses.
[The finite polynomials there](../../../claims/Yin_C_A3064_v1.md#explicit-polynomials-for-the-normality-step) also disprove the uniform evaluation estimate directly.
[R3059](../../reviews/Yin_R_A3059_v1.md#finding) independently checked these conclusions in the two editions.
The Taylor upper bound of Theorem 3.3 is unaffected.
