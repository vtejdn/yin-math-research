---
author: Yin
---

# Simultaneous lifting with fixed language pieces

## Finding

At 2026-12-27T18:50 UTC I independently reviewed for Yin the complete statement and argument of [C2115 v1, initial decision of 2026-12-27T18:48 UTC](../../claims/Yin_C_A2115_v1.md#decision-initial).
I was a separate agent with no part in developing the proof.
I formed my judgment from the fixed mathematics and its necessary inputs without development discussion, drafts, defenses or prior findings on this claim.
I then checked the selected decisions of the three direct dependencies and the scope of their adopted review bindings in [R2075](Yin_R_A2075_v1.md#review-bindings), [R2083](Yin_R_A2083_v1.md#review-bindings) and [R2080](Yin_R_A2080_v1.md#review-bindings).
I find the proof correct, including the uniformity of (2) and the application through cycle rank 62.
I used the established inputs at the scopes below without a fresh audit of their underlying papers.
This finding concerns the lifting result and its graph application only.

### The mixed count

Cutting at the prescribed endpoints and then at distances at most \(L\) leaves a bounded number of chains because \(E\le C'L\).
The count of C2106 applies to the whole graph with these extra marks, so \(v-E\le0\) still follows from minimum degree two.
Allowing independent label choices across the cuts enlarges the sum.
The language pieces cost at most \(L^{O(B)}\theta^u\) by subword closure.

For the other \(N=E-u\) positions only the number of chain ends matters in the weight estimate of C2114.
There are \(N-O(1)\) internal turns, and the bound on the number of exceptional turns uses disjointness of their positions within these chains.
After splitting the nonsingle classes into pairs and triples, the graph of turns has degree at most six and at most \(N\) choices of a root turn.
With \(d=16516\) and \(\beta=129^2/16513\), I checked \(6\beta^j(129/d)^{j/2}<0.048\) for \(j=2,3\) and \(\log(d\beta\,129)<16\) for the singleton cost.
The nontrivial components and isolated variables together cost at most \(\exp((0.0012+0.00001)N)\) after normalization, while \(\log(129/\sqrt d)>0.0037\).
This gives (4) even for short residual strings, with the empty product when \(N=0\).
For \(b<\sigma E\) the exponent before summing specifications is at most \(-b_*E+16\sigma E+o(L)=-3b_*E/4+o(L)\).
Thus the language family and its subexponential specifications leave an exponent at most \(-b_*L/2+o(L)\).

### From intervals to full classes

Compressing the used positions preserves their order, all overlaps and the two orientations of each interval.
With \(C,J\) fixed, each ordered list of endpoints, signs and string indices costs only polynomially many choices.
The cone length bound and girth give bounded numbers of inner boundaries and interval pairs.
Two visits to the same directed edge in one immersed walk enclose a cyclically immersed loop, so after marking the starts each chain is traversed only boundedly often.
The same polynomial count therefore includes the union of images, cancellations, all arc pairings and every union \(R\) of simple cycles.
It never requires the letters of the chosen paths.

An arc or cancellation reverses both order and sign in boundary coordinates.
Changing to the reference orientations preserves this correspondence, giving (5) also on overlaps.
A composition along a specified path of partial maps has interval domain by successive inverse images and intersections.
Excluding a return to the same position removes at most a point or the entire domain on the starting chain.
For fixed \(m\), cutting at the resulting endpoints gives boundedly many intervals and allows one fixed map to a terminal interval on each part of \(\mathcal B_T\).
Its labels form a contiguous subword or its inverse in the common language.
Every edge outside \(\mathcal B\) has a distinct partner outside \(\mathcal B\) by symmetry, so deleting \(\mathcal B_T\) from the partition leaves exactly \(\mathcal B\setminus\mathcal B_T\) as singletons.
Their number is at least \(\sigma E\) by (3).

A singleton here can fail availability only if a path in the full identification graph goes beyond radius \(m\) to another edge of \(R\) or a terminal.
Its radius \(m\) ball then contains at least \(m+1\) positions.
Two such balls cannot meet because their centers have distance greater than \(2m\).
The full graph has at most \(C''L\) positions, so fewer than \(\sigma E/2\) of these singletons fail.
Only \(m\) and the fixed specification bounds need to vary with \(C,J\) in this argument.

### Elimination and the list

Available edges belong to distinct classes, and protection excludes at most \(aL/4\) of them.
The rest of the chosen simple cycle avoids the class being eliminated.
The complementary path from the initial to the terminal vertex has the same value under \(\pi\) because the cycle is in the sampled graph.
Keeping the original identification graph throughout prevents a later substitution from changing a terminal or a protected name.
Replacing traversals and splitting closed walks at repeated vertices reduces the constraints to the remaining simple cycles.
Back substitution therefore kills all inner boundaries, and matching inverse arcs and restoring cancellations proves every equation with the same assignment.
When there are no inner boundaries the original letters suffice.

Above \(4sL/a\) the unexpanded list excludes at most \(sL\) more classes and can be avoided.
Below this threshold, including equality, averaging over at least \(aE/2\) choices gives the stated multiplier, even for repeated and unused names.
In a range \(U/2<E\le U\), the forest of C2114 with the deletions of cycle length at least \(h\) restored has girth at least \(h\) by considering the earliest deleted edge in any cycle.
Its rank counts the restored edges.
Summing the rank bounds at \(h=2^jL\) gives \(\sum l=O(U\log^2(2+U/L))\).
Hence the logarithmic growth in this range is at most \(4\sum l/(aU)\).
Summing from \(U=4sL/a\) down to \(L\) and absorbing the initial factor \(s\) gives (2) with a constant depending on \(a\) alone for this law.

### The graph family

For a component of rank \(r\), the identity \(\sum_v(\deg v-2)=2r-2\) and the minimum degree bound give at most 123 reduced successors at each step.
The three letters with \(f=z\) are ordinary and the extra letters have \(f=1\).
If \(\bar t\) is extra, reduction excludes one of the three extra successors.
These facts give the two bounds in (7).
For \(q=199999/200000\) I obtain the exact margins
\[
 q-\big((117+3z)/129+3\rho\big)=\frac{110741}{142011800000},
 \qquad
 qz-\big(2+(118+3z)\rho\big)=\frac{9312069}{206412500000}.
\]
Thus iteration from the \(2e\) oriented edges gives \(2ezq^{h-1}\), which suffices for the example with \(B=2,\theta=q\).
Suppressing degree-two vertices and marking circle components leaves boundedly many edges and components, hence polynomially many subdivisions.
Taking \(\epsilon\log(16516)\) strictly below both positive family exponents absorbs this polynomial factor.
The uniform estimate of C2111 applies directly to the resulting path languages of nonempty reduced words and gives one event covering all lengths.
Every nontrivial element of a component fundamental group has a nonempty immersed representative with reduced label, so this event gives the asserted injections.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2115_v1.md#statement) | Deterministic families satisfying (1), systems and lists chosen after sampling, simultaneous assignments, literal constraints, uniform length (2), and the immersed graph example through rank 62 with all lengths. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2115_v1.md#argument) | Whole proof including (3)–(7), polynomial specification count, signed interval compositions, disjoint balls, substitution, list growth and graph counting. |
| [Finding](#finding) | [C2106](../../claims/Yin_C_A2106_v1.md#decision-reviewed-weighted-words) | Original matching law, signed alphabet, quotient, turn weights and the injective embedding estimate (2) with additional marks. |
| [Finding](#finding) | [C2114](../../claims/Yin_C_A2114_v1.md#decision-reviewed-free-pairs) | Free cone pictures and arc intervals, cycle rank (1), the signed partition weight calculation on residual strings, and shortest cycle deletion with the spanning forest bound. |
| [Finding](#finding) | [C2111](../../claims/Yin_C_A2111_v1.md#decision-reviewed-adaptive-subgroups) | Uniform language estimate under (3) giving a simultaneous linear lower bound at every length for the graph family. |
