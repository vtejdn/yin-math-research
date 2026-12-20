---
author: Yin
---

# Uniform complex coefficient tests in sofic approximation

The approximation theorem of Jaikin-Zapirain compares the ranks of each fixed complex group-ring matrix.
We apply the [pointwise criterion](Yin_C_A0972_v1.md#decision-reviewed-pointwise-uniformity) to obtain uniformity over testing matrices with arbitrary complex coefficients and to compare the joint tracial behavior of solution projections.
A common finite observation radius suffices for all sofic marked groups at each prescribed accuracy.

## Statement

### Models and measurements

Let \(F\) be free on a finite marked set of size \(g\).
Use the [right actions and approximation convention of JZ19](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions).
A model consists of a nonempty \((H,F)\)-set \(D\) with \(H\) a countable sofic group acting freely on the left with \(0<|H\backslash D|<\infty\), commuting with the right action of \(F\).
Use \(H\)-orbit representatives, their normalized matrix trace and the group trace of \(H\), summing on any further matrix indices.
Use the unitary tuple of the right action in this realization.
Finite permutation models have \(H\) trivial.
A sofic marked group \(G=F/N\) gives a model with \(H=G,\ D=G\) by left and right multiplication.
Use the regular trace and the indicated generators for any target \(G\).

Fix a finite list of the following measurements with scalar coefficient slots, using words in the generators and their inverses.

- The rank of a rectangular group-ring matrix on any given finite word support.
- The rank or \(r(A)={\rm t}((I+A^*A)^{-1})\) for any fixed expression template built from the letters and scalar coefficients by blocks, arithmetic, adjoints and relative inverses.
- A trace of a word in the entries and adjoints of the projections onto finitely many projected systems of polynomial equations on right affiliated columns, in [the notation of C958](Yin_C_A0958_v1.md#a-uniform-test).
- The summed trace of \(f(h|A|)\) for any template as above and fixed continuous \(f:[0,\infty]\to\mathbb C\), with arbitrary scalar \(h>0\).

All shapes and word lengths are fixed, including in the projections.
The discrepancy compares the same measurements, coefficients and scales on two realizations, taking the maximum over the list and the supremum over **all** choices of complex scalar slots and positive scales.

### Local comparison

Say a model agrees with \(N\lhd F\) to radius \(l\) with error at most \(\eta\) if on a fraction at least \(1-\eta\) of the \(H\)-orbits,
\[
                 x\cdot w=x\quad\Longleftrightarrow\quad w\in N
                        \qquad (|w|\le l)
\]
simultaneously for all such words.
The condition does not depend on the representative \(x\) of the orbit.

1. For any sequence of these models approximating a fixed group \(G=F/N\), meaning the error tends to zero at each fixed radius, the discrepancy to \(G\) tends to zero.
2. Given the list, \(g\) and \(\epsilon>0\), there is an \(l\ge1\) such that **any two** models agreeing with the same \(N\) to radius \(l\) with error at most \(1/l\) have discrepancy less than \(\epsilon\).
   This is independent of \(N\) and the two left groups, under the stated soficity hypothesis.
   In particular the entire measurement families vary uniformly continuously on the space of sofic marked groups with its agreement on word balls.
3. For any two sofic marked groups with all complex group-ring matrix ranks in \(D_0^{-1}\mathbb Z\) for a fixed integer \(D_0\ge1\), equality of the relations on a sufficiently large ball implies identical ranks of **all** instances of the prescribed rank templates.
   Only finitely many such rank functions on the coefficient slots occur in this class at each fixed template.
   At each group any one of these rank functions is exactly recovered by rounding the corresponding ranks on one sufficiently accurate finite permutation model to the nearest multiple of \(1/D_0\).
   For the group-ring matrix templates the resulting rank strata in the scalar coefficients are constructible over \(\mathbb Q\) for complex-linear or polynomial dependence with rational constants.
4. The two exact representations of the torsion-free level-three congruence subgroup in [C962](Yin_C_A0962_v1.md#decision-reviewed-disjoint-comparison) have discrepancy tending to zero **to the regular tuple itself** for every list.
   Their uniform obstruction to well-conditioned approximate intertwining persists.

No effective bound on \(l\), integrality for an unknown group or uniform convergence of unregularized logarithms is asserted.

## Argument

### Passing to moving coefficients

For a fixed word \(w\), the trace of the action matrix is the fraction of orbit representatives \(x\) fixed by \(w\).
Indeed the matrix has one group element per row, and a diagonal entry contributes one precisely when it belongs to that row and the element of \(H\) is the identity.
An element fixing one representative fixes every point of that left orbit by commutation.
The trace tends to the regular trace of \(w\) by the approximation assumption.
Thus the bounded unitary tuples converge in joint star moments.
In row conventions the permutation matrix entry at \((x,y)\) in the finite case tests \(y=x\cdot w\), and the convention for matrices over \(H\) is the same after replacing a site by its free orbit.
As in [the right and left comparison of C962](Yin_C_A0962_v1.md#fixed-ranks-and-separation), row adjoint interchanges right multiplication and left multiplication by the adjoint, and the support traces agree for rectangular ranks.
The regular group trace on words also agrees in either realization.

By [Jaikin-Zapirain, Theorem 10.1](../literature/pdf/JZ19.pdf#page=67) with \(K=\mathbb C\), the rank of each fixed complex matrix over the marked free group converges to the corresponding group rank.
This applies to the present nonempty sets with free cofinite left actions of countable sofic groups and local agreement as in [Section 6.3, pp. 493–494](../literature/pdf/JZ19.pdf#page=30).
Use the [source inspection of JZ19](../audits/literature/JZ19/Yin_U001.md#jz19-u001) with its stated correction and proof boundaries, including the [project completion of the cutoff argument](Yin_C_A0002_v1.md#decision-reviewed-tensor-completion).
No extension of that source theorem to moving matrices is presumed.

Apply [C972](Yin_C_A0972_v1.md#decision-reviewed-pointwise-uniformity) with the generators and inverse generators together.
All hypothesis ranks are fixed group-ring tests.
By [C958](Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) this gives vanishing discrepancy for the first three classes of measurements.
For the fourth use the graph input block for \(hA\), namely \((I+h^2 A^*A)^{-1}\).
The comparison controls each fixed moment of this contraction uniformly, since \(h\) can be included as a coefficient.
Writing \(f(x)=g_0((1+x^2)^{-1})\) with \(g_0\) continuous on \([0,1]\), polynomial approximation proves the assertion, including the values at zero and infinity.
This proves part 1.

### One radius for the whole class

If part 2 failed, choose for each increasing \(l\) a normal subgroup \(N_l\) and two models agreeing with it at the indicated accuracy but with discrepancy at least \(\epsilon\).
By a diagonal subsequence the membership bits of \(N_l\) converge on every word.
The limit \(N\) is a normal subgroup because each identity, product, inverse or conjugation requirement involves only finitely many words at a time.
On every fixed ball the two model sequences now both approximate \(F/N\).
Part 1 applies to each of them.
The triangle inequality for the common parameter supremum contradicts the assumed discrepancy.
Taking the one-orbit models for two sofic marked groups proves their assertion in part 2.

### A discrete rank group

By the [projected system formula of C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns), the rank of each fixed instance of a relative inverse template is the dimension of an image given by a projected group-ring system.
For equations \(Bv+Cw=0\) the dimension equals the width of \(B\) minus the rank of \([B\ C]\) plus the rank of \(C\).
Thus the ranks of the templates belong to the same discrete subgroup in part 3.
Apply part 2 with \(\epsilon=1/(3D_0)\).
Two such groups with identical relations on that ball have all these ranks equal since distinct possible values differ by at least \(1/D_0\).
There are only finitely many membership patterns on the ball, proving finiteness of the set of entire rank functions for the prescribed list.

For any one of these sofic groups choose a finite permutation model agreeing to the same radius and error by soficity.
The group itself is the other model.
The bound is strictly less than half the grid spacing, so rounding works at every choice of coefficients simultaneously.
On a group-ring matrix template with polynomial dependence over \(\mathbb Q\), the rank on the finite permutation model is ordinary rank divided by its fixed number of sites.
Each ordinary rank stratum is a Boolean combination of vanishings of minors over \(\mathbb Q\).
Grouping the finitely many strata by the rounding rule proves constructibility.
The argument uses no conjugation of the scalar variables in this last assertion.

### Exact representations

In part 4 the tuples are indexed by a fixed finite symmetric generating set of the level-three group.
The [fixed rank and trace limits of C962](Yin_C_A0962_v1.md#disjoint-models-of-the-regular-trace) give both hypotheses of C972 for each of the two sequences, because these are exact unitary representations and every fixed affine test factors through the complex group ring.
The same graph argument as in part 1 now compares each sequence to the regular tuple, without requiring either half to be a permutation representation.
The displacement estimate of C962 is an estimate on those same representations and is unaffected by this comparison.

## Current assessment

[Selected decision](#decision-reviewed-uniform-sofic)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T15:24 |
| status | open |
| reason | Pass from the complex approximation theorem for fixed matrices to unconstrained variation of coefficients and test scales. Determine when a single local radius suffices and what is recovered in the discrete case. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | General approximations by free cofinite left actions of countable sofic groups, uniform rank and graph measurements, compactified singular tests, a common local radius and discrete rounding, and convergence for the two exact representations of C962. |
| argument | [Argument](#argument) | Right and left actions and traces, the fixed source theorem, moving coefficients by the pointwise criterion, local compactness of membership bits, the rank grid and the two half-model comparisons. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Theorem 10.1 and Section 6.3 for every fixed complex group-ring matrix. The [source inspection](../audits/literature/JZ19/Yin_U001.md#jz19-u001) includes the indicated project completion [C2](Yin_C_A0002_v1.md#decision-reviewed-tensor-completion). |
| dependency | [C972](Yin_C_A0972_v1.md#decision-reviewed-pointwise-uniformity) | Fixed rank and moment comparison to the limit implies uniform affine slope comparison. |
| dependency | [C958](Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) | Uniform projected systems, relative inverses and graph input moments for each fixed template. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Rank of a relative inverse template by projection of group-ring equations, preserving the rank grid. |
| dependency | [C962](Yin_C_A0962_v1.md#decision-reviewed-disjoint-comparison) | Matrix trace convention, fixed rank and trace limits and displacement bound for the exact representations. |

### Decision reviewed-uniform-sofic

| Field | Value |
| --- | --- |
| date | 2026-12-20T15:28 |
| status | proved |
| reason | The full and the cofinite-orbit models have the required fixed moments. The fixed complex approximation theorem and the pointwise criterion then control each unrestricted coefficient supremum. The exact rounding assertion requires an independently known rank grid. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | General approximations by free cofinite left actions of countable sofic groups, uniform rank and graph measurements, compactified singular tests, a common local radius and discrete rounding, and convergence for the two exact representations of C962. |
| argument | [Argument](#argument) | Right and left actions and traces, the fixed source theorem, moving coefficients by the pointwise criterion, local compactness of membership bits, the rank grid and the two half-model comparisons. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Theorem 10.1 and Section 6.3 for every fixed complex group-ring matrix. The [source inspection](../audits/literature/JZ19/Yin_U001.md#jz19-u001) includes the indicated project completion [C2](Yin_C_A0002_v1.md#decision-reviewed-tensor-completion). |
| dependency | [C972](Yin_C_A0972_v1.md#decision-reviewed-pointwise-uniformity) | Fixed rank and moment comparison to the limit implies uniform affine slope comparison. |
| dependency | [C958](Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) | Uniform projected systems, relative inverses and graph input moments for each fixed template. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Rank of a relative inverse template by projection of group-ring equations, preserving the rank grid. |
| dependency | [C962](Yin_C_A0962_v1.md#decision-reviewed-disjoint-comparison) | Matrix trace convention, fixed rank and trace limits and displacement bound for the exact representations. |
| review | [R932](../audits/reviews/Yin_R_A0932_v1.md#finding) | All four parts including the primary source statement, normalization, source corrections, finite-word compactness, rounding and the two representation limits. |
