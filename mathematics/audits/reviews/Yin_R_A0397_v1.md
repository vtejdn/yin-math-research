---
author: Yin
---

# Independent review of rank denominators from diagonal projections

## Diagonal projections

At 2026-12-13T08:01 UTC I independently reviewed for Yin the [working-tree candidate dated 2026-12-13T07:56](../../claims/Yin_C_A0455_v1.md#decision-diagonal-projections).
I was assigned the entire statement, argument and source use, including the additional phase estimate.
I took no part in development and received no development discussion, draft, defense or earlier verdict on this candidate.
I first reconstructed the argument and reported initial findings before consulting the earlier reviews of its inputs.
I then checked the unchanged inputs and their applicability as specified below.

I find the four assertions, the extensions in (9)–(14) and the separate improvement in (15)–(16) mathematically supported.
In assertion 2 the hypothesis \(b(G^2)<\infty\) applies throughout the construction of the central family.
The extra hypothesis \(d(G)<\infty\) puts that family in the regular closure even on powers of infinite denominator.
The proof gives a strict growth threshold and supplies no general upper bound of that strength.

### The diagonal family

I checked [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) with [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations).
The coordinate map on the kernel of the defining finite system has the auxiliary kernel as its kernel.
At the identity cut the resulting difference of unnormalized nullities gives every regular-closure projection trace, and the converse uses the actual kernel projections.
Thus finite \(d(J)\) gives a positive rank gap even for scalar differences in \(R_J\), making \(R_J\) rank closed.
This bounds the size of any orthogonal family of nonzero scalar projections in \(E_J\) by \(d(J)\), including the families in the definition of \(b_{\mathrm{ab}}\).
For infinite \(d(J)\) the upper bound is automatic.

For a finitely generated subgroup of \(\Delta(J)\), intersection of the centralizers of its generators gives a center of finite index \(s\).
The [coset determinant](../../claims/Yin_C_A0399_v4.md#the-torsion-free-case-and-the-applications) kills a commutator product \(g\) and takes the central element \(g^s\) to \(g^{s^2}\).
Torsion-freeness makes every such \(g\) trivial, yielding abelianness without a countability restriction.
Conjugacy classes in a finite product are products of classes.

I used only the [subgroup inclusion of C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) checked in [R275](Yin_R_A0275_v1.md#actual-containment-and-noncommutative-induced-embeddings).
Replication on right cosets preserves spectral supports and relative inverses and preserves the trace at the identity, independently of any division-ring hypothesis.
It gives inclusion of the nullity groups and hence divisibility of finite denominators.
It also preserves rank limits.
This proves the two monotonicity assertions and applies to each embedding onto its diagonal image.

The supports generating \(L\) span its rationalization, so a prescribed finite independent sublist exists in the claimed range.
Each chosen projection has countable Fourier support by square summability and belongs to \(M_{L_0}\) by the trace-preserving subgroup expectation.
The common discrete subgroup \(L_0\) is countable, so its compact dual is metrizable and the finite-valued functions can be represented by Borel functions.
Every nonempty subset sum has Haar law by conditioning on all but one summand.
Consequently the pullbacks preserve null sets and agree on characters with the diagonal maps, hence on the von Neumann algebra by normality.
The products specifying (4) are projections in \(E_{G^k}\cap M_{L_0^k}\).
Their traces are exactly the probabilities of the corresponding lists.
This proves \(N_k\le b(G^k)\).

### Avoidance and entropy

A nonzero coefficient at \(h_i\) detects a translation through the multiplier \(\chi_{h_i}(z)-1\).
The binary coordinate difference has absolute value at most the indicator of a change in the list.
The joint law of the independent characters is Haar on the torus because every nonconstant monomial has integral zero.
This proves (5) with a fixed constant even if some coefficients are very small.

For (6), an independent row submatrix has a nonzero maximal minor.
The adjugate makes its transpose injective on tuples of frequencies by torsion-freeness.
More generally, for a row outside the span of the rest, an integer column combination separates it from those rows.
Thus in every nonzero joint character moment the frequency on this row vanishes, and the joint moment factors against its Haar marginal.
Characters determine measures here since their span is a conjugation-stable algebra separating points and containing constants.
The centered moment term vanishes even if all the remaining rows are dependent.

For each remaining matrix, a coordinate vector in its column space would separate just such a row.
Hence each coordinate functional on the annihilator of the column space is nonzero.
Their product is a nonzero polynomial over the infinite field \(\mathbb Q\), so one annihilator vector has all coordinates nonzero.
After flipping the bits with negative weights, the permitted subsets have a common positive-weight sum.
They meet a random maximal chain at most once, giving the middle binomial bound by summing the visit probabilities.
A projection to \(t\) independent coordinates also bounds their count by \(2^t\).
The possible column spaces are drawn from spans of subsets of a fixed \(m\)-cube, independently of \(n\).
The normalized central binomial coefficients tend to zero by the displayed product, so the even \(m\) can be fixed using \(a\) alone.

In absolute value the \(t\) independent factors give at most \((2\delta)^t\), and all other factors cost at most one, including repeated rows.
For \(N=2^n\) and \(N\delta\ge1\) the rank-\(t\) bound after division by \((N\delta/2)^m\) is a constant times
\[
  N^{-\max(m-t,a)}\delta^{-(m-t)}.
\]
If \(m-t\ge a\), use \(N\delta\ge1\).
Otherwise use \(\delta\le1\).
The avoidance event forces the requisite deviation since \(N-1\ge N/2\), and the trivial bound covers \(N\delta<1\).
This gives the advertised uniformity in the group and the measurable set.

For (7) the collision experiment uses the same past for both samples.
The change \((x,x')\mapsto(x,x'-x)\) preserves product Haar measure independently of that past.
On fixing the transformed pair the avoidance set has measure \(d_f(z)\), and discarding the comparison with the empty subset can only increase the probability.
The first interval in (7) costs \(O(N^{-r})\) by (5), including the zero set.
The remaining intervals cost \(O(2^{-j}N^{-r})\) each because \(a=r+1\).
For a finite distribution the negative logarithm of its collision probability bounds entropy from below by concavity of the logarithm.
Convexity of the negative logarithm then gives the lower bound \(r(i-1)-O(1)\) after averaging over the exact past.
Earlier rows are functions of this past, so conditioning on them instead only increases entropy.
The chain rule, nonnegativity in row one and the upper bound by the logarithm of the support give (8) for every \(k\).
For infinite rank one fixes any \(r\) before taking the lower limit in \(k\), and only then lets \(r\) increase.

### Centrality, comparison and the ring conclusions

A finite bound on the number of disjoint nonzero projections in the commutative algebra of the square bounds every finite Boolean subalgebra by \(2^{b(G^2)}\) elements, hence bounds the whole projection set.
Conjugation on the first coordinate sends \((h,h)\) to \((ghg^{-1},h)\), with the second coordinate preventing cancellation.
The common stabilizer of the chosen diagonal images is exactly \(C_G(L_0)\), of finite index by finiteness of the orbits.
All the conjugates in the larger power still commute by normality and abelianness of \(\Delta^k\).
Adjoining them refines the original partition into at least \(N_k\) atoms.
The power of the normal core fixes every generator of this new Boolean algebra.
Thus taking orbit sums loses at most \(k\log [G:H_0]\) in the logarithm and yields central projections since they commute with the group.
All operations are finite on each power.
When \(d(G)<\infty\) they start in \(R_G\), and when \(d(G^k)<\infty\) the trace gap splits the regular module into finitely many minimal ideals as in C399.
Nonzero orthogonal central projections select disjoint nonempty sets of simple factors.

Under (2), a nontrivial \(L\) would give \(r=1\) in (1), a contradiction.
A central projection in \(E_G\) is supported on \(\Delta\) by square summability and invariance on conjugacy classes, hence is scalar.
I checked the [rank limits](../../claims/Yin_C_A0417_v1.md#operations-and-limits) and [comparison](../../claims/Yin_C_A0417_v1.md#center-valued-comparison) with [R359](Yin_R_A0359_v1.md#rank-filtrations).
The three-term inverse identity bounds the rank distance of relative inverses by three times the original distance, also for rectangular matrices.
Finite joins therefore belong to the rank closure, and increasing finite subjoins approach the full join in rank since the distance is the trace difference.
The join of the conjugates of all coordinate range supports is the smallest central projection supporting the matrix projection.
Every nonzero one consequently has full central support.
These steps use the absence of nontrivial central projections directly, without assuming agreement of filtrations.

In the maximal matching argument the unions of chains qualify and normality preserves the difference of the center-valued traces on subtracting the joins.
If both remainders survive, two entries have overlapping central supports.
Vanishing of every product through one group element would imply vanishing through the whole von Neumann algebra by weak density, contradicting overlap since the span of the algebra acting on the second range is dense in its central support.
Connecting the appropriate column and row gives a nonzero rectangular product.
Its supports belong to the rank closure and have equal center-valued traces by polar decomposition on each central cut.
This contradicts maximality.
Comparison in arbitrary sizes now excludes distinct spectral values by choosing a positive rational between them.

I checked [C409, (2)–(3)](../../claims/Yin_C_A0409_v1.md#decision-reviewed-nilpotence-index) with [R351](Yin_R_A0351_v1.md#nilpotence-index).
At \(H=G\) the quotient is free of rank zero and \(Z(M_H)^G=Z(M_G)\).
All characters now read the same additive group \(\Lambda(G)\), since every group-ring kernel projection is over \(E_G\).
If \(d(G)\) is finite the uniform grid is available and the maximum character denominator is \(d(G)\).
Conversely finite \(\iota(R_G)\) gives such a grid, forcing finite \(d(G)\).
This gives equality also at infinity, with zero contributing index one.
The overlapping-support count of C409 is distinct from \(b(G)\) here.

In the finite case a central block idempotent equals its range projection since it commutes with it.
There is just one block.
In size \(s\) the equivalent elementary summands have rank \(1/s\), and diagonal reduction over the division ring gives only multiples of \(1/s\) in all matrix sizes.
The trace group equality gives \(s=d(G)\).
The sole block identity belongs to \(D_G\), giving condition 2 in [C412](../../claims/Yin_C_A0412_v1.md#a-test-on-matrices-over-the-original-group-ring).
I reuse [R354](Yin_R_A0354_v1.md#from-inequalities-to-actual-inverses) for the implication to condition 1.
For \(x\in D_G\) of positive rank, a group-ring multiplier compresses \(s\) copies of \(x\) to \(s\operatorname{rk}(x)\) columns with full column rank and the same left support.
Gram inversion by positive pivots recovers its support in \(D_G\), yielding relative inversion by taking the kernel projection as well.

For [A0003](../../tasks/Yin_T_A0003_v3.md#contract), the original [R165](Yin_R_A0165_v1.md#group-algebra-criterion) is a self-review.
I checked [C131 v1](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected) and the [later independent verification](Yin_R_A0172_v2.md#free-factors-sources-and-limits).
The [epimorphism and dominion statements](../literature/JZ19/Yin_U001.md#epic-rank-linearization) give exactly the equalizer \(R_G\) in the affiliated tensor square over the group algebra.
Word balancing includes inverses by telescoping.
Clearing both outer legs including the same \(u\) and negating the finite-rank tuple gives \(sP_e b-aP_e t\).
Conversely both \(L^2\) legs of a finite-rank tensor belong to the affiliated ring, and balancing and canceling \(s,t\) gives the equalizer identity.
Thus for each finite generating marking and every affiliated input the existential criterion detects \(D_G\) when the closures agree.

### Different powers, sections and the boundary coefficient

The direct use of (1) at \(G^m\) only supplies the coefficient \(1/(2m^2)\) for one frequency.
For (9)–(11) the independent frequencies can again be selected from the indicated generators, allowing repeated projections and different \(m_j\).
Each chosen tuple coefficient is the integral of the first-coordinate coefficient against the remaining conjugate character, so the first-coordinate coefficient is nonzero on a set of positive measure.
Allocating separate auxiliary coordinates makes the intersection of these requirements have positive product measure.
This includes the one-point auxiliary space when \(m_j=1\).

The embeddings are injective by disjointness of positions within each source, and use one common abelian subgroup on the first \(n\) coordinates.
On the remaining coordinates there is just one prescribed subgroup per position.
Thus the resulting list has the stated product Haar model.
For every \(n\) there are finitely many possible list values, so Fubini discards only a countable union of null sets of parameters to exclude all globally null values on all sections under consideration.
Choose one remaining parameter tuple satisfying the coefficient requirements.
The entropy argument applies to these fixed binary functions and every positive-probability value survives in the full model.
No inclusion of a section projection in a smaller rank closure is needed.
The loss \(c=\sum_j(m_j-1)\) is fixed, so replacing \(n\) by \(k-c\) costs only \(O(k)\) in either quadratic estimate.
The finitely many smaller \(k\) are covered by increasing the linear constant.

A nontrivial projection has a nonidentity frequency, which can be moved to the first coordinate by permutation.
For \(b\) every coordinate belongs to \(\Delta\), while for \(b_{\mathrm{ab}}\) the coordinate images of any one abelian subgroup are abelian.
This proves the two alternatives and removes the dependence on \(m\).
Having \(b(G^m)=1\) on each power excludes nontrivial central projections there and gives the same comparison on each power.
Under (12), relative inversion and the absence of proper nonzero support projections make each commutative intersection with \(U_B\) a field.
A finite lower limit for the denominator ratio forces every fixed power to have finite denominator by monotonicity, giving the additional closure equalities under the stated strict bound.
No identification with an ordinary fraction field follows.

For (13), infinite \(b(G)\) is immediate.
Otherwise the same finite Boolean count lets all projections enter one list.
The quotient \(L/L_1\) is infinite torsion, and its finite subgroups generated by the selected support frequencies have unbounded orders by directedness.
For fixed \(L'\) the restriction from its dual torus to that of \(L_1\) has kernel of size \(q=[L':L_1]\).
All the generators of \(L'\) used here have nonzero coefficients somewhere in the list.
Their bounds force the restricted point into a shrinking neighborhood of the identity.
Intersect that neighborhood with the preimage of the original \(r\) arc constraints.
Its \(q\) disjoint kernel translates, for sufficiently small \(v\) depending on \(L'\), lie in the same preimage of measure at most \(Cv^r\) with \(C\) independent of \(q\).
Restriction of Haar measure is Haar by the character test.
Taking the upper limit in \(v\) before allowing \(q\) to grow gives (14).
The normalized dyadic contributions tend to zero termwise and have the same summable majorant, so the normalized collision probability tends to zero.
Its negative logarithm tends to infinity, and the averages of these entropy gains do too.
This proves (13) independently of (16).
The subsequence bound first excludes larger rank by (1), then excludes nonfinite generation at equality by (13).
The common subgroup can be \(L\) itself, with finite-index centralizer by the square argument.
For positive \(r\), (16) in fact rules out equality under that particular subsequence bound.

### Recovery of phases

For either quantization, the signed error is \((1/2-\{M\theta+U\})/M\) modulo one.
Conditionally on the entire input vector its law is a fixed product of uniform laws, proving independence of the errors from the inputs.
Condition on \(X_i\) and the other errors for the chosen frequency, leaving the shifts themselves out of this conditioning.
With \(Y_S=\sum_{s\in S}X_s\), each summand is then
\[
  e^{-2\pi\mathrm i\sum_{s\in S}\eta_{s,l}}\,
  p_j(Y_S+aX_i)\overline{\chi_{h_l}(Y_S)} .
\]
Distinct nonempty subsets give distinct nonzero binary rows, any two of which are linearly independent over \(\mathbb Q\).
Thus the \(Y_S\) are pairwise independent Haar points conditionally.
Translation gives the factor \(z^a\), and excluding the empty set gives the subtraction of one inside \(W\).
The conditional variance is at most \((2^n-1)2^{-2n}\) for each \(A_a\) separately.
No independence between \(A_0\) and \(A_1\) is needed.

The product bound gives \(|W|\ge (1-1/(2\rho_4))\rho_M^n\) for \(n\ge1\).
The minimizing angle is measurable by normalizing the ratio when defined and nonzero, with the specified tie choice otherwise.
Comparing its residual with the residual at \(z\) gives the stated factor two without dividing by the random \(A_0\).
For circle distance \(t\le1/2\), the chord \(2\sin(\pi t)\) is at least \(4t\).
Taking conditional second moments and then averaging proves the unconditional error bound.
The predictors use the list, actual indicated bins and shifts, with no need to observe the errors used in the variance calculation.

At the first stage \((k+4)(\sqrt2\rho_4)^{-(k-1)}\) stays bounded.
At the second stage \(\rho_{k+4}^{-(k-1)}=O(1)\) and \(2^{m-(k-1)/2}\le\sqrt2\).
A common shift changes the bin distance bound by at most one unit beyond the scaled arc distance, including wraparound.
Thus each shortest signed offset has uniformly bounded first absolute moment.
The weights \(2^{-|j|}\) on the integers sum to three, giving the entropy bound by concavity of the logarithm.
Given each predictor, its offset recovers the actual bin.
Conditional entropy is bounded by the sum of the unconditional coordinate entropies even with dependence among offsets.
The first array costs at most \(2rk\) bits, and each subsequent array costs \(O(k)\) using the preceding actual array.
The shifts are independent of \((B,F_k)\), proving (15).

The bins of the original independent phases have entropy \(rkm\).
Conditioning on the exact past reveals the previous rows and their bins, and future bins are independent of the past, present bin and present row together.
Hence the row estimate from (7) loses at most \(rm\) bits for the present bin.
Combining with nonnegativity gives at least \(r\binom{k-m}{2}-O(k)\) conditional bits in total.
Since \(km+\binom{k-m}{2}=5k^2/8+O(k)\), subtracting (15) proves (16).
The section argument above transfers the coefficient to (3) and both strict thresholds, without requiring any uniform lower bound for coefficients over different sections.

### Source completeness and limits

I find the source evidence adequate for these uses.
I checked the [journal original of Erdős, Theorem 1, p. 898](../../literature/pdf/Erd45--journal.pdf#page=1) and the [inspection](../literature/Erd45/readme.md#interval-theorem).
After changing from bits to signs one can rescale by the smallest absolute weight and enclose a single prescribed sum in the open interval of length two.
The attribution to its antichain argument is accurate.
The candidate proves the counting bound directly and develops the higher moment estimate separately.
I checked [KLS17, Definition 1.9, p. 662](../../literature/pdf/KLS17.pdf#page=4) with the [source unit](../literature/KLS17/Yin_U001.md#finite-conjugacy-center-and-finite-normal-subgroup).
The torsion-free case has least common multiple one, and the finite conjugacy center can still contain infinite-order elements.
Only the comparison is used, with no reliance on a conjectural implication.
The [finite-dimensional comparison in C412](../../claims/Yin_C_A0412_v1.md#finite-dimensional-unitary-representations) concerns central projections under a finite denominator.
The new estimate does not need such representations.

For the Fourier identification I checked [Deninger, arXiv v1, pp. 4–5](../../literature/pdf/Den09.pdf#page=4) with the [source inspection](../literature/Den09/Yin_U001.md#group-algebra-and-the-exact-mahler-interface).
For a discrete abelian group the symbol is the transform of the image of the identity vector, with trace given by Haar integration.
Left translation by \(h\) therefore gives \(\chi_h\), whereas the source's right action by \(h^{-1}\) gives its conjugate.
For the Smith normal form calculation I checked the [retained printing](../literature/Hun74/readme.md#yin-edition) of Hungerford, [Theorem II.2.1, p. 76](../../literature/pdf/Hun74.pdf#page=102) and [Theorem II.1.6, p. 73](../../literature/pdf/Hun74.pdf#page=99).
The finitely generated torsion-free \(L'\) is free and the nonzero full-rank subgroup \(L_1\) has a basis of integer multiples of an ambient basis.
The product of these positive multipliers is both the index and the kernel size on the dual tori.

I accept the established background statements at these scopes and the earlier source evidence for the unchanged inputs.
I did not re-audit the underlying general theory of Fourier analysis, affiliated operators or the proofs of the structure theorems.
I assessed neither priority nor formalization.
The result leaves open whether every torsion-free group has the required small growth and whether constant nullities must be integral.
It does not settle [A0001](../../tasks/Yin_T_A0001_v1.md#contract) or the unrestricted deletion question.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Diagonal projections](#diagonal-projections) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Diagonal projections](#diagonal-projections) | [Statement](../../claims/Yin_C_A0455_v1.md#statement) | All four assertions, the abelian subgroup and finite-rank refinements and the separate five-eighths threshold. |
| [Diagonal projections](#diagonal-projections) | [Argument](../../claims/Yin_C_A0455_v1.md#argument) | Whole proof (1)–(16), including all powers, entropy and phase recovery, sections, center-valued comparison and closure conclusions. |
| [Diagonal projections](#diagonal-projections) | [Rank groups](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Coordinate formula (8), trace groups, the finite gap and semisimplicity. |
| [Diagonal projections](#diagonal-projections) | [Finite conjugacy](../../claims/Yin_C_A0399_v4.md#the-torsion-free-case-and-the-applications) | Finite-index center and determinant for finitely generated subgroups of the finite conjugacy center. |
| [Diagonal projections](#diagonal-projections) | [Rank closure](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Relative inverses, approximation, arbitrary joins and finite-denominator closedness. |
| [Diagonal projections](#diagonal-projections) | [Subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Trace, actual affiliated inverses and supports for embeddings onto the image. |
| [Diagonal projections](#diagonal-projections) | [Central support comparison](../../claims/Yin_C_A0417_v1.md#center-valued-comparison) | Comparison from trivial central projections, arbitrary sizes and constant center-valued traces. |
| [Diagonal projections](#diagonal-projections) | [Nilpotence index](../../claims/Yin_C_A0409_v1.md#decision-reviewed-nilpotence-index) | Overlapping supports, (2)–(3) with the whole group as subgroup and the finite and infinite cases. |
| [Diagonal projections](#diagonal-projections) | [Block criterion](../../claims/Yin_C_A0412_v1.md#a-test-on-matrices-over-the-original-group-ring) | Condition 2 implies condition 1 at a single block of finite denominator. |
| [Diagonal projections](#diagonal-projections) | [Unrestricted equation](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected) | Detection of the regular closure for every affiliated input, with existential witnesses in each finite marking. |
| [Diagonal projections](#diagonal-projections) | [Antichains](../literature/Erd45/readme.md#interval-theorem) | Journal Theorem 1, p. 898, attribution for the equal-sum argument. |
| [Diagonal projections](#diagonal-projections) | [Finite conjugacy subgroup](../literature/KLS17/Yin_U001.md#finite-conjugacy-center-and-finite-normal-subgroup) | Journal Definition 1.9, p. 662, for comparison only. |
| [Diagonal projections](#diagonal-projections) | [Fourier transform](../literature/Den09/Yin_U001.md#group-algebra-and-the-exact-mahler-interface) | Abelian group algebra, multiplication symbols, trace and choice of translation convention. |
| [Diagonal projections](#diagonal-projections) | [Subgroup bases](../../literature/pdf/Hun74.pdf#page=99) | Theorem II.1.6 for diagonalization of the full-rank inclusion in (14). |
| [Diagonal projections](#diagonal-projections) | [Finitely generated abelian groups](../../literature/pdf/Hun74.pdf#page=102) | Theorem II.2.1 at the finitely generated torsion-free subgroup in (14). |
