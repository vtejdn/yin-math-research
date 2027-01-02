---
author: Yin
---

# Independent review of C3035 v1 on all scales and rational tests

## Finding

At 2027-01-02T06:18 UTC an isolated agent for Yin, uninvolved in developing the proof, checked the complete statement and argument of C3035 v1.
The initial inputs were the fixed mathematics listed below, the review instructions and applicable rules.
The reviewer saw no development discussion, assessment or earlier finding on this proof.

**Mathematical conclusion.**
The argument establishes both systems with either choice of site action and the stated uniformity, taking the cited fixed mathematical inputs at their indicated scopes.
I found no gap in the new reasoning.

### Length and generators

The exponents of \(P_j\) are multiples of \(2000\) and \(P_j^{10^{-10}}=R_j\) exactly.
For a fixed bound on the number of additional generators, taking \(j_0\) large enough for the first stage suffices throughout.
In C3034 the sole possibly costly time letter occurs individually, with inverses allowed.
The other slots, including the geometric powers used as labels, cost zero.
This permits a fixed layout with one distinguished slot across all stages.

Restriction to \(K_j\), decreasing \(R_j\) to \(R_0\) in the finite set condition and taking the free product give height two.
For a fixed slot \(i\), retraction to \(K_j\) kills every value from another stage, leaving a power of \(q_{ji}\) even for an arbitrarily long word in that list.
Thus the supremum is at most one for the entire image and zero for each ordinary slot.
The free indices \((a^j,b_i)\) are disjoint across slots.
C3033 (3)–(5) therefore give height three, the bound for all words on the new stable letters and the exact restriction to each \(K_j\).
The commutator recovers \(q_{ji}\) and its inverse costs the same two stable letters.
Consequently \(4R_j\) distinguished occurrences become at most \(8R_j\), while each nonidentity element of \(D_{*,j}\) still has length \(R_j\).

### Actions and trace

In the quotient construction the relations descend by replacing list values by their images.
Projection onto \(F\) sends the modified conjugates back to the original free list, so the associated subgroup maps are injective on both sides, as required for the HNN embeddings.
This keeps each \(\bar K_j\) embedded in \(\bar B\) and leaves the homomorphism counting \(a\).
The clock and the freely assigned permutations respect the quotient action.
The identity coset gives a \(K_j\)-equivariant injection of the sites in both constructions, including when part of \(K_j\) acts trivially.
The acting group used in the semidirect product still contains \(K_j\) itself.
Distinct line positions give distinct sources and disjoint stage sets give distinct targets for each permutation.
The union of the orbits of \(u,v\) includes all selected pairs and their \(K_j\)-translates.
Right cosets therefore preserve the regular laws needed for the systems, with no passage to quotient traces.

Using \(b_i\) in its own slot leaves all varying operations conjugated by the same \(a^j\).
Splitting products gives the fixed pair of matrices required by C2620.
On an interval of \(j+1\) vertices the last input \(v\) determines the two propagated inputs at position \(l\) as \(a^{l-j}v\) and \(a^lD_0a^{-j}v\).
The remaining residual is \(M_jv\), also for \(j=0\).
Elimination proves injectivity, and the graphs retain an input coordinate and its trace dimension, giving the lower singular counts without a uniform bound on the graph norms.
Each origin position has probability \(2^{-j-2}\), and adding its diagonal contribution over the positions gives the summed interval trace.
The final splitting can isolate \(-p\).
In the finite matrix von Neumann algebra the polar isometry of an injective square is unitary, so selfadjoint doubling preserves injectivity and doubles the positive count.
The comparison has infinite support since its nonconstant indicator cannot agree almost everywhere with a continuous projection on the connected two-torus.

For the least eligible \(j\), \(t/c_0\le P_j\le 2^{10^{10}}t/c_0\), including equality at the starting threshold on the left.
Monotonicity permits the lower estimate at \(e^{-c_0P_j}\).
The weight contributes \(2^{j_0-2}P_j^{-10^{-10}}\), leaving the exponent \(-1+6\cdot10^{-10}\) and the inverse third power of \(1+\log t\).
The integral diverges by the substitution \(u=\log t\), while boundedness controls the positive logarithm.

### Smooth coefficient and tests

The extra free letters can act on the quotient sites by the same permutations, and dilation commutes with the signed action.
The projection to each final acting group has torsion-free abelian lamp kernel.
For the further retraction to \(B\), local indicability follows successively from the free kernels and cyclic factors in C2795.
Pullback preserves the length condition, and intersecting the chain with the zero-length subgroup proves local indicability by the terminal finite set condition and extensions.
Torsion-freeness follows from the original groups, the normal forms and the torsion-free kernels.
The finite orbit bound and inverse dilations give the required finite generation.

The six lamps remain independent, so C2622 gives the same \(V^{-1}U=p\), injective denominator, dyadic decay, logarithms and polynomial estimates over the abelian normal subgroup, including coefficients on finite sets of dyadic roots.
The binary word bound for summability uses the six lamps and dilation in the ordinary generating set.
Both the solution \(y_0=px_0\) and the auxiliary solutions \(\epsilon_i(F/F')v_i x_0\) are bounded lifts preserving the residual and original coordinates.
Thus the strengthened count transfers through the diagonal construction.
All added integral words and the number of operations are bounded independently of the stages and data groups.

C3033 (2) applies with \(c_X=1/u\) for the full fixed expression after substitution.
The original generators meet this bound for sufficiently large \(j_0\).
Integer parameters give the logarithmic estimate because nonzero integral polynomial values have modulus at least one.
The limit assertion uses a fixed number of marks of length \(o(R_0)\).
The comparison and the smooth coefficient themselves have infinite support, so neither divergent matrix decides the integral group-ring questions of A0006 v2.

**Source scope.**
The cited project arguments supply the interfaces used here, including the list construction, interval trace and diagonal lifts.
I found no missing source for a new step.
This review did not independently reprove the upstream Claims, inspect their underlying external proofs or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3035 v1 statement](../../claims/Yin_C_A3035_v1.md#statement) | All quantifiers, both systems and site actions, lengths, divergence and tests. |
| [Finding](#finding) | [C3035 v1 argument](../../claims/Yin_C_A3035_v1.md#argument) | Entire proof and direct mathematical interfaces. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and distinction from the integral questions. |
| [Finding](#finding) | [C3034 v1 statement](../../claims/Yin_C_A3034_v1.md#statement) | Finite systems, scale restrictions, count (2), lengths and word costs. |
| [Finding](#finding) | [C3034 v1 argument](../../claims/Yin_C_A3034_v1.md#argument) | Uniform time slots, ordinary labels and the two site actions. |
| [Finding](#finding) | [C3033 v1 statement](../../claims/Yin_C_A3033_v1.md#statement) | Finite set condition, closure, rational tests, limits and list hypotheses. |
| [Finding](#finding) | [C3033 v1 argument](../../claims/Yin_C_A3033_v1.md#argument) | Retractions, prefix lengths and disjoint representatives. |
| [Finding](#finding) | [C2620 v1 argument](../../claims/Yin_C_A2620_v1.md#argument) | Induced actions, regular laws, interval equations, weights and single comparison. |
| [Finding](#finding) | [C2622 v1 statement](../../claims/Yin_C_A2622_v1.md#statement) | Properties of the smooth coefficient and matrix. |
| [Finding](#finding) | [C2622 v1 argument](../../claims/Yin_C_A2622_v1.md#argument) | Lamp extension, polynomial tests, decay, comparison and diagonal lifts. |
| [Finding](#finding) | [C2795 v1 all scales](../../claims/Yin_C_A2795_v1.md#all-scales-at-once) | Retractions for the additional group operations. |
