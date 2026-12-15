---
author: Yin
---
# Central-extension cocycle permanence over sofic quotients and the hyperlinear or linear-sofic boundary

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0007_v4](../tasks/Yin_T_A0007_v4.md#contract) | Determine whether Lück's determinant bound \(D(G)\) holds or fails on explicit hyperlinear nonsofic central extensions with finite or locally finite abelian center over residually finite or sofic quotients—in particular [C467](../claims/Yin_C_A0467_v1.md#statement) and Burton–Juschenko's \(S\)-arithmetic and rational Jacobi quotients ([BJ26/Yin_U001](../audits/literature/BJ26/Yin_U001.md#bj26-u001))—and locate \(D(G)\) along the hyperlinear, linearly sofic, and weakly sofic hierarchy. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Compare covolumes in different finite models of the dyadic central extension and test exact invariance on its kernel. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_A0018](Yin_S_A0018.md#route) | Separated from S_A0018 so that central-extension Haar-Galois cocycle permanence over residually finite or sofic quotients (including the hyperlinear non-sofic group BJ26 and Deligne central extensions) and intermediate linear or weak soficity interpolation are managed independently of positive-characteristic modular-defect base groups and non-co-hyperlinear IRS derandomization. |

## Current question and mechanism

Does a central extension by a locally finite abelian group preserve the integral determinant bound over a residually finite quotient?
The [group \(P\) of C467](../claims/Yin_C_A0467_v1.md#decision-reviewed-explicit-extension) is hyperlinear and nonsofic and has such a quotient.
It is also a split extension of a locally embeddable Kazhdan group by a free group of rank two.
The determinant bound holds on the Kazhdan subgroup.
Either permanence result would yield an explicit second witness to failure of the original converse in A0007.

## Verified inputs and current obstructions

The group in C467 combines the algebra of [Bur26](../literature/pdf/Bur26.pdf#page=2) with the action criterion of [BJ26/Yin_U001](../audits/literature/BJ26/Yin_U001.md#bj26-u001).
Burton and Juschenko also study quotients of the \((1,3,3,1)\)-block groups over \(\mathbb Z[1/\ell]\) for primes \(\ell\) and the rational Jacobi groups of symplectic rank at least five.
Finite central extensions of \(\operatorname{SL}_n(\mathbb Z)\) for \(n\ge2\) are residually finite.
For \(n\ge3\) this uses the integral homology comparison in [CF26, Proposition 4.1](../audits/literature/CF26/Yin_U001.md#which-twists-and-which-covers) and perfectness.
For \(n=2\) the preimage of a finite-index free subgroup is a direct product with the finite kernel.
The [full average over conjugate monomial models](../claims/Yin_C_A0467_v1.md#what-the-full-average-does-to-the-trace) cannot converge to the regular trace of a nonsofic group.
A selected family can have the correct trace while a fixed lifted matrix has normalized logarithms tending to negative infinity.
These model logarithms give no violation on the limiting group.

## Next discriminating steps and decision conditions

By [C470](../claims/Yin_C_A0470_v1.md#decision-reviewed-central-projection) the single central projection \(p=(1-j)/2\) for the dyadic involution \(j\) suffices.
Use the normalized trace on this summand in every matrix size.
The [finite-ball formula in C481](../claims/Yin_C_A0481_v1.md#decision-reviewed-finite-ball-test) reduces the sign test to positive regularized compressions over the Kazhdan subgroup.
It suffices to control the difference of the two edge terms and three copies of the vertex term, allowing the stated multiple of the pencil nullity.
For injective inputs the logarithmic difference decreases to the desired value.
For general inputs keep the kernel term, since finite compressions can all be injective even when the limit is singular.
Test whether an arithmetic inequality on the shared images over the subgroup survives this subtraction.
The [finite-cover obstruction](../claims/Yin_C_A0470_v1.md#selection-on-finite-covers) rules out selecting whole coefficients by the indicated translations even for one invertible input.
A different averaging argument must control cancellation inside a coefficient and the kernel contribution separately.
If a negative witness appears, distinguish a finite negative value from a divergence in [A0006](../tasks/Yin_T_A0006_v2.md#contract).
Keep the comparison with linear and weak soficity secondary until it furnishes an estimate on this summand.

## Scope after the determinant converse

The [decision on A0007 v1](../tasks/Yin_T_A0007_v1.md#decision-determinant-converse-fails) completes the original converse objective by [C495](../claims/Yin_C_A0495_v1.md#decision-reviewed-determinant-separation).
The nonsofic quotient was selected from finite presentations.
The proof does not identify it with the particular central extension studied here.
The [upgraded contract](../tasks/Yin_T_A0007_v4.md#contract) retains this route to test \(D(G)\) directly on explicit hyperlinear nonsofic extensions.

On 15 December 2026 the [incidence quotient test](Yin_S_A0033.md#current-question-or-precise-target) led to a constraint on maps into these examples.
The [factorization in C643](../claims/Yin_C_A0643_v1.md#decision-reviewed-central-lift) concerns maps from a group with zero rational second cohomology.
For those sources the map to a central quotient of a group satisfying the bound already factors through a group satisfying it.
The [common line calculation](../claims/Yin_C_A0644_v1.md#decision-reviewed-common-lines) applies to both rational covers and the group of C467.
A direct calculation on the target would have to see a relation outside this class of source maps or give a positive estimate.

## Heights on the normal subgroup

On 15 December 2026 the [height problem](Yin_S_A0041.md#current-question) gave a test of the subtraction in [the earlier finite-ball formula](../claims/Yin_C_A0481_v1.md#statement).
The two generators must preserve one choice of heights on the same subspaces.
The [comparison on the tree](../claims/Yin_C_A0677_v1.md#the-comparison-on-the-tree) uses conditional increments at a single site.
The [second logarithmic estimate](../claims/Yin_C_A0677_v1.md#the-two-conditional-bounds) retains the dimension of the kernel of the full operator.
The subgroup to which the heights apply is the complete kernel of the free quotient, including the dyadic central torsion.

Separate the shear and linear parts of the action in finite models.
A common invariant height on the actual subspaces would give a positive answer for this particular extension.
Approximation of each generator using its own sequence of models would leave the simultaneous invariance condition unresolved.
