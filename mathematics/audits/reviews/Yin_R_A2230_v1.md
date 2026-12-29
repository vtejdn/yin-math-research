---
author: Yin
---

# Independent review of rank estimates from finite orders of amalgamated freeness

## Finding

At 2026-12-29T06:03 UTC I independently checked the entire statement and argument of [C2263 v1, initial decision](../../claims/Yin_C_A2263_v1.md#decision-initial) for Yin.
I worked in a separate context, took no part in development and received the fixed proposal and its necessary mathematical inputs without prior findings, development discussion or author defenses.
The proof passes at the stated scope, with one projection from each algebra in the meet assertion and finite matrix expressions in the applications.

### The injective comparison

The bounded positive Grams in the free model meet the hypotheses of [C1613 (4)](../../claims/Yin_C_A1613_v1.md#the-easy-direction-and-the-common-metric).
Pairing with elements of \(B\) identifies the individual expectations in the two models.
Conjugating the resolvents by \(C^{1/2}\) thus gives \(E(R_i^{-1})=1\) even for a noncentral base.
The sum identity gives \(\sum_i(1-D_i)=1-d\), and \(\mathrm t(d)\) is the trace of the free resolvent multiplied by \(s\), which tends to the free nullity.

Pairing two reduced words uses at most \(2L\) letters.
Each common initial index gives a centered contribution of zero and an expectation that can be absorbed into the shorter product by bimodularity.
Unequal words therefore give orthogonal subspaces.
For each allowed extension the two adjacent subspaces together reduce \(M_i\), and the compression to the shorter one is expectation.
The projection of \(P\) onto their sum is killed by \(R_i-D_i\).
In (4) the inverse square root preserves the norm of the shorter component by compression, and the pairing equals its squared norm, so the estimate also holds for a zero component.

Each extended word occurs once in the layer sum.
Omitting the initial index changes the weight \(1-d\) to \(D_{w_1}-d\).
All layer projections commute with left multiplication by \(d^{1/2}\), so the total subtracted error through any layer is at most \(\mathrm t(dP)\le\mathrm t(d)\).
The empty component pairs with \(1\) to give \(\nu\), since the invertible input change preserves nullity.
Thus each of the \(L+1\) weights is at least \(\nu^2/n-\mathrm t(d)\), while their sum is at most \(\nu\).
Taking the limit gives the injective bound, including \(\nu=0\), without passing to a limit of the projections \(P\).

### The two rank losses

The [projection identity of C7 v13](../../claims/Yin_C_A0007_v13.md#free-vertex-projections-with-a-common-kernel-of-full-expected-support) holds over an arbitrary tracial base.
In its [two-row argument](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel), adjoining \(1-W\) to the common kernel gives full expected support.
Grouping the first \(m-1\) free algebras preserves freeness against the last by reduced word expansion and separate normality.
In the \(W\)-corner the common kernel of the first \(m-1\) rows contains \(\hat p\), hence has full expected support there.
This justifies the induction in (5).

Write \(u=\sum_i\mathrm t(Q_i)\) and let \(r_1,r_2\) be the diagonal ranks.
Projection of the closed range to the second output block gives \(r_1+r_2\le\operatorname{rk} Z\le u+r_2\) in each model, allowing a dense image.
The free rank is \(u+\mathrm t(1-W)\) by (5), forcing free injectivity on the second diagonal and giving the sign in (2).
The first loss \(u-r_1\) equals the nullity of summation on the individual support spaces because the closure of its image is the range of their join.
Eliminating the last variable has bounded inverse on the resulting kernel, which vanishes in the free model by (5).
Corner restriction and matrix amplification preserve the centered word tests, so the two injective estimates apply with masses \((m-1)\mathrm t(W)\) and \(\mathrm t(1-W)\), omitting zero corners.
Complementary measurements give the meet assertion.
Among nonempty alternating products through length \(2L\) in the dihedral example, even lengths give nontrivial rotations and odd lengths give reflections, also when \(L=1\).
The finite invariant line has normalized dimension \(1/(2L+2)\), whereas the infinite regular representation has no invariant vector, proving sharp order for the general bound.

### Coordinate images and group matrices

The difference of the two nullity excesses costs at most the length of their common interval.
The [C158 v2 graph equations](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) use only the relative inverse and support identities here.
The first equation selects the initial support, and the second forces the image to equal the projection of the input onto the final support.
Over the affiliated ring the terminal output module is the image of \(Dp\), whose left support measures the closure of the bounded coordinate image even when it is not closed.

Every nonempty alternating product of at most \(2L\) nonzero powers has zero trace under the relation hypothesis.
Separate normality extends this test to centered bounded functions of the two Haar generators.
Factoring each coefficient through its rank costs one vector of that rank for each letter except the last, with no cost for constants.
The split final equation adds \(b\) coordinates.
The \(a\) input coordinates determine all witnesses uniquely by bounded linear maps, so the kernel itself retains the signed estimate (3).
For [C2261 part 1](../../claims/Yin_C_A2261_v1.md#a-sequence-of-generating-pairs), \(2\lfloor m_j/8\rfloor\le m_j/4\) covers arbitrary exponents whenever the chosen \(L\) is positive.

### Sources and limits

The four declared inputs cover the substantive citations used here.
I checked their indicated interfaces and found no missing source for this argument.
I did not re-audit their upstream proofs or external sources, assess novelty or review completion of a Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2263_v1.md#statement) | All hypotheses and conclusions of (2) and (3), sharp order, meets, coordinate images and affiliated expressions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2263_v1.md#argument) | Whole proof including layer estimates, both rank losses, sharpness and applications. |
| [Finding](#finding) | [C1613](../../claims/Yin_C_A1613_v1.md#decision-reviewed-free-thresholds) | Common metric (4), bounds and trace convention. |
| [Finding](#finding) | [C7 v13](../../claims/Yin_C_A0007_v13.md#decision-vertex-graph-ranks) | Identities (3) and (4) for free projections and rows over the common base. |
| [Finding](#finding) | [C158 v2](../../claims/Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Relative inverse graph equations and support of the coordinate image. |
| [Finding](#finding) | [C2261](../../claims/Yin_C_A2261_v1.md#decision-reviewed-free-restrictions) | Part 1 for products of unrestricted powers only. |
