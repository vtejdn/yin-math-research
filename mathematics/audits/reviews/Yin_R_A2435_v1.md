---
author: Yin
---

# Independent review of the logarithmic construction and Smith tails in C2463

## Finding

At 2026-12-29T21:44 UTC I independently checked the entire statement and argument of [C2463 v1, initial decision](../../claims/Yin_C_A2463_v1.md#decision-initial) for Yin.
I was a separate agent outside proof development and received the fixed proposal and its dependency locators without development discussion, author defenses or prior findings.
I read the proposal, the relevant mathematical inputs and the [A0002 contract](../../tasks/Yin_T_A0002_v2.md#contract) for the final equivalences.
I found the proof valid at the stated scope.

### Realization and cost

In [C2461](../../claims/Yin_C_A2461_v1.md#functionals-on-a-periodic-set) separation can be increased before choosing the three sites and the period.
Intersection of two site supports would place their quotient in the fixed finite set \(S_x^{-1}S_x\), so the increased separation suffices.
For a triple, the off-circuit columns already span the kernel on the finite witness, and the same functional kills every other periodic site.
For a pair, the lifted finite relation makes the two images proportional, while their survival in the further quotient by all other sites proves nonvanishing.
Only finitely many offsets are used.
The disjoint enlarged supports \(S_x^{-1}S_x F_0h^j\) in one class exclude a site column meeting two requests.
The site columns are themselves disjoint, so grouping the contracted columns as in the proof leaves the endpoint lines in direct sum.
Extending their representatives to a basis and killing the extension preserves that sum.

Each class therefore uses one summand of the circuit construction, even when its quotient has many coordinates.
Contracting the last circuit column tensored with \(V\) divides the direct sum by the joint image of \(V\).
The coordinate list there is dual to the combined rows under the bilinear pairing.
The extra map supplies the entire annihilator of the site span, so contraction on the row side gives precisely restriction to the independent sites.
This accounts for all contraction labels with a fixed first circuit.

The coefficient of \(e_{1,j}\) in \(w_j\) changes by the appropriate pair factor both on a bit change from zero to one and on a transfer by \(P\).
The two low bits of a triple start at zero, making its two weights independent of stage.
Eliminating the two auxiliary variables gives the sum relation even for repeated addends.
Distinct high bits separate the trees of equal occurrences, and alternating transfer slots separate incoming and outgoing values.
The recurrence gives \((Q+1)f\) while leaving \(e,f\) free.
The four retained vectors thus have the stated dual after reordering.
A fixed number of slots per digit suffices, which yields (2) also for the additional labels.

In coordinates starting with \(K\), the four determinants in (9) reduce up to common and column factors to \(1,Q,1,-1\).
Each column factor cancels.
After denominator clearing every nonzero order-\(l\) determinant has nonzero integral norm and each conjugate has modulus at most \(H^l\).
Thus (9) forces \(Q\le H^{2[k:\mathbb Q]l}\) regardless of location.
At \(Q=2\) it rules out six equal moduli in every embedding.

### Dispersion and local estimates

The last observation supplies the field-dependent step of [C2225](../../claims/Yin_C_A2225_v1.md#two-basis-choices-and-a-fixed-set-of-columns).
Tensoring a witness with a group element gives a nonzero finitely supported right annihilator of the tensor square.
Transposition preserves regular rank and [C1092](../../claims/Yin_C_A1092_v1.md#densities-of-finite-solutions-and-outputs) supplies a nonzero finitely supported right annihilator for \(x^\vee\).
In C2225 the conditional pair laws on active copies then have uniformly positive log variance on \([0,2]\), and switching maximal pairs to minimal ones gives the exponential separation from the minimum.
The convexity and tangent estimates use only that variance bound.
The two tangents together contribute \(4cn\) before division by \(2n\).
Finite ranks and zero patterns agree across embeddings, so the common regular rank lies in \((0,1)\) and the uniform average uses the same minors.
The [entropy bound](../../claims/Yin_C_A2168_v2.md#complementary-projections-and-the-torsion-free-third-moment-dpp-bound) and [upper limit (7)](../../claims/Yin_C_A2165_v2.md#minkowski-covolumes-zero-atom-cancellation-and-l1-diagonal-convergence) used there apply to \(G^2,X\) without the excluded-field hypothesis.

At \(Q=q^2\) the sum of the two valuation differences is \(2a v_{\mathfrak p}(p)=2b\).
Taking the higher-valuation basis of the indicated exchange gives an inverse coordinate of valuation at most \(-b\).
Normalization gives a vector nonzero modulo the uniformizer whose image is divisible by \(\pi^b\).
Inclusion of full primitive rows upon restriction suffices for this relation, with no surjectivity requirement.
Disjoint copies give independent reductions, and in Smith coordinates exactly the exponents at least \(b\) allow a free residue coordinate.
This applies to the sampled square and to each primitive restriction using the two orientations.
The two primitive determinant valuations add above the minimum by the unit maximal minors in [C2225](../../claims/Yin_C_A2225_v1.md#primitive-lattices-and-lost-dimensions).

For \(Q=u^2\) the product of the two inverse absolute ratios is \(u^{-2}\).
Taking the smaller-determinant basis of the resulting exchange gives a coordinate of modulus at least \(u\).
The normalized vectors on disjoint successful copies form an orthonormal family.
Their images are the columns at distinct replacement labels multiplied by scalars of modulus at most \(1/u\).
Consequently the norm on the whole span is at most \(1/u\) for the orthonormal restriction and \(\|X\|_1/u\) for the sampled convolution, giving the singular value counts.

### Simultaneity and the test for A0002

First exits along powers of the period and tests of the finitely many prefactors cost \(O(n\delta_F\log w)\) anchors altogether.
The resulting packing has at least \(c_1n/(\log w)^2\) blocks in either orientation.
For the [conditional basis estimate](../../claims/Yin_C_A2225_v1.md#a-uniform-conditional-probability) the complete rows give an identity on the required basis, and the sum of absolute minors is at most \(2^{|B|}H^{[k:\mathbb Q]l}\).
Thus the probability bound is polynomial in \(1/w\) uniformly up to and including \(t=0,2\).
Conditioning on previously revealed disjoint blocks preserves this lower bound by averaging.
The exponential moment estimate absorbs the packing loss by increasing \(C\).
For \(\epsilon<1/(4C)\), \(nw^{-C}\ge n^{3/4}\) throughout the range, so the union over both orientations, scales and primes above each \(p\) has error at most \(e^{-\sqrt n}\) eventually.
The stronger exponential rate in \(n\) applies to fixed finite sets of prime powers.

Localization preserves the order of the integer Smith valuations, so the last \(\lceil cn B^{-C}\rceil\) indices work simultaneously for all prime powers up to \(B\).
Each power of \(p\) up to \(B\) contributes at most one to the factorial valuation difference, so every \(\binom Bi\) divides the least common multiple in (6).
The resulting lower bound proportional to \(B\) for each of those logarithms gives (7) after raising to \(C+1\), while determinant divisibility and the column norm bound control the first moment.
The witness forces the group to be infinite, so \(n\to\infty\) and \(\delta_F\to0\) give \(B_F\to\infty\) along every sequence.
Without zero divisors the full column rank makes the primitive row lattice the entire coordinate lattice.
Conversely [C96](../../claims/Yin_C_A0096_v1.md#an-integral-annihilator-on-a-direct-power) supplies a signed witness after finite generation and a finite direct power, preserving torsion-freeness and amenability.
For that witness the event in (7) eventually has probability greater than one half under both laws, forcing divergence of every median for the single moment \(C+1\).

### Sources and limits

I found no missing substantive source in the new argument.
I checked the cited project inputs at their uses and did not re-audit their entire dependency chains or original external proofs.
This review establishes the conditional results and equivalences only.
It gives neither a rank loss for the full rectangular matrix nor a decision of A0002.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2463 v1 statement](../../claims/Yin_C_A2463_v1.md#statement) | All hypotheses, logarithmic location and cost, dispersion, simultaneous tails, integer consequences and the two median tests. |
| [Finding](#finding) | [C2463 v1 argument](../../claims/Yin_C_A2463_v1.md#argument) | Whole proof including both orientations, rates, uniformity and all declared interfaces. |
| [Finding](#finding) | [C2461 v1](../../claims/Yin_C_A2461_v1.md#decision-reviewed-tensor-square) | Periodic witnesses, tensor duality, circuit length and weighted relations. |
| [Finding](#finding) | [C2225 v1](../../claims/Yin_C_A2225_v1.md#decision-reviewed-minor-dispersion) | Transposition, dispersion and logarithmic determinant with the field step replaced, conditional probabilities and primitive lattices. |
| [Finding](#finding) | [C96 v1](../../claims/Yin_C_A0096_v1.md#decision-alternating-coefficients) | Signed witness in a finite direct power. |
