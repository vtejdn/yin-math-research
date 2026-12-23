---
author: Yin
---
# Random past distances and logarithmic loss after thinning

## Finding

At 2026-12-23T13:33 UTC I independently checked the full statement and argument of [C1414 v1 through its initial decision](../../claims/Yin_C_A1414_v1.md#decision-initial) dated 2026-12-23T13:30 UTC.
I was a separate agent outside proof development.
I read the fixed submission first and then the invoked mathematics of C1397 and C1398 and the relevant question statements.
I received no proposer discussion, defense or earlier review of this submission.

**Verdict.** The proof establishes (1)–(3) and both sets of torsion-free tests as stated.
The tests leave the finiteness hypotheses open.

### From finite minima to the random past

Right translation exchanges the two expected sums over root types for each transport by sending the second site to its root and summing over inverse displacements.
For the squared moduli of entries this gives traciality by polarization.
The root vector functionals are normal, and translation and countability extend vanishing on all root columns to vanishing almost surely on every column.
The trace is therefore faithful, and polar decomposition gives the stated dimension comparison also in the random corners.

For a finite past, the Schur complement at the added site is the constrained minimum, including the empty past.
Writing \(\rho=\|1-C/D\|<1\), the difference of the two compressions of \(1-C/D\) after padding has trace norm at most \(4\rho\).
Telescoping gives the bound \(4k\rho^k\) for the trace difference at length \(k\).
This controls the series after grouping by length, without requiring absolute summability over all individual walks.
By finite propagation the sum at each fixed length stabilizes on exhausting the past.
The trace difference counts each walk with its given start once if it visits the new site.
Its largest site is unique even for repeated visits, so transport at each fixed length gives the compressed power trace in (4).

Finite test vectors give the decreasing limit of the regularized minima, and the logarithms on both sides are bounded above by \(\log 2\) for \(0<\varepsilon\le1\).
Thus monotone convergence includes zero distances and infinite loss.
A retained vector with zero compressed energy lies in \(\ker X\), so the compression is injective on its domain.
Initial segments retain every predecessor, giving the indicator formula for \(L(q)\).
Nonnegative integration gives the weighted identity, and \(q^\beta L(q)\le W_\beta\) for \(0<q\le1\) by monotonicity.
The empty corner at \(q=1\) contributes zero.

### Bernoulli compression and the powers of the tail

For \(Y\) of finite propagation, each root diagonal entry of \((YHY)^k\) depends on finitely many switches.
Transport to the switched coordinate gives the ordinary trace of the finite-support difference of powers.
Cyclicity with the rank-one insertion bounds the resulting derivative after summing over root types by \(k a_Y\), justifying termwise differentiation of the exponential in (6).
In the differentiated scalar exponential the two spectral integrals at parameters \(t,1-t\) have product at most \(\|u_x\|^2g_x(z)\) by Hölder.
Thus \(0\le-g_x'(z)\le\theta a_Yg_x(z)\).
Integration bounds the switch average below by \(g_x(0)(1-e^{-\theta a_Y})/(\theta a_Y)\), also valid for a zero column.
Restoring the Bernoulli value can only decrease \(g_x(0)\), giving the sign and factor in (7).

The continuous ramps include any atom at \(b\).
Uniform polynomial approximation followed by strong convergence preserves the bounded products and exponentials for each realization.
The common uniform labels allow bounded convergence in both probability and \(q\) after integration of (7).
Subtracting \(n-a\) removes the complementary identity term.
The interval inequality for the remaining decreasing function gives \(f(q)\le a(1+\lambda q/m)^{-m}\) for each positive integer \(m\), hence (5).

The intersection with \(P\) loses at most \(nq\) in trace.
In the reverse estimate the low space at \(bq/4\) maps under \(E\) with squared lower bound \(1-q/4\), so its image is closed and has the same dimension.
The form bound on the image is \(q/(4-q)\le q/3\).
Intersection with the strict high space justifies both dimension comparisons at closed thresholds.
The image is zero for \(a=0\), and otherwise (5) at \(1/a\) yields the stated positive exponent constant.

Integration up to \(q=a/n\) gives \(a^{1+\beta}/(n^\beta(1+\beta))\) for the lower bound.
The upper bound uses the mean shift \(\log 4+1/\beta\) and the substitution \(q=at\), with zero contribution at \(a=0\).
The resulting exponential integral converges for every \(\beta>0\).
For instance, the decreasing function \((1+s)^{-1}\) separates the two integrability conditions at the level of this comparison alone, without any claim of realization by a group-ring matrix.

### Torsion-free tests and sources

For \(K=\max(1,\|T\|_1)\), the exact relation is \(W_0=2n\log K-2\mathcal P(T)\).
Right cosets preserve the spectral measure on passing to the countable support subgroup.
C1397 part 1 at \(k=1\) supplies the individual reduction, and part 3 supplies the uniform one on \(U\) without presupposing integrality of ranks.

For \(t\ge0\), injectivity gives \(b_T(e^{-t})=a(2t+2\log K)\).
Monotonicity bounds \(s a(s)^{1+\beta}\) by the power integral in (3).
The moment integral converges at infinity for the indicated strict choice of \(p\), and bounded mass handles the origin.
If \(L(q)\le M\) uniformly on a size and coefficient range, then \(a(s)/n\le q+M/(ns)\).
For any fixed \(q<\alpha<1\), taking \(s>M/(\alpha-q)\) and \(u=e^{-s/2}\) gives the common threshold of C1398 condition 3.
Both applications permit the same identity-augmentation integral Gram tests.

The two cited proved decisions cover the required interfaces.
I found no missing substantive source input in the local argument.
I treated elementary matrix identities, spectral calculus and integration as background and did not re-audit the earlier claims' full dependency chains or assess priority.
This finding covers C1414 alone and supplies no Task completion review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1414_v1.md#statement) | Invariant random orders, independent thinning, extended losses, tail bounds and the two levels of torsion-free tests. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1414_v1.md#argument) | Whole proof including (4)–(7), limiting steps, trace normalization, endpoints and both applications. |
| [Finding](#finding) | [C1397](../../claims/Yin_C_A1397_v1.md#decision-reviewed-injective-reduction) | Parts 1 and 3 at trivial torsion for individual and universal-group uniform determinant testing. |
| [Finding](#finding) | [C1398](../../claims/Yin_C_A1398_v1.md#decision-reviewed-quantile) | Moment (2), condition 3 and their integrality consequences for identity-augmentation Gram matrices. |
