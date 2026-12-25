---
author: Yin
---

# Review of the outer Brown radius of a free pencil

## Finding

At 2026-12-25T01:08 UTC I found the full statement and argument of [C1819 v1](../../claims/Yin_C_A1819_v1.md#decision-initial) valid.
I was the independent reviewing agent for Yin and took no part in developing the proof.
I received the fixed proposal through the initial decision of 2026-12-25T01:06 UTC and checked its cited inputs at the scopes below.
I had no proposer discussion, defense or earlier finding on this submission.
This finding concerns the claim alone.

### Shifts and exterior equality

For each finite Haar approximation the simultaneous substitutions \(g\mapsto v_0^*g\) on the other generators, fixing \(v_0\), have inverse \(g\mapsto v_0g\).
In a moment of the normalized sums a singleton index precludes cancellation, and a partition into \(k<m/2\) blocks contributes \(O(N^{k-m/2})\) for \(m\) occurrences.
For \(k=m/2\) without singletons, successive adjacent cancellations give precisely the noncrossing pairs of like labels and opposite exponents, each with limiting weight one.
Freeness from the unchanged letters gives the same joint limit by centering.
Left multiplication thus handles arbitrary \(b\), since \(-b\otimes v_0\) becomes \(-b\otimes I\).
The [single replacement](../../claims/Yin_C_A1814_v1.md#the-shifts-in-a-single-replacement) allows this extra term throughout, with the remaining list still free and invariant under simultaneous negation.
At \(p_i=0\) its cost vanishes, and \(F_s=\log s+L_{s^{-2}}/2\) on the shifted pencil for \(s>0\).
Decreasing the regularization preserves both inequalities even at a logarithm of \(-\infty\).

Phase symmetry and uniqueness of the Brown probability give rotation invariance.
The [circular mean](../../claims/Yin_C_A1748_v1.md#two-charts) includes equality of the radii.
Its finite lower bound \(\log r\) and the integrable positive part justify averaging even in the presence of circle mass.
Positive words in the finite approximation have disjoint expansions for distinct label words and squared norm one by free reduction.
Consequently the squared \(L^2\) norm of \(D^m\) is \(\langle I,\eta^m(I)\rangle\), bounded by \(\|\eta^m\|_{2\to2}\).
The mean of \(D^m\) vanishes, so the determinant factorization into \(m\) rotated shifts and scalar Jensen give the displayed bound with factor \(2m\).
For \(r^2\ge\lambda\) the ratio \(\|\eta^m\|_{2\to2}/r^{2m}\) has upper exponential rate at most one, sufficient even at equality.
When \(\lambda=0\) the tail integral vanishes for every \(r>0\), forcing mass one at zero.

### Circular resolvent and interior bounds

Only opposite orientations pair in the two off-diagonal entries of \(K\).
The first pair therefore applies \(\Sigma\) to the enclosed string with the two coefficient orders as in (4), leaving the trailing string on the right.
The bound \(\|Z^{-1}\|\le 1/s\) permits the absolutely convergent pairing sum for large \(s\).
The inverse exists throughout \(s>0\), so continuation also preserves the coordinate symmetry when \(\eta=\eta^*\).
The Schur complement of \(iA\) is \(i(B+r^2A^{-1})\), giving the asserted order of factors in both off-diagonal entries.
The two Gram products have equal traced logarithms, and the [trace differential](../../claims/Yin_C_A1808_v1.md#cancellation-in-the-traced-logarithm) on the upper half-plane gives
\[
   \frac r2\operatorname{Re}\tau(L_{12}+L_{21})
      =r^2\tau(A^{-1}V)=\tau(P).
\]

In the matrix case \(P\ge pI\) gives \(\eta(V)\le (r^2/p)V\).
Every selfadjoint contraction lies between \(\pm\|V^{-1}\|V\), so iteration bounds the spectral radius even for reducible families.
The least eigenvalue alone contributes at least \((1-p)/n\) to the normalized deficit.
In the selfadjoint case the invertible majorant \(T=W^{-1}VW^{-1}\) satisfies \(r^2T=WAW\) by commutation.
Order comparison gives \(\|\Psi^j(X)\|_2^2\le C_X r^{4j}\) for bounded inputs at fixed \(s,r>0\).
Selfadjointness on \(L^2\) then excludes spectral mass outside \([-r^2,r^2]\) on a dense set.
No uniform bound on the majorant as \(s\downarrow0\) is needed.
The two terms of \(X-WXW=(I-W)X+WX(I-W)\) each cost at most \(\tau(I-P)\) in trace norm.
Moving the difference into the first slot by symmetry gives the claimed factor \(4\|\eta(I)\|\).

The endpoint limits after integration are finite for positive radii.
The right difference quotients of \(\log(\max(r,|z|)/r)\) in \(\log r\) lie in \([-1,0]\) and converge to minus the indicator of the strict exterior.
This gives the pointwise tail bound for \(C\), while (1) transfers the integrated bound to every mixture.
For selfadjoint covariance, splitting a vector into its selfadjoint parts cancels the crossed terms in the Rayleigh quotient numerator.
The positive and negative parts of a selfadjoint input have nonnegative pairings under \(\eta\), so taking its absolute value yields a Rayleigh quotient at least as large as the absolute value of the original quotient.
Rescaling these inputs to contractions preserves the quotients, whose supremum is therefore \(\lambda\).
Thus each positive radius below \(\sqrt\lambda\) has strictly positive exterior mass by (3), which proves the exact support radius.
Adjoint permutations with phases indeed preserve \(\eta\), since the phases cancel pairwise.

### Sources

I found the cited interfaces adequate at their stated scopes.
I used the recorded source inspections and checked applicability without re-auditing the original papers or the complete proofs of the prerequisite claims.
The finite matrix comparison in C1710 applies to free Haar generators after scaling by \(1/\sqrt\lambda\) for \(\lambda>0\), since its covariance is the adjoint and the summed trace also gives zero logarithm.
The scalar comparison in HL00 concerns a free Haar factor and a positive factor of nonconstant law.
Neither comparison supplies a premise for the interior estimates.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1819_v1.md#statement) | All shifts and scales, phase symmetry, exterior identity, two exact radius cases, adjoint example, circular tails and integrated bounds. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1819_v1.md#argument) | Entire proof through (5), both deficit estimates, boundary limits and the Rayleigh argument. |
| [Finding](#finding) | [C1814](../../claims/Yin_C_A1814_v1.md#decision-reviewed-haar-circular) | One replacement with zero enlargement in a mixed list with one additional Haar letter. |
| [Finding](#finding) | [C1808](../../claims/Yin_C_A1808_v1.md#decision-reviewed-free-interpolation) | Traced principal logarithm differential with the summed diagonal trace. |
| [Finding](#finding) | [NS06 U003](../literature/NS06/Yin_U003.md#inspected-passages) | Definition 11.22 and Example 11.23, normalization and free circular pairings. |
| [Finding](#finding) | [HS07 U002](../literature/HS07/Yin_U002.md#hs07-u002) | Theorem 2.7, bounded case of the Brown formula, uniqueness and positive logarithmic moment. |
| [Finding](#finding) | [FK52 U001](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded determinant product in a finite tracial algebra. |
| [Finding](#finding) | [C1748](../../claims/Yin_C_A1748_v1.md#argument) | Scalar logarithmic circle average including the singular angle. |
| [Finding](#finding) | [C1710](../../claims/Yin_C_A1710_v1.md#decision-reviewed-critical-words) | Comparison with the finite matrix Haar critical determinant. |
| [Finding](#finding) | [HL00](../literature/HL00/readme.md) | Scope of Theorem 4.4 as a scalar comparison. |
