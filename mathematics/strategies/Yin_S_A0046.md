---
author: Yin
---

# Extensions preserving stable finiteness of every direct power

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0008_v2](../tasks/Yin_T_A0008_v2.md#contract) | Having settled $\mathrm{SF}_+^\infty \not\Longrightarrow D, \mathrm{EF}^\infty$ via C753-C755 in Branch 2, coordinate the remaining $\mathrm{EF}^\infty$ versus $D^\infty$ base-group evaluation tests through child route Yin_S_A0048. |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Compare the sign and complexity scaling of the omitted-zero logarithm on un-sheared base groups versus their stably finite retractive extensions. |

## Route

| Field | Value |
| --- | --- |
| parent | [Yin_S_A0040](Yin_S_A0040.md#route) |
| disposition | active |
| priority | Coordinate active subroute Yin_S_A0048 (with all-modulus presentation subroute Yin_S_A0047 paused after C755 and C757) following the C753-C755 refutation of $\mathrm{SF}_+^\infty \Longrightarrow D$; focus remaining parent work on un-sheared base-group logarithm versus complexity scaling for A0006. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [S40](Yin_S_A0040.md#stable-finiteness-on-permutation-modules) | Carries all-power stable-finiteness-preserving group extensions separated from direct projective-state and Sylvester-rank analysis on the original ring. |
| feedback | [S37](Yin_S_A0037.md#a-single-family-on-coset-spaces) | The coset inequalities for all subgroup pairs impose a joint condition on a single family of modular ranks. |
| feedback | [S33](Yin_S_A0033.md#quotients-and-the-scalar-pair) | In trying to keep the strict weight deficit of the incidence group one must exclude an existing one-sided inverse failure on a power. |

## Question and criterion

Let \(G\) satisfy stable finiteness over every prime field on every finite direct power.
This route classifies modular compressions of integral matrices across group extensions preserving \(\mathrm{SF}_+^\infty\), using either site-deletion action extensions ([C701](../claims/Yin_C_A0701_v1.md#decision-reviewed-finite-sets-of-sites), which tested whether [C704](../claims/Yin_C_A0704_v1.md#decision-reviewed-coset-comparisons) coset inequalities could follow from \(\mathrm{SF}_+^\infty\)) or retractive extensions with free or free-abelian kernels separated by augmentation-ideal powers across all direct powers ([C753](../claims/Yin_C_A0753_v1.md#decision-reviewed-stable-counterexample), [C754](../claims/Yin_C_A0754_v1.md#decision-reviewed-free-kernel), [C755](../claims/Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples)).
The latter mechanism settled \(\mathrm{SF}_+^\infty(G)\not\Longrightarrow D(G)\) and \(\mathrm{SF}_+^\infty(G)\not\Longrightarrow\mathrm{EF}^\infty(G)\) negatively, leaving quantitative logarithm-versus-complexity comparisons on the un-sheared base groups here and delegating post-counterexample \(\mathrm{EF}^\infty\) versus \(D^\infty\) tests to active child route [S48](Yin_S_A0048.md#route) (while all-modulus finite-presentation child route [S47](Yin_S_A0047.md#route) is paused).

## The size of the rank loss

A single inverse test on a suitable extension now gives the [coset comparisons in S37](Yin_S_A0037.md#a-test-using-integral-lifts).
For a group failing to admit the required rank, [C741](../claims/Yin_C_A0741_v1.md#decision-reviewed-strict-deficits) constructs a split extension with left-orderable kernel, finitely many extra generators and relations and the same stable finiteness tests on each power.
It has a deficient integral matrix congruent to the identity modulo the chosen prime.
Any strict width deficit for a factorization satisfying the [closed walk condition of C742](../claims/Yin_C_A0742_v1.md#decision-reviewed-walk-weights) suffices.
With weights one and width less than an eighth of the size, [C740](../claims/Yin_C_A0740_v1.md#decision-reviewed-explicit-pivot) gives a matrix of specified size and rank by two conjugations and a rank-one matrix over the lifted triangle group.
The reviews verify the [explicit rank estimate](../audits/reviews/Yin_R_A0691_v1.md#finding), the [passage to finite presentations](../audits/reviews/Yin_R_A0692_v1.md#finding) and the [support and subgroup tests](../audits/reviews/Yin_R_A0693_v1.md#finding).

For each prime \(p\), [C743](../claims/Yin_C_A0743_v1.md#decision-reviewed-diffuse-lifts) applies to the actual incidence matrix over the diffuse base \(G_p\).
The resulting finitely presented diffuse group \(W_p\) has such an integral matrix of rank at most seven tenths of its size.
Before C753, a positive answer to the proposed implication from stable finiteness would have forced some prime field algebra of a finite power of \(G_p\) to fail stable finiteness **despite being a domain with only trivial units**.
The field of that failure need not have characteristic \(p\).
[R694](../audits/reviews/Yin_R_A0694_v1.md#finding) includes the smaller subgroups supplied by the two factors, whose mixed-product stable finiteness was bypassed once [C753](../claims/Yin_C_A0753_v1.md#decision-reviewed-stable-counterexample)–[C755](../claims/Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples) modified the incidence kernel directly.

## Simultaneous moduli

The [graph product in S40](Yin_S_A0040.md#comparing-tests-on-one-ring-with-tests-on-powers) supplies an infinite family of commuting copies within one finite presentation for each finitely presented input.
[C745](../claims/Yin_C_A0745_v1.md#decision-reviewed-all-moduli) gives a single two-generated diffuse group covering every modulus, with rank fraction arbitrarily near zero and stable finiteness on all powers equivalent to the tests on all finite mixed products of the \(G_p\).
Every prescribed finite set of primes admits a finitely presented version.
The [review](../audits/reviews/Yin_R_A0696_v1.md#finding) checks exactly when the embedding also preserves the determinant and the integral rank assertions on powers.
While mixed-product stable finiteness remained open for the original \(G_p\), replacing them by the truncated hyperbolic free-kernel family of [C755](../claims/Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples) subsequently supplied unconditional mixed-product stable finiteness across all moduli in [S47](Yin_S_A0047.md#the-mixed-tests-with-new-inputs).

The [two kernels in S47](Yin_S_A0047.md#the-two-kernels-and-the-common-presentation) give a finite presentation for **one** group at all moduli.
[C750](../claims/Yin_C_A0750_v1.md#decision-reviewed-simultaneous-presentation) retains the exact all-power stable-finiteness equivalence on that single finitely presented group over every field of positive characteristic, which became unconditional upon inserting the [C755](../claims/Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples) inputs.
After inverting the characteristic, every subgroup of every finite power has vanishing negative \(K\)-groups, just the class of the unit freely generating degree zero, and only the scalar and group classes needed in degree one, as checked with its scope boundary in [R701](../audits/reviews/Yin_R_A0701_v1.md#finding).

## The counterexample on every power

The [free abelian kernel in C753](../claims/Yin_C_A0753_v1.md#decision-reviewed-stable-counterexample) changes the incidence group at the outset.
There are many more omitted words than middle columns, yet every omitted word and all its translates survive independently in a free abelian module.
The matrix quotient is residually finite.
The powers of the augmentation ideal separate the kernel, forcing stable finiteness with arbitrary stably finite coefficients.
The wreath product keeps this property and supplies a deficient inverse test in addition to the negative logarithm.
Both [R704](../audits/reviews/Yin_R_A0704_v1.md#finding) and [R705](../audits/reviews/Yin_R_A0705_v1.md#finding) check all the quantifiers for the **counterexample alternative of branch (2)** of [A0008](../tasks/Yin_T_A0008_v2.md#completion-criteria).

[C754](../claims/Yin_C_A0754_v1.md#decision-reviewed-free-kernel) and [R706](../audits/reviews/Yin_R_A0706_v1.md#finding) give the same separation with a finite presentation and no torsion.
A simultaneous elimination in a free group lets us retain the edge presentation and replace the lamps by the left-orderable kernel of C740.
The criterion of branch (2) is met in both scopes.
Single-group consequences of \(D\) and its permanence under direct products remain open in [S37](Yin_S_A0037.md#the-single-copy-after-the-counterexample), and the remaining Branch (2) converse question \(\mathrm{EF}^\infty(G)\stackrel{?}{\Longrightarrow}D^\infty(G)\) is tested on the un-enlarged negative-determinant base groups in [S48](Yin_S_A0048.md#the-free-kernel-and-the-labels) and parent route [S40](Yin_S_A0040.md#next-step-and-decision-conditions).

## Decision conditions

First compare the width in [C479](../claims/Yin_C_A0479_v1.md#factorization-over-the-group-algebra) with the actual regular logarithm on the group before the shear, as initiated in [the working regular-tree comparison](../drafts/Yin_D_A0096.md#the-regular-tree-comparison).
Test the fold of a graph with two copies of that group and edges identifying just the off-diagonal letters, together with the Vandermonde conjugate pencil removing the factor of two in [the working free-kernel retraction draft](../drafts/Yin_D_A0100.md#retractions-with-a-free-kernel), to determine whether the new diagonal differences give a sharper logarithm-to-complexity ratio.
In addition, [the working tensor-power domain calibration](../drafts/Yin_D_A0149.md#what-is-lost-if-one-only-requires-domains-in-all-powers) shows why having augmented domains with scalar units on all tensor powers does not by itself force two-by-two direct finiteness.

For A0006 the test is the dependence on input size, including the cost of the field degree, the shears and the number of distinct labels.
An integral logarithm which is negative but finite does not establish an individual failure of determinant class.
