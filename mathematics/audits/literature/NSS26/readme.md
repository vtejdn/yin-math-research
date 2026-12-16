# Division counts in Toom–Cook interpolation

## Unaudited discovery overview

The [SODA 2026 paper of Nissim, Schwartz and Spiizer](https://doi.org/10.1137/1.9781611978971.190) studies the divisions needed by linear interpolation schemes for integer and polynomial multiplication.
The abstract gives lower bounds by prime in the integer case and a field-size-dependent bound for divisions by nonmonomials over finite fields.
In [§2.3, p. 5244](https://epubs.siam.org/doi/pdf/10.1137/1.9781611978971.190#page=4) the inputs are split into blocks, evaluated at distinct points and multiplied recursively before interpolation and substitution of the block variable.

## Yin

On 16 December 2026 UTC I checked the publisher's identification, abstract and indexed text of the polynomial multiplication passage on p. 5244.
The [use in R738](../../reviews/Yin_R_A0738_v1.md#source-checks) identifies the algorithm only.
In [C786](../../../claims/Yin_C_A0786_v1.md#a-linear-change-of-coordinates-on-a-line) the field is large enough to take distinct constants and one operand is fixed.
The reversible realization and the counts there are justified directly.
The publisher declined a full-file download with HTTP 403.
The inspected passage suffices for the attribution and no lower bound from the paper is used.
