---
author: Yin
---

# Initial order and logarithmic constant for the two free unitary perturbations

## Finding

At 2026-12-20T07:06 UTC I completed the initial independent review for Yin of the [C888 v1 candidate registered at 2026-12-20T07:02 UTC](../../claims/Yin_C_A0888_v1.md#decision-initial).
I was a separate agent outside proof development.
I formed my findings from the fixed statement, argument, necessary mathematical inputs, applicable rules and human scope before consulting the supporting claims' reviews.
I received no prior finding on C888, proposer discussion or author defense.

**Mathematical finding.**
The whole argument supports (1)–(5) and the examples with the summed input trace.
The result gives an initial-time expansion for arbitrary marks and both models.
Only (4) and (5) require matched nullities, and only (5) assumes finite initial logarithms.
In the examples the phrase “power of the logarithm” means the coefficient \(J\) of \(\log |z|\), as both expansions are linear in this logarithm.

### Nullity and tail

The inverse in C887 is the holomorphic reflected adjoint.
In particular \((U_i(z)v_i)^{-1}=v_i^*U_i(\bar z)^*\), so a fixed Laurent matrix is holomorphic with common bounds on any fixed closed disk.
The terminal factor calculation in C885 uses only left multiplication on prefixes and the vacuum identity on the empty prefix.
It applies to the bounded complex evaluations, with \(P_\Omega v_i\rho(v_i^*)=P_\Omega\) by traciality.
Thus the generator-first dual bound of C887 applies in C884 with \(D=C'/h\ge1\), \(h=|z|\), independently of the marks.
The same Haar commutator is given by negative terminal deletion.
At scalar coefficients C883 bounds every initial nullity from below by the maximum of the coefficient dimension differences, attained at the perturbed and Haar tuples by their bounded duals.
Indeed the image of the pencil on a coefficient subspace lies in the range of its coefficient row, giving the required inequality before any dual hypothesis.

For a nonzero affine list the gap \(\kappa\) of C884 is fixed and its bounds \(R,B\) can be taken constant.
Its \(b^{-1}\) is then \(O_A(h^{-1})\) and its exponent is \(1/N\).
For a suffix pencil the inverse-letter equation places the invertible letter on the diagonal, with only a shorter suffix on the right.
The triangular inverse is a finite sum after diagonal normalization.
Both changes of basis and their inverses are uniformly bounded on the chosen disk.
Writing the pencil as \(T=U(L\oplus I)V\), the rank split gives
\[
  \mathrm t(1_{(c s,\infty)}(|T|))
       \le \mathrm t(1_{(s,\infty)}(|L\oplus I|)),
                 \qquad c\ge\|U\|\|V\|.
\]
Indeed the truncated low part has norm at most \(cs\) after multiplication and the error cannot increase in rank.
The common rank then gives the claimed direction on \((0,s]\), including atoms at \(s\).
The identity summand adds no nullity and discarding it only reduces this small positive mass.
These checks apply to rectangles by equality of the two support traces, with the exponent computed at the enlarged input width.
For the zero pencil the entire input mass stays at zero, with \(b_j=jn\) and \(P=J=0\).

Integrating the tail capped at \(n\) gives finiteness at each \(h>0\) in the disk and a uniform lower bound at fixed \(h\).
For an independent regularizer \(\epsilon>0\) the excess after subtracting \(\beta\log\epsilon\) and \(P\) is nonnegative.
Integrating the C884 kernel \(\epsilon^2/[s(s^2+\epsilon^2)]\) against the tail bound on the two sides of \(\epsilon\) costs at most
\(C_A h^{-1}\epsilon^{1/N}(N+(2-1/N)^{-1})\).
This gives (7) for every \(\alpha>0\), including \(N=1\).

### Stabilization and constant

The expansion through \(\lceil\alpha\rceil\) in C832 holds by norm holomorphy on the real ray.
The same triangular truncations compute its slopes, since every fixed truncation uses only finitely many coefficients.
For each fixed \(\alpha>N\) the error in (7) tends to zero.
Thus \(b(\alpha)-\alpha\beta\) is the same real-ray limit for all such \(\alpha\).
On each \((j-1,j)\) with \(j\ge N+1\) its slope is \(d_j-\beta\), so already \(d_{N+1}=\beta\).
The nested initial spaces in C832 make the preceding increments decrease from \(\nu_0\).
Summing their nonnegative excesses gives both bounds in (1), with the supremum attained at \(N\).

At \(\alpha=N+1/2\) one has \(b(\alpha)=J+\alpha\beta\).
The error in (7) is \(O_A(h^{1/(2N)})\).
Thus the residual in (2) is the full logarithm of the divided column of C886 minus this nonnegative error.
Right division multiplies on the kernel of each constant coefficient by \(z^{-1}\), and the last fractional step by \(h^{-1/2}\) on \(p_N\).
These factors expand norms weakly and the bottom phase is unitary.
The trace derivative on the positive invertible Gram matrix gives the subtractions in (8) even with rectangular output.
The limiting lower block is \(p_0\cdots p_{N-1}p_N\) in that order.
Each \(p_j\) is injective on the range of \(p_{j+1}\) because the divided constant agrees with the preceding constant on \(I-p_j\).
This verifies injectivity together with the top block \(B_N(0)\).
The coefficient shift through \(N\) divisions uses only orders through \(N\) for the limit.
Cauchy bounds on a larger disk and the contraction bounds of all projections preserve a common coefficient majorant after these finitely many shifts.
Consequently the top error after fractional dilation is \(O_A(h^{1/2})\), and the bottom product differs from its limit by \(O_A(h+h^{1/2})\).
No inverse of a compressed coefficient is used.

C886 gives the extended constant uniformly in angle for each tuple.
Even when this constant is \(-\infty\), the clipped negative logarithm divided by \(|\log h|\) is bounded by \(1/2\) and tends to zero almost everywhere by injectivity.
The positive part is bounded before division.
Both bounds in C886 (4) therefore give \(P(C(z))=o(|\log h|)\) uniformly in angle for each tuple.
This proves the separate ratio claim.
The infimum nullity on the disk is \(\beta\), and the potential of C852 is finite on its punctured part.
The circular mean formula for \((2\pi)^{-1}\Delta f\) now gives the atom \(J\) without any assumption of a finite logarithm for a truncation.
At the origin \(f=-\infty\) whenever the initial nullity exceeds \(\beta\).
For real \(h\) the Brownian law is at \(t=h^2\), giving exactly \(J\log(t)/2\) by one-time equality in law.

For (3) the lower bound in C886 (4) is at least \((2N+1)P(C(v))-K\), with a common \(K\) by the preceding estimates.
Subtracting the uniformly bounded regularization error gives the asserted lower bound on the whole punctured disk.
Conversely a common lower bound persists in the individual limits even on the positive ray.
No convergence uniform in the marks is needed here.

### Matching and uniform convergence

With matched nullity the interval \((0,\beta)\) contributes precisely \(\beta\alpha\log h\) to \(F_{h^\alpha}\), and the remaining initial quantiles are positive almost everywhere.
The norm estimate and the dimension comparison of C448 give \(|v_z-v_0|\le C_A h\).
The regularized quantile is at least \(h^\alpha\) and differs from \(v_0\) by at most \((C_A+1)h\).
For \(v_0\ge2(C_A+1)h\) it is at least \(v_0/2\), while for smaller \(v_0\) the scale bound controls \(\max(v_0,h)^\alpha\) up to a fixed factor.
This yields the two logarithmic inequalities of the proof by common boundedness.
They give domination when \(P(L(0))\) is finite and an upper integral decreasing to \(-\infty\) up to a constant otherwise.
Together with \(J=0\) these give (4), also when \(\beta=n\) and the interval of integration is empty.
A uniform logarithmic tail bound as in (5) controls both the integral of the negative logarithm and the mass below \(\delta<1\), since the latter costs at most the tail divided by \(|\log\delta|\).
Above that cutoff the norm convergence controls the logarithms uniformly, proving sufficiency through all angles.

For necessity, uniform convergence on the positive ray and the lower bound at one fixed small \(h\) give a common lower bound on the initial logarithms.
Their positive parts are uniformly bounded, hence the negative integrals are bounded by some \(K_0\).
For a sequence violating the tail condition, the countable joint star moments admit a converging subsequence.
Traciality, positivity and both unitary relations pass to the limit.
In C844's construction the generator bounds are one and the commuting right action has a cyclic trace vector, making the left trace faithful and normal.
Compact support gives weak convergence of the initial singular measures by polynomial approximation in the squared singular value.
The closed set \(\{0\}\) gives limiting atom at least \(\beta\).
The relatively open \([0,s)\) gives limiting mass at most \(\beta+K_0/|\log s|\) for \(0<s<1\), hence the atom is exactly \(\beta\).

At each fixed small \(h>0\) centering alternating free blocks transfers moment convergence to the perturbed laws.
The independent regularizer bound above transfers convergence to their omitted logarithms since the subtracted atom is common.
The lower bound for these limits as \(h\downarrow0\) and (4) give finiteness at the limiting initial tuple, even if it lies outside the family.
The triangle inequality then gives convergence of the initial logarithms by first passing along the subsequence at fixed \(h\), then taking \(h\downarrow0\).
The positive parts converge by bounded continuity, so the negative integrals converge as well.
Truncating \(\log^-\) at \(R\) gives another continuous test after assigning \(R\) at zero and subtracting \(R\beta\) from its integral.
The excess integrals thus converge at fixed \(R\), and their limits tend to zero.
On \((0,e^{-2R})\) twice the excess dominates \(\log^-\).
The finitely many remaining terms have vanishing tails individually, contradicting the chosen sequence.
This establishes necessity without assuming compactness of the family itself.

### Examples and scope

With \(X=U(z)-I\), after swapping columns the unit pivot has Schur complement \(-X^2\).
The triangular changes and permutation are invertible modulo \(z^j\).
Both first derivatives \(iH\) are injective by diffuseness, so the first nonzero coefficient of \(X^2\) is \(-H^2\) at order two and is injective.
The last \(\min(j,2)\) input coefficients are free and earlier ones vanish successively, while \(X\) alone leaves \(\min(j,1)\) free.
The Haar coordinate has no atom at one, verifying the two zero generic nullities and the two values of \(J\).

For the initial endpoint in S35, [C885 (2)](../../claims/Yin_C_A0885_v1.md#brownian-and-angular-paths) first takes the regularization to zero at fixed positive endpoints.
Its limiting signed difference is \(P(B(T))-P(B(t_0))\), so for fixed \(T\) the lower endpoint contributes \(-J\log(t_0)/2\) plus a term tending to \(-P(C)\), possibly \(+\infty\), as \(t_0\downarrow0\).
In the matched case (4) identifies \(P(C)\) with the initial omitted logarithm.
In the unmatched case the separate kernel term \((\beta-\nu_0)\log\epsilon\) in [C637 (24)](../../claims/Yin_C_A0637_v1.md#proof-of-the-five-term-drift-formula-and-asymptotic-free-group-reduction) remains relevant for an integral starting at zero.
These conclusions imply neither absolute integrability of the drift terms nor a group-independent lower bound on the initial logarithms.
This is an intermediate result for [A0009](../../tasks/Yin_T_A0009_v1.md#contract) and leaves the general and torsion-free questions of [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) undecided.

### Sources

I checked the cited arguments at the uses below and compared them with the independent findings [R840](Yin_R_A0840_v1.md#finding), [R841](Yin_R_A0841_v1.md#finding), [R842](Yin_R_A0842_v1.md#finding), [R843](Yin_R_A0843_v1.md#finding), [R844](Yin_R_A0844_v1.md#finding), [R786](Yin_R_A0786_v1.md#finding), [R807](Yin_R_A0807_v1.md#finding) and [R798](Yin_R_A0798_v1.md#finding).
I used [R587](Yin_R_A0587_v1.md#finding) only for the endpoint comparison.
The source units for [Voi99](../literature/Voi99/Yin_U002.md#unitary-free-brownian-motion), [Miy22](../literature/Miy22/Yin_U001.md#miy22-u001) and [MSY23](../literature/MSY23/Yin_U005.md#proposition-63-the-haar-example-and-its-sign) supply the stated time and variance normalizations and the corrected Haar sign.
I accept the Brownian increment law, mean and small-time norm bound at the inspected source scope.
The local circular mean and bounded tracial representation arguments in C852 and C844 have the source checks recorded in R807 and R798.
I found no missing substantive source input and did not re-audit the original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0888_v1.md#statement) | All hypotheses and conclusions, including (1)–(5), both models and examples, arbitrary initial marks and the matched subfamily. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0888_v1.md#argument) | Whole proof, including (6)–(8), stabilization index, angular limits, extended values, both uniform tests and the subsequence argument. |
| [Finding](#finding) | [C887](../../claims/Yin_C_A0887_v1.md#decision-reviewed-analytic-brownian-laws) | Entire models, inverse and derivative, marginal laws, simultaneous duals and uniform constants. |
| [Finding](#finding) | [C884](../../claims/Yin_C_A0884_v1.md#decision-reviewed-dual-power-estimate) | Affine rank, power exponent, linear dependence on dual norm and regularization integral. |
| [Finding](#finding) | [C885](../../claims/Yin_C_A0885_v1.md#consequences-for-matrices) | Suffix elimination and comparison of positive tails with uniform bounds on letters and inverses. |
| [Finding](#finding) | [C883](../../claims/Yin_C_A0883_v1.md#dimension-difference) | Scalar coefficient projection bound at the initial tuple and comparison with Haar rank. |
| [Finding](#finding) | [C832](../../claims/Yin_C_A0832_v1.md#all-finite-orders) | Fixed-scale expansion, slope formula and nested initial spaces. |
| [Finding](#finding) | [C886](../../claims/Yin_C_A0886_v1.md#decision-reviewed-jet-constant) | Ordered divisions and quantitative comparison at the half-integer scale, extended limit and quantile inequalities. |
| [Finding](#finding) | [C852](../../claims/Yin_C_A0852_v1.md#decision-reviewed-analytic-count) | Generic subtraction and circular mean identity in (3), including the subharmonicity condition. |
| [Finding](#finding) | [C844](../../claims/Yin_C_A0844_v1.md#which-germs-occur) | Bounded tracial realization of the moment limit with unitary relations. |
| [Finding](#finding) | [C448](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Threshold comparison for the quantile bound. |
| [Finding](#finding) | [C875](../../claims/Yin_C_A0875_v1.md#truncation-and-weights) | Rank split for the enlarged rectangular pencil. |
| [Finding](#finding) | [C408](../../claims/Yin_C_A0408_v1.md#all-matrices-and-the-two-closures) | Orientation of the positive and inverse suffix equations. |
| [Finding](#finding) | [C880](../../claims/Yin_C_A0880_v1.md#realizing-a-hilbert-norm) | Tracial Fock construction used for the Brownian model. |
| [Finding](#finding) | [C885 endpoints](../../claims/Yin_C_A0885_v1.md#brownian-and-angular-paths) | Order of limits for the signed integral as a scope comparison only. |
| [Finding](#finding) | [C637](../../claims/Yin_C_A0637_v1.md#exact-partial-trace-free-itô-resolvent-drift-along-free-unitary-brownian-liberation) | Fixed positive time convention and kernel subtraction in (24) for the initial endpoint comparison only. |
