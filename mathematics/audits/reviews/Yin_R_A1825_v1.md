---
author: Yin
---
# Coefficient regions and uniform logarithmic bounds for the two markings

## Finding

At 2026-12-25T04:41 UTC I independently checked the full statement and argument of [C1862 v1 through its initial decision](../../claims/Yin_C_A1862_v1.md#decision-initial).
I was an isolated reviewing agent outside proof development.
I read the fixed proposal and then the invoked mathematical inputs, without proposer discussions, defenses or prior findings on this submission.
The proof establishes both angular classifications and all the stated estimates, including the boundary cases.

### The signs of the weights

The strict triangle gives \(-1<m<1\) for either sign of \(\beta\).
At zero angle the weights are all positive if \(m>-1/2\).
For \(m\le-1/2\), the numerator divided by \(\alpha\beta\) at \(x\) is at most \((2-x)(q(x+1)-1)\).
This excludes strict positivity in the second marking and for negative \(\beta\) in the first, where multiplying the condition on \(m\) by \(2\alpha\beta<0\) reverses the inequality.

For positive \(\beta\) in the first marking, \(P(l)<0\) and \(l-1<0\), leaving precisely \(P(x)>0>P(v)\).
I checked \(P(2)=\gamma^2-D_0\) and the vertex \((\alpha+\beta)/(2\alpha)\).
For \(\beta\ge3\alpha\) the maximum on \([1,2]\) is \(P(2)\), and for \(\alpha<\beta<3\alpha\) it is \(\gamma^2-(\beta-\alpha)(3\beta+5\alpha)/4\).
For \(0<\beta\le\alpha\), \(P(1)>0\).
In the positive-maximum cases with \(P(2)\le0\), the two roots satisfy \(w>-1\) and \(1<u\le2\).
Since \(v(x)\) decreases strictly and \(v(x)<u\), an admissible \(x\) exists precisely if \(v(u)<w\), even for \(u=2\).
Indeed \(x\) must lie below \(u\), and when the strict inequality holds it can be taken arbitrarily close to \(u\) from below.
The other root \(l(u)\) is below \(w\), so the sign in this test is that of
\[
 (w-l(u))(w-v(u))=(w+u)^2-wu-3
 =(\gamma^2+\alpha\beta-\alpha^2)/\alpha^2.
\]
This confirms the remaining cutoff, the inclusion of equality in the excluded region and the example \(16<75/4\).

### Spectral estimates

In the generated subgroup the common power is central in each marking and has Haar law by infinite order.
The [three root projections](../../claims/Yin_C_A0009_v5.md#three-root-projections-and-the-exact-allowed-half-circle) apply to \(a\) there.
I checked the [compression in C1861](../../claims/Yin_C_A1861_v1.md#approximate-scalar-compression), including the use of \(Ta\) in the second marking, which conjugates the singular projections and preserves every central cut.
In particular \(a^2=za^*\) gives the imaginary coefficient \(\alpha-\beta\), nonzero under the stated restriction.
On \(t_j\le0\) the compressed root projection is positive, so multiplying the error bound by \(2\alpha|\beta|\) forces \(|1+\lambda_j||P(X_j)|\le Kh\) wherever the small projection survives.
The exceptional central phase at \(\pi\) is null.

For \(0<\beta\le6\alpha\) in the first marking the nonpositive weight can be chosen at \(x\) or \(v\), where \(|1+\lambda_j|\ge1\).
The polynomial \(s^2P(s+s^{-1})\) has leading coefficient \(-\alpha^2\).
The [factor estimate](../../claims/Yin_C_A1861_v1.md#bounds-on-the-excluded-angles) therefore covers its sublevel set by four arcs of normalized length at most \((Kh/\alpha^2)^{1/4}\) each, with the trivial bound for large \(h\).
Cubing their union costs at most three, including both signs of angle.
The constant follows from \(KH/\alpha^2<6\cdot14^2<6^4\).
In the other first-marking ranges \(q(x+1)\le1/2\) gives \(|P(x)|\ge\alpha|\beta|(2-x)/2\).
Using \(|1+\lambda_0|\ge\sqrt3\), \(2-x\ge4\theta^2/(9\pi^2)\) and \(K/(\alpha|\beta|)\le12/r\) restricts the normalized angular length to at most \(9\sqrt{h/r}\).
In the second marking \(|P(x)|=\alpha|\beta|((2-x)+(-1-2m))\) and \(K/(\alpha|\beta|)\le12/d\) give the bound \(6\sqrt{h/d}\).
The constant term \(-1-2m\) forces every singular projection below the claimed gap to vanish, giving the operator inequality by faithfulness, with zero gap at equality.

The power relations preclude coincident labels, so the signed relative unitary has Haar law by torsion-freeness.
Comparing the two compressed Gram operators costs at most \(Hh\), since the maps differ by at most \(h\) and their norms sum to at most \(H\).
Here \(AB>H^2/12\) and \(r^2-A^2-B^2\le-AB\), proving (5).
For either comparison in (6) and (7), a nonzero vector in the small subspace killed by the lower spectral projection would violate the norm or quadratic form bound on its strict complement.
Thus polar decomposition gives the trace inequality without assuming commutation.
The chord bound gives mass at most \((h+r)/(2\sqrt{AB})\), and the cosine density on \([-1/2,0]\) contributes at most \(12h/(\pi\sqrt3 H)\) beyond \(1/3\).
For \(h>H/12\) the right side of (7) exceeds one.
For \(0\le h\le r\), applying two copies of \(9\sqrt{h/r}\) and one of (6) yields \(\mu(h)^3\le324h/H\le343h/H\).
For \(r<h\le H\), (6) alone suffices.

Both power estimates imply zero kernel by normality and faithfulness.
Since \(\|T\|\le H\), integration of the nonnegative logarithmic loss is valid even before finiteness is known.
The first capped integral is at most \(4(1+\log72)<22\).
In the second, the three intervals give at most \(2(1+\log6)\), \(\log(r/d)/3+8r/H\) and \(1+\log4\), respectively.
The constant sum is below \(11\) since \(r/H\le1/3\), and integrality ensures \(d\ge1\).

### Sources and limits

The cited project arguments supply the required root, polynomial and Haar comparisons at the indicated scopes.
I found no missing substantive source input or attribution.
This finding covers the angular test and its consequences for the regular representation, without asserting a kernel on the remaining angles or completion of either broader research task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1862_v1.md#statement) | Both coefficient classifications, all spectral and logarithmic bounds, injectivity and integral specialization. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1862_v1.md#argument) | Whole argument including strict signs, endpoint cases, trace comparisons, coefficient uniformity and integration. |
| [Finding](#finding) | [C1861 v1](../../claims/Yin_C_A1861_v1.md#decision-reviewed-angular-criterion) | Angular weights, central cuts, compression errors, projection test and polynomial sublevel estimate in the two markings. |
| [Finding](#finding) | [C9 v2](../../claims/Yin_C_A0009_v2.md#decision-reviewed-cyclic-inertia) | Regular Haar law, cosine distribution and polar decomposition for the one-sided trace comparisons. |
