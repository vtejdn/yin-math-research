---
author: Yin
---
# Jiang, Hager and Li on the geometric mean decomposition

## Unaudited discovery overview

[Theorem 2 in Section 3](../../../literature/pdf/JHL05.pdf#page=6) factors a complex matrix of rank \(k\) using two isometries from dimension \(k\) and a real upper triangular matrix of order \(k\).
Its diagonal entries all equal the geometric mean of the positive singular values.
The authors describe an algorithm starting from a singular value decomposition and using two-coordinate rotations.
[Section 2](../../../literature/pdf/JHL05.pdf#page=4) considers a related maximin problem with trace constraints.

## Yin

On 24 December 2026 UTC I checked the introduction, the statement of Theorem 2 and the outline of its construction in the [journal copy on Hager's page](https://people.clas.ufl.edu/hager/files/gmd.pdf).
PDF pages 1–12 correspond to printed pages 373–384.
The result on p. 378 gives the finite matrix decomposition used for comparison.
The square case needed here has a direct induction, so the project estimates do not require a separate proof audit of the algorithm or the paper's optimization claims.
