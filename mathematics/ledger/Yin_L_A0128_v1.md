---
author: Yin
---

# Central measures, derivatives at atoms and the Brown law

On 20 December 2026 UTC the main research agent for Yin developed [S70](../strategies/Yin_S_A0070.md#route) as a classical test under [the flexible milestones of A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones).
The problem was to recover a spectral probability before choosing any Hilbert space.
The resulting probability has two different uses in the calculation of exact kernels and in the full logarithmic potential.

## A central base without a trace

For central functions on a compact metric space with cutoffs, [C924](../claims/Yin_C_A0924_v1.md#decision-reviewed-central-disintegration) recovers a measure for every matrix.
The mass on an open set is a supremum of ranks after multiplication by functions supported there.
Additivity on disjoint opens follows from separation of the supports.
Conditional ranks on the algebra of germs arise by taking the same limiting operation on a refining sequence of partitions for all matrices.
One full-measure set suffices for the axioms.
The integral representation and uniqueness of the conditional values concern each matrix separately.
[R882](../audits/reviews/Yin_R_A0882_v1.md#finding) checks this distinction for an uncountable algebra.

An extreme rank is concentrated at one germ.
Even for scalar functions it need not be evaluation there.
With germ inverses, uniform lower semicontinuity on scalar functions recovers the integral of ordinary ranks in every size.
For the continuous algebra compare [Hung and Li, Proposition 5.12](../literature/pdf/HL23--arxiv-v4.pdf#page=20).
The smooth topology permits other possibilities.

## How long an atom survives

On a compact smooth interval a function vanishing on a set has all derivatives zero at every accumulation point of that set.
This follows successively from Rolle's theorem on its real and imaginary parts.
Cutting off near a compact set of flat zeros then costs arbitrarily little in each fixed smooth norm.
Thus a diffuse measure sees only evaluation in the lower semicontinuous case.
At an atom one can instead divide a germ of finite order by its power of the local coordinate and perform elimination.

[C925](../claims/Yin_C_A0925_v1.md#decision-reviewed-smooth-interval) and [R883](../audits/reviews/Yin_R_A0883_v1.md#finding) give the full classification.
The drops along successive powers determine a probability on finite positive Taylor lengths and the infinite length.
Finite length \(h\) uses the rank of multiplication modulo \(t^h\) divided by \(h\).
Infinite length uses the fraction field of formal power series.
It occurs for abstract lower semicontinuous ranks but cannot have positive weight for a homomorphism continuous into tracial measure.
For the \(C^j\) norm the allowed lengths stop at \(j+1\).

The argument for a growth bound uses the [same odd polynomial as the one-sided derivative](../claims/Yin_C_A0920_v1.md#a-polynomial-with-fixed-column-size), now raised to a power and localized at the atom.
The leading Taylor term is fixed.
After multiplication by the corresponding power of the degree the polynomials are bounded and tend to zero pointwise, even at the chosen atom.
This makes an estimate at an integer exponent exclude the next length.

## What the potential forgets

[C926](../claims/Yin_C_A0926_v1.md#decision-reviewed-local-brown) uses invariant subspaces from local cutoffs to prove Brown spectral mapping at every matrix size for the indicated continuous calculus.
[C927](../claims/Yin_C_A0927_v1.md#decision-reviewed-power-locality) needs only a subsequence of powers converging to zero in measure for each strict uniform contraction, with the positive logarithm finite just for the evaluated matrix.
The limit sequence can depend on the function.
The [weighted shift](../claims/Yin_C_A0882_v1.md#one-side) warns that convergence of powers in measure still permits Brown mass on the unit circle.
One first obtains the closed disk and uses a separate strict rescaling when needed.

With a matrix of size \(k\), the Brown measure in summed trace has total mass \(k\).
Integrate the list of ordinary pointwise eigenvalues with their algebraic multiplicities against the recovered base probability.
Even a nontrivial Jordan block over an atom gives exactly this answer.
The ordinary kernel sees its length, whereas the Brown measure puts the full block mass at the eigenvalue.
The two independent reviews [R884](../audits/reviews/Yin_R_A0884_v1.md#finding) and [R885](../audits/reviews/Yin_R_A0885_v1.md#finding) cover the logarithmic hypotheses, corners, zero mass and the distinction between the bounded trace and the more general potential.
