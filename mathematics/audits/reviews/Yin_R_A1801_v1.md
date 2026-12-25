---
author: Yin
---

# Boundary exponents on a single finitely presented torsion-free group

## Finding

At 2026-12-25T02:32 UTC I found the full statement and argument of [C1838 v1](../../claims/Yin_C_A1838_v1.md#decision-initial) correct, including the four-term constant and the moment assertions.
I reviewed the proposal independently in an isolated agent context, with no role in its development.
I first read the fixed submission through its initial decision and the mathematical inputs at their cited uses.
I received no proposer discussion, defense or earlier review of this submission.
After forming my findings I checked the relevant portions of the prerequisite reviews cited below.

### Group and quantile

In C1030 the shifts of the lamp commute by induction on the distance and map to the independent Laurent monomials.
The increasing union of conjugate lamp groups is torsion-free abelian, and the quotient of \(\mathcal B\) by this union is \(\mathbb Z^2\).
The shift and its lamps generate the required wreath product inside \(\mathcal B\).
Taking the direct product of \(\mathcal B\) with \(\mathbb F_2\) preserves finite presentability and torsion-freeness.
Left multiplication on each right coset gives a copy of the subgroup representation, with the identity vector in the subgroup copy giving the trace.
The absence of nonzero periodic elements concerns the finitely supported characters of the compact lamp dual.
It gives ergodicity by the Fourier criterion in [C1831](../../claims/Yin_C_A1831_v1.md#statement), even though the compact dual itself has periodic points.

The inverse substitution is \(v_1=v,\ v_2=wv\), with \(U\) commuting with both letters.
All lamp supports fit one finite box in C1825, padding the list if necessary.
The translating and constant levels are distinct, and the coefficient of \(w\) in \(|P+Qw|^2\) is \(\overline P Q\ne0\) almost everywhere.
This checks injectivity and the nonscalar hypothesis at their respective uses.
For coefficient maximum \(b_0\) the relative mass at \(t+\log b_0\) equals the absolute mass at \(t\), preserving the equivalent.

The circle integral gives the denominator \(\sqrt{(s+R)^2-4|PQ|^2}\).
The positive solution satisfies
\[
 \frac{(1-q)s}{q}=\frac{qR+\sqrt{q^2R^2+(1-q^2)D^2}}{1+q}.
\]
Scaling by \(1/|B|^2\) gives the quantile of the quotient in the convention of C1831.
For \(D>0\) the reciprocal squared modulus has free mean \(|B|^2/D\) by the same integral at zero.
This verifies the finite lower endpoint hypothesis of C1832 in both constructions.
Differentiating the inverse hyperbolic sine term gives \(1/((1-q^2)\sqrt{q^2+(1-q^2)W^2})\).
The bound by \(1/(q(1-q^2))\) justifies differentiation on compact interior intervals, with the positive sign for \(h(1-q)\) in (3).

### Exponents and moments

Each \(E_i\) is comparable to the maximum absolute angle in its block raised to \(2r\).
The nonconstant product \(E\) avoids both zero and one almost surely by the Laurent polynomial zero set argument.
Consequently \(0<W<1\) almost surely, and boundedness of \(E\) makes \(W\) comparable to the product of the independent \(U_i\) raised to \(4r/b\).
Fixed multiplicative changes in the sublevel parameter preserve both orders in (4).
Cancellation of \(2E\) in the endpoint quantile leaves just \(-\log|1-y|\).
Its translates are independent regardless of overlap among translates of the blocks, giving endpoint mean zero and variance \(\pi^2/12\).

With \(L=\log(1/q)\), the contribution of small \(z\) in the slope comparison has order \(\int_{v_0}^L e^{(1-\alpha)v}v^{k-1}\,dv\) for fixed large \(v_0\).
For \(\alpha<1\) this gives \(q^{\alpha-1}L^{k-1}\), and for \(\alpha=1\) it gives \(L^k\).
For \(\alpha>1\) the exact limiting slope is \((\mathbb E(1/W)-1)/2\), finite and positive.
The leading equivalent in C1837 (1) fixes the exponents uniquely from these comparisons.
For \(\beta=a/d>1\) one may take \(r=a,\ b=4d,\ k=m+1\).
The two choices at \(\beta=1\) cover every positive degree and degree zero respectively.
C1837 (3) applies with positive variance in all cases.
At the critical order the tail integral has integrand comparable to \(1/(t(\log t)^{m\beta})\), proving the endpoint criterion.

### Four terms

The two translated logarithms have mean zero and combine to give cosine coefficients \(-\cos(n\pi/3)/n\).
The variance is \(\frac12(\frac14+\frac{3}{4\cdot9})\zeta(2)=\pi^2/36\), also the asymptotic variance by independence of the shifts.
At the two roots the absolute derivatives of the four local inverse branches of \(W\) each approach \(2/\sqrt3\).
Haar normalization and the factor \(1/2\) in (3) give \(H=2/(\pi\sqrt3)\) multiplying \(\log(1/q)\).
With \(\beta=m=1\), C1837 gives \(K=1/H\) and coefficient \(K\pi^2(\pi^2/36)^2/12=\pi^7\sqrt3/31104\).
The four distinct terms have coefficient maximum one.
Integrating \(3s^2F_X(s)\) up to \(t\) gives three times this coefficient multiplying \(\log\log t\).

### Sources and limits

The recorded inputs suffice for the mathematics and attribution at these uses.
I checked the presentation convention in [R989](Yin_R_A0989_v1.md#finding), the circle logarithm in [R1167](Yin_R_A1167_v1.md#finding), and the corresponding weight, endpoint, normalization and boundary interfaces in [R1788](Yin_R_A1788_v1.md#finding), [R1795](Yin_R_A1795_v1.md#finding), [R1796](Yin_R_A1796_v1.md#finding) and [R1800](Yin_R_A1800_v1.md#finding).
The comparison in C1216 uses fixed coordinates and exponent \(2+b/(2m)\), covering the stated rational range.
This review accepts the prerequisites at their invoked scopes and does not re-audit all their sources or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1838_v1.md#statement) | Fixed group, all rational exponents and integer degrees, injectivity, threshold behavior and four-term equivalent. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1838_v1.md#argument) | Whole proof, including both constructions, the sublevel and slope estimates, the exact constant and the truncated moment. |
| [Finding](#finding) | [C1837](../../claims/Yin_C_A1837_v1.md#decision-reviewed-boundary-asymptotics) | Equations (1) and (3) at the finite lower endpoint with positive variance and the critical moment criterion. |
| [Finding](#finding) | [C1833](../../claims/Yin_C_A1833_v1.md#decision-reviewed-inverse-cube) | Two free letters, nonscalarity and relative normalization. |
| [Finding](#finding) | [C1832](../../claims/Yin_C_A1832_v1.md#decision-reviewed-endpoint-slopes) | Lower endpoint by inversion, variance continuity, mean slope and product sublevel volume. |
| [Finding](#finding) | [C1831](../../claims/Yin_C_A1831_v1.md#statement) | Ergodicity criterion, logarithmic quantile and covariance conventions used through C1832. |
| [Finding](#finding) | [C1825](../../claims/Yin_C_A1825_v1.md#decision-reviewed-free-weights) | Two levels with finite lamp support and a separate free letter, including injectivity. |
| [Finding](#finding) | [C1216](../../claims/Yin_C_A1216_v1.md#decision-reviewed-lamp-thresholds) | Haar logarithm in \(L^2\), variance and comparison with fixed coordinates. |
| [Finding](#finding) | [C1030](../../claims/Yin_C_A1030_v1.md#decision-reviewed-fixed-enlargement) | Metabelian presentation, independent shifts, embedding and torsion-freeness. |
