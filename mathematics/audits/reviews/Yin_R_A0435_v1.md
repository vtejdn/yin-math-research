---
author: Yin
---
# Independent review of the recovery of point stabilizers from vector-valued colorings

## Finding

Reviewed at 2026-12-13T21:08 UTC for Yin.
I worked in a separate agent context and took no part in developing the proof.
I received the [candidate of 2026-12-13T21:04 UTC](../../claims/Yin_C_A0493_v1.md#decision-initial), its locator and hash, the review scope and the applicable instructions.
The unfiltered Git blob hash was `740723fa1c3144e3a56a47399e9b374dc7cd9c4b`.
I formed my first findings from the candidate, the [original question](../../tasks/Yin_T_A0007_v1.md#contract) and the original source passages without proposer dialogue, defenses or earlier proof verdicts.
I subsequently consulted examples of review records and compared earlier uses of the decomposition.
I rely on no previous project proof finding.

**The whole argument establishes (3) under the stated hypotheses.**
The color may depend on the point, and one color works there for the entire prescribed list.
This proves a conditional extraction result.
Neither existence of the input colorings nor a resolution of the determinant question follows from this review.

### Source and passage to the finite groupoid

I checked Alekseev and Thom, arXiv:2608.05362v1, §§2–4, against the fixed candidate.
The free group convention on p. 3 matches the word tests in the statement, and the displayed displacement inequality gives property (T) for the finitely generated group.
Theorem 2.5 gives the edited generator permutations on the same vertices, with an invariant exceptional set of negligible relative size and a common positive expansion constant elsewhere.
Enlarging the radii in Lemma 3.4 to at least the scale index before applying Lemma 3.2 preserves every smaller ball test.
The diagonal choice on pp. 9–10 hence gives a uniform vanishing failure fraction on the retained objects for each fixed relation, with no bound needed over all relations at a fixed index.
Removing the other components leaves invariant sets for the edited generators.
For each other permutation only points sent into the deleted set need a new image on the retained set.
Completing the bijection there, and using its inverse for the reverse step, costs a vanishing fraction in either direction.
Pulling the exceptional sets back along a fixed finite path proves preservation of (2) and of the commutator bounds.

I checked the scale and product estimates in Lemma 3.4 and the groupoid operations in Definitions 4.1 and 4.3 and Lemma 4.2.
In the notation of AT26 a raw product has the three bounds \(K\varepsilon_n\) by Lemma 3.4(iii).
Improvement costs at most \(r_n\) and replacing the improvement by the chosen representative costs at most \(q_n\), both in the original source component.
Undefined points already count as disagreements.
Thus (4) holds uniformly for all composable arrows.
An arrow \(C\rightarrow D\) gives \(1-\varepsilon_n\le |D|/|C|\le(1-\varepsilon_n)^{-1}\) by injectivity and the two defect bounds.
Within a connected family this applies to a single representative of the resulting arrow even for objects joined by a long path.

In the proof of Proposition 4.5(c) the forward and backward majority choices make an injection on objects of asymptotically full vertex weight.
The summed commutator defects and missing range fractions allow the fixed cutoff of Proposition 3.3, followed by improvement at the common scale.
There is no requirement that the commutator errors decay faster than \(\varepsilon_n\).
Completion within each connected family then supplies a total bisection.
This applies separately to the finitely many generators of \(F(B)\).
Writing \(e_n=q_n+r_n\), Proposition 4.5(a) and the identity representative give an inverse error at most \(e_n\) by multiplication with the inverse bisection.
For a fixed nonempty word of length \(k\), bi-invariance of normalized Hamming distance bounds the product error by the sum of the signed letter errors plus \((k-1)e_n\).
Passing back to partial maps costs at most \(\varepsilon_n\) more.
This gives precisely the weighted estimate (5), without asserting uniformity in the source object at this stage.

### Check of the boundary estimate used in AT26

I compared the use of [Kun and Thom, arXiv:1901.03963v3, §2 and Proposition 3.3](../../literature/pdf/KT19--arxiv-v3.pdf#page=6) in AT26, pp. 7–9, with [Kun, arXiv:1606.04471v5, Proposition 11](../../literature/pdf/Kun16.pdf#page=6).
Those formulations include the identity among the generators and use undirected graphs.
AT26 needs a constant \(c\) such that, for each \(\alpha>0\), sufficiently large correct rooted balls at all points of \(T\) ensure a set \(U\) with
\[
        |\partial_S U|\le \alpha |U|,\qquad
        |U\triangle T|\le c|\partial_S T|.
\]
I checked this estimate with outgoing boundaries under the permutation convention of C493.

If that bound failed with constant \(40/\kappa^2\) for some fixed positive boundary tolerance, take counterexamples with correct rooted radii tending to infinity on the nonempty sets \(T\) in question.
Normalize counting measure by \(|T|\), let \(z\) be the ultraproduct vector of \(\mathbf1_T\) and write \(\lambda\) for the ultralimit of \(|\partial_S T|/|T|\).
Every fixed translate is supported in a bounded neighborhood of \(T\), where every fixed relation eventually holds.
The closed span of the translates therefore carries a representation of \(H\).
The projection of \(z\) onto the invariant vectors has squared distance from \(z\) at most \(2\lambda/\kappa^2\), by the displacement inequality on the orthogonal complement and equality of entering and leaving counts for each permutation.
Choose real representatives \(f\) of the projection.
For thresholds in \([1/3,2/3]\), the sets \(\{f>t\}\) differ from \(T\) by at most \(9\|f-\mathbf1_T\|_2^2|T|\) points.
Their average outgoing boundary is \(o(|T|)\) along the ultrafilter.
Indeed, for each generator a crossing contributes over an interval of length at most the absolute edge difference of \(f\), and the starting point has \(f>1/3\).
This region has size \(O(|T|)\) by the norm bound, so Cauchy–Schwarz and invariance give the estimate.
If \(\lambda=0\), \(T\) itself eventually works along the ultrafilter.
Otherwise \(\lambda\le\kappa^2/40\), since the empty set would work for any larger boundary ratio.
The limiting upper bound \(18\lambda/\kappa^2<1/2\) for the relative symmetric difference then gives sets of size at least \(|T|/2\) satisfying both required bounds, a contradiction.
This checks the convention for the local improvement input without relying on the numerical coefficients in those earlier sources.

### Transport and separation of rows

The sum of the finitely many global errors divided by the proposed \(\delta_n\) tends to zero.
Markov's inequality and averaging give a connected family with negligible bad vertex fraction, even if that family has small absolute weight.
The size comparison converts this into a negligible fraction of objects.
Composition gives equal nonzero cardinalities for all the sets of arrows from \(C_0\) to these objects.
Consequently the uniform distribution on \(P\) has the required good fraction.
On a good target, expansion summed over every color class except a largest one bounds the minority fraction by \(|S|\delta_n/h\).

A target error of relative size \(\delta\) pulls back under \(\theta(u)\) to a fraction at most \(\delta |C|/|C_0|\), in addition to the uniform domain loss.
Intertwining for an inverse generator follows by changing the source variable by the inverse permutation.
The union bound for fixed words therefore gives (6).
In (7), (5) is used on the target of \(u\) and (4) on \(C_0\).
These bounds hold even if the new target is bad.
The first line uses the same permutation of \(C_0\) for every \(u\) and fixed signed letter.
The last line uses vector inequality and loses only the exceptional and minority fractions.
All estimates are uniform per arrow, with no sum over the possibly growing number of arrows.

For each pair the two versions of (6) imply approximate invariance of the law of \(D\) under every element of the fixed finite linear group.
Transitivity on nonzero vectors gives each one mass \(p/(2^r-1)+o(1)\), uniformly because the group and vector space are fixed.
At most \(2^a-1\) nonzero vectors are supported on \(I_s\).
Only these can leave \(E\) off the exceptional set, and the entry count equals the exit count, which verifies the factor two in (8).
In the Hilbert space ultraproduct the relations act trivially on each bounded translate of the centered indicator by the uniform relation tests.
Continuity extends this to their closed span.
For (9), the median makes both supports small enough to integrate the boundary inequality.
Cauchy–Schwarz gives the factor \(2\sqrt{|S|}\) before squaring, and the squared increments of the two parts sum to at most the squared increment of the original function.
Centering then gives the claimed inequality, including for complex functions by splitting into real and imaginary parts.
It persists on the whole closed span, so no invariant component of the centered indicator remains.

Its limiting squared norm is \(p_*(1-p_*)\).
For \(p_*>0\) the resulting inequality gives \(1-p_*<1/4\) by (1), including \(a=0\).
A maximizing pair of distance at most \(3/4\) exists since identical pairs qualify.
Its ultralimit must be zero, proving the uniform diameter bound.
Twice this diameter bound is eventually below \(3/4\), giving transitivity.

### From equivalence classes to an unweighted action

Common precomposition in (7) preserves distances up to a uniform vanishing error.
Hence classes of small diameter have images in one class, and two different classes cannot have a common image of small diameter.
This proves that the maps \(T_b\) are partial bijections, and reversing an actual arrow step gives precisely the inverse partial bijection.
No equality of colors between representatives is needed.
Only finitely many intermediate words occur when paths are read from right to left, and each permutes \(P\).
Thus the total mass of classes without a witness in \(P_1\) is negligible.
At each witnessed class one representative determines a single color and every prescribed path for it ends at \([wu]\).
The two final comparisons in (7) decide return and departure simultaneously.

For a defined step \(i\mapsto j\), injectivity on arrows gives \(d_i\le\min(m_i,m_j)\).
The loss over the integer thresholds is exactly \((m_i-m_j)_+\le m_i-d_i\).
An undefined step costs all \(m_i\) thresholds and has \(d_i=0\).
The deficits therefore sum to at most the number of arrows leaving \(P_0\), which is at most \(|P\setminus P_0|\) for each signed letter.
Summing also the unwitnessed counts and dividing by \(\sum_t|Q_t|=|P_0|\) gives one nonempty slice controlling all losses together.
Restriction respects inverse pairs, and each permutation completion extends the chosen partial map with the required inverse.
Every occurrence of a missing step excludes at most its own missing fraction of starting points because the already traversed path acts by a permutation.
The total number of occurrences is fixed.
Empty paths require no step and always return.
The error tends to zero along the ultrafilter, so an actual finite action has error strictly below any given positive tolerance.

### Source coverage and limits

I accept the listed AT26 results at their stated scopes and found no unresolved source input for the argument.
I checked the cited statements and the scale, composition, approximation and boundary estimates above.
I did not re-audit the underlying expander decomposition theorem or every proof in the three external works.
No ergodicity assumption, stability correction for the full group or uniformity over growing word lists is used.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0493_v1.md#statement) | All quantitative hypotheses and simultaneous fixed and moved point tests with one color per successful point. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0493_v1.md#argument) | Whole proof from the edited approximation through the row distance gap and the unweighted finite action. |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A0493_v1.md#decision-initial) | Exact open candidate, argument and selected inputs at the reviewed revision. |
| [Finding](#finding) | [AT26, Definition 2.1](../../literature/pdf/AT26.pdf#page=3) | ArXiv v1, pp. 3–4, free group convention and outgoing boundary normalization. |
| [Finding](#finding) | [AT26, Theorem 2.5](../../literature/pdf/AT26.pdf#page=4) | Labeled expander decomposition on the same finite sets for the Kazhdan group. |
| [Finding](#finding) | [AT26, Lemmas 3.2 and 3.4](../../literature/pdf/AT26.pdf#page=7) | Pages 6–10, partial map defects, component tests, scale selection and improvement of composable maps. |
| [Finding](#finding) | [AT26, Definitions 4.1 and 4.3 and Lemma 4.2](../../literature/pdf/AT26.pdf#page=11) | Pages 11–12, groupoid operations, equivalent representatives, bisection products and completion. |
| [Finding](#finding) | [AT26, Proposition 4.5](../../literature/pdf/AT26.pdf#page=14) | Pages 12–15, Lemma 4.4 and parts (a) and (c) for centralizing permutations and their fixed products. |
| [Finding](#finding) | [KT19, Proposition 3.3](../../literature/pdf/KT19--arxiv-v3.pdf#page=6) | ArXiv v3, pp. 4–6, source convention for the boundary estimate in AT26 Proposition 3.3. |
| [Finding](#finding) | [Kun16, Proposition 11](../../literature/pdf/Kun16.pdf#page=6) | ArXiv v5, pp. 3–6, comparison of the local boundary estimate and generating set conventions only. |
