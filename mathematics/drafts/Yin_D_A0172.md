---
author: Yin
---

# Positive centers and a free circular test for simultaneous similarity

On 20 December 2026 UTC the main agent for Yin explored [S60](../strategies/Yin_S_A0060.md#route) for [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones) after the [common corner criterion](../claims/Yin_C_A0868_v1.md#a-group-criterion).

## Center of a group orbit

For an amenable group of affiliated units bounded in measure, apply [the relative resolvent equation](../claims/Yin_C_A0872_v1.md#statement) to \(A_g=g^*g\) with a right invariant mean.
It produces an invariant positive affiliated unit.
The same criterion applies to the Boolean group of signs of any one joint spectral measure, with no moment bound.

For an arbitrary group already unitarized by \(P>0\), use \(U_g=P g P^{-1}\) and \(\Phi\) the trace-preserving expectation onto the commutant of all \(U_g\).
There should be a unique positive affiliated metric \(H\) fixed under all congruences by the group and satisfying
\[
                 I/2\ \in\ \overline{\operatorname{conv}}^{L^2}
                      \{R_H(g^*g):g\in\Gamma\}.
\]
Write \(H=P B P\), with \(B\) affiliated with the commutant.
In the coordinates changed by \(P^{-1}\) the condition is
\(\Phi(R_B(P^{-2}))=I/2\), by the least norm argument on a unitary orbit.
Solve this conditional equation by the same clipped iteration and comparison as for C872, testing all trace inequalities in the commutant.
Equivalently use a mean on the unitary image averaging every bounded conjugation to \(\Phi\), and the same iteration which then stays in the commutant.
Select this mean simultaneously on finite lists by applying the Hilbert averaging argument on a finite direct sum and compactness of the space of means.
Alternatively, the orbit condition alone for an invariant \(H\) supplies a mean with \(H\) as its center on the original orbit.
It implies that \(H\) is intrinsic to the generated von Neumann algebra, even if unitarizability is first seen in a larger algebra.
The two tail estimates give tight metrics and inverse metrics for an increasing union of unitarizable subgroups bounded in measure.
Take a mean along the directed set of those metrics, invariant under eventual equality of the inputs, and obtain a fixed point for the union.

## Uniform compressions from finite tests

If the projection and norm bounds of C868 are uniform on finite lists, use the tracial ultrapower for each countable subgroup to obtain an actual common large projection for a given tolerance in the ultrapower.
Tests for unbounded entries pass by fixed truncation in rank and lower semicontinuity of the integral of the square.
Use the intrinsic center to descend the unitarizer, then the directed-union observation.
The same ultraproduct argument should give the following quantitative test.

For any finite list of \(g_i\) and a probability vector \(\lambda\), set \(D=\sum_i\sqrt{\lambda_i}\,c_i\otimes g_i\) with a free circular family of variance one.
Unitarizability implies boundedness in measure of this entire collection since the corresponding sums with unitary coefficients have norm at most two by creation and annihilation.
For the converse, first cut all entries of a fixed finite list on one very large projection.
The free sums of the compressed entries have no larger upper tails.
For bounded entries maximize \((\sigma\otimes\tau)\log(I+tD^*D)\) over the compact simplex, \(t>0\).
At a maximizer perturb toward the \(i\)-th vertex using \(\sqrt{1-s}D+\sqrt{s}\,c\otimes g_i\) with \(c\) a fresh free circular element.
The first derivative in \(s\) at zero is
\[
       -\tau(I-Y)+t\tau(Yg_i^*Xg_i),\qquad
       X=(\sigma\otimes{\rm id})((I+tDD^*)^{-1}),\quad
       Y=(\sigma\otimes{\rm id})((I+tD^*D)^{-1}).
\]
The two nonzero quadratic terms involve \(c,c^*\) in opposite orders, so the two conditional expectations appear.
The derivative is nonpositive simultaneously for all \(i\) at the same maximizer.
Uniform tightness makes \(\tau(I-X)=\tau(I-Y)\) uniformly small at small \(t\), and cutting both at \(1/2\) gives the same large compression with a uniform tracial \(L^2\) bound.
This test should be intrinsic to the marked tracial law, including in the case of noncommuting spectral signs.

## Further checks

For individual group elements alone, try an invariant center under arbitrary congruences.
For a group of boundedly invertible elements, clip the orbit at \([1/m,m]\) and take a center minimizing the maximal logarithmic determinant divergence
\(\tau\log((A+H)/2)-(\tau\log A+\tau\log H)/2\).
A center should satisfy the relative resolvent equation for some mean on the clipped family.
It then has uniform tails in both directions.
For a fixed boundedly invertible \(g\), clipping before and after congruence costs vanishing rank and the two results are comparable by a constant depending on \(g\) alone, using the order preserving function \((x+1/m)/(1+x/m)\).
This may give vanishing divergence discrepancy, hence asymptotic invariance by strict convexity in measure.
An average by (1) of C872 along the centers would then give exact invariance.
The comparison for an unbounded \(g\) under no fixed moment assumption remains to be justified.
