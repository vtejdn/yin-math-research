---
author: Yin
---
# Endpoint tests and injective Gram matrices in finite presentations

## Finding

At 2026-12-23T10:30 UTC I independently checked the whole statement and argument of [C1396 v1 through its initial decision](../../claims/Yin_C_A1396_v1.md#decision-initial) for Yin.
I worked as an isolated agent outside proof development, with the fixed submission, the applicable rules and its mathematical prerequisites.
I received no proposer discussion, defense or earlier review of this submission.
The argument establishes both estimates, the stated variants and the implication for a universal torsion-free group.
I found no mathematical gap.

### Endpoint and address tests

The reduction in C1394 applies because every finite subgroup maps trivially to the torsion-free quotient, giving least common multiple \(k\).
In the prescribed abelian case one starts directly at the nonintegral character.
On the resulting rational orbit cut the normalized traces are product traces on commuting copies, and conjugation by a fresh free letter gives freeness in each character.
The direct sum has kernel dimension \(m\beta^l=\theta\), with arbitrarily small spacing \(\beta^l\) between choices.
The comparison in C780 works simultaneously since the gap from one is \(1-\theta>1/2\).
The scalar compression in C1394 then has nullity \(\theta\).
In C429 the two free kernels have zero intersection, and the part of the closed column range supported on its first coordinate has dimension \(\theta\) because \(x_0\) is injective on \(\ker x_1\).
This verifies both endpoint masses with actual inverses.

In (3), \(p_0 V y=V^l\xi\) gives \(y=\xi+(1-p_0)Vy\), so the return equation for \(p_0\) holds with the very same \(y\).
The degree character fixes the coefficients and \(C\), so a nonzero kernel would produce arbitrarily many eigenspaces of the same positive dimension.
Finite interpolation makes their sum direct on affiliated columns, contradicting finiteness of the trace.
The shift has infinite order modulo \(C\), so C735 excludes every pattern with more than one mark.
Since \(1-V\) is also invertible in the affiliated algebra, \(y\) is the stated finite sum.
Projecting onto the distinct translates of the single mark separates the terms of \(f_0Vy\), forcing actual zeros at the other sites.
Conversely that pattern solves the two equations, including for \(l=1\).
On its translates the last site stops the series in (4) after \(l\) terms, and the outside power cancels the shift.

At a joint spectral point with an interior coordinate the binary trials assign positive mass to two strings differing in weight.
Thus \(q=1\) requires a chosen endpoint string.
The permutations take all endpoint patterns to endpoint patterns, and the middle factor of (6) selects exactly the reference pattern there.
The adjoints have the same property with the two indices exchanged.
Consequently the selected space reduces the units, which implement the bit flips isometrically.
The two products in (7) for addresses and time test all sites since a product of commuting positive contractions equals one only where every factor equals one.

### Circuit and spectral estimates

The gate and copy system has at most \(N\) coordinates and an invertible triangular auxiliary block, so identity padding to \(D\) preserves injectivity and the small-space inequality.
The five matchings and \(2d-1\) permutation layers give one factor \(h_z\) from the signed diagonal and one per layer.
The first list fixes the address group and \(z\).
The second list need only fix \(C\), since on the selected time and marker space the word conjugations cancel \(\sigma^m\) and recover the actual labels before reduction to \(E\).
Both free lists embed after taking the quotient by \(C\) by projection onto their fresh free factors.
The \(b\) choices within a block are fixed and a block rotation is one label, so no variable number of instructions enters the final expression.

All coordinates of any kernel vector pass both sets of tests.
On their common space short orbits give the identity, and on full orbits the cut at the last time makes the lower pivot invertible by a finite geometric sum.
After cancellation of \(S^T\) the Schur complement is injective on starts by (8) and equals the identity elsewhere.
The lift of the starting spectral space is bounded for each evaluation and retains the original coordinate.
Its trace multiplier is \(\lambda^L/D\) from addresses, \(\theta^{L+m}\) from markers and at least \((2\theta)^m c_0/T\) from starts.
This gives (9) with threshold \(u\) before taking the Gram matrix.
For a possibly unbounded Gram output the graph argument of [C491](../../claims/Yin_C_A0491_v1.md#comparison-of-the-positive-singular-values) applies on its bounded spectral restriction at \(u^2\).
The lifted graph has that projection's dimension by its first coordinate, and affiliated elimination preserves nullity.
Extension by the identity off the cut and fixed denominator clearing therefore suffice.
By (5) and rounding \(L\) the address and first marker cost is \(O(N^{1+\varepsilon/2})\), and \((1+\log(d+1))^2=o(\log N)\) absorbs the remaining factors in (2).

### Intervals, scales and groups

The odd-distance embeddings retain the specified \(C\) since the amalgamating subgroups are products of \(C\) with free groups detected in the quotient.
At an interior edge (10) kills both endpoint columns, so propagation kills each adjacent component.
Almost surely all components are finite.
Two zero boundaries separate all outputs from neighboring components and reduce the Gram operator.
The left equation and propagation determine the two columns from the final \(\xi\), leaving exactly \(M_j\) on the right, also at \(j=0\).
Summation over the possible origin positions counts the full block trace once with weight \(\theta^{j+2}\).
The group trace gives the additional \(1/k\) in (12).

In the original [C1108 construction](../../claims/Yin_C_A1108_v1.md#cost-logarithmic-integral-and-consequences) the quantity \(JTn_0\) is polynomially bounded, and the Schur complement supplies both certificates in C1114 before relaxation of the search bounds.
For rational \(\delta<10^{-9}\) the spare power absorbs the cost constant, so the strengthened search terminates for every sufficiently large admissible exponent.
The marked presentations remain uniformly enumerable by restriction to words on the labels and \(C\).
Only fixed finite choices use the initial fractional dimension.
The ratio \(n/N^{1+\varepsilon}\) is at least \(P^{-1+\delta-(H+1)\varepsilon}\).
The constant threshold factor in (2) permits any fixed \(0<\alpha<(\log 2)/4\) for large \(P\).
The loss from one interval is the power \(\log_2(\theta)/D_0\), and the fixed ratio of successive scales gives (1) at all large \(t\).

The independent circle law has positive density in the interior at each positive scale, and faithfulness supplies positive mass arbitrarily near the upper norm.
There is no atom at zero by injectivity.
The circle factor preserves Gram form, and the tail gives a divergent negative logarithmic part.
The finite presentation step of C780 has injective edge maps even modulo \(C\) by their first coordinates.
The final pair construction expresses the generators of \(C\) as well, and right cosets preserve the spectral measure under each inclusion, including the universal group when \(k=1\).

### Sources and limits

I found no outstanding source issue at the invoked scope.
I used the recorded [free projection intersection](../literature/CK14/Yin_U001.md#ck14-u001), [normal forms](../../claims/Yin_C_A0377_v3.md#normal-form-source) and [Chiodo embedding and universality statements](../literature/Chi14/readme.md#yin) at their accepted scope.
This inspection checks the application of the fixed prerequisites without a fresh audit of their entire proofs or the original external proofs.
It does not decide existence of a rank counterexample or certify Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1396_v1.md#statement) | Both bounds, input and presentation variants, spectral type, determinant and universal group implication. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1396_v1.md#argument) | Whole argument through (13) and the final embeddings. |
| [Finding](#finding) | [C1394](../../claims/Yin_C_A1394_v1.md#decision-reviewed-shared-center) | Orbit, scalar contraction, common central group operations, realization, indexed pairs, circle and presentation steps. |
| [Finding](#finding) | [C780](../../claims/Yin_C_A0780_v1.md#comparing-two-subspaces-with-free-letters) | A simultaneous row on the character kernels. |
| [Finding](#finding) | [C429](../../claims/Yin_C_A0429_v1.md#halving-an-unknown-nullity) | Compression and both endpoint masses in (1). |
| [Finding](#finding) | [C735](../../claims/Yin_C_A0735_v1.md#decision-reviewed-first-returns) | Periodic commuting projections in (4)–(5). |
| [Finding](#finding) | [C482](../../claims/Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Circuit size, elimination, matchings, free lists and routing. |
| [Finding](#finding) | [C491](../../claims/Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Routed product, time permutation, degree inverses, power and list formulas, block operator and graph comparison. |
| [Finding](#finding) | [C1114](../../claims/Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Effective small spaces, certificates, modified start block and lift. |
| [Finding](#finding) | [C448](../../claims/Yin_C_A0448_v1.md#the-interval-operator-with-no-free-boundary-variables) | Boundary and propagation equations, lift and origin trace. |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Existence of the finitely presented torsion-free universal group. |
