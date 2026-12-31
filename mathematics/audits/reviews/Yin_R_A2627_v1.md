---
author: Yin
---

# Compressing group labels to the principal minor exponent span

## Finding

At 2026-12-31 01:17 UTC an isolated agent working for Yin independently checked the entire statement and argument of [C2645 v1](../../claims/Yin_C_A2645_v1.md#statement), including (1)–(5).
The reviewer had no part in developing the proof and received the fixed mathematics, the specified dependencies and comparison texts, the Task contract and the applicable rules without prior verdicts or development discussions.
The proof establishes all the stated conclusions.

**Cancellation and dimension.**
A supported permutation gives a sum of cycle indicators.
Conversely, cancellation of the term of a given cycle on \(S\) requires a second supported permutation.
If that permutation is another full cycle, then \(|S|\ge3\), since for one or two vertices the full cycle is unique.
A changed successor followed by the return arc of the first cycle gives a strictly shorter cycle.
Removing it leaves a balanced directed multigraph with fewer than \(2|S|\) arrows, so any decomposition into simple cycles contains at most one full cycle.
Counting tails with multiplicity now expresses either \(\mathbf 1_S\) or \(2\mathbf 1_S\) as a sum of shorter indicators.
This proves the induction over the reals, including the case of a second permutation already split into shorter cycles.

Inside a nontrivial strongly connected component or a singleton with a loop, the projection of each cycle gives a circulation on the graph of classes.
For the reverse inclusion, any annihilator of the cycle indicators assigns zero weight to every closed walk by decomposition.
Appending the same return path makes the path potential well defined, and its values agree on all successors of each tail.
It therefore descends to the classes and its differences annihilate all circulations.
Given arbitrary values off the tree, signed fundamental cycles provide the tree coordinates and leaf removal proves uniqueness, also for parallel edges and loops.
Thus the retained coordinates identify the span with \(\mathbb R^R\), and a cycle supported on the tree indices would contradict uniqueness.

**Operators and words.**
The bounded full logarithm in [C513 v1](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) uses exactly the required summed trace.
All factors in the triangular factorization are bounded and have finite positive logarithmic part, so multiplicativity applies even when a logarithm is \(-\infty\).
The shear and its inverse are unitarily conjugate and have finite opposite logarithms, hence both have logarithm zero.
For a diagonal block of size \(b\) and nullity \(\delta\) following \(a\) coordinates, the prefix of dimension \(a+b\) has image closure of dimension at most \(a+b-\delta\).
The kernel of this restriction is contained in the kernel of the full operator.
This proves the asserted lower bound on nullity through both deletions, while back substitution gives injectivity in the other direction.

Tree recursion in the free group fixes the words before any evaluation in \(\Gamma\).
Diagonal unitary conjugation gives the displayed label in each row because every successor is in the same class.
Applying any \(\phi\) changes the edge weights by potential differences, which pair to zero with every circulation.
The tree weights then vanish and surjectivity onto the retained coordinates gives the rank assertion in (3).
The acyclic pivot is unit triangular, so elimination by bounded invertible shears preserves nullity and the full logarithm and leaves the row labels on the left of the numerical Schur complement.
The scalar elimination has pivot determinant one.
Triangular deletion preserves principal minors and restriction is injective on the entire exponent span, proving (2) without merging any supported terms.
If the span is zero there are no cycles, so the original matrix itself is unit triangular up to permutation, including the empty case.

**Effective bounds.**
Only minors with matching counts in each diagonal block can survive either deletion, and these agree up to ordering sign with the old minors.
The bordered determinant for an arbitrary minor of the Schur complement has no pivot denominator.
Expanding its identity entries gives a signed sum of old minors, preserving the single multiplier \(D\) in all orders.
Equation (2) supplies the bound \(A\) for the new principal minors.

For a maximal Hamilton product of modulus \(M>1\) on \(j\) vertices, the same splitting bounds its product with each competing Hamilton term by \(M K_{j-1}^{2j}\), even if one full cycle remains.
Dividing by \(M\) bounds each competitor, and split permutations cost at most \(K_{j-1}^j\).
The determinant and the other at most \(j!-1\) terms thus give the claimed recurrence, which is increasing from \(K_0=1\) and covers loops and \(M\le1\).
Each surviving nonzero entry lies on a cycle of length at most \(d\) with all other factors of modulus at least \(1/D\), proving (4).
For \(d>0\), clearing denominators costs at most \(dD+d^2K_dD^d\) in coefficient sum even when labels coincide.
It adds \(d\log D\) in the injective case, giving (5) with the assumed bound for sizes and norms **at most** the stated cutoffs.

**Sources and limits.**
[Lin and Sturmfels, arXiv v3, pp. 3–5](../../literature/pdf/LS09--arxiv-v3.pdf#page=3) give the cycle convention and the changed-successor construction in the proof of Lemma 6.
The local argument proves the weaker decomposition it uses and needs no general factorization into strictly smaller cycles.
[C960 v1](../../claims/Yin_C_A0960_v1.md#scaling-the-error) provides the cited compactness comparison only.
The full determinant law was used at the stated C513 interface without re-auditing its external proof or invoking any division-ring hypothesis.
No missing source was found for the steps used here.
For the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), this gives a conditional transfer for injective inputs over any discrete group.
It supplies neither an unconditional lower bound nor invariance of the omitted-zero logarithm in the presence of a kernel.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2645 v1 statement](../../claims/Yin_C_A2645_v1.md#statement) | All quantifiers, (1)–(5), injectivity, block rank loss, common denominator, rank of the word images and zero-dimensional cases. |
| [Finding](#finding) | [C2645 v1 argument](../../claims/Yin_C_A2645_v1.md#argument) | Entire proof from cycle cancellation through the two block deletions, gauge, elimination, recurrence and transfer. |
| [Finding](#finding) | [C513 v1](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Bounded full determinant multiplicativity and block shears with the summed trace. |
| [Finding](#finding) | [C960 v1](../../claims/Yin_C_A0960_v1.md#scaling-the-error) | Comparison only with the compactness bound for cycle means. |
| [Finding](#finding) | [LS09 arXiv v3](../../literature/pdf/LS09--arxiv-v3.pdf#page=3) | Pages 3–5, directed cycle interpretation and the chord in Lemma 6. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, norm and scope of the conditional application only. |
