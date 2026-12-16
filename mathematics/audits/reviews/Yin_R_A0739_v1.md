---
author: Yin
---

# Independent review of superlinear logarithmic loss on a fixed pair

## Finding

At 2026-12-16T13:34 UTC I found the full [C787 v1 proposal](../../claims/Yin_C_A0787_v1.md#decision-initial) at Git blob `65c71de987a8de3fc5e6db14d477cea4413a83ec` proved.
I worked for Yin as an isolated reviewer with no role in developing or repairing the proof.
I received the fixed target and review scope without development dialogue, defenses or earlier verdicts.
I formed and reported my initial findings from the proposal, the mathematical inputs and the source evidence before reading the independent findings on the inputs.

Both fixed pairs satisfy (1) along unbounded sizes.
The loss rules out all five tests of C774 in each class, including the bound with logarithmically weighted translation counts.
The proof allows arbitrary scalar integers and establishes no divergence of a single logarithmic integral or failure of a uniform bound for one fixed template.

### The central generator

The three types make every closed triangular cell embedded, even with parallel edges.
The chains of faces distinguish the barycenters of those edges.
At the old vertices the two angular circuit bounds are \(4\pi/2\) and \(8\pi/4\).
At an edge midpoint a circuit needs two distinct semicircles, with none possible for an unused edge, and the face center has a full circle.
The lifted triangulation has finitely many shapes, zero face curvature and straight sides.
The complete simply connected cover is therefore \(\mathrm{CAT}(0)\).
Comparison gives a continuous contraction along geodesics to a point.
For any finite subgroup of deck transformations, take the maximum squared distance to the points of one orbit.
By the midpoint inequality the squared separation of two points is at most twice the sum of their excesses above the infimum of this function.
This gives a unique minimizing point fixed by that subgroup, and uniqueness of lifts forces the subgroup to be trivial.
If there are no faces, the graph has a tree as universal cover and the same conclusions hold.

The tree path generators recover the tree edges as \(q_A^{-1}q_B\).
Inserting the based loop between these two path factors recovers each other edge.
In a face word all intermediate path factors cancel, and conjugating the result to the base preserves the central correction.
Killing \(\zeta\) thus leaves the extra path generators free beside the fundamental group.

In the original cellular structure on the cover, \(H_1=H_2=0\) and \(C_3=0\) make the cellular boundary from two-chains a bijection onto one-cycles.
Its domain consists of finite integral chains.
Reversing a lifted path negates its chain, so free cancellations have no effect and concatenation of based closed paths adds the unique fillings.
In a conjugate, the initial and terminal paths cancel as chains and the middle filling is a deck translate with the same oriented weights.
The based face relator has the single lifted face as filling, with sign fixed by (2).
Consequently the graph of \(-\theta\) is normal in \(F\times\mathbb Z\) and meets the second factor trivially.
Sending the tree path generators to one gives a map from the corrected presentation to this quotient in which \(\zeta\) has infinite order.
Its cyclic subgroup is the entire kernel of killing it, so torsion is excluded by cyclic reduction in the free product quotient.

### Realizing the simultaneous expansions

The repeated grids can use identical lists, padded with unused positions.
The bound of one use per position on a named \(\xi\) counts both exponents together and supplies precisely the partial matchings in C785.
The two main graphs within each copy are disjoint unions of tip links.
Identifying the tips across copies leaves all original edge germs distinct.
Since a storage label serves just one position across copies, its endpoint is fixed whenever it is used.
Each enlarged tip link is a subgraph of the corresponding enlarged graph of C785.
The matching on each line excludes repeated incidences there, and uniqueness of a pair over all lines excludes repeated corners at the new apex.
The original apices retain their links, and every retained new edge joins the extra apex to the connected original complex.

With \(b_f=-\epsilon\) on the original triangles and zero on the added ones, the group meets the hypotheses of C786 simultaneously on every copy.
The direct sum of the identities in C786 (2) gives (3).
Every summand expanding a matched term has the same multiplier \(\mu^{-1}\nu=\xi\) on that line.
Thus the integral outer product identity holds entrywise after multiplication by \(\zeta^e\xi\), including zero entries between distinct copies.
Translating first by \(\nu\) and then by \(\mu^{-1}\) implements this order in left convolution.
Each exponent costs one translation per used label, and applying \(\zeta\) to a summed output costs at most \(n'\).
Coincidence of distinct edge symbols in the group would leave both the identity and the upper bound valid.

The individual terms cost \(O(m'P^{1-9\cdot10^{-6}}\log^2 P)\).
The storage term costs \(O(m'P^{1+11\cdot10^{-6}-1/8188}\log^4 P)\).
Both exponents are strictly below \(1-1/200000\), so the logarithms fit in the claimed bound.
Each column input for \(L\) uses one translation per row block, and each scalar row applied in \(J\) uses one per column block.
Together these cost at most \(2Rm'\), with \(R\) fixed.
The diagonal \(D\) adds at most \(n'\) and \(\Pi\) is scalar.

### Size and recursion

The prime count at \(N=16P\) exceeds \(P/\log P+2\) eventually, and the chosen logarithms lie between \(\log P\) and \(\log P+\log16\).
Changing \(h\) by a bounded amount as proposed preserves \(\log Q\sim P\), the count \(O(P^4)\) of sheet symbols and every use of \(h\) in the grid construction.
The sheet modulus gives \(S\le P^{2200}\) since \(1320\log_2 3<2200\).
The factors \((16P)^3\) and \(R s^3\) give \(m,n\le P^{2205}\) and \(n/m\to 2^{24}/96^3>5\).
Hence \(q\le P^{2206}\), and the estimate \(M=O((P\log^2 P)^{11/2047})\) gives \(M\le P\) eventually.
The exponent for \(T\) is at most \(2+4\cdot4414<17660\), giving (5).
There are at most \(R^2hm\) original faces per copy, covering all named lines.
The point and storage edges and the fixed additional generators therefore fit the stated \(P^{21000}\) bound.

The sheet group can be enumerated modulo the explicit integer modulus.
All residues, switches and the integer condition on the fixed branching number can be handled by finite searches.
The actual use counts with the stated lower bound and dyadic rounding give \(L_0\asymp P\log^2P\).
In C785 one can check all short circuits on finite data and search for the required survivors.
The estimates ensure termination beyond some fixed starting level.
Existence of such an integer level suffices for a recursive presentation without an algorithm deciding equality in any presented group.

### The regular inverse and logarithm

The two HNN identifications use infinite cyclic groups at each stage.
Normal form preserves the embedded free pair and the action on the tree without inversions puts every finite subgroup into a conjugate of the base.
The diagonal of the four-block pivot consists of two copies of \(Q I_{m'}\) and two unitaries.
Solving the rows gives \(w_j=D^{-1}t_j^{-1}y\) and \(-\Pi J w_j/Q\).
The remaining term for \(j\) is
\[
 T_j(Z-L\Pi J/Q)D^{-1}t_j^{-1}
   =Q^{-1}(1-j^{-1})t_j(1-\zeta)t_j^{-1}
   =Q^{-1}(1-j^{-1})(1-j).
\]
No commutation past a stable letter is needed.
On each right coset the free tree estimate gives an absolute adjacency bound \(3/\sqrt3+\sqrt3=2\sqrt3\), so the resulting Schur complement is positive and boundedly invertible.
All factors in the elimination are bounded and invertible.
The logarithm with zero omitted therefore agrees with the ordinary one, and multiplying normalized corner logarithms by their widths restores the summed trace.
The elimination shears contribute zero.
Since \((n'-2m')/k_0>3/17>1/8\) and \(\mathcal P(h_*)\le\log(4+2\sqrt3)\), this proves (6).

The summed norms of \(L,J,\Pi\) are each at most a polynomial in \(P\) times \(Q\).
Dividing (3) by \(Q\) bounds the actual coefficient norm of \(Z\) by a polynomial times \(Q^2\), independently of the sizes of its intermediate coefficients.
This proves \(k_0+\|B_P\|_{\ell^1}\le Q^{10}\) eventually.
In C560 the extra group has a fixed finite presentation and is torsion-free.
The kernel of \(S_t\) has trace \(t-1\), giving the doubled logarithm there, and the other summand stays uniformly positive for each fixed invertible input.
Killing the extra group makes \(S_t=I_t\) and the output the identity.
For \(t=2^{14}\), \((t-1)/4-800>1\), so the remaining constant \(80\log(2t)\) per original coordinate is absorbed in (7).
The fixed tensor operations cost \(O(k_0)\) translations in addition to a fixed number of computations of \(B_P,B_P^*\).
Reversing a step appending \(g x_i\) adds \(g^{-1}\) times the extra input to coordinate \(i\), and sums of contributions from repeated uses are free.
This verifies the cost for the adjoint.

### A fixed pair and the final pencil

The dyadic sum of the generator counts through level \(P\) is \(O(P^{21000})\).
After collecting consecutive powers of \(c\), distinct binary words leave nontrivial intervening factors \(w_i^{-1}w_j\), including when one word is empty.
Projection proves freeness of the second list even for repeated original group elements.
The HNN extension therefore contains the full countable free product and is torsion-free.
Substituting \(v^{-1}u_i v u_i^{-1}\) eliminates the old generators effectively and gives length \(O(\log P)\).
The resulting four-generator group meets the recursive hypothesis of C746.
Its finitely presented overgroup, the coding in C774 (7) and the overgroup in C561 are chosen once.
C561 preserves finite presentability and torsion-freeness, and kills both generators in every finite-dimensional linear image over every field.
In C774 (7) the two contributions to the \(x\)-exponent cancel after replacing \(a\) by \(y^{-1}xy\), and the \(y\)-exponent is zero.
Any further word substitution preserves this zero vector.
The final marked group is recursively presentable, so C413 gives a single positive odd distance for the whole pair.
Both further substitutions multiply lengths by at most fixed constants.
Right cosets give copies of the original regular action and the trace on the identity coset is unchanged.

Reading a word from right to left implements its translation.
All scalar expressions between steps are integral combinations of original inputs and earlier outputs.
Ordering each fresh source before its output gives scalar unit pivots on the defining equations and pivots \(-1\) or a positive letter on the translation equations.
Each variable entry has its own row and column, so independent row and column permutations give disjoint diagonal projections with coefficient \(+1\).
The permutations are unitary and the auxiliary block contributes zero logarithm.
Its Schur complement is \(C_P\), so bounded invertibility and (7) pass to the pencil.
Over the Laurent ring the full words evaluate to one, giving the identity complement.
Only the inverse steps contribute letters to the pivot determinant, all with nonnegative powers, and the permutations change at most its sign.

Two coordinates per letter give the asserted upper bound \(K\le m'P^{1-1/400000}\) since \(\log P=o(P^{1/400000})\).
The original \(t k_0\) coordinates force \(K\to\infty\).
From \(k_0\ge2m'\) and \(\log Q\sim P\), the loss per coordinate eventually exceeds \(P^{1/400000}\).
Since \(21000\cdot10^{-11}<1/400000\) and \(K\le P^{21000}\), this proves (1).

### Consequences and evidence

The symmetric pair marking already violates condition 1 of C774 in both classes.
Its equivalence gives failure also of condition 2 without any assumption that this particular \(V\) has word problem degree \(0'\).
For condition 5 one can directly use \(K\) translations per letter on the input, at weighted cost at most \(4K\).
In any other finite symmetric marking of either group the fixed pair has bounded word lengths, and C769 (3) gives cost \(O(K)\).
Thus no finite rate works there either.
These examples violate the hypothesis of C726 (1) without contradicting its implication for ranks.
The scalar coefficient count is unrestricted throughout, so the separate coefficient test and the individual and fixed-template questions of A0006 v2 remain outside this finding.

I checked the independent relationships, bindings and arguments at the scopes used below.
The inputs of [R737](Yin_R_A0737_v1.md#finding) and [R738](Yin_R_A0738_v1.md#finding) were exactly the C785 and C786 proposals I inspected, blobs `94c0e9271795203612062b426b710a1626305eea` and `8831f7dfae12205d492fbdd0fe5d456b996f8236`.
Restoring the initial selectors and omitting the subsequent decisions reproduced both hashes.
The earlier claims and reviews were checked at `3d9b2de66f1fcc64e4f7a446c9d15030c9c6f55e`.
The same selector check reproduced the inputs of [R557](Yin_R_A0557_v1.md#finding), [R558](Yin_R_A0558_v1.md#finding), [R734](Yin_R_A0734_v1.md#finding), [R421](Yin_R_A0421_v1.md#modular-factorizations), [R505](Yin_R_A0505_v1.md#finding), [R726](Yin_R_A0726_v1.md#finding), [R721](Yin_R_A0721_v1.md#finding) and [R677](Yin_R_A0677_v1.md#finding).
The C561 changes since the candidate in [R506](Yin_R_A0506_v1.md#finding) at `df91a361` leave the two lists and representation argument unchanged.
I checked the current group constructions directly against [R355](Yin_R_A0355_v1.md#conjugacy-orbit) on the dated C413 input and [R697](Yin_R_A0697_v1.md#finding) on C746, whose proposal blob was unavailable locally.
The clarification of finite denominators in C746 has no bearing on the embedding used here.

I checked Osajda and Przytycki, published pp. 1–3, and the cited covering, tree and homology statements in the electronic Hatcher edition, including the cellular formula on p. 140.
The Hatcher source note inspected here has blob `c51a4c296601b2effdc63f480c34d7d882bfdbfd`.
I accept these statements and the recorded checks of Diekert and Weiß v3, pp. 22–27, Chiodo v4, pp. 3–6, Milnor, Lemma 3.1, and the indicated FK52 and HS07 units at their stated scopes.
For the scalar precedent for reversal see [R721 on Bostan, Lecerf and Schost, Proposition 2](Yin_R_A0721_v1.md#sources-and-scope-of-reuse).
[R738](Yin_R_A0738_v1.md#source-checks) identifies the Sanov matrices and Toom–Cook multiplication used in C786.
I found no outstanding source issue at these uses.
I did not re-audit the general external proofs, run the finite constructions or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0787_v1.md#decision-initial) | Fixed proposal and its declared inputs at the specified blob. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0787_v1.md#statement) | Both fixed pairs, group properties, all of (1), the five tests and limits of the conclusions. |
| [Finding](#finding) | [Central extension](../../claims/Yin_C_A0787_v1.md#a-central-element-for-prescribed-triangular-relations) | Metric, free path generators, unique lifted fillings, signs, conjugation, infinitude and torsion. |
| [Finding](#finding) | [Combination](../../claims/Yin_C_A0787_v1.md#combining-the-two-incidence-constructions) | All links, endpoint consistency, expansion across copies, sign of (3), translation order and (4). |
| [Finding](#finding) | [Sizes](../../claims/Yin_C_A0787_v1.md#sizes-and-effectivity) | Sheet and generator counts, all powers in (5), rounding, finite searches and recursion. |
| [Finding](#finding) | [Loss](../../claims/Yin_C_A0787_v1.md#the-loss-before-linearization) | Cyclic identifications, pivot, free pair, regular inverse, summed logarithm (6) and actual coefficient norm. |
| [Finding](#finding) | [Augmentation](../../claims/Yin_C_A0787_v1.md#identity-augmentation-with-a-fixed-factor) | Fixed product, inverse, augmentation, error in (7) and cost of adjoints and tensor operations. |
| [Finding](#finding) | [Fixed presentation](../../claims/Yin_C_A0787_v1.md#one-fixed-finite-presentation) | Recursive four-letter embedding, uniform lengths, representation property, exponent sums, orbit and cosets. |
| [Finding](#finding) | [Linearization](../../claims/Yin_C_A0787_v1.md#linearization-with-the-translation-count) | Single-coordinate equations, variable placements, triangular determinant, regular and Laurent complements, size and final exponent. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_A0787_v1.md#consequences-and-scope) | Marking changes, the two distinct rate questions and the limit on rank conclusions. |
| [Finding](#finding) | [C785](../../claims/Yin_C_A0785_v1.md#statement) | Copy count, repeated positions, both girth conclusions, matching, global uniqueness, signed identity and storage. |
| [Finding](#finding) | [C786](../../claims/Yin_C_A0786_v1.md#statement) | Grid dimensions, symbols, links, group assignments, diagonal, norms and the two counts with multiplicity across exponents. |
| [Finding](#finding) | [C607](../../claims/Yin_C_A0607_v1.md#the-euclidean-triangle-complex) | Subdivision, lifted metric and fixed point argument. |
| [Finding](#finding) | [OP22](../../literature/pdf/OP22.pdf#page=2) | Completeness in §1, Theorem E and Theorem 2.1 on the subdivided cover. |
| [Finding](#finding) | [Hatcher](../literature/Hat02/readme.md#yin) | Propositions 1.26(a), 1.34, 1.39 and 1A.2, Theorems 1.38 and 2.35, Corollary 2.11 and oriented cellular boundary. |
| [Finding](#finding) | [C608](../../claims/Yin_C_A0608_v1.md#primes-and-the-two-targets) | Prime supply at the upper endpoint \(16P\), including the bounded rounding change. |
| [Finding](#finding) | [C782](../../claims/Yin_C_A0782_v1.md#statement) | Tree generators and single-modulus Schur complement as precedents, checked with the new central construction and matrix \(\Pi\). |
| [Finding](#finding) | [C479](../../claims/Yin_C_A0479_v1.md#dimensions-supports-and-the-positive-target) | Free tree estimate, both endpoints and the right coset action. |
| [Finding](#finding) | [C560](../../claims/Yin_C_A0560_v1.md#statement) | Fixed torsion-free factor, (1) and (4) with summed trace, integrality, bounded inverse and specialization. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded invertible products in finite tracial algebras. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Triangular factors, unit shears and conversion of corner weights. |
| [Finding](#finding) | [C746](../../claims/Yin_C_A0746_v1.md#statement) | Recursive to finitely presented embedding preserving torsion-freeness. |
| [Finding](#finding) | [C746 tree](../../claims/Yin_C_A0746_v1.md#the-hnn-extension-and-its-kernel) | HNN base inclusions, including countable free lists, and torsion via the action without inversions. |
| [Finding](#finding) | [C774](../../claims/Yin_C_A0774_v1.md#statement) | Both classes, all five equivalent tests, short words, (7), monomial determinant and separate coefficient test. |
| [Finding](#finding) | [C561](../../claims/Yin_C_A0561_v1.md#statement) | Two-generator embedding, all linear images, finite subgroups and finite presentations. |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group) | One fixed marked torsion-free group represented at one positive odd distance by two fixed words. |
| [Finding](#finding) | [C769](../../claims/Yin_C_A0769_v1.md#statement) | Symmetric marking, computation cost for the two fixed words and adjoint operations. |
| [Finding](#finding) | [C726](../../claims/Yin_C_A0726_v1.md#statement) | Hypothesis (1) for arbitrary scalar integers and distinction from the convergence conclusion. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Individual, size and coefficient, and fixed-template questions for scope comparison only. |
