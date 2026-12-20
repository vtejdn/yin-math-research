---
author: Yin
---
# Uniform comparison on irreducible matrix blocks

## Finding

On 2026-12-20T15:01 UTC an independent agent for Yin checked the full [statement](../../claims/Yin_C_A0968_v1.md#statement) and [argument](../../claims/Yin_C_A0968_v1.md#argument) of C968 as registered in its [initial decision](../../claims/Yin_C_A0968_v1.md#decision-initial) at 2026-12-20T14:58 UTC.
The reviewer had no part in proof development and received the fixed claim, its mathematical inputs, the applicable rules and the [Task contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
No proposer discussion, defense or earlier review of this claim was provided.
The equivalence, recovery of masses and uniform bounded quotient conclusion all hold.
This review concerns mixtures with (1) and the alphabet including adjoints.
It leaves the general Task open.

### Realizations and uniformity

Stabilization of the word span implies left invariance under the full alphabet, so starting at dimension one the span is full by length \(d^2\) on \(\mathcal I_d\).
The full rank test on the resulting finite list is Borel.
The algebra of bounded fields is the countable von Neumann direct sum of matrix algebras over the respective scalar \(L^\infty\) spaces modulo null sets.
The integrated normalized trace is faithful and normal, and weighting each copy by \(d/n\) gives the ambient normalized trace.
Cutting off the matrix norm gives increasing central projections tending to the identity for any finite measurable matrix field.
Products and adjoints therefore agree with fibrewise operations, and the pointwise limit of \((T^*T+\eta I)^{-1}T^*\) as \(\eta\downarrow0\) gives a measurable relative inverse, including on singular fibres.

I checked the use of [C958](../../claims/Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) for the first diagonal entry of a projected solution space.
In [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) the two equations for the inverse put the output on the initial support and determine its image on the final support, with the [JZ19 convention](../literature/JZ19/Yin_U001.md#regular-closure-definitions).
They apply fibrewise to these affiliated inputs.
Retaining only the output of the graph gives the image, and introducing intermediate variables gives fixed affine sizes at fixed \(H,d,l,g\).
In C958 the supremum at that size controls both the large penalty limit and the subsequent auxiliary coordinate scaling limit at each index.
The latter graph projections converge pointwise with norm at most one, sufficient here also by integration, consistently with the [finite trace measure topology](../literature/FK86/Yin_U001.md#measure-topology-interface).
The linear coefficient in the retained coordinate direction \(D=E_{11}\) gives minus the required trace, the order one case of [C832](../../claims/Yin_C_A0832_v1.md#constant-directions-and-the-graph-of-the-generators).
The higher order remainder after division by the parameter is uniformly small by the fixed input width.
No bound on the inverse norms or rate of fibrewise convergence is needed.

### Selection and normalized trace

The two adjacent matrix units in the padding force both indices of the unit in each alternating position.
Distinct pairs therefore leave just the identity permutation, also for one slot.
Expansion in words gives all \(E_{rs}\) in the span of the outputs.
Their common kernel is zero, so \(Q_h\) has full support up to order equal to the square of the block size and vanishes above it by alternation, throughout the truncated range.
This includes the upper endpoint \(d=H\).

At size \(d\), left multiplication on the \(d\) columns has determinant \(\det(I+tA)^d\).
Its linear coefficient is \(d\operatorname{Tr}A=d^2t_w\), so the sum in the extraction formula equals \(d^2t_w Q_h\).
The selected column thus has scalar entries \(p,q\) at size \(d\) and vanishes at the other truncated sizes.
The first diagonal entry of the image projection gives (2), including zero for the zero column.
Regardless of the selector on larger blocks, this entry lies between zero and the identity.
The total error there is bounded by the sum of the two tail masses, uniformly over coefficients, before sending \(H\) to infinity.

### Quotients and reverse comparison

The constant pair \(1,0\) tests each mass.
For \(q\ne0\) the first fraction in the difference quotient has the form \(u/(1+u)\) with \(u=|1+tz|^2\).
Its derivative at zero is \(\operatorname{Re}z/2\), with second derivative uniformly bounded near zero for \(|z|\le C\).
At \(q=0\) both tests vanish almost surely by the numerator condition.
The two subprobabilities give a uniform integrated error \(O_C(|t|)\) after division by \(t\), and replacing \(p\) by \(-ip\) tests the imaginary part.

For \(D(t)=\det(I+tK)\), expanding \(D'/D\) on the eigenvalues at zero gives the stated recursion.
Each \(\operatorname{Tr}K^u\) is linear in normalized word traces of length at most \(2u\), absorbing the factor \(d\) into the coefficients.
Thus \(l=2sd\) suffices for both polynomials in \((sd-D'(1)/D(1))/d\) written over a common denominator.
Here \(D(1)\ge1\) and each of the \(sd\) eigenvalues contributes at most \(1/d\) to the slope.
Summing the fixed-size estimates first leaves at most \(s\) times the combined tail mass.

### Source check

The first display in the proof of [KSV18, Proposition 2.3](../../literature/pdf/KSV18--arxiv-v2.pdf#page=7) is the alternating polynomial before adding the two outer factors.
I checked the [Bel04 record](../literature/Bel04/readme.md#yin) against the [English edition, pp. 1709–1710](../../literature/pdf/Bel04--english.pdf#page=7).
Theorem 1.5(b), (6), with \(Z_1=A,\ Z_2=I_d\), gives exactly the ordinary trace multiplier above, also displayed in (4).
Both attributions match the direct calculations.
No proof of the surrounding external results was required or re-audited.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0968_v1.md#statement) | Both uniform comparisons, tail hypothesis, weights, full adjoint alphabet and bounded quotients with the zero convention. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0968_v1.md#argument) | Whole proof including measurable fields, the projected system interface, dimension selection, trace extraction, tail bounds, difference quotients, determinant calculation and source attributions. |
