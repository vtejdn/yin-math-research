---
author: Yin
---
# Independent review of the injective element with a heavy logarithmic tail

## Finding

At 2026-12-21T16:24 UTC I found that the [argument of C1114 v1](../../claims/Yin_C_A1114_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1114_v1.md#statement).
The scalar example permits involutions.
The torsion-free conclusion concerns a matrix and assumes failure of [complex strong Atiyah](../../tasks/Yin_T_A0001_v1.md#contract).
This finding makes no Task completion decision.

I reviewed the [initial proposal](../../claims/Yin_C_A1114_v1.md#decision-initial) for Yin in a separate agent context with no role in development or repair.
Its unfiltered worktree Git blob ID was `62d7ed8d825db0bee78d8d6bd323b29f164e912c`.
I received the fixed input, scope and instructions without proposer dialogue or defenses.
I formed my findings from the statement, argument, required mathematics and source material before consulting the assessment and earlier review findings.

### The finite inputs

The parameters in the proof of C1108 work for every sufficiently large multiple of \(2000\) in the exponent.
I checked its prime products, corrected face relations, (12)–(13) and repetitions against [R1065](Yin_R_A1065_v1.md#finding), using that finding also for the signed costs of C1107 and C1110.
In particular, the repeated maps have one polynomially bounded multiplier and \(n=JTn_0\) is polynomially bounded.
The coefficient sum of any row or column of the output on the specified graph is at most \(2D_0\,2^{N_{\rm line}}/Q\).
Here \(\log_2 Q\ge m\lfloor P/m\rfloor>P-m\) and \(N_{\rm line}=o(P)\), giving the asserted threshold.
The graph has dimension \(n\) since projecting back to the identity rows recovers the input.
Eliminating \(B_*\) uses rational shears, and the remaining unit labels, nonzero scalar coefficients and multipliers are rational group-ring units.
Thus the factorization certificate uses only \(1\) and \(\zeta-1\) between two units.
The slack \(P^{10^{-10}}\) absorbs the fixed cost constant in the searched bound.

The link, tree and central kernel arguments of C787 apply to these complexes as in [R739](Yin_R_A0739_v1.md#the-central-generator).
The subdivision has bounded affine coordinate slopes on finitely many shapes, including isolated edges.
The image of a grid triangle under the contraction has diameter at most \(2\sqrt{2}M/q\).
The variation of each chosen coordinate is therefore less than \(1/3\), also for the prescribed boundary labels whose initial coordinates are at least \(1/2\).
At a common image point all three vertices lie in the supporting simplex.
Projection gives a finite test with the correct boundary, and any successful filling proves triviality.
After free product reduction the words trivial in the quotient are precisely powers of the infinite central generator, so the enumeration terminates with a unique exponent.
This tests both rational certificates uniformly.
One algorithm works for all the scales once a sufficiently large starting exponent is fixed.

### Injectivity and the spectral comparison

The selected case of C414 (4), checked against [R356](Yin_R_A0356_v1.md#fixed-word-problem), supplies one fixed actual rational projection even for a complex witness of irrational nullity.
In the unrestricted case the two-element group supplies it directly.
The gate and copy equations have unit triangular pivots and at most \(2s_X+k\) copies, including repeated uses.
Eliminating these pivots preserves nullity and lifting through them preserves the lower bound on positive mass.
The five matchings and alternating routing in C482 realize the padded matrix, as checked in [R424](Yin_R_A0424_v1.md#fixed-word-matrix-finding).

I checked the addresses and two list constructions of C491 against [R433](Yin_R_A0433_v1.md#finding).
The product of the centered free symmetries has Haar law, so each \(|B_j|\) has no kernel and its mass below \(1/(16d)\) is at most \(1/(16d)\).
The sign flips give full matrix units, and conjugation by \(D_*\) uses actual inverses there.
On the marker corner the evaluated lists give exactly the instructions, so these commute with the address cutoff even if individual stable letters do not.
On a full time orbit only the term of degree \(T_{\rm time}-1\) of the geometric inverse reaches the last string from the start.
The final shift cancels with the correction by \(S^{-T_{\rm time}}\).
Thus (3) acts by the identity off the starts and by a product of affiliated units on the starts, since \(z\) has infinite order and \(\Phi(A')\) is injective.
The prescribed zero instructions on shorter orbits give the identity there.

For (4) the character of each shift fixes its marker, including the column rotation in \(W_0\) for the row shift.
A nonzero kernel of \(1-(1-p_i)V_i\) would give uncountably many positive-dimensional eigenspaces of \((1-p_i)V_i\).
Polynomial interpolation on affiliated columns makes every finite selection a direct sum, impossible by finiteness of the trace.
On a sector with \(k>0\) marks in \(b\) steps the first return \(R\) satisfies \(R^k=V^b\) on the marked input, counting repetitions of shorter patterns as in [R686](Yin_R_A0686_v1.md#first-returns-and-the-row).
The second test then forces invariance under \(V^{b(1-k)}\), which has no nonzero fixed vector for \(k>1\).
The first test excludes the empty pattern and the entire singly marked input passes both tests.
The second pair reduces \(\Pi_0\), where its marker is a projection with commuting translates.
Thus every coordinate of any kernel column lies in \(\Pi_1\), where (3) and the lower pivot give zero kernel.

On \(E\Pi_1 E_t\) the similarity loses at most \((16d)^d\).
The lift preserves dimension by its coordinate inverse, and all test rows vanish on its range.
Multiplication of a closed affiliated operator on the right by a bounded projection is closed, so the bounded restrictions on this range give the required domain inclusion.
The trace factors are at least \(15/(16D)\), \(c_0/T_{\rm time}\) and \(1/(32m_{\rm time}^2)\).
The Gram operation squares the threshold.
The auxiliary system of C347 uses only actual inverses and has fixed size, since the two new long powers are single labels.
C448 (5) states the bounded-complement case.
For the possibly unbounded Gram output the graph argument at the end of [C491's comparison](../../claims/Yin_C_A0491_v1.md#comparison-of-the-positive-singular-values) applies directly.
The complement times its low spectral projection is bounded, the lifted column has that projection as right support and the estimate extends to its closed image by boundedness of the linearization.
The pivot preserves nullity.
With \(D\le2N_X\) these comparisons give (5).

### The groups and the simultaneous bound

The finite choices in [R1052](Yin_R_A1052_v1.md#a-fixed-integral-test-on-recursively-presented-groups) require no spectral oracle.
In each list subgroup a reduced word in the free projection recovers the successive conjugating prefixes and exponents, including the empty list word.
Dividing out the actual lift and testing the remaining direct factor is essential.
Each pinch reduction shortens the stable-letter sequence.
For the distance construction I checked the lift tests in both projected lists and the endpoint retractions of [R389](Yin_R_A0389_v1.md#the-group-and-the-matrix-for-a-sequence).
Retraction gives both membership and rewriting in the amalgamated subgroups.
A zero-height word needs only a finite interval, so restriction to the marking, the shift extension and finite lamp lists give the asserted word algorithm.
The [normal forms](../../claims/Yin_C_A0377_v3.md#normal-form-source) place each finite-order element in a conjugate of a vertex group.
The shift quotients are torsion-free, and direct products of groups with torsion orders dividing two retain this property.

In C448 (6) propagation and the left boundary determine every input from the right endpoint, with norm factor \(\sqrt{2(j+1)}\).
The only remaining output is the prescribed pencil, including when \(j=0\).
The two rows at a closed edge belong to different intervals, so the input intervals reduce the Gram operator.
Summing origin positions counts the whole block trace once with weight \(2^{-j-2}\), as in [R390](Yin_R_A0390_v1.md#endpoint-rows-and-the-trace).
Only independent fair projections are required.
Taking the integral Gram matrix uses \(u^2\le u\) for (7).

The searched size bound gives \(d=O((\log P)^2)\), so the logarithm of the extra threshold factor in (5) is \(o(P)\).
The first qualifying \(P_j\) is comparable to \(t\) by the fixed ratio of successive scales.
Since \(2^{-j}=2^{j_0}P_j^{-10^{-10}}\), the exponent after weighting is \(-1+8\cdot10^{-10}\), leaving \(7\cdot10^{-10}\) to absorb all logarithmic losses.
This proves (1) at every sufficiently large real threshold.

### The single element and its law

In each dihedral factor conjugation by either involution interchanges the two powers in \(L_j\), giving centrality.
Each matrix unit uses at most two flips per site, so \(L_j B_j^{-1}=B_j\) clears the inverses with the stated square.
The resulting scalar is injective since all factors in (8) are affiliated units.
The central contractions cost no norm, and the cutoff and similarity give the stated \(15/(16D)\) trace factor and \((16d)^d\) threshold factor.
Padding is fixed, and squaring and constant rescaling only change the logarithmic parameter affinely.

The fresh cyclic factor preserves injectivity and gives a mixture of scaled circle laws with no zero atom.
Every set of positive Lebesgue measure in the stated interval has a part of positive measure bounded away from the top endpoint.
Faithfulness gives positive weight to scales whose intervals contain that part, proving the reverse absolute continuity.
The forward direction follows for each positive scale.
The lower moment integral dominates a constant times \(\int^\infty t^{\theta-2+\eta}\,dt\), including logarithmic divergence at equality.
The positive part of the logarithm is bounded.

I checked the definitions and Theorem 2.2 directly in [Chiodo, arXiv v4, pp. 1–3](../../literature/pdf/Chi14--arxiv-v4.pdf#page=3).
Enumerating trivial words supplies the recursive presentation required there.
Preservation of torsion orders makes every finite subgroup elementary abelian, and the right coset decomposition preserves the full law on passage to the finite presentation.
The word algorithm is claimed only on the supporting subgroup.

### Evidence and limits

I found no unresolved source issue at these uses.
I accepted the embedding theorem and the recorded geometric, normal form and arithmetic inputs at their cited scopes without a new audit of the general external proofs.
Restoring the initial selectors and omitting the subsequent decisions reproduced the reviewed proposal hashes for C1108, C1107, C1110, C787, C482, C491, C735 and C1095.
I used earlier findings only for the corresponding unchanged steps.
I did not run the large finite searches.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial proposal](../../claims/Yin_C_A1114_v1.md#decision-initial) | Fixed proposal and selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1114_v1.md#statement) | All quantifiers, scalar, torsion, spectral type, moments, word algorithm and conditional matrix. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1114_v1.md#argument) | Whole proof through (1)–(8), scalarization, spectral law and embedding. |
| [Finding](#finding) | [C1108](../../claims/Yin_C_A1108_v1.md#decision-reviewed-divergence) | Admissible exponents, triangular relations, (13), repeated copies, common multiplier and gate cost. |
| [Finding](#finding) | [C787](../../claims/Yin_C_A0787_v1.md#decision-reviewed-superlinear-loss) | Links, metric cover, free product quotient and infinite central generator. |
| [Finding](#finding) | [C448](../../claims/Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Dimension comparison, endpoint equations, nullity and weighted trace. |
| [Finding](#finding) | [C491](../../claims/Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Bits, lists, routing, time and marker factors, full inverses, similarity, trace and unbounded graph estimate. |
| [Finding](#finding) | [C482](../../claims/Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Gate elimination, matchings, binary routing and free lists. |
| [Finding](#finding) | [C735](../../claims/Yin_C_A0735_v1.md#decision-reviewed-first-returns) | First returns on all periodic patterns in (4)–(5). |
| [Finding](#finding) | [C414](../../claims/Yin_C_A0414_v1.md#decision-reviewed-fixed-word-problem) | Selected branch of (4) giving a fixed actual rational half projection. |
| [Finding](#finding) | [C347](../../claims/Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Algebraic auxiliary system and affiliated unit pivot. |
| [Finding](#finding) | [C1095](../../claims/Yin_C_A1095_v1.md#decision-reviewed-marked-control) | Finite choices for matching, routing, orbits and labels. |
| [Finding](#finding) | [C447](../../claims/Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) | Pair embeddings, lift and retraction tests, shift and linear pencil. |
| [Finding](#finding) | [Chi14](../literature/Chi14/readme.md#yin) | Theorem 2.2 for the recursive presentation and preservation of torsion orders. |
