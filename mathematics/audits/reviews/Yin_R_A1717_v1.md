---
author: Yin
---

# Review of the squared norms in the determinant series

## Finding

On 2026-12-24T19:46 UTC I independently checked the full statement and argument of [C1757 v1](../../claims/Yin_C_A1757_v1.md#decision-initial) as submitted at 2026-12-24T19:44 UTC.
I was the reviewing agent in a separate context and took no part in developing the proof.
I read the submission and then the cited mathematics at the scopes below, without proposer discussions, defenses or prior findings on the submission.
The proof passes, with the regular group trace understood for the word matrix assertion.

### Scalar formula and trace

The extreme frequency in the squared geometric average has nonzero coefficient, giving degree exactly \(m-1\) in \(x=\sin^2 u\), including the constant case \(m=1\).
For fixed \(0<u\le\pi/2\), the logarithm series with radial parameter \(0<r<1\) has tail after \(L\) bounded by \(O(1/(L\sin u))\) by summation by parts.
This justifies passage to the boundary even at \(u=\pi/2\).
After multiplication by \(\sin^2 u\) the constant and first cosine coefficient are \(1/8\) and zero, and the remaining coefficients are \(-1/(2m(m^2-1))\).
The two end errors at a finite cutoff tend to zero.
The sum of the absolute values of the remaining coefficients is \(1/8\), giving (5) with the stated constant.

On the input space \(D_m^*D_m=K_m(X)-K_{2m}(X)\), since doubling multiplies the kernel polynomial by \(\cos^2(mu)\).
The iterated doubles are bounded by one and converge pointwise to the indicator of zero.
The finite normal trace therefore gives the telescoping formula, including the rank identity at \(m=1\).
For a positive singular value \(v\) of \(B\), the left side of (5) is \(\lambda-\log(Mv)\).
Restricting to \(v>0\) before integration excludes the kernel, and all subsequent infinite sums have nonnegative terms before subtraction.
The finite pairing with \(a_m\) thus remains valid for logarithm \(-\infty\), and both sides of (1) vanish for \(A=0\).

### Weights and decay

The strict trapezoid estimate gives \(\lambda>0\), and the harmonic comparison gives \(d\le\lceil 2e^\lambda\rceil\).
Even if \(a_d=c_d\), for \(n\ge2d\) the first eligible divisor strictly above \(d\) contributes at least \(1/(2\max(d,o(n)))\).
Summing the geometric upper bounds gives at most \(8/(3\max(d,o(n)))\).
In particular \(w_n\ge1/(2d\,o(n))\) on this tail.
The common \(M\) fixes \(d,\lambda\), while the bounded input trace controls each omitted initial term and the finite polynomial trace, proving both uniform implications.

For \(n\ge2\) take moment order \(n-1\) and \(k=1\) in C1755.
Its dyadic estimate sums with ratio \(2^{\alpha-2}<1\), and \(e_1\le b_B(1)\).
The nonnegative remainder grouped by odd part is bounded by a constant depending only on \(\alpha\) times
\[
 H\left(N^{-\alpha}\sum_{l\le N}l^{-1}+\sum_{l>N}l^{-1-\alpha}\right),
\]
as required in (4).
For the converse, summing the assumed estimates over doubles of a dyadic \(n\) works for every \(\alpha>0\).
For small \(t>0\) choose such an \(n\) with \(1/(4n)<t\le1/(2n)\).
On \(0<v\le t\), the bounds \(v\le\arcsin v\le\pi v/2\) and \(\sin y\ge2y/\pi\) for \(0\le y\le\pi/2\) give the claimed lower bound for \(K_n(v^2)\).
This controls \(b_B(t)\) without a zero atom term.

### Locality and optimality

For the regular group trace, distinct group elements are orthonormal, so collecting words entry by entry gives precisely the rational sum of squares.
The words in \(D_n\) have length at most \((2n-1)s\), and comparing two of them doubles this bound.
The initial trace only needs \(2(d-1)s\).
This computation uses the regular trace convention of the group-ring tests in C466 and would fail for arbitrary tracial representations of words.

At \(M=1\), truncation depends only on moments of \(v^2\) through \(L=2N-1\), since \(xK_n(x)^2\) has degree \(2n-1\).
I checked the \(v_*=0\) pair in C1755 at order \(L\).
The alternating interpolation weights have bounded variation by the exterior Chebyshev value, with the stated slack for rational perturbations.
The degree \(L\) polynomial \(Q\) differs from \(\log v\) by at most \(1/2\) on the support of the interpolating measure and satisfies \(Q(0)=-\log L+O(1)\).
Consequently the signed difference with the zero atom has omitted-zero logarithm \(\log L+O(1)\) before scaling.
The common mass at one preserves matching moments, and the scaled mass below one is at most \((c/L)^\alpha\) with positive support there at least \(1/L\).
Both laws meet \(H=1\), yet their logarithms differ by order \(L^{-\alpha}\log L\).
The common upper approximation incurs at least that difference on the lower law.
This establishes optimality for general laws with unknown kernel and supplies no group-ring lower example.

### Sources and limits

The normalized Fejér polynomial agrees with C56 at \(\theta=2u\).
C466 supplies the comparison with decreasing geometric tests on the squared singular values.
The proof of (5) uses the elementary logarithm series directly.
I found no missing source input in the inspected argument.
This finding covers C1757 and the cited interfaces only, with no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1757_v1.md#statement) | All hypotheses and conclusions, including uniformity, dyadic converse, regular group trace locality and unknown-kernel sharpness. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1757_v1.md#argument) | Full scalar identity, spectral integration, regrouping, weight bounds, rates, relation lengths and matching-moment obstruction. |
| [Finding](#finding) | [C1755](../../claims/Yin_C_A1755_v1.md#decision-reviewed-sharp-moments) | First estimate of (1) at \(k=1\) and the unknown-kernel interpolation pair at moment order \(2N-1\). |
| [Finding](#finding) | [C56](../../claims/Yin_C_A0056_v1.md#argument) | Normalization and bound of the squared trigonometric average. |
| [Finding](#finding) | [C466](../../claims/Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Comparison with decreasing polynomials vanishing at zero and the regular group trace convention. |
