---
author: Yin
---

# Independent review of the product condition for common retracts and enlargement in a free group

## Finding

On 2026-12-31T08:20 UTC an isolated agent outside proof development reviewed the entire statement and argument of [C2705 v1](../../claims/Yin_C_A2705_v1.md#statement) for Yin.
The initial inputs were the fixed mathematics, the direct mathematical inputs below, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the applicable rules.
No prior findings, assessments, development discussion or author defenses were consulted.
I find the proof valid for the stated product hypothesis, including mixed lists with repetitions and the two forms of subgroup enlargement.
The determinant conclusion gives the uniform bound zero for this class and does not settle the unrestricted or general torsion-free questions.

### Transfer of the two label fields

At position \(g\) the read at \(sD\) uses \(g^{-1}sD\), so the path used for the observable is \(s^{-1}g\).
For paths \(w_1,w_2\), the map carrying the first endpoint to the second is \(T_{w_2w_1^{-1}}\) by actual inversion, even without an action of the target group in the model.
Equality of the required cosets is equivalent to \([w_2][w_1]^{-1}\in D\), with no normality assumption.
The first endpoint has the original distribution.
Thus (4) tests precisely the required agreement of observables there, and its point test gives both regular address coincidences and returns.
On an actual pair the regular field ensures essential freeness, and two different cosets have independent continuous labels.

For any finite set of Gram moments the paths, reversed steps with the corresponding coefficient reads, and comparisons form a finite test.
After making the comparison errors small, one may choose the separating codes for that particular model.
Distinct endpoints or distinct observable values eventually have distinct codes by standard Borel separation, so bounded convergence controls all remaining collisions.
The good event depends only on the model points.
Independent bit tables for each entry and each field then give exactly the target conditional read law on that event, with repeated addresses sharing bits even when different paths reach them.
For each fixed table every coefficient is measurable and bounded integral, and each transformation is a permutation kernel in the given relation.
The trace tests simultaneous return in all entries, with uniformly bounded errors per term on the exceptional set.

The averaged Gram measures have fixed mass equal to the column count and common bounded support for a fixed finite expression.
Convergence of all moments therefore implies weak convergence.
Assigning the logarithm value zero at zero gives an upper semicontinuous function bounded above, so the limiting integral dominates the upper limit of the integrals, including for singular matrices.
The singular integral is half the Gram integral.
Essential freeness permits translation truncation with the kernel size bounds preserved.
For each fixed truncation, disjoint cylinder approximations of the finitely many level sets preserve coefficient bounds.
Each stage separately gives trace square convergence with a common operator bound, hence Gram moment convergence by telescoping.
This verifies the transfer with the summed matrix trace.

### Fixed vertices and the permutation exposure

For fixed vertices the cocycle gives homomorphisms into \(H_i\).
Each update in (5) is a measurable bijection preserving the uniform measure on each finite fiber over a translated base point.
The permutations cancel within a vertex, and adjacent vertices act on disjoint subtuples and base factors.
Writing \(h=h(d,i)\), invariance under \(H_i\) gives
\[
 P_i(nh^{-1}x_i)P_i(h^{-1}x_i)^{-1}
 =P_i(hnh^{-1}x_i)P_i(x_i)^{-1}.
\]
This checks the direction of conjugation and the full group action.
The finite full relation gives a matrix amplification with trace divided by the number of possible full tuples, preserving MDC for the joint model.

Reduction by combining syllables across commuting letters leaves a nonempty reduced sequence for a nonidentity kernel element.
The position in \(N_i\) is determined by the syllables already applied there.
Distinct positions \(u\) use distinct \(u^{-1}H_i\) because \(N_i\cap H_i=1\), hence independent permutations.
Condition on the starting tuple and the exact pairs exposed so far.
On success the private coordinate excludes all earlier subtuples at this vertex except possibly the last output, and a nonneighbor has since changed a shared coordinate without recurrence.
Thus the current subtuple is absent from the exposed images of the source permutation.
Its preimage is uniform on the unused arguments.
The destination permutation is different because the syllable is nontrivial.
With at most \(2l\) exposed pairs at either permutation the chance of hitting an exposed destination argument is at most \(2l/(M_i-2l)\).
Otherwise at most \(d_i(l+1)M_i/m\) of at least \(M_i-2l\) possible outputs repeat a coordinate value.
The total failure probability tends to zero for each fixed test since \(d_i\ge1\).
The last private coordinate witnesses a changed tuple.
Applying \(d\) first preserves the distribution and the tuple, and a nonidentity \(d\) moves almost every point of the extra factor.
This proves both tests for \(kd\), also when the kernel component is trivial.

### Finite index, presentations and simultaneous products

For a finite graph the permutation kernel \(D_0\) has finite index.
The subgroup \(K\) is transitive on \(M/D\), and the stabilizer of \(D\) in \(M_0\) is \(D_0\).
Restriction of the regular field splits into independent streams on right cosets of \(M_0\), equivalent by digit splitting to one regular field and still independent of the coset field.
For the product groups \(J_0\le J\) and \(h\in J_0\), the input \(g^{-1}s_j h\) belongs to \(s_l J_0\) exactly when \(a=s_j^{-1}g s_l\in J_0\).
Then \(g^{-1}s_j h x=s_l a^{-1}h x\) and the coefficient is evaluated at \(s_j h x\).
This is a reindexing on each free orbit, preserving products and adjoints, and diagonal integration divides the summed block trace by the index by measure invariance.
Thus the Gram laws have the required normalization.
Finite tests in a countable graph fit into finite invariant induced subgraphs by the finite orbit hypothesis, and deleting the other vertices is a retraction.

For a common retract the presentation has precisely the kernel relations, the common group and its prescribed conjugations, giving the edgeless graph construction with any chosen identifications.
An extra independent copy of an input pair supplies the essentially free restricted action of the common group.
For enlargement the maps in (6) are inverse since \(d r_s=r_{ds}h(d,s)\), \(r_H=1\), and conjugating the copy at \(H\) by \(r_s\) recovers the copy at \(s\).
The same identity gives the cocycle law in the stated order.
Finite index gives a finite site set.
For free \(D\), all recorded steps for each positive generator are consistent restrictions of one labeled bijection, including the reversed inverse steps.
Completing the bijection on the finite site set and assigning inverse labels respects every cancellation in the free group.
No other relations need to be imposed.
All transported kernel syllables in the tests therefore agree with the originals, including their sites and order.
The free product on the retained sites embeds by retraction, so both kernel triviality and the full identity test are preserved, with the original \(D\)-component unchanged.

For finite graphs the fixed-vertex models for a finite list use only finitely many independent input pairs, permitted repetitions, and finite amplifications.
The finite-index argument applies to the whole list, leaving unchanged entries unrestricted.
Both finite-site reductions may then use those simultaneous finite-graph conclusions, including any unchanged entries.
This proves the joint assertion without inferring product MDC from individual signs.

### Inputs and scope

For the graph-of-groups inputs the stabilizer \(V\cap gH_i g^{-1}\) is conjugate to \(g^{-1}Vg\cap H_i\), exactly as required in C2702, with its more general quotient condition available as stated.
Killing vertex groups gives a left inverse on the free stable letters and kills every conjugate of a vertex group.
The retractions required by the operations remain separate hypotheses.
Countable free groups qualify for the sofic enlargement in C2694 since finite reduced word paths at the identity admit finite generator permutation completions as above, and the regular action of the resulting finite image separates the tested nonidentities.
The ordinary factors split into the two independent fields for a trivial distinguished subgroup.
Constant coefficients on a free orbit give the left regular trace laws with no matrix-size division, as required by the contract.

The internal citations cover the direct mathematical uses inspected here.
I found no additional substantive external input needed in C2705.
This review uses the cited results at their indicated interfaces and does not re-audit their full upstream proofs or external source attributions.
It is a Claim review only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2705 v1 statement](../../claims/Yin_C_A2705_v1.md#statement) | Entire statement, joint quantifiers, hypotheses, operations, examples and sign. |
| [Finding](#finding) | [C2705 v1 argument](../../claims/Yin_C_A2705_v1.md#argument) | Whole proof, both tests, actions, finite reductions, presentations and all direct uses. |
| [Finding](#finding) | [C1812 v1 argument](../../claims/Yin_C_A1812_v1.md#argument) | Reduction of graph product syllables and induced subgroup retractions. |
| [Finding](#finding) | [C2535 v1 definition](../../claims/Yin_C_A2535_v1.md#definition-of-the-measured-determinant-condition) | MDC, left action, trace, label splitting and zero convention. |
| [Finding](#finding) | [C2535 v1 action rings](../../claims/Yin_C_A2535_v1.md#action-rings-and-moments) | Translation truncation, moments and regular trace restriction. |
| [Finding](#finding) | [C2586 v1 exposure](../../claims/Yin_C_A2586_v1.md#exact-vertex-actions-and-separation-of-reduced-words) | Conditional uniformity and separation for repeated vertex visits. |
| [Finding](#finding) | [C2694 v1 testing](../../claims/Yin_C_A2694_v1.md#testing-the-product-of-actions) | Finite codes, table averages and bounded moment transfer. |
| [Finding](#finding) | [C2694 v1 closure](../../claims/Yin_C_A2694_v1.md#closure-under-graph-actions) | Addition of ordinary countable free factors in the starting class. |
| [Finding](#finding) | [C2695 v1 amplification](../../claims/Yin_C_A2695_v1.md#applying-the-determinant-condition) | Finite full relations and normalized inner trace. |
| [Finding](#finding) | [C2702 v1 statement](../../claims/Yin_C_A2702_v1.md#statement) | Simultaneous starting actions, coset stabilizers and ordinary factors. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of normalization and restricted lower bounds only. |
