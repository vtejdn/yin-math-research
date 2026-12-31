---
author: Yin
---

# Independent review of rank comparisons for iterated wreath products

## Finding

At 2026-12-31T06:58 UTC I found the full statement and argument of C2691 v1 mathematically valid, including the uniformity over finite trees.
I reviewed the fixed mathematical text as an isolated agent outside proof development, with the original contract and the mathematical inputs specified below.
I saw no prior findings on this argument, development discussion or author defense.
This review covers the direct uses of the inputs and makes no decision on the individual or uniform determinant bounds of A0006 v2.

### Composition and weighted edges

In the amalgam over the intermediate group, each nonidentity syllable from either comparison subgroup lies outside the amalgamated group.
Alternating words of length at least two miss both factors, and a single syllable misses each outer group by the corresponding intersection hypotheses.
Thus the product of the two unitaries belongs to the required subgroup algebra.
The displayed telescoping identity gives the sum of costs separately at each mark, capped at one by the regular probability trace.
Restriction to right cosets preserves this trace and conjugation by the comparison unitary preserves rank.

Right translation of the lifts normalizes the distinguished pair while conjugating the difference tables and label groups on their respective sides.
It preserves left edges and merely reindexes the sum defining \(h_s\).
Both label groups act trivially on the glued coordinate set, so the two amalgamations allow the whole middle group \(D\) to act trivially there.
Thus \(Z\) commutes with \(P_f\), so inserting \(Z\) beside \(P_f\) leaves each summand's initial and final projections unchanged.
For \(g_0=s'_0 f_0\) the second list of competitors uses \(g_0^{-1}l_0=f_0^{-1}(s'_0)^{-1}l_0\).
Conditioning on the exponential at the identity gives reciprocal joint probability \(\sum_x\max(p(x)/p_f,p(s'_0x)/p_g)\), at most \(h_s/\min(p_f,p_g)\).

On the common minimum event, \(s_i v_f^i=v_g^i b^i\) gives the difference \(b^1Z-Zb^0\) after removing the left factor \(v_g^1\).
Its kernel has trace at least \(1-\epsilon_{s,f,g}\) by equality of the traces of the initial and range supports.
The commuting coordinate group and \(D\) form a direct product, so the kernel projection and event have product trace.
Conjugating their product by \(v_f^0\) puts it under the corresponding source projection.
Distinct sources for a fixed mark give the sum in (2), including cost one for an empty edge set.
Identifying isomorphic labels allows the trivial comparison subgroup and zero label costs.

### Stabilizer and wreath products

On restriction to \(B_i\), both actions being matched contain \(\lambda\) copies of each \(B_i/C\), since each ambient coset space for \(C\le B_i\) contains such an orbit and the total size is \(\lambda\).
The chosen \(x_f\) are in separate copies with trivial \(B_i\)-stabilizers.
The inverse lifts in the regular orbit have distinct quotient images, so prescribing the finite orbit matches leaves every multiplicity unchanged.
The two transported actions extend through the amalgam and are free at \(o=x_*\) on their respective \(G_i\).
Each \(v_f^1 l(v_f^0)^{-1}\) fixes \(o\) because \(l\) fixes \(x_f\).
Thus both \(v_f^1Z(v_f^0)^{-1}\) and \(v_f^0P_f(v_f^0)^{-1}\) lie in the lifted stabilizer algebra, proving the required membership of \(U\).

For a common lamp the orbit map \(p\mapsto pL\) is injective on each \(P_i\).
The base lamp commutes with \(Z\), and projection to \(J\) preserves the trivial intersections.
For a common amenable position group the pure shifts give trivial internal shift labels and place the loop at \(f\) in coordinate \(f^{-1}\).
The other tensor factors are unitary and their traces of the identity are one.
All loop weights therefore recover the original lamp bound, while the shift cost is \(|F\triangle sF|/|F\cup sF|\).
One left Følner set works for the finite list.
Changing lamps before the position change when \(P_0\) is amenable, or afterwards when \(P_1\) is amenable, adds only the prescribed shift tolerance.
Torsion-freeness follows from cyclic reduction in each amalgam and from the kernels and quotients in the product and extension constructions.

### Uniformity and applications

Each mark follows one child, so halving the tolerance at each step bounds its total added cost independently of depth.
For \(1\le q\le d\) generators, C2690 uses a weighted list with \(4R_0\le 8(q+1)n^{q+1}\) and cost at most \((2q+1)/n\), or the trivial comparison at small radii.
Reversing the comparison uses \(Z^*\).
Since \(R^{-1/(q+1)}\le R^{-1/(d+1)}\), taking the largest of the finitely many constants \(C_q\) and allowing one additional \(R^{-1/(d+1)}\) gives (3) for integral lengths.
For real \(R\ge1\) the bound follows from \(\lfloor R\rfloor\ge R/2\).
An empty generating list contributes no mark.
For the amenability assertion, the box and level set argument controls finite lists in abelian groups, and finite supports suffice in restricted sums.
On an internal quotient edge the lifted set \(v_f K\) maps to \(v_g b K\), giving precisely the stated bound by the quotient exits plus the maximal kernel exit fraction.

The regular embeddings meet the C2688 graph product hypotheses when choices are repeated on each orbit.
For bounded expanded syntax the total charge is a bounded multiple of the maximum mark cost, with a factor three per enclosing relative inverse.
For unitary size \(k\) the variation bound of C2688 gives \(30/k\) times this charge uniformly in the averaging time.
At the stated agreement scale the decay \(2^{-j/(d+1)}j^{1/(2d+2)}\) is summable for fixed \(d\).

### Source scope

The amalgam input matches the normal form recorded in C377 v3 for DW13, arXiv:1307.8297v3, pp. 22–25.
I used that recorded scope and checked the applications here without reopening the primary source or auditing the earlier claims in full.
The classical closure of amenability under extensions has a sufficient local proof in C2691.
I found no precise attribution for this closure result in the supplied text, so checking and citing a suitable source remains a bibliographic follow-up.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2691 statement](../../claims/Yin_C_A2691_v1.md#statement) | All hypotheses, costs, quantifiers, uniformity and applications. |
| [Finding](#finding) | [C2691 argument](../../claims/Yin_C_A2691_v1.md#argument) | Whole proof including the subgroup construction and recursion. |
| [Finding](#finding) | [C2688 statement](../../claims/Yin_C_A2688_v1.md#statement) | List conditions, charges, graph products and probability comparison. |
| [Finding](#finding) | [C2688 argument](../../claims/Yin_C_A2688_v1.md#argument) | Common minima, normal form, rank and variation as used here. |
| [Finding](#finding) | [C2690 statement](../../claims/Yin_C_A2690_v1.md#statement) | Metabelian hypothesis and bound (3). |
| [Finding](#finding) | [C2690 argument](../../claims/Yin_C_A2690_v1.md#argument) | Weighted realization, level sets and radius choice. |
| [Finding](#finding) | [C377 normal form](../../claims/Yin_C_A0377_v3.md#normal-form-source) | Recorded source and scope for amalgams. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Limits of the application to determinant questions. |
