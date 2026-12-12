---
author: Yin
---

# Independent review of rational conjugation, the word problem and cyclic Fourier support

## Powers

At 2026-12-12T20:19 UTC a separate agent for Yin completed an independent mathematical review of the [candidate dated 2026-12-12T20:14 UTC](../../claims/Yin_C_A0395_v1.md#decision-powers).
The reviewer had no part in development and received the fixed worktree claim, the review scope and the human objective without development dialogue, drafts, defenses or prior verdicts on this argument.
The reviewer reconstructed the implications and reported first findings before consulting the earlier reviews of the inputs.
The full statement follows at the stated scope.
In (1) each \(\pi_k\) is assumed to be a selfadjoint idempotent.
Different indices may give the same projection.
Pairwise orthogonality would preclude even the constant sequence \(r_k=1\) in (2), since five such projections would have total trace \(5/4\).

### Height zero and multipliers

In the left regular representation, compression to the \(W\) coordinate after translation extracts a bounded coefficient \(a_i\).
In products of the truncated series, convergence of both factors in trace \(L^2\) gives convergence in \(L^1\) by Cauchy–Schwarz.
Testing against bounded coefficients of \(W\) times a fixed group letter in the second factor therefore recovers the limiting coefficient.
The pair consisting of lamp position \(i\) and height \(i-j\) determines both indices.
Thus height zero forces \(a_i a_j^*=0\) for distinct indices.
The \(P_i\) have vanishing pairwise products and their sum is one by the constant coefficient of \(U^*U\).
The positive partial sums are bounded by one, so convergence also holds strongly.
Multiplication by one summand proves idempotence.
For \(R_i:=a_i a_i^*\), the equation \(UU^*=1\) now gives a sum of projections equal to one, and compression by \(R_i\) forces each \(R_jR_i\) to vanish for \(j\ne i\).
This proves (6), with the coefficient at the bare lamp \(y_i\) equal to \(\tau_W(R_i)=\mu_i\).
Finite generation in \(K\) permits only finitely many lamp positions, and \(W\) itself is finitely generated.

Twisting by a circle character preserves actual inverses and takes rational group-ring inputs into the complex group algebra.
The element \(U^*U_\lambda=\sum_i\lambda^iP_i\) is constant in the height variable.
The [fiber finding](Yin_R_A0166_v1.md#maximal-rank-fibers) applies since \(W\) is countable and each expression has finitely many gates on a common conull set.
Thus the element descends to \(D_{\mathbb C}(W)\).
A modulus separating any two occupied exponents gives a residue projection of trace in \((0,1)\).
Schur elimination expresses this trace as a group-ring rank minus an integer, impossible under integrality for \(W\) alone.
For finite \(F\), a single separating modulus applied to \(U_\lambda\) isolates \(a_i u^i\), giving the same descent after multiplication by \(u^{-i}\).

For bounded Laurent coefficients, \(a_i^*a_j=0\) for \(i\ne j\) isolates \(P_i b_\ell\) in the coefficient at \(i+\ell\).
Clearing both finite lists on the right as in the claim preserves each range closure because right multiplication by an affiliated unit preserves the left support.
This proves the two implications for affiliated coefficients too.
The union of the finitely many allowed difference sets is finite, and a dense span of coefficient ranges forces its projection sum to be one.
The identity multiplier suffices in the converse direction.

### Windows and the derivative

The linear pencil recursion works directly over either field.
Unit triangular blocks produce the letters, diagonal sums give addition, and the off-diagonal block \(-\beta\gamma\) gives the product in the stated order.
The bordered block with off-diagonal entries \(\alpha,-\beta\) has Schur complement \(\alpha L^{-1}\beta\), so the inverse gate needs only the supplied actual unit.
The same reasoning applies to individual rational coefficients over \(W\).
Adding their state equations before shifting gives \(N\) copies of each constant pivot inside the window and zero extra exterior constraints.
Eliminating these copies over \(\mathcal U_W\) preserves the nullity of the full rectangular system, including the two original exterior rows.
This argument requires no bounded inverse or lift on every Hilbert vector.

On the actual Hilbert kernel \(Qv=Bx\) gives both uniqueness of \(v\) and \(Ux=Dx+Cv\), since \(Bx\) lies in the range of \(Q\).
Polar decomposition preserves dimension on projecting to the closure of the input image.
Distinct displacements at any output height have orthogonal ranges \(R_i\ell^2(W)\).
For the initial space \(P_i\ell^2(W)\) exactly \((N-|i|)_+\) input heights are possible.
Counting the \(Nh\) interior rows and the exterior maps \(Q_-,Q_+\) gives the other bound, also for \(N=1\).
The sums \(\sum_i\min(N,|i|)\mu_i\) increase to the first moment with the same upper bound for every \(N\).

The [interval finding](Yin_R_A0167_v1.md#cyclic-windows) applies to \(L\) on the direct product with all output equations imposed.
Indeed consecutive shifts overlap in precisely an \((N-1)\)-window kernel, so the first \(j\) copies span dimension \(d_N+(j-1)e_N'\) over \(W\) after closure.
The two trace compressions there identify the limiting dimension per translate with the group dimension of the generated subspace.
Projection onto the input is injective on that subspace, and every height component of every projected translate belongs to the range of \(\sum_{|i|<N}P_i\).
This proves the increment bound independently of subtracting upper bounds.
For finite support, the intermediate heights along each monotone shift chain lie between its endpoints.
These chains therefore attain the input bound for all \(N\) in one realization, and subtraction of the equalities gives the exact increments.
The coefficient elimination above preserves them.
Faithfulness gives necessity of \(F\subseteq(-N,N)\) for \(e_N'=1\).

On a spectral cut where \(|Q(c)|\ge 2\epsilon\), norm continuity gives the lower bound \(\epsilon\) for nearby \(Q(z)\).
The image of the cut has the same trace by polar decomposition.
For an intermediate factor \(T\), imposing that \(T\xi\) lie in the range of a projection \(p\) loses at most the trace of \(1-p\), by the right support of \((1-p)T\).
These estimates in finite matrix amplifications justify convergence in measure of the inverse difference and its products.
The continuous Fourier series agrees at each legal \(c\) with the resulting limit from the conull domain, since the squared tail norm on any vector is the sum of its squared \(P_i\)-components in the tail.
In the difference quotient the change of \(Q\) divided by \(\lambda-1\) tends to \(cQ_+-c^{-1}Q_-\), and inversion contributes the minus sign.
On each finite sum of initial projections the other evaluation of the quotient converges in norm to the indicated integer weights, including negative indices.
The cuts exhaust the identity, proving (7).
Successive initial column Gram matrices of an affiliated unit are units by injectivity, so their scalar Schur pivots yield matrix inversion in the same division closure.
This gives complex membership at a legal point and rational membership for rational data at \(c=1\) when legal.
The absolute first moment and the supremum of the occupied absolute indices give the two norms claimed.

### The seed and exact dimensions

Any failure in the [original contract](../../tasks/Yin_T_A0001_v1.md#contract) restricts to the finitely generated subgroup of the matrix supports by replication on right cosets.
The [range finding](Yin_R_A0201_v2.md#all-real-nullities) covers precisely the unrestricted torsion-free alternative, including a complex input of irrational nullity and an actual rational-coefficient projection for the singleton list \(\{1/2\}\).
The resulting group \(H\) and one finite expression for this projection can be fixed throughout.
This use entails no effectiveness assumption on \(H\).
The wreath product preserves finite generation and torsion-freeness.
Subgroup replication preserves traces, supports and actual inverses throughout.

The [binary cell finding](Yin_R_A0176_v2.md#decorated-lamps) allows nonabelian lamps.
Distinct copies of the one projection give independent bits, and nonzero shift degrees have zero trace.
The event \(01^n0^m1\) has probability \(2^{-n-m-2}\), and summing over \(m\) gives \(2^{-n-2}\).
The weighted motion uses just the cyclic translation with exponents one and zero.
Its stopped part is nilpotent on each finite cell, and length cutoffs exhaust the starting projection.
The final step and unweighted return give precisely \(u^n\) there.
All operations preserve the rational field.
The coefficient at height zero has trace \(3/4\), and (6) puts the conjugate in \(\mathcal N(K)\) with infinitely many lamp positions.

The relation \(eS p_0=S q_0p_1p_0=0\) removes height from the output coefficient and gives \(Q_+=-S p_0\).
The unweighted inverse is legal, so (7) applies at one.
For an allowed height \(\ell\) all states on a retained cell lie between \(\ell\) and \(\ell+n<N\).
The cutoff lifts are dense among allowed inputs and the \(1-e\) part has zero state.
The exact dimension follows, with increment \(3/4+\sum_{1\le n<N}2^{-n-2}=1-2^{-N-1}\).
Summation from \(d_0=0\) gives (5).
Duplicating the states forces equal lifts by injectivity, so subtracting their outputs and retaining the identity input leaves every window dimension unchanged.
The geometric tail gives all finite moments with unbounded \(M\).

### The two tests and the marked embedding

The block recursion (13)–(19) in the cited Schur realization uses only polynomial operations on syntactic words and inverse gates already defined after evaluation.
An integer pivot size is subtracted from the bordered rank.
The coefficient sum bounds the norm of the matrix by the triangle inequality, and spectral calculus gives the stated increasing lower estimates, computable using \(B_J\).
Thus nonvanishing is semidecidable on the promised expressions.
For complementary projections the two lower estimates confine the trace to an interval shrinking to a point.
Under integrality one scalar rank is one and the other zero, so the strict half threshold decides vanishing uniformly.
This proves the positive direction of test 2 without a decision procedure for the promises.

In the array group the bilinear cross term is translation invariant and has value \(\mathbf1_A(i,k)\) on the ordered pair in (9).
The central coordinate stays infinite even for empty \(A\).
The two torsion-free abelian layers in the base and the quotient \(\mathbb Z^2\) give derived length at most three and torsion-freeness.
The line \(i=0\) is excluded for \(k\ge0\), ensuring the original commutations.
The \(R_i\) reduce \(s,Y,z\) and each nonzero summand contains a faithful copy of the second regular action.
This proves the product embedding of \(\Gamma\).
On each summand the numerator of (1) equals zero or \(d-1\).
The bilateral shift has no square-summable fixed vector, so multiplication by the affiliated inverse gives (10).

For any infinite \(F\), the absolute indices are unbounded, independent of whether \(F\) can be enumerated.
The bounded-time halting test is decidable in \(B_W\) and never selects the zero index.
The resulting array law and the embedded copy of \(W\) give both word-problem reductions.
Positive mass at every occupied index makes the zero set exactly the complement of the diagonal jump.
Enumerating it in \(B_W\) would decide the jump by dovetailing, contrary to the diagonal machine argument.
The commutator words decide the jump using \(B_\Gamma\), and the search for positive rank of a word minus one gives the reverse reduction by a single jump query.

In the amalgam both lists project to free bases of their respective image subgroups, as seen by grouping consecutive powers with equal indices.
This proves freeness and trivial intersection with \(Z\), permitting the extension fixing \(Z\).
The relation \(t^{-1}bt=a\) and the formulas for \(h_i\) recover the entire base with a fixed list of words.
The finite-tree center argument applies in both constructions, so torsion-freeness persists.
The two vertex groups centralize \(d\), and the stable letter fixes it by the chosen edge isomorphism.
The quotient by \(Z\) in \(J_A\) removes the cross term, and a positive membership test permits recovery of the signed exponent by search.
This gives amalgam reduction and the central membership test in \(V\).
The prefix exponent test in the free image reconstructs the basis word by telescoping the conjugating powers.
Testing its lifted discrepancy in \(Z\) works for each list, including the empty word.
Thus both \(t^{-1}ft\) and \(tgt^{-1}\) pinches can be recognized and rewritten, and reduced words with a stable letter survive.
The fixed inclusion gives the converse reduction.
Consequently failure of 3 implies failure even of restricted 2, and the seed above produces failure of 3 from failure of 1.

### Ordered sequences and source boundary

The bit at \(-2\) is independent of \(e_n\), whose last prescribed bit is the zero at \(n\).
The split coefficients at \(2n-1,2n\) each contribute \(2^{-n-1}\) after scaling by four.
The three rounding intervals with error \(1/16\) keep \(2x-j/2\) in \([0,1]\), including the endpoints and ties.
At step \(n\), precision \(2^{-n-3}\) for \(r_k\) suffices given the preceding digits.
All columns fit one array, and the unused position \((-1,k)\) codes \(X\) without changing the trace.
The finite lamp normal form reduces \(B_W\) to \(B_H\), and (9) reads \(X\) back in the group.
Conversely the shrinking interval for the projection trace, with precision adjusted by four, yields a single approximation algorithm on \(k,N\).
Selecting both digits at the first halting step \(n\) gives precisely \(2^{-n}\), hence the asserted jump example.

All generator words and gates are fixed before the array is chosen.
In the four-copy border the lower equation determines exactly \(-L_0^{-1}B_0 x\) on affiliated columns, while the top condition is \(Px=x\).
The top block of \(Z_0\) is \(P\), so its right support is \(P\) and the range projection formula follows by polar decomposition and Gram inversion.
Thus the kernel projection has entries in \(D_{\mathbb Q}(J)\).
The unnormalized trace gives \(4\tau_J(\pi_k)\), including zero and one as possible nullities.
Fixed integer clearing and taking the adjoint square preserve the kernel for every prescribed substitution, even \(k=0\).

The source checks suffice for these uses.
The [two ambient closure definitions](../literature/MSY23/Yin_U003.md#definitions-47-and-410-two-closures-in-one-ambient-algebra), [tracial functional norm](../literature/AP18/Yin_U003.md#l1-predual-interface) and [affiliated operations and localization](../literature/JZ19/Yin_U001.md#regular-closure-definitions) apply in the indicated finite trace algebras.
The reviewer directly checked [DW13, v3, pp. 22–26](../../literature/pdf/DW13--arxiv-v3.pdf#page=22), Propositions 3.3 and 3.7, Corollary 3.9, Examples 3.11–3.12, Remark 3.13(ii) and the vertex-coset action.
They apply to the two connected graphs with the injective edge maps verified above, giving vertex injections, reduced-word detection and actions without inversions.
These established inputs are accepted at statement and applicability depth without a new full review of their proofs.

The reviewer also checked [Grabowski, v2, pp. 3–4](../../literature/pdf/Gra15b--arxiv-v2.pdf#page=3), Theorem 2, Proposition 3 and Remarks 4(2), [Löh and Uschold, v4, pp. 2 and 10](../../literature/pdf/LU23--arxiv-v4.pdf#page=2), Theorems 1.1–1.2 and Proposition 3.10, and [Boone and Higman, printed p. 47](../../literature/pdf/BH74.pdf#page=7), the remark on Theorem IV.2(A).
The claim keeps the torsion example, additional hypotheses of the decision and determinant-class results, diagonal jump and degree-preserving embedding in their respective comparison roles.
No priority conclusion is drawn.
The [other height expansion](../../claims/Yin_C_A0205_v1.md#realizing-the-height-expansion-faithfully) requires the preceding-layer hypothesis at positive depth, under which character invariance leaves just its constant coefficient.
The comparisons with [Laurent evaluation](../../claims/Yin_C_A0146_v1.md#statement), [full-row stabilization](../../claims/Yin_C_A0136_v1.md#statement), [two-sided denominators](../../claims/Yin_C_A0353_v1.md#a-mixed-pencil-with-no-two-sided-group-ring-denominator) and [vanishing orders](../../claims/Yin_C_A0153_v1.md#statement) have the scopes stated in the claim.
The two proposed routes remain sufficient conditions to investigate.
For \(H=C_2\) the averaging projection has trace \(1/2\), so the construction and the bounded-time halting argument apply unconditionally when torsion is allowed.
This review resolves neither universal test, gives no [group-ring zero divisor](../../tasks/Yin_T_A0002_v1.md#contract) and leaves [deletion of local commutation](../../tasks/Yin_T_A0003_v3.md#contract) open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Powers](#powers) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Powers](#powers) | [Statement](../../claims/Yin_C_A0395_v1.md#statement) | Both universal tests, restrictions, fixed template, oracle quantifiers, multiplier and window criteria, derivative and examples. |
| [Powers](#powers) | [Argument](../../claims/Yin_C_A0395_v1.md#argument) | Whole proof (1)–(10), all branches, actual domains, trace convention, simultaneous choices, source applicability and limitations. |
| [Powers](#powers) | [Range theorem](../../claims/Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Unrestricted complex failure to one rational-coefficient projection of trace one half. |
| [Powers](#powers) | [Binary cells and translations](../../claims/Yin_C_A0177_v2.md#decision-reviewed-decorated-lamps) | Binary law, weighted and unweighted motion on finite cells and the two-dimensional array group. |
| [Powers](#powers) | [Schur realization](../../claims/Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | Defined expression recursion, rank subtraction and kernel graph. |
| [Powers](#powers) | [Linear pencils](../../claims/Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) | Direct check of the pencil recursion and height-zero elimination over the two fields. |
| [Powers](#powers) | [Constant fibers](../../claims/Yin_C_A0132_v1.md#argument) | Conull specialization, constant descent and affiliated Gram pivots. |
| [Powers](#powers) | [Subgroup representation](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Right-coset copies, trace and inverse preservation. |
| [Powers](#powers) | [Window increments](../../claims/Yin_C_A0136_v1.md#interval-overlap-and-the-trace-estimate) | Dimension of the closed span of all translates for the full system. |
| [Powers](#powers) | [Two generators](../../claims/Yin_C_A0124_v2.md#two-generators-for-the-supplementary-group) | Basis construction with the central and algorithmic changes checked here. |
| [Powers](#powers) | [Normal forms](../../claims/Yin_C_A0377_v3.md#normal-form-source) | Amalgam reductions and both orientations of HNN pinches. |
| [Powers](#powers) | [Tree action](../../claims/Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | Vertex stabilizers and absence of edge inversions for the two embeddings. |
