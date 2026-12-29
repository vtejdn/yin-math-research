---
author: Yin
---

# Independent review of the positive contraction comparison and integral realization in C2214

## Finding

At 2026-12-29T00:54 UTC I found the full statement and argument of [C2214 v1, initial decision](../../claims/Yin_C_A2214_v1.md#decision-initial) valid at the declared inputs.
I was an isolated reviewing agent for Yin with no role in developing the argument.
I received the fixed proposal and inspected its cited inputs at their uses, without proposer discussion, prior reviews or author defenses.

### The comparison per call

Ordering the two auxiliary variables of each call by evaluation makes its input equation independent of its own output.
The unit triangular block therefore realizes the circuit even with repeated uses of one result.
Taking the adjoint of the entire realization preserves the count.
The Schur complement of the identity in the regularized system is \(sI+P^*P\), so the Hermitization has full logarithm \(4J_s(P)\) and \(4N_O\) occurrences.

The affine extension uses \(z\) for the real variable throughout, including in the reflected entries.
The differentiated trace in C468 hence applies to a holomorphic polynomial with row degrees at most one.
Jensen's bound gives mass at most the corner size with the summed trace.
The smooth Riesz density integrates the logarithmic singularity locally uniformly over the interval and ignores the real line.
The potential difference decays at infinity, so C508 gives the asserted difference of means even for coincident atoms.
After subtraction of \(m\log r\), the regularization error on the interval is at most \((m/2)\log(1+(r\delta)^{-2})\).
Thus the loss going from \(\nu\) to \(\rho\) is at most \(mc(\rho,\nu)\).

In [C1905 (5)](../../claims/Yin_C_A1905_v1.md#resampling-on-the-orbit), products of bounded vertex entries along a path still use only its finitely many shifted sites.
Each adjoint pair affects at most two scalar indices on one stabilizer coset.
The common part lies in the algebra off the forced site, and the stabilizer fixes the vertex factor pointwise.
The link decomposition thus gives the same common law and amalgamated freeness required in C1808, also in matrix corners.
The real parts of the traced analytic logarithms are the full logarithms of absolute values.
Eliminating the unchanged block preserves the positive imaginary lower bound on the Schur argument by testing on the graph of the eliminating map.
The loss is at most \(4N_O c\), and the approximation error is bounded by the derivative error times \(8N_O B\) for common norm bound \(B\), independently of the compression.
This justifies integration, passage to the invertible Hermitization at zero and division by four.
The scalar test at nonreal \(a\) attains each potential difference in the limit.

### Correlated values and spectral limits

For commuting targets, the abelian algebra they generate is invariant, and the forced target's spectral projections are central in the stabilizer base.
On each simple-function block the normalized trace gives the point-mass test, with weights summing to one.
At each nonreal \(a\) one of the two endpoint targets realizes the larger distance in the definition of \(b\).
Vertical limits give \(b\ge M-\log 2\), including \(M=\infty\).

The reciprocal quadratic roots give continuous arcsine potential equal to \(-\log4\) on the interval.
Integrating against the two laws gives \(M\ge\log4\).
The global lower bound \(-M\) for \(U_\rho\) suffices for the boundary upper limit of the harmonic difference, so the maximum principle costs at most \(M-\log4\).
Functional calculus preserves equivariance and edge commutation in the unitary lift.
C1905 (4) charges \(4N_O\log 2\) on \(L\), hence \(N_O\log4\) on \(J_s\).
Together these imply the claimed general bound and \(b\le M\).
For finite costs division by \(\tfrac12\log s<0\) and bounded convergence give nullity on the left at most that on the right.
Subtracting equal kernel terms leaves decreasing integrals bounded above, allowing a limit of \(-\infty\).

### The marker and the examples

Infinite order gives zero logarithms for both differences.
The bound \(A\ge x^*x\) and trace four give the stated bounds on \(d\) and justify the logarithmic inverse.
The isometric column and the unitary phase of its first component justify (4) by multiplicativity, including at the endpoints.
After the right translation and height reversal, \(hg^{-1}\) lies in the kernel and is conjugate to the given infinite-order element.
The circle mean is finite even when the two moduli coincide, so the constant coefficient is a logarithmic unit as required by C513 (2).
The endpoint values force \(b=d\), and the lower bound excludes atoms.
For unequal absolute heights the unique extreme has modulus \(|1-a|\) or \(|a|\) respectively, giving the indicated one-sided substitutions.

Triangular elimination charges \(d\) once per call, including with a singular Schur complement by HS07.
Further auxiliary pivots add nonnegative logarithms and the extra outputs increase the Gram matrix.
Twisting preserves all moments after moving shifts to the right because the changed groups enter the reduced circuit only through the transported markers.
The individual pivot traces remain unchanged.

At one the two interval rows give two copies of \(w-v\), and the second system has identity pivot and remainder \(V(1-V^{l-1})\).
The respective infinite-order assumptions make their full logarithms zero.
For the affine example the three squares translate by \(2e_1,2e_2,-2e_3\).
Odd axial translations exclude torsion in the other cosets, and inversion by conjugation makes the translation image finite in the abelianization.
The displayed twist squares to the identity, conjugates \(A\) by \(g\) and fixes \(f\).
The stabilizer negates both free generators in the vertex abelianization, giving finite abelianization of the generated extension, whose kernel and quotient are torsion-free.

### Source scope

The declared sources supply the interfaces used.
The resampling identity is (5) in the section linked above.
I used the HS07 source unit at its recorded scope and checked the project inputs where invoked.
This finding includes no fresh audit of external proofs, independent verification of the full dependency chains, or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2214_v1.md#statement) | All costs, sharpness as stated, spectral consequences, marker hypotheses, integral realization and twists. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2214_v1.md#argument) | Whole proof and both applications, including the affine group example. |
| [Finding](#finding) | [C1905](../../claims/Yin_C_A1905_v1.md#decision-reviewed-orbit-logarithms) | Circuit count, resampling, stabilizer freeness, approximation and cyclic specialization. |
| [Finding](#finding) | [C1808](../../claims/Yin_C_A1808_v1.md#decision-reviewed-free-interpolation) | Formula (1) and real parts over the amplified base. |
| [Finding](#finding) | [C468](../../claims/Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Differentiation and Riesz mass for the affine pencil. |
| [Finding](#finding) | [C508](../../claims/Yin_C_A0508_v1.md#decision-reviewed-conditional-lamp-rates) | Disk formula and integrability of the kernel difference. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring, inversion and determinant multiplicativity with summed traces. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Subgroup polynomial estimate (2) for common and unequal heights. |
| [Finding](#finding) | [C2179](../../claims/Yin_C_A2179_v1.md#decision-reviewed-prime-intervals) | Isometric column and equations (5). |
| [Finding](#finding) | [C1396](../../claims/Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Equations realizing the second expression in (3) and its companion row. |
