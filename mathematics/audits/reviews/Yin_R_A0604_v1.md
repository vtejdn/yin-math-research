---
author: Yin
---

# Independent review of the two connected affine incidence constructions

## Finding

At 2026-12-15T16:44 UTC I found the full [statement of C653 v1](../../claims/Yin_C_A0653_v1.md#statement) proved by its [argument](../../claims/Yin_C_A0653_v1.md#argument) in Git blob `1b2151e9f697c9aa291e4a409c1c0af70ad0aba5`.
I was an independent agent for Yin with no role in developing either proof.
In an isolated context I first examined this fixed candidate, the [A0007 v4](../../tasks/Yin_T_A0007_v4.md#contract) and [A0008 v2](../../tasks/Yin_T_A0008_v2.md#contract) contracts, the necessary upstream mathematics and the cited sources.
I received no proposer discussion, defense or earlier verdict on the candidate.
I consulted the upstream reviews below only after forming my own findings.
This finding covers the two existence assertions and their stated consequences and limitations.
Neither hyperlinearity nor stable finiteness on a single copy is decided here, and Task completion lies outside this review.

### Direction spaces and avoidance probabilities

For fixed \(p\) and all sufficiently large \(q=p^h\), the estimates are uniform for every allowed \(D=\ell+1\).
In particular \(p\ne\ell\).
Twelve distinct Vandermonde vectors span \(Q^{12}\) and any smaller family is independent.
Consequently the kernel of a nontrivial additive character contains at most eleven whole index spaces.
On any remaining space two distinct hyperplanes would span it, so a uniform choice has containment probability at most \(q^{-139}\).
The union bound for sixty additional containments has exponent at most \(1680-60\cdot38<0\).

The lower set has density bounded below for fixed dimension, so the sampling probability is \(O(q^{-121})\) and variance is bounded by the mean.
The two tests in (3) have respective means at most \(O(q^{21})\) and \(O(q^{-19})\).
Taking \(C_0\) large in the first test absorbs its constant, and \(1680-1900<0\) suffices for the second.
For a pure replacement polygon, each witness plane meets the common affine span of the step directions precisely on its side.
Distinct sides of one label thus have disjoint planes, and components in the independent bundle planes force any intersection for different labels onto both sides.
The witnesses are distinct.
For \(s\) sides and \(t\) labels, closure leaves at most \(s-t\) free scalar steps after choosing the start and labels.
Each label occurs at least twice and at most \(\lfloor s/2\rfloor\) times, excluding three and five sides.
With \(D/q\) labels available and at most \(q^2\) witnesses per side, the deletion estimates relative to \(Nq^{-121}\) have exponents at most \(-19,-153,-389,-290\) for the pair, rectangle and two hexagon counts.
Deletion preserves (3), and counting intersections of \(C\) with the planes through holes gives (4).

By linear symmetry each direction in \(E_j\) is equally likely, so the expected operator averages exactly its nonzero translations.
Character orthogonality gives the two eigenvalues in the proof.
Conditioning on all other indices removes a singleton factor even inside an ordered product.
The remaining hundredth moment bound after normalization and the tail threshold has exponent at most \(1680-5000+3000=-320\).
At a nonhole the exceptional axis directions number at most 100 since their nonzero vectors are disjoint.
For other indices the hole probabilities are at most \(Jp_*\) with \(p_*\le2q^{-137}\), so the additional union bound has exponent at most \(1680-200\cdot15<0\).

In the mixed polygon count each generic index must recur by its nonzero \(E_j\)-component.
Between two occurrences of that index one can choose an arc with one or two intervening steps of other labels.
Their sum has either an uncancelled generic component or an independent replacement component outside \(U_j\).
This separates the variables and proves the product probability.
With one generic index all replacement labels must recur, and with two indices a lone replacement forces both into its bundle.
Two distinct replacement singletons are therefore impossible.
Cyclic nonadjacency leaves exactly the listed patterns.

I checked the counts with the starting generic occurrence fixed in \(C\).
Two different generic spaces intersect trivially, and three leave at most one scalar relation in their bundle directions.
For a single generic label with replacements both endpoints are restricted by (4), with only one bundle costing \(Jq\) instead of \(J\) in the rectangle.
For the mixed \(2,2\) and \(2\) row there are at most \(D^2/q\) choices of the other index and bundle.
Adjacency to a replacement costs at most \(Jq\) choices for the shared endpoint and \(q^{2b+2}\) for the free steps.
In the remaining order \(j,k,r,j,r,k\), fixing the first \(k\)-step and the two replacements determines the second \(j\)-coset.
Its two endpoints cost at most \(J^2q^2\), and closure then determines the remaining vectors and start.
Multiplication by the respective powers of \(p_*\) gives the displayed exponents in all ten rows.
In particular \(D^2q^{-223}\le Dq^{-122}\), so (5) holds throughout the range.

### Resampling and the point graph

Every meeting with \(\mathcal T\) in the stopped prefix is retained.
Attachment to a deepest overlapping node across the entire forest forces strictly larger depth for every earlier use of a shared variable.
All such earlier uses are retained, so depth and labels determine the exact table entries, which are disjoint between nodes.
The product probability bound needs no independence between the selected events in the log.
The disjoint root scopes permit sorting by distinct representatives, giving \(\binom Dr\) choices without a factorial.
Each child costs at most \(6\mu\) in summed weight.
The parenthesis encoding and \((1+\alpha/6)^D\le e^{k_0/6}\) give (6), with ratio \(O(q^{-1/2})\) and \(k_0\ge q^{78+1/2}\).
A union bound over all points permits simultaneous initial estimates and termination, since infinitely many resamplings would repeatedly meet some point.

In a slab with a hole, \(x,J_0x\) form a basis off the axis and determine the functional uniquely.
Each trade preserves degree at every nonhole by covering the points off the omitted parallel line once on each side.
Different labels cannot give coincident lines, and the two polygon exclusions cover all cycles shorter than fourteen after excluding four-cycles by affine intersection.
An unchanged variable on an initially hole-free slab preserves its line.
Each exceptional index costs at most \(2/D\) in absolute row sum even after compression.
Symmetry gives the same column bound, and the compressed constant projection differs by \(m/N\).
The resulting error is \(O(Dq^{-121-1/2}+q^{-30}+D^{-1}+q^{-121})\), less than \(\epsilon\) for large \(q\).
This proves (7), connectedness and the ordered-pair and deviation bounds in (8).

### Edge injections and words

After deleting the chosen incidence at each point, \(i_f(i_f-1)\le q(i_f-1)\) on used lines.
The cost in ordered pairs is at most \(2(q-1)|S|\), or \(3(q-1)|S|\) including the later slice exchange.
Since \(\epsilon=o(\omega)\) and \(D\omega\to\infty\), the excess of equations over nonzero unknowns is at least \(Ds|S|/8\) for \(s\ge\omega/4\).
Each fixed assignment prescribes independent nonzero incidence coefficients, and \(D\omega^2\ge q^{58}\) absorbs all subset and omission choices.
A local image of order \(\ell\) has one kernel direction, and a shared surviving line identifies the cyclic image subgroups, justifying the scalar test separately on each component.

In an inconsistent component the closing edge of a failed tree assignment gives a multiplier different from one around a walk based at any prescribed line.
The local decomposition transports exponents by the reciprocal multiplier.
Keeping the transported power first throughout the substitutions puts at most \(2|S|+2\) previously selected powers after it.
Left multiplication cancels the returned power and the scalar difference is invertible.
Two selected lines at one vertex already span its local group.
Thus a round costs at most \(10N\) in word length without commutation between vertex groups.

The compatible components together have fewer than \(\omega|V|/4\) points by combining assignments.
This gives \(z'\ge Dz/4\) when \(s\ge z/2\).
Otherwise counting selected incidences on \(C\) by \(t\le1+t(t-1)\) and (8) gives the stated growth.
Even allowing one vertical incidence per point in a slice, \(Dc\ge z_y/[4(D^{-1}+q(c+\epsilon))]\ge q^8z_y\) while \(c\le q^{-10}\).
Sixteen growth rounds would take \(q^{-21}\) past \(q^{101}\).
Above the cutoff the original transition probability into \(C\) outside \(C'\) is at most \(2/D\), including a possible missing horizontal line.
The squared deviations give first \(1-c'\le4\epsilon^2/c<1/2\) and then, once \(c\ge1/2\), the estimate \(1-c'\le16\epsilon^2(1-c)\).
Since \(46\cdot37>1680\), the final selection fits within 80 rounds in either dimension.

### Slice geometry and interpolation

The active count \(\lceil q^{203}/D^2\rceil\) lies within the available lower set since \(q<u\le q^3\).
The index bounds add to at most \(\lfloor(q-2)/2\rfloor\), and \(4\lceil u\rceil/u\) lies between three and six.
The constrained direction choices still have ambient dimension 1597.
Choosing each basis vector outside the preceding span for its own space gives failure exponents bounded by \(82+606+846-1597\) and \(4\cdot183+564-1597\), both negative.
Every additive character has the stated linear form representation by injectivity and counting.
For a nontrivial character, triviality on an unconstrained index space requires containment in the kernel of that form, with probability at most \(q^{-139}\).
The bound of 141 includes all 82 constrained indices.
The within-slice directness condition covers every list used above.
After fixing these spaces, separate existence in each slice suffices, and initial density and deletion permit exactly \(4N_0q^{-121}\) holes in each active one.

Before exchange the presentation splits as the free product of the slice groups, so retractions preserve an active factor and also allow killing all active factors.
Each removed partition covers its hole-free \(H_a\), and each point there gains exactly one vertical line.
The horizontal cut bound remains positive after losing at most \(q-1\) pairs per point.
Vertical moves connect the slices.
In any new short cycle two or three nonconsecutive vertical steps must use one coordinate.
With two, their projected last-coordinate lines coincide, forcing distinct horizontal base points \(x\) and nonzero horizontal displacements in both slices.
With three, the consecutive slice values around the cycle are pairwise distinct and each horizontal step is nonzero.
Directness across the at most four horizontal labels forbids cancellation between slices in both cases.

Within one slice each vertical incidence is a leaf with its own injection scalar.
After one slice is generated, each neighboring slice receives at least \(q^{1597}\) selected incidences, exceeding the threshold in proportion since \(1/q>\omega\).
The first slice and at most 82 subsequent steps give the exponent \(80\cdot83=6640\) in (11).
The 82 factors in each modified interpolation polynomial preserve its values at the holes and force vanishing on all vertical lines.
For sufficiently large \(q\) the doubled degree is at most \(q-2\).
Line sums therefore vanish, and deleting the hole columns gives the identity separately on every active block.
All inactive ranks are zero.

### Strict inequalities and consequences

At a point with \(c_v\) killed incident lines the local kernel has \(1+(\ell-1)c_v\) elements, including the cases of zero or all lines killed.
Any nontrivial image must stay below the incidence threshold globally in the first construction and in every slice in the second.
The bound per point after averaging is strictly below
\[
  \frac{1+(\ell-1)\omega}{\ell^2}
       =q^{-121}+\frac{1-q^{-121}}{\ell^2}<3q^{-121}.
\]
This gives (2) in the first construction and the required weighted bound after summing only active slices in the second.
For an arbitrary selected set below all applicable incidence thresholds, replacing the weights by one on the relevant points gives the same strict estimate.
Consequently equality at the weighted threshold in [C652](../../claims/Yin_C_A0652_v1.md#statement) already forces generation, with the respective \(M\) as stated.

I checked the interfaces against [C644 (4)–(5)](../../claims/Yin_C_A0644_v1.md#application-to-incidence-groups-and-their-quotients) and [C464](../../claims/Yin_C_A0464_v1.md#integral-elimination), reusing [R595](Yin_R_A0595_v1.md#the-two-witnesses-and-the-threshold) and [R406](Yin_R_A0406_v1.md#comparison-and-eigenvalue) for the unchanged comparisons.
The vertex averages have traces \(1/|\psi(K_v)|\) by equal fibres.
The strict deficit \(\eta\) gives logarithm \(-kh\eta\log p\) for \(p^k\equiv1\bmod\ell^2\) by the invertible block elimination with summed trace.
The matrix congruent to the identity modulo \(p\) has regular nullity at least \(h\eta\), contradicting affiliated invertibility.
For the [split inclusions](../../claims/Yin_C_A0652_v1.md#argument) I checked the hypotheses and reused [R603](Yin_R_A0603_v1.md#finding) for the full conditional result.
The word bound handles every heavy set before taking quotients, so the same exponent and matrix pair give the tensor augmentation ideal and persistence exactly when every coordinate image is nontrivial.
The reviewed C644 and C652 hashes are recovered by omitting the later assessment and restoring the initial decision link, and the C464 diff likewise changes only assessment material.

### Bounded powers and source scope

For a fixed retained coordinate set, the normalized regular dimensions agree under inclusions by the coset decomposition of the projected subgroups.
Conjugation preserves them, and the product law for independent coordinate choices gives permutation symmetry and the disjoint tensor and conditioning tests.
The cyclic complement sum has value \((3/4)(1-1/\ell)|F|\ge1\).
A coordinate polynomial equal to one at its hole stays nonzero on at least \(q/2\) further points per line through that hole.
The punctured lines partition the other points, leaving rank one on at least a third of each relevant space after hole deletion.
Hence \(m/T\le18q^{-121}\).
The empty coordinate choice alone gives at least \(4^{-a_0}T\) in each diagonal test for \(a\le a_0\).
This verifies consistency of precisely the listed numerical tests, without extending them to all projective comparisons or constraining the actual first failing power.

I checked [JZ26 v1, pp. 8–14](../../literature/pdf/JZ26.pdf#page=8) for the presentation, trivial local intersections, girth, lower set and interpolation.
I accept Proposition 3.1 and [Lemma 4.8, pp. 29–30](../../literature/pdf/JZ26.pdf#page=29) at the recorded scope, without reauditing the general development theorem or the analytic prime distribution input.
The headings on pp. 11 and 13 are **Lemmas** 3.4 and 3.5, despite the word “Proposition” in the proof on p. 14 and the initial decision's reference to them.
Their line sums and triangular interpolation apply as used.
[Section 4, pp. 21–29](../../literature/pdf/JZ26.pdf#page=21) supplies the parameter comparison, direction design, trades, witness counts, event patterns and slab partition.
I checked the modified estimates directly.
[Moser and Tardos, arXiv:0903.0544v3, §2, pp. 4–6](../../literature/pdf/MT10--arxiv-v3.pdf#page=5) gives the deepest attachment and table coupling for one witness tree.
The forest count and simultaneous point control are proved in C653.
I found no missing source premise for either construction.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0653_v1.md#statement) | Both connected constructions, image quantifiers, two deficit bounds, explicit word lengths, finite powers, persistence and numerical limitation. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0653_v1.md#argument) | Whole proof including (1)–(11), event counts, forest tail, expansion, injections, propagation, slice exchange, interpolation and bounded powers. |
| [Finding](#finding) | [JZ26 groups](../literature/JZ26/Yin_U001.md#the-group-before-the-stable-letters) | Colimit and Proposition 3.1 at girth fourteen. |
| [Finding](#finding) | [JZ26 parameters](../literature/JZ26/Yin_U001.md#the-matrix-identity-and-actual-parameters) | Lemmas 3.4 and 3.5, Theorem 3.6, Proposition 4.1 range and Lemma 4.8. |
| [Finding](#finding) | [JZ26 original](../../literature/pdf/JZ26.pdf#page=21) | Section 4 through p. 29 for the direction spaces, deletion, polygon counts, slab partitions and trades. |
| [Finding](#finding) | [Moser and Tardos](../../literature/pdf/MT10--arxiv-v3.pdf#page=5) | Section 2, Lemma 2.1, for the single-tree argument underlying (6). |
| [Finding](#finding) | [C644](../../claims/Yin_C_A0644_v1.md#statement) | Part 1, exact line count and strict determinant and evaluation obstructions. |
| [Finding](#finding) | [C652](../../claims/Yin_C_A0652_v1.md#statement) | Strict hypothesis on every nontrivial image, threshold, word bound, explicit exponent, defect ideal and persistence under all maps. |
