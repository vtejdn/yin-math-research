---
author: Yin
---

# Independent review of the sharp error bounds for several free summands

## Finding

At 2026-12-29T19:30 UTC I checked the full statement and argument of [C2425 through its initial decision](../../claims/Yin_C_A2425_v1.md#decision-initial), Git blob `491e9f32f0f2dbc43df5b7a98d9fb4ba8487cdc9`.
I worked as an isolated agent outside proof development, reading the fixed proposal and then its declared inputs without proposer discussion or prior findings on the proposal.
The lower constant is sharp for each \(m\), and the upper constant is sharp uniformly over \(m\) and the algebras.
The commuting improvement and the restriction to invariant metrics are also valid.
I found no mathematical gap.

### Input ranges and common metric

For \(aI\le A_i\le bI\), the regularized resolvent in C2327 converges in norm, as do \(C\) and \(H_i\) by their ordered product formulas.
The limit \(E(R)\) remains invertible, and comparing it with \((bI+H_i)^{-1}\) and \((aI+H_i)^{-1}\) gives \(aI\le C-H_i\le bI\).
Thus (3) and uniform two-sided bounds apply also along the unitary orbits used below.
For general data, continuity and monotonicity of C1816's inner supremum at each fixed \(B\) permit the two infima to commute, even if \(\ell(T)=-\infty\).
A sequence of shifts tending to zero suffices for the commuting case.

In the inverse trial the two Gram products give the same traced logarithm, and the derivative of \(\ell(I+Z^2)\) in direction \(H\ge0\) is \(2\tau(Z(I+Z^2)^{-1}H)\ge0\) for \(Z>0\).
This proves the required monotonicity in \(B\).
The identity \(b_iq_i^{-1}b_i=p_i\) gives \(G_i+G_i^{-1}=B_i^{-1/2}CB_i^{-1/2}\), so (3) implies the stationary equation of C1816.
Conjugating by the displayed unitary gives \(\ell(I+G_i^2)=-\ell(p_i)\), so the terms in \(\ell(p_i)\) cancel in \(M_{B_i}(A_i)\).
The square root comparison now gives (4), with zero excess for the trial bound when the \(p_i\) commute and \(D=\prod_i q_i\).

### Optimization and compression

The order intervals in (5) are weak star compact because they are weak star closed and bounded.
The affine tangents are normal, and the regularizer is strictly concave by faithfulness.
Uniqueness therefore gives an invariant optimizer for invariant data, and the commuting product is invariant directly.
Since \(D\ge b_iW_i b_i\), the compressed gradient at \(2\) is at most \((\epsilon-1)/2\) and that at \(\epsilon\) is the compression of the strictly positive \(\theta_i\).
Inward variations exclude both endpoint atoms.
On the increasing interior spectral projections the entire compressed gradient vanishes by testing against itself.
Strong convergence to the identity gives \(\theta_i=I-\epsilon W_i^{-1}\), hence \(D\ge b_i^2\).
Cyclicity gives \(\sum_i\tau(X_i)=\tau(D^{-1}D)=n\).

The first Schur block is identified with \(D\) by \(U\), preserving the sum trace, and the second after elimination is \(L^{-1}\).
For a triangular factor \(I+tN\) the logarithmic determinant derivative is \(\operatorname{Re}\tau_m((I-tN)N)=0\), since \(N\) is off diagonal and \(N^2=0\), with \(\tau_m\) the sum trace.
This confirms the sign and normalization in (7).
The row \(L^{-1/2}QS^{-*}\) has final projection \(Q\) and initial space \(\ker(US)\).
Its complementary projection has diagonal \(X_i\), while \(V_i^*LV_i=W_i^{-1/2}q_i^{-1/2}q_iq_i^{-1/2}W_i^{-1/2}=W_i^{-1}\).
Thus \(Y_i\ge W_i^{-1}/\|L\|\) and \(Y_i=I-W_i+\epsilon I\) commutes with \(W_i\).
Inverse compression and integration give the stated logarithm inequality for the isometry \(V_iY_i^{-1/2}\).
Adding back \(\sum_i\ell(W_i)\) leaves the scalar error \(x\log(1+\epsilon/x)\le\epsilon\) above \(f(x)\).
The trace error \(mn\epsilon\) vanishes for each fixed \(m\), and \(f(x)\le 2\kappa x\) gives the claimed upper bound.

### Lower bound and sharpness

Base congruences and independent base conjugations keep each summand in its own free algebra.
The former subtract \(\ell(B)\) from the sum's traced logarithm, and the latter preserve each \(M\) by conjugating its trial.
The identity \(E(A_iR)=I-H_iC^{-1}\) and its adjoint give derivative \(\|[C^{-1},H_i]\|_2^2\) in the proposed direction.
The generator is uniformly bounded, as are the two commutator derivatives and the inverse of the rotated sum.
Consequently this derivative tends to zero on any maximizing sequence, whose limiting value dominates the original \(\ell(T)\).

The second derivative of \(F\) is \(\|(I-P)^{1/2}L_iP^{1/2}\|_2^2\).
In the quotient by uniformly bounded sequences vanishing in trace \(2\)-norm, \(H_i=Cq_i\) with commuting factors for this index.
Uniform spectral bounds justify the logarithms there, so \(L_i=\log G_i-\log C-\log q_i\) modulo that ideal.
The tangent contribution and trial penalty leave \(\tfrac12\tau(f(p_i))-\tau(q_i\log C)\), up to a vanishing trace error.
Summing cancels the \(C\) term by (3).
For a pair \(N\pm L\), the change from the original sum of traced \(f\) values to twice the mean's value is nonpositive because the traced second difference of \(x\log x\) decreases from \(N\) to \(I-N\) by logarithm compression.
The squared diameter is summable under farthest-pair averaging, giving convergence to \(I/m\) in trace \(2\)-norm and hence convergence of the traces by polynomial approximation.

For identity summands the scalar derivative is \(x^{-1}(1-m/(1+x^2))\), giving the minimum \(\tfrac12(m\log m-(m-1)\log(m-1))\) per unit trace, precisely the lower endpoint.
For the Fourier frame the spectral Jensen bound has derivative \(p-p^2/(p^2+e^{2s})\) in each \(s\).
The common scalar metric attains equality at \(e^{2s}=p(1-p)\), with value \(f(p)/2\) per vector.
In particular \(d=2,m=3\) gives \(V=\tfrac12\log(4/3)>0\).
Since \(xf'(x)-f(x)=2x+\log(1-x)\) changes sign once inside the interval, ratios \(d/m\) approaching that root give uniform sharpness.

### Sources and limits

The cited C arguments cover the required interfaces in arbitrary finite tracial bases.
The retained FK52 adaptation applies after scaling the trace, also in matrix corners.
I found no missing substantive source for these uses.
I relied on the accepted subordination inputs and the retained source inspection without reauditing the original papers or the full dependency chains.
This finding concerns the analytic Claim alone and establishes no group-ring determinant bound or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2425_v1.md#statement) | Both bounds, extended values, two summands, commuting and invariant variants, and both optimality assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2425_v1.md#argument) | Whole proof through the sharp examples, including diffuse optimization, complementary compression, rotations and pair averaging. |
| [Finding](#finding) | [C1816](../../claims/Yin_C_A1816_v1.md#decision-reviewed-general-base) | Inverse trials, continuity, stationary maximization and the exact sum formula for two variables. |
| [Finding](#finding) | [C2327](../../claims/Yin_C_A2327_v1.md#decision-reviewed-sharp-intervals) | Common resolvent perturbations and traced logarithm in (6), including passage to zero shift for strictly positive data. |
| [Finding](#finding) | [FK52 U001](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Traced differentiation and bounded multiplicativity with finite trace and corner normalizations. |
