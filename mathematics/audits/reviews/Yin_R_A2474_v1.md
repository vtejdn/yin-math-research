---
author: Yin
---

# Independent review of rank after block deletion and the short cycles forced by a rank deficit

## Finding

At 2026-12-30T01:09 UTC I found the full [statement and argument of C2501](../../claims/Yin_C_A2501_v1.md#statement) valid through the initial decision, Git blob `d0214e85d0c9680c4ee4d35bc9798b0101df7170`.
I reviewed the proposal in an isolated agent context with no role in its development, using the fixed text and its mathematical inputs without proposer discussion, defenses or prior findings on the proposal.

The neighbors of a row form one full matrix corner in its algebra, with the separate diagonal algebras on the remaining columns.
Thus each Gram belongs to the indicated algebra even for unequal row and column sizes.
The common base has the same normalized trace in all leaves of the star in C839, and alternating centered leaf words give reduced excursions from its center.
Restoring mass \(n\) gives the required free copies.
A zero row with algebra \(B\) adds no centered letters or rank.

For every trial \(\pi\), the rank of the free stack on \(1-\pi\) is at most \(n-\mathrm t(\pi)\).
On \(\pi\) the individual Grams are copies of \(\pi T_i^*T_i\pi\), so their support traces give precisely the individual terms of (1).
At \(W=s(\widehat E(\hat p))\), C2263 (5) makes their sum \(\mathrm t(W)-\mathrm t(\hat p)\).
This identity uses only freeness of the copies, so attainment holds even when the original graph has short cycles.
In particular, grouping rows in that identity preserves full expected kernel support on \(W\) because each partial kernel there contains \(\hat p\).
In the original stack, rowwise right multiplication by the block scalars commutes with the input cut and cannot increase the individual ranks.
Keeping a matching yields a direct sum after permutations.

In any nonzero contribution to a diagonal block of a centered alternating product of length \(k\), consecutive columns differ across each row and consecutive rows differ across each interior column.
The shortest closed segment therefore has neither length two nor a repeated interior vertex, even if the original walk reverses across its closing point.
It gives a cycle of length at most \(2k\), excluding all such terms through \(k=2L\) when \(g>4L\).
The excess kernel trace in C2275 (1) is then at most \(H(T)/(L+1)\), since the actual Gram sum is \(T^*T\) and the free rank is \(H(T)\).
Letting \(L\) grow proves equality for forests.
For \(I-P\) on a single \(k\)-cycle with \(k\ge3\), the graph is a \(2k\)-cycle, the kernel consists of constants and the diagonal matching attains the input dimension.
The relative loss is \(1/k=2/g\).

Deleting labels compresses both sides and deleting each further edge costs at most its rank.
The retained diagonal matching has weight \(w(I)-w(D)\), including zero for an empty remainder, which gives (3).
Maximality for disjoint labels ensures that deleting both vertices of each used label meets every short cycle.
In C2493 (5) take denominator one and square shapes \(h\le d\), choosing the word count at least \(d\).
The rank sublevel at \((a-\delta)h\) in the scalar parameters misses zero since the constant term has rank \(ah\).
Taking \(q\) above the clearing integers for these finitely many shapes works uniformly for arbitrary integral entries.
This step uses no growth or cost hypothesis and therefore also applies at \(\alpha=0\).
By (3) the remaining positions number at most \((1+1/L)\alpha N/(a-\delta)\).
Each cycle accounts for at most \(4Ld\) positions even when a label occurs on both sides, giving (5) for every partition and four-cycles at \(L=1\) when \(2\alpha<a\).

Eliminating \(D\) in (6) gives \(r(T)=b+r(X\otimes I_N+qCD^{-1}E)\le b+\alpha N\).
Subtracting \((1+1/L)(b+\alpha N)\) from \(aN+b\) gives (7), which must be nonpositive in the absence of short cycles.
One coordinate per input and per addition suffices because free operations compose along each wire and coefficients of repeated uses add.
This gives unit lower triangular equations in evaluation order and permits outputs copied directly from inputs, also under trace-preserving extension.
The conclusion concerns the graph with these input copies and leaves the existence of cheap residuals and the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) open.

I found no missing source input in the proposal.
I checked the fixed results at their uses, including the general-base and invertibility distinctions in the [BBL21 source record](../literature/BBL21/Yin_U001.md#general-base-algebra-and-the-a0001-strategy-interface).
I relied on the accepted analytic inputs there without re-auditing the external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2501_v1.md#statement) | All hypotheses and conclusions, including attainment, sharp order, cycle counts and the circuit bound. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2501_v1.md#argument) | Entire proof from the column algebras and comparison through graph deletions, arithmetic and circuit elimination. |
| [Finding](#finding) | [C839](../../claims/Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Reduced star construction with the common normalized trace and normal embeddings. |
| [Finding](#finding) | [C2263](../../claims/Yin_C_A2263_v1.md#decision-reviewed-finite-freeness) | Alternating words in (1) and the free kernel identity (5) on its expected support. |
| [Finding](#finding) | [C2275](../../claims/Yin_C_A2275_v1.md#decision-reviewed-projection-comparison) | Kernel trace bound (1) for bounded positive Grams with the free rank as numerator. |
| [Finding](#finding) | [C2493](../../claims/Yin_C_A2493_v1.md#decision-reviewed-residual-growth) | Uniform bound (5) for bounded square scalar shapes and denominator one. |
| [Finding](#finding) | [C2488](../../claims/Yin_C_A2488_v1.md#decision-reviewed-factor-cost) | Signed binary additions and free operations in trace-preserving extensions only. |
