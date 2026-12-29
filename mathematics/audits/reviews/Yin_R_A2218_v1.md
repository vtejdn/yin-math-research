---
author: Yin
---

# Independent review of the two ordered directions in C2252

## Finding

At 2026-12-29T05:24 UTC I found the full statement and proof of [C2252 v1](../../claims/Yin_C_A2252_v1.md#decision-initial) correct at the declared inputs.
I reviewed the proposal for Yin in a separate context with no role in its development.
I read the fixed statement and argument and checked the cited mathematical interfaces without prior findings on the proposal, development discussion or author defenses.

### Ranks on a double

Integrality on the edge gives a rank-closed division ring by the Schur calculation in C1985.
C417 applies to both incidences, so the support \(P\) of the edge expectation belongs to that ring in matrix size, has integral summed trace and dominates \(p\).
This also supplies the omitted-edge hypothesis of C158 v2 for descent of the regular closure.
The split rows are bounded over the two vertex algebras free over the edge algebra.
Each new variable has an identity pivot, so C398 (6) gives precisely the sum of the two restricted rank residues.
Both residues are in the same vertex monoid.
Adding either to the available negative of their sum gives the negative of the other.

The vertex criterion now gives rational \(e_i\) since the kernel of \(L_iP\) splits off \(1-P\).
Their meet is \(p\), and the rank identity gives the trace of their join as \(\mathrm t(P)\), forcing equality with \(P\).
Thus \(e_1+e_2+1-P\) is an affiliated unit.
Removing the initial projection of the sum map from the two individual projections leaves the anti-diagonal copy of \(p\), with first block \(p/2\).
C1985 justifies undoing the pivots, the Schur passage and the Gram equivalence in both directions.
For descent of \(y\), the graph system has one free scalar input and no free auxiliary coordinate.
Its integral rank gives the rational first-vertex projection \(e_1\).
C158 v2 (7) and (4) identify the range projection of \(F e_1\) with the graph projection because \(y\) is affiliated to that vertex.
Its rank is one, so the vertex criterion makes the projection rational and its first column recovers \(y\) by right division.

### The two subgroup tests

In (5) all old ends of distinct nonpure rows are disjoint modulo \(8d\) within each column.
The new ends range from \(8\) to \(6n+5\) when present.
The \(t_{j_0}\) exponent of a collected new syllable survives killing \(Q\), including for repeated or trivial marks.
This proves freeness and the two intersections with \(A_0\) by reduced words, also for the empty marking.
C561 supplies the infinite-order commutators killed in every finite-dimensional linear image.
The unequal ends then force \(a=b=1\) in such an image, and all listed generators are recovered from \(a,b\) by the other rows.

Modulo \(d\) the new pairs of positions are disjoint and avoid the two old loop positions and the three path positions.
Consecutive labels with zero intervening power therefore combine within one component.
On the path the exponent is the difference of the endpoint representatives, so a deleted label leaves equal residues.
Surviving new syllables prevent membership in \(A_0\) even after projection, which verifies (7).
For (8) the initial shift fixes the first start.
The terminal residue is forced by the start and the actual syllable, since the path label has infinite order.
The next intervening power preserves this shift until a new loop would require a forbidden start.
The final power forces equal shifts, also for a pure power by reduction modulo \(d\).

These tests justify the internal reductions of the two subgroups.
For \(T_B\) a newly collapsed internal term after projection would have equal shifts and hence a lift from the conjugated edge, unique by injectivity on \(K_A\).
This contradicts reduction before projection.
Transfers between reduced expressions in (9) multiply the tested factors by conjugates of \(C\) already in \(K_A\).
In a reduced \(T_A\) expression every outer edge term belongs to \(C_0\) by (8), so the tested \(A\) factors can all stay in \(A_0\).
Equation (7) then makes (9) identical on both sides, including the single-factor cases.
Every barred \(T_A\) word lifts, giving surjectivity on the intersection as required in (6).

### Doubling, generation and actions

The two lists give injective edge maps, and the normal forms and tree actions cited through C377 apply at each amalgam.
In particular finite subgroups fix vertices, preserving torsion-freeness.
C417 (5) applies to the integral supplements and barred amalgam by the cyclic and free edge calculations in C561.
Killing \(Q\) is injective on the edge, so C417 (6) supplies the remaining incidence.
C1985 and C158 v2 give the initial free product assertions, directly integral for trivial \(Q\), and C2095 v2 (4) applies with integral second vertex.
By (6) the first doubling subgroup embeds in \(\bar V\), and a \(T_A\) syllable outside \(T_B\) stays outside \(\bar T_B\).
Thus \(H\) embeds in \(\bar J\) by reduced words.
The barred double again has integral ranks by C417 (5), since its edge inherits integrality and thus has rank-closed regular closure.
Both quotients used for (6) of C417 are in the required class, so the double argument applies twice.
Closure under relative inverses and the ranks of kernel projections give the two directions of the regularity test.
Finite lists of edge identifications suffice for the presentation assertions.

The first fold excludes \(b\) from \(H\).
Both \(a_i\) and their conjugates by \(b^{-1}\) lie in \(H\), so \(v\) commutes with \(u\) as well as \(a\).
Both twists commute with both \(d\)-th powers, hence also with every recovered \(p_i,p'_i\).
Substitution gives the common factors \(v^M,u^M\) on the respective triples, which cancel in their commutators.
The unequal-end rows then recover the twists themselves, giving all four vertex copies by words depending only on \(n\).
Restriction to these copies kills every finite-dimensional linear image.

The affine actions agree on each doubling subgroup.
The translations of \(u\) and \(v\) are nonzero differences of coset vectors by the exclusions in (6) and the fold.
The conjugate inclusions ensure that \(b\) fixes \(T_B,aT_B\) and \(a\) fixes \(H,bH\).
Each twist acts linearly as the identity under its fold.
This gives the two cocycles, vanishing on the required cyclic subgroups, and nonzero fixed translations force infinite order.
C2250 (1)–(4) therefore applies in both orders, with zero counted in the pencil logarithm.

### Scope of the tests and sources

For countable inputs the numbered construction of C2095 v2 has the needed incidence equalities.
Its integer-rank kernel criterion gives the intermediate division intersection by C1985 (3), so intersecting again with \(U_Q\) yields the stated formula.
The fixed finitely presented input of C561 contains the universal subgroup of C413.
Right cosets preserve the regular spectral measure and injectivity.
Inclusion on both sides of the infimum in C561 (2) gives the same infimum with zero omitted, without an attainment claim.
The individual test instead uses the finitely generated support subgroup.
The separate monoid test of C2095 v2 (2) and the universal equivalence of C2090 (1) have precisely the required quantifiers.

I found no missing source input at these interfaces.
I used the recorded normal-form and tree sources in C377 v3 and v5 and the other fixed results at the scopes below.
This review does not re-audit the underlying sources or dependency proofs and does not decide the universal assertions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2252_v1.md#statement) | All embedding, generation, representation, comparison, rank, presentation and test assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2252_v1.md#argument) | Whole proof from the double through the countable and universal tests. |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A2252_v1.md#decision-initial) | Fixed proposal and exact dependency selection. |
| [Finding](#finding) | [C2250](../../claims/Yin_C_A2250_v1.md#decision-reviewed-random-extremes) | Cocycles, ordered comparisons and pencil bound. |
| [Finding](#finding) | [C2095 v2](../../claims/Yin_C_A2095_v2.md#decision-reviewed-numbered-embedding) | One edge, numbered embedding and fixed monoid test. |
| [Finding](#finding) | [C1985](../../claims/Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur and Gram operations, free product criteria and intersections. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Filtrations, supports, graph and quotient hypotheses. |
| [Finding](#finding) | [C158 v2](../../claims/Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Regular intersections and support identities (4) and (7). |
| [Finding](#finding) | [C398](../../claims/Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Word splitting and two-row rank identity. |
| [Finding](#finding) | [C561](../../claims/Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Auxiliary groups, free supplements and fixed template infimum. |
| [Finding](#finding) | [C377 v3](../../claims/Yin_C_A0377_v3.md#normal-form-source) | Amalgam normal forms and vertex embeddings. |
| [Finding](#finding) | [C377 v5](../../claims/Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | Tree actions and vertex stabilizers. |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Universal finitely presented torsion-free subgroup. |
| [Finding](#finding) | [C2090](../../claims/Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Universal integrality and complete deletion. |
