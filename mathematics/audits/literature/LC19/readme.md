# Low and Chuang on Hamiltonian simulation by qubitization

## Unaudited discovery overview

Guang Hao Low and Isaac L. Chuang represent an operator by compressing a unitary to a prepared auxiliary state.
In the [published paper, Theorem 1 on p. 3](../../../literature/pdf/LC19.pdf#page=3), a Hermitian compression is the input to a simulation algorithm.
[Theorem 2 on p. 6](../../../literature/pdf/LC19.pdf#page=6) treats the corresponding invariant subspaces in the unitary construction.
[Section 3.1, equations (8)–(10) and Lemma 5](../../../literature/pdf/LC19.pdf#page=8) use a diagonal selection of unitaries and amplitudes proportional to square roots of the weights.
The [contents](../../../literature/contents/LC19.md) also locate the sparse and density matrix cases and the analysis of functions of the compression.

## Yin

On 31 December 2026 UTC I read the introduction and simulation statements and checked the elementary compression calculation in the [journal PDF](https://quantum-journal.org/papers/q-2019-07-12-163/pdf/), also marked arXiv v3.
Use all indices \(1,\ldots,d\) in the selector as in (9) and the proof on p. 8.
I use the equal-weight version with signs included in the unitaries.
The [group-ring calculation](../../../claims/Yin_C_A2656_v1.md#argument) proves that identity directly for a finite sum of operators.
It does not rely on the circuit complexity results, which I did not audit.
