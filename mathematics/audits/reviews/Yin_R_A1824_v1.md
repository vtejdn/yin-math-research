---
author: Yin
---

# Independent review of the angular criterion for small singular values

## Finding

At 2026-12-25T04:37 UTC I found all three assertions of [C1861 v1](../../claims/Yin_C_A1861_v1.md#decision-initial) proved as stated.
I reviewed the initial submission in isolation as an agent outside proof development.
I read the statement and argument first, then checked the cited mathematics at the scopes below.
I received no proposer discussion, defense or earlier review of this submission.
This finding covers the whole claim and its interfaces, with no Task completion assessment.

### Both compressions and the finite test

In the generated subgroup the common power commutes with both generators \(a,y\).
Its infinite order suffices for the [cyclic shift argument](../../ledger/Yin_L_A0002_v1.md#cyclic-rational-functions), so the central cuts exhaust the identity even without ambient torsion-freeness.
In the second row \(|Ta|=a^*|T|a\) preserves the central restrictions in law.
The difference of the Gram operators of \(Dp,\gamma yp\) has norm at most \(Hh\) and equals \(2\alpha\beta(\operatorname{Re}Z-mp)\).
With \(W=e^{-i\theta/2}Z\), the second rotated compression is \(\alpha W+\beta W^*\), giving exactly the required divisor \(\lvert\alpha-\beta\rvert\).
The first row instead gives the shifted moment with divisor \(\lvert\beta\rvert\).
The two conjugate terms of the root projection double the error in \(\cos(\theta/2)(Z-cp)\), yielding (4).
I checked that
\[
 (X-1)(1+mX)+(m+q)(2-X)(X+1)=P(X)/(\alpha\beta).
\]
The exceptional value \(X=1\) requires \(z=-1\).

At zero error positivity gives necessity.
For the converse the root sums give \(u^*au=c\), hence \(\|Du\|^2=\gamma^2\) and \(u^*v\) real in both rows.
Thus \(u+v\) and \(u-v\) are orthogonal, and the prescribed signs exchange the vectors even if one of these sums vanishes or some weights are zero.
In the second row the resulting kernel vector for \(T\) is \(au\).

### Excluded angles and logarithms

For \(t_j\le0\), the lower bound in the corner from positivity, scaled by \(2\alpha|\beta|\), is \(|F(\lambda_j)|p\), against the upper bound \(Kh\) in (4) after scaling.
The coefficient of \(s^4\) is \(\alpha\beta(-q+1+q)\), so \(4\le n\le5\) and the maximum is positive.
For a root of modulus \(r\) at angular distance \(d\) the squared normalized distance is
\[
 \sin^2(d/2)+\left(\frac{1-r}{1+r}\right)^2\cos^2(d/2).
\]
This includes \(r=0\) and bounds the distance ratio below by \(d/\pi\).
At most five arcs of normalized length \((Kh/M)^{1/5}\) suffice when \(0<Kh<M\).
Their image under cubing accounts for all three branches together and costs at most a factor of three.
The trace bound is immediate for \(Kh\ge M\), and continuity from above gives zero kernel mass on the excluded set, including zero weights.

Under full exclusion, any strict violation of the central minimum bound admits a separating rational threshold in the joint spectral measure, contradicting the projection test.
The product bound therefore holds.
The linear factor mean in C1491 applies also to circle roots by the integrable logarithmic majorant there, and a zero root contributes zero.
Thus the central lower bound has integrable logarithm, while \(H\) bounds the singular values above.
The three inverse arcs give \(3(\log M-5\log2)-2\log M-\log K\) as the asserted lower bound.

### Sources

The cited root projections and scalar logarithmic integral supply the required inputs.
The signed estimate and the girth-eight markings agree with the comparisons in the submission.
Neither comparison supplies a hypothesis on the group here.
I found no missing source at the invoked scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1861_v1.md#statement) | Both rows, fixed-phase equivalence, excluded-set estimate and ordinary logarithm under full exclusion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1861_v1.md#argument) | Entire proof through the logarithmic lower bound, including threshold and endpoint arguments. |
| [Finding](#finding) | [C9 v5](../../claims/Yin_C_A0009_v5.md#decision-reviewed-central-three-translates) | Central Haar cuts and the three root projections under infinite order. |
| [Finding](#finding) | [C1491 v2](../../claims/Yin_C_A1491_v2.md#decision-reviewed-extreme-products) | Scalar linear factor mean and convergence at a circle root. |
| [Finding](#finding) | [C9 v9](../../claims/Yin_C_A0009_v9.md#decision-reviewed-one-fifth) | Comparison with approximate compression for the signed first row. |
| [Finding](#finding) | [C1773 v1](../../claims/Yin_C_A1773_v1.md#decision-reviewed-short-relations) | Identification of the two motivating girth-eight markings only. |
