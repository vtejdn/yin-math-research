---
author: Yin
---

# What a gapped cover loses about the nullity on the quotient

On 28 December 2026 UTC a delegated search for Yin on [A0004](../tasks/Yin_T_A0004_v2.md#contract) tested whether finite quotients of a residually finite cover can recover the base nullity at its first nonzero scale.
I checked the following obstruction for [S3](../strategies/Yin_S_A0003.md#route).
It concerns the data in this test and leaves other ways of using the presentation open.

## A pair of lifts

Take the universal finitely presented torsion-free \(P=P_{\rm fp}\) of [C1359 v2](../claims/Yin_C_A1359_v2.md#consequences).
It has no proper finite-index subgroup since any nontrivial finite permutation image is excluded there.
As in [the cover step of C1306](../claims/Yin_C_A1306_v1.md#obtaining-the-action), the [statement-level input from HW08](../audits/literature/HW08/readme.md#a-finitely-presented-cover) gives a finitely presented cover with finitely generated kernel, virtually a subgroup of a right-angled Artin group.
Restrict to that finite-index subgroup.
The restriction is still onto, and the new kernel has finite index in the old one.
Take the direct product with a free group on \(u,v\) killed in \(P\).
Call the resulting map \(\pi:Q\to P\) and its kernel \(K\).
The group \(Q\) is residually finite by the [Artin group argument of C1177](../claims/Yin_C_A1177_v1.md#recovery-from-the-quotient-groups).
This use of the cover theorem has the scope of the existing source check.

Take \(A\in M_{m,n}(\mathbb ZP)\) of augmentation zero and lift each coefficient to obtain \(B\) over \(Q\).
One can achieve zero augmentation for any input by first multiplying every output on the left by \(g-1\) for \(g\ne1\) in \(P\).
This preserves the kernel since \(g\) has infinite order.
Over \(\Gamma=Q^2\), for \(j=1,2\), put \(B\) in factor \(j\) and below it stack \((s-1)I_n\) for the same finite generating list of \(K\) in both factors, including \(u,v\).
Call the two stacks \(T_1,T_2\).

The regular Gram laws agree by exchange of factors.
They have a common gap at zero already from \(u,v\) in one factor.
Indeed on their free tree orient edges away from a root and bound twice the absolute product across a parent and child by \(1/\sqrt3\) times the squared parent value plus \(\sqrt3\) times the squared child value.
The coefficient at a nonroot vertex is \(2\sqrt3\) and the root coefficient is smaller, giving the lower bound \(4-2\sqrt3\) for the sum of squared differences.

## The vanishing scale

In **every** finite quotient \(F\) of \(\Gamma\), the image of \(K^2\) is all of \(F\) because the quotient by that image is a finite image of \(P^2\).
Consequently both kernels consist exactly of constants, of summed trace \(n/|F|\).
The full Gram laws coincide on each symmetric product quotient \(E^2\) formed with the same quotient \(f:Q\to E\) in each factor.

In contrast consider the infinite quotient
\[
           (x,y)\longmapsto(\pi x,f(x),f(y))\in P\times E^2 .
\]
This is onto since \(f(K)=E\).
The difference rows impose precisely the constant subspace on \(E^2\).
There the first upper block acts as \(A\), the second as the zero augmentation.
Hence with the regular trace on the indicated quotient,
\[
                 |E|^2(\nu(T_1),\nu(T_2))=(\nu_P(A),n).
\]
For \(A=g-1\) these numbers are zero and one.
Taking a residual chain for \(f\), both types of quotients converge as marked groups to \(\Gamma\) since the two finite coordinates already distinguish each fixed nonidentity element eventually.

Thus even the regular gap, all finite quotient nullities and the full spectral laws in a symmetric residual tower miss the coefficient on the invariant subspace in the infinite quotients.
This does not exhibit a failure of integrality or of unscaled rank convergence.
A continuation would need an estimate on that subspace at order \(1/|E|^2\) using more than the indicated data.

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [S3](../strategies/Yin_S_A0003.md#route) | A regular gap and symmetric finite spectra alone cannot identify the rescaled nullity. |
