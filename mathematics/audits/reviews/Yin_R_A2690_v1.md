---
author: Yin
---

# Independent review of prescribed lengths in two generators

## Finding

At 2026-12-31T08:31 UTC I found the full [statement](../../claims/Yin_C_A2706_v1.md#statement) supported by the [argument](../../claims/Yin_C_A2706_v1.md#argument) at the stated scope.
I reviewed the fixed text in an isolated agent context, with no role in its development.
I used the mathematical text, the specified dependency passages and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), without prior findings or development discussions.
I checked the following uses of the cited results, taking their indicated conclusions as inputs.

**Encoding and inclusions.**
In a reduced word in the \(u_j\), a first cancellation of opposite \(b\)-letters would require consecutive inverse \(u_j\)-letters.
Likewise the only empty separators between consecutive \(u_2\)-letters in a reduced word in the \(f_i\) occur at equal indices with matching signs.
Projecting the prefix at any surviving occurrence kills the earlier conjugates and leaves \(v_i\), even if some codes are prefixes of others.
The reduced prefix thus costs at least \(|v_i|\), and the occurrence costs one more.
For the upper bound \(|f_i|_D\le 6|v_i|+5\), so the defining commutator costs at most \(12(1+|v_i|)\).

Counting \(t\) verifies injectivity at both ends of each HNN edge even for identity or repeated marks.
The transport of [C695](../../claims/Yin_C_A0695_v1.md#argument) is the inverse of the symbol in [C377 v4 (G5)](../../claims/Yin_C_A0377_v4.md#quotient-graphs-and-the-equality-of-edge-kernels) for the same incidences, giving (6) from \(t\) to \(g_i t\).
Killing the base gives a left inverse on the stable letters.
Thus both maps of the amalgamating group are injective.
The [reduced loop criterion](../../claims/Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) gives the vertex inclusions.
A cyclically reduced loop with a crossing retains crossings in every positive power, so cyclic reduction puts torsion in a vertex.
Only finite paths enter these arguments, also for countably many edges.

**Lower length bound.**
In [C2705 (6)](../../claims/Yin_C_A2705_v1.md#enlarging-the-common-subgroup) the prefix \(d\) puts a conjugated \(t^{\pm1}\) in the factor indexed by \(dF\).
The final projection of \(q\) to \(D\) is trivial and the retraction onto the factor at \(F\) fixes \(q\).
Discarding the other positions cannot increase the total distance by the triangle inequality.
The shifted tree presentation recovers \(L\) in both directions since the edge at \(w,w f_i\) is precisely (6) conjugated by \(w\), and every copy of the base is a translate of the root.
Its tree group is therefore the stated kernel.

At each entrance into a run, the preceding retained word is empty or has a different first signed letter.
Consequently \((w')^{-1}w\) retains the entering letter, so (5) pays its full cost on a distinct transition.
After grouping the branches, a reduced path with crossings cannot represent \(q\), since multiplying by \(q^{-1}\) at the root leaves the internal exclusions intact.
Pinches match crossings in nested or disjoint intervals.
Each outermost interval starts at the departure for an original run and transfers a single cyclic power, even if it encloses several excursions.
The positive branches transfer powers of \(g_i t\), the negative branches only powers of \(t\).
This assignment uses the actual departing edge even when its image coincides with another edge image.
For a block starting at shift \(r\), the lamp positions are \(r,\ldots,r+k-1\) for \(k>0\) and \(r-1,\ldots,r+k\) for \(k<0\), with no lamp for \(k=0\).
The ordered contributions at zero multiply to \(q\) and use at most one mark per charged interval.
This proves \(\ell_c(q)\le |q|_{P(Q)}\) without commutativity or a bound on the exponents.

**Lengths and effectiveness.**
Distinct levels \(k>0\) use distinct lengths \(Mk\) with \(2^{Mk}\ge A^k\).
The triangle inequality and the one-letter tests give both cost bounds, including the trivial group by the empty product.
For \(n\ge1\) the integer codes cost at most \(2+\log_2 n\).
The ball count forces \(n\le 2(3^k-1)\) for distinct nonidentity marks of maximum length \(k\), giving the claimed order.

For finite markings, the \(a\)-exponents reconstruct the three-letter word by telescoping, and moving the binary letters to the right proves sufficiency of the prefix test with trivial final projection.
There are at most as many recovered letters as original \(b\)-letters.
In \(L\), the exponent test gives the only possible power, equality in the free product decides membership, and a transfer cannot increase base length in the chosen alphabet.
Comparison with the stable projection tests membership in the retract.
In the amalgam, each merged or transferred label still represents a contiguous part of the input.
Retraction to \(D\) bounds its reduced image by the original length, so successful transfers in either direction insert at most that many letters.
A linear number of pinches with polynomial scans and free product tests therefore gives polynomial time and query lengths in the stated parameters.
Eliminating the auxiliary generators substitutes fixed words for each mark and works also for enumerated relators.
The substitutions give the reverse word reduction, and the bounded queries at fixed \(n\) give continuity.

**Graphs and simultaneous products.**
With the same maximal tree, each old edge relation uses its original incidence words and the same stable symbol.
Collecting all private generators gives precisely the HNN presentation over a single base followed by the free enlargement, with the private stable subgroups embedding jointly by the free product normal form.
The free products and free groups are available simultaneously by [C2694](../../claims/Yin_C_A2694_v1.md#closure-under-graph-actions).
Only the new cyclic edges enter [C2702](../../claims/Yin_C_A2702_v1.md#statement).
The stable retraction kills every conjugate of the base, so the coset stabilizers there are trivial.
This supplies the pair actions together with unchanged factors required by [C2705, part 3](../../claims/Yin_C_A2705_v1.md#operations-on-the-pairs), including infinite index in the countable free group.
Projection onto the regular labels is equivariant and measure preserving, and freeness identifies the orbit coordinates and diagonal traces after pullback.
This gives the mixed product conclusion without restrictions on the original edge groups beyond injectivity.

Use the single-vertex case with unchanged factors, including \(H_*\) from [C2588](../../claims/Yin_C_A2588_v1.md#statement) when passing to \(V\).
[C2704](../../claims/Yin_C_A2704_v1.md#statement) applies to exactly three marks regardless of the initial list, so its metric constants are fixed.
It gives the required inclusion of \(H_*\), exclusion of nontrivial sofic images and torsion assertion, and its finite-list algorithms compose with the preceding ones.
Conversely, for each required input use its own output, and for each copy of \(H_*\) use any output from the nonempty family.
Repetitions and separate subgroup inheritance in [C2586, part 2](../../claims/Yin_C_A2586_v1.md#statement) justify this simultaneously.
For \(P(Q)\) alone the two directions use only the original inputs.
Constant coefficients give the regular sign under the product hypothesis.
Independently, right cosets give copies of the original left convolution, with the same identity-vector trace summed over the matrix diagonal.
Thus the full singular law, including its zero atom, the omitted-zero integral, matrix size and coefficient sum are preserved.
The conditional lower bound leaves the unrestricted and torsion-free questions of A0006 v2 open at this scope.

**Source coverage.**
The direct mathematical inputs are identified above, including the normal form recorded in C377 v4 and C695 with their Diekert–Weiß locators.
I found no missing proof input in the inspected argument.
I did not re-audit the upstream proofs or primary editions, or verify the introductory Olshanskii–Osin and Higman–Neumann–Neumann comparisons, which supply no step of the argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2706_v1.md#statement) | Entire statement, including the length and finite-list quantifiers, both constructions, graph replacement, product equivalences and regular matrix assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2706_v1.md#argument) | Entire proof, including coding, kernel and branch reductions, the cost of powers, algorithmic bounds and all direct dependency applications at the scopes above. |
