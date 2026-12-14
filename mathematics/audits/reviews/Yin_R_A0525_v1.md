---
author: Yin
---

# Independent review of soficity tests in one group with polynomial word problem

## Finding

At 2026-12-14T08:36 UTC I completed the independent mathematical review for Yin of the entire [C580 v1 candidate](../../claims/Yin_C_A0580_v1.md#decision-initial) dated 2026-12-14T08:25 UTC.
Its unfiltered Git blob hash was `3ac5ad43735cb568079f215c27bb62f8b5e2eb02`.
I worked in a separate agent context and took no part in developing the proof.
I received the locator, hash and scope without the developers' dialogue, defenses or prior findings on the candidate.
I formed my findings from the candidate, the three contracts, the mathematical inputs and the source evidence before consulting the supporting project reviews and a format example.

The proof establishes (1)–(3) for one fixed group and one fixed marking, including both choices of sofic targets, the uniform word algorithms, the mixed products and the solvable marked limit.
It also proves the subgroup assertion for \(V_*\) and both impossibility results for recognition.
I found no remaining mathematical gap at these scopes.

### The two outcomes of the finite test

The bounded verifier in the [game construction](../../literature/pdf/BCV24.pdf#page=20) gives finite data by running its finite sampling tree and the corresponding length and equation procedures.
Even if the machine being encoded contains a simulation of this very construction, these computations terminate by the verifier bounds.
In [C495](../../claims/Yin_C_A0495_v1.md#a-computable-test-of-the-action-on-a-finite-set) the perfect strategy gives a free sign flip and simultaneous readable signs on each basis vector.
The losing joint projections vanish by edge commutation and faithfulness of the trace.
Conversely one can repair the sign flip and then each question on the complement of the orbits where its whole finite multiplication table and readability hold.
The questions share only the flip.
On the antisymmetric space the two readable projections commute, and cycling one past its own parity operator gives the signed trace in C495 (3).
The difference from the assignment probability is bounded in absolute value by twice the exceptional pair fraction.
With finitely many equations, passing fractions tending to one would give finite-dimensional strategies of value tending to one.
This contradicts even the [weak nonhalting bound](../literature/BCV24/Yin_U001.md#the-endpoint-in-the-nonhalting-case).

The seven blocks of C558 permit the binary additions of [C494](../../claims/Yin_C_A0494_v1.md#words-to-be-used-in-the-coloring-rules) through a third index.
The even number of slots permits the paired diagonal words since the exact permutations are involutions.
The vector of differences across the flip stays nonzero under invertible block operations.
This gives an exact model through \(\Lambda\) in the halting case.
At each pruning step the two occurrence sets in that model correspond under the permutation by \(s\).
No occurring pattern is deleted.

For C576, one translated position \(s a_\alpha\) of coefficient one suffices to split each residual separately, since \(s\ne1\).
Thus the displayed shears and doublings are invertible on their own dyadic domains.
Inverse doublings and the shear by \(j\) generate all required denominators.
The subgroup \(B(D_0)\) on the identity and generator positions has the presentation from C558 by collection of its coordinates.
It and each subgroup on a single indicated vector have property (T) by [C557](../../claims/Yin_C_A0557_v1.md#heisenberg-groups-with-several-central-coordinates), including after taking images.
The prescribed conjugations identify the images of the smaller subgroups.
The two inclusions in the respective larger groups then permit the comparison of exponents of two in [C556](../../claims/Yin_C_A0556_v1.md#statement) on the same subsequence.
The comparison uses each component order and, for even order, its half as shifts.
The uniform shift estimate there avoids an error growing with the order.
The commutator test applies because \(x\) centralizes the subgroup on \(2j\) while detection excludes commutation with \(Z(j)\).
It gives relative mass at least \(1/2-o(1)\) for \(Y\), using the odd order comparison of [C553](../../claims/Yin_C_A0553_v1.md#comparison-within-a-component).

Under the inverse doubling permutation the event \(p_\alpha<M\) becomes \(p_\alpha\le M\) up to vanishing error for either invariant positive threshold used in C576.
This rules out the positive ties even for varying thresholds.
The shear preserves the exponent of \(z\) and transports \(a\) to \(a+z\).
An exponent of \(z\) larger than that of \(a\) would therefore produce a forbidden positive tie.
On \(Y\) the unique maximum is positive by taking \(z=j\), and every residual has smaller exponent.
Summing the residuals gives \(sa-a\), so the maximum agrees at the two vertices and each subset sum attains it precisely when the maximizing pattern is in that subset.
This yields \(\alpha_{s\xi}(w)=\alpha_\xi(ws)\) up to vanishing error.
Inverse steps use the forward tests at the inverse images.
The positive mass permits completion of the partial permutations on \(Y\) with vanishing relative loss for each fixed word.

The resulting cover permutations approximate their actual image.
Taking the diagonal product with separating finite images of \(H_7\) retains the coloring and gives separation for the infinite diagonal image even if the first image is finite.
The [cyclic ordering in EJZ10](../literature/EJZ10/Yin_U001.md#the-order-of-the-three-subgroups) gives the bound in C558 (2).
For the limiting disagreement \(p\) of two good rows, [C493](../../claims/Yin_C_A0493_v1.md#the-distance-between-two-rows) gives
\[
  \kappa_*^2 p(1-p)\le 2p(2^{a_0}-1)/(2^{7a_0}-1).
\]
Thus \(p=0\) or \(p>3/4\).
The common precomposition for each signed letter preserves the resulting classes on good paths.
For each signed letter the sum of missing steps over the class-size thresholds is at most the number of arrows leaving the good set.
This gives unweighted passing actions of value tending to one, so detection forces halting even for targets with torsion.

### The whole group and its kernel

The quotient of C576 (4) retains the linear and acting coordinates and kills the loop letters.
The matrix congruence kernels are torsion-free by the valuation test at three followed, in the free algebra, by the first nonzero homogeneous correction.
The free factor \(F(B)\) is torsion-free by cyclic reduction.
The nilpotent subgroup is torsion-free by projecting onto the row and column and then using the center.
The action without inversions on the tree conjugates every finite-order element into the vertex group.
Normality thus gives torsion-freeness of \(K_e\).
Representatives without loop letters give the kernel generators by telescoping the representatives of successive prefixes.
Both \(Z(j)\) and \(Z(-j)\) lie outside the \(x\)-edge, so a nonzero marker power has reduced length \(2|a|\) in loop letters.
Two reduced representatives of the same element have equal such length because reductions against the inverse must cross the junction.
Every marked kernel letter uses at most two loops, giving \(|a|\le N\).
Given a detecting sofic quotient of \(K_e\), intersect the finitely many \(P_e\)-conjugates of the kernel of this quotient map.
The resulting quotient of \(K_e\) embeds in a finite product of the original sofic quotient and still detects the marker.
The section embedding and the regular finite quotient coordinate in [C555](../../claims/Yin_C_A0555_v1.md#passing-to-systems-on-torsion-free-groups) make the resulting quotient of \(P_e\) sofic.
Hence if the machine never halts, every homomorphism of \(K_e\) into a sofic group kills the marker.

In the positive case C577 uses separating quotients of \(\Lambda\) retaining the action on the exact model.
Keeping the full acting coordinate and separating the finite support together with \(1\) and all the \(s\)'s preserves the basis tests for each reduced word.
Thus no new pinch occurs eventually, even at the edge on \(2\mathbb Zj\).
The epimorphisms preserve the fixed quotient in C576, so lifts of kernel elements are kernel elements.
In both kernel graphs a pinch between expanded letters forces equality of the two acting coset representatives by projection.
The linear representatives commute with the loops.
This gives the translated edge domains in C577 without assuming that each domain is invariant under \(\Lambda\).

For each finite test the lattice in C577 (7) includes both sides of every required pinch.
The second component has finite image there by the bounded denominators at finitely many states.
For a right transition \(m'=mM_t^{-1}\), the identity \(m'P\theta_t=mP\) on the translated domain gives equality of these components.
For the odd reduction, \(E_t\cap bD_n=bE_t\) on each summand, and the exceptional edge has identity automorphism.
With the common modulus for the column and linear coordinates the two kernel tests therefore agree on the restricted subgroup in (8).
Conversely odd reduction detects nonzero complementary entries even at unused patterns.
On the \(j\)-line the second component detects precisely the classes outside \(2\mathbb Zj\) since all states fix \(P(j)\) and the model is nonempty.

Reading from the right now preserves pinches in either direction and leaves reduced words reduced in the auxiliary graph.
Completing translations on the finite union of visited vertex orbits respects the edge isomorphisms because the remaining free orbits on both sides have equal size and number.
In the finite image each required nonidentity thus acts freely by left translation on the second coordinate for every admissible start.
The triangular action group admits the right Følner sets of C577 by inversion, so finitely many path prefixes lose a vanishing fraction of starts.
Finite extension and eventual separation give soficity of \(P_e\) itself and hence of \(K_e\).
This use of the whole graph is essential since the program below tests its specified kernel marking.

### Mixed ranks under the halting hypothesis

Restrict the extra three-adic subgroup to the countable subgroup generated by its labels in the finite support under test.
In each approximating vertex product, truncation of the free algebra sends a monomial of length \(h\) on the empty word to \(3^h\) times a distinct basis vector once the cutoff reaches \(h\).
Together with separate blocks for the free groups, linear kernels and extra group this gives separating representations of the quotient by the triangular kernels.
The targets are torsion-free analytic pro-three groups with discrete regular ranks as in JZ19.
Finite congruence quotients separate points, so the images are sofic and C476 applies with a common constant zero.
The rational triangular representation of each vertex records \(uv'\) in block \(13\) and separates the kernel.
Its diagonal quotients have finite image or dimension at most three, giving hypothesis (F) of C428 on the whole product by separate blocks.

For C578 (3) the other factors \(W\) are countable and sofic.
The kernel of the finite action on \(D_n\) commutes with the vertex subgroup \(B'(D_n)\).
C459 (2) with trivial amenable subgroup and then finite index via the normal core in C417 (6) give the first comparison.
For a direct summand, projection onto it splits off the additive complementary rows and center.
The action on these is dyadic linear.
Reduction modulo odd \(m\) fixes \(B_0\) pointwise, gives it finite index in the image and eventually detects every fixed nonzero complementary entry.
For any finite list of moduli the amalgam in C578 is the semidirect product of the free product of the finite kernels by \(B_0\).
Projection to \(B_0\) and replacement of \(B_0\) by its simultaneous finite action image give a jointly injective pair of homomorphisms since the second is faithful on the free product.
The group in the second coordinate is an amalgam of finite groups over that image.
Thus ES10 applies, giving soficity even with repeated moduli and distinct copies.
Normal forms stabilize for each finite list and C476 yields rank convergence along every sequence with both indices independently tending to infinity.
This verifies the mixed as well as the pure hypothesis of C460.
For \(2\mathbb Zj\) inside \(Rj\), every finite test lies at a finite dyadic stage where the subgroup has finite index.
The identity coset has a finite orbit there and each conjugate is commensurable by using a stage also containing the conjugator.
This supplies the amenable action and stabilizer hypotheses of C417.

At each vertex replacement both incidences therefore have equality of filtrations.
The vertex product has integral ranks by induction, so the edge subgroups inherit denominator one and their regular closures are rank closed.
The loop relations centralize \(W\), giving the actual product graph.
Equation (5) of C417 preserves the additive nullity group, hence integrality of ranks by subtraction from the column count.
The separating kernel maps in C577 and the common determinant bound on the sofic products give the final rank limit by C476.

For C579 one inducts separately on the number of row amalgams.
The other factors have sofic powers under the halting hypothesis, so C459 (2) now applies with the common cyclic subgroup in each sofic \(K_{ij}\).
Each vertex product has one fewer row amalgam and thus integral ranks.
The copies of the other factors are identified at every edge, and C417 (5) applies as above.
Finite supports suffice for the union.
The extra cyclic factors admit separate blocks \(I+3nE_{12}\) alongside \(H\).
Projection of unrestricted products and the shift arguments below apply to the two wreath products, which contain the row groups by the inclusions of the individual rows.
This proves the requisite mixed assertion, allowing repeated factors throughout.

### Simultaneous tests and the index \(d\)

Use \(M\ge\max(1,(\sum|c|)^2)\) for the formal integral coefficients before any group labels coalesce.
C466 (2) vanishes at zero and decreases pointwise since its scalar upper bound decreases and the new term is nonpositive.
The geometric sum with harmonic coefficients gives \(\log t\) on the positive Gram interval.
Subtracting from the first polynomial justifies monotone convergence even at integral \(-\infty\).
The limit of the summed traces equals twice the omitted-zero logarithm, including value zero for a zero matrix.
Every strict failure is consequently seen on a finite rational test.
For an extra sofic factor the permutation substitutions preserve the original norm bound.
Taking the limit on each fixed polynomial after dividing by the site count recovers the product trace by the identity bits of the words.
This yields \(D\) on the product from \(D\) on the first factor.

Under \(D\), positive Gram mass through \(2^{-j}\) is at most \(k\log M/(j\log2)\le2kM/j\).
Above the cutoff the remaining moment is at most \(k(1-2^{-j}/M)^n\).
The zero mass gives the full nullity, so C575 (5) contains the rank and has arbitrarily small widths by choosing \(j\) before \(n\).
Evaluation at the roots of a monic irreducible polynomial of degree \(e\) diagonalizes multiplication in the power basis by an invertible constant change.
By [C469](../../claims/Yin_C_A0469_v1.md#applying-the-kernel-test-to-scalar-restriction) the ranks agree at all embeddings, giving exactly \(e\) times each rank in the summed trace.
Testing intersection with \(e\mathbb Z\) thus suffices after clearing denominators and padding rectangular matrices.

In C476 the proximity and height estimates count the same denominator ideal and all field embeddings.
A drop at independent parameters would contradict their summed bounds outside the rational exceptional polynomial.
Restriction of scalars over the separable extension then forces each sheet to attain its own supremum, approached by algebraic evaluations.
For marked convergence the common determinant constant gives a uniform small positive mass bound for each fixed algebraic input.
The finite averages at algebraic evaluation points approximate a fixed complex rank with error at most \(k(1-h_l/h_{l+c})\) uniformly in the groups.
First take the marked limit at fixed \(l\), then let \(l\) grow so that this error tends to zero.
These two uses of C476 cover arbitrary complex coefficients.

The three-adic test of C559 includes inverse entries and a choice of one nonzero entry for each inequation.
For a nonexact candidate root with derivative valuation \(s\), the first correction has valuation \(L>s\) and the next has valuation at least \(2L-s>L\).
The root thus preserves integrality and the strict inequations by the coefficient valuation bounds.
Conversely specialize the transcendence basis and approximate the scaled primitive element by three-adic truncations.
Separability keeps the derivative valuation fixed, the finitely many denominators remain nonzero and the inequation valuations stay fixed.
One obtains either an exact root or arbitrarily high correction precision.
This enumerates exactly the needed finite patterns, also when the extra subgroup has no word algorithm.

Dovetail over all finite products of (5), using disjoint coordinate markings and allowing repetitions, then over these patterns and the rational tests.
If \(D\) holds throughout, the rank intervals apply on every required product because the extra groups are residually finite.
If any \(D\) fails, the conjunction is already false and the logarithm tests eventually reject.
Consequently the test of failure is sound and exhaustive without first deciding all determinant conditions.

For arbitrary \(x\) each prepared entry is available in finite time, using the cyclic substitute on a flag.
The enumerator reads machine descriptions and the word tests require only finite preparation or finite simulations of that enumerator.
They do not await the truth of \(\mathcal B(x)\).
The test for flags is itself a dovetail over all pairs.
Hence the three-input program has a fixed description before its index \(d\) is used, and hardcoding the triple \((d,i,j)\) gives exactly (6).
If \(\mathcal B(d)\) held, every \(e(d,i,j)\) would halt, which excludes every flag.
The preceding halting arguments then give soficity and all the mixed rank hypotheses of C579, hence (4) on the entire list.
This excludes the other possible reason for \(\mathcal B(d)\) as well.
It follows that (4) holds unconditionally for this list and halting of each entry agrees with halting of \(\Phi_i(j)\).
Only the contradiction uses simultaneous halting.

### Word algorithms and the two markings

For the polynomial matrix labels of C578 the paired path recursion separates the empty word from the unique first labeled edge of each path.
The initial diagonal counts the sum of squares of the collected coefficients including the subtraction of the identity.
Bounded branching gives linear bit length in the path graph length.
In \(n\) substituted letters there are \(O(n+1)\) joins and pinches.
A join takes unions of translated supports, and a pinch uses only a fixed finite basis.
Thus support size is \(O_e(n+1)\), and labels have length \(O_e((n+1)^2)\).
The affine entries have \(O(n+1)\) bits, the common denominator exponent grows by at most a fixed amount per pinch, and each update adds \(O_e(n+1)\) numerator bits.
The stated full scans, path tables and sequential simulation fit the common degree since \(2(6+12+16)<100\).
All constants can be bounded from the actual finite maps, alphabets and representative lengths.

Normal form embeds each row factor.
A nonempty alternating word whose syllables all lie outside the common cyclic subgroup also lies outside that subgroup.
A syllable of length \(n\) needs at most \(2n+1\) comparisons of length at most \(2n\) to find its unique possible exponent.
Transfer to an existing neighboring factor never increases length and decreases the syllable count.
These operations take polynomially many calls.
Every finite-order element would occur at a finite stage and be conjugate into a vertex, so the rows are torsion-free.

In both markings the displacement \(P-1\) is odd, so two support positions at this distance must be \(1,P\).
The commutator there evaluates to \(p(h)(k)p(h)(k-1)^{-1}\), supported at zero with value \(h\).
Dividing by the first such word removes the independent cyclic coordinate.
The first marking realizes the common marker in the row and its projection, and (7) realizes both generators of that projected row in a single copy inside \(G\).
A nonzero outer shift excludes identity.
For input length \(N\ge1\) a position \(P>4N\) has gap greater than \(2N\) from all other original positions.
Its translates thus test exactly the separate exponent sums, since the independent cyclic coordinate survives every row projection.
After cancellation there are at most \(6N+1\) sites and at most \(N+1\) constant intervals per site after testing the inner shift.
The empty input needs no test.

In the first marking exactly the records completed in \(\lfloor\log_2(4N)\rfloor\) steps can contribute to these remaining sites.
All data and unary constants needed for a factor call fit in this prefix, and universal simulation has polynomial overhead.
Comparing a supplied binary row number adds only polynomial cost in its length.
For every \(i\) absent from this finite prefix all relevant records project to the same \(z\), with the isolated tests unchanged.
This gives a computable threshold for agreement with the quotient retaining just \(z\) and the shifts.
The latter is solvable since the two extensions by shifts each add at most one derived step to a product of groups of uniformly bounded derived length.
In the second marking the positions are ordinary powers of two, so only \(i\le\log_2(4N)\) can arise in any remaining interval.
The first uniform algorithm decides all these row words in polynomial time.
The substitutions themselves are computable by running to the designated records, with no polynomial cost asserted.

### The fixed group and its powers

If \(\Phi_i\) is total, the row is sofic by amalgamation over cyclic groups, finite supports, products and the shift construction.
For the shift one takes a finite interval first and a common sofic approximation of the finitely many translated base tests on that interval.
Projection onto the row in the second construction then gives a torsion-free sofic image of \(G\) retaining the embedded row.
In particular \(\omega_i\) has infinite order there.
If one input diverges, every homomorphism of the row into a sofic group kills the common element by restriction to the offending factor.
The same holds on its copy inside \(G\).
Its order in \(G\) is still infinite by the embeddings.
A nowhere defined program gives such a row, so \(G\) is nonsofic and cannot be cyclic.
The bases and infinite cyclic quotients at both shifts preserve torsion-freeness.

For powers of \(C\) each finite support uses finitely many \(L_i\) and independent cyclic coordinates.
One may include an unused row if needed.
For the determinant use the sofic extra factor argument, and for ranks include \(H\) throughout and adjoin the cyclic coordinates successively.
For the unrestricted base of each wreath product, take enough coordinates to separate the nonidentities on each successive marked ball, retaining \(H\) for the rank assertion.
The projected products have integral ranks and the common determinant constant zero, by (4) and the soficity of \(H\).
C476 therefore passes the ranks to the base.
For each shift the interval sections in C509 have complex group-ring entries in the kernel.
Extending the input by zero at the left endpoint preserves the last output on the preceding kernel, giving increasing rank increments.
The propagation bound squeezes \(\rho_n/n\) to the ambient rank, hence the integer increments converge to that rank.
For determinants, quotient boxes in \(\mathbb Z^l\) give integral sections of uniformly bounded operator norm.
For every fixed Gram polynomial only a vanishing fraction of starting sites can lose paths.
The trace divided by box size therefore converges to the desired summed trace.
Each majorant of C466 dominates the omitted-zero logarithm on the common spectral interval, so nonnegativity passes before taking the infimum over these polynomials.

These arguments work twice on every power without soficity of \(C\).
Each indicated mixed product embeds coordinatewise in a power of \(G\).
Right cosets preserve the regular laws and ranks on restriction.
For an extra group with the specified three-adic table embeddings, include all intermediate products along word paths in successive balls.
The images in three-adic groups give the marked rank limit, while finite congruence reductions separating these images give soficity.
The determinant conclusion extends to every sofic extra factor by the same permutation substitution.
Nullity is column count minus rank, and inversion of the group basis with transposed matrix indices and inverted labels converts left convolution to the right action in LL18.
This proves the assertion about the actual affiliated division closure of every power.

### Quantifiers and recognition

Every detecting sofic image provides the finite tests by taking sufficiently accurate approximations on all intermediate products.
Conversely a diagonal subsequence makes the moved fractions converge for all words, with no effectiveness needed for that subsequence.
The words with limit zero form a normal subgroup by the bi-invariant Hamming metric.
It contains every enumerated relator and omits the detected word.
For a fixed finite table of the quotient the tested distinct pairs have a common positive lower bound on their eventual distances.
If that bound is \(\delta\), a Cartesian power of degree \(p\) bounds their fixed fractions by \((1-\delta)^p\) while multiplying the product errors by at most \(p\).
Choose \(p\) first, then a late tuple.
This proves soficity.
For the torsion-free tests any word of positive limiting movement forces limiting movement one for each positive power, and the forward tests follow from the same finite approximation argument.
Both detection predicates are therefore \(\Pi^0_2\).

An ambient recursive presentation enumerates the trivial words on a supplied pair uniformly by finite normal-closure proofs.
For each word and test level the existential witness can be such a proof or a passing permutation tuple.
A nontrivial word can use only the latter at every level.
Finitely many detecting quotients together separate all distinct pairs of a given finite table, so this condition is equivalent to subgroup soficity.
The two outer universal quantifiers combine into one.
In particular no oracle for equality in \(V_*\) occurs.

The witness-search program in C580 gives the many-one reduction of every \(\Pi^0_2\) predicate to totality.
The computable pair of words then reduces totality to subgroup soficity, and the marker reduces its complement to either radical.
For \(V_*\), the word algorithm enumerates a recursive presentation of the torsion-free \(G\), so Chiodo's Theorem 3.9 applies.
The two free lists of C561 embed that universal group in a two-generator finitely presented torsion-free group by normal form.
Two fixed words for the images of the generators of \(G\) suffice for a computable substitution.
This transfers the subgroup predicate without extending any homomorphism out of \(G\).

Nonhalting reduces to totality by the bounded simulation and to nontotality by the input-independent simulation.
Either recognition procedure would therefore recognize nonhalting on empty input, contradicting the diagonal argument.
In [Rauzy's numbering](../../literature/pdf/Rau22.pdf#page=31), if \(m\) indexes the comparison program, the name for two generators is \(2^2(2m+1)\).
Hardcoding \(i\) gives this index uniformly by decoding the two words and returning zero for a trivial quotient word and one otherwise.
For the prime-exponent coding on p. 30 one may assign the empty word to zero if zero is allowed as a code.
No polynomial running time for that decoder is used.
All supplied names are valid.

### Source coverage and limits

I checked Rau22, pp. 29–34, 108 and 118, for the coding and the two occurrences of the question.
For attribution of the totality fact proved locally, [Chiodo, §2.1, p. 3](../../literature/pdf/Chi14--arxiv-v4.pdf#page=3) identifies \(W_m\) with the domain of the \(m\)-th partial recursive function, and [Lemma 4.1, p. 6](../../literature/pdf/Chi14--arxiv-v4.pdf#page=6) states precisely the completeness of \(W_m=\mathbb N\).
In the torsion enumeration on p. 5 the exponent must be positive as in [C413](../../claims/Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words).

I inspected the source passages indicated below and used the cited earlier reviews for their unchanged mathematical inputs, including the arithmetic estimates behind C476 and the filtration theorems.
I accept the external theorems at the indicated scopes, with the qualifications on BCV24 and EJZ10 above.
I found no unresolved source issue affecting these deductions.
I did not re-audit the full external proofs, implement the programs or assess priority.
The proof gives no finite presentation for \(G\) or the rows and no rank or determinant conclusion on \(V_*\).
It leaves the universal questions of [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract), [A0001](../../tasks/Yin_T_A0001_v1.md#contract) and [A0004](../../tasks/Yin_T_A0004_v1.md#contract) open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0580_v1.md#decision-initial) | The open decision of 2026-12-14T08:25 UTC and all selected inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0580_v1.md#statement) | All group properties, mixed products, both radical tests, both subgroup problems, marked convergence, word algorithms and recognition. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0580_v1.md#argument) | Whole proof of (1)–(7), the simultaneous program, both markings, transfers, quantifiers and coding. |
| [Finding](#finding) | [C576](../../claims/Yin_C_A0576_v1.md#statement) | Both algorithm outcomes, the graph and finite quotient, and the obstruction for all sofic targets as in [R521](Yin_R_A0521_v1.md#finding). |
| [Finding](#finding) | [C577](../../claims/Yin_C_A0577_v1.md#statement) | Whole graph soficity, both kernel graphs, finite images and marked convergence as in [R522](Yin_R_A0522_v1.md#finding). |
| [Finding](#finding) | [C578](../../claims/Yin_C_A0578_v1.md#statement) | Marker powers, detection, effective polynomial constants and all mixed halting products as in [R523](Yin_R_A0523_v1.md#finding). |
| [Finding](#finding) | [C579](../../claims/Yin_C_A0579_v1.md#statement) | Row embeddings, quotient maps, record times, word tests, soficity and mixed estimates as in [R524](Yin_R_A0524_v1.md#finding). |
| [Finding](#finding) | [C559](../../claims/Yin_C_A0559_v1.md#argument) | Uniform effective tests, realizable patterns, sofic factors, table embeddings and rank transfer as in [R503](Yin_R_A0503_v1.md#finding) and [R504](Yin_R_A0504_v1.md#finding). |
| [Finding](#finding) | [C575](../../claims/Yin_C_A0575_v1.md#effective-tests-and-the-universal-marked-quotient) | The interval in (5) with the squared sum of absolute coefficients as in [R520](Yin_R_A0520_v1.md#the-finite-tests). |
| [Finding](#finding) | [C466](../../claims/Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Decreasing rational majorants and the zero convention as in [R410](Yin_R_A0410_v1.md#the-determinant-condition). |
| [Finding](#finding) | [C555](../../claims/Yin_C_A0555_v1.md#two-generators-suffice) | Shift convention, finite extensions and unrestricted sofic bases as in [R499](Yin_R_A0499_v1.md#two-generators-effective-compactness-and-the-determinant). |
| [Finding](#finding) | [C555 on powers](../../claims/Yin_C_A0555_v1.md#the-determinant-family-and-changes-of-word-problem-degree) | Finite projections and the box calculation through each shift. |
| [Finding](#finding) | [C509](../../claims/Yin_C_A0509_v1.md#statement) | Rank differences in (1) on rectangular sections over the cyclic kernel as in [R452](Yin_R_A0452_v1.md#height-coordinates-and-rank). |
| [Finding](#finding) | [C476](../../claims/Yin_C_A0476_v1.md#statement) | Parts 1 and 3 with common determinant constant zero as in [R418](Yin_R_A0418_v1.md#finding). |
| [Finding](#finding) | [C561](../../claims/Yin_C_A0561_v1.md#the-two-universal-groups) | Inclusion in the fixed group via the free lists in (4) and the recursive embedding as in [R506](Yin_R_A0506_v1.md#finding). |
| [Finding](#finding) | [C495](../../claims/Yin_C_A0495_v1.md#the-sofic-radical-is-not-computably-enumerable) | Diagonal nonenumerability and the [game test](../../claims/Yin_C_A0495_v1.md#a-computable-test-of-the-action-on-a-finite-set) as in [R440](Yin_R_A0440_v1.md#finding). |
| [Finding](#finding) | [L1](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | [LL18 v3, Theorem 2.3(3), p. 10](../../literature/pdf/LL18--arxiv-v3.pdf#page=10) for complex coefficients and torsion-free powers. |
| [Finding](#finding) | [Rau22](../../literature/pdf/Rau22.pdf#page=108) | Problem 5.4.25, [Problem 6.4.7](../../literature/pdf/Rau22.pdf#page=118) and the first word problem numbering in §1.2.3.1. |
| [Finding](#finding) | [C556](../../claims/Yin_C_A0556_v1.md#statement) | Inclusion, conjugation and commutator comparisons as in [R500](Yin_R_A0500_v1.md#finding). |
| [Finding](#finding) | [C558](../../claims/Yin_C_A0558_v1.md#argument) | Both coloring implications and the congruence representations as in [R502](Yin_R_A0502_v1.md#finding). |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#conclusions) | Parts 2 and 3 for both incidences, finite index, amenable actions and additive nullities as in [R359](Yin_R_A0359_v1.md#rank-filtrations). |
| [Finding](#finding) | [C428](../../claims/Yin_C_A0428_v1.md#actions-on-finite-dimensional-spaces) | Separation by rational triangular representations as in [R370](Yin_R_A0370_v1.md#unipotent-extensions). |
| [Finding](#finding) | [C459](../../claims/Yin_C_A0459_v1.md#statement) | Equation (2) with trivial and cyclic amenable subgroups as in [R401](Yin_R_A0401_v1.md#coefficient-descent). |
| [Finding](#finding) | [C460](../../claims/Yin_C_A0460_v1.md#transfer-across-amalgamated-products) | Fixed common subgroup and independent mixed limits as in [R402](Yin_R_A0402_v1.md#filtration-limits). |
| [Finding](#finding) | [BCV24](../literature/BCV24/Yin_U001.md#bcv24-u001) | arXiv v1, Theorem 2.31 and pp. 31–33, effective game, perfect strategy and weak threshold only. |
| [Finding](#finding) | [EJZ10](../literature/EJZ10/Yin_U001.md#ejz10-u001) | arXiv v2, pp. 38–40, size-seven cover with the corrected ordering. |
| [Finding](#finding) | [AT26](../../literature/pdf/AT26.pdf#page=4) | Theorem 2.5 and [Proposition 4.5](../../literature/pdf/AT26.pdf#page=14) for the labeled approximation and bisections. |
| [Finding](#finding) | [BJ26](../../literature/pdf/BJ26.pdf#page=4) | Lemma 2.1 for the finite groups of allowed partial permutations on retained components. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups) | Journal pp. 467–468, Corollary 1.2(4) and discrete restriction to subgroups. |
| [Finding](#finding) | [ES05](../literature/ES05/Yin_U001.md#es05-u001) | arXiv v2, pp. 17–18, Theorem 5 with zero omitted and summed trace. |
| [Finding](#finding) | [ES10](../../literature/pdf/ES10--arxiv-v2.pdf#page=2) | Theorem 1 for the finite action images and cyclic amalgams. |
| [Finding](#finding) | [Chi14](../../literature/pdf/Chi14--arxiv-v4.pdf#page=6) | Theorem 3.9 for recursively presented torsion-free groups and Lemma 4.1 for totality. |
