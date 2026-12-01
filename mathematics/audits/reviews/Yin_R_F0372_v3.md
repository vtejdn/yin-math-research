---
author: Yin
---

# Review of the fixed-point determinant along a variance-preserving arc of Wigner laws

<a id="entry-law-arc-whole-proof"></a>
## Independent whole-proof finding

At 2026-12-01T17:55 UTC a separately assigned agent acting for Yin checked the [fixed candidate](../../claims/Yin_C_F0365_v3.md#statement) and its necessary mathematical interfaces.
The reviewer worked on a different polynomial problem and had no substantive development context for this interpolation proof.
The current proof and its scope were read before inspecting its dependencies, without consulting the exploration draft, development dialogue, author explanations or previous findings on this revision.
The argument establishes the stated conclusions.

The independent raw coordinates of \(X(t)\) inherit centering and the original normalization because \((1-t^2)^2+4t^2=(1+t^2)^2\); the diagonal law is centered with finite second moment and \(Y,Z\) stay independent of this color.
At the bounded base point \(t=0\) the first color is exactly the zero-diagonal sign matrix.
The bounded-first-color theorem applies to \(B=RY+YR+ZYZ\), including arbitrary admissible second moments for the other colors, at the nonreal shift \(i\).
In particular finite base logarithms close to the free value have probability tending to one along dyadic sizes, permitting deterministic thresholds tending to zero.
This anchor uses the already reviewed bounded-first-color theorem at its specified scope.

On the free side, an orthogonal combination of \(r,h\) is semicircular and free from \(y,z\).
For real \(t\), the nonzero spectrum of \(ab\) agrees with that of the selfadjoint \(a^{1/2}ba^{1/2}\) with \(a=2+x(t)\ge0\), so \(i\) belongs to its resolvent even when \(a\) has no bounded inverse.
The two denominator powers clear every occurrence of \(X(w)\), giving an everywhere-defined operator polynomial of parameter degree at most four and physical degree at most four.
Norm-continuity and compactness give an open connected neighborhood of the interval with the required inverses and no zeros of \(d\).
On it the traced derivative of \(\log(B^*B)\) gives the real part of the holomorphic one-form \(\tau(B^{-1}B')\,dw\), proving local harmonicity without requiring a global logarithm.
The free value on the interval differs from the fixed target by exactly \(2\log d(t)\).

For each fixed complex \(w\) the canceled expression is a fixed scalar polynomial of the four selfadjoint colors.
The known \(L^1\) convergence of each positive regularization bounds its expected positive excess over \(f(w)\) by the free regularization error in the limit.
Letting the regularization decrease to zero proves the claimed upper control, even on a finite sample with zero ordinary determinant.
The pathwise version with countably many regularizers supplies the whole-sequence upper bound at each prescribed real \(t\) under arbitrary cross-size coupling.

For \(|w|=1\), replacing all four physical inputs by spectral clips of norm \(L\ge1\) bounds the polynomial norm by \(C(1+L)^4\) uniformly, including at the canceled denominator zeros.
The rank of the difference from the original polynomial is bounded by a fixed multiple of the total count of removed input eigenvalues.
Integrating the resulting upper count at threshold \(16CL^4\) against \(4\,dL/L\) gives the stated uniform bound in terms of normalized input \(\log^+\) moments.
Their expectations are bounded by the finite second moments.
Jensen's circle mean at the origin bounds the conditional circle mean below by the retained base value.
These two controls ensure bounded conditional constants on conditioning events of probability tending to one.

At retained samples the determinant is a nonzero polynomial of degree at most \(4N\).
Homogeneous zero divisors count any degree loss as roots at infinity; this gives conditional mean measures with constant total mass four after the \(1/N\) normalization.
Ordinary factorization and the unit-circle mean identity remove the leading coefficient in favor of the controlled circle mean.
The normalized logarithmic kernel is upper semicontinuous and bounded above on each compact parameter disk times the sphere, with value zero at infinity and an allowed value of minus infinity on the finite diagonal.
Its logarithmic singularity has uniformly vanishing clipped planar \(L^1\) tail over compact zero locations, and its tail for large \(|\zeta|\) tends uniformly to zero on compact \(w\)-disks.
Thus weak subsequential convergence of the measures and convergence of the circle means give the asserted local \(L^1\) convergence of their potentials.
Pointwise upper bounds yield the almost-everywhere upper bound for the limit on \(G\); the submean inequality upgrades it everywhere.
Portmanteau at the retained origin gives the reverse inequality there, with the correct upper-semicontinuous sign.
The subharmonic maximum principle on connected \(G\), followed by the distributional Laplacian, gives zero limiting zero mass in \(G\).

A compact cutoff equal to one on a neighborhood of the interval now has conditional masses tending to zero.
Choosing summably small masses along one further deterministic subsequence gives a finite measure \(\sigma\), independent of the test value \(t\).
The finite-energy argument bounds the exceptional set where its negative logarithmic potential is infinite by a polar set, including possible atoms of the individual conditional zero measures.
Off this set, Tonelli makes the negative-part contributions of the near-interval measures summable, while their bounded terms tend to zero.
On the complementary part the kernel is jointly continuous for \(t\) in the interval and the zero location on the whole sphere, giving uniform convergence there.
The conditional mean thus converges at each retained \(t\).
The mean absolute deviation identity combines this two-sided mean information with the vanishing positive excess and \(\Pr(A_N)\to1\), yielding unconditioned convergence in probability at each such \(t\).
The single-size laws of \(X(t),Y,Z\) suffice for this conclusion.
The marginal criterion with the pathwise upper bound supplies the almost-sure limsup in every coupling, also for couplings of those three inputs given without a simultaneous realization of the four auxiliary colors.

In the example, \(\sum_{k\ge1} k^2 k^{-4}<\infty\) and \(\sum_{k>r}k^{-4}\) has order \(r^{-3}\).
For every fixed \(t>0\), the nonzero scaling of \(H\) and bounded sign translate preserve this tail order and pure atomicity.
The spectral argument is at the fixed point \(i\); the polar exception concerns the entry-law parameter and may include \(t=1\).
The older microscopic residual formula at that endpoint and the word-chain normalization by \(1/m\) have exactly their indicated scopes.
The proof gives neither all-\(t\) validity nor a solution of the unrestricted scalar or matrix Task.

The source interfaces used here are the recorded finite-tracial traced derivative, the stated bounded-color and regularization results, and the finite-energy criterion underlying the polar-set estimate.
Their hypotheses were checked at the sites of use.
The nonzero-spectrum identity, elementary polynomial and subharmonic potential arguments, compactness of positive measures of fixed mass on the sphere and the marginal extraction were checked directly.
No new comparison theorem for changes in atomic entry laws or unregularized determinant expectation is presumed.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Entry-law arc whole proof](#entry-law-arc-whole-proof) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Entry-law arc whole proof](#entry-law-arc-whole-proof) | [Exact statement](../../claims/Yin_C_F0365_v3.md#statement) | Laws, common subsequence, deterministic polar exception, fixed shift, coupling quantifiers, atomic example and auxiliary normalization. |
| [Entry-law arc whole proof](#entry-law-arc-whole-proof) | [Free parameter logarithm](../../claims/Yin_C_F0365_v3.md#free) | Degree, spectrum, complex neighborhood, harmonicity and physical normalization. |
| [Entry-law arc whole proof](#entry-law-arc-whole-proof) | [Base value and upper controls](../../claims/Yin_C_F0365_v3.md#anchor) | Conditioning, regularized positive excess, fixed-point upper bound and uniform circle mean. |
| [Entry-law arc whole proof](#entry-law-arc-whole-proof) | [Conditional parameter zeros](../../claims/Yin_C_F0365_v3.md#zeros) | Normalized divisor mass, Jensen identity, sphere compactness, local convergence and harmonic contact. |
| [Entry-law arc whole proof](#entry-law-arc-whole-proof) | [Deterministic exceptional set](../../claims/Yin_C_F0365_v3.md#extraction) | Subsequence refinement, capacity, conditional mean absolute convergence and all-coupling passage. |
| [Entry-law arc whole proof](#entry-law-arc-whole-proof) | [Bounded first color](../../claims/Yin_C_F0361_v1.md#statement) | First case at \(R\) with zero diagonal, arbitrary \(Y,Z\) under the two-moment assumptions and dyadic sizes at \(i\). |
| [Entry-law arc whole proof](#entry-law-arc-whole-proof) | [Regularized potentials](../../claims/Yin_C_F0186_v4.md#regularized-potentials) | Expected and pathwise bounds for the canceled fixed complex-coefficient polynomial. |
| [Entry-law arc whole proof](#entry-law-arc-whole-proof) | [Polar estimate](../../claims/Yin_C_F0358_v4.md#polar) | Finiteness of the negative logarithmic potential of a finite measure outside a polar set. |
| [Entry-law arc whole proof](#entry-law-arc-whole-proof) | [Marginal criterion](../../claims/Yin_C_F0190_v1.md#coupling-criterion) | All-coupling limsup at a finite free target from the fixed-parameter upper bound and a favorable sequence of marginals. |
| [Entry-law arc whole proof](#entry-law-arc-whole-proof) | [Finite-tracial derivative](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Traced differentiation on the invertible region, applied to \(B^*B\). |
| [Entry-law arc whole proof](#entry-law-arc-whole-proof) | [Word-chain transfer](../../ledger/Yin_L_F0061_v2.md#linearization-transfer) | Finite and free normalized logarithms at the same fixed spectral point. |
