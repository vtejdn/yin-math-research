---
author: Yin
---
# Independent review of the reduction to a signed trinomial

## Finding

At 2026-12-31T01:06 UTC an isolated agent independent of proof development checked the whole statement and argument of C2644 v1.
The reviewer received the fixed mathematics, the specified direct inputs and the original Task contract without development discussion, author defenses or prior review findings.
Both parts and both equivalences hold as stated.

The tree coordinates replace each label by the product along a based walk, with the return path multiplying on the left.
Changing the root conjugates the subgroup, and restriction to it preserves the summed trace on every spectral projection by right cosets.
With the tree in the numerical matrix, C2642 requires \(b\ge r-1\).
In the identity cycle case at \(h=2\), extending the cycle minus one edge to a tree makes the omitted edge numerical too, even for a parallel pair.
Deleting that generator leaves the same subgroup and gives \(b=(r-1)-1\), exactly the required threshold.
Cancellation of numerical terms is allowed.

With zero static matrix the upper bound in C2641 gives \(\nu\) without any uniqueness hypothesis.
The zero size case has rank and omitted logarithm zero.
In the chosen square each simple directed cycle gives a perfect matching by replacement, including a loop from a parallel edge.
The matched loops themselves have weight zero.
After scaling and adding the indicated bonuses a negative simple cycle weighs at most \(-(\nu+1)+\nu=-1\), and a zero cycle gains nothing.
Thus optimal walk weights are finite and satisfy \(d_i\ge(\nu+1)(w_e-w_i)+d_j\) with strict inequality off the zero cycles.
Summation forces equality throughout each zero cycle.

Compression cannot increase the upper singular counts, hence cannot increase their integrals against \(cs/(1+cs^2)\,ds\), which are precisely \(\Phi_c\).
Diagonal unitary conjugation on \(\ell^2(H)\) implements the character twist on the group algebra and fixes the identity vector.
The two scalar diagonal factors then give exactly the exponents \(k_e\).
The polynomial is bounded on the closed disk, so the trace submean calculation in C512 with \(\epsilon=1\) and scaling by \(\sqrt c\) applies.
For \(c\ge2\), the integrand \(\log(1+cs^2)/\log c\) is bounded by \(1+\log(1+s^2)/\log 2\) and tends to the indicator of \(s>0\).
At equal ranks the remaining positive-spectrum integrands \(\tfrac12\log(s^2+1/c)\) decrease from an integrable upper bound, allowing a limit of \(-\infty\).
No comparison of omitted logarithms at unequal ranks is needed.

The fundamental circulations map onto the rational abelianization.
Avoiding the finitely many nonzero cycle images by one character works also when the list is empty.
The retained heights are sums of vertex potentials, so every retained simple cycle maps to zero.
Extension by zero embeds the direct sum of the component circulation spaces in the same \(h\)-dimensional kernel.
Alternating cycles cover every edge outside isolated matched pairs, ruling out bridges there.
Balance gives degree excess one on each side at cycle rank two, and a return to one branch would force a bridge.
Thus the three odd paths exhaust that component, while cycle rank one gives two odd paths, including the parallel case.

Internal degree two makes each successive second edge a sole signed unit at its pivot position.
The Schur term \(-g_3g_2^{-1}g_1\) with the edge signs restored gives the asserted order and sign by iteration.
Equal products would give a trivial simple cycle.
For two paths the relative element has infinite order, so either sign gives the same circle integral zero and no kernel.
The ordinary multiplicativity in C513 applies to this injective case.
For three paths the pivots account for \(n_0-1\) units of rank, and C2640 (5) applies at every step because the kernel extension keeps all surviving coordinates.
This gives the correct lower bound even for a singular scalar.
All other components then contribute just unit pivots.

Distinct terms give a nonzero scalar, so integer rank forces rank one by faithfulness.
Infinite abelianization of the two-generator subgroup gives free rank at least one, sufficient for C2642 with two terms to give this rank and a nonnegative logarithm.
In the finite abelianization case the hypothesized injectivity of the trinomial forces equality of the rank bounds, so its lower bound or finiteness passes through once.
Conversely the three parallel edges have \(r=2\), and the matrix rank hypothesis gives injectivity by the same scalar argument.
This preserves each fixed \(C\ge0\) and proves the individual finiteness equivalence with the respective rank assertions included.
They leave the trinomial problem and the general Task open.

The cited project results cover the direct uses checked below.
I found no missing source for those steps and did not re-audit the underlying literature or the full dependency chain.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2644 statement](../../claims/Yin_C_A2644_v1.md#statement) | All graph and group hypotheses, both rank and logarithm conclusions and both equivalences. |
| [Finding](#finding) | [C2644 argument](../../claims/Yin_C_A2644_v1.md#argument) | Whole proof from tree normalization through the two implications, including degeneracies and direct applications. |
| [Finding](#finding) | [C2642](../../claims/Yin_C_A2642_v1.md#statement) | Integral rectangular comparison for the tree, the additional identity edge and the two remaining scalar terms. |
| [Finding](#finding) | [C2641](../../claims/Yin_C_A2641_v1.md#static-minors-and-added-terms) | Unconditional upper rank bound for zero static part. |
| [Finding](#finding) | [C2423](../../claims/Yin_C_A2423_v1.md#singular-counts) | Compression of positive singular counts in summed trace. |
| [Finding](#finding) | [C512](../../claims/Yin_C_A0512_v1.md#removing-edges-by-a-phase-comparison) | Regularized subharmonicity for a bounded analytic matrix on the disk. |
| [Finding](#finding) | [C2639](../../claims/Yin_C_A2639_v1.md#the-two-lifts-and-the-logarithm) | Infinite cyclic singular law and endpoint logarithmic integral. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Ordinary multiplicativity and elementary shears in the injective case. |
| [Finding](#finding) | [C2640](../../claims/Yin_C_A2640_v1.md#metric-correction-for-adjacency) | Inequality (5) for each signed unit pivot with possible kernel. |
| [Finding](#finding) | [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and scope of restricted progress only. |
