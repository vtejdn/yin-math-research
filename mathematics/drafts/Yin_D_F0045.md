---
author: Yin
---

# Joint observations and arithmetic structure in a discrete Schur border

This continuing branch of [F0012](../tasks/Yin_T_F0012_v3.md#contract) asks whether the actual Schur-border coefficients admit a large joint least common denominator.
It complements the [matrix-evaluation and covariance tests](../ledger/Yin_L_F0070_v3.md#continuation).
The sufficient implication below is conditional; no required LCD estimate for a general Wigner polynomial has been proved.

<a id="cubic-physical-columns"></a>
## The actual columns in the commutator-cubic test

Use the [four-channel realization](../ledger/Yin_L_F0070_v4.md#cyclic) of \(P=[x,y]x\), and condition on the old principal blocks of both colors.
For one newly added site let \(a,b\) be its two independent normalized sign columns, each with covariance \(I/N\).
Write old-measurable frames of the tested left and right near-kernels as \(U=(U_1,U_2,U_3,U_4)^{\mathsf T}\) and \(V=(V_1,V_2,V_3,V_4)^{\mathsf T}\), with physical block rows.
The incoming and outgoing border maps are \(F=A\otimes a+B\otimes b\) and \(G=A\otimes a^{\mathsf T}+B\otimes b^{\mathsf T}\).
Their projected observations are exactly
\[
 U^*F=
 \bigl(U_4^*a,\ U_1^*a,\ -U_1^*b,\ U_3^*a+U_2^*b\bigr),
\]
and
\[
 GV=\begin{pmatrix}
 a^{\mathsf T}V_2-b^{\mathsf T}V_3\\
 b^{\mathsf T}V_4\\
 a^{\mathsf T}V_4\\
 a^{\mathsf T}V_1
 \end{pmatrix}.
\]
The common signs in these expressions must remain common throughout any covariance or small-ball calculation.
For a fixed proposed selection, stack the corresponding real and imaginary linear coefficients into a real matrix \(J(U,V)\).
The covariance of that stacked real observation is exactly \(N^{-1}J(U,V)J(U,V)^{\mathsf T}\).
Repeated observations or realification dependencies require an actual quotient or a smaller selection.

The [new invertible residue detector](../ledger/Yin_L_F0070_v4.md#schur) controls algebraic combinations of the ensuing resolvent kernels, not the least eigenvalue of this realized covariance.
For the original four-channel joint test, a bound on the nonzero covariance eigenvalues remains to be established for the chosen directions and the actual exposure.
Only old-measurable spaces can be tested directly with the existing oversampling estimate.
After a new compression, establish the new measurability and independence before reusing it; the displayed formulas alone give neither that induction nor the initial principal trims.

<a id="cubic-selected-trims"></a>
## Three directions on each side of the commutator cubic

The [fixed trim argument](../claims/Yin_C_F0367_v2.md#argument) selects incoming columns \(1,2,3\) and outgoing rows \(2,3,4\) and uses the resulting product gain to reach two polylogarithmic principal trims.
Its [statement and current decision](../claims/Yin_C_F0367_v2.md#statement) specify the sign laws, parameter scope and review status.
The terminal problem below uses these scalar trims and an exterior with different left and right channel equations.

<a id="commutator-exterior"></a>
## Current boundary of the commutator-cubic calculation

The [one-direction exterior compression](../claims/Yin_C_F0362_v5.md#commutator-exterior) holds on the actual principal block of the two-channel pencil at every nonzero parameter.

<a id="one-color-cubic-detector"></a>
The corresponding [three-direction residue calculation](../claims/Yin_C_F0362_v5.md#one-color-cubic-detector) fixes one color and uses one actual fresh column of the other color.
It is a different observation from the original four-channel joint two-color kernel.

<a id="cubic-initial-flags"></a>
The [initial flag argument](../claims/Yin_C_F0362_v5.md#cubic-initial-flags) tests the two required orientations through near-eigenvectors of \(X[X,Y]\).

<a id="cubic-terminal-tests"></a>
The [six-panel argument](../claims/Yin_C_F0362_v5.md#cubic-terminal-tests) gives the [reviewed Brown limit](../claims/Yin_C_F0362_v5.md#decision-commutator-terminal-reviewed) for zero-diagonal fair signs.
The deterministic analysis of the four-channel near-kernels uses self-adjointness, skew-adjointness and a polynomial norm guard, which also make sense beyond the sign model.
An extension to arbitrary entry laws would require the projected-column and corner estimates in the actual coordinate space of each law, preserving its conditional exposure and norm exceptions.
For a general polynomial the existence of either the three selected directions or this one-color exterior remains to be determined.

<a id="cubic-real-variance"></a>
## Original real upper and diagonal laws in the commutator cubic

The [real finite-variance proof](../claims/Yin_C_F0362_v6.md#argument) separates the two full-matrix guards, fresh strict upper columns and already exposed diagonals.
It uses the [two-moment principal trims](../claims/Yin_C_F0362_v6.md#trims) and the [general real-law two- and six-panel bounds](../claims/Yin_C_F0362_v6.md#panels) for possibly different fixed laws in the two colors.
The [statement and assessment](../claims/Yin_C_F0362_v6.md#statement) give its current scope.
The actual conditional resampling uses one real column per color during its own filtration.

<a id="quartic-direction-test"></a>
## The two physical pairs in the repeated-color quartic

For the [quartic border](../ledger/Yin_L_F0070_v1.md#quartic) put \(P_4=I+X^2Y^2+YX\) with real symmetric inputs, and let \(K=\max(1,\|X\|,\|Y\|)\).
For a unit vector \(u\) with \(\|(P_4-w)u\|\le\delta\) or \(\|(P_4-w)^*u\|\le\delta\), one has \(|{\rm Im}\langle u,P_4u\rangle|\ge |{\rm Im}\,w|-\delta\).
Put \(a=\langle u,Yu\rangle\in[-K,K]\); it minimizes \(\|(Y-\lambda)u\|\) over all complex \(\lambda\).
One has \(\|(Y^2-a^2)u\|\le2K\|(Y-a)u\|\).
The reference scalar \(1+a^2\langle u,X^2u\rangle+a\langle u,Xu\rangle\) is real.
Using selfadjointness of \(Y\) in the \(YX\) term gives
\[
        \inf_{\lambda\in\mathbb C}\|(Y-\lambda)u\|
        \ \ge\ \frac{|{\rm Im}\,w|-\delta}{2K^3+K}.
\]
Consequently for a fixed unit auxiliary direction \((\alpha,\beta)\) and on a compact nonreal region, \(\|(\alpha+\beta Y)u\|\ge cK^{-4}\) whenever \(\delta\) is sufficiently small.
Indeed apply the gap at \(-\alpha/\beta\) when \(|\beta|\ge1/(4K)\) and the triangle inequality otherwise.
This is a directional estimate for a unit vector and fixed coefficients in the first physical pair.
It does not bound \(\|(I-\pi_S)Y u\|\) for an entire random near-kernel \(S\) containing \(u\).

On the \(X^2\) side there is an obstruction on an open set of nonreal parameters.
Take \(X=\operatorname{diag}(1,-1)\), \(Y=aI+b(E_{12}+E_{21})\) with real \(a,b\), and set \(u_0=a^2,\ v_0=b^2\).
Now \(X^2=I\) on the whole space and the two roots of \(P_4\), when nonreal, are
\[
            1+u_0+v_0\ \pm i\sqrt{v_0-u_0-4u_0v_0}.
\]
Indeed the traceless part is \(2ab(E_{12}+E_{21})+aX+b(E_{12}+E_{21})X\); the three summands anticommute pairwise and its square is \((4a^2b^2+a^2-b^2)I\).
The map \((u_0,v_0)\mapsto(1+u_0+v_0,v_0-u_0-4u_0v_0)\) has Jacobian \(2+4v_0-4u_0\), nonzero at \((1/16,1)\) where the second component is \(11/16\).
Thus the bounded two-parameter family near this point realizes an open set of upper-half-plane eigenvalues with \(X^2 u=u\) for the corresponding eigenvectors.
For a zero-diagonal realization replace each input \(M\) by \(\left(\begin{smallmatrix}0&M\\M&0\end{smallmatrix}\right)\); both \(X^2Y^2\) and \(YX\) then acquire two identical diagonal copies.
The selected \(X^2\) gap fails on these bounded deterministic old blocks even after discarding a planar null set.
A proof for actual Wigner inputs must exclude such aligned directions probabilistically or change the selected border.
The example makes no assertion about the probability of these blocks or the Brown limit.

<a id="quartic-two-rectangles"></a>
## Two real rectangles and the five-channel principal trims

In the [two-rectangle test](../claims/Yin_C_F0367_v3.md#quartic-two-rectangles), the reverse product of a symmetric rectangle pair is supported on the starting sites.
Projecting off their \(X^2\)-image leaves a growing number of independent output directions.
This excludes the aligned old near-vector under the real two-moment Wigner laws outside summable exceptions.
The [five-channel pencil](../claims/Yin_C_F0367_v3.md#five-channels) needs a bound for one physical vector and each fixed auxiliary direction in the paired-volume theorem.
The deterministic \(Y\) test and the probabilistic \(X^2\) test supply three incoming and three outgoing channels, a net gain of one retained singular value per site.
The [fixed principal-trim proof](../claims/Yin_C_F0367_v3.md#statement) treats the full and near-full principal blocks at the two polylogarithmic truncations.
The [remaining augmented determinant](../ledger/Yin_L_F0070_v1.md#quartic) contains the dependent pairs from each column of \(V\) and its \(Y_0\) or \(X_0^2\) image.
The fixed-direction min--max estimate alone does not bound the adaptive leading overlap determinant on a terminal singular flag.

## A conditional multi-panel estimate

First fix an old block.
Let \(F\) take values in \(\mathbb R^s\), have total polynomial degree at most a fixed \(d\ge2\), and depend on \(d\) actual independent panels of fair signs.
The old coefficients and target \(u\) are fixed in this conditioning.
Difference \(F\) between independent copies of each of the first \(d-1\) panels, leaving the last panel unchanged.
The resulting alternating sum is
\[
 \Delta F=A(\eta)\epsilon+b(\eta),
\]
where \(\eta\) contains all the exposed pairs and \(\epsilon\) is the last independent sign panel.
Every surviving monomial used at least one variable from each differenced panel, so it has degree at most one in the last panel.
Repeated Cauchy--Schwarz on the indicators of the original sublevel events gives
\[
 p^{2^{d-1}}\le
 \Pr\{\|A(\eta)\epsilon+b(\eta)\|_\infty\le2^{d-1}\delta\},
 \qquad p=\Pr\{\|F-u\|_\infty\le\delta\}.                 \tag{1}
\]
The target cancels after the first difference.

Suppose, outside an event of probability \(\eta_0\) in the paired panels,
\[
 AA^{\mathsf T}\succeq\lambda^2I_s,\qquad
 \operatorname{LCD}_{\alpha,\gamma}(\operatorname{ran}A^{\mathsf T})\ge D.
 \tag{2}
\]
Assume the last panel has more than \(s\) coordinates.
The LCD and concentration conventions are those in [RV09](../audits/literature/RV09/Yin_U001.md#concentration-and-lcd).
Whiten with \((AA^{\mathsf T})^{-1/2}\); the resulting matrix has orthonormal rows and identifies projection onto \(\operatorname{ran}A^{\mathsf T}\).
The infinity ball in (1) is contained in a Euclidean ball of radius \(2^{d-1}\sqrt{s}\delta/\lambda\) after whitening.
Increase the radius to meet the threshold in [Theorem 4.2](../audits/literature/RV09/Yin_U001.md#distance-to-subspace), and enclose closed events in a larger open ball.
For fixed \(s,d,\gamma\), (1) gives
\[
 p\le
 \left[C_{s,d,\gamma}(\delta/\lambda+D^{-1})^s+
       C_s e^{-c\alpha^2}+\eta_0\right]^{1/2^{d-1}}.       \tag{3}
\]
This uses the source only at its inspected statement and normalization scope.

For \(n^q\) tests, choose \(\lambda\ge n^{-a}\), \(D\ge n^L\), and \(\delta=n^{-a-L}\).
If the other two terms in (3) are \(O(n^{-H})\), the union is summable whenever
\[
              \min(Ls,H)>(q+1)2^{d-1}.                  \tag{4}
\]
Any exception already present in the old-block conditioning needs its own summable marginal bound.
Increasing the number of nodes does not establish (2); it can expose exact linear dependencies instead.
Likewise the degree \(d\) must remain fixed in this argument: substituting a growing restoration-block degree changes the decoupling exponent in (4).

## Actual missing input

At a symmetric Wigner border, condition on the old principal block before exposing the cross edges.
The second occurrence of an edge is the same sign; keep it in the polynomial before differencing.
A decoupled linear form with independent replacement coordinates is useful only if it arises by (1) from the actual original-law statistic.

The unproved interface is (2) for the joint coefficient matrix associated with a chosen finite set of spectral nodes and legal Schur observations, together with an exceptional probability strong enough for (4).
A coefficient-algebra detector supplies an algebraic direction but not a large LCD of its realized physical row space.
The [irreducible sign example](../ledger/Yin_L_F0070_v3.md#density-obstructions) and the [projected-area cancellation](../ledger/Yin_L_F0069_v2.md#sign-obstruction) prevent replacing this obligation by a coefficient Gram or Frobenius energy statement.

Before attempting a new arithmetic theorem, test whether the [existing oversampled subspace estimate](../claims/Yin_C_F0196_v5.md#restricted-small-ball) fits the actual exposure.
When it does, only its joint transverse covariance and subsequent volume comparison need new work.
If it does not, identify a specific realization and coefficient row space in (2), and search for its arithmetic obstruction before allocating a general inverse Littlewood--Offord argument.

The inequality (3) was developed by a research delegate and checked in the main-agent assembly on 19 November 2026.
It is retained as a conditional research calculation, without independent review or adoption of an original-law small-singular-value theorem.
