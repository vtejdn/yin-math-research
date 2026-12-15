---
author: Yin
---

# Independent review of Brown convergence with a separate additive color

## Finding

At 2026-12-15T22:09 UTC I independently checked the entire [F0461 v1 candidate dated 2026-12-15T22:07 UTC](../../claims/Yin_C_F0461_v1.md#decision-independent-candidate) for Yin.
I worked in a separate Codex context outside proof development, without strategy notes, discussion of the derivation or proposer defenses.
I formed my findings from the candidate, the Task, the applicable rules and the necessary mathematical arguments before consulting the earlier reviews of the inputs.

The proof establishes (2), the assertions about means and moments, the criterion for removing the scalar and the stated sufficient conditions.
The probability-one event is for each fixed expression, measurable evaluation rule and qualifying coupling.
The conclusion covers all sizes, even if exact finite evaluation fails infinitely often.
It gives neither eventual invertibility nor a conclusion for arbitrary substitutions on singular inputs.
This is an intermediate scalar result for F0012 and leaves Task completion outside this review.

### Independence and free evaluation

The joint data used for \(F_n\) and \(\operatorname{diag}(Y_{ii})\) are independent of the entire additive strict upper array at the same size.
All three inverse maps are measurable by singular functional calculus, including at a repeated or zero singular value.
Thus freezing \(B_n\) preserves the full product law required for the noise, even when the choice depends on the additive diagonals.
There is no conditioning on an event involving all sizes or on a favorable outcome of the noise.
In particular no independence between sizes enters the argument.

A shrunk coefficient subspace would give a kernel of positive trace, so injectivity gives finite free log determinant by the [affine dichotomy](../../claims/Yin_C_F0385_v15.md#statement).
Only its free assertion is used.
The polar part is unitary by finiteness and faithfulness, so the positive log integral for the inverse equals the negative log integral for \(Q(s)\).
The logarithmic class is closed under adjoints, sums, products and passage to matrix corners.
In the bidiagonal realization each backward substitution gives \(T_i A_i\) times the next block, in the order of the prescribed letter and connecting rectangular constant.
The additional affine term enters the output directly.
This verifies the free evaluation for both \(f\) and \(x\), including direct sums of pencils.
The Brown formula applies in the faithful finite tracial algebra and gives the required probability and positive log moment.
No finite exact Schur identity is needed for a regularized evaluation.
In the inverse example the relevant semicircular variable has no atom at zero, while the commutator example uses only polynomial evaluation.

### Singular comparison

For \(Q_n=U\operatorname{diag}(u_i)V^*\), the inverse choices have form \(V\operatorname{diag}(a_i)U^*\).
On \([\epsilon,C]\) the Tikhonov error is at most \(t_n/\epsilon^3\), and the other choices are exact there eventually.
This holds on the sizes using each choice, with zero assigned at zero.
Weak convergence of the pencil singular laws and the absence of a limiting atom at zero make the excluded fraction arbitrarily small along continuity endpoints.
This proves the inverse singular comparison with no bound on inverse norms.

For the joint comparison one can approximate \(1/t\) on \([\epsilon^2,C^2]\) by truncating the geometric series in \(1-t/C^2\) and dividing by \(C^2\).
Multiplication by \(u\) bounds the resulting error by \(C\) times the approximation error and gives exactly the polynomial substitution with the required reversed polar directions.
The interval and bounds on the remaining factors can be fixed deterministically for a chosen rank tolerance by their limiting singular laws.
If a factor has bounded part \(A\) and discarded part \(H\), and the substitute differs by a small norm term \(E\) and a small rank term \(K\), use \(A+E\) for the bounded substitute.
Its discarded part \(H+K\) costs at most the two ranks added together.
Thus the bound for telescoping norm errors is fixed before choosing the polynomial accuracy, independently of the polynomial's behavior off the interval.
Summing the support traces along the words costs only fixed channel and occurrence factors.
For rectangular products the right support lies under that of the last factor and the left support under that of the first, with equal trace dimensions using unnormalized channel traces.

In particular, for \(T-S=E+K\), \(\|E\|\le a\) and normalized support trace of \(K\) at most \(b\), the singular distribution functions satisfy
\[
                 F_S(u)\le F_T(u+a)+b,\qquad F_T(u)\le F_S(u+a)+b .
\]
Intersecting the low spectral space of \(|S|\) with \(\ker K\) loses at most \(b\) by the trace dimension inequality.
Right multiplication by its projection makes \(T\) bounded there by \(u+a\), since the product with \(K\) vanishes in the affiliated algebra.
This leaves zero intersection with the strictly higher spectral space of \(|T|\), proving the estimate including atoms at the cutoff.

For each color the average of the independent bounded truncated diagonal squares tends to zero almost surely.
Indeed its centered fourth moment is \(O(n^{-2})\) by expanding and retaining only repeated indices, and its expectation tends to zero by (D-trunc).
The normalized coefficient condition gives the same negligibility for the combined diagonal by Cauchy–Schwarz.
This removes that diagonal from \(B_n\) in the singular comparison.
For \(X-zI\) the full additive colors already enter the polynomial.
The polynomial theorem now applies at countably many accuracies and dense levels on one event.
Changing levels costs at most the distance between them by the same distribution inequality, which extends the conclusion to every level.

### Logarithms and convergence modes

Intersect this event with the pathwise half-power bounds for the zero-diagonal colors.
The deterministic rank truncation for words applies to the actual chosen inverse matrix and its adjoint, irrespective of exact invertibility.
For the decreasing maximum profile \(t_i\ge1\), each fixed group of output log values is bounded termwise by \(\log C+k\log t_i\) for fixed \(C\ge1,k\ge1\).
The maximum log is bounded by the sum of the separate positive logs.
With divisor \(n\), the inverse contribution is \(b_n\), or \(h\) times its average on \(hn\) singular values.
The off-diagonal half powers bound the other non-diagonal log averages and make their log tails uniformly small.
This yields \(J^+(B_n)/n=o(\log n)\) under (1).
The singular limits in (3) are deterministic and the limiting deformation has finite positive log integral, exactly the remaining hypotheses of F0460.

When \(g_n\to0\) the diagonal log tails vanish.
When \(b_n\to h\tau_h\log^+|Q(s)^{-1}|\), subtract bounded continuous clips of \(\log^+\) from the inverse means to bound the mean excess and then the tails above twice the clip level.
The grouped estimate transfers these bounds to \(B_n\), since a large output log requires a large generator log at the corresponding index.
Hence \(J^+(B_n)/n\to\tau\log^+|f|\), shrinking the interval for \(r_n\) to zero.
Under (1) alone the transfer already gives weak convergence and convergence of the centered errors in every indicated norm and moment.
The ordinary norm differs from \(|r_n|\) times the disk area to power \(1/p\) by at most the centered error.
This gives the equivalences on each positive-radius disk, including for moments below one by subadditivity.
The weak limit also gives convergence of mean probabilities by bounded convergence.

For any fixed nonzero scale \(a\), rescale the deformation by \(1/a\) and then multiply the output by \(a\).
The Brown formula and the finite eigenvalue identity both transform the potentials by \(U(z)\mapsto\log|a|+U(z/a)\).
The extra change of centering is the integral of the bounded continuous difference \(\log^+|ay|-\log^+|y|\) against the difference of the two probabilities, tending to zero almost surely and in every finite positive moment.
On the combined diagonal this change of log test has vanishing average by empirical negligibility.

### Growth conditions and source scope

Polynomial diagonal bounds cost \(O(\log n)\) on each of only \(o(n)\) entries above one.
Bounded average raw diagonal second moments give vanishing normalized diagonal half powers and hence \(g_n\to0\).
For polynomial evaluation the additive letters ensure positive degree \(k\) and the bounded free tuple gives a compact Brown support.
Thus F0393 applies with \(kr<1\) for positive pathwise powers under the array hypotheses, \(kr\le1\) for fixed laws and \(kr\le2\) in mean, together with its logarithmic and potential conclusions.

On regularized sizes the two caps are \(1/(2\sqrt{t_n})\) and \(1/t_n\).
Under the stated polynomial threshold bound, the contribution from \(u<\epsilon\) to \(b_n/\log n\) has limsup bounded by a constant times \(h\nu_{Q(s)}([0,\epsilon])\), tending to zero.
The complementary contribution is \(O_\epsilon(1/\log n)\).
Moore–Penrose sizes retain the explicit hypothesis on \(b_n\).
For fixed \(t>0\) the Tikhonov log test is bounded continuous even at zero.
Its free means at \(t=1/j\) increase to the stated inverse mean.
Almost-sure convergence at each fixed parameter lets one choose strictly increasing deterministic starting indices with the stated summable failure bounds for all later sizes at that parameter.
Only finitely many blocks then fail, which proves the existence assertion.

I found no unresolved source issue.
I checked the unchanged interfaces against the earlier findings on [powers and kernels](Yin_R_F0397_v1.md#power-tests), [affiliated logarithms](Yin_R_F0398_v1.md#finding), [polynomial comparison](Yin_R_F0401_v1.md#finding), [diagonal bounds](Yin_R_F0402_v1.md#finding), [word estimates](Yin_R_F0431_v1.md#finding) and [independent noise](Yin_R_F0464_v1.md#finding).
I used the [HS07 source unit](../literature/HS07/Yin_U001.md#affiliated-logarithms) and the recorded check of Haagerup and Schultz, Theorem 2.7, pp. 7–8, in the affiliated logarithm review.
This inspection does not repeat the external proofs or the full earlier project chains.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Inputs](../../claims/Yin_C_F0461_v1.md#statement) | Fixed scalar expressions, joint independence, all inverse choices, switch, scaling and (1). |
| [Finding](#finding) | [Limits](../../claims/Yin_C_F0461_v1.md#limits) | All conclusions, modes, examples and sufficient conditions for ordinary limits. |
| [Finding](#finding) | [Singular comparison](../../claims/Yin_C_F0461_v1.md#proof) | Full proof of (3), including affiliated supports, rectangular products, arbitrary couplings and shifts. |
| [Finding](#finding) | [Positive logarithms](../../claims/Yin_C_F0461_v1.md#upper) | Grouped bounds, conditional transfer, scalar interval and uniform integrability. |
| [Finding](#finding) | [Growth conditions](../../claims/Yin_C_F0461_v1.md#scales) | Diagonals, polynomial consequences, cutoff estimates and deterministic parameter sequence. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, normalized variances, (L-off) and (D-trunc). |
| [Finding](#finding) | [F0012](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scalar subclass, free denominator tiers and finite evaluations as context. |
| [Finding](#finding) | [Power tests](../../claims/Yin_C_F0393_v1.md#statement) | Compact polynomial limit, actual degree, endpoints and potential moments. |
| [Finding](#finding) | [Pathwise tails](../../claims/Yin_C_F0393_v1.md#paths) | Zero-diagonal half powers for every coupling. |
| [Finding](#finding) | [Free logarithms](../../claims/Yin_C_F0394_v1.md#proof) | Injectivity, finite log determinant, inverse class and Brown potential. |
| [Finding](#finding) | [Realization](../../claims/Yin_C_F0427_v1.md#realization) | Free word and rectangular block algebra only. |
| [Finding](#finding) | [Rank truncation](../../claims/Yin_C_F0427_v1.md#tails) | Deterministic inequalities on finite lists of different channel sizes. |
| [Finding](#finding) | [Polynomial comparison](../../claims/Yin_C_F0397_v1.md#weak) | Matrix polynomial singular convergence for the pencils, inputs and approximants. |
| [Finding](#finding) | [Diagonal estimate](../../claims/Yin_C_F0398_v1.md#proof) | Vanishing normalized half powers under the raw moment bound. |
| [Finding](#finding) | [Noise comparison](../../claims/Yin_C_F0460_v1.md#statement) | Independent drift, deterministic singular limit and sublogarithmic average. |
| [Finding](#finding) | [Brown transfer](../../claims/Yin_C_F0460_v1.md#transfer) | Singular comparison, Brown hypothesis, scalar interval, norms and moments. |
| [Finding](#finding) | [Affine dichotomy](../../claims/Yin_C_F0385_v15.md#statement) | Free logarithm for an injective fixed pencil. |
| [Finding](#finding) | [Noise definition](../../claims/Yin_C_F0456_v1.md#statement) | Normalized zero-diagonal linear form and joint independence. |
| [Finding](#finding) | [Affiliated class](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Inversion, products, adjoints and sums in finite amplifications. |
