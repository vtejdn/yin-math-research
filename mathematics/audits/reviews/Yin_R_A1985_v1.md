---
author: Yin
---

# Growth of shifted products on the regular and rank closures

## Finding

At 2026-12-27T04:22 UTC I independently reviewed the full statement and argument of [C2018 v1](../../claims/Yin_C_A2018_v1.md#decision-initial) for Yin.
I was a separate agent outside proof development.
I formed my findings from the fixed mathematics, the relevant Task contracts and the direct mathematical inputs before checking the selected decisions and review coverage of those inputs.
I received no proof discussion, defense or earlier verdict on C2018.
The argument establishes (1)–(3), the approximation and both equivalences within the stated domains.

### Interval kernels and bounded multipliers

On the right module over the base, compression of a global projection to one layer has trace equal to its global trace by right translation of the trace vector.
For a width \(d\) matrix the interval kernel lies in the global kernel and the closure of the interval image lies in the global closed image.
The two ambient windows have \(m\) and \(m+2s\) layers respectively, so their compression bounds give \(d_m\le m\dim\ker L\) and \(md-d_m\le(m+2s)\operatorname{rk}L\).
This verifies the extension of [C415 (12)](../../claims/Yin_C_A0415_v1.md#interval-equations) to both ends.
The kernel spaces for two consecutive windows intersect in the kernel for their common interval since all output equations are retained.
Right translation by \(v\) preserves the trace despite twisting the base action.
Thus the increments of \(d_m\) are nondecreasing and none can exceed \(d\), since that would eventually violate \(d_m\le md\).
Integrality on finite powers makes these increments integers by the finite site support of each interval matrix.
Their eventual constant is the limiting nullity per layer, and the converse follows by subgroup inclusion.

On affiliated columns \(w=A^*y\) means membership in the initial support of \(A\), and \(A^*(Aw-z)=0\) gives \(Aw=AA^\dagger z\).
This proves the graph rule also for nonunits.
For the full system the output dimension equals the nullity lost by imposing zero output, by taking the support of the output map restricted to the kernel projection.
It is positive for \(x\ne0\).
Applying (4) separately to the two systems makes this difference positive on some common finite interval.
A nonzero output column of its kernel projection then gives \(xz=w\ne0\) with both \(z,w\) bounded and supported on finitely many layers and sites.
Only bounded group-ring equations are reassembled.
The same graph argument for matrix outputs gives integral regular ranks in the integral case, hence distance one between distinct regular scalars and \(E_\Gamma=R_\Gamma\).

### The two growth estimates

After moving the shifts left, the rightmost \(T_1\) occurs at site \(-1\), and each successive factor uses a new site, with period \(h\) in the choice of weight.
Commutation between sites gives (5) without normality of the weights.
Each block contributes mean \(-\log a\) to the sum of the negative half logarithms.
The independent sum argument of [C2014](../../claims/Yin_C_A2014_v1.md#two-quantiles) applies also for infinite mean by bounding the lower limit by every finite truncation mean.
For \(0<\epsilon<a\) the trace of the exceptional projection below \((a-\epsilon)^n\) tends to zero.
Its mass on any fixed nonzero \(L^2\) vector tends to zero by normality and faithfulness.
The complementary projection therefore contributes at least \((a-\epsilon)^n\|x\|_2/2\) to the norm for large \(n\), giving \(\liminf_n r_n(x)\ge a\).
For \(a=0\) nonnegativity suffices.

The normalized square norm is \(\varphi_n(xx^*)\) for bounded \(x\).
On a fixed finite block the density stabilizes after tracing out the other sites and has full support by injectivity.
The height-zero coefficient of \(ww^*\) has trace \(\|w\|_2^2>0\) and finite site support.
Consequently the normalized norm for \(w\) is eventually a positive constant.
Right multiplication by \(z\) costs at most \(\|z\|\), and injectivity covers the finitely many earlier powers in (1).
For bounded \(x\) the upper bound follows from \(\|Y^n\|_2=b^n\).
For the reduced algebra, finite block slices preserve the limiting product state and converge pointwise in norm to the identity by contractivity and density.
They annihilate any positive element of state zero by faithfulness on the retained blocks.
Together with the faithful height-zero expectation this proves the positive finite limit even when the infinite product state has no prescribed normal extension.

### Attainment and approximation

A nonintegral rank on a finite power forces a proper nonzero regular support projection \(p\), since otherwise elimination over a division ring would give integral ranks.
With \(t=\tau p\) the largest trace in the partition from \(j\) independent copies is \(\max(t,1-t)^j\).
Thus cumulative cuts can approximate every trace of a fixed finite spectral partition.
The finite power has infinite nontrivial conjugacy classes, hence its group von Neumann algebra is a factor.
Matching each pair up to its smaller trace and completing on the complements gives one unitary \(U\) with \(\|UP_iU^*-F_i\|_2^2\le|\tau P_i-\tau F_i|\) for grouped parts \(P_i\) and spectral parts \(F_i\).
The gap adjustment and Cayley approximation preserve this approximation since the resolvents of selfadjoint inputs at \(i\) have norm at most one.
All denominators and numerators in (6) at the nonzero spectral parts are positive.
Continuity therefore applies after fixing the truncation, even for an infinite limiting logarithmic integral.
Jensen bounds (6) above and rounding down bounds it below by the truncated mean up to the mesh error.

Disjoint positive auxiliary sites keep all blocks independent while preserving their regular projections.
On each atom of the partition through \(nh\) sites the trace with \(|Y^n|^2\) is its probability times \(e^{-2S'_n}\), since each site contributes \(\tau(BP_i)\).
No commutation within a site is required.
Almost sure convergence gives a common starting index outside a set of trace less than \(\delta\).
For any subprojection of this good event, positivity of the trace functional gives (7).
Across successive approximations the meet loses at most the sum of the discarded traces by subadditivity for joins of complements.
Finite meets are kernels of sums of complements, and their rank distances to the decreasing limit are the trace differences.
This places the meet in \(E_\Delta\) and bounds its upper growth limit by every corresponding \(e^{-L'+\epsilon}\), including a limit of zero.
The identity handles the integral case.

Products of copies of \(p\) give strictly positive regular ranks tending to zero.
A finite residue monoid would be a finite subgroup, putting the differences of graph nullities on a fixed discrete grid.
Thus the infinite residue case applies on the countable base \(\Delta\).
The trivial group acts faithfully on \(\mathbb Z\), so C1982 (3) supplies exactly C1981 (1) for the stated free products, including different matrix sizes.
Taking \(k=1\) and the norm cutoff tending to infinity in C1981 (3) gives the required rank density.
For \(S=Z^*Z\), the function \(4S(1+S)^{-2}\) is a positive contraction fixing projections.
Product differences and the inverse difference formula give rank continuity at the desired projection.

### Task scope and sources

For infinite order \(g\) the circle law gives injectivity of \(1-g\) and second moment two.
Integrability at zero justifies the doubling and translation calculation giving mean logarithm zero.
Rescaling therefore gives \(b=\sqrt2\) and \(a=1\).
Every failure of [A0001](../../tasks/Yin_T_A0001_v1.md#contract) survives restriction to a finitely generated support subgroup and inclusion into the indicated torsion-free extensions.
When the initial group is trivial, \(\mathbb F_2=\mathbb Z*\mathbb Z\) still satisfies the free product hypothesis.
In the nonintegral case the attaining trace can exceed \(1/2\), which contradicts the strict inequality in (3).

In [C2014 (3)](../../claims/Yin_C_A2014_v1.md#radius-and-scope) the initial scalar must be nonzero and determines all coefficients.
The two coefficient bounds give reciprocal radius \(\limsup_n r_n(x)\).
The lower bounds for the limit inferior and the attaining actual limits therefore give both stated maxima, with \(b\) here the product of pivot \(L^2\) norms.
Under A0001 all the test groups are torsion-free with integral ranks, so the common radius bound \(1/b\) for each fixed input is finite by pivot injectivity.
For the converse use C1396 with \(k=1\) and its finite generation variant.
Its injective Gram matrix has divergent negative logarithm since the tail lower bound integrates to infinity.
On \(J\times J'\) the two inclusions preserve the rank failure and the singular law separately.
The pivot loss in summed trace is \(2k\log D-2\mathcal P(A)=+\infty\) for input size \(k\), giving \(a=0\).
The attaining projection now gives an entire solution.
This proves the restricted test and leaves both A0001 and the torsion-free determinant questions of [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) undecided.

The selected input scopes agree with [R357](Yin_R_A0357_v1.md#one-dimensional-edge), [R1981](Yin_R_A1981_v1.md#finding), [R1949](Yin_R_A1949_v1.md#finding), [R1948](Yin_R_A1948_v1.md#finding) and [R1351](Yin_R_A1351_v1.md#finding).
C1982 cites C1981 to identify the comparison condition and proves it directly, so there is no circular dependence.
The Task contracts specify the questions and trace conventions.
I found no missing substantive source for these applications and did not repeat reviews of the inputs' entire underlying chains.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2018 v1 statement](../../claims/Yin_C_A2018_v1.md#statement) | All growth assertions, the finite power criterion, attainment, bounded inverse approximation, radii and both strong Atiyah equivalences. |
| [Finding](#finding) | [C2018 v1 argument](../../claims/Yin_C_A2018_v1.md#argument) | Whole proof including (4)–(7), affiliated graphs, product state faithfulness, the noncommuting meets, comparison and both directions of the tests. |
| [Finding](#finding) | [C415 v1](../../claims/Yin_C_A0415_v1.md#decision-reviewed-one-dimensional-edge) | Interval compression method in (12), with the two boundary losses checked directly here. |
| [Finding](#finding) | [C2014 v1](../../claims/Yin_C_A2014_v1.md#decision-reviewed-repeated-blocks) | Nonnegative block sums including infinite mean, injective pivots, summed logarithmic loss, coefficient recurrence and radius on the wreath product. |
| [Finding](#finding) | [C1982 v1](../../claims/Yin_C_A1982_v1.md#decision-reviewed-permutation-comparison) | Strict comparison (3) for finite matrices on the restricted direct sum with trivial acting group. |
| [Finding](#finding) | [C1981 v1](../../claims/Yin_C_A1981_v1.md#decision-reviewed-norm-costs) | Infinite residue case of (3) under (1), giving rank density for the bounded inverse algebra on the base. |
| [Finding](#finding) | [C1396 v1](../../claims/Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Trivial finite subgroup and finite generation variant giving an injective integral matrix with divergent negative logarithm conditional on rank failure. |
