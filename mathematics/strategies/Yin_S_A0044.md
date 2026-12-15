---
author: Yin
---

# Functions of a cyclic group element in an ambient rank closure

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0003_v3](../tasks/Yin_T_A0003_v3.md#contract) | Compare regular expressions and rank limits supported on a subgroup. Distinguish expressions in the starting group from expressions in an amalgam of copies. |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Construct a single divergent integral matrix from failure of descent to the rational function field, separately in the two classes. |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Identify the role of constant trace and the remaining obstruction to integrality when testing cyclic subgroups of a torsion-free group. |

## Route

| Field | Value |
| --- | --- |
| parent | [Yin_S_A0013](Yin_S_A0013.md#route) |
| disposition | active |
| priority | Seek a cost bound for restricting many powers of one measurable function to intervals in a long finite orbit. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Cyclic traces in S13](Yin_S_A0013.md#divergence-from-a-nonconstant-cyclic-trace) | On 15 December 2026 a single trace obstruction gave a harmonic lower bound for small singular counts. This branch tests elements that produce no such coefficient. |
| feedback | [S39](Yin_S_A0039.md#absolute-phases-and-individual-divergence) | The orbit construction must retain enough positive singular mass to pay for the interval selection. |
| feedback | [S25](Yin_S_A0025.md#trace-loss-for-layered-matrices) | Both the number of copies of an input and the trace of the corner in which it is evaluated count toward this comparison. |

## Question and criterion

Let \(h\) have infinite order in a discrete group \(G\).
Under individual determinant class throughout all groups, must every measurable function of \(h\) in the complex rank closure of \(\mathbb CG\) belong to \(\mathbb C(h)\)?
Ask the same question for torsion-free groups under individual determinant class on that class.
The [conclusions of C694](../claims/Yin_C_A0694_v1.md#consequences-for-complete-deletion) exclude all nonconstant characteristic functions, so the intersection is a field.
They leave open what functions can generate it.
[C548](../claims/Yin_C_A0548_v1.md#statement) gives descent for certain actions with almost invariant vectors.
Test the remaining groups without assuming those actions.

## Two steps

1. Obtain exact regular expressions after passage to an amalgam.
   A positive gap for traces of nonzero projections over the subgroup intersection can be much weaker than a common denominator for the whole group.
   Test whether it forces recovery by finitely many copies, including for subgroup expectations.
   This would let repeated occurrences of a rank limit use the very same expression.
2. On the cyclic orbit of length \(q\), multiplication by a function in the Fourier representation acts by its values at all \(q\)-th roots of one Haar variable.
   Check exact independence of \(X^a f(X)^b\) on this grid.
   For a nonrational function, the [comparison between periods](../claims/Yin_C_A0548_v1.md#passing-between-periods) supplies the case of two consecutive powers of \(f\) along a subsequence.
   Short polynomial filters on the \(X\)-coordinate can give approximate relations without creating an exact kernel.
   To go beyond a prescribed smoothness assumption one must retain a positive fraction of the singular values and bound every cost of evaluating larger powers and addressing their coefficient intervals.

A proof for algebraic functions alone would leave the transcendental case.
A construction under failure of torsion-free strong Atiyah must retain that hypothesis wherever it supplies a projection of trace one half.
Even complete descent on the cyclic subgroup would leave open how to recover a kernel projection over the original group in the deletion problem.

## Algebraic functions and local approximation

[C698](../claims/Yin_C_A0698_v1.md#decision-reviewed-cyclic-algebraic-functions) and [R649](../audits/reviews/Yin_R_A0649_v1.md#finding) give relative algebraic closure of \(\mathbb C(h)\) in the cyclic intersection under individual determinant class for all groups.
With the assumption of determinant class only on torsion-free groups the argument also assumes that complex strong Atiyah fails in that class.
The measurable selection of an algebraic branch can vary from point to point.
One specializes a single approximation, the polynomial, and just two rank inequalities before repairing the branch on a small exceptional set.
The [cost comparison](../claims/Yin_C_A0698_v1.md#cost-of-a-single-approximation-in-rank) is uniform in the period for this one expression.

For the rank closure over the algebraic numbers the same proof excludes nonrational functions agreeing locally on a set of positive measure with a holomorphic function.
In the class allowing torsion a smooth function of the angle suffices.
The analytic condition pays for the length of the list used to select positions.
For an arbitrary measurable function the polynomial approximation may be too slow to pay that cost.
Test larger rectangles of monomials with a growing degree in the function as well as in the circle coordinate.

## Exact expressions in an amalgam of three copies

For \(H\le G\) use the amalgam \(\Gamma_\infty\) of countably many copies of \(G\) over \(H\).
Suppose nonzero matrix projections over \(E_{\mathbb C}(\Gamma_\infty)\cap U_H\) have trace at least \(\gamma>0\).
If \(D\) is a projection in the regular closure approximating an \(H\)-supported projection in the rank closure within rank distance \(\gamma/3\), then the join of the three pairwise meets of its three copies is the exact projection.
For a graph one can allow the same bound on the rank distance of the operators.
The [formula in C699](../claims/Yin_C_A0699_v1.md#decision-reviewed-three-copies) and [R650](../audits/reviews/Yin_R_A0650_v1.md#finding) also give finite recovery of the support of the expectation of any regular projection.
The number of copies for this second question can be arbitrarily large.

For infinite cyclic \(H\), the spectral hypothesis [C694 (8)](../claims/Yin_C_A0694_v1.md#statement) gives \(\gamma=1\) without the half projection.
Thus in testing many powers one can use one fixed regular expression after adjoining two copies.
This removes the error from repeated rank approximation.
It leaves the cost of selecting the coefficient intervals, and the distinction between the larger group and the original one for A0003.
