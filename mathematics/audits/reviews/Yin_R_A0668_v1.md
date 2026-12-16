---
author: Yin
---

# Independent review of invariant approximation in a commutative rank closure

## Finding

At 2026-12-16T00:44 UTC I completed the mathematical review for Yin of the [C717 v1 candidate](../../claims/Yin_C_A0717_v1.md#decision-initial) at Git blob `6cfe791f84719f4a2b281666cabf24b8be98424d`.
I worked in a separate agent context and took no part in development or repair.
I received the fixed input, scope and instructions without drafts, development discussions, defenses or prior verdicts.
I formed and reported my first findings from the candidate, the relevant contracts, the necessary mathematical inputs and the cited extension theorem before consulting the earlier independent findings.

**The proof establishes (1)–(3) with the stated quantifiers, including the uniform distance bound under all automorphisms.**
The hypothesis \(D(G)\) uses the omitted zero and the sum of the diagonal traces in [A0007 v4](../../tasks/Yin_T_A0007_v4.md#contract).
The argument assumes that inequality on the original group and gives no implication from hyperlinearity to it.
The rank convention agrees with [A0005 v1](../../tasks/Yin_T_A0005_v1.md#contract), but there is no assertion of a denominator bound for bounded torsion.
This review covers the Claim alone.

### Transport and equality projections

By C476 part 2 with constant zero, scalar transport preserves every finite rectangular group-ring rank on \(G\), including for systems with conjugated coefficients already expanded.
The dimension of the image of \(\ker B\) under a coordinate selector \(D\) is the nullity of \(B\) less that of the stack of \(B,D\).
The input and pair dimensions stay one, so the pair projects bijectively to the input on affiliated columns, where the image is the full module of its support.
The graph projection is over the regular closure by kernel and image operations, and its lower left block times the inverse of its upper left block recovers the operator.
Combining systems for ring expressions preserves the ranks of their outputs, including differences from other representations.
Transporting successive equations composes the scalar maps, and the inverse automorphism reverses the action.
Rank continuity gives this action on the completion without requiring preservation of adjoints.

Finite \(A\)-orbit sums and their adjoints are fixed, and their span is dense in \(J\) in trace \(2\)-norm by square summability of the orbit-constant Fourier coefficients.
The transported graph module is invariant under the diagonal action of each sum and its adjoint, so its projection entries commute with \(J\).
Singleton orbits include \(A\) by commutativity, which puts the entries in \(J\) as well.
Hence the operator is affiliated with \(Z\).
These commutator tests pass to rank limits by the product bound, giving completeness of \(\mathcal B\).

For \(h=x-y\), relative inversion in the two ambient rings gives the same \(h^\dagger\) by uniqueness.
Thus \(hh^\dagger\) generates \(h\mathcal B\).
If \(p,q\) are idempotents with \(p\mathcal B=q\mathcal B=h\mathcal B\), then \(pq=q\) and \(qp=p\), so commutativity gives uniqueness.
The action therefore preserves the complementary equality projections and their Boolean operations.
Their traces are ranks since idempotents in \(U_Z\) are projections.

### Selection and uniformity

The graph equations fix \(g\) under \(H\), even if \(g\) lies outside \(\mathcal B\), so the triangle inequality gives (4).
On each part of the finite joint partition, equality is transitive because multiplication by that projection makes the corresponding elements equal.
The resulting class indicators give a positive semidefinite Gram matrix, and trace weights give precisely the kernel in the proof.
For two convex sums, expanding the squared norm of their difference gives the trace of the sum of squares of the class mass differences.
Thus a zero norm forces every class mass difference to vanish on every nonzero part by faithfulness.
The selected element is independent of the representation, including repetitions, zero weights and ties.
The orthogonal action retains the real weights, and the ring action transports the partition and the selected values.
This proves (6) even for automorphisms moving real scalars.

For a fixed threshold \(t_*>1/2\), the class above it is unique when it exists.
If the maximum is farther than \(\delta\) from \(t_*\) and the mass vectors differ by at most \(\delta\) in Euclidean norm, each coordinate changes by at most \(\delta\).
The same class is selected or both outputs vanish.
The trace where the Euclidean distance exceeds \(\delta\) is at most \(\delta^{-2}\|p-p'\|^2\) by the squared norm identity.
This proves (7), with equality at the threshold included in the first term.

The parallelogram identity at midpoints gives a unique minimum norm vector in the nonempty closed convex hull, fixed by all of \(H\).
Approximation by a sequence of finite convex sums gives (5) uniformly since each group element is isometric.
The maxima are Cauchy in trace \(2\)-norm by the joint partition estimate.
Their limit lies in \([0,1]\) in the commutative von Neumann algebra generated by the sequence of partitions.
Choose \(t_*\in(1/2,2/3)\) outside the at most countable set of atoms of its distribution.
The limsup of the first term of (7) is at most the mass of the limiting distribution within \(2\delta\) of \(t_*\), since the trace where the maximum differs from its limit by more than \(\delta\) tends to zero.
This mass tends to zero as \(\delta\) decreases to zero.
First taking the two sequence indices large and then decreasing \(\delta\) proves rank convergence of the selections.
The same order of limits with (5) bounds their displacement uniformly over \(H\), so their limit is fixed without intersecting uncountably many conull sets.

The expected mass of the class of \(f\) is at least \(1-2\varepsilon\) by (4).
On disagreement its missing mass is at least \(1-t_*>1/3\), giving the bound \(6\varepsilon\) also in the limit.
Isometry gives the same bound after every scalar automorphism.

### Embeddings and the fixed matrix

The field generated over \(L_0\) by the coefficients of the graph equations for any approximating sequence is countable.
For this field and its embedded image the two relative transcendence bases of \(\mathbb C\) have cardinality continuum by counting finite expressions and algebraic roots.
Matching the bases gives an isomorphism of rational function fields.
Both copies of \(\mathbb C\) are algebraic over the corresponding fields and split all their polynomials, giving the required extension to an automorphism.
If two extensions agree on \(L_0\), their quotient \(\sigma_2^{-1}\sigma_1\) fixes \(f_0\) by (1).
This supplies exactly the equality of transports used in C714, with no first approximation to \(f_0\) required over \(L_0\).

The auxiliary independent values generate a countable field over \(\mathbb Q\), so almost every torus tuple avoids the zero sets of all nonzero polynomials over this field by Fubini.
Finite extensions in characteristic zero are separable, so the \(s\) distinct roots admit measurable ordering, and the further countable tower permits successive measurable choices.
Only those coefficient maps need to be measurable.
The countable subgroup of the equation labels suffices for kernel and image projections, with right coset decomposition preserving ranks on inclusion in \(G\).
Rank convergence of the projections gives trace \(2\)-norm convergence.
Their bounded limit entries belong fiberwise to \(Z\), hence to the asserted tensor product by trace-preserving expectation.
The scalar change acts on both graph coordinates and may be restricted to sets where it and its inverse are bounded.
The transformed graph has dimension \(s\) and zero vertical intersection, including for \(r=0\) or \(s=1\).

In the product basis the first evaluation is \(V_\theta\) on each block.
For each fixed embedding of \(L_0\), the second evaluation mixes \(e_j\) identical target graphs by (1).
Invertibility preserves the dimensions of both spaces and their intersection without a condition number estimate.
Each of the \(s e_j\) branches contributes twice \(\varepsilon_j\) to graph distance.
The successive coordinate images telescope in dimension, and the images from the intersection with the repeated target lie in the corresponding block intersections.
Thus some block costs at most \(2s\varepsilon_j\).
In C714 (7) only the two nullities with positive coefficients must be within \(1/(2j)\) of their minima.
Two proper algebraic exceptional sets can be avoided by a tuple of nonzero rationals, and the negative term can only help.
With no extra variables one keeps the block.
The error tends to zero for fixed \(s\), and relative inversion recovers \(F_0\) over the rational rank closure.
C714 (9) remains available for an approximating projection commuting with \(A\).
There is no uniform size or height conclusion as \(\varepsilon\) varies.

### Earlier coverage and sources

Restoring the initial selectors and omitting the later decisions reproduced the candidate hashes in [R665](Yin_R_A0665_v1.md#finding) and [R418](Yin_R_A0418_v1.md#finding) for C714 and C476.
I used their independent coverage of the unchanged graph, specialization and rank arguments at the scopes above.
I also checked [R359](Yin_R_A0359_v1.md#rank-filtrations) against C417 (8) and the [regularity conventions](../literature/JZ19/Yin_U001.md#regular-closure-definitions).
The three-term inverse bound and finite matrix operations apply equally to rational coefficients with their inherited involution.
The field implication in C714 supplies no premise here.

I found the source support sufficient and verified the following passages directly.
I accept [Hungerford, Algebra, V.3.8, p. 260](../../literature/pdf/Hun74.pdf#page=286) at statement level for corresponding arbitrary sets of positive-degree polynomials, without auditing its proof.
For the other field facts, affiliated operations, expectations and rank completeness I reuse the edition-specific checks in [R665](Yin_R_A0665_v1.md#input-coverage-and-attribution).

The following attributions concern steps proved directly in C717.
In the 23 February 2007 draft of Bekka, de la Harpe and Valette, [Exercise C.6.6(i) and its hint](../../literature/pdf/BHV08--draft-2007.pdf#page=394) give the equivalence class vectors on each part.
[Theorem C.1.4, pp. 362–364](../../literature/pdf/BHV08--draft-2007.pdf#page=368) gives the Hilbert realization of a positive type kernel, here on the discrete set \(\mathcal B\) with the closed real span of the vectors since the kernel is real.
[Hörmander, Linear Functional Analysis, Theorem 2.3.5, (2.3.3), pp. 29–30](../../literature/pdf/Hor89.pdf#page=37) gives the closest point and the same midpoint proof for \(x=0\) outside the closed convex hull.
If zero belongs to the hull it is already the unique minimizer.
The [opening of the proof of Proposition 1.1.5](../../literature/pdf/BHV08--draft-2007.pdf#page=40) uses this invariant minimum in a unitary orbit hull.
Its strict displacement hypothesis serves to exclude zero, which is unnecessary here.
These sources do not supply the threshold selection or the rational matrix conclusion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0717_v1.md#decision-initial) | The fixed blob and its selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0717_v1.md#statement) | Both conclusions, arbitrary group and abelian subgroup under the determinant hypothesis, all approximations and fields, uniform bound and size dependence. |
| [Finding](#finding) | [Action](../../claims/Yin_C_A0717_v1.md#action-on-the-commutative-intersection) | Graph action, commutation tests, completeness, supports and traces. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_A0717_v1.md#a-fixed-element-near-a-uniformly-small-orbit) | Equations (4)–(7), convex hull, equivariance, threshold, rank limit, uniformity and (1). |
| [Finding](#finding) | [Embeddings](../../claims/Yin_C_A0717_v1.md#extension-of-embeddings-and-the-rational-matrix) | Extension, measurable choices, specialization, fixed product and (2)–(3), including the degenerate cases. |
| [Finding](#finding) | [C714 transport](../../claims/Yin_C_A0714_v1.md#graph-transport-in-rank-distance) | Graph distance, completion, rank invariance and centrality before the field implication. |
| [Finding](#finding) | [C714 torus](../../claims/Yin_C_A0714_v1.md#the-fixed-matrix-on-a-torus) | Fixed basis and measurable central graph after (1). |
| [Finding](#finding) | [C714 reductions](../../claims/Yin_C_A0714_v1.md#two-reductions-of-finite-equations) | Block estimate and rational specialization with the fixed target. |
| [Finding](#finding) | [C714 approximation](../../claims/Yin_C_A0714_v1.md#rational-approximation-on-the-fixed-group) | Simultaneous evaluation and recovery over the rational rank closure. |
| [Finding](#finding) | [C714 common projection](../../claims/Yin_C_A0714_v1.md#a-common-reducing-projection) | Applicability of (9) with the stated commutation assumption. |
| [Finding](#finding) | [C476](../../claims/Yin_C_A0476_v1.md#statement) | Part 2 for finite rectangular systems under the determinant bound on the original group. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Matrix rank continuity, supports and relative inverses in both rank closures. |
| [Finding](#finding) | [Hungerford](../../literature/pdf/Hun74.pdf#page=286) | V.3.8 for the two splitting fields after matching bases. |
| [Finding](#finding) | [Bekka, de la Harpe and Valette](../../literature/pdf/BHV08--draft-2007.pdf#page=368) | Positive type kernel construction, equivalence relations and the invariant minimum argument as attributed above. |
| [Finding](#finding) | [Hörmander](../../literature/pdf/Hor89.pdf#page=37) | Theorem 2.3.5 for the minimum norm step proved locally. |
