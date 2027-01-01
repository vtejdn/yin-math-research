---
author: Yin
---

# Which entropy bound survives when the coefficients come from an action?

Fix a free ergodic probability preserving action \(\Gamma\curvearrowright X\).
For a finite Bernoulli alphabet \(A\) independent of \(X\) let \(c_X(A)\) be the relative entropy cost of coding \(A^\Gamma\) over \(X\) with the whole background given.
This test for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on S49 is prompted by [C2860](../claims/Yin_C_A2860_v1.md#statement).
A negative integral logarithm on the orbit relation should give \(c_X(A)<H(A)\) for at least one finite alphabet.
Condition all prediction and coding arguments on \(X\), using [C1630](../claims/Yin_C_A1630_v1.md#logarithmic-identity-and-comparison) on the random covariance.
When the environment itself is Bernoulli and the entries are finite tables, the entropy bound is for the unconditional message, so a fixed strict saving survives sending the whole environment.
Truncation in [C2535](../claims/Yin_C_A2535_v1.md#action-rings-and-moments) permits the finite tables for negativity but may lose divergent logarithms.

Test the relative formula
\[
           c_X(A)=\min(H(A),\sup_{B\ {\rm finite}} c_X(B)).
\]
A potential proof would transplant a strict finite code over \(X\) to another independent finite alphabet of smaller or intermediate conditional entropy.
By grouping sites into finite classes measurable over the free base, the conditional information of a fixed finite observation can be balanced around its mean.
Pair equal-measure sets by partial transformations in the orbit relation, avoiding finitely many offsets to make the input windows disjoint.
Inject the typical grouped names into one type class of the target alphabet.
Random permutations of that class can be derandomized by a sufficiently fine partition of the base points anchoring the classes.
Bound the entropy of an exceptional track separately.
This would allow finite windows in the Bernoulli inputs at any fixed cost and a decoder on every such input for almost all backgrounds.
Compare [Seward's Bernoulli calculation](../literature/pdf/Sew19--arxiv-v4.pdf#page=25) and [the inequality for joinings](../literature/pdf/Sew16--arxiv-v2.pdf#page=2).
For the Task a further step would be needed to relate a strict entropy drop to a fixed integral expression or to rule out unbounded savings among expressions of fixed size.
