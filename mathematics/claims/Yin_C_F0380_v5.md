---
author: Yin
---

# A real algebraic curve contains all exceptional nonreal pulse centers for a critical positive first factor

<a id="statement"></a>
## Prescribed centers for a general selfadjoint second factor

Take \(P=(\alpha+x_1)B\) with \(\alpha\ge2\) real and \(B\) any real-coefficient formally selfadjoint polynomial.
For the original independent critical-or-bounded real Wigner colors and finite-second-moment diagonals of the [restoration theorem](Yin_C_F0380_v3.md#statement), there is a nonzero polynomial \(D(a,b)\) over the field generated over \(\mathbb Q\) by \(\alpha\) and the coefficients of \(B\), depending on the polynomial model alone, with the following property.
At every prescribed \(z=a+ib\), \(b\ne0\), \(D(a,b)\ne0\), the ordinary normalized logarithm converges in probability through all dimensions to \(u(z)=\log\Delta(P(s)-z)\).
It converges almost surely to that value on a deterministic dyadic subsequence under every size coupling, and its full almost-sure limsup equals the same value.
These are statements for each fixed point.
No sign symmetry of \(B\) is assumed.
Apart from finitely many horizontal lines, each horizontal line away from the real axis has at most finitely many exceptional points, and the same finite-fiber assertion holds away from finitely many vertical lines.

The exact set of upper-half-plane centers reached by a free first-color pulse, and its reflection in the lower half-plane, are semialgebraic over the same field.
For real algebraic \(\alpha\), coefficients of \(B\), \(a\), and nonzero \(b\), membership in this exact set is decidable by real quantifier elimination.
This tests the sufficient free-pulse hypothesis for the original model. At a positive test for a resonance the value of the original determinant is still a separate question.

<a id="argument"></a>
## A finite real formula for the limiting vacuum inverse

Use the [word-chain construction and finite-rank pulse](Yin_C_F0380_v3.md#argument) with \(L_z=C_0(z)+\sum C_js_j\), its square coefficient matrices and its auxiliary unit triangular pivot.
The matrices have coefficients in the stated field together with \(i,a,b\).
The positive free first factor makes \(P(s)-z\) and hence \(L_z\) invertible for every \(b\ne0\).
With \(M(z)=(\operatorname{id}\otimes\tau)(L_z^{-1})\), the determinant
\[
           p_z(t)=\det(I+t C_1 M(z))
\]
vanishes exactly when \(z\) is an eigenvalue of \(P(s_1+tP_\Omega,s_2,\ldots)\).
Indeed the perturbation of \(L_z\) on the vacuum channels has finite rank, so singularity of the displayed matrix is equivalent to a nonzero kernel of the perturbed \(L_z\) by the finite-rank inverse identity.
Conversely an eigenvector of the pulsed product lifts through the triangular pivot to the kernel of that linearization.

To specify \(M(z)\) use the Hermitian doubling \(H_z=\left(\begin{smallmatrix}0&L_z\\L_z^*&0\end{smallmatrix}\right)=H_0(z)+\sum H_j s_j\).
For \(v>0\), the [affine Dyson uniqueness theorem](Yin_C_F0119_v1.md#resolvent-existence-and-pointwise-uniqueness) makes \(G=(\operatorname{id}\otimes\tau)((iv-H_z)^{-1})\) the unique solution of
\[
 (ivI-H_0(z)-\sum H_j G H_j)G=I,\qquad -\operatorname{Im}G>0 .
\]
This is a finite real polynomial system using real and imaginary parts and leading principal minors of the Hermitian imaginary part.
As \(v\downarrow0\) its lower-left block converges in norm to \(-M(z)\), by invertibility and the resolvent identity.
The graph of \(M\) on \(b\ne0\) has a first-order formula over the coefficient field: for every \(\epsilon>0\) there is \(\delta>0\) such that at \(0<v<\delta\) every solution above has lower-left block within \(\epsilon\) of \(-M\) in squared Euclidean coordinates, with squared tolerance \(\epsilon^2\).
Consequently this graph and the graph cut out by \(p_z(t)=0\), \(b>0\), are semialgebraic by the same [real quantifier elimination](Yin_C_F0195_v2.md#argument) as in the uniform singular-value count.

<a id="curve"></a>
## One upper-half-plane value per pulse amplitude

On the real Fock representation the first factor \(A_t=\alpha+s_1+tP_\Omega\) has negative index at most one because its restriction as a quadratic form to \(\Omega^\perp\) is nonnegative.
The second factor \(B_t=B(s_1+tP_\Omega,s_2,\ldots)\) is selfadjoint.
Writing \(S=|A_t|^{1/2}\), \(J=I-2\mathbf 1_{(-\infty,0)}(A_t)\), any nonzero eigenvalue of \(A_tB_t=S(JSB_t)\) is an eigenvalue of \(J(SB_tS)\), by applying \(JSB_t\) to its eigenvector.
Distinct upper-half-plane eigenvectors of \(J(SB_tS)\) span a totally isotropic space for the form of \(J\), as follows by pairing their equations and using selfadjointness of \(SB_tS\).
Projection onto the negative space is injective there, so [there is at most one distinct eigenvalue in the upper half-plane](Yin_C_F0380_v2.md#argument) for each real \(t\).

The semialgebraic set of triples \((t,a,b)\), \(b>0\), \(p_{a+ib}(t)=0\) therefore has fibers of size at most one over \(t\).
In a cylindrical cell decomposition starting with \(t\), every cell above an interval of amplitudes is a section in both subsequent coordinates: a sector in either coordinate would give more than one pair over the same \(t\).
Over a point of the first decomposition there is at most a point.
The triple set has dimension at most one, and so does its projection to \((a,b)\) by the [dimension inequality for semialgebraic projections](../audits/literature/Cos00/readme.md#dimension-under-projection).
Equivalently each of the finitely many curve cells projects to a semialgebraic path with dimension at most one, after subdivision into smooth semialgebraic pieces.
Real conjugation gives the lower-half-plane set by reflection.
Their union \(E\) has empty interior.
In a quantifier-free description of \(E\) over the coefficient field remove all identically zero polynomials.
At a point where none of the remaining polynomials vanishes, all signs in the description are locally constant.
Such a point cannot belong to \(E\), since that would give interior.
The product of the finitely many nonzero defining polynomials, or the constant one for the empty set, supplies \(D\).
Only finitely many horizontal or vertical lines can divide a nonzero bivariate polynomial; on every other such line its nonzero specialization has finitely many roots.
For algebraic data effective real quantifier elimination applies also directly to membership in \(E\).

At each fixed \(z\notin E\) with nonzero imaginary part the first-color pulse criterion is satisfied, and the [whole-law return](Yin_C_F0380_v3.md#return) gives all three probabilistic conclusions.
If the first upper law is bounded even this pulse test is unnecessary.

## Current assessment
[Selected decision](#decision-curve-reviewed)

## Assessment history

### Decision curve-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T21:28 |
| status | open |
| reason | The finite Dyson formula and the one-negative-direction bound restrict all exceptional nonreal centers, with an effective fixed-point test for real algebraic coefficients. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Prescribed centers outside one real algebraic curve](#statement) | Critical-or-bounded colors, fixed general real selfadjoint second factor and every allowed cross-size coupling. |
| argument | [Finite formula](#argument) | Exact real description of the vacuum resolvent under Hermitian doubling and the finite-rank eigenvalue detector. |
| support | [Dimension and original-law conclusions](#curve) | Single-point upper fibers, semialgebraic projection, finite line sections and quantifier elimination. |
| dependency | [Critical restoration](Yin_C_F0380_v3.md#statement) | Whole-law passage under the free-pulse hypothesis. |

### Decision curve-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T21:31 |
| status | proved |
| reason | The finite Dyson formula defines the exact pulse set, whose upper fibers over real amplitudes contain at most one point. Its algebraic container gives original-law convergence at the stated prescribed centers. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exceptional curve and ordinary determinants](#statement) | General real selfadjoint second factor, critical or bounded colors and prescribed nonreal centers. |
| argument | [Finite Dyson formula](#argument) | Both directions of the pulse test and its expression over the coefficient field. |
| support | [Dimension and true-law comparison](#curve) | One-point amplitude fibers, line intersections and admission of each nonresonant center. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0386_v5.md#exceptional-curve-whole-proof) | Resonance equivalence, real parameters, quantifiers and restoration. |
