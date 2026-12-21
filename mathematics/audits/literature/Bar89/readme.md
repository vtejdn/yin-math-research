---
author: Yin
---
# Bar89

## Unaudited discovery overview

Barrington relates polynomial size programs on a bounded number of states to logarithmic depth Boolean circuits.
Each instruction queries one bit and chooses one of two transitions.
In the [permutation construction in Section 3, pp. 152–153](../../../literature/pdf/Bar89.pdf#page=3), the final permutation is either a specified five-cycle or the identity.
The proof of Theorem 1 compiles Boolean formulas using conjugation and commutators.
Theorem 2 uses a tree of compositions in the reverse direction.

## Yin

On 21 December 2026 UTC I read pp. 150 and 152–154 of the [journal reprint](https://people.cs.umass.edu/~barring/publications/bwbp.pdf) at the author's site.
I checked the title and edition against the [journal record](https://doi.org/10.1016/0022-0000(89)90037-8).
The local scan has printed p. 150 on PDF page 1.

### Five states

[Theorem 1 and Lemmas 1–3, pp. 152–153](../../../literature/pdf/Bar89.pdf#page=3) give a width-five permutation program of length at most \(4^d\) for a depth \(d\) fan-in two circuit with AND and OR gates and literals.
The product is the chosen five-cycle on acceptance and the identity otherwise.
I checked the conjugation, complementation and commutator steps, including the pair of cycles on p. 153.
This identifies the known argument used for a logarithmic depth bit computation.
The integer translations, degree bounds and use of shifts in a matrix computation require their own verification.
