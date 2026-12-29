---
author: Yin
---

# Integer ranks from assembly on a quotient of a group permuting trees

## Finding

At 2026-12-29T12:52 UTC I independently reviewed the whole [initial proposal of C2331 v1](../../claims/Yin_C_A2331_v1.md#decision-initial) for Yin.
I worked in a separate agent context and took no part in development.
I received the fixed proposal and read its necessary inputs and the cited source passages without prior review findings, development discussion or author defenses.
**Pass** for the statement and argument, including the iterations and examples.

### The assembly map

For the finite lists in the proof, the simultaneous translation of source and target by \(g^{-1}\) preserves \(b^{-1}a\).
In [BR07, Definition 2.1 and Remark 2.3](../../literature/pdf/BR07--arxiv-v1.pdf#page=3), a component over \(qV\) can be carried to \(V\) with label \(q^{-1}\) by taking the new object to be \(q^*\) of the old one.
The inverse has label \(q\).
At \(V\) the pullback of a target entry \(1\) under \(g\in V\) is \(g^{-1}\), giving degree \(g\) for the corresponding arrow between lists of ones.
Composition in (2.2) gives \(X_kX_h\) at \(kh\), exactly the multiplication for matrices acting on columns over the right module.
Finite support gives every matrix over \(B[V]\).
The orbit projection preserves the single summand and includes its morphism labels, so the unit class goes to \([B]\) even without a multiplicative section of the quotient.

I checked [Example 2.4](../../literature/pdf/BR07--arxiv-v1.pdf#page=4) and [Definition 3.1 through Remark 3.3](../../literature/pdf/BR07--arxiv-v1.pdf#page=6) for the nonconnective convention giving ordinary ring \(K\)-groups, including projective \(K_0\).
The free category in [Proposition 6.7](../../literature/pdf/BR07--arxiv-v1.pdf#page=11) and the last equivalence in the proof of Corollary 6.17 justify the reading of \(F^f\) in the comparison despite the shorter wording in the corollary.

The transfer in [C747](../../claims/Yin_C_A0747_v1.md#pullback-of-assembly) is injective because every nonidentity element has a nonidentity power in the central cyclic core.
Thus each cell ring is a division ring or a skew Laurent ring over one.
After shifting the lowest exponents to zero, leading term cancellation on either side leaves a polynomial of degree below the chosen spread, which must vanish by minimality.
Each nonzero one-sided ideal is therefore principal and free of rank one since leading terms also rule out zero divisors.
The coordinate filtration of any submodule of a free module splits at successors and exhausts at limits by finite support.
This gives projective dimension at most one for every module and Noetherianity on both sides, covering the left module convention of LR05 as well.
The negative vanishing on p. 709 applies to the orbit rings themselves.
The exact sequences of skeleta now give surjections in degree zero when attaching cells of positive dimension, preserved on passage to the union by [LR05, pp. 739–740, Lemma 63](../../literature/pdf/LR05.pdf#page=37).
This argument works integrally and needs no localized vanishing assertion from C747.

### The two quotients and the examples

Torsion-freeness kills the finite tuple stabilizers after subdivision.
In each factor finite spheres imply that the intersection of two vertex stabilizers has finite index in both.
Thus C664 (12) applies with the finite quotient \(G/K\).
For \(G/M\), the common right multiplier \(s\) in the proof satisfies \(s^*d_q^*d_qs\le 1\) and has an affiliated inverse.
The disjoint supports \(t_qM\) therefore separate all coefficients.
Since each \(D_{H_i}\) lies in \(D_M\), the intermediate ring of (12) lies in this crossed product even without an inclusion between \(K\) and \(M\).
Functoriality on projectives gives surjectivity from \(K_0(B)\).
C399 v4 puts \(K\) in the hierarchy with denominator one and \(G\) in it with finite denominator by (4).
In (6) the unit class is the matrix size times a generator, forcing size and denominator one.

For each upper preimage in the series, intersecting with \(K\) preserves the commensurability condition by normality there.
The stabilizers remain in the bottom group \(M\).
For a directed union the subgroup division rings form a directed union inside the affiliated algebra, and this division ring contains \(\mathbb CG\).
Right coset decompositions preserve the trace on each matrix.

For every cycle length the common image modulo \(\langle z\rangle\) is invariant under \(t\), and \(t^l\) accounts for every diagonal power of \(z\).
Thus the kernel is the stated semidirect product with infinite cyclic complement, giving torsion-freeness since the quotient is torsion-free.
Its base \(N^l\) has free tuple action and both loop incidences have full image, as required in C399 v4 (2).
The coordinate stabilizers lie in the base.
Finite normal generation of \(N\) and diagonal conjugation give finite generation of \(K\), and evaluation in \(E\) gives the recursive presentation needed by C413.
In the finite coset action \(N^l\) acts trivially by normality.
For C756 each cycle of the image of \(z\) contributes one kernel dimension in any characteristic, so order \(d>1\) contradicts \(nw/2>mw\).
Invisibility then makes \(t\) and \(\sigma\) act identically.
The hyperbolic quotient satisfies the required assembly by Weg12, and at three factors the conclusion removes the possible factor in C689 (4).

I found no unresolved source use in the proposal.
I checked the external definitions, statements and their applicability in the indicated editions.
I accepted the cited project results at their specified interfaces and did not re-audit upstream proofs, external proofs or the full chain for any Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2331_v1.md#statement) | All hypotheses and conclusions, including both extensions, every cycle length and finite-index invisibility. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2331_v1.md#argument) | Whole argument and direct dependency interfaces of the initial proposal. |
| [Finding](#finding) | [C664](../../claims/Yin_C_A0664_v1.md#decision-reviewed-vertex-products) | Locally finite trees, intermediate ring and projective surjection in (12). |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Hierarchy, tree action, loop, finite extension and (6). |
| [Finding](#finding) | [C747](../../claims/Yin_C_A0747_v1.md#what-survives-from-the-cells) | Cyclic stabilizers and integral skeletal argument. |
| [Finding](#finding) | [C756](../../claims/Yin_C_A0756_v1.md#decision-reviewed-cyclic-separation) | Central extension, hyperbolic quotient and (1). |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group) | Universality for recursively presentable torsion-free groups. |
| [Finding](#finding) | [BR07](../literature/BR07/Yin_U001.md#br07-u001) | ArXiv v1, pp. 3–4 and 6–7, orbit construction and nonconnective convention. |
| [Finding](#finding) | [LR05](../../literature/pdf/LR05.pdf#page=6) | Handbook pp. 708–709, regularity and negative vanishing. |
| [Finding](#finding) | [Weg12](../literature/Weg12/Yin_U001.md#hyperbolic-groups-and-products) | ArXiv v2, pp. 1–2 and 4, strict right action, Theorem 1.1 and Example 3.2. |
| [Finding](#finding) | [BR07](../../literature/pdf/BR07--arxiv-v1.pdf#page=13) | Corollary 6.17 as comparison with the explicit orbit equivalences. |
| [Finding](#finding) | [C689](../../claims/Yin_C_A0689_v1.md#permutations-of-trees) | Comparison with (4) at three trees. |
