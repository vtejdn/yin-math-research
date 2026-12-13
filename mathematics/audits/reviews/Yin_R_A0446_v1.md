---
author: Yin
---

# Independent review of simultaneous recovery with control of the word problem

## Finding

At 2026-12-13T22:14 UTC I reviewed the [initial C503 v1 candidate](../../claims/Yin_C_A0503_v1.md#decision-initial) of 2026-12-13T22:10 UTC for Yin.
The unfiltered Git blob hash was `0850b2a07b10424152a524f7e4daffd35ed8e2e2`.
I worked in a separate agent context and took no part in developing or repairing the proof.
I received the candidate locator, hash and review scope without development dialogue, defenses or prior findings on C503.
I formed my initial findings from the candidate, the original questions and the mathematical inputs before consulting reviews of those inputs.

**Verdict.** The whole argument establishes parts 1–3 and the equivalences concerning (3).
In particular one factor works for every group on the list and every conjugation-stable coefficient field at once.
The proof leaves individual determinant class, \(\mathsf C\) and complete deletion undecided.

### One factor for all graphs

I checked the numerical input against [C502](../../claims/Yin_C_A0502_v1.md#argument) and the [independent finding R445](Yin_R_A0445_v1.md#finding) on the same C502 text.
The scalar elimination there needs only finite direct products and adjoining free cyclic factors, since the two tensor kernel projections already belong to the regular closure.
The resulting pairs of integral matrices and positive denominators admit one enumeration independent of any complex tuple.
Approximating both nullities within \(2^{-n-1}\) gives error at most \(2^{-n}\) after subtraction and division.
No effective choice of a representation of a specified nullity is used.

The bounded tests in (4) terminate even on negative terms of the list and at equality in any test.
For each required fractional part \(t\), the interval for \(m\) eventually has length greater than one, and some time bound certifies the strict inequalities.
The two digit choices preserve \([0,1]\) since \(3/8>\delta\) and \(5/8<1-\delta\).
After \(N\) digits the remainder in \(z_0\) is at most \((1-\delta)^N\), giving (5) with the second factor of \(\delta\) included.
After certification a search in the given oracle finds positive lower bounds for the denominators.
Thus each bit is decidable in that oracle, including at the threshold for the rational approximation used to choose the digit.

For \(r=b+t\), the first \(b\) rows leave nullity \(t\), and the last row kills the common kernel.
The two Schur complements in the proof of C248, (9), give \(A_0^*A_0\) and \(y\), so the latter is positive with nullity \(t\) and satisfies \(y\le 1\) by its formula.
The scalar Gram pivots are units because every initial set of columns of an affiliated unit is injective.
All these operations stay over \(K\), since adjoints preserve \(KG\) and adjoints of inverses are inverses of adjoints.
Positivity in the direct power gives the intersection of the \(k\) kernels, of trace \(t^k\).
For an interval of \(\ell\) open edges the extra coordinate is available exactly for \(\ell\in I_\tau\), including \(\ell=0\).
Summing the four boundary coordinates with weights \(\delta^2(1-\delta)^\ell\) gives \(4\delta\).
The \(m\) blocks therefore supply \(1-t\) using only bounded entries in the division closure.

By reduced words the original \(S_i\) and the embedded \((\bigoplus_\tau P_\tau)*F_\infty\) generate their free product.
Thus each row of \(W\) uses a fresh free cyclic factor, even though its letter is represented by a word in the two generators of \(H\).
For \(P=\pi_{\ker T}\), the initial support of \(WP\) is \(P\), of trace \(c\), so its range projection is \(I_c\) by faithfulness.
On affiliated columns this gives a preimage in \(\ker T\) of each \(Wa\).
Subtracting it from \(a\) proves \(TB^{-1}T^*Ta=Ta\), and the operator kills \(\ker T^*\).
This also handles integral \(r\) with no supplement and \(r=0\) with no added row.

In the relative inverse graph, \(y=A^*z\) places \(y\) in the initial support and \(A^*(Ay-x)=0\) prescribes its image uniquely.
These identities persist under subgroup inclusion by right coset decomposition, as do the true inverses, kernels and traces.
For the resulting graph system the column \((d,0)^{\mathsf T}\) belongs to the image of \(T\).
The Gram formula therefore gives a lift with the required output even for unbounded \(u\).
The reverse inclusion over \(\mathbb C\) uses C158 for a trivial edge between countable groups.

### Uniformity and the union

For rational \(q\), the strict comparison \(\nu(A)<q\) is equivalent to \(h_l<q\) for some \(l\), which \(X'\) decides even when \(\nu(A)=q\).
For sofic inputs the product permutations preserve separation and the errors add.
The trivial subgroup tiles itself and its unique map into the base is injective, so the HNN theorem applies at every free cyclic extension.
For \(D>1\) the positive part of the logarithmic integral for \(A^*A\) is at most \(n\log D\).
The nonnegative integral in C429 thus bounds the positive mass at or below \(D^{-j}\) by \(n/j\).
Above this cutoff the moment error is at most \(n(1-D^{-j-1})^l\), giving the asserted effective rate without accessing any approximations to the groups.
For a formally zero matrix the nullity is \(n\).

Under complex integrality, every nonzero element of \(D_K\) is an affiliated unit by inclusion into the complex division ring, so its inverse belongs to \(D_K\).
This gives (2) also for the stated choice \(F_2\).
In the other case C461, (3), applies under exactly the assumed \(\mathsf C\) and failure of complex integrality.

In both countable embeddings of C414 the free projection recovers a proposed word in the relevant free list and the discrepancy test uses the base word problem.
The explicit words for the numbered generators use only their indices.
The HNN normal form embeds the torsion-free base and preserves torsion-freeness.
All numbered lists here can be fixed independently of \(w\), since finite supports, array letters and the construction trees have fixed codes.
Thus a word test for \(\Gamma(w)\) halts for every \(w\) and uses finitely many bits.
Every finite pattern of its word tests is consequently realized by some finite-support parameter.

The single rate for this marked closure depends on the substituted word matrix and precision, with one algorithm for the whole family.
Its formal norm bound must be kept unchanged when computing the moment in the summand.
With that bound, equality of traces follows from the embedding for every completion of the earlier levels.
The summand at level \(j\) is constructed from \(H_j\), the given groups and \(\mathbb Z\), so its evaluation needs only bits of levels below \(j\).
Counting each such query as one oracle step makes the bounded tests independent of the time taken to implement those queries.
Finite recursion down the levels therefore computes every chosen bit in \(X\).
This uses no procedure selecting a rate from the final parameter.

The first stage gives \(H=K_0\), a free factor of the union.
Every word and every finite relative inverse expression is supported in some stage.
Relative inverses agree under inclusion, so recovery at the next stage and \(D_K\subseteq R_K\) give both equalities in (2).
The enumerated pairs of generators give a computable containing stage for any word.

### Converse, determinant class and deletion

Use the constant sequence with \(X=B_G\) for the single-group assertion.
For any such \(H\), reduced forms and inclusion give \(B_{G*H}\equiv_T B_G\).
The complex equality in (1) puts every entry of the original Gram kernel projection in the larger division closure.
C446 applies to this finite matrix and its complement in the finitely generated free product, yielding its trace in the original word degree even with arbitrary complex constants.
The algorithm is allowed to depend on the projection.

Assume individual determinant class throughout the torsion-free class.
Under complex integrality each nullity is an individually computable integer.
Otherwise the projection of trace \(1/2\) required in C491 exists, and its bound applies to each square integral matrix via a finite circuit of signed translates.
An integer above the unknown constant suffices for existence of the algorithm.
In fact for an individual matrix one can already fix an integer \(M\) above its finite negative logarithmic integral.
The mass below or at \(2^{-j}\) with zero omitted is then at most \(M/(j\log 2)\), and on the rest the squared singular values give the factor \(1-2^{-2j}/D\).
This proves the required computability with the omitted-zero convention of [A0006](../../tasks/Yin_T_A0006_v2.md#contract).
The contrapositive uses the unconditional injective Gram reduction in C461 and requires no discontinuity of nullity.

Failure of \(\mathsf C\) supplies a noninteger nullity, contradicting [A0001](../../tasks/Yin_T_A0001_v1.md#contract).
By C446 at least one entry of the corresponding projection lies outside the original complex division closure.
That entry belongs to the regular closure, so C131 gives the unrestricted witnesses for the same element in [A0003](../../tasks/Yin_T_A0003_v3.md#contract).
For a fixed \(G\) under \(\mathsf C\), (1) identifies the intersection for the chosen factor with the regular closure.
If deletion holds, C158 and subgroup inclusion give (3) for every countable factor.
Conversely the family of degree-bounded two-generator factors contains the chosen one, so equality for that family implies deletion.

### Source coverage and limits

I found no missing substantive source input.
I checked [Collins and Dykema, Corollary 3.6, journal p. 114](../../literature/pdf/CD11.pdf#page=14) and accept it at the indicated trivial subgroup without an independent audit of the source proof.
I used the existing reviews of the unchanged project inputs at their stated scopes, in particular [R403](Yin_R_A0403_v1.md#uniform-nullities) for the rate and determinant reduction, [R388](Yin_R_A0388_v1.md#computable-traces) for projection traces and [R433](Yin_R_A0433_v1.md#finding) for the circuit bound.
This finding concerns the full C503 deduction and the interfaces below.
It makes no Claim or Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A0503_v1.md#decision-initial) | Dated candidate at the inspected hash and all thirteen dependency uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0503_v1.md#statement) | All groups, fields and oracle quantifiers in parts 1–3, the union and the deletion equivalences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0503_v1.md#argument) | Whole proof through (4)–(6), the graph calculation, both embeddings, recursion, converse and determinant consequences. |
| [Finding](#finding) | [C502](../../claims/Yin_C_A0502_v1.md#statement) | Simultaneous numerical list for each family and finite graphs over every conjugation-stable field. |
| [Finding](#finding) | [C429](../../claims/Yin_C_A0429_v1.md#decision-reviewed-recovery-in-overgroups) | Digit algorithm, supplementary mass and sofic integral determinant estimate. |
| [Finding](#finding) | [C248](../../claims/Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Array word tests, interval dimensions, nullity after adjoining free rows and positive scalar compression. |
| [Finding](#finding) | [C414](../../claims/Yin_C_A0414_v1.md#the-common-ambient-group) | Both embeddings with trivial central subgroup, fixed words and preservation of the oracle bound. |
| [Finding](#finding) | [C132](../../claims/Yin_C_A0132_v1.md#argument) | Scalar Gram elimination for affiliated units over each division closure. |
| [Finding](#finding) | [C124](../../claims/Yin_C_A0124_v2.md#decision-reviewed-one-free-product) | Range identity and graph lift with a bounded supplementary block over the division closure. |
| [Finding](#finding) | [C373](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of affiliated operations, projections and traces in each actual embedding. |
| [Finding](#finding) | [C158](../../claims/Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Graphs and complex regular closure descent for every countable supplementary factor. |
| [Finding](#finding) | [CD11](../literature/CD11/Yin_U001.md#hnn-soficity) | Corollary 3.6 with trivial associated subgroup and a sofic base. |
| [Finding](#finding) | [C131](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected) | Division ring criterion and unrestricted finite-rank witnesses with existential fraction pairs. |
| [Finding](#finding) | [C461](../../claims/Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | Conditional uniform rate on the marked closure and unconditional reduction to injective Gram matrices. |
| [Finding](#finding) | [C446](../../claims/Yin_C_A0446_v1.md#decision-reviewed-computable-traces) | Individual computability of projection traces over the complex division closure. |
| [Finding](#finding) | [C491](../../claims/Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Part 2 for square integral matrices under failure of complex strong Atiyah and individual determinant class. |
