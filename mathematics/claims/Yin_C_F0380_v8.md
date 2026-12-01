---
author: Yin
---

# Ordinary critical Wigner determinants at prescribed points in the free resolvent

<a id="statement"></a>
## Arbitrary fixed matrix and scalar polynomials

Fix independent real Wigner colors with the original critical-or-bounded upper laws and arbitrary finite-second-moment diagonals of the [whole-dyadic theorem](Yin_C_F0380_v6.md#statement).
Let \(P\) be any fixed \(q\)-square matrix polynomial with complex coefficients, including \(q=1\), and \(\mathcal O=\mathbb C\setminus\sigma(P(s))\) for standard free semicirculars.
For each unbounded color \(j\) and real \(t\), let \(P_{j,t}\) be the actual free polynomial with that color replaced by \(s_j+tP_\Omega\) on the Fock vacuum.
At every specified \(z\in\mathcal O\) which is not an eigenvalue of any such \(P_{j,t}\),
\[
 {1\over qN}\log|\det(P(W_N)-zI)|\longrightarrow
     (\operatorname{tr}_q\otimes\tau)\log|P(s)-zI|
\]
in probability through all dimensions and almost surely along all dyadics, with the same full almost-sure limsup under every cross-size coupling.
For affine \(P\) this is a class of the original [matrix contracts](../tasks/Yin_T_F0013_v1.md#contract), including center zero whenever it passes the two tests.
For scalar \(P\) it gives the [prescribed-point conclusion](../tasks/Yin_T_F0014_v1.md#contract).
There is no symmetry assumption on \(P\), and the tests impose no sign restriction on the real or imaginary parts of \(z\).

There is one nonzero bivariate polynomial \(D\) over the field of the real and imaginary parts of the coefficients of \(P\) such that **every** \(z=a+ib\) in the unbounded connected component of \(\mathcal O\) with \(D(a,b)\ne0\) passes the pulse test.
The entire two-part test (free invertibility and absence of real-amplitude free pulse eigenvalues) at a prescribed algebraic complex point is decidable for real algebraic coefficient data.
If all upper laws are bounded the pulse test is empty on all of \(\mathcal O\).
For \(P=AB\) with formally selfadjoint matrix polynomials and \(A(s)\ge0\), the criterion and the polynomial container apply throughout the nonreal plane, allowing a kernel of \(A(s)\) and without positivity on all operator tuples.

<a id="argument"></a>
## A bounded genuine Wigner comparison for a free resolvent gap

Let \(z\in\mathcal O\) and let \(F=(P-zI)^*(P-zI)\); the free law has a positive spectral gap above zero in the sense \(\sigma(F(s))\subset[\delta,\infty)\) for some \(\delta>0\).
Use the usual zero-diagonal strict-upper normalized Wigner colors \(V_{j,h}\) obtained from the *unconditional original* entries by clipping to zero above a fixed large raw \(h\) and dividing by the remaining standard deviation \(\sigma_{j,h}\).
For bounded colors take \(h\) above their upper supports and \(\sigma_{j,h}=1\).
For the unbounded symmetric laws this clipping preserves centering, \(\sigma_{j,h}\to1\), and the missing second moment is \(O(h^{-1})\).
Each size of the tuple \(V_h\) has the bounded independent real Wigner laws required in [Anderson's matrix polynomial spectral inclusion](../audits/literature/And13/Yin_U001.md#and13-u001).
In particular, for fixed \(h\),
\[
 \Pr\{\lambda_{\min}F(V_h)<\delta/2\}=O_{h,F,\delta}(1/N).
\]
Here one needs a marginal estimate for arbitrary size couplings: use the [bounded-case cutoff count in Section 2.5.3](../audits/literature/And13/readme.md#bounded-gap-count), with a smooth nonnegative cutoff equal to one on \([0,\delta/2]\) and supported away from the free spectrum.
The count concerns the eigenvalues in a fixed bounded interval, so large outlying eigenvalues elsewhere do not affect it.
Equivalently the paper's cutoff equal to one also on other straying portions of a compact interval gives the same upper bound.
Original \(V_h\) at each size shares that marginal, irrespective of how the original model couples dimensions.
The bounded zero-diagonal norm guard \(\|V_{j,h}\|\le3\) has summable dyadic failure by [bounded-product concentration](Yin_C_F0380_v6.md#argument).

<a id="conditional-small"></a>
## Operator distance to the true conditional-small background

In each unbounded color use the original raw variable as the conditional-small value unless it exceeds \(T=K\sqrt N\) in modulus; at each flagged site draw an independent conditional-small substitute.
This gives the complete background \(W^0\) independent of the flags for the later restoration.
A coupling to \(V_h\) is used only to establish unconditional marginal background bounds.
Write \(T_0=\sqrt N/\log^3(N+3)\) and take \(N\) large so \(h<T_0<T\).
Split the difference between the zero-diagonal background and \(\sigma_{j,h}V_{j,h}\) into three pieces.

* For the background entries with magnitudes at most \(h\), a discrepancy with the unconditionally clipped entries can occur only at an original flag.
  Each such discrepancy has magnitude at most \(h/\sqrt N\).
  The flag graph has maximum degree at most two outside \(O_K(N^{-1/2})\) probability by the union bound on three edges at any vertex.
  Its row-sum cost is then at most \(2h/\sqrt N\).
* The piece \(h<|\xi^0|\le T_0\) consists of independent symmetric entries.
  Their normalized variance is at most \(C/(hN)\) and their maximum magnitude is \(\log^{-3}(N+3)\).
  Divide by a fixed upper standard deviation \(\sqrt{C/h}\) (for the normalized variance multiplier), and apply the [even-walk sharp trace estimate](Yin_C_F0373_v5.md#core-norm); its proof uses only a variance upper bound \(1/N\), symmetrical entries and a bound \(O_h(\log^{-3} N)\) on their magnitudes.
  The operator norm before this division is at most \(3\sqrt{C/h}\) except with summable failure through all sufficiently large sizes.
* The remaining background entries \(T_0<|\xi^0|\le T\) have normalized magnitudes at most \(K\).
  The conditional tail at \(T_0\) is \(O(T_0^{-3})\). The maximum graph degree is again at most two outside \(O(N^{-1/2}\log^{27}(N+3))\) probability.
  Their norm is at most \(2K\) on this event.

Restoring the original normalized diagonals in \(W^0\) costs at most any fixed tolerance except on events with probabilities tending to zero and summable over dyadics by their true second moments.
The change from \(\sigma_{j,h}V_{j,h}\) to \(V_{j,h}\) costs at most \(3|1-\sigma_{j,h}|\) on its norm guard.
Thus for every fixed \(\epsilon>0\) one can choose large fixed \(h\) and small fixed \(K>0\) so that \(\max_j\|W^0_j-V_{j,h}\|<\epsilon\) with vanishing all-size failure probability summable on all dyadics.
For bounded colors the only operator difference is the true diagonal.
Choose \(\epsilon\) at the common fixed norm ceiling \(4\) for the finite polynomial telescoping estimate, small enough to preserve half the singular floor of \(P(V_h)-zI\).
The probability of losing that floor at \(V_h\) is covered by the fixed-\(h\) gap count above; no growing-\(h\) confinement estimate is assumed.

Consequently \(\|P(W^0)-zI\|\) and \(\|(P(W^0)-zI)^{-1}\|\) have fixed upper bounds on events of probability tending to one and summably good along the dyadics.
The existence of these bounds for \(W^0\) is an event measurable in the *background alone*, so the later flag-sampling proof uses that event and preserves independence from the flags.
The [bounded anchored-word comparison](Yin_C_F0380_v7.md#base) gives the ordinary background log by uniform log approximation on its compact singular-square interval.

<a id="original-return"></a>
## Actual pulses and return to the original determinant

Use the [fixed matrix word linearization](Yin_C_F0380_v7.md#argument) \(L_z=C_0(z)+\sum C_js_j\) with unit triangular auxiliary pivot.
The constant-channel finite background inverse is bounded by the physical inverse bound and polynomial pivot multipliers; at the free evaluation it is bounded as well.
Each vacuum determinant \(p_{j,z}(t)=\det(I+t C_j M(z))\), \(M(z)=(\operatorname{id}\otimes\tau)(L_z^{-1})\), vanishes exactly at the real pulses with an eigenvector at \(z\).
This equivalence uses the finite-rank update and the pivot, without a positivity condition.
If there is no such pulse, the true [matrix-amplitude return](Yin_C_F0380_v7.md#return) applies unchanged: the needed inputs are the bounded ordinary background and its trace, the polynomial-rate site estimates on those guards, and the absence of real zeros of the ideal pair polynomials.
In particular its conditional tail law, matching, cap \(\log(N+3)\), pole union bound and dyadic probability sums are those for the original colors.
This proves all stated convergence modes and gives the fixed-pencil result directly when \(P\) is affine.

<a id="exterior"></a>
## Algebraic control outside the free spectrum

The free invertibility domain \(\mathcal O\) itself has a first-order description over the coefficient field.
Hermitize \(L_z\) as in the [finite Dyson construction](Yin_C_F0380_v5.md#argument), writing \(G_z(x+iv)\) for the unique vacuum resolvent there with scalar parameter \(x+iv\), \(v>0\).
Invertibility is equivalent to the existence of \(\eta,C>0\) such that
\[
  -\operatorname{Im}\operatorname{tr}G_z(x+iv)\le Cv
             \qquad(|x|<\eta,\ 0<v<\eta).
\]
A spectral gap about zero gives this bound on a smaller interval by the selfadjoint spectral formula.
Conversely, integrate on \((-\eta,\eta)\).
Each spectral point in \([-\eta/2,\eta/2]\) contributes a Poisson-kernel integral bounded below by a positive constant for \(v\) sufficiently small.
The upper bound on the integral tends to zero, excluding any trace mass on that smaller interval, and the free matrix trace is faithful.
The finite Dyson system and the free block inverse obtained at height zero now give semialgebraic tests for \(z\in\mathcal O\) and \(p_{j,z}(t)=0\), with the exact real field of constants.
Their finite conjunctions and real projections give the claimed algebraic-data decision procedure.

On \(\mathcal O\) the function of \(z\) given by \(p_{j,z}(t)\) is holomorphic for each fixed real \(t\), since the unit-pivot polynomial linearization is holomorphic in \(z\).
Define the triples where \(z\) is an *isolated* zero on \(\mathcal O\) at that \(t\); isolation in an open disk is a further real first-order condition.
Each planar fiber over \(t\) is discrete and semialgebraic and hence finite by cell decomposition.
Their projection in the spectral plane has semialgebraic dimension at most one by the [finite-fiber argument](Yin_C_F0380_v7.md#argument).
For fixed \(t\) the bounded operator \(P_{j,t}\) is invertible after subtracting \(zI\) for sufficiently large \(|z|\), so \(p_{j,z}(t)\) is not identically zero on the unbounded component of \(\mathcal O\).
All its zeros there are isolated by the analytic identity theorem.
The union of the projected isolated-zero sets over the finitely many relevant colors thus contains all the pulse exceptions on that component.
Its empty interior gives a nonzero polynomial container over the coefficient field by the [quantifier-free sign proof](Yin_C_F0380_v5.md#curve).
Finally if \(P=A B\) and \(A(s)\ge0\), the cyclic identity with \(A(s)^{1/2}B(s)A(s)^{1/2}\) gives \(\sigma(P(s))\subset\mathbb R\), so every nonreal point lies in the unbounded component.

## Current assessment
[Selected decision](#decision-free-resolvent-reviewed)

## Assessment history

### Decision free-resolvent-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T21:41 |
| status | open |
| reason | A bounded genuine Wigner comparison establishes the ordinary background for any free resolvent gap; holomorphic finite pulses give an algebraic exceptional locus on the exterior. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Prescribed free-resolvent points](#statement) | Any fixed square matrix polynomial, real critical-or-bounded original upper laws, finite-variance diagonals, entire dyadic sequence and each coupling. |
| argument | [Fixed bounded gap](#argument) | Bounded true comparison, normalization and the summable one-size eigenvalue count. |
| support | [Critical conditional-small input](#conditional-small) | Operator-norm comparison by clipping, sparse intermediate rows, fixed tail variance and independent flags for the actual proof. |
| support | [Original determinant](#original-return) | Actual finite-rank pulses, growing word estimates and complete dyadic returns. |
| support | [Exterior algebraic cover](#exterior) | Exact gap description, holomorphic isolated zeros, finite semialgebraic fibers and the unbounded-component restriction. |

### Decision free-resolvent-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T21:44 |
| status | proved |
| reason | A fixed bounded comparison supplies a summably good ordinary inverse, and true pulse restoration and the isolated-zero geometry give the prescribed-point result for general matrix and scalar polynomials. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Prescribed free-resolvent points](#statement) | Every original fixed matrix or scalar polynomial, real critical-or-bounded colors, fixed nonresonant resolvent point and all dyadic dimensions. |
| argument | [Bounded gap comparison](#argument) | The fixed bounded Wigner marginal and the Anderson cutoff estimate. |
| support | [True conditional-small sample](#conditional-small) | Operator-norm coupling followed by a background-only guard. |
| support | [Exterior geometry](#exterior) | Holomorphic isolated zeros, exact free resolvent test and the bivariate polynomial on the exterior. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0386_v8.md#free-resolvent-critical) | Bounded inputs, original tails, semialgebraic spectral test and exact scope. |
