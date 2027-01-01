---
author: Yin
---

# Independent review of the twisted band and its conjugate in C2911 v1

## Finding

At 2027-01-01T12:09 UTC an isolated agent reviewing for Yin found the full [statement](../../claims/Yin_C_A2911_v1.md#statement) supported by the [argument](../../claims/Yin_C_A2911_v1.md#argument) under its stated construction and estimate hypotheses.
I had no role in developing the proof.
I received the fixed mathematics, scoped dependencies, source and review instructions for an initial review, without earlier findings, development discussions or author defenses.
I checked the new deductions throughout, including the use of the original sampled edges, the sign of the central character and both trace comparisons.

I checked the cited formulas and hypotheses directly in [Ope26e, September 23, 2026](../../literature/pdf/Ope26e.pdf#page=25), pp. 25–28, 33–36, 40–42, 45–59 and 63–72.
The geometry, simultaneous sampling and original estimates remain conditional inputs.
I used [C394 v1](../../claims/Yin_C_A0394_v1.md#statement) at the [twisted trace](../../claims/Yin_C_A0394_v1.md#trace-of-the-twisted-projection) and [reverse comparison](../../claims/Yin_C_A0394_v1.md#equality-in-the-comparison-with-the-cover) interfaces.
This review checks applicability of those inputs and the adaptations here without independently certifying the preprint or the upstream proof chains.

### Extension and reduced norm

The kernel in (8.5) has positive generator \(k=(z_X,z_Y^{-1})\) in the convention of C2911.
The sum in (3) on a loop is the central exponent of the product of lifts, so changing the initial deck point or the section leaves it unchanged.
The decomposition in Proposition 7.9 works integrally because subtraction of fundamental circuits and summation of oriented faces use integral coefficients, and passage to the rationals detects a relation.
Deck alignment therefore gives a well-defined functional on finite integral cycles preserved by every left translate.
Conjugating a relator translates its cycle and cancels the two stems.
This verifies normality of the graph of \(-L\) and its trivial intersection with the central factor, including when some relators have zero exponent.
The resulting phases agree with the cover phases up to vertex gauge on each copy by equality of all loop products.

The finite sets for the almost invariant vectors follow from the actual support prescription.
For \(i<0<I\) the second quotient coordinate belongs to the ordinary lists of §9.5.
For \(i\ge0\), (8.23) and §9.4 bound the first scale below at fixed final parameters, hence bound all radii of the first rectangle in §9.6.
The corresponding bounded factor has central coordinate zero in each case.
This remains true for samples of zero matrix weight.
The graded box estimate of Lemma 9.3 applies after omitting the central coordinate, and inversion gives left almost invariance.
On each finitely supported test vector the phases tend to one as \(s\to0\).
The opposite parameters \(s,-s\) on the two summands give the same character on \(k\).
After the angle transition is fixed, each summand needs only finitely many additional layers.
Replacing the neighboring vector by the current one costs at most the angle difference, and the two squared weights then sum to one.

For Proposition 7.8's radius \(R\), (7.1) gives \(H_j\ge H_i/2\) up to distance \(4R\) for large final parameters.
Even \(8R+1\le 20000(L_*+1)H_i/\log_2 d+9\) lies below the girth threshold in (7.2), (7.8).
Thus the larger induced ball is a tree, and Proposition 7.8 places every previously assigned edge of the copy in the inner ball.
After gauging, propagation from the center realizes the prescribed unitaries there with their original error.
Across the two annuli the chosen ancestors move by one edge and two edges respectively, with agreement at depths \(R,2R,4R\).
The second error costs at most \(2\epsilon/4\), and every edge leaving the larger ball uses the unchanged local vectors at both ends.
This preserves the bound through the well-order without accumulating losses.
The ordered products of \(M_e/\beta_s(e)\) are trivial on every defining walk at every starting vertex by (7.3), hence also on products of conjugates by cancellation of reverse traversals.
Global propagation gives (6).
For the isometry using \(\bar v_x\), the edge error is \(\|\beta_s(x,a)\bar v_x-\bar v_{xa}\|\), exactly the norm in (6).
The base phase has modulus one, so telescoping and reversing the increment give two-sided matrix norm continuity at every parameter.

### Fourier fibers and the fixed samples

Inversion changes covariance on \(k\) to character \(-s\), so left translation by \(k\) acts by character \(s\).
Since \(z_X=kz_Y\), (8.6)–(8.7) give twists \(t+s,t\) in that order.
The matrix factor of Lemma 8.9 shifts only the second by \(-\delta\) and fixes the identity fiber under absorption.
With \(x=t+s,\ y=\delta-t\), the C394 trace applies to \(x,-y\) after taking \(\delta\) strictly below its common threshold and then shrinking \(|s|\).
The summed trace is \(N x^n y^n\) with the multiplicity included once.

For \(i<0\) the old parameter \(x\) preserves the entire central phase, including unbounded powers.
Activity of either model block forces \(0<x\le(\delta+|s|)/2\), so \(y,\delta-x\) stay uniformly positive.
For \(i\ge0\) the old parameter \(t\) preserves the central phase.
Writing \(a=2^{-\kappa}\), activity forces \(t>a\delta/(1+a)\) or \(t>(a\delta-s)/(1+a)\).
Thus \(t,x\) stay uniformly positive for small \(|s|\), even if \(\kappa\) is large and fixed.
In both cases the two relevant windows overlap at the compared points, and the logarithmic change in the varying argument tends uniformly to zero.
The possibly singular projection stays fixed.
For the other projection, (8.12)–(8.15) and Lemma 8.9 give uniform finite polynomial approximation on a compact set away from the singular twist.
After freezing the continuous coefficients, the changing shifts have fixed finite support.
The degree bound on p. 26 and the weight bound of Theorem 9.2 control both row and column sums of the grouped coefficients in (9.6) independently of the layer sizes.
Diagonal absorption of \(u_b\) into \(u_a\) and testing with a finite almost invariant vector compare the norms uniformly in the remaining operator coefficients, with the reverse bound from \(-b\).
This also treats blocks with both model terms zero.
The old bound (9.7) thus gives \(\eta+o(1)\) per block in essential supremum, and width one gives \(3(\eta+o(1))\le4\eta\) for the full operator.
No new draw or uniform neighborhood in the final parameter is required.

### Transfer and equality of traces

The active indices agree with the old ones at \(\delta x/(\delta+s)\), and the ratio of fiber traces there is \((1+s/\delta)^{2n}\le2\) locally.
The squared weights of the window still sum to one, so Lemma 9.1 preserves its gap and deletion estimate.
The bound on p. 34 fits the reduced weights since \((C_\bullet-8)/2>8000(L_*+1)\).
With \(\theta=C_\chi\eta\), (10.7) gives \(4\eta\le\alpha/2\) and \(2^{C_\bullet-8}(4\theta)^2\le1/32\).
Together with (10.8) this permits the same contour in Lemmas 10.1–10.2.
The two right quotient actions commute with the fiber operators, so the equivalences preserve the identity trace.
In (10.14) every term before the distance to the active layers has only scalar resolvent factors and zero contour integral.
The remaining geometric sum in (10.15)–(10.16), followed by the weighted layer sum, costs at most \(16\cdot6\).
Since \(H_i\ge1\), this gives \(S_s\le96\cdot2^{-7}\mu_\ell\), enough for (10.22) at large final parameters.

The vertex gauges preserve each copy diagonal, and unit phases preserve the forest bound (10.23).
Compression on disjoint domains thus gives (10.20).
Under (7.10) the simultaneous action on copies and vertices uses exactly the vertex phase on the group coordinate, leaving the type fixed.
The unrestricted map \(A\) of (10.30) is equivariant, and Lemma 8.4 still applies by equality of absolute matrix entries under translation.
The kernel estimate (10.33) gives the upper trace bound.
For the reverse comparison, (7.11)–(7.12) give the same single-copy and total trimming bounds used in C394 (4).
With \(f_\ell\le\alpha\) bounding the forest norm, the lower bound for \(P_s A^*\) on the copy ranges is
\[
 \sqrt{1-S_s}-\sqrt{S_s}
       -\frac{\alpha+2\sqrt{S_s}+f_\ell}{\chi-4\alpha}>0 .
\]
Only the untrimmed map needs equivariance.
This proves equality with the integrated cover trace, where summation and integration of the nonnegative diagonals commute.
The integral equals \(N(n!)^2(\delta+s)^{2n+1}/(2n+1)!\), giving (2) with the stated \(D\).

### Stable classes and scope

The two spectral cuts admit uniform polynomial approximation and conjugation reverses the character.
Adding a common complement converts projective stabilization into free stabilization.
The two strict corner inequalities persist by norm continuity, so polar normalization implements the stable equivalence locally.
The first and second derivatives of the two trace functions force the difference and the sum of their coefficients to vanish since \(2n+1\ge3\).
The constant term then detects the unit.
The central binomial coefficient is even for \(n\ge1\), so \(D/2\) is integral and the stated exclusion applies.

For any finite family of pullbacks the word errors, fixed section corrections and tensor product errors tend to zero on every prescribed finite set.
This gives the same norm comparison without a reduced algebra map induced by a retraction.
The defect bound below \(1/8\) separates the spectrum from \(1/2\) uniformly, and polynomial approximation gives continuous traces.
The stable comparison proves independence of the representative and of the choice of approximation after shrinking neighborhoods.
Direct sums and differences therefore give the stated additive map to germs, with simultaneous sign reversal under conjugation.
On a left coset the cocycle ratio in the argument is a diagonal gauge, and the identity coset preserves the trace.
The restricted cocycle uses exactly the sum of parameters for the identity composites, proving the embedding and retraction claims.

The [conjugate sum and group consequence in C2909 v1](../../claims/Yin_C_A2909_v1.md#group-consequence) apply with coefficient conjugation and, for the scalar gap, the indicated change of group.
The [hyperbolic hypothesis in C1166 v1](../../claims/Yin_C_A1166_v1.md#statement) serves only for comparison.
The [finite square root in C2532 v2](../../claims/Yin_C_A2532_v2.md#statement) is a separate condition.
I found no missing source input for the conditional deductions.
The obstruction concerns the indicated span and retractions, leaving general classes and arbitrary inclusions open.
Neither question of the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) is resolved by this finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2911 v1 statement](../../claims/Yin_C_A2911_v1.md#statement) | All conditional assertions, including the simultaneous pullbacks, trace germs and retraction cases. |
| [Finding](#finding) | [C2911 v1 argument](../../claims/Yin_C_A2911_v1.md#argument) | Entire argument and applicability of the specified inputs, including the fixed voltage supports, uniform block estimates, exact trace transfer and stable equivalence. |
