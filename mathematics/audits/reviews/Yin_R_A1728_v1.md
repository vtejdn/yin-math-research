---
author: Yin
---

# Independent review of the norm bounds from branching and chain lengths

## Finding

At 2026-12-24T20:35 UTC I found the degree bound and (1)–(4) of [C1768 v1](../../claims/Yin_C_A1768_v1.md#decision-initial) proved as stated.
I reviewed the proposal dated 2026-12-24T20:33 UTC as an isolated agent who had no role in developing the proof.
I read the fixed statement and argument, then checked the cited path calculation and source passage without proposer dialogue, defenses or prior findings on this submission.
All conclusions involving chains use the degree-two and degree-three case with \(b>0\).
The extension to arbitrary signs on the fixed occurrence graph concerns the upper norm estimate (2).

### Regular norm

The Hermitian dilation has the same norm as the rectangular operator by squaring.
Each labeled occurrence at a specified column coordinate gives a separate edge, even if several such edges have the same endpoints.
The lift along a tree is consistent because each vertex has a unique path from the root and reverse traversal uses the inverse label.
Over one lifted edge, local injectivity prevents reuse of either endpoint in the matching of preimages.
Thus Cauchy–Schwarz bounds the sum of products by the product of the two fiber norms.
The factor two in the quadratic form is the same on both sides, the squared norm is preserved, and all unused edges contribute nonnegatively.
Finite truncations suffice since the adjacency operators are bounded.

At minimum degree two the rays can continue without reversing the last occurrence, including in a pair of parallel edges.
The four-ray test has ratio \(4/\sqrt3=\sqrt3+1/\sqrt3\) at the origin and elsewhere.
For the segment test the two ends are distinct in the tree even when their images coincide.
The recurrence uses \(s+s^{-1}=3s\), and the two unit endpoints together give excess \(2s^{l+1}/(1+s^l)\) in the quadratic form, including \(l=1\).
The four ray tails have squared norm four in total.
Using \((a+b)^2\le2(a^2+b^2)\) on the segment bounds its squared norm by eight.
Division by at most twelve gives at least \(s^{l+1}/12>s^l/20\).

Following the unique continuation at degree two partitions the edges outside cycle components into chains, with a returning chain using two incidences of its branch.
The \(3b/2\) chains have total length \(d_0+b/2\) by the degree sum on the \(d_0\) retained vertices.
Hence \(l\le L=2d_0/(3b)+1/3\), and (4) follows from \(d_0\le d\) and \(2^{-1/6}/20>1/24\).

### Full norm

Taking component norms bounds the absolute quadratic form in every unitary representation by the unsigned scalar form.
For nonnegative coefficients the trivial representation attains the scalar norm.
The edge inequality in [C1763, Norm](../../claims/Yin_C_A1763_v1.md#norm) uses only positive weights, and the geometric recurrence works for every positive integer length, with no interior equation for length one.
At parameter \(s\) the branch ratio is at most \(3f_l(s)=3s+3s^{l+1}/(1+s^l)\) by monotonicity in the length.
Cycle components have ratio two, giving (2) for the whole graph.

For \(L\ge1\) the function \(3f_L(u)-(u+u^{-1})\) tends to minus infinity at zero and is positive at \(s\).
For any indicated root, internal contributions cancel and each chain contributes \(f_{l_e}(u)\) at each end.
The remaining difference is \(2\sum_e(f_{l_e}(u)-f_L(u))\) since twice the chain count is \(3b\).
The stated second derivative is positive and its multiplier \(u^{-1}-u\) is positive.
Strict convexity therefore gives (3) and strictness for unequal lengths, even across components, by extending the test by zero.
With equal lengths on the whole graph the branch and interior ratios agree and exceed two, so the upper comparison gives equality.

### Source scope

I checked the finite simple graph convention and uniform subdivision in [Kumar, Mohar, Pragada and Zhan, arXiv:2303.10488v1, pp. 1–2](../../literature/pdf/KMPZ25--arxiv-v1.pdf#page=2).
Theorem 3 gives \(3/\sqrt2\) for the largest eigenvalue in the limit when the maximum degree is three.
This supplies the cited comparison only.
I did not audit the source proof, other results of C1763 or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1768_v1.md#statement) | Degree bound, (1)–(4), sign and subgraph restrictions, chain count, equality and strictness. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1768_v1.md#argument) | Whole proof including the lifted matchings, ray and segment tests, constants, weighted upper bound and mean length comparison. |
| [Finding](#finding) | [C1763 v1](../../claims/Yin_C_A1763_v1.md#decision-reviewed-odd-subdivision) | Path recurrence and weighted edge inequality at arbitrary positive integer lengths. |
| [Finding](#finding) | [KMPZ25, Theorem 3](../../literature/pdf/KMPZ25--arxiv-v1.pdf#page=2) | Statement and hypotheses for the finite simple graph limit at maximum degree three. |
