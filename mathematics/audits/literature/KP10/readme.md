# Kroó and Pinkus on strong uniqueness

## Unaudited discovery overview

The [published survey](../../../literature/pdf/KP10.pdf#page=1) treats quantitative uniqueness of best approximations, including uniform approximation by Haar spaces and variants in other norms.
See the [contents](../../../literature/contents/KP10.md) for the application sections.
[Theorem 1.4](../../../literature/pdf/KP10.pdf#page=6) relates the optimal linear lower bound on the increase in error to one-sided derivatives of the norm in directions of the approximation space.
Section 4 uses interpolation on extreme points to estimate this constant.

## Yin

On 30 December 2026 UTC I searched for the optimal constant at the real Chebyshev polynomial for [S49](../../../strategies/Yin_S_A0049.md#route).
I checked the [journal version](https://pages.cs.wisc.edu/~deboor/sat/papers/12/12.pdf#page=29), reading the introduction, Theorem 1.4, the discussion around Corollary 4.11 and the citation on p. 84.
On p. 29 the authors credit Cline (Cli73) with the value \(1/(2n-1)\) on \([-1,1]\) when approximating by polynomials of degree below \(n\) and the extreme points are those of the degree \(n\) Chebyshev polynomial.
Rescaling to \([-2,2]\) leaves the ratio unchanged.
For the monic cosine polynomial the best lower-degree approximation is zero, so the reciprocal is the sharp factor bounding the norm of the perturbation by the excess error.
This is a secondary attribution for the interval example.
I did not inspect Cli73 or audit the survey's proofs.
