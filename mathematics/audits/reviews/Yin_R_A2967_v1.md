---
author: Yin
---

# Repetitions on an infinite orbit and the product estimate

## Finding

At 2027-01-01T22:53 UTC an isolated agent for Yin independently checked the full statement and argument of C2976 v1.
The reviewer had no part in developing the proof and received the fixed mathematics, the Task contract and the relevant upstream inputs without prior findings, assessments or development discussion.
The argument establishes (2) from the stated quadruple count and proves both consequences, including the localized sufficient condition for (3).
I found no mathematical gap or missing source at the checked interfaces.
This result concerns orbit counts and products and leaves the determinant questions in the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) open at this scope.

### Extraction and quantifiers

With multiplicity bound \(b\), the set of images has at least \(cN^3/b^4\) solutions, hence size comparable to \(N\) since three entries determine the fourth and [C2947 (5)](../../claims/Yin_C_A2947_v1.md#summing-the-probabilities) bounds the word count.
The [extraction for C2947 (8)](../../claims/Yin_C_A2947_v1.md#suffixes-with-a-common-count-vector) uses these set bounds without the point hypothesis of that Claim.
In [C2942 (10)](../../claims/Yin_C_A2942_v1.md#choosing-cosets-on-a-dense-family-of-words) and [C2898](../../claims/Yin_C_A2898_v1.md#from-positive-energy-to-small-products), the parameter in [C2549 (5)–(7)](../../claims/Yin_C_A2549_v1.md#a-large-subset-with-few-differences) can be fixed from the positive normalized set count.
The approximate group meets the [Gup26 v2 covering hypotheses](../literature/Gup26/Yin_U001.md#approximate-groups-and-the-bound).
Torsion-freeness removes the finite kernel, and the [triangular relations](../literature/Gup26/Yin_U001.md#from-the-local-box-to-a-global-subgroup) give bounded cyclic series length as in [C2774](../../claims/Yin_C_A2774_v1.md#tracking-the-group-extracted-from-the-fourth-moment).
Right translation conjugates the subgroup and the product sets of differences, preserving both bounds.

Subsets inherit (4) and the multiplicity bound, so minimum ambient height is valid across further positive-density restrictions and subsequences.
The empty suffix gives a frequent list, and every such list generates a group mapped into \(B_r\) by each successful prefix.
Thus the maximum height exists by the [height bound in C2774](../../claims/Yin_C_A2774_v1.md#counting-the-possible-prefixes).
All lists used, including the combined ones, have common counts within the list, so their difference groups lie in \(D_x\).
Prepending a letter preserves equality of counts.
For each frequent combined list the difference group contains \(vJ\) and \(v'J\) with finite index by maximality, giving equal classes.
For each fixed suffix length the finitely many unsuccessful comparisons discard only \(o(N)\) exceptional prefixes and \(o(1)\) probability.
The remaining successful probability has a positive lower bound independent of that length, since the original list is fixed.
Taking the cost limit first gives the hypothesis of [C2947 (6)](../../claims/Yin_C_A2947_v1.md#an-atom-after-conditioning-on-the-counts) for the action on classes.

Excluding (2) applies to every fixed eligible list and fixed nonperiodic \(z\) in its group \(J'\).
Failure of a lower bound at a fixed positive density gives a subsequence with \(o(N)\) images.
Choosing one coset of the normal core on a subsequence and prepending a fixed positive representative of its inverse preserves distinct words and image counts.
For an original suffix \(t\) and prepended word \(q\), the new cost parameter is \(s=r-\ell(t)+\ell(q)\), so \(e^s/N\) is fixed and positive.
At each index the intersection of \(J'\) and the finitely many \(wJ'\) has finite index in each.
The join of the \(wJ'\) lies in \(q(B_r)\), and powers of its generators lie in the intersection.
The rational spanning criterion of C2774 therefore gives finite index in the join, supplying exactly the \(L_s\) in (2).
No bound on these indices across the sequence is needed.

### Periodic points and rational coordinates

If \(J\le K\), every element of each frequent combined group has a periodic power.
Distinct images under successful prefixes have distinct powers inside the same torsion-free nilpotent \(B_r\) by C2774, contradicting the preceding lower bound for any nonperiodic element.
The combined differences thus give equality of the two left cosets modulo \(K\).
The conditional atom argument now gives finite orbit of \(v_0(x)K\), also for trivial \(J\).
At cost \(r-\ell(v_0)\), [C2975 (2)](../../claims/Yin_C_A2975_v1.md#cosets-of-the-finite-orbit-subgroup) gives \(o(N)\) distinct images in the selected left coset, contradicting the lower bound \(c_0N/b\).
Invariance of \(K\) suffices for the action on its left coset space.

A nonperiodic element of \([J,J]\) would give at least a constant times \(N\) images in \([B_r,B_r]\cap(A_r^{-1}A_r)^i\) for a fixed \(i\).
Multiplication on the left by one representative in \(A_r\) of each occupied left coset gives disjoint sets inside one translate of the next product power.
Only boundedly many cosets can occur, whereas the derived subgroup has infinite index by the rational spanning criterion and nontriviality of \(B_r\).
The densest coset contradicts minimum height.
This proves (5), and the same periodic-power test gives \(\ker\pi\le K\).

For finite-index \(B\le L\), powers give surjectivity on \(V\).
Modulo the derived subgroup of the normal core of \(B\), powers of both entries of each weight-\(i\) commutator in the argument commute.
Modulo the next lower central term this kills a positive power of that commutator.
The successive factors for \(i\ge2\) are finitely generated torsion abelian, giving finite derived image and hence injectivity on \(V\).
Triple intersections make the identifications compatible, including the maps into each nilpotent join.
Maximality of the real subspace ensures irreducibility on every finite-index subgroup of \(F_0\).
For finite image, the fixed covector equations on \(E\) are rational and their nonzero solution yields a rational one.
Minimality makes the preimage of its kernel periodic.
For the common exponent on the finite generating set this applies directly to \(z^{-a}g(z)^a\), the order needed to stabilize \(z^aK\) without normality.
The power conclusion of C2975 then contradicts the lower bound inside \(B_r\).

### Repeated projections and products

In the infinite-image case a finite orbit of the nonzero vector would force a finite-index subgroup to act trivially by irreducibility.
Thus the chosen \(z\) is nonperiodic.
After the fixed prefix change, the projection is additive on the group generated by \(B\), and (4) bounds \(|B^{-1}B|\) by \(C_1N\) for a fixed \(C_1\).
Each vector fiber has size \(o(N)\) uniformly by [C2975 (1)](../../claims/Yin_C_A2975_v1.md#left-cosets-of-varying-subgroups) applied to a coset of the infinite-index vector stabilizer.
One word per distinct group element suffices.

The [C2947 norm dichotomy](../../claims/Yin_C_A2947_v1.md#norms-in-an-interval-of-costs) applies on the normal subgroup \(F_0\) with \(L=\log 3\).
In adapting the [two counts of C2941](../../claims/Yin_C_A2941_v1.md#two-elementary-bounds-for-a-finite-set), cancellation gives at least \(|B|/2\) distinct group differences per selected outer radius, with disjoint projected norm intervals.
Thus boundedly many annuli cover at least half the elements and one receives probability bounded below since each realizing word weighs at least \(e^{-s-C}\).
On a sphere, any retained set of size at least \(\alpha N\) has only \(o(N^2)\) pairs with equal projections.
Some group difference with nonzero projection then occurs on at least \(\alpha^2N/(2C_1)\) pairs with distinct first entries.
Their projections lie in a proper affine hyperplane of the current span by subtraction of squared distances.
The dimension bounds the number of iterations, preserving a positive density until one fiber contradicts the uniform bound.

Finally \(D_x\le D\) for \(x\in D\), and a periodic \(x\) under bounded multiplicity already permits only boundedly many words.
For the finite nonperiodic list the thinning in C2947 costs at most \(\eta N/2\) using only the individual bounds on the list.
Exclusion of (2) for the indicated subgroups of each \(D_x\) suffices for the remaining counts.
By [C2942 (12)](../../claims/Yin_C_A2942_v1.md#a-length-difference-avoiding-all-matches), the scalar trace gives the inner product of the two difference counts divided by \(|U|^4\) for the squared norm.
Cauchy–Schwarz bounds the numerator by \(o(N^3)\), yielding (3) uniformly over the fixed list.

I checked the cited upstream mathematics for applicability, taking the upstream results as supplied, including their recorded uses of Gup26, BHV08 and BQ16.
This review does not re-audit the original source proofs or certify the entire upstream chain.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2976 v1 statement](../../claims/Yin_C_A2976_v1.md#statement) | All hypotheses, the localized existence claim (2), and both consequences through (3). |
| [Finding](#finding) | [C2976 v1 argument](../../claims/Yin_C_A2976_v1.md#argument) | Whole argument including the cited input interfaces, subsequence choices, finite-index steps, projection counts and normalization. |
