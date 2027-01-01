---
author: Yin
---

# A gap for the two equations selected by any coloring of a cubic cover

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S110](../strategies/Yin_S_A0110.md#next-discriminating-step-and-decision-conditions), I tested on 1 January 2027 UTC the operator version of the angle constraint in [C2170 v2 (2)](Yin_C_A2170_v2.md#unsigned-nash-differential-inequality-and-signed-trinomial-rigidity).
The transformations here are ratios of two matchings, which can move the input type as well as the group coordinate.
The assertion of [C2957 (1)](Yin_C_A2957_v1.md#two-templates) concerns a common group translation on all coordinates.

## Statement

### Two equations

Let \(U,V\) be unitaries on a complex Hilbert space, \(R=I+U+V\) and \(H=R^*R\).
For a unit vector \(\xi\) write
\[
             \epsilon=(\|R\xi\|^2+\|RU\xi\|^2)^{1/2}.
\]
Then
\[
                    \|(I+U+U^2)\xi\|^2\le9\epsilon .                \tag{1}
\]
Suppose in addition that on a coefficient Hilbert space \(\ell^2(\mathcal X)\) the two unitaries permute the coordinates with arbitrary unit phases.
Write \(U_0,V_0\) for the permutations with all phases removed.
If
\[
              \|I+U_0+V_0\|\le3-\delta,\qquad 0<\delta\le1,
\]
then
\[
             H+U^*HU\ge\kappa I,\qquad \kappa=\delta^2/225.          \tag{2}
\]
The same conclusion holds for any ordered choice of two distinct positions out of three.
More precisely, if \(R_*=W_1+W_2+W_3\) is the original sum of three such phase permutations with the indicated gap for its unsigned sum, take \(H=R_*^*R_*\) and \(U=W_i^*W_j\) for \(i\ne j\).
All scalar phases on all three matchings are allowed as well.

### Regular operators

Take a square \(m\)-type cubic biadjacency over a discrete group with a single label of unit modulus times a group element per edge.
Allow parallel edges and use left convolution.
Split the finite bipartite graph into any three perfect matchings.
If the unsigned norm condition holds, (2) applies with each ordered pair of these matchings.
In particular it applies in both orientations to every [template of C2957](Yin_C_A2957_v1.md#two-templates), with the constant depending only on the girth parameter and with no requirement of injectivity.
For \(P=\mathbf1_{[0,\kappa/4]}(H)\),
\[
                       \|PUP\|^2\le 1-\kappa/18.                    \tag{3}
\]
This bound concerns the entire low spectral space, including the kernel.

There is also a consequence without a norm gap.
For the scalar signed trinomial on three distinct elements in a torsion-free group, let \(S\) be the stack of \(R_*\) and \(R_*U\) for any such matching ratio.
With the regular probability trace,
\[
            \tau\mathbf1_{[0,t]}(|S|)\le C\sqrt t
                          \quad(0<t\le1),                           \tag{4}
\]
for an absolute constant.
In particular the stack has no kernel and a uniformly bounded negative logarithmic part.
This estimate also holds whenever the relative element has infinite order, allowing arbitrary unit phases on the three terms.

## Argument

### Approximate eigenvectors

Put \(F=I+U+U^*\).
The identity \(F=R^*(I+U)-V^*R\) gives
\[
          |\langle F\xi,\xi\rangle|\le3\epsilon,\qquad
          |\langle FU\xi,\xi\rangle|\le3\epsilon .
\]
In the second estimate the first term uses \(\|R\xi\|\) and the second uses \(\|RU\xi\|\).
Since \(F^2=F+UF+U^*F\) and \(I+U+U^2=UF\), these bounds give (1).

Suppose \(\epsilon\le1\).
For a primitive cube root \(\omega\) put \(\eta=U\xi-\bar\omega\xi\).
The two choices of root have squared norms summing to \(4+2\Re\langle U\xi,\xi\rangle\ge2\).
Use one with \(\|\eta\|\ge1\).
Then
\[
 \begin{split}
       \|(U-\omega I)\eta\|&\le3\sqrt\epsilon,\\
       \|(V-\bar\omega I)\eta\|
          &\le\|R\eta\|+\|(U-\omega I)\eta\|
                          \le\sqrt2\,\epsilon+3\sqrt\epsilon .
 \end{split}
\]
Indeed the first product is the polynomial in (1), and the sum of the two operators on the left is \(R\).
On taking coordinatewise moduli \(f=|\eta|\), the two norms bound \(\|(U_0-I)f\|,\|(V_0-I)f\|\) from above.
On the other hand
\[
 \begin{split}
       2\delta\|f\|^2
       &\le 6\|f\|^2-2\Re\langle(I+U_0+V_0)f,f\rangle\\
       &=\|(U_0-I)f\|^2+\|(V_0-I)f\|^2
          \le (9+(3+\sqrt2)^2)\epsilon\le30\epsilon.
 \end{split}
\]
Thus \(\epsilon\ge\delta/15\), which also holds for \(\epsilon>1\).
Squaring gives (2).
For the general form multiply the original sum on the left by \(W_i^*\) and order the remaining terms with \(W_i^*W_j\) first.
This does not change \(H\), and the unsigned sum is multiplied on the left by a permutation.

### Applications

In a finite regular bipartite graph of positive degree the edge count gives the neighbor inequality on either side.
A perfect matching exists by the [matching argument in C442](Yin_C_A0442_v1.md#factorizations-and-rank-bounds), and deleting it leaves a regular graph.
Three steps give the required coloring as in [C1947](Yin_C_A1947_v1.md#consequence-for-the-cubic-matrices).
Each matching acts on the regular cover as a phase permutation between the two sides.
The unsigned gap is available for C2957 since every term is positive there, also for the adjoint, using \(\delta=\min(1,\delta_g)\).
No compatibility between a coloring and the construction of the template has been used.

For a unit vector \(\xi\) in the range of \(P\), (2) gives
\[
          3\kappa/4\le\langle H U\xi,U\xi\rangle
                       \le\kappa/4+9\|(I-P)U\xi\|^2
\]
since \(H\le9I\).
This gives (3).

For (4), the relative unitary is a phase times an infinite-order element.
Its regular spectral distribution is normalized circle measure by the [cyclic group Fourier representation](Yin_C_A0552_v1.md#intersections-and-countable-groups) and right cosets.
On the range of \(\mathbf1_{[0,t]}(|S|)\), each unit vector has \(\epsilon\le t\).
By (1) this space has zero intersection with the spectral space of \(|I+U+U^2|\) above \(3\sqrt t\).
The trace of the first projection is therefore at most the circle mass of \(|1+z+z^2|\le3\sqrt t\), by restricting the complementary projection of the second space and taking polar decomposition.
The two roots are simple and at distance \(\sqrt3\), so at least one root distance is at least \(\sqrt3/2\) and the other is at most \(2\sqrt3\sqrt t\) on this set.
The circle mass is \(O(\sqrt t)\).
This proves (4), and integration against \(dt/t\) gives the logarithmic assertion.

## Current assessment

[Selected decision](#decision-reviewed-matching-gap)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T22:15 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The relative matching stack for any two positions, inverse norm bound from the unsigned gap, angle on the entire low space, and the spectral estimate for the scalar stack. |
| argument | [Argument](#argument) | Compressing the real part against a vector and its image, extracting a cube root phase, taking moduli, coloring the regular bipartite graph and applying the cyclic distribution. |
| dependency | [C442](Yin_C_A0442_v1.md#decision-reviewed-rectangles) | Matching from the neighbor inequality. |
| support | [C1947](Yin_C_A1947_v1.md#decision-reviewed-one-output) | Successive perfect matchings on a regular bipartite graph. |
| dependency | [C2957](Yin_C_A2957_v1.md#decision-reviewed-cubic-gaps) | Unsigned norm gap for the two cubic templates and their adjoints. |
| dependency | [C552](Yin_C_A0552_v1.md#decision-reviewed-abelian-characters) | Fourier representation on the infinite cyclic subgroup. |
| support | [C2170 v2](Yin_C_A2170_v2.md#decision-reviewed-markov-wreath-profiles) | Comparison with the scalar constraint on the three angles. |

### Decision reviewed-matching-gap

| Field | Value |
| --- | --- |
| date | 2027-01-01T22:19 |
| status | proved |
| reason | Two small residuals force a vector on which the two phases are nearly the two primitive cube roots. Taking moduli contradicts the unsigned gap. Every matching ratio in both cubic families therefore has a uniform angle bound on the full low space. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The relative matching stack for any two positions, inverse norm bound from the unsigned gap, angle on the entire low space, and the spectral estimate for the scalar stack. |
| argument | [Argument](#argument) | Compressing the real part against a vector and its image, extracting a cube root phase, taking moduli, coloring the regular bipartite graph and applying the cyclic distribution. |
| dependency | [C442](Yin_C_A0442_v1.md#decision-reviewed-rectangles) | Matching from the neighbor inequality. |
| support | [C1947](Yin_C_A1947_v1.md#decision-reviewed-one-output) | Successive perfect matchings on a regular bipartite graph. |
| dependency | [C2957](Yin_C_A2957_v1.md#decision-reviewed-cubic-gaps) | Unsigned norm gap for the two cubic templates and their adjoints. |
| dependency | [C552](Yin_C_A0552_v1.md#decision-reviewed-abelian-characters) | Fourier representation on the infinite cyclic subgroup. |
| support | [C2170 v2](Yin_C_A2170_v2.md#decision-reviewed-markov-wreath-profiles) | Comparison with the scalar constraint on the three angles. |
| review | [R2961](../audits/reviews/Yin_R_A2961_v1.md#finding) | Independent review of the inequalities, phase permutations, coloring and coefficient conventions, compression including the kernel and scalar stack estimate. |
