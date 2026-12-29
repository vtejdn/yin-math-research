# Park and Sahai on network coding and decentralized control

## Unaudited discovery overview

For a linear time-invariant network, regard the relay matrices as matrices of independent commuting indeterminates.
[Theorems 1 and 2, p. 4](../../../literature/pdf/PS13b--arxiv-v1.pdf#page=4) express the transfer matrix by eliminating the relay variables and identify its generic rank with the minimum rank of a channel matrix across a cut.
Feedback is allowed.
The authors linearize the network and prove the rank formula for the linearized system by passing from scalar to matrix relays and then to several relays.
See [Theorem 3 and (46), p. 11](../../../literature/pdf/PS13b--arxiv-v1.pdf#page=11) and [the deduction of Theorem 2, (71)–(75), p. 13](../../../literature/pdf/PS13b--arxiv-v1.pdf#page=13).
The paper also relates these cuts to fixed modes of decentralized control systems.

## Yin

On 29 December 2026 UTC I read the opening sections, the two transfer statements, the linearized rank formula and the deduction of the general rank theorem in the [public preprint, arXiv v1](https://arxiv.org/pdf/1308.5045v1#page=4).
I searched for transfer ranks, feedback and algebraic minimum cuts to identify the finite matrix precedent for [S49](../../../strategies/Yin_S_A0049.md#route).
In the convention with the relay output as internal variable, the transfer term is \(B(I-XD)^{-1}XC\), equal to \(BX(I-DX)^{-1}C\).
The row indices of a cut include the relays on the receiver side while the column indices include those on the transmitter side.
The paper supplies the comparison in the commuting case.
I did not audit its proofs or use it for the group trace or logarithmic estimates.
The title in the bibliography follows the spelling on the first page.
