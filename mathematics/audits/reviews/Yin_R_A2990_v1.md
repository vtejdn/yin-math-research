---
author: Yin
---

# Independent review of the site growth criterion in C2997

## Finding

At 2027-01-02T01:36 UTC an isolated agent for Yin reviewed the complete [statement](../../claims/Yin_C_A2997_v1.md#statement) and [argument](../../claims/Yin_C_A2997_v1.md#argument) of C2997 v1, including the example.
The reviewer had no part in developing the proof and used the fixed mathematical inputs and applicable rules without prior assessments, reviews, development discussion or author defenses.
I find the argument valid with the stated uniformity.
I checked the cited results at their uses, treating the upstream Claims as inputs.
I found no missing source for a substantive step in this argument and did not re-audit the entire upstream chain or external originals.
The result gives a restricted lower bound under the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), leaving the general and torsion-free questions open.

### The two restrictions

By the [coordinate argument](../../claims/Yin_C_A2985_v1.md#which-coordinates-can-mix), a contribution between different stabilizers is central even without the extra vanishing assumption there.
Central inputs stay central under a base automorphism, and applying its inverse gives equality of the sets of stabilizers carrying noncentral values.
Infinite orbit means infinite stabilizer index, so restriction of this record to infinite orbits is equivariant and preserves the product inclusion and inversion law.
In particular \(K\) has empty record, and multiplying a ratio on either side by \(K\) introduces no exceptional stabilizer.
The double cosets \(K g_i g_j^{-1}K\) cover the Fourier support even for operator coefficients, by subgroup bimodularity or bounded approximation.

With \(N\le s\) exceptional stabilizers, every exceptional orbit has size greater than \(2s^2\ge2N^2\).
Thus [C2983](../../claims/Yin_C_A2983_v1.md#how-to-choose-the-word) gives length at most \(144s^4\), including the empty case.
Its [cut comparison](../../claims/Yin_C_A2983_v1.md#two-cuts-and-the-kernel) uses nonzero cuts, but the equal kernels give injectivity once the restriction is injective.
The affine change \(t\mapsto 2^{-l'}t-2d\) preserves the bounds uniformly after allowing a bounded initial interval.

For either subgroup containing \(K\), exactly the pairs in a common right coset survive.
In the [block construction](../../claims/Yin_C_A2995_v1.md#keeping-the-centers-on-the-sites-with-infinitely-many-conjugate-stabilizers), right multiplication by the inverse representative preserves each block Gram without moving a coefficient past a label.
Padding and merging act on the tuple by fixed equivariant operations, bounding the orbit size by the original size and the successive widths by \(mw,m^2w\).
The diagonal \(E_K P\) is unchanged because distinct remaining functions on infinite orbits represent distinct right \(K\)-cosets.
First-stage positions are original ratios, so outside the tested sites their values are central and remain central in every further ratio.
The second restriction therefore gives exactly \(Y=P_\Pi\) with central positions \(q_i\).
Both invariant subgroup compressions preserve the quadratic inequality by summing it over cosets and applying Cauchy–Schwarz.

### Central positions

For each unit vector some inverse translate of \(E_KY\) in the average has form at least \(\beta\).
If the initial form is \(x\le1\), the [inverse estimate](../../claims/Yin_C_A2980_v2.md#the-induction-and-its-first-step) bounds that translate by \(e^{2d}x^{2^{-l}}\), giving (4).
The finite tuple orbit admits return paths of length at most \(b_*-1\) since the inverse generators act by permutations and a shortest path has no repeated vertex.
Avoiding every possible correction in advance costs at most \(b_*m s^2\) left cosets of infinite-index stabilizers.
The [inverse word bound](../../claims/Yin_C_A2983_v1.md#an-inverse-word-avoiding-finitely-many-cosets) with zero reciprocal-index sum gives the asserted length before correction.
Left correction then fixes the tuple while keeping the translated supports disjoint.

Different permutations in the determinant differ on a row whose translated support is disjoint from all others.
The entries generate a finitely generated torsion-free abelian subgroup, so the [Laurent polynomial estimate](../../claims/Yin_C_A2037_v1.md#uniform-bounds-on-the-abelian-fractions) applies to at most \(r_0!\) distinct terms with unit coefficients.
Since \(\|M\|\le r_0\), a singular value at most \(\delta\) forces absolute determinant at most \(r_0^{r_0-1}\delta\) on the torus, giving [C2995 (5)](../../claims/Yin_C_A2995_v1.md#rows-over-the-center-of-the-base).
One position gives a unitary, also covering empty support.

For \(A_c=\sum_i D_i q_i\), row \(j\) of \((M\otimes I_{w_0})V\) equals \((h_j A_c)^*Q\) in precisely that order.
The inverse step on the range of \(Q\) thus gives \(\|(h_j A_c)^*Q\|_2^2\le e^{2d-2^{-l_0}t}\tau Q\) with the summed trace divided by \(k\).
Also \(V^*V=Q(E_KY)Q\) lies between \(\beta_*Q\) and \(Q\).
The lower singular projection on the output space of \(V\) costs at most \(w_0 A_0\delta^\nu/k\) by this contraction bound.
The complementary cost is at most \(\delta^{-2}\|(M\otimes I_{w_0})V\|_2^2\).
The specified cut leaves rates \(\nu 2^{-l_0}/4\) and \(2^{-l_0}/2\), both uniformly positive.

### Simultaneous probabilities and moment orders

One part gives \(P=Y\).
Otherwise each ratio across parts has a tested noncentral site, so \(1\le D\le s\).
The union of the conjugacy orbits has at most \(2s^3\) members, giving the factorial index bound for its permutation kernel \(\Lambda\).
For a real site bound \(s\) one may take \(b=\lfloor 2s^3\rfloor!\).
In the finite quotient a common left correction of length at most \(b-1\) sends the largest chosen class to the identity and preserves distinct images of the site.
Conditioning on the other choices gives \(g=u h z\) with \(z\in\Lambda\).
For two choices \(h_1,h_2\), equality of the images of \(zv\) requires \(h_2^{-1}h_1\in\Gamma_{zv}=\Gamma_v\), hence the same choice.
Left multiplication by \(u\) is injective.
With at least \(|M_jv|/b\) equally likely choices this bounds each point probability by \(b/|M_jv|\).
Any possible prescribed ratio image has at most \(s\) support sites, giving the union bound \(sb/\min_v|M_jv|\) under the original distribution.
The choice \(j=\lfloor n/D\rfloor-b+1\) ensures length at most \(n\) and \(j\ge n/(2s)\) for all sufficiently large \(n\) uniformly.

For every distinct pair, including pairs in the same part, the ratio has nonempty support of size at most \(s\) on infinite orbits.
In the [forest estimate](../../claims/Yin_C_A2982_v1.md#counting-a-high-moment) the full support determines each translate, and discrete length keeps every level set in that support.
Thus the [moment calculation](../../claims/Yin_C_A2985_v1.md#uniformity-in-the-lamp-entries) gives exponent \(1/(8s)\) independently of the extra action.
The threshold \(1/(4m^2)\) is no larger than the one for \(m'\).
In [C2996](../../claims/Yin_C_A2996_v1.md#consequences-for-logarithmic-tails) only cross-part probabilities enter the terminal step and \(h=m'-|\Pi|+1\le m-1\).
Hence \(\lambda/(8sh)>1\) in the power case and order \(q+1\) for \(Y\) suffices for order \(q\) for \(P\).
Exponential growth gives a stretched exponential tail by the same comparison.

### Original forms and example

The [common kernel](../../claims/Yin_C_A2987_v1.md#filling-the-common-kernel) is invariant by trace equality and supported over \(K\) by square summability.
Appending \(Qg_1\) for this kernel projection and applying the [invariant normalization](../../claims/Yin_C_A2987_v1.md#a-positive-lower-bound-after-normalization) preserve the positions and give width \(w+k\), average \(1/(m b_0)\) and length at most \(b_0-1\), with \(b_0\) bounded by the tuple orbit factorial.
The normalized gap for the diagonal and the moments just obtained meet [C2986 (3)–(4)](../../claims/Yin_C_A2986_v1.md#changing-the-normalizing-form), so [C2987's loss formula](../../claims/Yin_C_A2987_v1.md#the-loss-and-the-original-size) gives \(0\le D_0\le-\tau\log P\) even if both original logarithms diverge.
For integral squares \(2\mathcal P_G(A)=\mathcal P_K(E_KX)-kD_0\) uses the summed trace and omits zero.
With \(K=J\) sofic the [integral estimate](../../claims/Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) applies to \(E_KX\), and nonzero inputs have \(m\le\|A\|_{\ell^1}\).
The zero input contributes zero.
In the injective scaled identity, normalization preserves the initial projections of each factor and hence the polar loss by [C2980 v2](../../claims/Yin_C_A2980_v2.md#applying-the-estimate-to-7).
Integrability gives \(t p_P(t)\le2\int_{t/2}^t p_P(u)\,du\to0\), so (7a) there forces \(\eta=d\), excluding equal initial projections and square factors for \(d>0\).

In the example the coordinate at zero in the shift quotient detects infinite index of \(aHa^{-1}\) in \(H\).
The shift coordinate separates \(a^{-j}H\), and \(a^j b^{-1}a^{-j}\in H\) gives the claimed \(n+1\) images.
Successive strict inclusions yield infinitely many conjugates, while freeness gives \(2^n\) images on every regular site.
The integer shear preserves finite support, commutes with shifts and has inverse subtraction.
It sends a regular site's integer component into a coset with different stabilizer, violating [C2985 (1)](../../claims/Yin_C_A2985_v1.md#permutation-actions-and-an-additional-group-of-automorphisms).
For a single lamp at \(H\) the stabilizer is \(H\).
Conjugation by \(a\) violates [C2984 (1)](../../claims/Yin_C_A2984_v1.md#a-condition-on-the-pointwise-stabilizers), and conjugation by \(a^{-1}\) gives indices \(1,\infty\) in [C2980 v2 (1)](../../claims/Yin_C_A2980_v2.md#two-tests-on-the-ratios).
The example separates the action hypotheses while retaining the quadratic inequality as a condition on the input.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2997 v1 statement](../../claims/Yin_C_A2997_v1.md#statement) | All hypotheses, uniform bounds, original forms and scaled identity. |
| [Finding](#finding) | [C2997 v1 argument](../../claims/Yin_C_A2997_v1.md#argument) | Complete proof including the action example and applicability of the cited inputs. |
