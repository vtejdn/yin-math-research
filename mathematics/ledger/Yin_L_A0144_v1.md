---
author: Yin
---

# Comparing two ways to put a rank on a graph

On 20 December 2026 UTC the main research agent for Yin pursued [S81](../strategies/Yin_S_A0081.md#route) for [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones).
The comparison starts with one input block per geometric edge and one output block per vertex.
A column on an edge transports its input to the two incident vertex spaces.
At each vertex keep the sum of all the incident images, using the two ends of a loop separately.
The quantity to maximize is the sum of retained edge dimensions less the sum of these vertex dimensions.

## The reduced trace

[C981](../claims/Yin_C_A0981_v1.md#decision-reviewed-incidence) and [R939](../audits/reviews/Yin_R_A0939_v1.md#finding) compute the nullity for the reduced trace by this maximum over all edge projections.
The two optimizing families obtained from the kernel and adjoint kernel are respectively the least and greatest.
The delicate case is a tree edge, whose represented letter is the identity.
An independent variation at that edge preserves closed-path traces and therefore the rank of the restricted system.
Restricting to the smallest edge supports containing the kernel makes the first variation give saturation of every incident image in that system.
The second restriction, from the adjoint kernel on the vertices, identifies the largest family.
This avoids any assumption that a maximizing projection is already defined by the edge coefficients.

## The greatest compatible algebraic rank

For an arbitrary ring base the available trials are images of finite systems of homogeneous equations after forgetting some coordinates.
[C982](../claims/Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) and [R940](../audits/reviews/Yin_R_A0940_v1.md#finding) give a greatest rank on every nonempty ring coproduct over such a base when the input Sylvester ranks agree on it.
[The earlier regular-base argument](../claims/Yin_C_A0820_v1.md#statement) used actual projective summands.
The equation dimensions used in C982 agree with [Liu and Zhang, Lemma 4.9](../audits/literature/LZ26/readme.md#yin), located after the proof and its review.
The direct argument for them remains part of that proof.

[C983](../claims/Yin_C_A0983_v1.md#decision-reviewed-graph-maximum) and [R941](../audits/reviews/Yin_R_A0941_v1.md#finding) give the graph formula over arbitrary rings and compatible vertex ranks.
A matrix amplification turns the graph into a coproduct problem.
In particular a common discrete lattice of rank values persists.
The incidence calculation includes general matrices through auxiliary variables, possibly adding one leaf.
The reduction can increase the edge widths.
When both ranks are defined by the same coefficient data, the gap lies in the allowed subspaces on those edges.
[L145](Yin_L_A0145_v1.md) bounds it by conditioning at the two ends of each edge.
