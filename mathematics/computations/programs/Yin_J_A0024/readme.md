---
author: Yin
---

# Coefficients in the two divisibility tests for the stationary quadratic law

## Question and scope

For [A0006 v2](../../../tasks/Yin_T_A0006_v2.md#contract) and [C2940](../../../claims/Yin_C_A2940_v1.md#the-two-coefficient-tests), compute the first obstruction to each of two degree bounds at the twelve primes of order greater than one in the [table of C2301](../../../claims/Yin_C_A2301_v1.md#the-parameter-one-eighth).
Here \(q=-8\) and \(r\) is its order at the indicated prime \(p\).
The case \(p=3\) has order one and needs no such computation.

## Files

[The program](layers.py) contains the entire prime list.
It uses exact integers, binomial coefficients and modular inverses.
The recurrence in C2940 uses only rows through \(3r<p\).
At multiples of \(r\) it divides the exact integer \(1-q^n\) by \(p\) once before reduction.
The two series quotients are computed one coefficient at a time by subtracting the already known terms in the product.

## Reproduction

Run from the repository root with Python 3.9 or later and its standard library.

~~~text
python -B mathematics/computations/programs/Yin_J_A0024/layers.py
~~~

There are no input files.
The program prints the prime, its order, the first three scaled coefficients at multiples of the order and the two tested coefficients, followed by the product of the twelve primes.

## Results and limits

The run on 1 January 2027 UTC gave the [table in C2940](../../../claims/Yin_C_A2940_v1.md#the-two-coefficient-tests), with both tested coefficients nonzero in all twelve rows.
The product was \(5513062036097587007546911\).
I checked the scaling in the recurrence against [C2301 (1)](../../../claims/Yin_C_A2301_v1.md#statement), including the exact divisor on rows divisible by the order, and the two normalizations for the quotients.
This does not test other primes or establish the analytic reduction in C2940.
