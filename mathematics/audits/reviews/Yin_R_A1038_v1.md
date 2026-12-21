---
author: Yin
---
# Independent review of the subgroup detected by two unitary representations

## Finding

At 2026-12-21T12:14 UTC I found that the [argument of C1082 v1](../../claims/Yin_C_A1082_v1.md#argument) establishes its [statement](../../claims/Yin_C_A1082_v1.md#statement), including sharpness, both descent tests and the graph conclusion.
I checked the working file with Git blob ID `9b63017de7bb60ef796f9ef28534c3988a10cf80` for Yin.
I worked in a separate agent context and took no part in developing or repairing the proof.
I received the fixed input, scope and human objective without development dialogue, defenses or prior verdicts.
I formed my findings from the mathematics before consulting the assessments and supporting reviews.
This finding addresses C1082 alone.

### Haar measure and the supporting subgroup

A finite cyclic subgroup would give a relative test by averaging, so every element tested in (1) has infinite order.
In the crossed products of C547 the two projections in its arc estimate retain their meet and trace upon tensoring with the identity.
For the commutator estimate the extra coefficients commute with every event projection.
Conjugation by the symmetry of that projection preserves relative inversion, and the rank of the change under conjugation equals the commutator rank.
Thus finite regular expressions retain the vanishing commutator estimate, and rank approximation adds at most twice the approximation error.
The crossed product trace factors against the event on the group algebra tensored with \(N\) and extends by normality to the bounded projection \(P\).
The complementary arc gives the reverse inequality because \(P\) commutes with the tested unitary and the endpoints have trace zero.
This proves (10) with the asserted coefficients.

The twists preserve the trace by the fiber calculation \(v_j(gh)v_j(h)^*=v_j(g)\).
They send \(E_G\) into the indicated rank closure, which contains the support of the difference by relative inversion.
This support lies in the abelian product algebra.
Cutting by every second-factor projection there keeps the hypotheses of (10), so each nonconstant first-factor Fourier coefficient pairs to zero with every projection in \(N_0\).
Faithfulness gives the asserted constant support.

The upper left graph entry \((1+f^*f)^{-1}\) has full support even for unbounded \(f\).
Multiplying the lower left entry by the affiliated inverse of the upper left entry recovers \(f\), so the four bounded entries determine the least subgroup and permit Fourier comparison in \(L^2\).
A cut in \(N_0\) reduces both graphs.
On that cut their coefficients agree exactly when the two representations agree on every generating label, hence on the entire subgroup.
The largest such cut is the common kernel in (2), including the scalar case where \(B_f\) is trivial.

### Perturbations and finite equations

The kernel of the stacked column in (11) is the complement of the join of the initial projections.
On the image of the column, addition loses at most the dimension of the antidiagonal of the intersection of the final modules.
This proves (11) with the two different meets.
Each support of \(\Theta_0(f-x)\) has product trace \(\delta\tau(q_{B_f})\) against the common support of the difference, by the identity Fourier coefficient.
Compression dominates the meet even when these projections fail to commute.
The triangle inequality on the other side contributes \(\delta\), cancelling the rank of the first summand in (11) and leaving exactly the factor in (3).
In the example the disjoint half-turns have total trace \(2\delta\), also for a selection of \(m\delta\) roots from distinct opposite pairs.
Characters on the infinite cyclic factor still give (1) in the finite variant.
For \(m=2\) the two evaluations of \(th\) coincide despite full disagreement on \(h\).

C516 allows nonunique auxiliary solutions.
For any presenting system \(S\) and coordinate map \(C\), the projection onto the coordinate image of the solution module is the final support of \(C\pi_{\ker S}\) by C1076.
Both twists preserve this formula, so the resulting graphs have full input in the enlarged affiliated algebra.
Taking the common kernel loses at most the rank of the difference of the systems, and passing to coordinate images cannot increase that loss.
The graph intersection is parametrized by the kernel of the difference of the outputs.
This gives (4), since scalar reduction leaves one copy of the unitary difference per nonzero pivot of \(S_g\).
The alternative cost counts a factor of three at each enclosing inverse by C417 (8).

### Sites and descent

The marks are central in the lamp algebra.
Equivariance extends the swaps to the semidirect product, and cancellation of the common group shift gives the union bound there without requiring centrality of the marks in that product.
For a finitely generated subgroup only finitely many sites enter.
On the event that just site \(i\) is marked among them, the fixed projection is that of the subgroup of pairs \((b,b^{-1})\) at \(i\).
The image is abelian, and the two copies are independent of the mark.
Averaging gives reciprocal order for a finite image, while every orbit of an infinite image is infinite and admits no nonzero square-summable constant.
The single-mark events are disjoint.
Taking \(p\) down to zero first on a fixed finite set and then exhausting the subgroup yields (5) by monotone convergence, including the empty support.
The same comparison applied to (6) gives the asserted sufficiency of the site test.

Pullback along \(J\to G\) preserves the cyclic obstruction and the measured disagreement on \(A\).
The finitely many coefficients in (4) can be combined over equal images, so one approximant of error below \(1/2\) gives a bound of type (6).
In the injective site test a subgroup with finitely many active images embeds into their finite product and has finite rational rank.
Once \(B_f\) has finite rational rank, (7) applies directly to it.
Each nonzero group polynomial on \(A\) uses only a finitely generated free abelian subgroup and is an affiliated unit by the Laurent polynomial zero-set test.
Thus \(D_J\) contains the fraction field, giving the reverse inclusion in (8).
This field equals \(R_A\) by regularity and is rank closed since distinct fractions differ by rank one, giving the edge hypothesis of C417.
Folding the countable amalgam preserves the map to \(G\), so (8) there gives filtration equality at the original incidence.
C417 then yields (9) with no vertex denominator requirement.
Ranks and nullities generate the same group since their sum is the number of columns and each group contains one.

In the first test C808 applies separately to each finite-rank subgroup.
The deformation for a single element moves an eigenvalue away from a fixed finite spectrum at arbitrarily small parameters.
The missing range component of any intertwiner costs at least \(1/\sqrt m\) in normalized Hilbert–Schmidt distance from the identity.
In C540 the resulting lower bound on the first \(r\) components of the cocycle argument is \(\sqrt{r/m}\), still unbounded for the fixed representation dimension.
This verifies (1) without a uniform dimension bound.
To conclude (8) by this test at infinite rank one still assumes that no infinite-rank subgroup satisfies (6).

In the second test the signed basis permutations transport the oriented tree paths isometrically, so their direct sum gives the stated squared displacement.
An element commuting with a nontrivial translation preserves the axis and its direction, and the restriction to translations of that line is injective by freeness at a vertex.
Thus all nontrivial site images of \(A\) are infinite cyclic.
A finite rational basis of \(B\) captures every active site since a power trivial outside those sites forces the element itself trivial there.
Injectivity on \(B\) and the tree length bound give the product of convergent geometric sums for every positive parameter, unchanged on pullback.
C422 applies both to \(B\) for descent and to each infinite cyclic subgroup for failure of the relative property.

### Evidence and limits

I checked the ten project inputs and their selected findings at commit `bb8cbc9c69355aed41687be8b989f9ce0db75922`.
For C807 and C808 I compared the current reasoning directly with the earlier findings, without assuming byte identity with the earlier working files.
I used the existing source inspections for [relative inverses and regular generation](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and the [tracial affiliated algebra](../literature/Miy26/Yin_U004.md#miy26-u004).
I found no unresolved dependency at these uses and did not repeat external proof audits.
The comparison with C505 concerns its stated abelian lamp setting only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1082_v1.md#statement) | All hypotheses and assertions (1)–(9), both tests, sharpness and restrictions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1082_v1.md#argument) | Whole proof, including (10)–(11), all limits, the two costs, pullbacks and graph transfer. |
| [Finding](#finding) | [C547](../../claims/Yin_C_A0547_v1.md#decision-reviewed-cyclic-gaussian) | Gaussian events, arc meet and projection product estimate in (8)–(11) with [R490](Yin_R_A0490_v1.md#finding). |
| [Finding](#finding) | [C807](../../claims/Yin_C_A0807_v1.md#decision-reviewed-character-arc) | Trace-preserving twists, Fourier restriction and affiliated operations with [R759](Yin_R_A0759_v1.md#finding). |
| [Finding](#finding) | [C1076](../../claims/Yin_C_A1076_v1.md#decision-reviewed-two-errors) | Actual images, projections and dimension addition on affiliated columns with [R1033](Yin_R_A1033_v1.md#finding). |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Finite equations for the full graph, including singular inverse inputs, with [R459](Yin_R_A0459_v1.md#finding). |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Rank continuity, inverse bound, amalgam criterion and both graph consequences with [R359](Yin_R_A0359_v1.md#rank-filtrations). |
| [Finding](#finding) | [C611](../../claims/Yin_C_A0611_v1.md#decision-reviewed-lamp-rank-changes) | Equivariant marked swaps and the upper bound per group element with [R561](Yin_R_A0561_v1.md#finding). |
| [Finding](#finding) | [C808](../../claims/Yin_C_A0808_v1.md#decision-reviewed-transcendental-eigenvalues) | Deformation of one joint eigenvalue and part 2 on finite-rank subgroups with [R760](Yin_R_A0760_v1.md#finding). |
| [Finding](#finding) | [C540](../../claims/Yin_C_A0540_v1.md#decision-reviewed-kernel-characters) | Distance to the fixed space for any fixed positive tolerance with [R483](Yin_R_A0483_v1.md#finding). |
| [Finding](#finding) | [C422](../../claims/Yin_C_A0422_v1.md#decision-reviewed-invariant-partitions) | Summability in (6), descent in (4) and the infinite subgroup obstruction with [R364](Yin_R_A0364_v1.md#invariant-partitions). |
| [Finding](#finding) | [C505](../../claims/Yin_C_A0505_v1.md#statement) | Qualitative comparison for abelian lamps with finite stabilizer orbits as in [R448](Yin_R_A0448_v1.md#finding). |
