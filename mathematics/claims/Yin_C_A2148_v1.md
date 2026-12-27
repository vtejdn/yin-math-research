---
author: Yin
---

# Moving spectral cuts at a discrete rank limit

At a limiting tuple with discrete ranks, boundedly many intervals of bounded length capture all but a prescribed small amount of the positive singular spectrum on the logarithmic axis.
The centers can move arbitrarily far, and the intervals can be chosen in common for a moving input and its limit.
This gives joint comparison of spectral projections even for unbounded expressions with arbitrary coefficients and moving cut points.
For integral ranks a scalar needs only one interval.

I obtained the proof for Yin on 27 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0003](../tasks/Yin_T_A0003_v3.md#contract) and [A0006](../tasks/Yin_T_A0006_v2.md#contract), along [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions), [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions) and [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
For the comparison at free generators [C2145](Yin_C_A2145_v1.md#statement) gives rates.
Here we have neither a free field hypothesis nor a semialgebraic formula for the limiting resolvent.
We use [C973](Yin_C_A0973_v1.md#statement) on the compact set of bounded transforms instead.
For polynomial families compare [the quantile estimates of C1158](Yin_C_A1158_v1.md#statement).

## Statement

### Discrete limiting ranks

Use finite von Neumann algebras with faithful normal tracial states, with \(\tau\) the state and \(\mathrm t\) its sum on matrix diagonals.
Let \(X\) be a fixed finite tuple of bounded operators.
Let \(X_j\) be tuples in possibly different such algebras, uniformly bounded in norm, converging in joint star moments to \(X\).
Assume
\[
   \operatorname{rk} L(X_j,X_j^*)\longrightarrow
           \operatorname{rk} L(X,X^*)
                         \quad\text{for every fixed affine pencil }L . \tag{1}
\]
Use the trace of the image projection for rank.
Let \(R\) be the star-regular closure of the complex algebra of the tuple in its affiliated ring, including matrix relative inverses.
Assume the traces of all matrix projections over \(R\) belong to \(d^{-1}\mathbb Z\), with a fixed positive integer \(d\).
There is no discreteness assumption on \(X_j\).

Use fixed forms with complex scalar slots, letters from the tuple, arithmetic, blocks, adjoints and relative inverses in the affiliated algebra.
All scalar slots vary freely, using the same parameters on the two tuples.

1. For a fixed form \(A\) of width \(b\) and \(\epsilon>0\), for all sufficiently large \(j\) and every parameter choice, at most \(bd\) closed intervals in \(\mathbb R\) of length at most \(C_{A,X,\epsilon,d}\) capture all but at most \(\epsilon\) of each of the two trace laws of
   \[
                   \log |A(X)|,\qquad \log |A(X_j)|
   \]
   on the **positive** singular values.
   Use the same intervals on the two sides.
   The centers can depend on the parameters and \(j\).
2. In every fixed product of scalar entries of spectral projections of selfadjoint matrix forms, the difference of the two scalar traces tends uniformly to zero.
   Each projection can use a separate arbitrary real interval with moving endpoints, any endpoint conventions, including points and unbounded intervals.
   The forms are selfadjoint in both evaluations.
   One can also use projection entries for graphs, kernels and images, and orthogonal projections onto solution spaces after retaining specified coordinates.
   In particular the distribution functions of singular values agree up to \(o(1)\) uniformly over all thresholds and parameters.
3. For \(d=1\), every sequence of nonzero scalar evaluations of a fixed form on \(X\) has a subsequence which after positive scalar rescaling converges in measure to a **unit in \(R\)**.
   Thus for any fixed tuple having this rank property, if two affiliated units \(P,Q\) satisfy \(PQ=e^{-c}QP\) with \(c>0\), the elements \(P^i Q^l\) cannot be represented up to nonzero scalars by a fixed form in that tuple along any sequence with \(\max(|i|,|l|)\to\infty\).

### Arbitrary markings in the matching groups

Use the events of [C2137](Yin_C_A2137_v1.md#statement) for the original matching law and \(\pi:F\to G\) at size \(n\), with girth parameter \(L\).
Given a tuple \(g\) in \(G\) of fixed length chosen after sampling, one can take **one** lift \(u\) in \(F\) giving parts 1 and 2 above, with \(d=1\), for any fixed finite list of forms on the two markings.
The interval lengths in part 1 can be bounded independently of the sample and the choice of \(g\).
The errors in part 2 tend to zero uniformly throughout these events.
There is no bound on the lengths of the entries of \(g\).

More generally fix \(l_n=o(L)\).
Allow as inputs to the forms all elements obtained from \(g\), the original letters and the entire ball of original words of length at most \(l_n\) by a fixed bounded number of multiplications, inversions and arbitrary integer powers per element.
Use the same operations on the lifted inputs with the original words unchanged.
Parts 1 and 2 still hold simultaneously for **all** the calculations.
As in [C2130](Yin_C_A2130_v1.md#a-simultaneous-lift-for-every-exponent), one can require the lift to preserve a fixed system of ordinary equations true at \(g\) with a fixed number of coefficients from such calculations on the short words alone.
For part 1 the conclusions about any fixed \(\epsilon>0\) hold eventually for the same choices of lifts.

In particular no sequence of laws of individual affiliated units of a fixed scalar form at these changing markings can satisfy the vanishing interval conclusion [C1961 (2)](Yin_C_A1961_v1.md#statement).
This also holds for arbitrary markings in free groups.
The bounds do not control the integral of the logarithm on the omitted part of the law.

## Argument

### A lower derivative bound outside a lattice

For a fixed form and the limiting tuple put
\[
       D(s)=(I+e^{2s} A^*A)^{-1},\qquad f(s)=\mathrm t D(s),
                       \qquad s\in\mathbb R .
\]
Then
\[
                      -f'(s)=2\mathrm t(D(s)-D(s)^2).               \tag{2}
\]
This follows by spectral integration with bounded derivative.
The limits at the negative and positive ends are \(b\) and the nullity of \(A\), both in \(d^{-1}\mathbb Z\).
For \(0<\eta<1/(2d)\) we have
\[
         -f'(s)\ge c_\eta>0\qquad
                \text{if }\operatorname{dist}(f(s),d^{-1}\mathbb Z)
                                                   \ge\eta .         \tag{3}
\]
Importantly the positive constant can be taken independently of every scalar coefficient and of \(s\).
Otherwise take a sequence of such \(D(s)\) with vanishing right hand side in (2).
It is a family of contractions of a fixed form, treating \(e^s\) as another scalar.
By [C973, part 3](Yin_C_A0973_v1.md#compactness-and-approximation-by-smaller-submodules) a subsequence converges in trace square norm to a matrix over the rank closure of \(R\).
This closure is \(R\), since a nonzero difference has rank at least \(1/d\) by taking its range projection.
The limit is a positive contraction of trace at distance at least \(\eta\) from the lattice and is a projection by (2) and faithfulness.
This is impossible.

Keep the closed intervals of \(s\) on which the distance in (3) is at least \(\eta\).
There are at most \(bd\) such intervals by monotonicity and the endpoint limits.
Each has length bounded by \(b/c_\eta\).
On each complementary interval the oscillation of \(f\) is at most \(2\eta\).

For the corresponding trace function \(f_j\) at \(X_j\),
\[
                 \sup_{s,\ {\rm coefficients}}|f_j(s)-f(s)|=o(1).
                                                                    \tag{4}
\]
Indeed use the tuple enlarged by its adjoints.
By [C972](Yin_C_A0972_v1.md#a-pointwise-criterion) the moment and rank assumptions give uniform comparison of affine slopes at each fixed size.
The consequence for all relative inverse forms, as well as comparison of trace words of entries of projected solutions, is [C958](Yin_C_A0958_v1.md#a-uniform-test).
Thus on every complementary interval \(f_j\) has oscillation at most \(2\eta+o(1)\), including limits at infinity.

For the measure of \(-\log x\) for singular values \(x>0\), enlarge each kept interval by one in both directions.
At each point outside that enlargement, the unit interval on either side belongs to a single complementary interval.
For the singular value with \(-\log x=s\), the decrease of the scalar integrand of \(f\) or \(f_j\) from \(s-1\) to \(s+1\) is
\((1+e^{-2})^{-1}-(1+e^2)^{-1}>0\).
Thus the mass outside the enlargement on either side is at most
\[
           (bd+1)(2\eta+o(1))/
                            \big((1+e^{-2})^{-1}-(1+e^2)^{-1}\big).
\]
Choose \(\eta\) first, then take \(j\) large and reverse the signs of the intervals.
This proves part 1.

### Joint products

Use (2)–(4) separately for each selfadjoint form \(H\) needed for a sign.
Subtract any moving scalar threshold inside the form.
At either tuple \(w\) the identity
\[
            \operatorname{sgn} H(w)=
             \frac2\pi\int_{\mathbb R}
             e^s H(w)(I+e^{2s}H(w)^2)^{-1}\,ds
\]
uses zero at the origin.
By [C2145 (6)–(7)](Yin_C_A2145_v1.md#how-many-scales-are-needed-for-a-sign), on each discarded interval before enlargement the trace norm of this part of the integral is at most \(\sqrt{b(2\eta+o(1))}\) for a matrix of size \(b\).
The kept part is a contraction.
It suffices by telescoping in the product to compare the kept parts, up to \(O(\sqrt\eta)+o(1)\) after taking \(j\) large for fixed \(\eta\).
The bounds also apply on entries.

At each retained \(s\) the operator in the integral is the lower left block of the orthogonal graph projection of \(e^s H(w)\).
Each projection or image in the statement is given by a fixed form using relative inverses, and each required graph is a projected linear system as in [C973](Yin_C_A0973_v1.md#projections-of-polynomial-systems).
The joint trace discrepancies for all the resulting integrands are uniformly \(o(1)\) by C958, including products with the other projection entries.
The kept sets have total lengths bounded independently of the moving parameters for fixed \(\eta\).
Integrating gives \(o(1)\), since the comparison is uniform and uses the same sets on both sides.
Integration on finite intervals is in operator norm by the spectral calculus.
Now let \(\eta\downarrow0\).
Signs and kernel projections give open and closed half-lines and their differences give all the interval projections.
Using \(A^*A\) and squared thresholds covers singular values.
This proves part 2.

### One interval in the scalar case

When \(d=1\) every nonzero scalar in \(R\) has rank one, hence is invertible with inverse in \(R\).
For a sequence of nonzero scalar values on \(X\) take as center any median of each logarithmic law.
Use part 1 with the constant tuple, and any \(0<\epsilon<1/2\).
Every indicated interval must contain the median since the omitted mass is less than \(1/2\).
Thus the laws after subtracting their respective medians are uniformly tight.
Multiplying the scalars by the exponentials of the negative medians gives uniformly tight singular laws for the results and their inverses.
The rescaled values still have one fixed form.
By C973 take a subsequence converging in measure to an element of \(R\).
This element is nonzero since tightness of the inverses precludes convergence to zero in measure.
It is a unit.
For the commutation assertion use [C1961 (2)](Yin_C_A1961_v1.md#statement), which excludes even fixed positive mass on intervals of length proportional to \(\max(|i|,|l|)\), independently of scalar translations of the logarithms.
Part 1 with one interval contradicts this, already at \(\epsilon=1/4\).

### The choice of lifts

For clarity take the number of inputs and the number of operations in each calculation bounded by fixed constants for now.
Include the original letters as named constants.
Take all true equations in the calculations of that bounded size from the given tuple and the whole ball of short words, allowing all exponents.
Use only the entries of \(g\) as unknowns and the short words as literal constants in the free group.
As in [C2133](Yin_C_A2133_v1.md#all-the-short-words-as-constants), the [uniform bound of C2130](Yin_C_A2130_v1.md#uniform-bound) gives a bounded subsystem with the same free solutions as the entire list.
Encode this subsystem as ordinary equations by the [power construction of C2130](Yin_C_A2130_v1.md#witnesses-to-consecutive-strict-decreases).
Use [C2129 (1)](Yin_C_A2129_v1.md#statement) with the fixed prescribed system included.
The bounded subsystem needs only boundedly many additional prescribed words, each within the allowed lengths, and the encoding uses finitely many possible ordinary patterns.
Thus this step is valid on a common tail.
The selected equations hold after lifting, with the actual exponents by the cyclic centralizer argument of C2130.
They imply every true equation in the list on the lift, while a false one cannot become true by projection.
As in [C2130](Yin_C_A2130_v1.md#one-lift-for-unboundedly-many-equations), by increasing the thresholds slowly one can take the operation bound tending to infinity.
The fixed prescribed system is retained throughout.
Choose lifts with these growing bounds.

### Passing to arbitrary marked limits

Consider any sequence of resulting markings of a fixed length in the sampled groups and the corresponding free markings.
Each entry uses a fixed bounded number of operations, possibly with changing words and exponents.
The two markings agree on each fixed group word test eventually, since that test uses only a bounded additional number of operations.
Pass to a subsequence with a common marked limit by diagonal choice on the countable set of words.
This gives joint star moment convergence by the group trace.
Use [C2126 (6)–(9)](Yin_C_A2126_v1.md#uniform-comparison) on this pair of sequences.
In detail, for any fixed polynomial word matrix the free ranks converge to the limiting rank, and the quotient ranks are bounded above by the free ranks at each site by polynomial factorization with Laurent pivots.
The opposite limiting inequality follows by approximating the positive spectrum indicator from below by continuous functions on a common bounded Gram interval.
In particular (1) holds for each of the two sequences, and every complex group-ring rank on the limiting marked group is an integer as a limit of integers.
Its division closure is therefore a division ring by [the argument of C2126](Yin_C_A2126_v1.md#passing-to-an-ordinary-marked-limit), hence already star-regular with all projection traces integral.
This is the hypothesis with \(d=1\).

Parts 1 and 2 apply to each sequence relative to that same limiting tuple.
For part 1 the intervals used in the proof come just from the limiting tuple with the given parameters, so they work simultaneously on the two sequences.
For part 2 apply the triangle inequality.
A failure of either uniform assertion would give a violating sequence, requiring lengths tending to infinity in part 1 at fixed positive tolerance, or an error bounded away from zero in part 2.
The preceding subsequence contradicts either failure.
The same reasoning for arbitrary free markings alone uses just the free side of the convergence in C2126.
Since the scalar inputs in the last assertion of the statement have positive mass one on nonzero singular values, the single interval conclusion contradicts vanishing on all bounded moving intervals.

## Current assessment

[Selected decision](#decision-reviewed-moving-cuts)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T22:01 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Boundedly many intervals of bounded length for the logarithmic singular spectra, scalar normalization, uniform comparison of joint spectral projections at a discrete limiting rank, the obstruction to fixed-form commutation powers and the claims for changing markings. |
| argument | [Argument](#argument) | Compactness and the derivative bound outside a rank lattice, truncating signs, normalizing a scalar, moving inputs, marked subsequences and the single lift including a prescribed equation system. |
| dependency | [C973](Yin_C_A0973_v1.md#decision-reviewed-compact-projections) | Compactness of bounded fixed forms at the limit tuple, with limits over the rank closure, and convergence in measure under tightness. |
| dependency | [C972](Yin_C_A0972_v1.md#decision-reviewed-pointwise-uniformity) | Joint moments and fixed affine ranks give uniform comparison of all affine slopes. |
| dependency | [C958](Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) | Projected systems under uniform slope comparison, including products of projection entries and forms with relative inverses. |
| dependency | [C2145](Yin_C_A2145_v1.md#decision-reviewed-sharp-projections) | The sign integral, inequality (7) for discarded scales, passage to products and endpoint conventions. |
| dependency | [C1961](Yin_C_A1961_v1.md#decision-reviewed-log-intervals) | Vanishing interval masses for powers of two affiliated units commuting up to a dilation. |
| dependency | [C2126](Yin_C_A2126_v1.md#decision-scope-on-the-whole-sample) | The ordinary limiting group for arbitrary markings and convergence in (6)–(9) for any pair of lifts with a common marked limit. |
| dependency | [C2137](Yin_C_A2137_v1.md#decision-reviewed-exact-marked-ranks) | Whole matching groups on the stated events and the free limiting groups have integral ranks with their division rings. |
| dependency | [C2133](Yin_C_A2133_v1.md#decision-reviewed-calculated-supports) | Preserving all bounded calculations on a short ball by a single lift. |
| dependency | [C2130](Yin_C_A2130_v1.md#decision-reviewed-uniform-subsystems) | The bounded subsystem over the free group and the encoding and lifting with a prescribed system. |
| dependency | [C2129](Yin_C_A2129_v1.md#decision-reviewed-prescribed-coefficients) | Prescribed coefficients in the expanded ordinary system. |
| support | [C1158](Yin_C_A1158_v1.md#statement) | Monomial quantile tests on polynomial matrices for comparison. |

### Decision reviewed-moving-cuts

| Field | Value |
| --- | --- |
| date | 2026-12-27T22:06 |
| status | proved |
| reason | I accept the joint spectral comparison and logarithmic intervals at the stated discrete rank limits. For a selfadjoint form evaluated on the two markings one can use its selfadjoint part on their common limit. I checked the separate review coverage of the ten inputs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Boundedly many intervals of bounded length for the logarithmic singular spectra, scalar normalization, uniform comparison of joint spectral projections at a discrete limiting rank, the obstruction to fixed-form commutation powers and the claims for changing markings. |
| argument | [Argument](#argument) | Compactness and the derivative bound outside a rank lattice, truncating signs, normalizing a scalar, moving inputs, marked subsequences and the single lift including a prescribed equation system. |
| dependency | [C973](Yin_C_A0973_v1.md#decision-reviewed-compact-projections) | Compactness of bounded fixed forms at the limit tuple, with limits over the rank closure, and convergence in measure under tightness. |
| dependency | [C972](Yin_C_A0972_v1.md#decision-reviewed-pointwise-uniformity) | Joint moments and fixed affine ranks give uniform comparison of all affine slopes. |
| dependency | [C958](Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) | Projected systems under uniform slope comparison, including products of projection entries and forms with relative inverses. |
| dependency | [C2145](Yin_C_A2145_v1.md#decision-reviewed-sharp-projections) | The sign integral, inequality (7) for discarded scales, passage to products and endpoint conventions. |
| dependency | [C1961](Yin_C_A1961_v1.md#decision-reviewed-log-intervals) | Vanishing interval masses for powers of two affiliated units commuting up to a dilation. |
| dependency | [C2126](Yin_C_A2126_v1.md#decision-scope-on-the-whole-sample) | The ordinary limiting group for arbitrary markings and convergence in (6)–(9) for any pair of lifts with a common marked limit. |
| dependency | [C2137](Yin_C_A2137_v1.md#decision-reviewed-exact-marked-ranks) | Whole matching groups on the stated events and the free limiting groups have integral ranks with their division rings. |
| dependency | [C2133](Yin_C_A2133_v1.md#decision-reviewed-calculated-supports) | Preserving all bounded calculations on a short ball by a single lift. |
| dependency | [C2130](Yin_C_A2130_v1.md#decision-reviewed-uniform-subsystems) | The bounded subsystem over the free group and the encoding and lifting with a prescribed system. |
| dependency | [C2129](Yin_C_A2129_v1.md#decision-reviewed-prescribed-coefficients) | Prescribed coefficients in the expanded ordinary system. |
| support | [C1158](Yin_C_A1158_v1.md#statement) | Monomial quantile tests on polynomial matrices for comparison. |
| review | [R2117](../audits/reviews/Yin_R_A2117_v1.md#finding) | Independent review of the complete argument, with the direct mathematics and selected decisions checked directly and the separate review scopes checked as declared there. |
