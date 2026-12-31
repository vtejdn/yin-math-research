# Graham on distribution on the interval and circle

## Unaudited discovery overview

Cole Graham studies distances between a probability measure and the uniform measure, including those of empirical distributions of initial segments of sequences.
[Proposition 2](../../../literature/pdf/Gra20b--arxiv-v1.pdf#page=2) identifies the Wasserstein distance of order \(p\) from uniformity with a negative Sobolev norm on the interval and circle.
[Theorem 3 and Proposition 4](../../../literature/pdf/Gra20b--arxiv-v1.pdf#page=3) give a sharp lower estimate along infinitely many initial segments and Fourier bounds for the discrepancy.
The approach uses primitives of signed measures and a one-sided modulus of continuity.
[Section 4](../../../literature/pdf/Gra20b--arxiv-v1.pdf#page=11) includes the classical Erdős–Turán inequality for arcs and a proof of the \(L^p\) estimate using the Fejér kernel.

## Yin

On 31 December 2026 UTC I inspected the abstract, introduction, main statements, (18)–(20), the use of the Fejér kernel in Lemma 8 and the attribution in references [8] and [9] of [arXiv v1](https://arxiv.org/abs/1910.14181v1).
The [journal article](https://doi.org/10.1007/s00041-020-09786-y) appeared in 2020.
Use the preprint page and equation numbers here.
I did not audit the proof of the article or inspect the 1948 originals.

For [C2662 (10)](../../../claims/Yin_C_A2662_v1.md#from-words-to-arcs), let \(\lambda\) be Haar probability on the circle.
Since \(\mu,\nu\) have equal mass and \(0\le\nu\le\lambda\), the measure \(\mu+\lambda-\nu\) is a probability.
Its discrepancy against \(\lambda\) on every arc is the difference appearing in C2662, and its nonzero Fourier coefficients are those of \(\mu-\nu\).
[Graham (18)](../../../literature/pdf/Gra20b--arxiv-v1.pdf#page=11) thus gives the same estimate with \(n=M_0+1\), allowing the absolute constant to change.
The proof in C2662 directly handles all endpoint choices by enlarging arcs.
The reference supplies attribution for the known inequality.
