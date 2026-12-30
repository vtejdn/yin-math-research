---
author: Yin
---
# Independent review of the absolute value estimate for powers of the modulus target

## Finding

At 2026-12-30T19:46 UTC an isolated agent acting for Yin checked the whole statement and argument of C2599 v1.
The reviewer had no part in developing the proof and received the fixed mathematics, its four direct inputs and the original Task contract without prior findings or development discussion.
The argument establishes (2), its weighted version, the positive separation, the signed examples and the small-space bounds with the stated order of quantifiers.

**Polynomial substitution.**
In C2571 (8) the shear product adds \(fK_*^*K_*=f(I-J_*)\) to \(B_r+fJ_*\), giving the required first diagonal block.
The minus sign in \(J_*\) selects \(C_r-fP\).
In a bit row this subtracts a second \(fx\), leaving \(2f(y-x)\).
The scalar \(f\) has zero logarithm since \(|z+z^{-1}|=|1+z^2|\) on the circle, and its zeros have Haar measure zero.
After factoring \(2f\) on the left the copy and product equations have identity pivots.
Both boundary terms in C2571 (6) disappear when the marker becomes one.
Each surviving block is \(t^{-1}(1-ta)\), where the projection of \(ta\) to the shift before the HNN extension has infinite order.
The circle law therefore gives injectivity and zero logarithm again.
Permutations and shears cost zero, and clearing factors and \(2f\) have nonnegative logarithms.
In C2594 the one-letter equations recover the earlier integral part, while \(fP_0\) acts precisely on the old coordinates.
The plus signs in the interchange \(J_1\) now select \(C_*+fP_0\).
Each dilation doubles the logarithm because an injective square has unitary polar factor in the finite algebra.

For clarity I checked the multiplicativity used here directly with the summed trace.
On positive invertibles put \(\ell(H)=\mathrm t(\log H)\).
Along a positive invertible segment its derivative is \(\mathrm t(H^{-1}H')\) by the locally norm-convergent logarithm series around a scalar and cyclicity.
For invertible \(V\), differentiating from \(I\) to \(H\) gives \(\ell(V^*HV)=\ell(H)+\ell(V^*V)\).
The derivative also gives monotonicity in the positive order.
The extension \(\inf_{\delta>0}\ell(H+\delta I)\) is upper semicontinuous in norm and hence continuous along norm-decreasing positive perturbations \(H+\delta D\) with \(D\ge0\) as \(\delta\downarrow0\).
For \(H\) invertible apply the identity to \(H^{1/2}(VV^*+\delta I)H^{1/2}\) and let \(\delta\downarrow0\).
Polar decomposition identifies the limiting trace logarithm with that of \(V^*HV\) for any bounded injective square \(V\).
Next let \(H=X^*X+\delta I\) decrease to \(X^*X\) for bounded injective \(X\).
Dividing by two gives exactly the product rule used in (4), with no zero mass at any of the injective products.
In particular a shear and its inverse are unitarily conjugate by a block sign, so their logarithms vanish.

**Right relations and uniformity.**
The distinct sites of C2594 give distinct vertex factors, each receiving one nontrivial generator image under retraction.
Retraction onto any additional factor or free summand would kill every displayed generator, forcing that factor or summand to be trivial.
The rank is \(\#\mathcal S\).
Completing the partial translations on a finite ball preserves every step of the chosen reduced word.
The resulting finite quotients separate points, and the finite homomorphism set argument in C2599 proves that the proposed generating list is a basis.

Every monomial uses at most \(j\) ordinary letters, so every conjugating prefix is available on this basis.
The two arcs have positive measure and give the Laurent module basis consisting of one and one indicator.
The relative inverses in the complex regular closure include actual inverses, hence it contains the rational division closure.
C2598 therefore applies to \(We_0=0\) with the entire rational factor on the right unchanged.
The positive-arc choice gives \(W_+(I-e_0)F=T_+^j\).
For \(a=\max(1,\|W_+\|)\) this gives injectivity of \(B\) and \(b_B(x)\le b_{T_+^j}(ax)\) by restriction to the small singular space of \(B\).
Integrating at \(x=e^{-s}\) costs at most \(k\log a\) in addition to \(jJ(T_+)\).
For the original injective selfadjoint target, C2594 (1) gives \(J(T^j)=jJ(T)=\infty\).

C2597 (4) absorbs \(2J(B)\) into the constant, uniformly over the allowed groups, labels and bounded filters at fixed formulas.
Its weighted hypothesis uses \(C_0\) over \(K\cap G\) and bounds the trace below the fixed \(\nu\), including zero.
Taking the minimum tolerance and maximum bound for the finitely many powers preserves both implications.
For even \(j\) a failure of positive separation would give a sequence converging in measure, excluded by C2597 with the identity filter and the infinite cost of the positive target.
Expanding a Gram matrix doubles the letter count to at most \(2\lfloor h/2\rfloor\).
Prefix conjugation preserves boundedness and moves the rational factors into \(\Delta\times\Lambda\), locally indicable by projection to a nontrivial factor image.
This works for every stated \(\Lambda_0\).

**Signed examples and small spaces.**
The circle quotient of C2571 (9) is unitary almost everywhere and its denominator vanishes only on a null set.
Multiplication by \(g^{r-1}\) turns the recovered \(|g|\) into \(|g|^r\) also for \(r=1\).
Integrating one independent circle at a time leaves the other factors in order.
Taking the selfadjoint part preserves \(T^j\), and both expansions use at most \(j\) letters per term.
For a nonzero projection of trace \(b\), the state \(\mathrm t(P\,\cdot\,)/b\) on the spectral algebra of \(E_G|Y|\) has logarithmic loss at most \(C/b\) by (2).
Thus C2597 (5) applies without commutation.
Since \(s\beta_s\ge c s^{10^{-10}}\) eventually, \(C/b=o(s)\) uniformly for \(b\ge\eta\beta_s\) at fixed \(\eta>0\).
Taking \(P=P_s\) and subtracting the bound \(\beta_s e^{-js}\) for the exact even mean gives (3) with the factor two from \(|Y|-Y=2Y_-\).

**Sources and scope.**
The cited project inputs match their uses.
The reviewed text gives no separate source locators for bounded determinant multiplicativity or the injectivity of surjective endomorphisms of finitely generated free groups.
The direct checks above and the finite permutation proof settle their mathematical use here, with bibliographic attribution left to verify separately.
I checked the four inputs at the interfaces below and did not re-audit their upstream proofs or external sources.
The spelling depends on \(h\) and \(T\) uses the modulus.
This result controls the stated means only and leaves the integral group-ring questions of A0006 v2 open at this scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2599 statement](../../claims/Yin_C_A2599_v1.md#statement) | All hypotheses, uniformities and conclusions for the finite range of powers. |
| [Finding](#finding) | [C2599 argument](../../claims/Yin_C_A2599_v1.md#argument) | Whole proof including (4), specialization, separation, examples and projection estimates. |
| [Finding](#finding) | [C2571 interval](../../claims/Yin_C_A2571_v1.md#one-interval-system) | The direct factors and both propagation equations in (6). |
| [Finding](#finding) | [C2571 diagonal](../../claims/Yin_C_A2571_v1.md#one-scalar-on-the-diagonal) | Bit rows, signed dilation and (8) before respelling. |
| [Finding](#finding) | [C2571 circle](../../claims/Yin_C_A2571_v1.md#a-positive-expectation-of-a-unitary) | Denominator, boundedness and mean in (9). |
| [Finding](#finding) | [C2594 statement](../../claims/Yin_C_A2594_v1.md#statement) | Construction, letter bound, injectivity and (1). |
| [Finding](#finding) | [C2594 argument](../../claims/Yin_C_A2594_v1.md#argument) | Distinct sites, free product factors, local indicability, auxiliary pivots and final dilation. |
| [Finding](#finding) | [C2597 fixed target](../../claims/Yin_C_A2597_v1.md#a-fixed-target) | Rational projection, admissible observations, both versions of (4), positive separation and (5). |
| [Finding](#finding) | [C2597 argument](../../claims/Yin_C_A2597_v1.md#argument) | Projection formula, uniformity in the filtering criterion, lower semicontinuity and the projection state. |
| [Finding](#finding) | [C2598 statement](../../claims/Yin_C_A2598_v1.md#statement) | Two-cell specialization of right relations with coefficients in the regular closure. |
| [Finding](#finding) | [C2598 substitution](../../claims/Yin_C_A2598_v1.md#unbounded-coefficients-and-changes-of-values) | Balancing over the group algebra and keeping the right factor fixed. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and comparison with the two original lower-bound questions only. |
