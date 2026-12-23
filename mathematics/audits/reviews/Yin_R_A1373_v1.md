---
author: Yin
---
# Independent review of lower bounds for coset realizations of sparse pencils

## Finding

At 2026-12-23T13:46 UTC I found the full argument of [C1416 v1](../../claims/Yin_C_A1416_v1.md#decision-initial) correct for both \(T\) and \(B\), including the matching hypothesis in place of injectivity and the two error estimates.
I reviewed the proposal through its initial decision of 2026-12-23T13:38 UTC as a separate agent for Yin with no role in its development.
I received the fixed proposal, access to the applicable rules, mathematical prerequisites and neutral standards, and no proposer discussion, defense or earlier review of this submission.
I checked the cited arguments at their uses and compared the unchanged prerequisites with their independent findings after forming my own conclusions.
The source checks below supply two attributions missing from the proposal.
This review covers the specified realizations and makes no decision on a broader Task.

### Sizes, spectrum and the coefficient test

The split in C1108 covers consecutive blocks of \(P^{0.9}\) integers.
In the upper sieve, inversion on the squarefree divisors gives the prescribed \(y_j\), and the main quadratic form is \(\sum_j\varphi(j)y_j^2=1/W_*\).
The error is at most \((\sum_{a\le z_*}a)^2=O(H_0^{2/3})\).
The square and squarefree decomposition gives \(W_*\gg\log H_0\), so the total prime count forces \(\asymp P^{0.1}\) occupied tables and \(\log Q_g=O(P^{0.9})\) uniformly.
The extra width \(O(SP^9)\) is negligible against \(m_0\), and \(m_0/n_0\asymp P^{20\cdot10^{-9}-10^{-6}}\) follows from the actual sizes.
The two pivot copies in each stage of C1222 give (6), and their scalar minor has logarithm at least \(2RM\log Q\).
Multilinearity doubles the maximal absolute minor at most once per signed gate, proving (1).

The two final copies add \(O(d)\) unit pivots and prevent a terminal from having a reverse wire.
The serial elimination still ends in \(H^r\), including \(r=1\).
Solving the auxiliary equations retains the input coordinate of the small graph, hence its dimension and the upper bound on the norm ratio.
The reducing summand at size two in C560 has trace factor one, and the other summand contributes at most \(K\log D\).
This upper bound avoids dependence on \(\log r\).
The balanced words of C1222 and separate copies of C781 give the stated size, signed unitary pivots and determinant comparison, also for an empty word.
All the bounds sum over the allowed direct sums.

In the first row of \(W\) the coefficients at \(a\) and at the identity in the respective columns have modulus at least seven.
Thus \(t_l\ge s_l^2\), \(k_l>0\) and \(k_l+c_l\le-1\).
The diagonal in (7) for a gate is at most \(v_l+3k_l+2c_l\le v_l+k_l-2\).
For a terminal it is at least \(v_l+k_l\).
At a terminal the layer maximizing \(v_l+k_l\) therefore contributes a coefficient above \(w\).
Positivity bounds even translated coefficients by the geometric mean of the corresponding diagonals, so every counted coefficient meets a terminal row or column.
The \(2d\) such positions on either side give the upper bound in (8).
The extra square alone gives \(D_{il}\ge(t_l-s_l)^2>3\), so both occurrence trees have at least three leaves.
In (9) each entry of \(p\) has dense range by infinite order.
A diagonal block without a link between layers would therefore have both diagonal traces \(d_i\le3\).
For distinct indices a zero block forces first \((A^*A)_{ij}=0\) and then \((A+A^*)_{ij}=0\), since \(S(1-S)\ne0\).
Absence of opposite wires and descent along gate predecessors now put a counted coefficient in every component.

### Complete expansions and square windows

At a fixed source coset the target coset and label in (2) determine the original label.
Products telescope in both directions along paths, including after signed changes of coordinates at internal vertices.
For full restrictions the trace scales by the index by right translation on each diagonal coordinate.
Every tree lifts to disjoint trees indexed by its root fiber, while a cycle lifts to cycles by iterating a permutation of a finite fiber.
This includes loops and parallel edges in the graph of two-term equations.
Discarding cyclic components and performing the two successive forest substitutions before collection thus preserve divisibility (10).
For \(B\) the first substitution leaves each original column with at least three occurrences and each sum variable with two.
The second substitution recovers exactly the signed sums up to root choices.

For either forest operation, editing \(q\) vertices or occurrences touches \(O(q)\) old trees through the changed two-term equations and changed vertices.
Removing their changed edges can split these trees into only \(O(q)\) pieces, even for long paths.
At most \(O(D_1q)\) old surviving incidences occur there, and edited rows account for all additional changes at cost \(O((1+D_1)q)\).
The same bounds apply with sides reversed after the first substitution because the surviving incidences per old tree then count a row of \(T\).
One final occurrence edit changes the threshold count by at most one.
Consequently (11) leaves a positive multiple of \(N\) bounded by \(O(d)\) for sufficiently small absolute \(b\).
For \(T\) the same reasoning uses the threshold count directly, giving (4) in both cases without injectivity.

Injectivity on each subset of input types gives Hall's inequalities by equality of the two support traces.
In a square window the fixed matching exhausts the output sizes, including when some input sets are empty.
Following any other matching by the inverse of the fixed one projects cycles to closed walks.
Conversely a directed cycle of types with positive equal sizes gives a matching on all its sheets.
This proves the characterization of the retained edges.
All occurrences of \(T\) qualify by selfadjointness and the diagonals.
In \(B\) the last equations force their pairs, and either side of every internal tree edge contains an occurrence which a matching of \(T\) can select.
Rooting at that occurrence realizes the corresponding internal choice.

In the remaining graph \(Q\), attaching one pendant edge for each occurrence makes the pendant endpoints the only leaves of each tree.
With at least three leaves, the path between any two meets a branch.
Thus a maximal path between branches crosses at most one joining edge, and its endpoint sides detect whether it crosses one.
The paths joining like sides form trees also downstairs, since a cycle there would lift to a cycle.
Eliminating successive pairs from the column end introduces \(-h_2^{-1}h_1\) on the right, and from the row end introduces \(-h_{2j+1}h_{2j}^{-1}\) on the left.
This verifies the order and parity of the odd path product even for noncommuting labels.
Rerooting only changes endpoint coordinates.
Every expansion meeting \(Q\) therefore reproduces a counted coefficient on all its sheets.
The \(2K\) isolated forced pairs cost at most half the columns, proving (3).

### Extra rows and rank errors

For \(e=o(d)\) the nonempty output rows imply \(q\le e\).
The matched size inequalities exclude edges from above a gap greater than \(q\) to below it, and from a large class to an unmatched output.
The diagonal completion of the occurrence weights works because opposite degrees in \(T\) agree.
In \(B\) averaging over rooting occurrences gives each selected incidence weight at least \(1/(2D)\).
Unit column mass and row mass at most one after padding bound the reverse crossing weight by \(q+e\) at each cut.
This gives (12) with constants depending only on the bound on \(k\).

For \(T\) an unedited large column with a counted coefficient would force at least \(N_i-e\) such columns.
For \(B\) there are at most \(kD\) internal type occurrences in a large class and each misses at most \((k+1)q\) output positions.
Away from the marks the only possible lost incidence is at a root sum and lowers its defining row degree from three to two.
Hence restriction introduces no false singleton, and the local bijections survive trimming beyond the stated three steps.
A nonreversing path out of a branch cannot enter a cycle of degree-two vertices.
There are at most \(2k\) type vertices, so a segment has at most \(2k+1\) steps, and the two trees on any route have at most \(D\) branches each.
The radius \(a_*\) leaves enough room to apply the trimming test along the entire route.

Equal signed products on routes with common endpoints give equal products downstairs by cancellation of endpoint factors and injectivity of the coefficient group embeddings.
From another distant start of the same type, the common product determines one output coset.
The lifts remain distinct by local bijectivity and keep exactly one joining edge each.
They must use distinct joining edges by uniqueness of paths within either tree.
Collection before expansion excludes cancellation at that label even after rerooting.
There would be at least \(N_i-O_k(e)>4D^2d\) such branching columns, exceeding \(D h(T)\).
This proves the claimed exception bound because a fixed radius about \(O_k(e)\) marks still contains \(O_k(e)\) vertices.

Each selected edge serves at most \(D\) occurrence routes.
The diagonal and layer links therefore permit only \(O_k(e)\) exceptional indices, large terminals and wires joining different colors.
After deleting large gates the error factors through the lost inputs to retained gates and terminal rows, of total dimension \(O_k(e)\).
On the kernel of the difference of the pivot maps, a maximal full column minor of \(V_0\) grows by at least \(\det\Lambda/\|\Lambda\|^{C_ke}\).
Its logarithmic growth is at least \(cRMP-O_k(eP^{0.9})\), whereas the remaining gates allow only \(O_k(d)=o(RMP)\).
This contradiction is uniform in the repetition lengths and number of blocks.

For the rank comparison, each nonzero column contributes one to the summed trace of \((E')^*E'\) after normalization, while rowwise Cauchy–Schwarz bounds the squared operator norm of \(E'\) by \(D+L\).
Thus at most \((D+L)\operatorname{rk}(E)\) columns differ.
Truncating in \(Y\) preserves the matching and agreement on every unchanged column by (2), and costs at most \(D(1+L)\) per differing column.
The discarded rows add at most \(q\) to the rank.
For a fixed template both \(k,L\) are bounded and \(d/(Rn)\) tends to infinity, giving the stated exclusion at scale \(Rn\).

### Sources and limits

I used [R1065](Yin_R_A1065_v1.md#finding), [R1173](Yin_R_A1173_v1.md#finding), [R505](Yin_R_A0505_v1.md#finding), [R732](Yin_R_A0732_v1.md#finding) and [R557](Yin_R_A0557_v1.md#finding) at the unchanged interfaces identified below.
In particular C607 gives the finite augmenting path proof and identifies Hall's Theorem 1 on p. 27.
I checked the following two established estimates for attribution because the proposal proves them locally.

* [Montgomery and Vaughan, The large sieve, Theorem 2, (1.12), p. 121](../../literature/pdf/MV73.pdf#page=3) gives the bound \(2H_0/\log H_0\) with interval length \(H_0>1\) and positive left endpoint for every occupied table at large \(P\).
* The scalar determinant argument is Morgenstern's bounded coefficient method.
  [Lokam, Complexity Lower Bounds using Linear Algebra, §3.3, Theorem 3.17(1) and proof, pp. 54–55](https://www.cs.toronto.edu/~toni/Courses/CommComplexity/Papers/lokam-book.pdf#page=57) uses two predecessors per gate and gives the determinant case at full order and coefficient bound one.
  [Jansen, Lower Bound Frontiers in Arithmetical Circuit Complexity, §2.1.3, Theorem 2.1.1, p. 10](https://cse.buffalo.edu/faculty/regan/papers/pdf/JansenThesis.pdf#page=20) gives the attribution and measures size by wires, at most two per gate here.
  The local multilinearity calculation also handles the nonidentity initial stack \(V_0\).

These are statement and applicability checks for attribution, without reliance on the external proofs.
I found no unresolved mathematical premise.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial proposal](../../claims/Yin_C_A1416_v1.md#decision-initial) | Fixed proposal of 2026-12-23T13:38 UTC and the stated input scopes. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1416_v1.md#statement) | Both pencils, all direct sums, allowed coordinate changes, (1)–(5), extra rows, matching alternative and fixed template consequence. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1416_v1.md#argument) | Whole proof through (12) and the concluding local path, gate deletion, minor and rank estimates. |
| [Finding](#finding) | [C1108](../../claims/Yin_C_A1108_v1.md#decision-reviewed-divergence) | Prime count and split, widths, extra positions, repetitions, diagonal pivots and multiplier. |
| [Finding](#finding) | [C1222](../../claims/Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Equations (5)–(11), doubled pivot block, serial outputs, copies, small graphs, determinant, fixed embedding and balanced word bounds. |
| [Finding](#finding) | [C560](../../claims/Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | Infinite orders, relator rows, annihilated column, (1) and (4) at size two, positivity, augmentation and reducing summands. |
| [Finding](#finding) | [C781](../../claims/Yin_C_A0781_v1.md#decision-reviewed-fixed-sparse) | Separate leaves and letter steps, signs, addition variables, final equations and auxiliary pivots. |
| [Finding](#finding) | [C607](../../claims/Yin_C_A0607_v1.md#decision-reviewed-three-dimensional-lines) | Hall's finite matching criterion and the augmenting path proof only. |
| [Finding](#finding) | [C134](../../claims/Yin_C_A0134_v1.md#finite-coset-matrices) | Left coset transport and the diagonal trace calculation without coamenability. |
| [Finding](#finding) | [C1114](../../claims/Yin_C_A1114_v1.md#an-injective-template) | Address projections for the motivating comparison only. |
| [Finding](#finding) | [C791](../../claims/Yin_C_A0791_v1.md#the-cost-of-adding-a-row) | Stack of computed rows as a precedent for the gate bound. |
