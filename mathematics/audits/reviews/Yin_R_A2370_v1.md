---
author: Yin
---

# Rational extreme subspaces and the rank of a reduced tracial graph

## Finding

At 2026-12-29T17:58 UTC I found the full statement and argument of [C2400 v1](../../claims/Yin_C_A2400_v1.md#statement) correct.
I performed the initial independent review for Yin in an isolated agent context, with no role in proof development.
I read the fixed Claim, the A0009 v6 contract and the mathematical inputs below without prior findings on C2400, development discussion or author defenses.
The reviewed working file has Git blob `28e969f547e60ded1677cc4c2db1e952b26b8ec8`.
The contract, earlier Claims and The26b source unit match commit `4f36616ac67c5976d0b42fc630ab04d4a40fff62`.
This verifies the tracial rank comparison for the stated graph data only.
The reconstruction and recognition requirements of A0009 v6 remain outside this finding.

### Common choices

In the finite problem the number of costs and the number of occurrences in each are finite.
For each payoff the join and meet procedure uses two independent draws of its entire tuple, so it preserves agreement of the occurrence marginals without requiring independence inside the tuple.
The increase in the marginal second moment bounds the probability of incomparability from above, since both excess dimensions over the intersection are then positive integers.
These probabilities are summable.
Along a common subsequence of convergent dimension masses, the conditional collision probability at each dimension of positive limiting mass tends to one.
For conditional atom masses \(p_j\), the inequality \(\sum_j p_j^2\le\max_j p_j\) gives concentration on a single atom.
The selected atoms must eventually form a chain, since any incomparable pair would have product mass bounded away from zero.
Moving the rest identically in all occurrences costs at most twice the payoff bound times the sum of the exceptional marginal masses.
On the resulting finite chains, moving equal positive masses from two incomparable atoms to their meet and join preserves each marginal and strictly increases the secondary moment by the same dimension identity.
On a chain of joint outcomes all lower coordinate events are nested, so their joint probabilities are exactly those of the increasing quantiles.
One uniform variable therefore suffices across all costs, including repeated occurrences, and the truncation error tends to zero.

### Algebraic representation and descent

The minors only use spanning columns of the projections.
After collecting every use of a slot in the same monomial vector, all tests are multilinear across distinct slots.
In the partition by dimension, intersections of different spaces of the current dimension are null for the remaining measure.
This gives countability and the conditional nullity of every proper subspace.
For a nonzero restriction of a multilinear test, contraction against suitable basis vectors gives a nonzero functional in the first slot.
Induction and product integration of the zero-set indicator then give nullity on the full product of parts.
Absolute continuity transfers these conclusions, including the denominator tests, to the actual law even if some products of parts receive zero mass.

Only countably many constants and exceptional sets are needed for the representatives over \(K\).
A left inverse to each basis matrix over \(K\) converts any dependence of the representative coordinates into a functional vanishing on the whole part space, forcing that dependence to be trivial.
Separate tensor factors preserve \(K\)-linear independence of the resulting products, even at repeated types.
For the domain argument the algebra of the finitely many second coefficients remains nonzero after inverting the chosen product.
Its residue at a maximal ideal is \(K\) by The26b U002 and algebraic closedness.
Specialization thus keeps both tensors nonzero by independence in the first factor, and their product survives there.
Tensoring the inclusion of the localized coefficient algebra into \(\Omega\) over a field preserves injectivity.

After extending the representative tuple and \(\xi_i\) to transcendence bases over the countable field, both remaining bases have cardinality \(|\mathbb C|\).
Matching them gives an isomorphism which extends to the algebraic closures.
Indeed, a maximal extension can have no missing algebraic element, since one can choose a root of its transported minimal polynomial, and the algebraically closed image then exhausts the target.
Applying each resulting automorphism in its slot preserves all ranks, even if it fails to preserve orthogonality.
The image sum preserves joins and sends a meet inside the intersection, so the negative image costs are supermodular for \(\lambda_a\ge0\), while the unary terms are modular for either sign.
Rounding now gives an upper bound by deterministic choices over \(\Omega\).
There are finitely many dimension patterns, and taking a sum with another maximizer proves that a maximizer of largest total input dimension contains every maximizer.
Its echelon entries are fixed under the typewise automorphisms over \(K(\xi_i)\).
In characteristic zero a nontrivial algebraic conjugate or a translation of a transcendence basis element moves any element outside the base field.
This gives descent to \(K(\xi_i)\), with the slot tuples jointly independent in the tensor field.
Conversely each complex rational family has its generic dimensions almost everywhere.
The same fixed field argument on normalized coprime coefficients descends both complex rational extremes to \(k\), since the real weights only compare unchanged integer dimensions.

The two small perturbations select the respective extremes among finitely many rational pairs of objective and total dimension.
The resulting bounds apply to every measurable maximizer, since equality of values with the rational problem also holds for the perturbed weights.
Supermodularity preserves optimality on taking the sum with the greatest rational optimizer or the intersection with the least.
Measurable elimination and vanishing of the nonnegative dimension differences give the required inclusions almost everywhere.

### Changes of variables and the singular example

The inverse slot changes preserve the product of the marginals, hence preserve absolute continuity of the transformed joint laws.
In original coordinates \(L_h\) sends the index \(gr\) to \(grh^{-1}\) and the argument \(r^{-1}t\) to \((rh^{-1})^{-1}t\).
This reindexes each slot average even for noncommuting changes.
The rational averages use the corresponding field automorphisms.
On a lifted family \(Y_{e,g}(t)=V_e(gt)\), the inverse change cancels \(r\) in each term, giving the original value.
Both enlarged extremes are fixed by these order isomorphisms, so \(Y_{e,g}(t)=Y_{e,1}(gt)\) and restricting to the identity copy recovers the original extremes.
Empty tuples and trivial actions require no extra choices.

The exponential graph has product measure zero by its singleton sections.
For a joint polynomial vanishing there on a set of positive probability, analyticity would give an identity on the real line, forcing its leading polynomial coefficient in the exponential to tend to zero at positive infinity.
This is impossible for a nonzero leading coefficient.
The measurable kernel line gives one, whereas a rational line gives minus one by independence of the two indeterminates and the other dimensions give zero.
This disproves the proposed replacement for absolute continuity in general.

### Graph and source checks

Slot pullbacks are normal trace-preserving embeddings by the marginal condition, also after the permitted changes.
They extend to multiplication by measurable functions, so the edge relations of C839 hold for the affiliated coefficients.
The summed matrix traces in C981 integrate the fiber dimensions, and both incidence formulas use separate image summands for the two flags of a loop.
For a projected system \(Bx+Cy=0\) the field dimension of the allowed \(x\) is \(b-\operatorname{rank}[B\ C]+\operatorname{rank} C\), exactly the C982 value for \(b\) input coordinates.
Elimination commutes with the incidence field embeddings, and clearing denominators realizes every rational trial by equations over the edge ring.
Thus C981 and C983 give the same column defect, and both extreme measurable edge spaces have such equations.

The identity edge identifies the new leaf algebra with the root algebra and preserves the reduced law on the old graph.
Enlarging its trial to the full input increases the root image dimension by at most the dimension gained, pointwise and over the field.
This removes a possible dependence on several root slots before applying the finite problem, leaving a constant input contribution and fixed root columns.
Each crossing contributes one invertible pivot to both ranks.
The equality therefore holds for all matrices, including an isolated root, and the integer generic dimensions give integrality.

I checked the cited project arguments at the interfaces used here and found the recorded source evidence sufficient.
I used the finite residue extension statement in The26b U002 without reauditing its original proof.
The TZ12 note identifies the finite-domain comparison only.
The rounding argument supplies its own proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2400 statement](../../claims/Yin_C_A2400_v1.md#statement) | All finite optimization assertions, both extremes, finite actions, singular coupling and the graph rank conclusions. |
| [Finding](#finding) | [C2400 argument](../../claims/Yin_C_A2400_v1.md#argument) | Entire proof from countable rounding through tensor representation, descent, perturbations, changes of variables, the curve and graph linearization. |
| [Finding](#finding) | [A0009 v6 contract](../../tasks/Yin_T_A0009_v6.md#contract) | Scope of the tracial specialization only. |
| [Finding](#finding) | [C839](../../claims/Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Finite graph trace, edge orientations and the identity leaf. |
| [Finding](#finding) | [C981](../../claims/Yin_C_A0981_v1.md#decision-reviewed-incidence) | Affiliated incidence formula, loop summands and extreme projection families. |
| [Finding](#finding) | [C982](../../claims/Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Dimension and transport of projected equations for field ranks. |
| [Finding](#finding) | [C983](../../claims/Yin_C_A0983_v1.md#decision-reviewed-graph-maximum) | Greatest compatible rank, incidence trials, full leaf input and triangular elimination. |
| [Finding](#finding) | [The26b U002](../literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Finite residue extension for the localized coefficient algebra. |
| [Finding](#finding) | [TZ12](../literature/TZ12/readme.md#yin) | Source note on meet and join for finite domains, used only for comparison. |
