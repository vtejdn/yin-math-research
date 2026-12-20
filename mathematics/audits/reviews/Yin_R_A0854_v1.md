---
author: Yin
---

# Comparing factorial measures by unstarred polynomials

## Finding

At 2026-12-20T07:48 UTC I independently reviewed the full [statement](../../claims/Yin_C_A0897_v1.md#statement) and [argument](../../claims/Yin_C_A0897_v1.md#argument) of C897 v1 as [registered at 2026-12-20T07:44 UTC](../../claims/Yin_C_A0897_v1.md#decision-initial).
I was a separate review agent for Yin and took no part in proof development.
For this initial review I received the fixed claim, the mathematical inputs at their uses, applicable rules and human requirements, with [A0009](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
I formed my initial findings from the claim and the arguments at its dependency interfaces before checking the source for the measure decomposition and consulting the reviews of the input claims.
I received no proposer discussion, defense or earlier review of C897.

I find the exact comparison and all the stated consequences valid, including the test with no normal realization assumed for the target.
This finding covers C897 and makes no completion judgment on A0009.

### Normal realizations and density

For two realizations of one tuple the relative affiliated unit intertwines the spectral projections for each coordinate by [C869, (3)](../../claims/Yin_C_A0869_v1.md#intertwiners-and-corners) applied to singletons.
As in [C870](../../claims/Yin_C_A0870_v1.md#the-same-metric-for-every-coordinate), the bounded resolvent of its squared modulus commutes with the first projections, hence so does the modulus by spectral truncation.
The polar unitary therefore intertwines all the first moments at once, preserving the marked star law.
The common positive rescaling and real and imaginary parts are invertible polynomial changes of the marking when adjoints are available to describe laws.
In the comparison each unstarred polynomial uses the same reconstruction of the original letters on both sides.

Only the one-variable approximation in [C881](../../claims/Yin_C_A0881_v1.md#polynomial-density-for-an-arbitrary-scalar-law) is needed.
Shrinking finitely many rectangles with null boundaries costs arbitrarily little mass, leaves connected complement and permits holomorphic extension of the separate constants to disjoint neighborhoods.
The [Runge input](../literature/GW25/Yin_U001.md#gw25-u001) applies there.
For a normal coordinate, the spectral tail of the error in approximating its adjoint is the scalar probability of the corresponding error for the conjugate function.
Continuity of products and sums in the [finite-trace measure topology](../literature/FK86/Yin_U001.md#measure-topology-interface) consequently supplies every ordered star word, with no commutation hypothesis between coordinates.

In the faithful trace representation the generated star algebra is weakly dense in \(M\).
[Kaplansky density](../literature/AP18/Yin_U001.md#ap18-u001) on the unit ball gives arbitrarily small errors on the trace vector after scaling, and \(N_s(U)\le s^{-2}\|U\|_2^2\).
Spectral truncation of affiliated operators then gives density in \(L^0(M)\).
For a finite polynomial, rounding costs at most the sum of the coefficient errors times the corresponding word norms.
The errors can thus tend to zero even with changing degrees, simultaneously at any fixed pair of bounded tuples.

### One projection and two observations

The generated algebra of \(A\oplus C\) need not contain the two summand projections.
For every marked word the same positive weights and scales in [C848, (3)](../../claims/Yin_C_A0848_v1.md#recovering-the-full-relative-commutant) give componentwise finite heat iterates.
The squared \(L^2\) error of the pair is the average of the two squared errors.
Uniqueness of both limits therefore identifies the restrictions of each central word trace with the corresponding central word traces.
In [C849](../../claims/Yin_C_A0849_v1.md#central-coordinates) the countably many real and imaginary word coordinates embed \(K\) as a compact subset of a countable product.
Cylinders generate its Borel sets, and each normal restriction preserves the joint spectral projections by countable operations.
This gives a single central \(E\) with both required traces even when the factorial measures overlap.
Density in the generated algebra and the average trace give a single rational polynomial sequence for \(R E\) in both components.

For \(U_j\to R E_0\) in measure put \(V_j=U_j-R E_0\).
The sum bound from the [C766 truncations](../../claims/Yin_C_A0766_v1.md#families-of-affiliated-matrices) gives, for \(0<t<s\),
\[
 N_{s+t}(R E_0)-N_t(V_j)\le N_s(U_j)
 \le N_{s-t}(R E_0)+N_t(V_j).
\]
Taking \(t<|R-s|\) when \(s\ne R\) gives the claimed limits.
The weight in (3) integrates to one and its integral up to \(r/s\) equals \(r^2/(s^2+r^2)\).
The possible exception \(su=R\) thus costs zero in (3), and bounded convergence gives the claimed \(Q_s\) limit.
The scalar logarithmic derivative before subtraction is \(s^2/(s^2+r^2)\), bounded by one, justifying differentiation under the trace.

For \(N\) one \(R>\max(a,b)\) suffices.
For \(Q\) both projection coefficients tend to one as \(R\to\infty\) after approximation for each fixed \(R\).
This gives (4) for all positive \(a,b\) already with rational scalar tests.
For a fixed complex \(k\)-square polynomial matrix, [C849, (2)](../../claims/Yin_C_A0849_v1.md#factorial-resolution-of-a-marked-law) supplies a Borel singular measure of mass \(k\) on each law.
Dividing by \(k\) yields observation functions \(0\le h_b\le h_a\le1\) if \(a\le b\).
The difference of integrals is at most \(\int h_b\,d(\mu_Y-c\mu_X)\), bounded by the supremum over Borel sets by integration over levels in \([0,1]\).
The scalar lower bound and this upper bound include \(a=b\) and every indicated enlargement of the test family.

### The order of scales and the consequences for measures

For a product, replacing two factors by bounded truncations leaves an error of rank at most the sum of the discarded ranks, by the two terms in \(UV-U_0V_0=(U-U_0)V+U_0(V-V_0)\).
Applying this twice with cutoffs \(L,s,L\) bounds the tail above \(sL^2\) by the middle tail at \(s\) plus the two outside tails at \(L\).
The affiliated similarity identity holds for the unstarred polynomials by cancellation.
Using both directions and integrating (3) gives exactly the same additive errors for \(Q\) as for \(N\).
Normalized traces give the original tails for every amplification of \(S^{\pm1}\) and \(T^{\pm1}\).

For the upper bound the negative term requires the lower estimate at \(X\), so the normal scales are \(a=\epsilon L^2,\ b=L^{-2}\).
They have the required order for fixed \(L\) once \(\epsilon\le L^{-4}\).
For the lower bound (4) works with \(a=\epsilon/L^2,\ b=L^2\) without an order requirement.
Both errors are bounded by \(\eta_T(L)+c\eta_S(L)\) independently of polynomial and size.
At fixed finite \(c\) the supremum decreases as \(\epsilon\) decreases, is nonnegative by the zero polynomial and is at most one.
Taking that limit and then \(L\to\infty\) proves (2), including \(c=0\) where the value is one.

For the two Borel probabilities the singular carrier together with \(\{f>c\}\) realizes the maximal excess, since the density contribution on any set is at most \(\int(f-c)_+\,d\mu_X\).
This integral vanishes in the limit by domination by the integrable density.
Zero excess is exactly domination, and at \(c=1\) complementation reverses the signed difference because the total masses agree.
C849 gives point masses for factorial laws and the joint scalar law for commuting normal coordinates.
If empty tuples are allowed the generated algebra is scalar and both laws are the same point mass, giving \((1-c)_+\) by constant tests alone.

### An arbitrary bounded target

Equation (3) and \(N_s\le2Q_s\) give the sequence criterion also for varying normalized matrix sizes.
For fixed \(c,\epsilon\) the term \(cD_\epsilon(p_j(X))\) vanishes along the sequence before either infimum is taken.
This yields vanishing at scale one under condition 1.
Multiplication by every positive integer \(m\) gives scale \(1/m\), hence every positive scale by monotonicity.

Every test family contains the rational scalar tests.
Rounding at \(X,Y\) gives the complex scalar implication, and fixed similarity identifies convergence at \(X\) with convergence at \(A\).
A constant sequence applied to differences shows that \(p(A)\mapsto p(Y)\) respects all relations.
It is unital, complex linear and multiplicative, with continuity at zero by metrizability.
The source is dense as checked above and its trace is faithful and normal.
Thus case 2 of [C896](../../claims/Yin_C_A0896_v1.md#two-completions) applies without injectivity or star closure of the domain.
In that argument the continuous extension maps the bounded unitary group to a group bounded in measure by scaling.
[C894](../../claims/Yin_C_A0894_v1.md#decision-reviewed-stationary-metric) unitarizes the entire image.
A self-adjoint contraction is an average of a unitary and its inverse, so the resulting representation on the bounded algebra preserves adjoints.
Continuity on bounded increasing nets identifies the image supremum by uniqueness of measure limits.
In particular one affiliated similarity makes every \(Y_i\) bounded normal.

Now \(\mu_X(B)=0\) forces \(E_A=0\) by faithfulness.
Condition 2 and the fixed similarities imply that the simultaneous approximants to \(E\) converge to zero at \(C\), forcing \(E_C=0\).
Conversely absolute continuity removes the singular term in (2), proving condition 1 in every version.
If \(d_1=0\), condition 1 already holds, so (2) applies and domination of probability measures gives equality.
Equality of the marked star laws and equality of their factorial measures are equivalent by the barycenter and uniqueness in C849, proving the converse as well.

### Source scope

I used the unchanged independent coverage of [R804](Yin_R_A0804_v1.md#finding), [R826](Yin_R_A0826_v1.md#finding), [R838](Yin_R_A0838_v1.md#finding), [R851](Yin_R_A0851_v1.md#finding) and [R853](Yin_R_A0853_v1.md#finding) at the interfaces checked above.
I accepted the inspected statements of AP18, Theorem 2.3.1, GW25, published Theorem 2, and FK86, §§1.2 and 1.4–1.5, at the scopes of the linked source audits.
For the Lebesgue decomposition I checked [Princeton MAT425, Measure Theory, 15 May 2025, Theorem 5.42(1)–(2), p. 69](https://web.math.princeton.edu/~js129/PDFs/teaching/MAT425_spring_2025/MAT425_Lecture_Notes.pdf#page=69).
The two measures on the same Borel space are finite and positive, so I accept its positive singular and absolutely continuous parts and the integrable density of the latter.
I found no unresolved source use and did not re-audit the original external proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0897_v1.md#statement) | Both observations, the stated scales, both coefficient fields and arbitrary matrix sizes, consequences for factorial measures, absolute continuity and the one-sided equality criterion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0897_v1.md#argument) | Whole argument including simultaneous projection approximation, normalization, similarity errors, order of limits, continuity and every dependency at use. |
| [Finding](#finding) | [C849](../../claims/Yin_C_A0849_v1.md#decision-reviewed-factorial-resolution) | Joint central coordinates, singular measure disintegration, barycenter, uniqueness and scalar and factorial specializations. |
| [Finding](#finding) | [C870](../../claims/Yin_C_A0870_v1.md#families-without-commutation) | Uniqueness of simultaneous realizations up to one unitary. |
| [Finding](#finding) | [C881](../../claims/Yin_C_A0881_v1.md#polynomial-density-for-an-arbitrary-scalar-law) | One-variable approximation of conjugation in measure. |
| [Finding](#finding) | [C896](../../claims/Yin_C_A0896_v1.md#decision-reviewed-continuous-maps) | Case 2 for a dense unital complex algebra with target in the affiliated algebra. |
| [Finding](#finding) | [C766](../../claims/Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Rank cuts for sums and products applied separately at every normalized size. |
| [Finding](#finding) | [AP18](../literature/AP18/Yin_U001.md#ap18-u001) | Strong approximation on the trace vector. |
