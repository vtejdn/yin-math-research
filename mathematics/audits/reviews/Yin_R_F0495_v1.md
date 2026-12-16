---
author: Yin
---

# Counting words and disjoint marked objects by polynomial comparisons

## Finding

At 2026-12-16T00:43 UTC an independent Codex reviewer for Yin checked the full argument of [F0491 v1](../../claims/Yin_C_F0491_v1.md#statement) in the revision dated 2026-12-16T00:40 UTC.
The reviewer had no role in developing the proof and formed the mathematical findings from the candidate and its necessary inputs without prior review conclusions, development dialogue or proposer defenses.
The two ledger passages were consulted afterwards for provenance.
The word bound and its marked-object consequence hold as stated.
The review does not establish the sampling hypotheses in any particular triangular-array model or settle F0012.

### Selection and shattering

Fixing a witness on each qualifying object word before exposing any competing entries leaves all unselected draws independent and uniform conditional on the chosen indices and objects.
The logarithmic cost of avoiding the weak set is \(O(kmn^{-\chi})=o(k)\), including for repeated selected objects.
If every step failed on more than \(0.01k\) positions, the sum of log increments would exceed \(10^{-4}L\chi k\log n>Ck\log n\).
Fixing the step, retained positions and discarded indices therefore costs at most \(L2^km^{0.01k}\).

For \(s=|G_{a+1}|\ge1\), the available index \(j=\lceil\log_2(2s)\rceil\) gives \(1/(4s)\le 2^{-j}\le1/(2s)\).
The chance of isolating a label in \(G_a\) conditional on this choice is at least \(|G_a|/(8s)\).
Thinning is independent across selected positions even when objects coincide, and averaging over words needs no independence between their survival events.
Including the cost of choosing \(j\), the lower bound on the log count divided by \(k\log n\) is \(0.2275\chi-o(1)>\chi/8\), uniformly for \(k\ge1\) with fixed \(L\).

The retained triples recover all unfixed indices.
Every omitted triple fails at the next step, either by isolation at a chosen index or by exclusion from the weak set elsewhere.
Thus no intermediate label requires a comparison.
In the deletion argument a set shattered by the intersection has both extensions on the deleted coordinate, giving the dimension drop by one and the binomial recursion, including an empty intersection when \(h=0\).
Since \(1+M\le n^{2C+2}\) for large \(n\), one can take \(c_2=\chi/(8(2C+2))\) in \(h\ge c_2k\).

### Rank and probability

One law per witness and step bounds the expected number of errors by \(10^{-4}h\), so a point exists with at most \(\lfloor0.01h\rfloor\) errors.
After fixing a common good set, removing duplicate restrictions and greedily deleting Hamming balls, at least \(\exp((0.99\log 2-0.12)h)>e^{h/2}\) patterns remain.
Indeed each binomial cost is bounded by \((1.01)^h100^{0.01h}<e^{0.06h}\), and each restriction has at most \(2^{0.01h}\) extensions.

At a row's chosen point every matching factor cancels against a nonzero diagonal factor.
Each mismatch contributes modulus at most \(e^{-100}\), giving off-diagonal row sum below \((2/e)^h<1\) after normalization.
The largest coordinate of a nonzero kernel vector would violate its row equation.
Evaluation factors through the complex span of monomials of degree at most \(h\lfloor D\rfloor\), and invertible row scaling preserves rank.
Using \(d!\ge(d/e)^d\) and \(D\ge1\), the resulting log rank divided by \(h\) is at most \(t+t\log(1+1/t)\) for \(t=c_0/c_2\), since \(d/h\le t\) and \(x\log(1+1/x)\) is increasing.
This tends to zero with \(c_0\), independently of \(L\), contradicting the lower bound for sufficiently small \(c_0\).

For a fixed system the event is determined by finitely many marks even with arbitrary witnesses.
Disjointness and \(r\ge1\) give \(k!\) distinct orderings and \(rk\) independent marks per collection.
After division by \(k!\) the extra log cost is at most \(k((r-1)\log b_n+O(1))=o(k\log n)\).
Since \(k\sim\delta n b_n\), the little-oh dimension hypothesis implies the stated constant bound eventually, and the union over prescribed systems with common bounds preserves exponential decay.

### Sources

[CF22, arXiv:1801.07640v1, p. 3, Definition 2.1 and Theorem 2.2](https://arxiv.org/pdf/1801.07640#page=3) gives precisely the projection bound used here with all \(M\) triples as the projection set and \(h\) as the VC-dimension.
The row argument also proves the strict diagonal dominance criterion of Lévy and Desplanques, in the row form given in [Mec19, 27 April 2019, p. 60, second proof of Corollary 4.24 following Theorem 7.1](https://case.edu/artsci/math/mwmeckes/matrix-analysis.pdf#page=60).
These are checked attributions for local arguments.
No external proof or priority claim is needed, and neither source was audited in full.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Word count](../../claims/Yin_C_F0491_v1.md#statement) | Nested tests, common evaluation law at each step, marginal success, uniform dimension and word bounds. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_F0491_v1.md#thinning) | Conditioning, increments, thinning and surviving index count. |
| [Finding](#finding) | [Patterns](../../claims/Yin_C_F0491_v1.md#patterns) | Triple encoding, shattering induction and dimension lower bound. |
| [Finding](#finding) | [Products](../../claims/Yin_C_F0491_v1.md#rank) | Error removal, separation, diagonal dominance and polynomial rank contradiction. |
| [Finding](#finding) | [Marked objects](../../claims/Yin_C_F0491_v1.md#marks) | Disjoint collections, ordered stars, factorial and union estimates. |
| [Finding](#finding) | [Thinning proposal](../../ledger/Yin_L_F0080_v13.md#count) | Origin of the list selection and thinning, used only for attribution. |
| [Finding](#finding) | [Pattern proposal](../../ledger/Yin_L_F0080_v13.md#bits) | Origin of the pattern and rank argument, used only for attribution. |
| [Finding](#finding) | [F0012 v4](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Intended application only. |
| [Finding](#finding) | [CF22](../literature/CF22/readme.md#unaudited-discovery-overview) | Attribution checked against arXiv v1, p. 3, Definition 2.1 and Theorem 2.2. |
