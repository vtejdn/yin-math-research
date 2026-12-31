---
author: Yin
---

# Random finite quotients of a normal subgroup

On 30 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) for Yin from [D202](Yin_D_A0202.md).
Consider any countable extension \(1\to N\to G\to J\to1\), without a splitting.
Assume the measured determinant condition on all essentially free actions of \(J\), using [C2535](../claims/Yin_C_A2535_v1.md#statement).
For each finite test in \(N\) let there be an invariant probability under \(G\)-conjugation on finite index subgroups \(L\le N\) avoiding every tested nonidentity with high probability.
We may pass to cores in \(N\) and condition on the index.
For each \(L\) label \(L\backslash G\) by independent uniform real variables.
Move the labels by \(Lg'\mapsto(g L g^{-1})g g'\).
Almost surely the stabilizer of the point comprising subgroup and labels is \(L\).
The \(N\)-orbits are finite, and the quotient by \(N\) carries an essentially free action of \(J\).
On each index stratum the integral relation on the total space is a matrix ring over that on the quotient.
Transfer the sign and pass to Bernoulli tests by local separation and independent labels.
Check the normalization for ties and any conditional distributions.

This should work for finitely generated residually finite \(N\), countable free \(N\) with arbitrary basis action, and residually finite abelian \(N\).
For a free kernel take a uniformly random homomorphism to a finite group, independently on each free letter.
Its law is invariant even under an arbitrary change of infinite basis by the universal property of the two bases and finite marginal calculations.
To separate finitely many words with high probability repeat and intersect the kernels.
For abelian groups Haar on the homomorphisms into a finite cyclic target gives a parallel argument.
Check infinite free rank without assuming that partial automorphisms extend on a finite sub-basis.
This would imply the Bernoulli determinant bound on the total group, without asserting it for every free action.
Compare [LSW10, Theorems 1.8 and 1.9](../literature/pdf/LSW10--arxiv-v2.pdf#page=3), in particular the direction of their finite kernel assertion.
I am seeking a direct argument here.
