---
author: Yin
---

# Heights and the determinant bound after adjoining a free generator

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0007_v4](../tasks/Yin_T_A0007_v4.md#contract) | Decide the determinant bound on free products of hyperlinear groups with the bound, and test amalgamation when an edge is invisible in all sofic quotients. |
| [Yin_T_A0008_v2](../tasks/Yin_T_A0008_v2.md#contract) | Compare a height on one group with a height after free extension, using cyclic wreath products or direct powers when necessary. |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Track the size of a possible logarithmic loss on free sums at fixed integral complexity, including the contribution from the kernel. |

## Route

| Field | Value |
| --- | --- |
| parent | [Yin_S_A0034](Yin_S_A0034.md#route) |
| disposition | active |
| priority | Second-priority discriminating route for A0007 and A0008; decide whether D(Gamma) implies D(Gamma * Z) by testing whether every D-positive group admits a height capturing the remaining binary-entropy gap n H(rho)/2 of C692 beyond the proved scalar determinant minimum of C731. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Free sums in S34](Yin_S_A0034.md#next-step-and-decision-conditions) | On 15 December 2026 the variational problem led to an exact infimum over one matrix and then an inequality entirely on the coefficient group. This branch carries the questions of permanence. |
| feedback | [S41](Yin_S_A0041.md#next-step-and-decision-conditions) | The same height has to pass all tests, including all changes of the real metric on the coordinates. |
| feedback | [S37](Yin_S_A0037.md#compatible-ranks-from-one-determinant-bound) | A cyclic wreath product can retain more information than the initial group, so record the level of every bound. |

## Question and criterion

Does \(D(G)\) imply \(D(G*\mathbb Z)\)?
For the negative direction in A0007 it would suffice to find a hyperlinear \(G\) with \(D(G)\) failing this implication.
The free product is then hyperlinear by [C647](../claims/Yin_C_A0647_v1.md#embeddings-for-amalgamated-products), restricting each finite list to countable factors.
For the positive direction this implication would only settle a permanence question.

The [infimum in C691 (5)](../claims/Yin_C_A0691_v1.md#positive-summands) gives the traced logarithm of a sum of two positive elements free over a finite-dimensional algebra.
For a common kernel one must regularize before taking the infimum.
The [one-sided regularization in C693](../claims/Yin_C_A0693_v1.md#the-contribution-of-a-regularized-row) leaves precisely the kernel contribution.
For nontrivial \(G_1,G_2\) it yields
\[
           D(G_1*G_2)\quad\Longleftrightarrow\quad
                    D(G_1*\mathbb Z)\ \text{and}\ D(G_2*\mathbb Z).
\]
The right side is a test on the individual groups.
For each one there must be a [height](../claims/Yin_C_A0676_v1.md#statement) satisfying
\[
       2h(P)+\operatorname{tr}_P\log(PBP|_P)
                    \ \ge\ \rho\log\det B+\tfrac n2 H(\rho)
\]
for every real positive definite \(B\) and every \(P\) on \(n\) coordinates satisfying [the scalar subspace inequalities of C692 (2)](../claims/Yin_C_A0692_v1.md#statement).
Here \(\rho=\operatorname{tr}(P)/n\) and \(H\) is binary entropy in natural logarithms.
The [reviews of the free sum](../audits/reviews/Yin_R_A0642_v1.md#finding), [entropy estimate](../audits/reviews/Yin_R_A0643_v1.md#finding) and [equivalence](../audits/reviews/Yin_R_A0644_v1.md#finding) cover the successive steps including singular inputs.

## Scalar minima and the cost of a path

The scalar determinant term in the entropy criterion is now available from [C731 (14)–(15)](../claims/Yin_C_A0731_v1.md#the-loss-in-the-entropy-test) under the sign on one group.
The remaining gap is \(nH(\rho)/2\).
A matrix logarithm estimate survives this gap.
For a stack of integral rows from \(r\) distinct factors satisfying the determinant bound, [C736 (2)](../claims/Yin_C_A0736_v1.md#stacking-rows-from-several-factors) gives a loss of at most \((r-1)\log(r/(r-1))/2\) per unit of rank for \(r\ge2\).
The common scalar flag is what allows one to sum the estimates before using the rank of the stack.
With a single shared coordinate, the unreviewed [finite-factor metric draft](../drafts/Yin_D_A0112.md#one-shared-coordinate-with-no-loss) removes that loss completely when one factor is finite (or satisfies \(D(G_1*\mathbb Z)\) in [the asymmetric free-compression corollary](../drafts/Yin_D_A0113.md#further-consequences-of-the-diagonal-estimate)) and only \(D(G_2)\) is assumed on the second factor, while refuting [a stronger one-sided difference-metric inequality](../drafts/Yin_D_A0112.md#a-stronger-one-sided-estimate-that-fails) and retaining [an unverified rescaled boundary-metric attainment argument](../drafts/Yin_D_A0113.md#a-comparison-for-two-different-projections).

For an arbitrary integral matrix on a free product, repeat its self-adjoint block along a triangular system whose kernel dimension is independent of the number of copies.
One can then eliminate the variables for the individual syllables with bounded total loss at fixed input.
After division by the number of copies, only the cost of the new columns remains.
Thus for a given finite list of words the lower bound is linear in the matrix size even for arbitrarily large integer coefficients.
On the graphs with detected amenable edges from C695 one can use the same path models, with only \(D(V)\) required at the vertices.
Each edge costs three letters in the [bound (1)](../claims/Yin_C_A0736_v1.md#decision-reviewed-path-bound), including when the labels on individual columns all differ.
The [independent review](../audits/reviews/Yin_R_A0687_v1.md#finding) checks this use of the models and the consequences for complex ranks and algebraic coefficients.
The resulting bound still depends on the paths in the decomposition.
A uniform lower bound at fixed word complexity across arbitrary markings would need to control that dependence.

## Tests for the next step

Under \(D(G)\) there is a compact convex set of heights.
Seek a finite incompatibility of the additional lower bounds with its defining upper bounds.
The [diagonal estimate](../claims/Yin_C_A0692_v1.md#statement) gives a first test with a single integral matrix.
It requires a positive cost depending on the diagonal traces of its kernel and image.
For a positive result try first to recover the coordinate exchange argument with group entries and larger matrices over the same group.
One must rule out a large kernel of the compressed exchange or account for that kernel in the inequality.
A free unitary in a larger algebra alone would repeat the missing hypothesis.

For a graph of groups [C695](../claims/Yin_C_A0695_v1.md#decision-reviewed-amenable-edges) transfers the free extension bound at each vertex when every edge is amenable and injects into the sofic quotient at each end.
Here the quotient is by the intersection of kernels of all maps to sofic groups.
The [independent review](../audits/reviews/Yin_R_A0646_v1.md#finding) also covers the resulting normal closure formula for the intersection on the whole group.
Test the missing case first at the central involution of the [family in S43](Yin_S_A0043.md#the-central-line).
Ordinary permutation models cannot separate this involution, but the effective simultaneous tests include wreath products over the actual groups.
Try to retain the edge using homomorphisms from the graph group into such products, with a proof of local separation on every reduced word.
A result under bounds at several successive wreath products still leaves open whether the bound on one group suffices.
The unreviewed [cyclic-wreath and tree-action draft](../drafts/Yin_D_A0115.md#statement) carries out this local-embedding transfer across locally finite tree edges and constructs [finitely presented doubles and HNN extensions over undetected nonabelian free or finite \(p\)-group edges](../drafts/Yin_D_A0115.md#finitely-presented-groups-with-a-nonabelian-free-edge), while proving [a finite-conjugacy-class torsion obstruction](../drafts/Yin_D_A0115.md#finite-conjugacy-classes-and-the-dyadic-extension) showing that cyclic-wreath local embeddings from torsion-free starting groups cannot retain the central involution of C467.
