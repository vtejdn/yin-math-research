# Cheeger inequalities for unbounded graph Laplacians

## Unaudited discovery overview

Bauer, Keller and Wojciechowski use an intrinsic metric in the boundary measure of a graph with vertex measure.
[Theorem 3.1](../../../literature/pdf/BKW15--journal.pdf#page=4) bounds the bottom of the spectrum below by half the square of the corresponding isoperimetric constant.
[Lemmas 3.4 and 3.5](../../../literature/pdf/BKW15--journal.pdf#page=5) give the coarea calculation and the form bound.

## Yin

On 20 December 2026 UTC I read the [journal edition](https://ems.press/journals/jems/articles/11868), introduction and pp. 261–264, including the boundary measure, Theorem 3.1 and the coarea and Cauchy–Schwarz calculation in §3.3.
The authors discuss the earlier graph bound of Dodziuk in the introduction.
For the degree-four tree take counting measure on the vertices, unit edge weights and edge lengths \(1/2\).
Then the four squared lengths sum to one at each vertex.
The measured boundary is half the edge count, so at least the cardinality of a finite vertex set.
The resulting energy lower bound is \(1/2\) times the unnormalized squared norm.
This is the classical Cheeger argument used directly in [C941 (6)](../../../claims/Yin_C_A0941_v1.md#a-norm-identity-and-a-spectral-gap), before multiplying by the positive Fourier weights.
I checked the statement and that calculation, without auditing the entire paper or the original references.
