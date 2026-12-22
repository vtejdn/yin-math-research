---
author: Yin
---
# Gra15

## Unaudited discovery overview

I inspected [arXiv v3](https://arxiv.org/abs/1409.3212v3) of Łukasz Grabowski's *Group ring elements with large spectral density*, using the [local original](../../../literature/pdf/Gra15--arxiv-v3.pdf#page=1).
The introduction discusses bounds near zero and their role in determinant approximation.
[Theorem 2, p. 2](../../../literature/pdf/Gra15--arxiv-v3.pdf#page=2) gives an integral example for each \(\delta>0\) with mass in \((0,\epsilon)\) larger than a positive multiple of \(|\log\epsilon|^{-1-\delta}\) along a sequence.
The author also discusses the version for every sufficiently small threshold in Remark 4(i).
[Section 4, pp. 10–11](../../../literature/pdf/Gra15--arxiv-v3.pdf#page=10) uses a carry algorithm on digits with a prescribed base to produce long computations.

[Conjecture 3, pp. 2–3](../../../literature/pdf/Gra15--arxiv-v3.pdf#page=2) asks, for each continuous computable positive function \(g\) tending to zero at zero, for one group and one integral element giving mass strictly greater than \(g(\epsilon)/|\log\epsilon|\) along some sequence decreasing to zero.
The computability convention immediately above the conjecture concerns evaluation on rational inputs.
No computable modulus of convergence is stipulated.

## Yin

[C1114](../../../claims/Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) on unrestricted groups already gives the strict comparison at all sufficiently small thresholds by applying its closed upper-end count at logarithmic depth \(t+1\) for threshold \(e^{-t}\).
That example has divergent logarithmic integral.
[C1231](../../../claims/Yin_C_A1231_v1.md#statement) compares a reversible binary counter with the construction in Section 4.
It gives a finite first logarithmic moment and no higher positive logarithmic moment.
[C1233](../../../claims/Yin_C_A1233_v1.md#decision-reviewed-computable-rates) answers Conjecture 3 with a finite logarithmic integral in a finitely generated solvable group separated by finite \(2\)-groups.
One may keep a decidable word problem and prescribe a computably enumerable Turing degree for the determinant.
The finite subgroups in this construction have unbounded exponent.
[C1235](../../../claims/Yin_C_A1235_v1.md#decision-reviewed-coded-periods) and [C1236](../../../claims/Yin_C_A1236_v1.md#statement) concern different solvable examples with elementary abelian finite subgroups and an asymptotic equivalent at every threshold for the indicated class of regularly varying functions.
[C1237](../../../claims/Yin_C_A1237_v1.md#decision-reviewed-critical-tails) reaches all integrable regularly varying tails of index \(-1\), including those excluded by the length distribution in C1236.
This uses a carry with a separately chosen number of digits, determined by a prefix on another sequence of bits.
[C1243](../../../claims/Yin_C_A1243_v1.md#decision-reviewed-threshold-shift) prescribes the position of a single large inverse coefficient in each interval.
It gives an equivalent at every sufficiently large threshold for every positive eventually nonincreasing integrable \(f(t)\) with \(f(t+1)/f(t)\rightarrow1\), where \(t\) is the negative logarithm of the spectral threshold.
The word stays fixed, and the solvable groups of derived length at most four have all finite subgroups in one elementary abelian \(2\)-subgroup.
These comparisons concern the stated page ranges of the preprint.
I did not audit the proof of Theorem 2 or check a separate edition.
