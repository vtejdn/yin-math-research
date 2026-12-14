---
author: Yin
---

# Independent review of the polynomial word problem and mixed integral ranks for the coloring groups

## Finding

At 2026-12-14T08:17 UTC I completed the independent mathematical review for Yin of the entire [C578 v1 candidate](../../claims/Yin_C_A0578_v1.md#decision-initial) dated 2026-12-14T08:10 UTC.
Its unfiltered Git blob hash was `ee326e5920ca931a98c797abe3b6c3b4c92439a4`.
I worked in a separate agent context and took no part in developing the proof.
I received the locator, hash and scope without development dialogue, author defenses or prior findings on the candidate.
I formed my findings from the candidate and its mathematical inputs before consulting the supporting project reviews and a format example.

The proof establishes both parts at their stated scopes.
The polynomial degree is absolute and the multiplicative constant can be computed without deciding halting.
The rank and determinant conclusions cover mixed products of the halting groups with the stated additional subgroup.
I found no remaining gap.

### Word length and detection

The representatives of the finite quotient in C576 can be found by closing the images of the linear and acting generators alone.
Each resulting kernel generator or its inverse contributes at most one stable letter, while the added generator contributes two.
In either sign of a power of the commutator the only possible pinches involve \(Z(j)\) or \(Z(-j)\), also across successive copies.
Both lie outside \(B(2\mathbb Zj)\).
In the product of two reduced representatives with the second inverted, an initial pinch must cross their junction.
After each such pinch the two untouched interiors remain reduced.
If the product is trivial, both sides therefore exhaust their stable letters together by the multiple HNN normal form of C576.
Thus every nonzero power is nontrivial, and a word of length \(N\) representing the power has \(2|a|\le 2N\).
The inequality also holds for \(a=0\).
The torsion-free kernel is the one in C576 (4).

If \(K_e/N\) is sofic and detects \(\omega_e\), taking the conjugate kernels over representatives of \(P_e/K_e\) gives the finite intersection \(N_0\) in the proof.
The map on \(K_e\) with coordinates \(k\mapsto t^{-1}ktN\) has kernel \(N_0\), and its identity coordinate still detects the marker.
The section embedding of C555 and the product permutation model with a regular quotient coordinate apply to the finite extension by \(E_e\) even if \(K_e/N_0\) has torsion.
The resulting quotient of \(P_e\) satisfies the entire finite list of C576 and detects the marker, forcing halting.
Conversely halting preserves a nonempty pattern list by C576 and gives soficity of \(P_e\) and its kernel by C577.

### The algorithm and its constants

For each matrix entry the paths sum the products in row-to-column order.
The separate negative empty path subtracts precisely the diagonal constant of the identity.
In (2) a pair of paths with equal nonempty words has a unique first labeled edge on each path.
The preceding empty segments may have different lengths.
The two remaining paths start strictly later and must have equal words.
The term \(e_i e_j\) handles all pairs with empty word, including a path of length zero at the terminal.
Thus the initial diagonal entry is the sum of squares of the collected integer coefficients, which vanishes exactly for the zero polynomial.
This also gives the correct test on the empty input.

For a comparison word of length \(q\) the graph has at most \(7(q+1)+O(1)\) vertices and bounded outdegree with unit absolute weights.
If the outdegree is at most \(b\) and the graph has \(t\) vertices, then \((b+1)^t\) bounds the number of paths from any starting vertex.
Its square bounds the number of path pairs, including the pairs in any partial sum of (2) by the unique decomposition.
Hence all table integers have \(O(q+1)\) bits even with cancellation.
Both preliminary tables use reverse order and (2) uses at most four vertex indices and a symbol index.
Free reduction in the other coordinate completes the equality test.

Write \(n\) for the length after literal substitution and \(s=n+1\).
A join of vertex elements removes one entry and a pinch removes two stable letters, so the number of joins and pinches is \(O(s)\).
The affine projections of the vertex elements are products of subwords of the original elementary affine matrices.
This bounds the bits of their entries and inverses by \(O(s)\).
Pinches only remove trivial acting coordinates.
Each translation therefore prefixes at most \(n\) letters, giving \(q=O_e(s^2)\) for any comparison.
A join uses the union of the two supports after translation, since the row in the cross term is multiplied by an integral column.
A pinch adds at most the fixed number of basis positions used by its map, including the positions of its one residual in C576 (3).
Thus the total support size is \(O_e(s)\).
The \(x\)-test checks integral evenness on the \(j\)-line separately.

Taking the maximum of the two denominator exponents at each join and adding at most the maximal fixed exponent at each pinch gives a common exponent \(O_e(s)\).
Rescaling, multiplying by the integral affine entries and adding at most \(O_e(s)\) terms therefore increase the maximum numerator bit length by \(O_e(s)\) per operation.
The resulting \(O_e(s^2)\) bound also covers the paths and the fixed changes of basis.
Repeated full searches, including unsuccessful pinch tests and pairwise collection, fit within \(O_e(s^6)\) comparisons and coordinate operations.
For each comparison the table loops fit within \(O_e(s^{12})\) arithmetic operations.
At most two vertex indices per stored table and the fixed alphabet give \(O_e(s^4)\) entries, with the tables reused between comparisons.
Full scans and quadratic multiplication thus fit within \(O_e(s^{16})\) bit steps per operation.
Even doubling the total exponent \(6+12+16\) for sequential simulation gives \(68<100\).

All these majorants can use integer upper bounds from the finite lists.
For example one may take the maximum expansion length \(b_e\ge1\) including the marker, bound \(s\) by \(b_e(N+1)\), and count each search over every remaining position and each collection over every ordered pair.
The finite maps in both directions give the maximal number of output positions, coefficient bit lengths and denominator exponents.
Together with the graph size, alphabet and fixed arithmetic routines these bounds give computable constants by sums and products, absorbing input reading and substitution as well.
The time to construct the finite data from \(e\) is outside (1).

### Filtrations with an additional factor

For any countable sofic \(W\), the kernel of the finite action of \(\Lambda'\) is sofic by restriction and centralizes \(B'(D_n)\).
All powers of \(B'(D_n)\times W\) are sofic and satisfy the integral determinant bound.
This permits the trivial amenable subgroup in C459 (2).
For the remaining finite-index inclusion, applying C417 (6) to the normal core reduces the comparison to the identity inclusion.
Transitivity uses the same input projection outside the union of two null sets.

In (4) projection onto the summand \(E_0\) commutes with the integer row and column operations.
Conjugation by an element of \(B_0\) with column \(v\) and linear part \(\ell\) sends a kernel pair \((r,z)\) to
\[
                  (r\ell^{-1},z-r\ell^{-1}v).
\]
In particular every \(mA\) is invariant.
For odd \(m\), reduction of \(R\) modulo \(m\) gives \(\mathbb Z/m\mathbb Z\).
The complement has finite rank, so \(B_0\) has finite index in \(G_m\) and the core argument applies again.
The quotient fixes every element of \(B_0\).
A nonzero dyadic entry survives every sufficiently large odd modulus, giving both word conditions of C460 even without nested moduli.

For any finite list of copies the amalgam is generated by the common \(B_0\) and the separate finite kernels with their prescribed actions.
Conjugation by \(B_0\) on each kernel gives a homomorphism from their free product extended by this action into the amalgam.
The inclusions of the individual semidirect products give its inverse on every generator.
The projection to \(B_0\) detects every nontrivial base coordinate, and replacing \(B_0\) by the finite simultaneous action image \(\Pi\) is faithful on the free product kernel.
The latter semidirect product is the amalgam of the finite semidirect products over \(\Pi\).
Repeated application of ES10 therefore gives soficity, and the embedding in the product with \(B_0\) proves soficity of the original amalgam.
Distinct copies remain distinct for repeated moduli.
This includes any fixed number of copies of \(G_i*_{B_0}G_j\) amalgamated over \(B_0\).
Each normal form test uses finitely many membership and equality decisions and stabilizes along every sequence with both indices tending to infinity.
For each finite marking restrict to the subgroup generated by its names.
ES05 supplies the common constant zero for C476 (2), giving the required pure and mixed rank limits and hence the second transfer of C460.

Each translated incidence other than \(x\) uses a direct summand by C577, and \(c\) fixes \(j\).
After the comparison for \(Rj\), the subgroup on \(2\mathbb Zj\) has finite index at every intermediate lattice \(2^{-s}\mathbb Zj\) by the three row entries and the center.
The column and linear groups are common to both.
A finite test therefore fixes a finite set of cosets setwise, namely the intermediate orbit of the identity coset.
Every conjugator also lies in some intermediate group, where the conjugate and original subgroups have finite-index intersection in each.
This verifies the amenable action and every stabilizer hypothesis of C417, part 3, for the remaining comparison in (3).

### Mixed products and limits

Restrict \(H\) first to the subgroup generated by finitely many labels.
Left convolution on right cosets gives copies of the same operator, with the group trace computed at the identity coset.
This preserves both rank and the spectral distribution with the sum trace.

In each elementary factor the substitution of three times truncated left concatenation sends a word \(w\) on the basis vector of the empty word to \(3^{|w|}w\) once the truncation is large enough.
So every nonzero polynomial entry survives eventually.
Reduction modulo three retains just the constant matrix, which is the identity on the kernel.
Each free factor embeds at level three as in C557.
The \(L'\) and \(H\) blocks use their given matrices.
The separate blocks permit different alphabets, repeated machines and arbitrary finite matrix dimension for the ambient group of \(H\).
The ambient congruence groups are torsion-free analytic pro-three groups by the valuation and congruence layer calculation of C557.
Their subgroups inherit integral discrete ranks by JZ19 and are residually finite by congruence reduction.
The separating maps thus give a torsion-free residually finite base and C476 yields integral complex ranks there.

In the rational triangular representation the block product in position \(13\) adds the required \(uv'\).
Conjugation multiplies \(u\) by the permutation on the left and \(\ell^{-1}\) on the right, and sends \(v\) to \(\ell v\).
The flags by initial blocks have successive actions through the base with finite image or dimension at most three.
The direct sum is faithful on the product of the kernels even with trivial \(H\)-action.
This verifies C428 on the whole vertex product.

Each \(J_n'\) is torsion-free because every finite-order element fixes a vertex of the tree and the vertex stabilizers are torsion-free.
At each replacement the other factors are countable and sofic by restriction, products and C577.
They give an admissible \(W\) in (3) at both ends of each loop.
The loop relations centralize \(W\), yielding exactly the direct product.
By induction the vertex product has integral ranks, so the incident subgroups have denominator one by restriction and their regular closures are rank closed.
C417 (5) now preserves the additive nullity group \(\mathbb Z\).
Rank equals the number of columns minus nullity.
This proves integrality at every step without assuming general closure under direct products.

Each nonidentity in any finite test survives eventually in at least one factor by the epimorphisms of C577 or the unchanged \(H\)-coordinate.
The approximants satisfy the determinant bound by soficity, so C476 gives convergence to an integer rank.
The limit product itself is torsion-free and sofic by its factors, and ES05 gives its omitted-zero bound.
For an empty machine list the congruence group argument suffices.
Finite support restriction removes the countability restriction on \(H\), including for the finite tests of soficity.

### Sources and limits

I checked the project interfaces directly and compared them with the supporting findings below.
I inspected AJS09, printed pp. 28–29, for the matching of equal symbols and evaluation of the coefficient squares at all ones.
The treatment of empty labels and the bit bounds above use the local calculation.
I checked and accepted ES10, arXiv v2, Theorem 1 on p. 2, at the statement level for amalgamation over a finite group.
I used the recorded source inspections for JZ19 and ES05 at their stated scopes.
I did not re-audit the original source proofs or run an implementation of the algorithm.
I found no unresolved source issue affecting these uses.
The review establishes no finite presentation and gives no rank or determinant conclusion on the nonhalting inputs.
It does not assess completion of [A0001](../../tasks/Yin_T_A0001_v1.md#contract), [A0004](../../tasks/Yin_T_A0004_v1.md#contract) or [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0578_v1.md#decision-initial) | The open decision of 2026-12-14T08:10 UTC and the selected inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0578_v1.md#statement) | All unflagged inputs, word length and algorithm, quotient detection, mixed halting products with repetitions and arbitrary additional congruence subgroup. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0578_v1.md#argument) | Whole proof through (1)–(4), effective constants, both incidence types, all mixed limits, graph induction, support restrictions and normalizations. |
| [Finding](#finding) | [C576](../../claims/Yin_C_A0576_v1.md#decision-reviewed-decidable-coloring) | Marking, normal form, finite quotient, torsion, finite list and halting implications as in [R521](Yin_R_A0521_v1.md#finding). |
| [Finding](#finding) | [C577](../../claims/Yin_C_A0577_v1.md#decision-reviewed-whole-graph-soficity) | Exact model, sofic groups, translated summands, kernel graphs and separating maps as in [R522](Yin_R_A0522_v1.md#finding). |
| [Finding](#finding) | [C555](../../claims/Yin_C_A0555_v1.md#passing-to-systems-on-torsion-free-groups) | Section embedding and permutation construction for finite extensions as in [R499](Yin_R_A0499_v1.md#finding). |
| [Finding](#finding) | [C557](../../claims/Yin_C_A0557_v1.md#passing-through-the-loops-with-direct-factors) | Both filtration comparisons, product graph, [vertex representations](../../claims/Yin_C_A0557_v1.md#integral-ranks-of-the-vertex-powers) and [congruence blocks](../../claims/Yin_C_A0557_v1.md#the-specified-acting-group) as in [R501](Yin_R_A0501_v1.md#finding). |
| [Finding](#finding) | [C558](../../claims/Yin_C_A0558_v1.md#the-extra-rank-condition-in-the-halting-case) | Truncation for elementary size seven and the additional three-adic block as in [R502](Yin_R_A0502_v1.md#finding). |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#conclusions) | Parts 2–3, core comparison, amenable action, closed edge rings and (5) as in [R359](Yin_R_A0359_v1.md#rank-filtrations). |
| [Finding](#finding) | [C459](../../claims/Yin_C_A0459_v1.md#statement) | Direct product comparison (2) with the trivial amenable subgroup and determinant bounds on all coefficient powers as in [R401](Yin_R_A0401_v1.md#coefficient-descent). |
| [Finding](#finding) | [C460](../../claims/Yin_C_A0460_v1.md#transfer-across-amalgamated-products) | Fixed common subgroup and all pure and mixed copy counts with independent index limits as in [R402](Yin_R_A0402_v1.md#filtration-limits). |
| [Finding](#finding) | [C476](../../claims/Yin_C_A0476_v1.md#statement) | Part 3 for each finite marking with constant zero, including complex rectangular matrices as in [R418](Yin_R_A0418_v1.md#finding). |
| [Finding](#finding) | [C428](../../claims/Yin_C_A0428_v1.md#actions-on-finite-dimensional-spaces) | Kernel separation by rational representations satisfying (F) on the successive quotients as in [R370](Yin_R_A0370_v1.md#unipotent-extensions). |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups) | Journal pp. 467–468, Corollary 1.2(4), discrete group convention and subgroup restriction. |
| [Finding](#finding) | [ES05](../literature/ES05/Yin_U001.md#es05-u001) | Theorem 5 in arXiv v2, summed trace and positive singular values only. |
| [Finding](#finding) | [ES10](../../literature/pdf/ES10--arxiv-v2.pdf#page=2) | Theorem 1 for the finite action image as common amenable subgroup. |
| [Finding](#finding) | [AJS09](../../literature/pdf/AJS09.pdf#page=4) | Proceedings pp. 28–29, Theorems 4–5 for the path method and sum of squares. |
| [Finding](#finding) | [C575](../../claims/Yin_C_A0575_v1.md#statement) | Definitions of the rank and determinant conditions alone. |
