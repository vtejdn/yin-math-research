---
author: Yin
---

# Products with signed reversal symmetry

## Finding

At 2026-12-16T02:36 UTC a separate agent for Yin independently inspected the whole [F0513 v1 candidate](../../claims/Yin_C_F0513_v1.md#decision-products-candidate), including the examples.
I took no part in proof development and formed the initial findings from the candidate, its mathematical inputs, the Task scope and applicable rules before consulting earlier findings on the inputs.
I received no development dialogue, strategy or proposer defense.
The argument establishes all stated conclusions given the [word criterion](../../claims/Yin_C_F0512_v1.md#statement).
I checked the application of that criterion, whose [candidate decision](../../claims/Yin_C_F0512_v1.md#decision-words-candidate) was still open at inspection.
Acceptance requires that input to be established at this scope.
This review covers the indicated product family within F0012 v4 and makes no Task completion determination.

### Realization and domains

Scalar coordinates of the vector-valued column functions separate every finite-dimensional span, so finitely many of them witness its dimension.
Conversely a realization factors each finite submatrix through the state space.
Since \(T_i f_{v,e}(u)=Q_{uiv}e\), successive composition gives \((T_w f_{v,e})(u)=Q_{uwv}e\).
This checks the word order, including the empty word.
For polynomial data of degree \(l\), all state products of length \(l+1\) vanish in the column realization, making the geometric sum a two-sided inverse everywhere.
The stated zero representation works as well.
For other realizations the domain uses the actual \(H\), even when some states are invisible to the coefficients.

The drift \(I_b\) rules out every shrunk subspace, so the free denominator has finite log determinant and zero kernel.
In the affiliated Schur formula \(D=0,\ C=-X\lambda,\ B=\gamma\), yielding \(X\lambda H^{-1}\gamma\) in that order.
The free Brown probability has finite positive logarithmic moment.
Its potential uses weights \(m+b\) for the normalized numerator log and \(-b\) for the normalized denominator log before dividing by \(m\).
The coefficient of \(z^{mn}\) in the finite determinant is \((-1)^{mn}\det H(W)\).
On exact sizes the finite Schur factorization thus counts precisely the eigenvalues with mass \(1/(mn)\) per multiplicity.
For nonzero polynomials of lower degree the missing roots belong at infinity.

### Word tests and limits

The drift of \(L_z\) has determinant \((-z)^m\), so its removal preserves invertibility over the field exactly on the nonzero-polynomial event.
Direct multiplication gives
\[
 B_{x_j}=z^{-1}\binom{-d_j}{\gamma d_j}
             \begin{pmatrix}0&d_j^{\mathsf T}\lambda\end{pmatrix},
 \qquad B_{y_i}=0_m\oplus T_i .
\]
Every nonzero \(B_{x_j}\) has rank one even if its lower block vanishes.
The unmarked tuple is constant.
The upper diagonal block contributes zero to every nonempty trace.
Contracting successive lower blocks gives \(d_j^{\mathsf T}\lambda T_w\gamma d_k\) for the interval from \(j\) to \(k\), apart from the common \(z^{-1}\).
The reversed interval gives \(d_k^{\mathsf T}Q_{w^R}d_j=-\sigma_w d_j^{\mathsf T}Q_w d_k\), using ordinary transpose.
This equality covers zero factors and empty intervals, including the single marked letter with zero trace by skewness of \(Q_\varnothing\).
The product of the signs around \(x_jv\) is \(-\sigma_v\), its own inverse.
Cyclic rotation gives the required comparison with \(x_jv^R\) at every length.
Words containing a zero coefficient vanish in both orders.
The two tests and the simultaneous gauge therefore give the projective and exact weak conclusions.

The centered kernel extends continuously to the sphere with value zero at infinity in each finite disk norm.
The error is bounded by twice its supremum norm there, including after setting the error to zero off exact sizes.
This proves convergence of each positive moment by dominated convergence even if the success probabilities are small.
Integer radii and exponents suffice for simultaneity by restriction and Hölder's inequality.
For polynomials all sizes are exact, so bounded tests give convergence of mean measures.
The free polynomial is bounded, and with the extra raw diagonal moment bound the polynomial tail estimates apply at the actual degree \(k\).
They give ordinary potentials with every stated norm moment, the simultaneous pathwise tests for \(ka<1\) and mean absolute convergence through \(ka=2\).

### Signed perturbations and examples

Conditioning all used strict uppers to be nonzero has positive probability at each fixed size and preserves their product law with each marginal conditioned separately.
Each triangle uses three distinct independent edge variables, including when one is read in reverse orientation.
The gauge gives \(\rho_{ab,j}=u_a^2/u_b^2\), making each factor measurable in the other two and hence constant under this conditioning.
For \(n\ge3\) all edges are covered, and a single realization of the simultaneous identities fixes compatible phases across colors.
The conditional marginal constants then hold on each individual nonzero event without the joint conditioning.
Zero edges impose no constraint and diagonals in negative-sign colors vanish.
Only the tail of the sequence needs a deterministic gauge.
At size one the identity works, and at size two one may choose the phase ratio measurably by taking a square root from the first nonzero edge, using the identity if there is none.
The simultaneous gauge hypothesis ensures that this choice works in every used color.

For \(n\ge3\) the deterministic phases preserve independence, centering and absolute moments.
In these coordinates the two noise multipliers have squared sum one and moduli at most one.
The strict-upper tail inequality thus bounds the new Lindeberg quantity by four times the sum of the original and Gaussian quantities at half the threshold.
The normalized Gaussian diagonal contributes at most \(2/n\) to the new truncated bound besides twice the old bound.
For each prescribed positive scale, conditioning on the original entries gives a density in the signed real coordinates and \(\det H(0)=1\) excludes an identically zero determinant.
This gives almost-sure exactness for each deterministic sequence under any coupling.
At fixed size the countably many rational scales and analyticity give an almost surely nonzero Taylor form and exactness for all sufficiently small positive scales on that sample.
Projective root continuity after division by the first nonzero power permits a deterministic scale below \(1/n\) with probability below \(n^{-3}\) of distance exceeding \(1/n\).
Summability transfers weak convergence without independence across sizes.
The Taylor order is zero wherever the original numerator polynomial is nonzero.

For the scalar examples the negative singleton has reversal multiplier \(+1\), while the two positive letters in the commutator have multiplier \(-1\).
The exchange matrix gives exactly the odd powers of the negative letter.
The two diagonalized denominator entries \(1\pm s_y\) have no kernel and have spectrum arbitrarily close to zero by the semicircle law.
Their inverses are unbounded.
Independent imaginary-axis densities give almost-sure exactness simultaneously in the countable dimensions by the same nonzero-polynomial argument.

### Sources and prior coverage

I found no missing source input in the new deductions.
I checked the [residual construction](Yin_R_F0063_v1.md#residual-boundedness) and its [formal-series attribution](../literature/Miy22/Yin_U002.md#miy22-u002), the [free affine conclusion](Yin_R_F0395_v2.md#finding), the [Schur calculation](Yin_R_F0398_v1.md#finding), the [kernel and powers](Yin_R_F0397_v1.md#power-tests) and the [Taylor transfer](Yin_R_F0514_v1.md#finding) at their recorded scopes.
The latter supplies the approximation argument after the signed density and truncation checks above.
The [affiliated logarithm rules](../literature/HS07/Yin_U001.md#affiliated-logarithms) and Haagerup and Schultz, Theorem 2.7, as checked in the Schur review, apply in the finite normalized matrix amplifications.
I used those established inputs without a new audit of the original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Products and rational transfer](../../claims/Yin_C_F0513_v1.md#statement) | All hypotheses, exact and projective domains, limits, moments and perturbation quantifiers. |
| [Finding](#finding) | [Hankel realization](../../claims/Yin_C_F0513_v1.md#realization) | Whole argument beginning with the matrix column construction, word order and affiliated Schur evaluation. |
| [Finding](#finding) | [Signed traces](../../claims/Yin_C_F0513_v1.md#trace) | Drift, ranks, reversal signs, both tests and all convergence consequences. |
| [Finding](#finding) | [Signed perturbations](../../claims/Yin_C_F0513_v1.md#noise) | Conditional laws, deterministic gauge, array bounds, exactness and Taylor transfer. |
| [Finding](#finding) | [Examples](../../claims/Yin_C_F0513_v1.md#examples) | Both polynomial examples and the odd rational series with unbounded inverse. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence within size, truncations, variances and arbitrary coupling. |
| [Finding](#finding) | [Word criterion](../../claims/Yin_C_F0512_v1.md#statement) | Both finite tests, gauge and transfer to the affine numerator at the indicated sizes. |
| [Finding](#finding) | [Task scope](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Fixed matrix polynomials and rational realizations in the stated family only. |
| [Finding](#finding) | [Finite residuals](../../claims/Yin_C_F0015_v1.md#2-hankel-rank-and-finite-linear-realizations) | Algebraic column realization and shift order. |
| [Finding](#finding) | [Affine finiteness](../../claims/Yin_C_F0385_v17.md#statement) | Free monic logarithm and injectivity only. |
| [Finding](#finding) | [Schur identity](../../claims/Yin_C_F0394_v1.md#proof) | Affiliated class, normalized weights and Brown probability. |
| [Finding](#finding) | [Kernel](../../claims/Yin_C_F0393_v1.md#kernel) | Uniform centered disk bounds and convergence in all finite local powers. |
| [Finding](#finding) | [Polynomial estimates](../../claims/Yin_C_F0393_v1.md#statement) | Conditional array conclusions under the average raw diagonal bound. |
| [Finding](#finding) | [Taylor approximation](../../claims/Yin_C_F0510_v1.md#noise) | Projective continuity and summable deterministic choice for signed perturbations. |
