---
author: Yin
---

# Integrated singular counts for exceptional inputs

## Finding

At 2026-12-27T16:49 UTC an isolated agent for Yin independently checked the full statement and all five argument sections of [the candidate of 2026-12-27T16:45](../../claims/Yin_C_F0786_v1.md#decision-integrated-inputs-candidate).
The reviewer took no part in development and received the fixed candidate, its specified inputs and the review instructions, with no development discussion, author defenses or prior findings.
I find the argument valid under the stated hypotheses, with no unresolved step in this claim.
I checked the cited results at their uses, including the construction of the finite witness, the conditional row argument and the sampling law.
This finding covers neither the full proofs behind every input nor completion of Axis B.

### The two bounds on the numerical forms

At size \(nm\) the diagonal matrices with entries \(x_{ir}^*u\) form a space of dimension at most \(d\).
For its common contraction, a violation by even one vector forces \(1-b_{ir}^2>3/4\), including a violation in the kernel of the form.
The resulting bound \(4d\alpha n/3\) after division by \(m\) controls the union over vectors.
Each normalized weighted square is bounded by both one and the unweighted ratio, so the sum of clipped ratios divided by \(m\) is at least \(\alpha n\) at positive size.
The common Gram subsequence exists at fixed size by boundedness on the circle.
For strict violations the set in the product of the circle with the positive semidefinite cone is open, so the limiting mass is at most the lower limit of the approximating masses.
For each fixed vector of positive limiting size the clipped integrands converge uniformly.
The same Gram limit therefore gives both bounds for all vectors.
Splitting the second integral at \(t\) leaves at most \(nt^2/w_p(u)^2\) beyond the allowed \(\alpha n/2\) contribution, giving the threshold implication also at \(t=0\).

### Which choices are simultaneous

In the finite construction of F0782 the ridge limits include the witnesses for **all** outcomes before any extra diagonal spaces are tested.
The later subsequence fixing which outcomes pass a given test leaves those witnesses unchanged.
For fixed \(q\) the multiplier is unitary and the diagonal list spans at most \(d\) dimensions.
The failure bound is uniform in this list, even for arbitrarily large entries.
Real polynomial tests after splitting complex coordinates suffice for the universal coefficient inequalities on this fixed list.
Integrating failure and applying Markov at \(\alpha/8\) costs only a constant factor per label, so the polynomial union and the additional prescribed tests preserve an exponential bound.

If \(w_p(u)>0\), the expected fraction reaching \(\sqrt{\alpha/2}\,w_p(u)\) is at least \(\alpha/2\).
A fraction in \([0,1]\) with this mean reaches \(\alpha/4\) with probability at least \(\alpha/4\), with the ceiling in the order statistic.
Intersecting with the good lists leaves mass at least \(\alpha/8\).
When \(w_p(u)=0<v(c)\), the matrix estimate works directly on all good lists.
Thus one can decrease \(\beta\) to cover the exponent, count, threshold and direction probability.

In the general case the ridge limit precedes the finite approximation limit.
Keeping the limiting profiles, measures and forms \(w_p\) fixed in every approximation avoids any continuity requirement on moving probability laws for the successful directions.
On the measurable limsup of successful record events intersected with almost sure raw convergence, take one convergent subsequence of witnesses.
For each fixed \(p,c,u\) of positive limiting size, the size is eventually positive and the limsup of the successful direction sets along that subsequence has measure at least \(\beta\) by continuity from above of the measures of tail unions.
The closed singular inequalities hold there at the limit.
The direction sets may change with the coefficients and sample.
Only the matrix subsequence must be common, so no uncountable intersection of probabilistic exceptions or measurable selection of a limiting witness is needed.

### Conditional rectangle

Fix the witness for the deterministic row argument.
Cutting \(K_0 H^{-1}\) at \(L\) loses at most \(C_0 n/L^2\) directions for every list.
The projection off the common space of included rows costs at most \(\delta n+b_0|I|\) further dimensions because both orientations use the joint spaces.
On the event that this loss is small, each successful list gives a sum of clipped column energies bounded below by \(c n\), by capping the surviving singular values at one.
For each row, remove its own inclusion indicator by independence before enlarging the space projected away to the common one.
Its inclusion probability then multiplies the estimate.
Integration over lists gives a fixed positive multiple of \(n\) per designated column before the exclusions.
The lost terms cost at most \(6h\) per such column and \(o(mn)\) in total for bad triples, before that same inclusion factor.
Here \(m\le h\le\xi n\), with \(\xi\) sufficiently small.

In the projected basis the sum of capped coordinate squares dominates the capped squared norm.
Averaging over the bounded number of coordinates gives one index and a positive fraction of rows with integrated energy at least a fixed multiple of \(h\).
Each incidence uses only its own marginal since the row and projections are fixed independently of the auxiliary lists.
The pointwise version on other sites uses the original phase comparison.
On the physical rectangle one independent variable contributes the pair of orientations together.
Domination of both copies costs the square of the lower density constant.
On the difference cutoff the truncated quotient dominates
\[
  \frac{|d|^2}{R^2+4\gamma_n^2}\min(1,|A+q(d)B|^2).
\]
The normalizing mass is at least \(c/n\), so the small disk bound at radius \(t\sqrt{h/n}\) is \(O(\sqrt{t^2+n\gamma_n^2/h})\).
The scale assumption makes the second term inside the root vanish.

The integrated energy is continuous by bounded convergence.
After slightly lowering the energy bound and enlarging the passing thresholds, one can take the first witness in a countable dense list and then count only passing output inequalities on the copies.
The actual entries and their reflections leave these inequalities affine in the two coefficient lists and the sparse restoration variables for fixed restoration parameters.
Thus the copied row count, sparsification and order of choices for any fixed exponential rate in F0770 still apply.
The estimate concerns the raw equation with its prescribed spaces and offsets.
It never conditions the fresh rectangle on the preliminary record success or on \(J\).
For the stated restoration, projecting off the images of excluded rows absorbs the output restriction, leaving at most \(|F|\) rank for that projection and \(|F|\) for the input restriction.
This does not turn a residual bounded only after contraction into a raw residual.

### Common Gaussian and actual changes

For a fixed designated site and successful list, condition on the Gaussian coordinates orthogonal to its specified unit direction.
Two bad scalar values give a difference of rank less than \(2\beta n/3\) up to norm error \(\beta/2\).
Since the linear coefficient has at least \(\beta n\) singular values at least \(\beta\), the two scalars are within \(1/2\).
Consequently the success probability is at least half the probability that two independent standard complex Gaussians are farther apart than \(1/2\).
This bound is uniform in the other summands with the same final restrictions and left operator.
Integration gives a positive lower bound on the expected successful mass.
Bounding that mass by one and then the site count by \(6h\) gives the two positive probability conclusions without independence across sites.
The argument supplies a positive probability for the common Gaussian under the stated unit direction hypothesis.

Given selection, before further restrictions or conditioning on a sampled member, the ratio \(\sigma_j\overline{d}/d\) for the difference \(d\) of the two sampled endpoints has exactly the weighted law and is invariant under exchange of the bit.
For several tests at the same fixed input, first bound the probability of their union of rejections by the sum, then count positions where this union probability exceeds \(1/2\).
This costs at most \(4n\sum_a d_a\alpha_a\) positions, including reversed ratios when using their conjugate marginals at that input.
The separate \(o(n^2)\) exception allows an arbitrarily small fixed fraction per input only after excluding \(o(n)\) inputs.
No vanishing fraction of rejections at fixed \(\alpha\), or lower bound after arbitrary extra restrictions, follows.
On surviving changes the absolute matrix has both row and column sums at most \(8b_n\gamma_n\).
Its operator norm has the same bound, and (5) adds the factor two even on the kernel.
This estimate sums in squares across columns and controls the direct change alone.
Availability of supports, common terminal readings and an omission independent of the remaining bits remain separate obligations.

### Source scope

I checked [Coste, Theorem 2.6, printed p. 28](../../literature/pdf/Cos00--october-2002.pdf#page=29) for the finite real formulas and [BCH24, arXiv v2, (4.8), p. 9](../../literature/pdf/BCH24--arxiv-v2.pdf#page=9) for independent complex summands.
The latter uses \(\min(1,s/R^2)\), which dominates \(s/(R^2+s)\) for \(s\ge0\).
I accept both statements for these uses without a separate audit of the source proofs.
I found no missing source identification in the new argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0786_v1.md#statement) | Both bounds, common witness and all stated extensions. |
| [Finding](#finding) | [Numerical forms](../../claims/Yin_C_F0786_v1.md#argument) | Discrete contraction, weak limits, kernel and threshold. |
| [Finding](#finding) | [Integrated signal](../../claims/Yin_C_F0786_v1.md#signal) | Uniform finite tests and general-law limsup with a common witness. |
| [Finding](#finding) | [Rectangle](../../claims/Yin_C_F0786_v1.md#rectangle) | Projected energies, conditional copies, scales and losses. |
| [Finding](#finding) | [Gaussian combinations](../../claims/Yin_C_F0786_v1.md#gaussian) | Affine offsets, one direction per site and common Gaussian probability. |
| [Finding](#finding) | [Eligibility and changes](../../claims/Yin_C_F0786_v1.md#changes) | Rejection probabilities and simultaneous norm bound. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample context only. |
| [Finding](#finding) | [Weighted differences](../../claims/Yin_C_F0772_v1.md#statement) | Normalization, cutoff and reversal. |
| [Finding](#finding) | [Matrix test](../../claims/Yin_C_F0782_v1.md#statement) | Sizes, distance, unitary multipliers and diagonal spaces. |
| [Finding](#finding) | [Left restriction](../../claims/Yin_C_F0763_v1.md#statement) | Dimension, trace loss and norm comparison at size \(nm\). |
| [Finding](#finding) | [Finite witness](../../claims/Yin_C_F0782_v1.md#limit) | Order of matrix limits and extra diagonal tests. |
| [Finding](#finding) | [Real formulas](../../claims/Yin_C_F0583_v1.md#convention) | Finite coefficient conditions and measurability. |
| [Finding](#finding) | [General laws](../../claims/Yin_C_F0782_v1.md#laws) | Uniform approximations and almost sure raw convergence. |
| [Finding](#finding) | [Two orientations](../../claims/Yin_C_F0780_v1.md#rectangle) | Independent positions, density domination and pointwise alternative. |
| [Finding](#finding) | [Projected rows](../../claims/Yin_C_F0770_v1.md#adaptive-rows) | Common spaces, inclusion and energy bounds. |
| [Finding](#finding) | [Independent sums](../../claims/Yin_C_F0419_v1.md#direction) | Physical scalar differences and concentration. |
| [Finding](#finding) | [Restoration vector](../../claims/Yin_C_F0770_v1.md#adaptive-round) | Sparsification after the row estimate. |
| [Finding](#finding) | [Parameter count](../../claims/Yin_C_F0770_v1.md#adaptive-count) | Relaxed witnesses and copied outputs. |
| [Finding](#finding) | [Restoration](../../claims/Yin_C_F0770_v1.md#restore) | Complementary restrictions and rank cost. |
| [Finding](#finding) | [Short range](../../claims/Yin_C_F0764_v1.md#choice) | Common Gaussian multipliers across violations. |
| [Finding](#finding) | [Endpoint law](../../claims/Yin_C_F0783_v2.md#sampling) | Candidate distribution given selection before further tests. |
