---
author: Yin
---

# Independent review of the two-generator embedding of cyclic amalgams

## Finding

At 2026-12-14T08:10 UTC I independently reviewed for Yin the entire [C579 v1 candidate](../../claims/Yin_C_A0579_v1.md#decision-initial) dated 2026-12-14T08:06 UTC.
The unfiltered Git blob hash was `c37cfd23fd42c67400f32757e9b1cbcf35bfdafa`.
I worked in a separate agent context and took no part in developing the proof.
I received the fixed input and scope without development dialogue, author defenses or prior findings on the candidate.
I formed my findings from the candidate, the relevant Task contracts, the mathematical inputs and the cited source passages before consulting the supporting project reviews and a format example.

The argument proves all three parts of the statement under their respective hypotheses.
In particular the algorithms are uniform in the indicated markings, the criterion for orders in sofic quotients works in both directions and the additional rank assumption covers mixed products with repetitions.
I found no outstanding proof or source issue in this scope.

### Normal form and the embeddings

At a finite stage the cyclic group embeds in every factor and in the preceding amalgam.
In an alternating word of syllables outside that subgroup, each maximal nonempty block of older factors remains outside it by induction.
The two-factor normal form then excludes membership even after multiplying the final syllable by an arbitrary element of the common subgroup.
A finite-order element preserves the finite subtree spanned by one orbit.
It fixes a vertex since the center of this subtree is a vertex or an edge and the action has no inversions.
The vertex stabilizers are conjugates of the factors, so torsion-freeness passes to each stage and to the union.
Torsion-freeness passes to products coordinatewise and through each shift extension by projection to its infinite cyclic quotient.

For any occurrence \(g_n\), the coordinate of \(h_n=g_nz\) in the independent cyclic factor is \(z\), also when \(g_n\) disappears under a row projection.
Repetitions and identity entries in a tuple are harmless.
The displacement \(P_n-1\) is odd, so two powers of two at this distance must have smaller endpoint \(1\) and larger endpoint \(P_n\).
With the indicated conjugation convention the first entry in (5) at \(1\) is \(p(h_n)\).
The inner commutator there evaluates to \(p(h_n)(k)p(h_n)(k-1)^{-1}\), which gives \(h_n\) at zero alone.
This realizes \(z\) by \(C_1\) and \(g_n\) by \(C_nC_1^{-1}\) in one copy of \(B\).
Projection commutes with the two translations, gives the marked epimorphism by definition of its image and realizes the projected generators in one copy of \(B_i\).
The distinguished occurrence in \(K_{i0}\) is reached after finitely many completed records, giving the required computable word.

### Uniform word tests

For a syllable of length \(n\), the search over \([-n,n]\) is exhaustive by the power length hypothesis and unique on success by infinite order.
The longest comparison has length \(2n\).
A transfer writes at most \(n\) copies of the distinguished letter or its inverse in a neighboring factor already represented in the input.
The total length never grows and the number of syllables drops even for a transfer of exponent zero.
A full scan for total length at most \(N\) uses at most \(3N\) comparisons on nonempty syllables.
There are at most \(N+1\) scans, including the final test.
The empty word and the final single syllable have the stated tests.
This gives uniform decidability on the countable markings even with unrestricted preparation time.

For a nonempty two-letter input of length \(N\), a nonzero outer shift already rules out identity.
For \(P_n>4N\) the gap to any other support position is greater than \(2N\), an upper bound on the difference between any two shifts occurring in the word.
At \(P_n+s\) all terms come from the same translate, with product \(p(h_n)^{e_s}\).
The retained \(z\) detects every nonzero \(e_s\) even after projection.
Conversely all those coordinates cancel when the exponent tests pass.

Put \(q=\lfloor\log_2(4N)\rfloor\).
The first \(q\) machine steps include precisely the delimiters for \(P_n\le4N\), including equality at the endpoint.
No unfinished record is needed.
There are at most \(6N\) remaining candidate coordinates and at most \(N+1\) constant intervals at each after testing the inner shift.
Their ordered products each use at most \(N\) letters from completed records, with \(z\) extracted separately.
The total length after separating rows is at most \(N\) in each interval.
The tuple data, machine descriptions and unary constants for all factors actually called fit in the output of those \(q\) steps.
In particular a call costs at most \(q(2N+1)^d\) steps before universal simulation.
Scanning the explicit transition lists and used tape portions incurs only polynomial overhead.
Comparing row labels costs polynomial time in \(N\) plus the binary length of \(i\), with no preparation on an unseen row.
Thus arbitrary delays of the enumerator affect the embedding words without invalidating either polynomial time bound.

### Sofic quotients and determinant bounds

The cyclic identifications are amenable for both finite and infinite orders.
Successive applications of ES10 give sofic finite subamalgams when the factors are sofic.
Every finite table lies in one such stage.
Finite coordinate projections distinguish any finite set in an unrestricted product, and the interval argument of C555 uses only finitely many base tests for each fixed interval before taking the shift extension.
These facts give soficity for the indicated row, and for the full construction and its finite products when all rows are sofic.

Restricting a map from \(L\) into a sofic group to each embedded factor of the row yields a sofic image with the same order of the common word.
Conversely, given one common order \(m\), all the chosen quotient maps agree on the cyclic subgroup after the quotient groups are amalgamated by their marked generators.
Normal form preserves order \(m\).
The resulting map from \(B\) factors through \(A_i\), killing \(z\) and the other rows.
Applying it coordinatewise preserves the value of the common word at the specified pair of sites with exactly that order.
The image of \(L\) is a subgroup of a sofic group, as required.
This is an existence assertion for each order.
When the entire row is sofic the explicit map to \(L_i\) already gives infinite order.

For an integral square matrix \(X\) one may restrict to the finitely generated support subgroup by right cosets.
In ES05 take \(A=X^*X\) and \(\Delta=A^*A\).
With zero omitted the logarithm for \(\Delta\) is four times that for \(X\), also for singular inputs with the empty product convention.
The finite models have nonzero eigenvalue product at least one, with normalization by the number of sites and the matrix trace summed.
This gives the asserted lower bound of zero.

### Mixed ranks

In the induction for \(W\times A_i\), all finite powers of \(W\) are sofic since the other factors are already sofic and reductions modulo powers of three separate points of \(H\).
This gives the determinant hypothesis of C459 independently of the rank induction.
The cyclic subgroup in each \(K_{ij}\) is amenable, so (2) of C459 gives equality of filtrations at both ends of each edge in a tree of these vertices.
Each vertex \(W\times K_{ij}\) has one fewer row amalgam and hence integral ranks by the mixed hypothesis and induction.
Right cosets preserve the regular trace on the common edge, giving denominator one and rank closedness of its regular closure.
All copies of \(W\) are identified and commute with every row factor, so the tree group is exactly \(W\times A_i\).
Equation (5) of C417 now gives integral nullities and hence ranks by subtraction from the column count.
Finite support suffices for the union.

Each matrix on \(B^l\times H\) uses finitely many rows in each copy.
The separate blocks \(I+3nE_{12}\) give commuting faithful copies of \(\mathbb Z\) independent of the block for \(H\).
This verifies the full starting hypothesis for C558.
For the unrestricted base on each power one projects a finite marking onto enough coordinates to preserve all nonrelations on successive finite balls, retaining \(H\).
The projected groups have integral ranks by restriction and common determinant constant zero by soficity.
C476 therefore passes integrality to fixed complex word matrices in the limit.
For each successive cyclic shift the finite sections in C509 still have complex group-ring entries over the kernel.
Their integer rank differences converge to the required rank.
The same reasoning applies to the second wreath product with every power and every extra \(H\).
The inclusion \(B_i\hookrightarrow B\) induces an injection on both unrestricted wreath products, placing \(L_i\) in the common ambient group.
Separate copies of this ambient group thus accommodate every mixed product, including repeated factors.

### Sources and limits

I checked DW13 v3, pp. 22–26, for normal forms, vertex injections and the tree action, ES10 v2, pp. 1–2, for Theorem 1 and ES05 v2, pp. 16–18, for the normalization and Theorem 5.
I accept these established inputs at the stated scopes without a new full review of their proofs.
I checked Dar15 v1, pp. 2–7, for the binary encoding, the successive powers of two and the exponent and overlap tests.
Dar15 and C562 serve as comparisons.
The polynomial estimate here uses the actual elapsed times and does not rely on Dar15 for complexity or membership.

The construction gives no polynomial bound on the embedding words and makes no finite presentation claim.
The rank transfer requires the stated hypothesis on mixed products of input groups.
The restricted conclusions leave [A0001](../../tasks/Yin_T_A0001_v1.md#contract), [A0004](../../tasks/Yin_T_A0004_v1.md#contract) and [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0579_v1.md#decision-initial) | Open decision of 2026-12-14T08:06 UTC and all selected inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0579_v1.md#statement) | All hypotheses and conclusions of parts 1–3, including uniformity, common orders and mixed products. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0579_v1.md#argument) | Whole proof including (1)–(5), cutoff, projections, both order implications, determinant convention and rank transfers. |
| [Finding](#finding) | [C377 v3](../../claims/Yin_C_A0377_v3.md#normal-form-source) | Amalgam injections and reduced words as in [R304 v3](Yin_R_A0304_v3.md#compatible-hnn-finding). |
| [Finding](#finding) | [C377 v5](../../claims/Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | Vertex stabilizers and action without inversions as in [R304 v5](Yin_R_A0304_v5.md#general-prime-finding). |
| [Finding](#finding) | [C555](../../claims/Yin_C_A0555_v1.md#two-generators-suffice) | Shift convention, coordinate commutator and soficity of unrestricted wreath products as in [R498](Yin_R_A0498_v1.md#finding) and [R499](Yin_R_A0499_v1.md#finding). |
| [Finding](#finding) | [ES10](../../literature/pdf/ES10--arxiv-v2.pdf#page=2) | Theorem 1 over finite and infinite cyclic subgroups of sofic groups. |
| [Finding](#finding) | [ES05](../literature/ES05/Yin_U001.md#es05-u001) | Theorem 5 for square integral matrices with the zero singular values omitted. |
| [Finding](#finding) | [C459](../../claims/Yin_C_A0459_v1.md#statement) | Equation (2) with coefficient group \(W\) and an amenable subgroup of the sofic factor as in [R401](Yin_R_A0401_v1.md#coefficient-descent). |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#conclusions) | Part 2 and (5) with rank-closed edge regular closures as in [R359](Yin_R_A0359_v1.md#rank-filtrations). |
| [Finding](#finding) | [C558](../../claims/Yin_C_A0558_v1.md#two-generators-preserving-the-rank-condition) | Two unrestricted wreath products preserving all powers and extra factors as in [R502](Yin_R_A0502_v1.md#finding). |
| [Finding](#finding) | [C476](../../claims/Yin_C_A0476_v1.md#statement) | Part 3 for fixed rectangular word matrices with common constant zero as in [R418](Yin_R_A0418_v1.md#finding). |
| [Finding](#finding) | [C509](../../claims/Yin_C_A0509_v1.md#statement) | Equation (1) for the rank increments over the kernel of each shift as in [R452](Yin_R_A0452_v1.md#finding). |
| [Finding](#finding) | [C562](../../claims/Yin_C_A0562_v1.md#the-regular-traces-on-the-two-generator-groups) | Infinite lists and ordered products at overlaps as in [R507](Yin_R_A0507_v1.md#finding), for comparison. |
| [Finding](#finding) | [Dar15](../../literature/pdf/Dar15.pdf#page=5) | Theorem 1 and Corollary 1, p. 3, the construction on p. 5 and Lemmas 2–4 on pp. 6–7, for comparison. |
