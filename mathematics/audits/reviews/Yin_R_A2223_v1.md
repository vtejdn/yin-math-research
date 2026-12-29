---
author: Yin
---

# Relation length and metric control for arbitrary powers of a marked pair

## Finding

At 2026-12-29T05:33 UTC I independently reviewed the whole [initial proposal in C2256 v1](../../claims/Yin_C_A2256_v1.md#decision-initial) for Yin.
I was the isolated reviewing agent and took no part in developing the proof.
I read the fixed statement and argument and the needed dependency texts without proposer discussion, defenses or prior findings on the proposal.
I find all four assertions proved with the stated hypotheses and quantifiers.

### Membership with the marks killed

The cyclic tests of C561 apply to the same auxiliary groups and commutators.
The starting residue and the syllable determine the next end in each column, also for the combined paths with label \(c^{i-k}\) or \((c')^{i-k}\).
The extra loop positions \(i,i-1\) are distinct modulo \(d\) and avoid \(0,-1,2,3,4\).
In \(K_B b^{-\epsilon}C\), after absorbing the initial old rows, cancellation of the power just before the first extra label would require the terminal residue \(i-\epsilon\) for the \(K_B\) factor.
Its only possible terminal residues are \(0,-1,2,3,4\).
Thus the suffix search sees the entire label.
In \(A_0 C\) and \(A_0 K_A\) the first \(T\) syllable survives left multiplication by \(A_0\), and the intervening reduced powers separate it from subsequent extra loops.
The permitted initial representatives suffice after absorption on the left.
All three tests recover factors, including when there are no extra rows.

For the outer vertices of \(X_A\), two surviving \(A_0\setminus C_0\) letters leave an internal nonedge \(B\) syllable.
With one letter, both shifted outer factors must be in \(C\), so C2252 (8) forces the two shifts to match the letter and the outer factors to lie in \(C_0\).
The zero-letter case follows directly from (8).
The left-column test gives the corresponding stabilizers and distinct orbits for \(X_B\).
These stabilizers give the stated incident edges, hence tracing a geodesic works in the connected translates.
At a common edge one can move \(C\) past \(a^\eta\) into \(K_A\) and use \(b^{-\epsilon}a^\eta b^\epsilon\in T_A\) to obtain the factorization in \(T_A T_B\).
The reverse uses both shifts zero.
The median of the two centers and any shared vertex lies in both trees on the tested path.
At such a vertex a common edge anywhere gives a common incident edge by connectedness.
The full star at a \(B\) vertex or the \(A_0 K_A\) test detects it, since \(C a^\eta\subseteq a^\eta K_A\) and the reverse test uses \(\eta=0\).
Finally two possible transfers \(s,s'\) from \(t s=t's'\) satisfy \(s's^{-1}\in T_A\cap T_B\).
This preserves the next test on either copy and justifies the successive choices for \(H\), including the final single-vertex test.

### The bound on input relations

The three edge projections are isomorphisms onto their barred edges by C2252, including the intersection assertion (6) used for \(H\).
Hence each positive barred test needs only one inverse lift for the unbarred comparison.
In a current list every original letter visits the same barred vertex, since crossing a removed list returns to its starting edge in the barred tree.
Each of the \(l\) blocks contributes at most one such letter.
There are at most \(l-1\) intervening transfers and one inverse lift, giving \(2l\) even for a membership test.
The final two-list test asks whether the two edge values multiply to the identity.

The expansions at the doubles work for either sign of the exponent by the commutations in C2252 and the exclusions \(b\notin\bar H\), \(a\notin\bar T_B\).
In \(u^m b^m\) the final \(b^m\in T_B\) can be read as the outer edge letter at the opposite vertex, as allowed by the visit convention.
The reduced expressions for \(H,T_A,T_B\) retain their internal nonedge letters after projection.
An outer return at a midpoint visits only the vertex on the other side from the adjacent reduced segment, and two outer letters alone visit opposite vertices.
This verifies the count successively for \(2k,4k,8k\), with zero powers discarded.

In the final free product the indices within a run of \(q_jt_j\) are distinct prefixes in the free \(t_j\) direction, taken after the inverse steps for a negative run.
Between indices from different runs a nonzero \(a\) power survives in the projected normal form.
End shifts and earlier blocks translate indices injectively within each factor.
Thus each copy \(Q_z\) receives at most \(8k\) letters in total, even if intermediate copies disappear in reduction.
Only these tests use the input table, with no bound required on the size of the barred searches.

### Retraction and consequences

The free row basis gives trees on the orbits \(\bar C z\).
Distinct marked row positions differ by a nonzero integer of absolute value below \(M\), so the pure-power test permits at most one nontrivial edge label per tree.
The two values on its cut give (4) in the displayed order even for noncommutative \(Q\).
The row for \(b^M\) makes \(F\) invariant under that power.
When \(M\nmid m\), simultaneous nontrivial values would put \(a^{i-i'}\) in \(\bar A\cap B=\bar C\) and then \(b^m\) in \(\bar C\), which is impossible.
Evaluation at the identity after the folds therefore gives left equivariance and (2).
The path bound and fixed recovery words give both metric inequalities, also for the trivial marking.

Recovery words of length at most \(L_n\) give the inverse comparison of relation lengths.
Expanding a Gram trace of order at most \(N\) uses at most \(2kN\) powers per term, giving the factor \(16kN\).
The finite table reduction and word recovery give equality of degrees, with C2095 v2 supplying the preliminary numbered case.
For each exact or upper degree class, C2099 supplies the universal equivalences.
A failure of the monoid condition persists by C2252 (3) and forces failure of closure equality on the output, while nonintegral ranks persist by inclusion.
For the fixed test of degree \(0'\), equality of residue monoids gives an input rank and an integer for each output rank separately.
It gives no uniform procedure for choosing them.

I checked the declared dependencies at these interfaces, accepting their established results.
External source verification, attribution completeness and Task completion lie outside this review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2256 statement](../../claims/Yin_C_A2256_v1.md#statement) | All four assertions, including arbitrary exponents, uniformity, the metric, moments and degree restrictions. |
| [Finding](#finding) | [C2256 argument](../../claims/Yin_C_A2256_v1.md#argument) | Whole argument from the barred algorithms through the fixed degree test. |
| [Finding](#finding) | [C2252](../../claims/Yin_C_A2252_v1.md#decision-reviewed-two-actions) | Construction (5)–(10), subgroup reductions, projections, recovery words, monoid and closure criterion (3). |
| [Finding](#finding) | [C561](../../claims/Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Tests in the two auxiliary groups and the column parsing procedure. |
| [Finding](#finding) | [C377 v3](../../claims/Yin_C_A0377_v3.md#normal-form-source) | Amalgam reductions, embeddings and transfers at junctions. |
| [Finding](#finding) | [C377 v5](../../claims/Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | Coset description of the amalgam tree and stabilizers. |
| [Finding](#finding) | [C2095 v2](../../claims/Yin_C_A2095_v2.md#decision-reviewed-numbered-embedding) | Degree preservation for numbered inputs and the fixed test with individual rank computability. |
| [Finding](#finding) | [C2099](../../claims/Yin_C_A2099_v1.md#decision-reviewed-prescribed-degrees) | Equivalences (1) on the unrestricted torsion-free classes at exact and upper degrees. |
