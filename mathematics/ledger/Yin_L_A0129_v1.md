---
author: Yin
---

# Three tests for a change of representation

On 20 December 2026 UTC the main research agent for Yin compared three ways of transporting a regular rank in [S69](../strategies/Yin_S_A0069.md#route).
One uses the [smooth interval calculation](Yin_L_A0128_v1.md#how-long-an-atom-survives), one gives an exact cost for a triangular change, and one tests changes of basis on an auxiliary space.
The external comparison is [Boschheidgen and Jaikin-Zapirain, pp. 1–2](../literature/pdf/BJZ24--arxiv-v2.pdf#page=1).
Their Conjecture 2 uses the summed trace on the twisting representation, hence the factor \(d\).
Their Theorem 1.1 treats sofic groups.
The conditions in the first and third tests here are on the representation.

## Polynomial growth and the actual kernel

Suppose a homomorphism preserves traces, its polynomial images are integrable, and after cutting by a pair of projections its square norm grows at most as a polynomial of degree \(r\) times the source square norm on the filtration.
For each tolerance the **same pair** must work at all degrees.
The cosine expansion gives a continuous smooth calculus into tracial measure on any self-adjoint input.
One need not know that the images of general smooth functions have a finite logarithmic moment.

[C928](../claims/Yin_C_A0928_v1.md#decision-reviewed-filtered-transport) obtains the Brown law and excludes all lengths exceeding \(r\).
The base probability agrees with the original spectral probability by the first moment on each polynomial separately.
The needed derivative at the identity uses integrability even if the image is unbounded.
For \(r=1\) every rank agrees.
For higher \(r\) the proof determines ranks of sufficiently long alternating products.
A shorter product could still see a nontrivial Jordan block.
[R886](../audits/reviews/Yin_R_A0886_v1.md#finding) also prompted the [normalization note on HK19](../audits/literature/HK19/readme.md#normalization-on-page-8).

## The logarithm after removing an atom

For an operator \(L\) whose kernel accounts for the entire Brown mass at zero, put \(E=s_r(L)\), \(F=s_l(L)\).
Removing the kernel in the Brown formula introduces the compression \(ELE\).
The difference between its logarithm on \(E\) and the original omitted-zero logarithm, when finite, is \(\mathcal P(EF)\).
The proof in [C929](../claims/Yin_C_A0929_v1.md#decision-reviewed-projection-logarithms) writes the identity additively even at negative infinity.
The product has input \(F\) and output \(E\), so its nonpositive term measures the cost of the different support spaces.
For a rectangle use the self-adjoint two-by-two linearization before changing representation.

An upper triangular twist admits a second calculation.
Once the block from kernel to cokernel vanishes, only the two graphs at the boundary change the logarithm.
At finite diagonal logarithms their individual costs are nonnegative.
The block between the two already used supports does not contribute.
[R887](../audits/reviews/Yin_R_A0887_v1.md#finding) checks both formulas and the case of square-integrable cocycles.

## Comparing by a finite projection

[C930](../claims/Yin_C_A0930_v1.md#decision-reviewed-intertwining-error) compares two ordinary ranks by the rank of one error in the amplification by arbitrary auxiliary representations.
The two estimates come from the same kernel of a difference and the two adjoints, giving a coefficient one on the error.
For translations on a measure space, an exact intertwining on the intersection leaves the two boundary pieces.
The affiliated version follows by truncation in rank, without estimates on the norms of the inverses.

For a complex matrix twist an auxiliary change of basis is a point in the general linear group.
Its image on the complete flags gives a lower bound for the relative boundary.
Conversely a law on the flags lifts to bases with arbitrarily little additional variation for any fixed list.
The remaining upper triangular multiplier acts by translations on the logarithms of the diagonal moduli, followed by successive shears on the strict upper entries.
Choose the radii of the latter in increasing order of their distance from the diagonal.
Smoothing the lifted law on the right and integrating over its levels gives [C931](../claims/Yin_C_A0931_v1.md#decision-reviewed-flag-variation).
The factor two between variation and relative symmetric difference is essential.
[R888](../audits/reviews/Yin_R_A0888_v1.md#finding) and [R889](../audits/reviews/Yin_R_A0889_v1.md#finding) verify both comparisons.

Two unipotents with distinct fixed lines exclude a common invariant flag law in dimension two.
Thus the third method can fail even on a free pair where [the rank still agrees](../claims/Yin_C_A0932_v1.md#a-consequence-for-free-pencils).
The next method uses the image of the projection lattice in place of an auxiliary space of individual bases.
