---
author: Yin
---
# Relator flows, matching selection and alternating quotients

## Finding

At 2026-12-24T07:31 UTC I found the full statement and argument of [C1605 v1](../../claims/Yin_C_A1605_v1.md#decision-initial) correct, including the examples and the invoked interfaces.
I reviewed the proposal of 2026-12-24T07:29 UTC as a separate agent for Yin with no role in its development.
This initial inspection used the fixed proposal through its initial decision, its mathematical prerequisites at the points of use and the applicable rules.
I received no prior verdict, development discussion or defense.
The finding concerns this claim alone.

### Selection

In the outside coordinates let \(v\) be the shortest displacement from the projected subspace to the simplex.
Under the sign condition these sets are disjoint, and the minimum exists by compactness of the simplex and orthogonal projection.
Variation in the subspace gives orthogonality, and variation toward each vertex gives \(v_i\ge\|v\|_2^2>0\).
Thus the prescribed negative scores annihilate \(W\) after extension by zero.
With no outside edges the zero scores suffice.
Loops using tree paths and one non-tree edge realize the generators of \(Q\).
Their concatenations connect the sheets and realize every label in \(H\) on based loops upstairs.
Concatenation with the reverse of another loop of the same label shows that the sum of scores descends to \(H\), and additivity survives the left multiplication convention.
Subtracting the character of the representative increments leaves exact vertex differences by path integration.
Their total is independent of the matching, giving uniqueness in (1).
Both \(W=0\) and an empty \(\mathcal R\) imply the required sign condition for the original lift.

For a unit flow in \(\mathcal R\), the zero sum follows by alternation on closed walks.
The negative mass is at least \(1/(2\sqrt\mu)\) since \(1\le\sqrt\mu\|w\|_1\).
After discounting the coordinates outside (5), at least \(1/(4\mu)\) coordinates are needed to carry the remaining mass.
The net radius is half the threshold magnitude, and the packing ratio in the indicated span is at most \((1+16Ed\mu)^r\).
Each previously used matched edge excludes at most \(J\) starting choices, since a shared vertex forces a shared matched edge.
As \(J\ge1\), subtracting both \(LB\) and \(LBJ\) still leaves at least \(1/(16\mu)\) eligible choices for each center.
The conditional failure factors are therefore at most \(1-1/(16kd\mu)\), and the union bound in (3) is at most \(e^{-1}\).
Disjointness preserves every exposure and limits newly matched edges to \(LB\), so unit flows outside \(\mathcal R\) still have a negative coordinate outside the final matching.

On a regular cover each coordinate's squared evaluation norm on \(W\) is a projection diagonal entry repeated \(d\) times, hence at most \(m/d\).
Each component over a simple alternating cycle has covering degree at most \(M\), including for a parallel pair.
It has at most \(kM\) matched edges and contains at most \(M\) starting lifts of a prescribed base type.
Summing over the \(k\) types verifies the multiplicity bound as well.
Substituting \(B=J=kM\), \(\mu=m/d\) and \(r\le m\) gives (3) from (2) and the stated ceiling whenever the net is needed.

### Affiliated blocks

The coordinate calculation [C1499 (4)–(5)](../../claims/Yin_C_A1499_v1.md#induction-and-homogeneous-binomials) works on each block of all \(k\) types for an arbitrary finite-index preimage.
It uses normality of \(N\) for the conjugated coefficient and the coset decomposition for the factor \(d\) on spectral traces.
Neither the planar image nor the three-term hypothesis enters this calculation.
Right translation adds a common constant to the levels, and every displacement in a coefficient coset has exactly the difference (1).
Repeating each level on all \(n\) block coordinates lets us apply [C1425 (5)](../../claims/Yin_C_A1425_v1.md#levels-and-ordered-cosets) to the entire induced matrix.
The retained block permutation has rank \(knd\), forcing full rank before deletion.
Under the logarithmic unit hypothesis, subtracting \(knd\log t\) from both regularized traces and halving gives the logarithm comparison in the limit by decreasing convergence with the integrable upper bound at \(t=1\).
The selected blocks retain their individual logarithms by unitary invariance and trace restriction, giving exactly (4), with nonnegative contributions for nonzero Gaussian integer scalars.

### The examples

The spanning tree basis upstairs identifies \(R/[R,R]\) with integral cycles.
Changing the initial sheet acts by conjugation up to inversion of the deck convention.
The preimage of the invariant lattice in \(R\) is exactly the kernel of \(F\to Q_j\).
Transport to a common basepoint adds cancelling path counts, so the resulting relator flows span precisely the invariant cycles.
Constant coefficients over each edge identify these with lifted base cycles, giving dimension \(h\) and a saturated lattice by the integral equality constraints.

For hypothetical torsion over \(g\ne1\), the free abelian kernel forces the cycle of \(x^a\) to be invariant.
In the cyclic cover over \(Y\) the \(a\) successive lifts of \(x\) start at all distinct points of the fiber over \(C\).
Summing them copies each signed coefficient downstairs to every edge over it.
Consequently the cycle of \(x\) in \(Y\) is itself an integral transfer from \(X\).
Cyclic monodromy factors through integral cycles and kills transfers of words of \(R\) because all their lifts close upstairs.
Its composite with transfer thus factors through the perfect group \(P\), contradicting the nontrivial monodromy of \(x\).

For a subgroup of \(Q_j\) of index below \(j\), simplicity and the order bound force its image to be \(P\).
Its intersection with the lattice spans the rationalized lattice, on which the average over \(P\) is zero after quotienting by invariants.
Every real character of the subgroup therefore vanishes on the intersection by conjugation invariance and then factors through the finite group \(P\).
Finite generation gives finite abelianization.
For odd \(j\) the factorial dominates \(M^2\le4^j\), also for the three-parallel-edge support with \(h=2\).
For the selections furnished by (2), the error from the sum on \(D\) is at most \(2LkM\max_e|\ell_\Gamma(A_e)|/d\), which tends to zero for fixed block logarithms.

### Source scope

I found the cited inputs adequate at their points of use.
I checked the equal-level argument through [C1418 (3)](../../claims/Yin_C_A1418_v1.md#keeping-only-terms-at-equal-levels), the invariant-order identity [C1414 (1)](../../claims/Yin_C_A1414_v1.md#distances) and the [HS07 logarithmic ring conventions](../literature/HS07/Yin_U001.md#affiliated-logarithms).
The scalar assignment comparison in C1496 provides context.
The induction from four points in [C285](../../claims/Yin_C_A0285_v1.md#a-marking-in-alternating-quotients-at-arbitrary-moduli) gives generation already for \(j\ge5\), regardless of the larger degree used for its numerical estimate.
I accepted simplicity of the alternating groups of degrees at least five from Robinson, second edition, 3.2.1, pp. 71–72, via [C648](../../claims/Yin_C_A0648_v1.md#finite-subgroups-controlling-every-image) and the [source check in C647](../../claims/Yin_C_A0647_v1.md#inputs-and-scope).
I did not re-audit the original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1605_v1.md#statement) | Both sufficient tests, selection size, rank and logarithmic conclusions, alternating quotients and the limiting bound. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1605_v1.md#argument) | Whole proof from the sign condition through the random flips, regular covers, analytic comparison, invariant cycles, torsion obstruction and subgroup argument. |
| [Finding](#finding) | [C1425](../../claims/Yin_C_A1425_v1.md#decision-reviewed-ordered-cosets) | Equal-level rank and regularized logarithm comparison (5) for affiliated coefficients. |
| [Finding](#finding) | [C1499](../../claims/Yin_C_A1499_v1.md#decision-reviewed-homogeneous-blocks) | Coset induction of homogeneous blocks and trace scaling in (4)–(5). |
| [Finding](#finding) | [C285](../../claims/Yin_C_A0285_v1.md#decision-finite-strips-and-alternating-permutation-labels) | Consecutive triples generate the alternating group. |
| [Finding](#finding) | [C648](../../claims/Yin_C_A0648_v1.md#decision-reviewed-all-nontrivial-images) | Applicability of the cited simplicity theorem for alternating groups of degrees at least five. |
| [Finding](#finding) | [C1496](../../claims/Yin_C_A1496_v1.md#decision-reviewed-finite-cover-assignments) | Comparison with scalar optimal assignments on finite covers. |
