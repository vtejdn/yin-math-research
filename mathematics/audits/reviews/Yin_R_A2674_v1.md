---
author: Yin
---

# Independent review of the rank bound near metabelian markings

## Finding

At 2026-12-31T06:52 UTC I found the full statement and argument of C2690 v1 valid, including (1)–(4) and the uniform comparison of walks.
I reviewed the fixed mathematical texts as an isolated agent who took no part in developing the proof.
I received the claim, its specified mathematical inputs and the A0006 v2 contract without prior findings, development discussion or author defenses.
I checked C2688 and C499 at the uses below.
The edge convention agrees with the introductory attribution in C2202, including separate positive edges for an involution.
The proof on partial graphs is local and uses no Magnus embedding theorem.
I did not inspect SZ15 or its source audit, or reassess unrelated assertions of the cited claims.

### Paths and translation

For a reverse step the root loop product is \(b_a^{-1}\), since both vertex representatives interchange and the letter is inverted.
Thus telescoping along a path and commuting loops at a single root suffice even with loops, parallel edges and two distinct positive edges in opposite directions.
Only counts within one position component occur.
Inside a state component the differences from its origin fix those counts, and appending a positive step multiplies the resulting element on the right.
The prescribed signed copies have the same divergence as the original path.
Adding both directions of the tree preserves that divergence and connects the positions, so balancing by a return edge and splicing circuits gives the required traversal.
This includes coincident endpoints and the isolated vertex with no edges.
The traversal need not satisfy the state coordinate bounds, and its length is at most \(2nd|C|+2(|C|-1)\le R_0\).
In a right action all closed words at a position belong to its stabilizer, so the stated application satisfies the loop hypothesis.

Each lifted partial injection preserves the mass of a state because it stays in one position component and its image determines the entering edge and the old counts.
The exact missing mass is \(e_i+(1-e_i)/(2n+1)\).
The matched states give a common submeasure of the pushforward \(q\) and its right translate of mass at least one minus this error, even with repeated group images.
For \(p(x)=q(x^{-1})\) one has \(p(s_i x)=q(x^{-1}s_i^{-1})\), precisely the translated density needed for (1) and the left edges of C2688.

### Coupling and uniformity

The tests for distinct positions, equality of pair quotients and internal left edges use at most \(2R_0,4R_0,2R_0+1\) letters respectively.
For the identity quotient maps all edge labels in the kernels are trivial.
In C2688 the same pair quotients identify the coordinates for both minimum events, and the translated winning projections partition the identity on each side.
Thus one conjugation works for all marks.
The projections of agreement for a fixed mark have distinct sources, and the exponential comparison gives trace at least \(\min(p_f,p_g)/h_s\) per edge.
All positive minima are retained, so the numerator sums to \(1-d_i\) and \(h_s=1+d_i\).
The resulting \(2d_i/(1+d_i)\) is at most both one and \(2d_i\).
For torsion-free inputs the ambient construction here uses a free product and an extension by a free abelian group, both preserving torsion-freeness.

In the abelianization each box shift loses at most \(1/n\) after projection, regardless of relations among the marks.
The integral of each exit count is exactly the positive part sum of the density difference.
Weighting by level set size therefore yields one nonempty set controlling all marks by the sum \(d/n\).
Its size is at most \(n^d\), so the test length is at most \(8(d+1)n^{d+1}\) and the cost is at most \((2d+1)/n\).
Rounding down loses at most a factor two once the unrounded choice reaches one, and \(2(2d+1)\le 8(d+1)\).
For smaller \(R\) the bound is one and the direct product suffices.

The charges in C2688 increase monotonically with the bounds on the individual ranks.
They count each occurrence with the stated factors for relative inverses and persist under the trace preserving graph product construction with identical data on each type.
For unitary matrices of size \(k\) the probability estimate divides the summed trace by \(k\).
The variation bound \(1+\pi^2+\pi^3/2<30\) for the function of \(|1-z|\) is independent of the averaging time.
Thus for fixed syntax and \(d\) the estimate at the stated lengths is \(O(2^{-j/(d+1)}j^{1/(2(d+1))})\), summable and \(o(1/j)\) even for changing pairs with just one metabelian side.

### Logarithms and scope

Applying the level set argument to (1) as \(n\) increases gives left Følner sets, since inverse letters have the same errors and word errors telescope.
In the compression step of C499 each fixed Gram moment loses only the vanishing fraction of positions where an intermediate translate exits.
Division by set size retains the summed matrix trace.
The positive Gram eigenvalue product is a positive integer even for the empty product, and the bounded-above upper semicontinuous logarithm with value zero at zero gives the required upper limit inequality.
Halving the Gram logarithm gives the singular logarithm, and zero padding leaves its omitted integral unchanged.

The coefficient sum bounds both operator norms, and each of the \(w\) letter occurrences contributes at most \(C_d R^{-1/(d+1)}\) to the uniform input distribution error by C2688.
Equal input widths cancel the endpoint term for the clipped logarithm including zero, giving the factor \(T+\log K\).
Removing the kernel masses adds at most \(T\) times the same error to the comparison, also when \(T=0\) or \(K=1\).
The metabelian omitted integral can only increase upon clipping.
This yields (4) and the claimed uniformity for \(T=O(R^{1/(d+1)})\).
It gives no passage to unrestricted depth on the second group and does not settle either general lower-bound question of A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2690 statement](../../claims/Yin_C_A2690_v1.md#statement) | All graph, rank, expression, walk and integral assertions with their stated quantifiers. |
| [Finding](#finding) | [C2690 argument](../../claims/Yin_C_A2690_v1.md#argument) | Whole proof, constants, boundary cases and direct uses of the inputs below. |
| [Finding](#finding) | [C2688 statement](../../claims/Yin_C_A2688_v1.md#statement) | Weighted list hypotheses, simultaneous comparison, graph products, distributions and (5). |
| [Finding](#finding) | [C2688 argument](../../claims/Yin_C_A2688_v1.md#argument) | Trivial labels, word lengths, minimum probabilities, expression costs and uniform variation as used here. |
| [Finding](#finding) | [C499 compression](../../claims/Yin_C_A0499_v1.md#a-pencil-detecting-just-the-trace) | Final paragraph on integral compressions, Gram moments and the omitted logarithm. |
| [Finding](#finding) | [C2202 introduction](../../claims/Yin_C_A2202_v1.md#exact-increases-in-finite-height-generation-for-one-amenable-scalar-of-rank-one-half) | Positive edge convention for comparison only. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and limits of the truncated comparison for the original questions. |
