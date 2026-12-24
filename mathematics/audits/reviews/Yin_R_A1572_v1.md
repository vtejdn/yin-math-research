---
author: Yin
---
# Rank loss and truncated logarithms for two free factors

## Finding

At 2026-12-24T08:31 UTC I independently checked the full [C1612 proposal](../../claims/Yin_C_A1612_v1.md#decision-initial) dated 2026-12-24T08:29 UTC.
I was an isolated agent outside proof development.
I read the fixed statement and proof, then the prerequisites at their invoked scope, without development discussions, defenses or earlier findings on this proposal.
I find (1)–(3) and the intervening kernel and logarithm conclusions proved as stated.

For a singular value \(x\in[0,1]\) the error in (4) is half the logarithm of \((a+(1-a)x^2)/\max(a,x^2)\).
It vanishes at zero, is bounded by \((\log 2)/2\) and tends pointwise to zero, so finite trace suffices for the limiting comparison.
In (5), \(F-L^2=a(I-L^2)\ge0\), hence \(M^2\le I\).
For \(X=MZ^{1/2}\), the two products \(XX^*,X^*X\) have identical nonzero spectral distributions, and \(\log(1-t)\) vanishes at \(t=0\).
Since \(X^*X\le Z\le(1-a)I\), the logarithms after subtraction from the identity are bounded for every finite \(u\), including \(u=0\).
Undoing the congruence adds \(\mathrm t\log F\) to the traced logarithm, giving the asserted upper bound after multiplication by \(-1/2\).

The padded polar extension lies in \(M_N(\mathcal A_2)\) even when \(Y\) has a kernel.
Clipping \(|Y|\) at one preserves the truncated cost of \(Y\).
The output square decreases in order, so every strict upper spectral count decreases weakly by intersection with the opposite spectral subspace.
Positive counts transfer to the input by polar decomposition, and the common input mass \(h\) accounts for zero.
In C1609 (4) the projection \(WW^*\) has trace \(h\) since \(W^*W=I_h\), and the positive input belongs to the other amplified algebra.
Every ordinary comparison projection is \(VV^*\).
Thus the compression contributes \((h/2)\log(N/h)\), and only the product needs the additional error \((h/2)\log 2\).
The admissible test \(Y=V\) costs zero.

For a convergent subsequence \(V_n\to V_*\) of maximizers at scales \(u_n\to\infty\), the limiting maximum of \(K_{u_n}/u_n\) on the tests is at most \(K_s(AV_*)/s\) for every \(s>0\) by monotonicity and continuity.
Letting \(s\) increase proves attainment of the limiting maximum.
For each fixed \(Y\) the normalized difference tends to \(\nu(AY)-\nu(Y)\), exactly the rank loss.
This avoids exchanging a limit with the supremum over \(Y\), and scaling covers all \(A\), including the trivial case \(A=0\).

Injectivity of all tests forces equality of the nested kernel projections by faithfulness.
Order of the input squares then gives the lower \(J_u\) bound, and increasing the scale commutes with the supremum of \(J_u(AV)\).
For normalized contractions the common kernel term cancels in (5), with both fixed-matrix errors tending to zero.
An infinite \(J_\infty(Y)\) already forces both logarithmic integrals to be \(-\infty\).
For (3), the hypothesis \(m>-\infty\) bounds all normalized test costs by \(-m+h\log\|A\|\).
Restoring \(\|A\|\) adds \(\operatorname{rk}(Y)\log\|A\|\) on the product and \(h\log\|A\|\) on the tests, while positive scaling of \(Y\) shifts the two logarithmic integrals equally.
This gives both signs and constants in (3), also for \(Y=0\) and \(h=N\).

The cited interfaces suffice.
I checked C1609's integral-trace compression, C1065's unitary extension with its AP18 Lemma 6.1.3 locator, and the retained FK52 proof for bounded invertible congruences, where multiplying the normalized trace by the matrix size preserves the identity.
I found no missing substantive source at this scope.
I did not re-audit the primary editions, the full prerequisite proofs or any Task contract.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1612_v1.md#statement) | Full rank optimum, finite truncations, injective tests, infinite limit and determinant class for all indicated sizes and right factors. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1612_v1.md#argument) | Regularized product estimate, polar extension, clipping, free compression, ordinary witnesses, both limits and rescaling. |
| [Finding](#finding) | [C1609](../../claims/Yin_C_A1609_v1.md#decision-reviewed-free-graphs) | Formula (4) for a positive invertible input and a free projection of integer trace with summed corner trace. |
| [Finding](#finding) | [C1065](../../claims/Yin_C_A1065_v1.md#decision-reviewed-scalar-oscillation) | Unitary completion of the polar partial isometry in the finite square amplification. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded invertible congruence in the regularized product argument. |
