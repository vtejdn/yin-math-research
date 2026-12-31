---
author: Yin
---

# Continuous polynomial kernel projections and the integral estimate at a rank drop

## Finding

At 2026-12-31T10:12 UTC a separate agent for Yin independently checked the entire statement and argument of [C2722 v1](../../claims/Yin_C_A2722_v1.md#statement).
The reviewer had no role in developing the proof and received the fixed mathematics and the specified passages of C136, C1666 and C1093 without development discussions, defenses or prior verdicts.
The proof establishes both assertions, including the common choice of projection for all approach directions in (2).
The degree bound \(h\) is a nonnegative integer as in the count of \(n+h\) coefficients.

The polynomial maps the input corner into the output corner of trace \(l\), so the countability argument of C1666 applies with the summed trace.
In that argument the initial cut at the center gives an invertible positive compression.
Each removal of a lost range of trace \(d'\) at a point at distance \(r'\) from the center increases the half trace logarithm there by \(d'\log(L/r')\) for disk radius \(L\).
Indeed the absolute value of the multiplier at the center is \(e^H\) with \(H\) equal to \(\log(L/r')\) times the lost projection, and differentiating \(\mathrm t\log(e^{tH}Ae^{tH})\) for invertible \(A>0\) gives \(2\mathrm t(H)\) by cyclicity.
Thus the submean bound controls each finite collection of losses uniformly, giving countability by taking positive margins and cuts approaching the supremum.
Rank zero needs no cuts.
On the circle the bounded resolvent approximants to the kernel converge monotonically, so the trace integrates to the minimum nullity \(\nu\) even without a spectral gap.

Inside \(\operatorname{ran}F_n\) for \(n>1\), division by the central factor identifies the kernel of evaluation with the image of \(\operatorname{ran}F_{n-1}\) under multiplication by that factor.
The coefficient map has a scalar left inverse, so the image has trace \(d_{n-1}\).
At \(n=1\) the restricted kernel is zero.
On the full coefficient space \(B_n(z)\) also kills \(I-F_n\), leaving rank \(e_n\) at every point.
Padding by zero nests the ranges.
For the interval estimate, compressing the product range projection to the \(n+h\) output heights dominates the finite image projection even though the compression need not be a projection.
Each diagonal block integrates the fiber range projection and has trace \(k-\nu\).
Hence \(nk-d_n\le(n+h)(k-\nu)\), bounding the partial sums of the nonnegative deficits and giving trace \(\nu\) for the closed union.

For either rectangular matrix \(A=B_n(z_0)\) or \(Y\), write \(A=|A^*|U\) in polar form.
The lift \(U^*f_s(|A^*|)\), with \(f_s(t)=1/t\) for \(t>s\) and zero otherwise, has norm at most \(1/s\) and lifts the entire upper spectral projection.
For \(B_n\), the omitted part of its range support has trace \(b_{B_n(z_0)}(s)\), tending to zero.
The orthogonal right supports split the squared trace norm additively, and equal traces give the factor two in the projection difference.
This proves continuity for each finite length.
The squared error \(\nu-e_n\) is independent of \(z\), so the limit is continuous by uniform convergence.
Faithfulness gives equality at minimum nullity, hence agreement almost everywhere on the circle and uniqueness by density.

For integral coefficients the integer deficits force stabilization by \(a=kh+1\).
The finite systems for \(D\) use the bounded rows of \(I-X^\dagger X\) and their adjoints.
C1093 gives integer nullities for these systems, so the same argument with \(k\) inputs and degree at most \(a-1\) works by \(b=k(a-1)+1\).
Since \(D(\bar z)=B(z)^*\) has constant rank, the second family spans after closure exactly the orthogonal complement of the selected range, including at a jump of the original kernel.
This also covers constant or zero data and either extreme of the minimum nullity.

At real integer \(w\) the two blocks give dense range for \(Y\), so the omitted trace for its lift is precisely \(b_Y(\delta)\).
The integral graph construction of C1093 keeps the output rows unscaled.
For inputs on the spectral interval \([0,\delta]\) its solution projection gains exactly the dimension of the auxiliary kernel, the same term subtracted at zero.
The system matrix has norm at most \(\delta\) on this projection, giving \(b_Y(\delta)\le b_T(\delta)\) with one matrix for every cutoff.
The two block products in C2722 have the stated signs and use \(|\bar z-w|=|z-w|\).
The row contractions and the scalar difference of powers give the displayed constant before applying the common lift.
The spectral subspace strictly above the bound meets \(\operatorname{ran}E_\delta\) trivially, giving the claimed trace bound without commutation.
The two fixed system lengths, finite inverse expressions and finitely many signed coefficient patterns give effective bounds independently of the group, with either sign of \(w\) allowed.
Identifying formal letters under evaluation can only decrease the absolute coefficient bound.

The cited local passages cover the substantive inputs used here.
This review checks their stated uses and the corresponding reasoning, without a separate audit of external sources, unrelated parts of the supporting claims or any Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2722 v1 statement](../../claims/Yin_C_A2722_v1.md#statement) | All hypotheses and conclusions, including every complex parameter, the integral test and uniformity. |
| [Finding](#finding) | [C2722 v1 argument](../../claims/Yin_C_A2722_v1.md#argument) | Entire proof of the projection, (1), (2) and the spectral consequence. |
| [Finding](#finding) | [C136 v1 interval estimate](../../claims/Yin_C_A0136_v1.md#interval-overlap-and-the-trace-estimate) | Finite height trace compression and deficit bound as adapted to a central variable. |
| [Finding](#finding) | [C1666 v1 statement](../../claims/Yin_C_A1666_v1.md#statement) | Countable exceptional set for a norm entire family with finite output trace. |
| [Finding](#finding) | [C1666 v1 argument](../../claims/Yin_C_A1666_v1.md#argument) | Finite corner submean estimate, removal of losses and countability. |
| [Finding](#finding) | [C1093 v1 integral realization](../../claims/Yin_C_A1093_v1.md#from-a-regular-expression-to-an-integral-matrix) | Nullity difference and punctured spectrum inequality in (1) for any group. |
| [Finding](#finding) | [C1093 v1 graph proof](../../claims/Yin_C_A1093_v1.md#preserving-the-positive-spectrum-through-a-system) | Relative inverses, auxiliary kernels, cutoff comparison and uniform word construction. |
