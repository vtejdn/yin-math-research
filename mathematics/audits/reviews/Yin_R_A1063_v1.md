---
author: Yin
---

# Independent review of the spectral resolution of weighted rank losses

## Finding

At 2026-12-21T15:27 UTC I found that the [argument of C1106 v1](../../claims/Yin_C_A1106_v1.md#argument) establishes the entire [statement](../../claims/Yin_C_A1106_v1.md#statement), including both applications.
I checked the working file with Git blob hash `9e90d59e5c5f2563773379dcab8f56ba8a105bf3`.
I worked for Yin in a separate agent context and took no part in developing or repairing the proof.
I received the fixed input, the scope, the human objective and the applicable rules without proposer dialogue or defenses.
I formed my initial findings from the mathematics and necessary inputs before consulting assessment outcomes or prior project reviews.
This finding gives no Task completion judgment.

### The extremizers and the two ultrapowers

Normalizing \(\sigma\) by \(r\) makes the inclusion trace preserving, so the expectation in [C839](../../claims/Yin_C_A0839_v1.md#gluing-the-tracial-data) gives \(T=rE\) after identification.
In particular \(T\) is bounded on trace \(L^2\), \(T(1)=r\) and \(\tau(X_a)=w\).
The kernel on \(P\) gives the stated meet expression for \(u\).
The join of the intersections lies under the intersection with the join, and the two-projection dimension formula bounds a nested change of the intersection trace by that of the variable projection.
Thus the [C417 argument](../../claims/Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) applies with the factor \(r\) in the continuity bound.
Summable losses control the tail joins, and a maximizing join of supremal trace contains every maximizer by faithfulness.
The dual construction gives the minimum.

At \(s<t\) the gain from the meet and join is at least \((t-s)\tau(p_s-p_s\wedge p_t)\), also for arbitrary choices of optimizers.
This forces nesting.
One-sided limits remain optimal by continuity, giving the largest on the right and the smallest on the left.
At \(0\) the smallest is zero and at \(r\) the largest is one.
The bounds on the difference quotients integrate to the trace of the positive part, including jumps of the spectral family.
Evaluation for \(t\ge r\) gives the mean, and subtraction at each maximizing cut gives (5).

For fixed \(t\) the feasible pair objective is \(t\tau(p)+\sigma(e)-w\).
After lifting projections twice, the two traces and the two vanishing norms are finitely many tests, so the successive index choices realize the second ultrapower's feasible trace pair exactly in the first.
The constant embedding gives the converse.
In particular the largest maximizing trace agrees, since a pair attaining the supremum must have an optimal \(p\).
Both embeddings preserve the meets by normality, so both images of the largest optimizer must equal the largest optimizer upstairs.
Expanding the resulting iterated squared distance gives twice the difference between the ultralimit of squared norms and the squared norm of the weak ultralimit.
Its vanishing gives norm convergence along the ultrafilter to a point of the original operator unit ball.
This proves invariance before the iteration is used.

### The uniform cut and logarithmic estimates

The increasing quantile has distribution \(\tau(p_t)\), and a cut at \(z(x)\) gives equality in the dual formula for \(l\) even if only part of an atom contributes to the integral.
The endpoints follow at \(0,r\).
In the ultrapower, continuity of \(l\) and continuous tests vanishing near zero would turn any sequence violating (6) into an upper bound \(l(\tau p)-\eta\) on the support trace.
That trace is \(u(p)\), contradicting the same dual bound there.
This argument needs no continuity of the support map in the quotient.

For \(p'=\operatorname{lp}((a^*)^{-1}p)\) one has \(\operatorname{lp}(a^*p')=p\).
Thus \(p'a\) has initial support \(p\), and \(P_a\Phi(p')P_a\) is a positive contraction of support trace \(u(p)\).
This verifies (7) and the hinge lower bound.
Integrating the scalar hinge gives half the square of \(r-x\), so the common mean cancels the affine terms in (8).

For \(P\ne0\) and invertible \(a\), the operator \(P\Phi(a^*a)P\) is bounded below by \(\|a^{-1}\|^{-2}P\).
The lower quadratic form bound on the cut in (6) gives trivial intersection with the strictly lower spectral space, including vectors at the threshold in the upper space.
In the layer integral for \(B\), the lower endpoint \(-D-C_\eta\) is below the spectrum and the discarded upper tail is nonnegative.
Integrating \(l(x_t)\) counts the length \(D+y(s)\) against \(z(s)\), giving (9) with precisely the error \(2\eta D\).
Cyclicity in the local power series gives the trace derivatives in (10).
The two off-diagonal terms from differentiating the range projection give the nonnegative second derivative bounded by \(2w\|Y\|^2\).
The polar unitary preserves the tracial \(L^2\) norm, and regularizing the square root justifies the estimate also at \(H=0\).
These computations check the extension of the [C1102 variations](../../claims/Yin_C_A1102_v1.md#varying-the-left-multiplier) to the present traces.

### Descent and recovery in the original coordinates

The compressed square of \(W_j\) is at least \(P_j/4\) on its corner.
The middle inverse in the range formula therefore has norm at most four, and multiplication by the displayed first-order approximation leaves an error \(O(s_j^2)\).
The off-diagonal terms paired with \(D_j\) give the factor \(-4\) in the difference of second moments.
The positive increments are summable, so boundedness below gives convergence.
The logarithmic expansion is uniform since \(s_jr\le1/2\), and summability of the squares gives all the bounded remainders in (11).
After dividing by \(S_n\), the fixed \(C_\eta w\) disappears and the norm error contributes at most \(2r\eta\) in the limit.
Letting \(\eta\) decrease gives \(m\le\|Z\|_2\sqrt m\), forcing equality of second moments by (8).
For \(P=0\) the iterates are constant and \(Z=0\).

The excess hinge traces vanish off \([0,r]\) and are uniformly Lipschitz, so a positive lower bound for their suprema along a subsequence would force a positive area in (8).
Uniform convergence follows.
Piecewise linear interpolation preserves convexity and the affine parts have equal trace, giving both infima and convergence for every continuous test.
The criterion at \(w\) follows since \(b(w)=0\) forces \(Z\ge w\) with mean \(w\), and \(\tau((X_n-w)^2)=m_n-w^2\).

The path \(e^{-tH_a}\) has the same Gram operator at \(t=1\) as \((a^*)^{-1}\).
The tangent inequality thus has sign \(-\tau(pH_a)\le D_p(a)\).
The inverse adjoint changes by left multiplication by \(e^{-Y_j}\), and the quadratic remainder in (10) is uniform because \(\tau(p)\le1\).
Combining (7) with the mean estimate bounds \(\tau((1-p_t)L_n)\) below by \(w-u(p_t)-O(1/S_n)\) uniformly in \(t\).
Equation (5) and integration give the required lower bound on \(\tau(ZL_n)\).
Together with the upper norm bound this gives the asserted \(L^2\) limit.
Every finite iterate is preserved by the stated compatible inclusions.
Uniqueness of the limit and normality transport both cuts of \(Z\), including at atoms where convergence of cuts of the approximants is unnecessary.

### Applications and sources

For C1102 a nonzero division-ring entry gives the column a left inverse, hence \(w=1\).
The unitary twist scales traces by the number of rows and its Fourier pairing gives the indicated adjoint.
Removal of the absolute value on its support preserves the projected ranks also for affiliated columns.
Thus \(b(t)=0\) exactly when every nonzero projection has ratio at least \(t\).
Faithfulness identifies the last such price with the spectral minimum, and \(b(1)\) gives the deficit in every stated algebra.

For C981 each edge contributes twice to the target trace, including a loop, and the two trace pairings add after diagonal compression.
Restricting the concatenated vertex row gives the join of its individual images.
Its initial projection gives the same rank by injectivity on that support, and taking adjoints puts the product in the order defining \(u\).
Consequently the objective in C981 (2) is \(B(\tau(p)-u(p))\), also for zero output rows and omitted zero widths.
[C981 (3)](../../claims/Yin_C_A0981_v1.md#the-two-extreme-optimizers) applies to the actual incidence matrix, giving the summed nullity and identifying both extrema in the product order.
In C1076 (1) the row as constraint and the identity as output give precisely the kernel projection to be complemented.

I checked the relevant argument passages against [R359](Yin_R_A0359_v1.md#rank-filtrations), [R793](Yin_R_A0793_v1.md#finding), [R1060](Yin_R_A1060_v1.md#finding), [R939](Yin_R_A0939_v1.md#finding) and [R1033](Yin_R_A1033_v1.md#finding).
I used their existing coverage for the unchanged inputs, in particular the reduced graph variation behind C981, without reopening unrelated conclusions.
C1078 distinguishes algebraic factorization from quadratic comparison, and the complex case of C408 compares dimensions of subspaces with ranks of their transformed images.
The proof of C1106 uses no discrete rank assumption from C408.

I found no outstanding source issue.
I checked the undated 338-page AP18 draft at §§2.2, 5.4 and 7.2, printed pp. 31–34, 75–76 and 102–105.
I accept Propositions 2.2.1, 2.2.4, 5.4.1 and 7.2.3 and Theorem 7.2.8 at the indicated uses without a full review of their proofs.
The quotient works for arbitrary tracial von Neumann algebras after normalization.
The local projection lift by the cut \([1/2,1]\) includes one and avoids the endpoint error in the proof of Lemma 5.4.2(i).
I also checked HS26b, arXiv v4, §4.2, pp. 23–24, where (4.16)–(4.18) use two changes of basis on a complex matrix tuple.
This supplies only the stated comparison.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1106_v1.md#statement) | All finite tracial pairs, both extremizers, both infima and limits, extensions, twists and incidence matrices. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1106_v1.md#argument) | Whole proof through (11), original coordinates, extensions and both applications. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Dimension formula, monotone continuity and attainment by the projection lattice argument. |
| [Finding](#finding) | [C839](../../claims/Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Positive normal conditional expectation and the trace pairing after normalization. |
| [Finding](#finding) | [AP18 §5.4](../literature/AP18/readme.md#tracial-ultraproducts) | Tracial quotient, ultralimit trace and fixed projection cut. |
| [Finding](#finding) | [AP18 §§2.2 and 7.2](../literature/AP18/readme.md#central-spectral-variables) | Bounded spectral calculus, polar data and affiliated operations. |
| [Finding](#finding) | [C1102](../../claims/Yin_C_A1102_v1.md#decision-reviewed-alternating-chains) | Twist adjoint, affiliated supports, rank cuts, quantiles and logarithmic variations. |
| [Finding](#finding) | [C981](../../claims/Yin_C_A0981_v1.md#decision-reviewed-incidence) | Incidence hypotheses, objective, summed nullity and extreme families. |
| [Finding](#finding) | [C1076](../../claims/Yin_C_A1076_v1.md#statement) | Kernel recovery by identity output in (1). |
| [Finding](#finding) | [C1078](../../claims/Yin_C_A1078_v1.md#definition) | Exact and quadratic comparisons. |
| [Finding](#finding) | [C408](../../claims/Yin_C_A0408_v1.md#statement) | Complex subspace objective with automorphism actions. |
| [Finding](#finding) | [HS26b](../literature/HS26b/readme.md#unaudited-discovery-overview) | Two-sided matrix scaling in arXiv v4, §4.2, for comparison only. |
