---
author: Yin
---
# Entropy comparison by ordering disagreements last

## Finding

At 2026-12-24T11:24 UTC I independently checked the complete statement, argument and equality example of [C1641 v1 through the initial decision](../../claims/Yin_C_A1641_v1.md#decision-initial) for Yin.
I was outside proof development and received the fixed proposal in isolation, with access to its mathematical prerequisites and the applicable rules.
I read the proposal and checked the cited inputs at their uses without proposer discussions, defenses or prior findings on this submission.
The proof passes for the stated conditional laws on every countable group.

### The logarithm estimate

Both \(J\) and \(1-J\) dominate \(D\), and the diagonal factors commute with the pattern projection.
Thus for \(Z=Z_K(X)\) and strictly positive spectral margins the exact factorization is
\[
 Z_J(X)=\sqrt R\, Z\,\Gamma^{-1/2} C\Gamma^{1/2}\sqrt R .
\]
All diagonal factors here are boundedly invertible at fixed \(\alpha\).
Congruence of \(\operatorname{Re}Z\ge Z^*Z\) by \(Z^{-1}\) gives \(\operatorname{Re} Z^{-1}\ge1\).
Consequently the congruence of \(C\) by \((1+\Gamma)^{-1/2}\) has real part at least one, as does its adjoint.
It is invertible with absolute value at least one.
Multiplicativity therefore gives \(\ell(C)\ge\mathrm t\log(1+\Gamma)\), while the two outer factors contribute \(\mathrm t\log R\).
Since \(R(1+\Gamma)=1-D\), this gives \(\ell(Z_J(X))\ge\ell(Z)+\mathrm t\log(1-D)\), with the inequality reversed on passing to costs in (3).
For \(K_r\to K\) the bits stay fixed, as required by C1631 (5).
The corresponding \(J_r\) keep margin \(\alpha\), so their pattern matrices have inverse norms at most \(1/\alpha\) and the logarithms converge in norm.

### The two orders

The conditional disagreement probabilities have covariant versions by stationarity and countability.
Flipping \(Y\) on the background event \(d_i>1/2\) preserves its past information given the background and original order, and complements its current conditional probability there.
This preserves both relevant binary entropies.

In the principal minor expansion of \(\det J[F,F]\), the coefficient of \(\det K[A,A]\) is \(\prod_{i\in A}R_{ii}\prod_{i\in F\setminus A}D_{ii}\).
This matches the conditional inclusion probability after independent flips.
The current flip remains independent after observing any finite pattern elsewhere, so both reference probabilities lie in \([D_{ii},1-D_{ii}]\).
Positive margins give the predictor limits for every past pattern in C1631, including those selected by the fields themselves.
The agreement-first order is jointly stationary, which suffices for C1631 (3).
At agreements the observed pasts coincide, hence so do the predictors.
Elsewhere their ratio is at most \((1-D_{ii})/D_{ii}\).
Conditioning this log bound on the background yields the factor \(d_i\).
Only the original independent order enters C1631 (1), with equality for \(X\) and the upper bound for \(Y\).
The clipped expression is \(-d_i\log D_{ii}-(1-d_i)\log(1-D_{ii})\).
At the lower cutoff the first term is at most \(-\alpha\log\alpha\), and the upper cutoff stays away from zero.
Between the cutoffs the expression is \(H(d_i)\), so bounded convergence applies even at \(d_i=0,1/2\).

### Marginal laws and sources

Reversing the original coupling gives the absolute bound when both conditional laws are determinantal.
C1638 (1) preserves each marginal given the same background, so adjoining an independent order preserves the entropies in this new coupling.
The capped binary entropy is concave and nondecreasing, majorizes binary entropy on \([0,1]\), and gives (2) by averaging over the background and a uniform root type.
For \(K=0\) and \(L=p\,1\) the entropy difference is \(nH(p)\) and the trace distance is \(np\), giving equality throughout \(0\le p\le1/2\).

The cited inputs cover the substantive uses.
I checked the invoked arguments of C1631 and the conditional coupling interface of C1638 as established inputs.
The recorded HS07 author edition, Propositions 2.5–2.6 on p. 7, supplies multiplicativity for the bounded invertibles used here after normalizing the trace by \(n\) and rescaling the logarithm.
I found no outstanding source issue at this scope and did not re-audit the original external proof or the full chain behind the coupling.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1641_v1.md#statement) | Both entropy comparisons, sitewise and summed trace bounds, and scalar equality over the full stated range. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1641_v1.md#argument) | Complete proof including the logarithm estimate, fixed-pattern limits, order changes, clipping and recoupling. |
| [Finding](#finding) | [C1631](../../claims/Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Reference predictors on arbitrary pasts, jointly stationary cost identity, fixed-pattern regularization and original-order entropy comparison. |
| [Finding](#finding) | [C1638](../../claims/Yin_C_A1638_v1.md#decision-reviewed-invariant-coupling) | Existence of a stationary coupling with both prescribed conditional laws and the conditional bound (1). |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Multiplicativity of the full determinant for bounded invertibles and scaling to the root sum trace. |
