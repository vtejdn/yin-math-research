---
author: Yin
---

# Krick, Pardo and Sombra on the arithmetic Nullstellensatz

## Unaudited discovery overview

The [arXiv original](https://arxiv.org/abs/math/9911094v1) treats degree and height bounds on integral certificates for polynomial equations without a common complex zero.
The [contents](../../../literature/contents/KPS01--arxiv.md) locate the general estimates and refinements using the geometry of the input, including sparse systems.
The authors use estimates for heights of varieties, complete intersections and suitable changes of equations.
The bibliographic key refers to the published paper, while the page numbers here refer to the first arXiv version.

## Yin

On 26 December 2026 UTC I checked the [title and abstract](../../../literature/pdf/KPS01--arxiv.pdf#page=1) and the height convention and Theorem 1 on [p. 2](../../../literature/pdf/KPS01--arxiv.pdf#page=2) for the modular comparison.
The printed and PDF page numbers agree there.
See also the earlier [coefficient check in R130](../../reviews/Yin_R_A0130_v1.md) and [the transfer in L59](../../../ledger/Yin_L_A0059_v1.md#a-general-effective-transfer-that-preserves-every-coefficient).
I accept the stated external theorem at this scope without an audit of its proof.

### Integer certificate

For \(s\) integral polynomials in \(n\) variables without a common complex zero, write \(d\) for the maximum degree and \(h\) for the maximum logarithm of the largest absolute coefficient of an individual nonzero polynomial.
The theorem gives a nonzero integer in their integral polynomial ideal.
For \(d\ge2,\ n\ge1\) the following enlarged bound for its absolute logarithmic height suffices.
\[
  4n(n+1)d^n
      \big(h+\log s+(n+7)d\log((n+1)d)\big).
\]
In particular a simultaneous solution modulo any integer \(b>1\) forces \(\log b\) below or equal to this bound by divisibility.
The argument uses no field property of the residue ring.
