# Janzing and Wocjan on powers of sparse symmetric matrices

## Unaudited discovery overview

Dominik Janzing and Pawel Wocjan study the estimation of a specified diagonal entry of a matrix power.
[Theorem 4.2 on p. 67](../../../literature/pdf/JW07.pdf#page=7) states a completeness result for PromiseBQP.
[Section 6 on pp. 71–73](../../../literature/pdf/JW07.pdf#page=11) encodes a circuit into a cyclic unitary shift and passes to a selfadjoint matrix, relating its moments at a specified state to the circuit.
[Pages 75–76](../../../literature/pdf/JW07.pdf#page=15) use gates with entries of equal nonzero modulus in the reduction to signed entries.

## Yin

On 31 December 2026 UTC I inspected the framing, main statement, equations (6.1)–(6.3) and the gate choice in the [journal PDF](https://theoryofcomputing.org/articles/v003a004/v003a004.pdf).
Printed pp. 61–79 correspond to PDF pp. 1–19.
The [preprint](https://arxiv.org/abs/quant-ph/0606229) has a different title.
I did not audit the complexity proof.

The display for \(W^M\) after (6.1) on p. 72 starts the product at \(U_{\ell+M}\).
Direct iteration of (6.1) uses exactly \(M\) factors, with leftmost factor \(U_{\ell+M-1}\).
The [group-ring argument](../../../claims/Yin_C_A2656_v1.md#argument) uses that direct iteration with an arbitrary product, a different scalar normalization and the summed regular trace.
There is a second normalization issue if one keeps [the factor \(1/2\) in (6.3)](../../../literature/pdf/JW07.pdf#page=13).
With Hadamard gates having nonzero entries of modulus \(1/\sqrt2\) and disjoint forward and backward positions, these entries in the selfadjoint matrix have modulus \(1/(2\sqrt2)\).
The scaling to signed entries in this convention is \(2\sqrt2\).
[Page 76](../../../literature/pdf/JW07.pdf#page=16) gives \(\sqrt2\).
The calculation in C2656 starts directly with \(\sqrt2(V+V^*)\).
