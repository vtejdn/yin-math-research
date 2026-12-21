---
author: Yin
---
# Independent review of affine observations and singular systems

## Finding

On 2026-12-21T10:17 UTC I found that both arguments establish their full statements, including the converse for each prescribed sequence of scales.
I reviewed C1060 v1 at Git blob `e17ca44b54078ff917af94c247a39709d6286fc2` and C1061 v1 at Git blob `e6e0e696bc1e7a8644d29382e0ba7a8649833000`.
I was a separate agent for Yin with no role in developing either proof.
I worked from the fixed statements, arguments, source passages and mathematical inputs in isolation from the developers' discussions.
I formed my findings before reading the assessment rows or consulting relevant passages of the earlier reviews of C832, C837 and C844.
This review covers the two claims and the uses of their inputs, with no conclusion on completion of A0009.

### Affine comparison and integration

Equality of column squares gives both comparisons with no variables.
Stacking and positivity then give an additive functional homogeneous on every nonnegative ray.
The difference construction works even if the cone contains a line, since equality of differences gives equality of sums on the cone.
Normalization gives a cyclic unit vector, and condition 3 controls left multiplication on the quotient and its completion.
The distinction between the left null ideal and the representation kernel is necessary for nontracial states.

I checked (5) as an identity of augmented matrices.
The mixed terms in \(z^*B^*d\) and its adjoint cancel, and the two extra costs on the left have no variables.
Thus the two substitutions give the asserted inequalities in opposite directions.
The last two residuals on the right vanish together at \(d_0=(I+BB^*)^{-1}b\Omega\) and \(z_0=B^*d_0\).
Density suffices for both bounds, including when no algebraic minimizer exists.
Conversely, evaluation of (1) in a state preserves the inequality, and restriction to the substituted variables can only increase the first infimum.
The formulas also give zero cost with no rows and \(\varphi(b^*b)\) with no variables.
The cyclic subspace for the pullback reduces the represented coefficients.
The amplified cyclic vector uses \(m\) orthogonal copies with squared weights \(1/m\), giving the stated column average.

The potential constructed by summing increments is well defined because the square identity handles an adjacent interchange and the later increments depend on the background through \(BB^*\).
In the restricted test the two normalized inverse differences converge uniformly to \(1\) and \(xx^*\), respectively, since the inverses have norm at most one and tend uniformly to the identity.
The resulting equality of the two diagonal forms polarizes to traciality.
For the converse, cyclicity extends to the norm closure and the differentiated logarithm series is dominated by a geometric series with ratio \(1-1/L\).
The summed matrix trace yields the increment with no factor of \(p\) or \(1/2\).
In the vector state example \(e_{12}e_1=0\) while \(e_{12}e_{12}^*e_1=e_1\), giving the two different values \(\log(3/2)\) and \(\log 2\).

### Two limits and stable finiteness

Substitution of \(\sqrt v\,z\) gives the coefficients in (1) of C1061.
The Hilbert space identity from C1060 applies also to the bounded operator \(CG^{-1/2}\) in (6) and arbitrary vector targets.
The midpoint estimate in (5) uses \(f_j(z_k)\le f_k(z_k)\) for \(k\ge j\).
Its right side tends to zero uniformly in \(k\ge j\) because the increasing infima are bounded.
The coercivity constants are \(v\) with the variable penalty present and \(1\) on the closed relation \(K\) after its removal.
In each order the fixed-vector bound justifies removing the penalty without assuming closed range.
This gives the squared distances to \(E\) and \(F\) in the stated order.
The monotone bounds on rectangles squeeze every simultaneous limit between them, and continuity on each segment between the endpoint approximations realizes each intermediate value.
The dense linear set of marks suffices for polarization and detects every nonzero \(F\ominus E\).
The invertible changes transport the closed relation by \(U\oplus L\), with the output norm pulled back by \(L^*L\).

The polar support of \(C\pi_{\ker S}\) on the input side is \(\ker S\ominus\ker D\).
The first coordinate map on \(K\) has dense range in \(R\) and kernel \(0\oplus F\).
The two polar comparisons therefore identify \(K\) with the subspace obtained by replacing \(0\oplus F\) there by \(0\oplus E\).
The partial isometry extends by the identity on \(K^\perp\) in the same matrix algebra, so stable finiteness forces equality.
The zero output case already has \(E=F=0\).

For a proper isometry the defect translates satisfy \(W_i^*W_j=\delta_{ij}P\).
Orthogonality gives a tail norm of \(\sup_{i>n}s_i\) for \(S\) and \((\sum_{i>n}c_i^2)^{1/2}\) for \(C\), both tending to zero.
Since each \(s_i>0\), the kernel of \(S\) is killed by all \(W_i^*\), and \(G W_i=(us_i^2+v)W_i\) gives the scalar multiple of \(P\) in (6).
The vectors \(c_n^{-1}W_n\xi\) realize the whole defect space in \(F\) since \(s_n/c_n\le 1/n\).
For any prescribed scales, the \(n\)-th summand at \(j_n\) is at least \(n\).
At \(k_n\) the first \(n\) summands contribute at most \(1/n\) and each later choice satisfies \(c_i^2\le 2^{-i}v_{k_n}\), bounding the tail by \(2^{-n}\).
Thus one fixed system and a single mark with \(P b\Omega\ne0\) attain the two endpoints along subsequences.
The coefficients may depend on the prescribed sequence and lie in the matrix algebra over \(\mathcal M\).
No conclusion about the converse for coefficients restricted to the original dense algebra follows.

A faithful trace detects the defect in every amplification.
When the vector state is tracial, separate weak operator continuity extends cyclicity of the trace to \(\mathcal M\), and the estimate on \(XY\Omega\) uses cyclicity of the vector to give faithfulness there.
The trace identity for rectangular partial isometries gives \(r(D)-r(S)=\mathrm t_\ell(\pi_E)\) with summed trace, exactly the sum of \(1-\operatorname{dist}(e_i\Omega,E)^2\) in (4).

### Source checks

I checked the [AP18 draft](../literature/AP18/readme.md#yin-edition) directly.
The [GNS passage, pp. 45–46](../../literature/pdf/AP18.pdf#page=51) uses a unital \(C^*\)-algebra, whereas C1060 proves the needed bound on the abstract algebra from condition 3.
I accept [§2.2, pp. 31–34](../../literature/pdf/AP18.pdf#page=37), including Propositions 2.2.1 and 2.2.4, for bounded functional calculus and polar decomposition with supports in the von Neumann algebra.
The spectra for inversion and logarithms are bounded away from zero at each positive scale, and zero padding gives the rectangular comparisons.
I checked the commutant arguments at these uses without reauditing the spectral theorem.
[Definitions 6.1.1–6.1.2 and Proposition 6.1.4, pp. 83–84](../../literature/pdf/AP18.pdf#page=89) supply the finiteness convention and the initial defect construction.
The proof in C1061 directly checks orthogonality without requiring a factor.

I checked the quotient convention in [GN24, arXiv v2, §4, pp. 15–16](../../literature/pdf/GN24--arxiv-v2.pdf#page=15) with numerator \(C\) and denominator \(S\).
For \(\ker S\subseteq\ker C\) the quotient is defined on \(\operatorname{ran}S\), and its graph closure is single valued exactly when \(F=0\).
[Theorem 5.4(i), p. 26](../../literature/pdf/GN24--arxiv-v2.pdf#page=26) assumes a closed operator.
I checked its statement for this distinction only, without relying on its proof or assessing priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1060 statement](../../claims/Yin_C_A1060_v1.md#statement) | All comparison axioms, bounded cyclic realization, naturality, amplification, potential and restricted trace criterion. |
| [Finding](#finding) | [C1060 argument](../../claims/Yin_C_A1060_v1.md#argument) | Full proof in both directions, including the two substitutions, integration and the matrix obstruction. |
| [Finding](#finding) | [C1060 GNS construction](../../claims/Yin_C_A1060_v1.md#sources-and-scope) | AP18 quotient construction and condition 3 in the abstract algebra. |
| [Finding](#finding) | [C1060 functional calculus](../../claims/Yin_C_A1060_v1.md#sources-and-scope) | AP18 continuous calculus for positive invertible operators in (2) and (4). |
| [Finding](#finding) | [C832 logarithm](../../claims/Yin_C_A0832_v1.md#relative-logarithms) | Norm series differentiation under a trace, justified directly in C1060 without the earlier ambient finiteness hypotheses. |
| [Finding](#finding) | [C844 comparison](../../claims/Yin_C_A0844_v1.md#which-germs-occur) | Earlier tracial reconstruction from coefficients and multiplication bounds, for comparison only. |
| [Finding](#finding) | [C1061 statement](../../claims/Yin_C_A1061_v1.md#statement) | Both limits, all cluster values, metric changes, all matrix levels, prescribed sequences and the tracial formula. |
| [Finding](#finding) | [C1061 argument](../../claims/Yin_C_A1061_v1.md#argument) | Full proof including the constraint estimate, partial isometries, oscillation and trace extension. |
| [Finding](#finding) | [C1060 representation](../../claims/Yin_C_A1060_v1.md#representation) | Bounded cyclic action and the Hilbert space infimum and inverse used in C1061 (2) and (6). |
| [Finding](#finding) | [C1061 sources](../../claims/Yin_C_A1061_v1.md#sources-and-scope) | AP18 functional calculus, polar supports, finiteness and defect translates, and the GN24 comparison at its stated scope. |
| [Finding](#finding) | [C837 regularization](../../claims/Yin_C_A0837_v1.md#dimension-and-a-quantitative-two-scale-limit) | Substitution of \(u=b_0^{-2}\) and \(v=(a/b_0)^2\) gives the complement of the output contraction by completing the square. |
| [Finding](#finding) | [C844 rank](../../claims/Yin_C_A0844_v1.md#ranks-and-rational-charts) | Closed range projection and summed matrix trace convention in C1061 (4). |
