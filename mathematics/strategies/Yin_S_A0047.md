---
author: Yin
---

# Finite presentations preserving rank restrictions and stability on powers

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0005_v1](../tasks/Yin_T_A0005_v1.md#contract) | Preserve the bound from finite subgroups, the actual denominator and the information on the classes of projectives. |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Decide which hypotheses on products suffice for integrality to pass to the new groups and their direct powers. |
| [Yin_T_A0003_v3](../tasks/Yin_T_A0003_v3.md#contract) | Compare intersection with the division closure and intersection with the regular closure in a group with infinite nontrivial conjugacy classes. |
| [Yin_T_A0008_v2](../tasks/Yin_T_A0008_v2.md#contract) | Keep the stable finiteness tests while realizing all deficient congruences in one finite presentation. |

## Route

| Field | Value |
| --- | --- |
| parent | [Yin_S_A0046](Yin_S_A0046.md#simultaneous-moduli) |
| disposition | paused |
| priority | Paused under Yin_S_A0046 (with no subroutes) after C746, C749, C750, C755, and C757 delivered denominator-preserving and all-modulus stably finite presentations; curtail incremental weakenings of negative $K$-group generator lists and reopen only for single-factor reduction ($L_0 = \varnothing$ in C749) or a concrete mixed-product separator. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [S46](Yin_S_A0046.md#simultaneous-moduli) | The construction on 16 December 2026 gives the deficient congruences in a countable restricted product and preserves the mixed tests in a two-generator group. |
| predecessor | [S32](Yin_S_A0032.md#mechanism) | The earlier simultaneous positive examples use the recursive selection of a quotient and a separate proof for the finite presentation. |
| feedback | [S36](Yin_S_A0036.md#testing-the-intersection-at-each-incidence) | Compare induction from finite subgroups through the intermediate graph localizations. |
| feedback | [S13](Yin_S_A0013.md#route) | Analyze which part of complete deletion can be recovered in the original group by intersecting with its affiliated algebra. |
| feedback | [S37](Yin_S_A0037.md#route) | The hypothesis on every mixed product is stronger than the hypothesis on each of the factors. |

## Question and criterion

Let \(D\) have a finite series of free quotients and take a homomorphism \(\theta:A\rightarrow G\) from a subgroup \(A\le D\).
In the HNN extension identifying \(a\) with \(a\theta(a)\) inside \(D\times G\), killing \(G\) gives a quotient obtained by adjoining a letter centralizing \(A\).
The translation of the original copy of \(G\) to each vertex of the quotient tree is common to the analytic and the modular problems.
For analytic ranks use the free product of the vertex stabilizers.
For stable finiteness take the restricted direct product of the same stabilizers and retain the effect of the letter on the coordinates.
The quotient map need not split.
A lifting calculation must cover, in particular, every factor on which no coordinate was selected.

## The comparison on the original subgroup

For a countable group \(G\), [C746](../claims/Yin_C_A0746_v1.md#decision-reviewed-embedding) embeds \(G\) in a finitely generated group \(P\), finitely presented in the recursive case, with
\[
             d(P)=d(G),\qquad \ell(P)=\ell(G),\qquad
             E_P\cap U_K=E_G\cap U_K\qquad(K\le G).
\]
Here \(d\) is the denominator of the group of nullities, \(\ell\) the least common multiple of orders of finite subgroups, \(U_H=L^0(\mathcal N(H))\) the affiliated \(*\)-algebra, and \(E_H\subseteq U_H\) the rank closure of the \(*\)-regular closure of \(\mathbb CH\).
A conjugation between subgroups of \(G\) is already realized there.
At finite denominator one copy of \(K_0(R_G)\) surjects onto \(K_0(R_P)\).
The [independent review](../audits/reviews/Yin_R_A0697_v1.md#finding) also verifies the order hypotheses, the quotient by the free product of the vertex groups and the passage to a single matrix ring over a division ring in the final group.
For [S13](Yin_S_A0013.md#testing-the-smaller-division-closure) the remaining issue is descent from this matrix ring.

## Mixed products and changes of the coefficient group

When the hypotheses are on all mixed products with repetitions, [C749](../claims/Yin_C_A0749_v1.md#decision-reviewed-mixed-ranks) permits graph products, subgroups, directed unions and extensions with free quotient, iterated in arbitrary order.
Fix the other direct factor \(Y\).
To compare filtrations include uncountably many commuting copies of each initial group in the smaller group.
The input projection leaves all but countably many positions unused.
Each competing regular expression requires only finitely many positions, so one can move them into the smaller group while fixing the input.
This works without any denominator bound.

When the original products with \(Y\) have a common finite denominator, the central block projections of the regular ring of the enlarged product are supported on \(Y\).
A single finite list of coordinates suffices for all their matrix units.
The [projective comparison](Yin_S_A0036.md#finite-products-inside-the-enlarged-group) applies to any embedding of that finite product in a group from the resulting class.
The [independent review](../audits/reviews/Yin_R_A0700_v1.md#finding) also covers the choice of a two-generated group, finitely presented for recursive inputs, realizing the least common multiple on every extra factor \(Y\).
It does not reduce a mixed product hypothesis to separate hypotheses on its factors.

## Lifting an invertible block

On each ordered tuple of sites, the first nonzero restriction of a matrix uses a finite number of rows and columns over the stabilizer.
The [calculation in C748](../claims/Yin_C_A0748_v1.md#decision-reviewed-tuple-tests) lifts a whole matrix ring over a nonempty tuple in a single copy.
An empty tuple in some coordinate of a product requires further control.
It suffices to realize multiples of classes in \(K_1\) by actual invertible matrices in the indicated corner and lift the remaining elementary matrices.
Independent choices of lifts for group elements then suffice.

For a quotient with a finite series of free quotients, [C747](../claims/Yin_C_A0747_v1.md#decision-reviewed-relative-assembly) supplies the indicated generators in positive characteristic when the negative \(K\)-groups of the coefficient rings vanish rationally.
On all powers, the vanishing is necessary for **that generator list**, by a free abelian retract from the factors with empty tuples.
The reviews of [the relative computation](../audits/reviews/Yin_R_A0698_v1.md#finding) and [the matrix lifts](../audits/reviews/Yin_R_A0699_v1.md#finding) distinguish this equivalence from any possible necessity for stable finiteness.
In the one-copy result no vanishing assumption on the input group algebras occurs.

## The two kernels and the common presentation

The [construction in C750](../claims/Yin_C_A0750_v1.md#decision-reviewed-simultaneous-presentation) uses the quotient by commutators between different site groups in the first HNN step.
Membership in the relevant coset can be decided by the free basis of the exponent kernel, with no word problem decision in the given group.
The new group is therefore recursively presented when the original input is, and the negative algebraic \(K\)-groups remain rationally zero on all powers if they were so initially.
Now the second HNN step can use the free product kernel, retaining the stable finiteness tests and giving finite presentation.
This construction also retains the mixed denominator tests in C749.
The [independent review](../audits/reviews/Yin_R_A0701_v1.md#finding) includes the verification of the negative hypothesis over every field of positive characteristic for the particular inputs from [S46](Yin_S_A0046.md#simultaneous-moduli).

## The mixed tests with new inputs

[C755](../claims/Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples) and [R707](../audits/reviews/Yin_R_A0707_v1.md#finding) give **unconditional** stable finiteness of every mixed product for a new family, using a free kernel and a residually finite quotient.
The [first embedding in C750](../claims/Yin_C_A0750_v1.md#statement) now gives a single finitely presented diffuse group with stable finiteness of all its powers over every field.
Its regular rank fractions for matrices congruent to the identity approach zero at every modulus.
The absence of division ring embeddings in each positive characteristic persists inside this group.
For the complex rank question, the embedding still requires the separate tests on mixed products.
The controlled sign and the integral congruences do not supply a nonintegral complex rank.

## Keeping a central element during the two embeddings

It suffices in [C757 (5)](../claims/Yin_C_A0757_v1.md#keeping-the-center-through-both-hnn-extensions) to enlarge the edge group by the central cyclic subgroup.
The matrix stability theorem applies to the quotient by that subgroup after each step.
Taking the unmodified HNN quotient on this bottom group leaves its assembly hypothesis intact.
This is why the two steps can be iterated in a single presentation even though the relations are being imposed at infinitely many different primes.
The character comparison in [S48](Yin_S_A0048.md#a-common-word-and-the-product-question) retains the distinction between that quotient and all the finite cyclic extensions of it.

## Pause reason and reconsideration conditions

This subroute has no subroutes and is paused after [C746](../claims/Yin_C_A0746_v1.md#decision-reviewed-embedding), [C749](../claims/Yin_C_A0749_v1.md#decision-reviewed-mixed-ranks), [C750](../claims/Yin_C_A0750_v1.md#decision-reviewed-simultaneous-presentation), [C755](../claims/Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples), and [C757](../claims/Yin_C_A0757_v1.md#decision-reviewed-universal-center) completed all denominator-preserving and all-modulus stably finite finite-presentation embeddings required for [A0008](../tasks/Yin_T_A0008_v2.md#contract), [A0005](../tasks/Yin_T_A0005_v1.md#contract), [A0001](../tasks/Yin_T_A0001_v1.md#contract), and [A0003](../tasks/Yin_T_A0003_v3.md#contract).
Further technical refinements to the negative algebraic \(K\)-group vanishing and \(K_1\)-generator lists of [C747](../claims/Yin_C_A0747_v1.md#decision-reviewed-relative-assembly) and [C748](../claims/Yin_C_A0748_v1.md#decision-reviewed-tuple-tests) are curtailed to avoid diminishing returns, while active post-counterexample evaluation and central-quotient tests continue in sibling route [S48](Yin_S_A0048.md#route).
The remaining mathematical obligations are deciding when a single direct factor \(G\) suffices in place of \(G^{(\aleph_0)}\) (\(L_0=\varnothing\) in [C749](../claims/Yin_C_A0749_v1.md#statement)) and settling mixed-product stable finiteness of the original [C743](../claims/Yin_C_A0743_v1.md#statement) bases if needed independently of [C755](../claims/Yin_C_A0755_v1.md#statement).
Reopen this subroute only when a concrete direct-product permanence or rank-denominator candidate requires testing \(L_0=\varnothing\) in C749 or lifting right-invertible matrices without rational negative \(K\)-group vanishing.
