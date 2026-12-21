---
author: Yin
---
# Independent review of complex ranks at marked limits and the Tarski monster application

## Finding

At 2026-12-21T21:53 UTC I completed the independent mathematical inspection for Yin of the [statement](../../claims/Yin_C_A1164_v1.md#statement) and [argument](../../claims/Yin_C_A1164_v1.md#argument) in C1164 v1, Git blob `e296215f8265877391368096d357631aa9e1ce30`.
I worked in an isolated Codex context outside proof development.
I received the fixed claim, the applicable rules and human scope, with access to the necessary mathematical inputs.
I formed my initial findings from the mathematics and source passages before reading the [assessment](../../claims/Yin_C_A1164_v1.md#decision-initial) and comparing the earlier project proof reviews of the inputs.
I received no proposer discussion, defense or earlier verdict on this claim.

The argument establishes both marked convergence criteria, the simultaneous substitutions, graph and closure conclusions, genericity and all the stated properties on each of the selected groups.
I found no unresolved mathematical or source issue at these uses.
This finding gives no Task completion verdict.

### Recovering scalars from graphs

Free reduction uses finitely many word tests for each fixed word, so the enlarged markings converge in moments.
With \(k=\mathbb C\), C1026 (3) leaves the rank group unchanged at each of the two adjunctions, including the first when \(G_i=1\).
Thus (1) and denominator clearing give eventual exactness for every rational word matrix by separation of the lattice points.
In the ICC variant the same argument applies on the original groups directly.

On affiliated columns the kernel of \(C\) restricted to \(\ker S\) is \(\ker\binom{S}{C}\), giving (4) with summed traces.
The equations for \(X^\dagger v\) place the output on the initial support and specify its image as the final projection of \(v\).
They require no bounded inverse or unique auxiliary witness.
All systems for rational expressions and their differences therefore use only rational word matrices.
For graphs one retains both input and output.
The two ranks for this system converge separately, as required by C837, and the same is true of direct sums.
The bounded alphabet then gives joint convergence of the projection entries.
I checked these uses against [R791](Yin_R_A0791_v1.md#finding) and the free product input against [R985](Yin_R_A0985_v1.md#finding).

C1025 gives actual finite expressions on the enlarged groups, which are ICC even for the trivial original group.
In the ICC variant distinct elements of each rational regular closure have rank distance at least \(1/N\) by (4), also on the limit group.
Thus rank closure adds no scalars in this case.
Only rational matrix ranks on the limit group are needed here.
Vanishing of the finitely many commutators transfers, and commutation with the generating unitaries also gives commutation for the adjoint.
Both bounded transforms are central and the first is injective, so their ratio is a scalar, real by conjugation on the group basis.
The traces of the first graph column converge to a pair with first entry \(1/(1+|f|^2)>0\), giving ordinary convergence of this ratio.
The field and factor arguments agree with [R984](Yin_R_A0984_v1.md#finding) and [R983](Yin_R_A0983_v1.md#finding).

### One sequence for all parameters

In (5) the powers decrease to the kernel projection by the spectral theorem.
The common norm bound holds locally in the coefficients by the triangle inequality, and finite word tests give continuity at each fixed power.
Hence lower semicontinuity applies even to the moving nonreal conjugate roots in (6).

Characteristic zero gives the separable primitive element used twice in the argument, as in the [field checks for C1028](Yin_R_A0987_v1.md#source-coverage).
Distinct embeddings exclude only finitely many proper rational subspaces of coefficient choices.
The companion construction uses polynomial operations on a finite list of lifted scalars, so its total rank stabilizes.
Simple roots persist in separate disks, and conjugation fixes the root in the disk about the chosen real root.
Vandermonde evaluation splits each companion once its roots are distinct, regardless of irreducibility after lifting.
For each block its upper limit is at most the common total less the sum of the other lower limits.
This yields convergence and then eventual equality by discreteness.
Testing the minimal polynomial of an algebraic number and using root separation fixes that coordinate eventually.

For a fixed real tuple the coefficients of the primitive polynomial, its coordinate expressions and the chosen individual polynomials involve finitely many denominators in the basis elements.
Monic division introduces no other denominator factors even when the degree of the tested identity varies.
Independence of the basis gives zero remainders identically, so the same denominator exclusions suffice for the whole vanishing ideal.
After rounding, the branch near the primitive root gives a tuple solving every individual rounded polynomial.
Simple-root separation at each coordinate identifies it with the coordinatewise nearest-root choices.
Thus C1025's closed rank sublevels over \(F\) supply the upper bound, while (5) supplies the lower limit.
Each rounded tuple is algebraic over \(F\), so (6) has already put its ranks on the lattice.

For each fixed \(y\), countability of \(F\) puts the chosen polynomial and fractions at a finite index, so \(q_m(y)\in S_m\) eventually even though the value can change at every step.
The finite grids keep each \(S_m\) finite.
All assignments of each listed matrix are included at that step.
Strictly increasing thresholds therefore work for every fixed tuple and finite test list with no uniform threshold over the reals.
The odd modification preserves every such eventual assertion by the two-variable scalar sum test.
The real block for \(\mathrm i\) splits into the two signs, whose ranks agree by conjugation on the group basis.
The resulting maps fix all algebraic numbers and take values in the conjugation-stable fields \(L_i\).
The fixed-coefficient comparison in C1029 and [R988](Yin_R_A0988_v1.md#finding) uses different mixed product tests.
Here transcendental coefficients may move.

### Regular closures and genericity

For the remaining graph systems the scalar letters converge and are uniformly bounded for each finite list.
Equation (2) gives both ranks of each system, so the same projection argument applies.
Rank zero of a difference gives eventual equality by faithfulness, while positive rank gives eventual nonvanishing.
This proves well-definedness and injectivity modulo finite support, including compatibility with adjoints and termwise relative inverses.
Using common expressions for finitely many witnesses permits one threshold for all equations and inequations.
For \(N=1\) every nonzero element of either regular closure has both supports of trace one, hence both are the identity.
The division closure is adjoint-stable by the inverse rule, proving the claimed equality.
Right cosets preserve the trace and the ranks of the bounded systems for any fixed subgroup words, so the same substitutions work there with the ambient \(L_i\).

On the compact metrizable marked closure the rational strict superlevel boundaries are closed nowhere dense.
Outside their countable union the rational comparisons give continuity of every required rank.
Baire's theorem gives the dense set independently of the approaching sequence.
I used the [inspection of BMM26, §§2–7](../literature/BMM26/Yin_U001.md#bmm26-u001) for the projection realization.
Finite support meets the common exponential row hypothesis in the ambient word length.
Every subgroup in question is countable.
MY02 gives surjectivity for that subgroup and BCM04 places the trace of the whole assembly image in the ring generated by reciprocals of finite subgroup orders, here \(\mathbb Z\).
The projection class pairs with the summed matrix trace.
I used the recorded assembly statements without rechecking their original proofs.

### Geometry and transfer to each group

I checked [MOW21, arXiv v3](../../literature/pdf/MOW21--arxiv-v3.pdf#page=2), pp. 1–2, 7–9 and 11–13.
The fixed two-letter space is clopen in the authors' marked space.
The proof of Corollary 4.10 gives perfectness of precisely the closure of \(K\) and a comeager set there with the stated simultaneous quotient, generation and conjugacy properties.
I accept those assertions at the scope of the authors' sketch, without rechecking the underlying small cancellation constructions.
The rank-two free marking belongs to \(K\), and hyperbolic groups are finitely presented.
Thus Corollary 1.2 applies to the intersection with the dense \(G_\delta\), giving continuum many quasi-isometry classes.
Generation with \(a\) makes \(\langle a\rangle\) maximal, and Corollary 4.10 gives malnormality of the maximal subgroups in this set.
Hyperbolicity would therefore put the marking in the disjoint set \(K\).
A nontrivial proper normal subgroup would lie in one such conjugate and by normality in a distinct conjugate with trivial intersection.

By [LR05, p. 743](../../literature/pdf/LR05.pdf#page=41), noncyclicity excludes virtual cyclicity in the torsion-free case.
For each nonidentity difference the normal closure is infinite and normal.
If virtually cyclic, it would have finite index in its normalizer by the argument of Lemma 4.8, forcing the entire source group to be virtually cyclic.
Torsion-freeness excludes all nontrivial finite subgroup obstructions.
Thus Theorem 4.6(a), (c), (d) yields a non-elementary torsion-free hyperbolic quotient normally generated by each image simultaneously.
No further nontrivial quotient can kill any of them, which proves injectivity on the prescribed finite set.
With no differences the original common quotient property suffices.

The punctured determinant level in C765 has property \((T)\), is torsion-free and hyperbolic and admits the strict compression with infinite-order labels, as checked in [R717](Yin_R_A0717_v1.md#finding).
Over a cyclic group the resulting diagonal would have full rank over the Laurent fraction field, excluding that possibility.
Pullback through the epimorphism preserves the invariant-vector test.
I checked the [MD26 v1 Main Theorem](../../literature/pdf/MD26.pdf#page=2) at statement level for every prime, without auditing the construction or companion code.
The one-sided inverse pair excludes a cyclic source.
Injectivity on the reverse defect's support prevents cancellation, and prime-field inclusion preserves the defect.

The same fraction field test applies to the C755 groups in [R707](Yin_R_A0707_v1.md#finding).
Keeping the diagonal labels distinct from the identity suffices for infinite order in the target.
The C753 calculation in [R704](Yin_R_A0704_v1.md#finding) and [R705](Yin_R_A0705_v1.md#finding) uses only those infinite orders and the transferred factorization.
Restriction of scalars gives coefficientwise divisibility of \(U_0V_0-Y\) by \(p\).
Lower and upper shears with entries \(-U_0/p\) and \(-V_0/p\) respectively reduce the matrix to \(\operatorname{diag}(pI_{am},-Y/p)\).
The circle law gives injective dense-range blocks with integrable chord logarithm of mean zero before scaling.
The [product and triangular rules](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) apply to these weak isomorphisms and the invertible shears.
The summed logarithm is \(a(m-n)\log p\), with normalization by \(a(m+n)\).
The strict inequality \(n>16m\) gives (3), and \(m/n\) can tend to zero by changing the source at a fixed prime.
The target stays fixed throughout, and unboundedness below uses varying primes and matrices.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1164_v1.md#statement) | Both convergence hypotheses, all simultaneous substitutions, graphs, closures, subgroups, genericity and all properties of each monster. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1164_v1.md#argument) | Whole proof including (4)–(6), the diagonal sequence, quotient embedding, category argument, geometry and both transfers. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Affiliated graph and output systems, rank differences and joint projection convergence from the two ranks. |
| [Finding](#finding) | [C1025](../../claims/Yin_C_A1025_v1.md#decision-reviewed-single-group-field) | Actual scalar field on the enlarged group, ICC rank closure and closed sublevels over the minimal field. |
| [Finding](#finding) | [C1026](../../claims/Yin_C_A1026_v1.md#decision-reviewed-graph-fields) | Equation (3) for complex coefficients twice, including the trivial initial group. |
| [Finding](#finding) | [C755](../../claims/Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples) | Hyperbolic groups, diagonal factorizations and variable width at every prime. |
| [Finding](#finding) | [C753](../../claims/Yin_C_A0753_v1.md#decision-reviewed-stable-counterexample) | Equation (10), weak isomorphisms and exact logarithm with only infinite order needed. |
| [Finding](#finding) | [C765](../../claims/Yin_C_A0765_v1.md#decision-reviewed-determinant-levels) | Punctured level with property (T), torsion-freeness, hyperbolicity and compression. |
| [Finding](#finding) | [BMM26](../literature/BMM26/Yin_U001.md#bmm26-u001) | Theorem B on finite support with summed trace. |
| [Finding](#finding) | [MY02](../literature/MY02/readme.md#yin) | Theorem 20 for the subgroup's reduced assembly. |
| [Finding](#finding) | [BCM04](../literature/BCM04/Yin_U001.md#assembly-trace) | Theorem 6.3 and the torsion-free trace range on the assembly image. |
| [Finding](#finding) | [MOW21](../../literature/pdf/MOW21--arxiv-v3.pdf#page=2) | Corollary 1.2, Theorem 4.6, Lemma 4.8 and the marked family and comeager set in Corollary 4.10. |
| [Finding](#finding) | [LR05](../../literature/pdf/LR05.pdf#page=41) | Printed p. 743 on torsion-free virtually cyclic groups. |
| [Finding](#finding) | [MD26](../../literature/pdf/MD26.pdf#page=2) | Main Theorem on the positive characteristic pair and source group. |
| [Finding](#finding) | [C1024](../../claims/Yin_C_A1024_v1.md#the-initial-ring-and-its-extensions) | Central affiliated elements and reality under basis conjugation. |
| [Finding](#finding) | [C1028](../../claims/Yin_C_A1028_v1.md#no-comparison-on-separable-algebraic-extensions) | Separation of the conjugate blocks by evaluation and the rank sum. |
| [Finding](#finding) | [C1029](../../claims/Yin_C_A1029_v1.md#marked-groups) | Comparison with the fixed-coefficient mixed product criterion. |
