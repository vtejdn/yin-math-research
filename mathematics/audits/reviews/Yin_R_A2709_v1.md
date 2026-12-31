---
author: Yin
---

# Review of differentiation in measure for the continuous part of a polynomial kernel

## Finding

At 2026-12-31T10:25 UTC an isolated agent for Yin independently checked the entire [statement](../../claims/Yin_C_A2724_v1.md#statement) and [argument](../../claims/Yin_C_A2724_v1.md#argument) of C2724 v1.
The reviewer did not participate in developing the proof and received the fixed mathematics and the interfaces below without earlier assessments, development discussion or author responses.
The argument establishes the stated conclusions, including at a jump of the actual kernel dimension.

### Operations and derivatives

The finite trace hypothesis applies to each fixed ambient matrix algebra after multiplying its normalized trace by its size.
Rectangular products and adjoints can therefore be taken in compatible corners of the complete Hausdorff topological star-algebra in [FK86, §§1.2 and 1.4–1.5](../literature/FK86/Yin_U001.md#measure-topology-interface).
In particular the products in (3) and (4) are closed affiliated operations, so distributivity and associativity apply even when the inverses are unbounded.
The inverse in (4) exists because \(B^*B\) is injective on its support and the added projection is the identity on the kernel.
[C938](../../claims/Yin_C_A0938_v1.md#exceptional-points-continuity-and-necessity) requires convergence among units only.
Near the identity the inverse is bounded by two on the image of the cut where the deviation has norm at most \(1/2\), with no loss of trace in taking that image.
This controls the inverse in measure without any uniform operator norm bound.

The equal-trace argument in [C2722](../../claims/Yin_C_A2722_v1.md#continuity) applies to \(B\) and \(B^*\) separately by norm continuity and constant rank.
It gives continuity of both supports in trace Hilbert norm and hence in measure.
In (3) the two terms reduce in order to \(-P_X+P_YP_X\) and \(P_Y-P_YP_X\).
The same calculation for \(B^*\) supplies the difference needed in (4), with a minus sign on \(Q_Y-Q_X\) inside the parentheses.
Expanding the product differences for the relative inverse and its adjoint now leaves a vanishing polynomial factor in each term.

Directional quotients along either real axis give continuous first partials in the stated list of operators and polynomial data.
The product rule follows from joint continuity with the factors kept in order.
For an iterated partial of an exact difference at zero, at least one differentiation hits the vanishing factor in every surviving term.
Consequently only smaller orders on the list enter, and the Leibniz multiplicities are independent of the order of the partials.
This also identifies the coefficients obtained by multiplication of the finite expansions.

For \(d=0\) the needed uniformity follows from continuity on a compact enlargement of the set of centers.
For \(d\ge1\) a remainder of order \(d-1\) divided by \(|b|^{d-1}\) tends to zero in measure, leaving the vanishing factor divided by \(|b|\).
Along a subsequence with convergent centers and unit directions this last quotient converges in norm, and the remaining factors converge in measure.
Terms of degree greater than \(d\) retain a positive power of \(|b|\) after division.
Every sequence violating uniformity would have such a subsequence, so the estimate is uniform for each fixed order and compact set.
Multiplication of these expansions covers the polynomial expressions for all partials without integration or an infinite series.

### Passage to the closed span

[C2722 (1)](../../claims/Yin_C_A2722_v1.md#a-projection-on-the-whole-plane) gives nested projections and \(n(\nu-e_n)\le h(k-\nu)\) since the deficits decrease.
For \(m\ge n\) the starting rank is exactly \(e_m-e_n\).
Each difference quotient at most doubles the bound.
The [spectral cut in C973](../../claims/Yin_C_A0973_v1.md#the-rank-closure-as-a-borel-set) loses at most the complementary trace of the cut on the difference, so the same bound passes to the derivative.
It also passes from each Cauchy tail to its measure limit.
The resulting uniform rank limits are continuous in measure, with zeroth limit \(P^\circ\) by nesting.

Arbitrary scalar factors preserve the upper rank bounds.
The error in the normalized quotient is therefore bounded in rank by the sum in the argument, counting the shifted value and every Taylor term separately.
One can first choose \(n\) independently of both center and increment, then shrink the increment.
Taking \(d=1\) along the two signed axes identifies all successive derivatives, including mixed orders, and gives (2).
The case \(h=0\) already has zero deficit at \(n=1\).
As a check on possible unboundedness, take \(L(z)=(t,-z)\) over \(L^\infty(0,1)\) with Lebesgue trace and coordinate \(t\).
The kernel has constant dimension one and is spanned fiberwise by \((z,t)^{\mathsf T}\), so the real derivative of the upper right projection entry at zero is \(1/t\).

### Coefficients and sources

The finite relative inverses can indeed be written using only scalar regular operations without rank tests.
To check this, start with \(P=XT=0\) for \(T=0\) and process the coordinate columns \(e\) successively.
For \(u=e-TXe\) and \(v=Xu=(I-P)Xe\), add \(u(v^*v)^\dagger v^*\) to \(T\).
This adds the orthogonal range projection of \(v\) to \(P=XT\), including zero for a zero residual.
At the end \(P=P_X\), and the same projection calculation for \(X^*\) gives \(Q_X\).
Then \(Q_XTP_X=X^\dagger\) by its action between the supports.
This verifies the operation used for the finite coefficient system and the evaluation matrices.
At an integer center real-axis differentiation preserves rational coefficients, while the other partials require at most adjoining \(i\), also under adjoint.
Entrywise rank bounds follow by compression.
Under integer ranks the [integer deficit argument](../../claims/Yin_C_A2722_v1.md#two-finite-families-of-columns) makes \(kh+1\) sufficient simultaneously at every center.

The cited source interface covers the measure topology used here.
I relied on its recorded acceptance at printed pages 271–272 without re-auditing the original foundations.
The [Laurent assertion of C143](../../claims/Yin_C_A0143_v1.md#statement) serves only as a comparison.
I found no missing source input in the inspected argument.
This finding covers the cited interfaces at their indicated uses and makes no decision on the larger Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2724_v1.md#statement) | All orders, centers, compact uniformity, rank bounds and coefficient assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2724_v1.md#argument) | Whole proof, including the closed operations, finite expansions, rank limits and regular expressions. |
| [Finding](#finding) | [Projection data](../../claims/Yin_C_A2722_v1.md#a-projection-on-the-whole-plane) | Constant evaluation ranks, nesting, trace and summed deficit. |
| [Finding](#finding) | [Evaluation](../../claims/Yin_C_A2722_v1.md#evaluating-solutions-of-a-fixed-length) | Evaluation kernel and length estimates used for the projections. |
| [Finding](#finding) | [Continuity](../../claims/Yin_C_A2722_v1.md#continuity) | Fixed-rank projection estimate on both sides. |
| [Finding](#finding) | [Integral specialization](../../claims/Yin_C_A2722_v1.md#two-finite-families-of-columns) | Integer stabilization and the first coefficient system. |
| [Finding](#finding) | [Inversion](../../claims/Yin_C_A0938_v1.md#exceptional-points-continuity-and-necessity) | Measure continuity among units in finite trace. |
| [Finding](#finding) | [Rank sublevels](../../claims/Yin_C_A0973_v1.md#the-rank-closure-as-a-borel-set) | Lower semicontinuity under measure convergence. |
| [Finding](#finding) | [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) | Accepted finite trace topology, closed operations and completeness. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_A0143_v1.md#statement) | Scope of Laurent asymptotics only. |
