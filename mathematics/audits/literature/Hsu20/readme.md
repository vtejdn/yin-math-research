# Sampling for a uniform packing bound

## Unaudited discovery overview

Daniel Hsu's [one-page course note](../../../literature/pdf/Hsu20--notes.pdf#page=1) for COMS 4995-1, Spring 2020, gives a bound for separated binary hypotheses in the probability \(L^1\) metric in terms of Vapnik–Chervonenkis dimension.
An independent sample of logarithmic size in the cardinality of a proposed packing distinguishes all its pairs with positive probability.
A polynomial upper bound on the number of patterns then bounds the cardinality.

## Yin

On 20 December 2026 UTC I read the [theorem and its proof](https://www.cs.columbia.edu/~djhsu/coms4995-s20/lectures/vc-packing-notes.pdf).
The comparison is the independent sampling argument and union bound.
Here the tests have several entries rather than binary values.
The project uses a separate count of quantized patterns and needs no sharp packing exponent.

At packing size two the logarithm of the number of unordered pairs in the displayed choice of sample size is zero.
An integer sample with a positive margin in the exponent suffices.
The [local argument](../../../claims/Yin_C_A0959_v1.md#a-uniform-finite-net-for-varying-coefficients) uses a ceiling and the logarithm of the number of tests instead.
