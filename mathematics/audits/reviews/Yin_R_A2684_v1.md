---
author: Yin
---

# Prescribed edge injections in unrestricted wreath products

## Finding

At 2026-12-31T07:55 UTC an isolated agent independent of proof development checked the whole statement and argument of C2700 v1 and found the proof valid at the stated scope.
The initial inputs were the fixed mathematics, the indicated dependency passages and the A0006 v2 contract.
A passage search also displayed surrounding text in the dependencies, including a reference to C377's own review.
No prior review record, assessment of C2700, development discussion or author defense was consulted.

### Paths and the finite permutation extension

In the rightmost-first convention of C695 the symbol for transport from \(v\) to \(w\) is \(t_e^{-1}\) in C377 (G5).
This gives \(e i_e(a)=j_e(a)e\), with the two maps distinguished even at a loop.
Only the path presentation, vertex inclusions and reduced loop criterion enter from C377.
These normal form facts apply to injective incidences independently of the hypotheses on three-adic quotients.

The first construction acts on paths before passing to the based loop group.
In particular there is no requirement that every copy of a source tree edge be trivial in the larger graph.
The state at both ends of a crossing is the same \(r\), so the output relation uses precisely the two prescribed translates on its copy.
Permuting identical factors transports the specified maps without changing their parameters.
For successive vertex moves \(t,s\), the identity \((str)^{-1}s=(tr)^{-1}\) in the state group gives the asserted multiplication on the relevant component.
Indexing by the terminal state makes the intermediate state for \(gh\) equal to \(\sigma_g^{-1}r\), as required by the left regular shift.

At opposite crossings a nonidentity intervening permutation changes the copy by free left translation, even if it fixes the incident factor.
For the identity permutation the same automorphism transports the excluded element and the incidence subgroup, preserving nonmembership.
No other adjacent edges can become opposite copies.
The positive crossing and vertex-only tests therefore give injectivity, including for loops and parallel edges.
The copied graph is finite and admissible.
Its group belongs to the original class, and C2694 allows the finite acting groups, regular wreath products and subgroups simultaneously.
For finite acting groups restricted and unrestricted powers coincide.

### Windows and the finite word test

All incidence positions and extra witnesses can be fixed before the windows are chosen.
Right Følner estimates for the finitely many right translates give both required bounds, including the joint bound for \(B\) by distributing the error over its elements.
A single good point provides enough distinct slots.
Both partial bijections extend by matching finite complements of equal size.
No equivariance of these extensions on the complement is needed.

For the two steps the final point is \(xq^{-1}p^{-1}=x(pq)^{-1}\).
The inverse of the permutation in the second label takes \(u\) to \(\tau_{x'}^{-1}\tau_{x''}(u)\), so the first lamp is evaluated at \((x')^{-1}\tau_{x''}(u)=p^{-1}(x'')^{-1}\tau_{x''}(u)\).
This checks the order even for noncommuting shifts and lamps.
Application to an element and its inverse bounds the disagreement with the actual inverse by the corresponding product error.
At a good point a one-position function is read at exactly its assigned slot because \(u\mapsto x^{-1}\tau_x(u)\) is injective.
Thus both incidence labels satisfy the required edge relation in the window graph whenever both endpoint tests succeed.

For a forbidden cancellation, a successful nontrivial shift separates the two permutations at \(u_1\) when the endpoints are good.
With trivial shifts a nonidentity value in another factor or at another position of the same factor suffices, even for infinite support.
Otherwise the value at the specified position lies outside the specified image there.
For a nonidentity vertex element without crossings it suffices to detect a shift or retain any nonidentity value.
The window graph uses products of finite permutation groups acting separately on copies of their respective factors, exactly within the first construction.

The state permutations preserve uniform measure, and each state determines a Bernoulli translation independently of the label field.
These maps are invertible in the indicated full group.
Counting each required good point or successful step separately gives a total exceptional probability at most \(N\delta\) for a finite \(N\) fixed by the tests and reductions.
This estimate uses invariance of disagreement under common composition and needs no independence between visits.
On success a reduced loop with crossings stays reduced as a path, including traversals whose tree symbols disappear in the presentation.
Any resulting nonidentity group element moves almost every Bernoulli point by independence and continuity of two distinct coordinates.
The reduced identity acts identically.
This gives the fixed-point tests with actual inverse letters.

### Products and scope

Every finite list uses independent model spaces, with repetitions and unchanged entries allowed by the same enlarged class.
Combining the finite sets into one of size \(m\) turns a kernel into an \(m\)-by-\(m\) matrix of kernels and scales the summed inner trace by \(1/m\).
This preserves the omitted-zero sign and supplies the product hypothesis needed in C2694 (2).
Constant group-ring coefficients preserve the regular trace by essential freeness, including the unnormalized outer matrix trace.
Taking \(P\) trivial retains every previous injection for iteration.
For countable graphs, each finite test lies in a finite connected subgraph whose reduced loops remain reduced in the full graph.
Hence the argument covers mixed finite lists at every such stage.

The bound zero answers both lower-bound questions on the resulting groups only.
This review covers the direct mathematical uses below and makes no Task completion finding.
The normal form references are identified in C377 and C695.
No external source was re-audited, and the historical comparison with BS22b supplies no proof input.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2700 v1 statement](../../claims/Yin_C_A2700_v1.md#statement) | All graph, injection, product, enlargement and determinant quantifiers. |
| [Finding](#finding) | [C2700 v1 argument](../../claims/Yin_C_A2700_v1.md#argument) | Whole proof, including the embedding, windows, reduced paths, mixed lists and iteration. |
| [Finding](#finding) | [C377 v4 presentation](../../claims/Yin_C_A0377_v4.md#quotient-graphs-and-the-equality-of-edge-kernels) | Orientation and tree convention in (G5). |
| [Finding](#finding) | [C377 v4 reduced loops](../../claims/Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) | Path and tree presentations, vertex inclusions and the reduced loop test. |
| [Finding](#finding) | [C695 v1 argument](../../claims/Yin_C_A0695_v1.md#argument) | Rightmost-first transport, opposite orientations and finite reductions. |
| [Finding](#finding) | [C2586 v1 statement](../../claims/Yin_C_A2586_v1.md#statement) | Separate Bernoulli shifts and the product condition (1). |
| [Finding](#finding) | [C2694 v1 test](../../claims/Yin_C_A2694_v1.md#a-test-on-probability-spaces) | Sufficiency of (2) with actual inverses and joint MDC. |
| [Finding](#finding) | [C2694 v1 closure](../../claims/Yin_C_A2694_v1.md#closure-under-graph-actions) | Adjoining finite groups, regular wreath products, subgroups and increasing unions with unchanged entries. |
| [Finding](#finding) | [C2695 v1 amplification](../../claims/Yin_C_A2695_v1.md#applying-the-determinant-condition) | Normalized finite full relation factor only. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace and omitted-zero convention and restricted scope of both bounds. |
