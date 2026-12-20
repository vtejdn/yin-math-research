---
author: Yin
---

# Which restrictions on the two kernels use the regular representation?

On 20 December 2026 UTC the main research agent for Yin developed [S64](../strategies/Yin_S_A0064.md#route) for the corresponding question of [A0004](../tasks/Yin_T_A0004_v2.md#contract) under Yin's authority to use a substantial lead from A0009.
The [first derivative of a smallest fractional matrix](../claims/Yin_C_A0892_v1.md#decision-reviewed-minimal-fractional-matrix) also has its stated singular law and bounded scaling in faithful nonregular examples.
We therefore tested all the right translates of the same regular kernel, retaining the group-ring equations that its rows satisfy.
The independent checks of [C910](../claims/Yin_C_A0910_v1.md#decision-reviewed-finite-rows) and [C912](../claims/Yin_C_A0912_v1.md#decision-reviewed-translate-bounds) cover the two steps below.

## Finite support solutions

For a matrix of least sum of sizes with noninteger regular rank, write \(n\) for the common size and \(P\) for one kernel.
An annihilating row of length \(n\ge2\) has rank one.
The closed span of all its finitely supported solutions has integer dimension by the successive addition of columns.
The smallest-matrix condition keeps its intersection with \(P\) zero even after closure.
Its dimension is therefore at most \(n-2\).
Testing the diagonal of that closed span on every finite set \(F\) forces
\[
                               |SF|\ge 2|F|
\]
for the support \(S\) of **every** nonzero row annihilating \(P\).
The same argument gives the additional unit of codimension for matrices with more rows.

This works for any discrete group under the least-size hypothesis.
In particular a triple of labels must give two free generators after moving any one of the three to the identity.
An arbitrary support that expands by two need not supply an annihilating row.
The estimate is a restriction on the entire collection of possible equations.
It leaves open the smallest size one, where the integer increment used for the finite solution space is unavailable.

## Torsion and the common projection

For a scalar projection of trace \(a\in(0,1)\) the spectral density on an infinite cyclic subgroup is between zero and one with integral \(a\).
An arc maximizes the first Fourier coefficient.
Thus torsion-freeness gives a strict bound \(\sin(\pi a)/(\pi a)\) on the modulus of every normalized coefficient away from the identity.
For comparison, if a group contains a nontrivial finite subgroup \(H\), its averaging projection has normalized coefficient one at every element of \(H\).
Both regular representations have orthogonal group bases.
The difference in this argument lies in the spectral law of the cyclic action **after** testing a projection.

For \(n\ge2\) the expansion condition rules out any relation among the projected translates on an abelian coset, and also on each of the additional finite sets of C912.
The normalized Gram matrix has a positive lower bound for each fixed number of sites, uniformly over these configurations for the given projection.
Here square summability forces all varying pair quotients escaping to infinity to disappear in the limit.
The remaining blocks occur as principal blocks of the actual Gram matrices.
For scalar projections a weighted difference estimate on a torus gives an explicit bound in terms of just \(a\) and the number of sites.

Taking diagonal tensor powers turns the strict two-site estimate and square summability into an estimate on **all** sites.
The estimates in [L123](Yin_L_A0123_v1.md#normal-extension) show directly how the competing nonregular examples fail the decay test for positive coefficients of any nonzero projection.
The scalar diagonal tensor bound by itself already holds for every nontrivial regular projection on a torsion-free group.
Any use against a group-ring kernel has to exploit more than this projection property.

## What remains missing

A row killing \(P\) gives independent-coordinate relations on the full tensor power.
The lower bound applies on the diagonal, with the **same** shift in every position.
There is no step here turning the independent relations into a relation on this smaller subspace.
The upper bound for the full power cannot supply that implication, since the full synthesis has a kernel.
A general exclusion of the rank-one boundary and the integrality of all canonical ranks remain open.
