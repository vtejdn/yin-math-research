---
author: Yin
---

# Spectral phases and exact half-line comparisons over free groups

## Finding

At 2026-12-24T23:57 UTC I independently checked the full statement and proof of [C1805 v1 through its initial decision](../../claims/Yin_C_A1805_v1.md#decision-initial) for Yin.
I worked in a separate agent context and took no part in developing the proof.
I received the fixed proposal and consulted its mathematical prerequisites, with no development discussion, author defense or prior review of this proposal.
I find the argument valid for each fixed expression and integer \(b>n\), including all endpoint conventions and rectangular singular laws.

### Phase and zero mass

The imaginary part bound in C1744 passes to \(K_j\) because its off-diagonal entries are adjoint blocks.
Testing on an eigenvector places each eigenvalue strictly above the real axis, even for a defective matrix.
The determinant quotient gives the asserted phase modulo \(2\pi\), with algebraic multiplicities.
The difference in (2) is continuous on the connected positive \(y\)-axis.
Each compressed resolvent has norm at most \(1/y\), so the scaled blocks tend to identities and the signed count of arguments at infinity is \(2md-(2d-1)m=m\).
This matches the summed trace and fixes the difference at zero, also for the empty alphabet.

Each upper half-plane argument has exactly one divided argument in \((0,\pi/b)\).
The bounding rays have algebraic coordinates given by roots of unity, and permutations of the multiset of roots preserve the resulting product.
This construction takes the roots before multiplying and works even when the enlarged affine matrix has size exceeding \(b\).
The integrand is bounded by \(\pi\) and tends to \(0,\pi/2,\pi\) on the negative, zero and positive parts of the spectrum, respectively.
For affine rank \(r\), multiplication by \(\exp(-i\pi(m-r)/(2b))\) removes exactly the zero contribution.
For example, the zero matrix gives phase one for the open positive half-line.
The quantified one-sided limit fixes all coefficients, so no uniform convergence near a rank change is required.

### Affiliated congruence and the border

The initial support of \((1-q)Sp\) lies under \(p\) and has trace at most \(\mathrm t(1-q)\) by equivalence with its final support.
Under the proposed strict inequality the difference from \(p\) gives the nonzero projection \(e\).
In the affiliated ring, \(-eYe=T^*T\) for \(T=(-qXq)^{1/2}Se\), whereas \(eYe=e(pYp)e\) is bounded below by \(e/L\).
This contradiction uses no boundedness of \(S\) or \(X\).
Normality of the trace on the increasing truncations and the same inequality for the inverse congruence give (3).

The linear systems of C833 keep products affine by retaining the intermediate output as a variable.
The combined system then has triangular pivot, and exchanging input and output enlarges the pivot by a block whose Schur complement is the old output.
Thus each required inversion is legitimate on the original domain, with polynomial dependence on the real coefficients.
Rank zero of \(H-H^*\) tests equality by faithfulness of the trace.
The upper right and lower left blocks of \(L^{-1}\) are \((W^*)^{-1}\) and \(W^{-1}\), respectively.
Consequently \(CL^{-1}C^*\) averages \(UW^{-1}V\) and its adjoint, leaving precisely \(H-xI\) in the Schur complement.
The sign conjugation and injectivity give positive mass \(l\) for the pivot of size \(2l\), hence the phase correction is \(\exp(-i\pi l/b)\), equal to one for an empty pivot.

### Comparisons and sources

Negation reflects the strict half-lines and taking complements in total mass \(n\) supplies the closed ones, including atoms at the threshold.
The input Gram matrix has size \(n\), and squaring preserves both order and equality on the nonnegative axis.
For negative thresholds the singular half-line masses are zero or \(n\).
The phase angle lies in \([0,\pi n/b]\subset[0,\pi)\), so comparing real parts reverses inequalities and preserves equality.
Rational comparison masses give algebraic cosines.
The polynomial tests involve the cosine coordinate of an arbitrary comparison mass, with no assertion of semialgebraicity in that mass itself.

I found no missing source input.
I checked the cited C1744 and C833 interfaces directly, then consulted the relevant reviews of those prerequisites after forming my initial findings.
The separate [acceptance of the edge quotient](../../claims/Yin_C_A1743_v1.md#decision-reviewed-edge-quotient) resolves the condition in [R1704](Yin_R_A1704_v1.md#finding).
Coste's Theorems 1.9 and 2.6 and the rational coefficient remark apply to the real formulas after isolating algebraic constants by rational tests.
I used the recorded source inspection without re-auditing the underlying elimination algorithm.
This finding covers C1805 and makes no assessment of Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1805 statement](../../claims/Yin_C_A1805_v1.md#statement) | All four half-lines, selfadjoint and singular laws, joint phase graphs, comparison tests and decidability. |
| [Finding](#finding) | [C1805 argument](../../claims/Yin_C_A1805_v1.md#argument) | Whole proof including (2), branch selection, zero mass, affiliated congruence (3), the affine border and comparison endpoints. |
| [Finding](#finding) | [C1744](../../claims/Yin_C_A1744_v1.md#decision-reviewed-exact-determinants) | Resolvent selection and complex identity (3) with summed trace, effective domains and integer ranks. |
| [Finding](#finding) | [C833](../../claims/Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Auxiliary linear systems for words and rational operations with invertible pivot. |
| [Finding](#finding) | [Coste](../literature/Cos00/readme.md#elimination-with-rational-coefficients) | Rational quantifier elimination for finite root lists, pointwise limits and comparison tests. |
