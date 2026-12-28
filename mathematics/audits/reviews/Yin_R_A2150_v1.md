---
author: Yin
---

# Independent review of the row graph criterion for integer rank

## Finding

At 2026-12-28T10:57 UTC I independently reviewed the full [initial proposal of C2185 v1](../../claims/Yin_C_A2185_v1.md#decision-initial) for Yin.
I was a separate agent with no role in proof development.
I read the fixed statement and argument and the relevant passages of the three declared inputs in isolation, without prior findings or proposer discussion.

**Mathematical verdict.** The proof establishes (2), its relative inverse version, (3) and both examples under the stated component hypotheses.

The diagonal conjugation changes a pole comparison in row \(a\) by the common action of \(t_a\), while the difference of the two new labels is \(t_i x^{-1}y t_j^{-1}\).
Thus a shared pole in a row forces both the same component and the same left coset, even for two labels in one column.
Expanding the input vector only adds right translates.
This gives exactly the partition required by C2184 in (4), and removing the left coset representative preserves membership in \(R\).
Adding edges preserves this implication, including the enlargement by commensurability of the conjugated support directions.
The right coset calculation of C2178 then applies to the finitely many affiliated coefficients over each \(K_b\).
The off-graph columns impose no equations, including when the graph is empty.

In the commensurated case the finite-index intersections needed to move denominators and to include all \(F_b\) entries in C2178 (6) are supplied by condition 2.
Clearing on the left gives the finite kernel presentation and clearing on the right gives surjectivity after flat localization.
Neither use depends on the span of a pole.

For the amenable case I checked the passage from Hilbert kernels to exactness on affiliated columns.
The top block \(Q_0\) is invertible over \(U_b\), so the image of \(Z\) is the graph even if the bottom block has a kernel.
Condition 1 gives finite generators \(W\) for the integral kernel of \(Z^*\).
Their closed Hilbert range equals that kernel's Hilbert closure by boundedness and density of the group ring in \(\ell^2(K_b)\).
C1092 identifies this closure with the full Hilbert kernel.
Taking orthogonal complements and using the affiliated inverse on the support gives \(\ker W^*=\operatorname{im} Z\) over \(U_b\).
Intersecting with the integral columns gives a second kernel to which condition 1 applies.

For a projective source \(eR_b^d\) and outgoing map \(D\) with target embedded in a finite free module, the equations are \((1-e)u=0\) and \(D e u=0\).
They form one finite group-ring matrix, also for a nonselfadjoint idempotent.
The preceding projective term supplies finitely many generating columns by projecting a free basis.
The same density and support calculation therefore gives exactness after evaluation at every such term, including a zero kernel at the left end and the kernel of \(W^*\) at the ambient free space.
First projection of the graph realizes the actual inclusion of \(J_b\) and gives the full free module after evaluation.
This avoids any assumption of flatness of \(U_b\) over \(R_b\).

Splitting over \(U_b\) and freeness of \(R\) as a left \(R_b\)-module justify the two changes of rings.
The action of \(P\) preserves \(J\) and evaluates to \(P\) under the inclusion isomorphism.
C2178 therefore gives a finite projective resolution of \(PJ\), vanishing higher Tor and the alternating class with integral summed trace since \(G\) is torsion-free.
The virtually polycyclic case uses the finite resolution argument there and amenability by cyclic extensions and finite index.

For \(ABA=A\), the map \(W_0\) identifies the image of \(A\) with that of \(W_0AVF\) since \(AVF W_0\) acts identically on the former.
Each selected row of \(AV\) has a common left translate in \(W_0AV\), so all required comparisons already occur in the stated graph.
An empty sum forces \(A=0\).

For \(Q=YF_0^{-1}\), the two relatively prime factors of \(Q(Q-1)\) give rank \(1-\nu_G(Y)-\nu_G(Y-F_0)\), unchanged by right multiplication by \(F_0\).
The resulting product has at most \(ab\) terms, so a strict failure of (3) forces zero by the unconditional gap in C2178.
Both nonvanishing assumptions exclude the only scalar idempotents of integral rank.
For the product of binomials, C2184 forces the corresponding conjugate cyclic subgroups to meet nontrivially at every edge, leaving just \(H\) under the stated restriction.
For \(g-\lambda\) the characters on a common cyclic subgroup agree precisely when the two signed exponents witnessing commensuration have equal powers of \(\lambda\).
Multiplication by the order of a root of unity always achieves this.
Otherwise the exponents must coincide, and finitely many witnesses admit one common multiple.

**Source coverage and limits.** The three fixed project inputs cover the invoked results at the indicated interfaces.
In particular the integer trace input is the one used in C2178, and the density assertion in C1092 applies to arbitrary finite matrices over the amenable subgroup.
I found no missing direct input.
I did not re-audit the underlying external sources, the complete dependency proofs or any Task contract.
The finding supplies no general resolution theorem for the subgroups in (1).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2185_v1.md#statement) | All graph hypotheses, class and rank conclusions, relative inverses, two-kernel bound and scalar cases. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2185_v1.md#argument) | Whole proof, including both component resolutions, evaluation and both applications. |
| [Finding](#finding) | [C2184](../../claims/Yin_C_A2184_v1.md#decision-reviewed-pole-separation) | Row separation, support directions and comparison of rank-one characters. |
| [Finding](#finding) | [C2178](../../claims/Yin_C_A2178_v1.md#decision-reviewed-commensurator-resolutions) | Right coset tests, localization, summands, integer trace, virtually polycyclic case, relative inverses, kernel splitting and rank gap. |
| [Finding](#finding) | [C1092](../../claims/Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Density of finite solutions for the graph and for each matrix testing a resolution kernel. |
