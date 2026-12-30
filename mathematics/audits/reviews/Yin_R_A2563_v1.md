---
author: Yin
---

# Independent review of the determinant bound from random subgroups of a kernel

## Finding

At 2026-12-30T17:56 UTC an isolated agent for Yin reviewed the entire [statement](../../claims/Yin_C_A2584_v1.md#statement) and [argument](../../claims/Yin_C_A2584_v1.md#argument) of C2584 v1.
The reviewer had no part in developing the proof and received the fixed mathematics, the direct inputs below, the Task contract and the source comparison without development discussion or prior findings.
All three assertions and the group ring consequence hold at the stated scope.
The review checks the use of C2535 and C2536 as fixed inputs and does not certify their full underlying chains.

### The quotient and the trace

For the finite \(N\)-orbits the ordered representatives are measurable by countable enumeration.
Normality makes the orbit size invariant and gives the probability preserving action of \(J\) on \(Y=N\backslash Z\).
If \(g\) fixes an orbit then \(n^{-1}g\) fixes its representative for some \(n\in N\), so the stabilizer hypothesis forces \(p(g)=1\).
On each positive measure stratum of size \(d\), the maps between sections are countable unions of restrictions of translations with disjoint domains and disjoint images.
All sections thus carry the same share of the measure.
Every related pair downstairs gives the full \(d\)-by-\(d\) array of related pairs upstairs.
An \(m\)-by-\(n\) matrix consequently becomes an \(md\)-by-\(nd\) matrix downstairs with the trace divided by \(d\), including for the zeroth Gram moment.
Extension by zero to the other strata preserves the sign since only the positive singular values contribute.
For a common norm bound \(K\ge1\) upstairs the positive logarithm integrates to at most \(n\log K\) on each stratum, hence so does the negative part off zero.
This justifies mixing over unbounded orbit sizes.
For finite \(N\) every essentially free action satisfies the two orbit hypotheses, giving group MDC under the quotient MDC assumption.

### Cosets and the vertex tests

The map \(Lh\mapsto(gLg^{-1})gh\) permutes the label sets between fibers.
The invariant subgroup law and independent labels give an invariant probability measure.
Distinct labels separate the countably many cosets almost surely, so a stabilizer must satisfy \(Lg^{-1}=L\).
Conversely \(L\) fixes the labeled subgroup, leaving stabilizer \(L\cap G_w\) after adjoining \(w\).
Its index in \(N\) is at most \([N:L]\,|Nw|\).

For each fixed test law the vertex conditions must hold simultaneously.
At a vertex with a section the list over \(vj_i\) is equivariant because
\[
 s(uv)^{-1}s(u)Ls(u)^{-1}s(uv)=s(v)^{-1}Ls(v).
\]
Thus the row of independent labels indexed by \(v\) moves to \(uv\) without permuting the split coordinates within that row.
The lists are measurable in membership coordinates and use the exact conditional law on \(L\backslash G\).
The composite map to \(Y\) has essentially free source and target as \(V\)-actions, even when the intermediate action on \(Z\) has stabilizers.
Pullback along this composite preserves the identity coefficient trace and all Gram moments.
C2535 therefore gives MDC of the restricted action, and the forward implication of C2536 applies to the free \(J\)-action on the standard quotient with the stipulated amenable edges.
This includes the single vertex case.
With deterministic \(L\) and a point for \(W\), invariance fixes \(L\) and the tested product reduces to the Bernoulli shift.
No global section is used.

### Passage to Bernoulli labels

For the essentially free diagonal action on \(W\times[0,1]^G\), truncating to finite translations and then approximating bounded integer coefficients by bit tables with measurable \(W\)-dependence gives trace square convergence with uniform norm bounds at each stage.
The finite tables give actual representatives on the labeled models even when the label law there is singular with respect to the Bernoulli law.
Translation kernels on each model are permutations of the orbit, so each word in a Gram expansion has the prescribed path even if some translations coincide.
Only final positions \(b\in L\cap G_w\) contribute.
For any finite collection of moments, exclude the nonidentity final positions in \(N\) and the nonidentity differences \(rt^{-1}\in N\) of label addresses.
The latter are the correct differences for \(Lr=Lt\).
Outside the exceptional event in (2), only \(b=1\) contributes and the distinct addresses carry independent uniform labels independent of \(w\).
Repeated addresses reuse the same label, and all translated \(aw\) come from the same \(w\), as in the desired action.
The bounded finite expansion gives an error of order \(\epsilon\) for each moment.
One may therefore pass each polynomial test of C2535 separately with a common spectral bound.
The majorants decrease to the logarithm extended by zero at zero, so subtraction from an upper bound gives the omitted-zero integral by monotone convergence.
This requires neither convergence of nullities nor a uniform index bound.

### The three classes of kernels

Finite generation gives finitely many pointed permutation actions of each bounded degree, so residual finiteness supplies the characteristic intersection for each finite test.
In the abelian case the restriction groups consist of globally extendible maps, and restriction is surjective between them.
Equal fiber sizes give consistent uniform probabilities, invariant under relabeling by automorphisms, with positive probability for each required detection in its chosen finite target.

For free \(N\), any finite selection from another basis lies in the subgroup \(H\) on finitely many original letters.
In the graph of \(H\backslash N\) the selected letters are distinct loops at the root.
Joining the ends of each off-tree edge to the root by tree paths gives generators of the based loops, and erasing tree edges followed by free reduction recovers the reduced word in those generators.
This gives a basis containing the selected letters, necessarily finite since \(H\) is finitely generated.
Uniform counting on homomorphisms from \(H\) into any finite group gives independent uniform images in either basis.
These finite marginals suffice even in countably infinite rank.
In the chain construction the only possible conflict of domains or images for a generator would be adjacent inverse occurrences, excluded by reduction.
The resulting finite permutation assignment has positive probability.
In either random construction independent repetitions make the probability of missing a detection of success probability \(q>0\) equal to \((1-q)^k\) after \(k\) trials.
A finite union bound suffices, and intersection preserves finite index and invariance in law.
The empty test includes the trivial kernel case.

### Scope and source completeness

Constant coefficients in the free action have the left regular trace law with the matrix trace summed.
This yields zero as a common lower bound for both questions of [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) on the indicated class, including its torsion-free members.
The argument leaves the unrestricted Task and the all-action question for general infinite kernels outside its conclusion.

The comparison with [Lück, Sauer and Wegner, arXiv v2, page 3](../../literature/pdf/LSW10--arxiv-v2.pdf#page=3) is accurate.
Theorem 1.8(4) descends from the total group to the finite-kernel quotient, and Theorem 1.9 gives the group determinant conjecture for a measure equivalent group.
Only those statements were compared.
Neither is used as a premise.
The free kernel argument also proves the relevant case of the Schreier basis theorem and residual finiteness of free groups directly.
The supplied text gives no checked source locators for those classical results.
Attribution for these two steps remains to be verified and recorded separately, with no mathematical gap in the local proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2584 statement](../../claims/Yin_C_A2584_v1.md#statement) | All hypotheses, quantifiers, conclusions and special cases. |
| [Finding](#finding) | [C2584 argument](../../claims/Yin_C_A2584_v1.md#argument) | Whole proof, direct interfaces and comparison with LSW10. |
| [Finding](#finding) | [C2535 conventions](../../claims/Yin_C_A2535_v1.md#definition-of-the-measured-determinant-condition) | Orbit rings, trace, freeness and splitting Bernoulli coordinates. |
| [Finding](#finding) | [C2535 action rings and moments](../../claims/Yin_C_A2535_v1.md#action-rings-and-moments) | Constant coefficients, finite translations and bounded Gram moment limits. |
| [Finding](#finding) | [C2536 statement](../../claims/Yin_C_A2536_v1.md#statement) | Forward implication from the restricted vertex actions on the same quotient space. |
| [Finding](#finding) | [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and restricted lower bounds only. |
