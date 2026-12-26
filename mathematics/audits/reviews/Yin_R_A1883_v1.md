---
author: Yin
---

# Independent review of the one-sided matrix size bound for tensor intersections

## Finding

At 2026-12-26T06:35 UTC I reviewed the full statement and argument of [C1918 v1](../../claims/Yin_C_A1918_v1.md#decision-initial) dated 2026-12-26T06:29 UTC for Yin.
I worked in a separate agent context and took no part in developing the proof.
I formed my findings from the fixed mathematics, the relevant Task contract and the cited parts of C541 before consulting its selected decision and review.
I received no development discussion, author defenses or prior verdict on C1918.

**The argument proves the stated uniform bound and its consequences.**
It allows an arbitrary second factor and a positive diagonal in the row comparison.
The proof gives no bound independent of \(d\) and leaves the deletion problem in [A0003](../../tasks/Yin_T_A0003_v3.md#contract) open.

### Rank loss and integration

Write \(E=P\wedge Q\).
The right support of \((P-P')E\) is \(E-(E\wedge\ker(P-P'))\), and its left support lies under the range projection of \(P-P'\).
The two supports have equal trace, and \(E\wedge\ker(P-P')\le P'\wedge Q\).
Interchanging \(P,P'\) gives the absolute error estimate.
Normal trace-preserving inclusions preserve the spectral projections defining the meet, and tensoring with the identity preserves rank because each extra trace is a state.
The same \(P_i'\) works throughout row \(i\), with at most \(\eta/4\) lost at each of the two entries being compared.

Push the measures of the summands forward by the scalar projection matrices representing \(P_i'\), retaining the size label.
Their masses sum to one.
For each fixed size the sum of complements \(A_j(x)\) in (2) is positive with spectrum in \([0,2]\), and its kernel is exactly the intersection of the ranges.
For example, the polynomials \((1-t/2)^a\) decrease there to the indicator of zero as the positive integer \(a\) tends to infinity.
For each power, expansion and the product trace give the fiber integration identity with continuous scalar traces in \(x\).
The factor \(1/s\) converts the summed trace on \(ks\) coordinates into the trace summed on \(k\) coordinates with normalized trace on \(M_s\).
Normality and dominated convergence with bound \(k\) give the measurable limit and the claimed integral even for nonseparable \(N_j\).

### Uniformity of the polynomial tests

For fixed \(s,l\), the polynomial matrix is affine in \((ks)^2\) commuting complex variables with coefficients in \(N_j\).
It has size \(ks\) and needs positivity only on the projection locus.
There the summed rank is \(ks-sb_j(x)\).
The substitution \(r=s(k-lh)\), \(\epsilon=sh\) in C541 allows \(r=0\) at \(l=m\) and gives both inclusions with precisely one level of slack.
The degree is uniform in \(j\), so for each pair \(s,l\) all the spaces lie in one polynomial space, and the maximum of these finitely many ambient dimensions gives \(D\).

I checked the uniformity argument in C541.
In the scalar ultraproduct a polynomial vanishing on the small-rank sequences must vanish on the small-rank sets at almost all indices for the ultrafilter, by choosing a violating point otherwise.
Thus the limiting exceptional point lies in the closure, and the dense evaluations on its chosen component give an invertible output evaluation matrix.
The terminating local filtration makes each monomial multiplication triangular on the retained rows, with diagonal equal to the monomial evaluated at that point.
Only finitely many scalar identities and the nonzero determinant need to lift together.
In C541's notation the evaluation matrix factors the lifted map through the diagonal of the small-rank evaluations, giving the upper bound \(a_{n+l}r\).
In the triangular system, successively projecting kernel columns onto their first blocks bounds the nullity by the sum of the diagonal nullities and gives the lower rank bound \(a_n\operatorname{rk} A_i(z_i)\).
Polynomial growth supplies (5), including the immediate case \(r=0\).
This argument requires no uniform operator norm or fixed coefficient algebra.
The [selected C541 decision](../../claims/Yin_C_A0541_v1.md#decision-reviewed-central-descent) adopts [R484](Yin_R_A0484_v1.md#finding), whose independent coverage includes these steps and their algebraic inputs.
I reused its source checks at that scope.
The free comparison concerns the zero diagonal in C541 (6), and no free meet formula enters the tensor proof.

### Quantization and counting

For \(q=\lfloor b_j(x)/h\rfloor\) every level through \(q\) passes and none above \(q+1\) can pass.
The count is at most \(m\), including at \(b_j(x)=k\).
The error is at most \(h\) also at zero and at grid points, so the integrated gap exceeds \(\eta/4\) for the stated strict choice of \(h\).

At each subset size the dimension vector has at most \((D+1)^{dm}\) colors.
In the infinite induction the first element of any retained subset determines its color because the other members lie in its thinned tail.
Consistent restrictions of arbitrarily long bad colorings would contradict that induction on an infinite set.
Successive finite thinnings preserve homogeneity at all earlier sizes, with the necessary starting lengths chosen backwards from \(L\).
For attribution I verified the statements of F. P. Ramsey, [On a Problem of Formal Logic](https://doi.org/10.1112/plms/s2-30.1.264), Section I, [Theorem A, p. 264](../../literature/pdf/Ram30--umd.pdf#page=1) and [Theorem B, p. 267](../../literature/pdf/Ram30--umd.pdf#page=4).
The latter applies at each size \(1\le r\le D+1<L\) with the corresponding finite color count and desired homogeneous size at least \(L\).
The local argument proves the needed assertions independently of the source proof.

The homogeneous dimensions from sizes \(0\) through \(D+1\) are nondecreasing integers in \([0,D]\).
At a repeated value, adjoining any outside index preserves the actual span by inclusion and equality of dimensions.
For \(r=0\) all the spaces are zero.
Otherwise, if evaluation annihilates \(r\) spaces it annihilates them all.
At each level failed by \(i\), at most \(D\) indices can therefore pass, while at a level passed by \(i\) every difference is nonpositive.
Summing and then integrating against the single law \(\mu_i\) gives \((L-1)\eta/4<kD\), impossible for \(L>\max\{D+1,1+4kD/\eta\}\).

On a discarded central part of trace \(u\) the rank cost is at most \(ku\), and adjoining scalars on that part keeps the approximating algebra unital since \(d\ge1\).
Transposing the array and flipping the tensor factors gives the column assertion.
With zero diagonal, every finite principal subarray on indices approximable on a specified side inherits the corresponding gap.
Hence the same finite bound applies to the cardinality of each such index set at fixed \(d\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1918 v1 input](../../claims/Yin_C_A1918_v1.md#decision-initial) | Fixed mathematical inputs dated 2026-12-26T06:29 UTC. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1918_v1.md#statement) | All hypotheses, uniform bound, central summands, column comparison and infinite arrays. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1918_v1.md#argument) | Whole proof, including summed ranks, fiber traces, uniform degrees, finite colorings and integration. |
| [Finding](#finding) | [C541 v1 decision](../../claims/Yin_C_A0541_v1.md#decision-reviewed-central-descent) | Selected uniform separation input and scope of the free comparison. |
| [Finding](#finding) | [C541 separation](../../claims/Yin_C_A0541_v1.md#uniform-separation-of-two-ranks-by-equations) | Uniformity in the tracial algebra and coefficients, including the zero rank threshold. |
| [Finding](#finding) | [C541 free test](../../claims/Yin_C_A0541_v1.md#a-finite-dimensional-test-for-free-intersections) | Free marginals and the zero diagonal in (6) for comparison only. |
| [Finding](#finding) | [C541 comparison](../../claims/Yin_C_A0541_v1.md#scope-of-the-comparison) | Distinction between free sites and commuting sites. |
| [Finding](#finding) | [R484 v1](Yin_R_A0484_v1.md#finding) | Independent coverage of separation, its source inputs and the free test in C541 v1. |
| [Finding](#finding) | [Ramsey, Theorem A](../../literature/pdf/Ram30--umd.pdf#page=1) | Infinite homogeneous sets for the induction on the natural numbers, attribution only. |
| [Finding](#finding) | [Ramsey, Theorem B](../../literature/pdf/Ram30--umd.pdf#page=4) | Arbitrary finite color counts and prescribed finite subset sizes, attribution only. |
| [Finding](#finding) | [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract) | Scope comparison with the full deletion question only. |
