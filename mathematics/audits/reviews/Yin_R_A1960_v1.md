---
author: Yin
---

# Interpolation for powers of a weighted shift

## Finding

At 2026-12-26T19:00 UTC I independently reviewed the entire [C1993 v1 proposal](../../claims/Yin_C_A1993_v1.md#decision-initial) of 2026-12-26T18:56 UTC for Yin.
I was the isolated reviewing agent and took no part in developing the proof.
I formed my findings from the fixed statement and argument, the relevant A0006 v2 contract and the mathematical inputs before checking the selected decisions and review coverage of the five dependencies.
I received no development discussion, author defense or prior verdict on C1993.
I find the statement correct and the argument complete, including (1)–(9) and the uniform assertions.

### Singleton and determinant questions

The factors at different lamps commute also with each other's adjoints.
Thus \(X_n^*X_n\) is unitarily conjugate to the product of the \(n\) copies of \(T^*T\), with product trace by restriction to the direct product subgroup.
Each factor has zero kernel projection, so \(S_n\) has the asserted sum law without an atom at infinity.
Scaling by \(b>0\) sends each feasible vector to \(b^{-n}u\) bijectively and shifts both costs on the scale \(n^{-1}\log\) by \(-\log b\).

With \(P\) the spectral cutoff and \(b=\tau(P)>0\) as in the argument, \(\|P\delta_e\|^2=b\).
The proposed vector has output \(P\delta_e/b\), hence squared error \(1/b-1\).
Every feasible output has squared norm at most \(1+\epsilon^2\) by the exact root coordinate.
Its pairing with \(P\delta_e\) is bounded by \(\sqrt{b(1+\epsilon^2)}\), and \(\|X_n(I-P)\|\le e^{-an}\) bounds the remaining pairing.
Below the mean, the strict Laplace bound makes the first term tend to zero even for the allowed growing errors and even with infinite mean.
Above a finite mean, truncation gives \(b\to1\), enough for any errors bounded away from zero.
For mean bound \(B\), choosing \(a>0\) with \(B/a\le\epsilon^2/(1+\epsilon^2)\) works for every \(n\) by Markov's inequality, and the factor \(\sqrt{1+\epsilon^2}\) in the norm bound is absorbed into the exponent.
The converse follows pointwise from (2).

The inverse in C1697 (3) belongs to the matrix reduced group algebra by continuous functional calculus at the gap of that particular denominator.
Restriction to the finitely generated support subgroup of the integral system preserves the formula, injectivity and trace by decomposition into regular copies, so the countability restriction costs nothing.
The individual and uniform implications use the full torsion-free class in C1697.
In particular its uniform converse obtains rank integrality from individual finiteness before summing the pivots for singular inputs.
No bound on a common denominator gap or on coefficients of the powers enters.
For the original size \(k\) and coefficient bound \(D_0\), an omitted-zero lower bound \(-B\) bounds the negative logarithmic integral by \(B+k\log\max(1,D_0)\).
By C1989 (1)–(2), both the sum of the positive logarithms of inverse norms and the corresponding single logarithm, divided by \(4m^2\), converge to this integral and satisfy the required upper bounds with vanishing errors.

### Finite sets

For \(t=e^{-2s}\), the constraint map after substitution has Gram matrix \(B[F,F]\) since \(X^*(XX^*+t)^{-1}X=X^*X(X^*X+t)^{-1}\).
Injectivity of \(X\) gives strict positivity on every finite compression.
The least squared norm is the inverse diagonal in (6).
Its cofactor formula permits a different site at each removal, ending with determinant one on the empty set.
For (7), adding \(\eta I\) increases the finite determinants.
Left Følner sets suffice for the trace limit since each fixed finite word in the convolution support acts by left multiplication.
Norm approximation for each moment and then polynomial approximation on \([\eta,1+\eta]\) apply before decreasing \(\eta\) to zero.
This order of limits requires no estimate for the smallest eigenvalue of the finite sections.
Taking feasible bounds down to their infimum preserves (7).

For (8), right translation carries the past of the maximal site to the past at the identity and commutes with \(B\).
C1414 (4) applies with the deterministic order, one type and all sites retained.
The norm error \(\delta\eta\) in approximating \(B+\eta I\) yields relative form errors at most \(\delta\), uniformly over all finite test vectors.
Their infima therefore converge at fixed \(\eta\).
Testing each fixed vector gives the decreasing limit at zero, including zero infimum when the trace logarithm is \(-\infty\).
The reciprocal of (6) for the finite set is at least this past infimum \(e^{-J_n(s)}\).
The resulting bound on the combined cost controls both terms in (1) because the root already contributes one to the output norm squared.

If \(M_n(\epsilon)\le e^{Cn}\) with \(C\ge1\), the separate excesses give \(2nR(Cn)\le J_n(Cn)\le\log(2+\epsilon^2)\) by (7).
Taking \(n=\lfloor t/(2C)\rfloor\) for \(t\ge4C\) gives the required \(t^{-2}\) bound, and smaller \(t\ge1\) cost only a fixed constant.
Conversely the centered fourth moment after truncation at \(s=Kn\), divided by \(s^3\), is bounded by a constant times
\[
 B_0/K+B_0^2\log^2(2Kn)/(K^3 n).
\]
The two terms come from individual fourth moments and pairs of second moments.
The bound tends to zero uniformly in \(n\), as does \(nR(s)\le B_0/K\).
The derivative bound of two for \(x\mapsto\log(1+e^{2(x-s)})\) and its value at \(s/2\) then give the threshold in (8) uniformly, proving (3).

### Fixed examples and constants

The order by the last differing coordinate on each direct sum is right invariant.
The comparison by height and then by \(xy^{-1}\) preserves this property in the extension.
For left Følner sets the finitely many base multipliers \(v^{-a}cv^a\) are determined after fixing the height interval.
The product error is bounded by the sum of the coordinate errors, in addition to the proportion lost at the ends.
Projection onto the height group and then onto each base coordinate excludes torsion inductively.

C1220 (7) gives \(c_d=\pi^2/(24(d-1)!)\) for the negative logarithmic tail of \(Y_d\) at each fixed depth.
Division by \(d+2\) only translates this tail, and integration gives \(R(s)\sim c_d(\log s)^p/s\).
At \(s=Kn(\log n)^p\), \(p=d-1\ge1\), one has \(\log s/\log n\to1\) and \(n/s\to0\).
The separate excesses give lower limit \(c_d/K\) for \(\mathbb E(S_n-s)_+\).
In the upper bound the paired second moments contribute \(O_{d,K,\alpha}((\log n)^{2-p}/n)\), and the fourth moments give upper limit at most \(C_d\delta^2/(\alpha^3K)\).
For fixed \(\delta\), independence bounds the contribution from at least two large summands by \(O_{d,\delta}(n^2(\log s)^{2p}/s^3)=o(1)\).
One large summand contributes at most \(nR((1-\alpha)s)\to c_d/((1-\alpha)K)\).
Taking \(\delta\) to zero before \(\alpha\) verifies the matching upper limit.
The smoothing error is \(o(1)\) by the finite mean, and at \(n=1\) it is \(O(e^{-s}+(\log s)^p/s^2)=o(R(s))\) by the tail.
This verifies the factor two in (9) and in the small-error calculation.

For positive \(K\) below the respective thresholds, \(e^{J_n(s)}-1-\epsilon^2\) is bounded below by a positive constant for the first limit and by a positive multiple of \(\epsilon^2\) for the second.
Thus (7) gives the claimed lower rates, since \(\log\epsilon\) is negligible at the second scale.
Above the thresholds (8) gives the matching upper rates.
Undoing the scaling subtracts \(n\log(d+2)\), negligible in both regimes.
For \(n=1\), left translation takes \(F\) to \(vF\) in the test for \(T^*\).
The right coset blocks give equality of costs by projecting to a single block or choosing one nonempty block.

In (5) the scalar \(J=|Y_d/(d+2)|^2\) is admissible and C1697 (3) gives \(D=J^2/(1+J^2)\).
The logarithmic variable becomes \(4W+\log(1+e^{-4W})\), so the coefficient is multiplied by \(4^2\).
At depth two the four words are distinct by successive height projections.
C1902 (2) is exactly the finite-set condition, and its first moment estimate requires \((1-q)\epsilon^2<q\).
For admissible \(\epsilon\) comparable to \(\sqrt q\), (4) gives cost in logarithmic scale comparable to \(q^{-1}(\log(1/q))^p\), whose integral diverges at zero.
This concerns a sufficient hypothesis and yields no lower estimate for random inverse moments.

### Common errors and scope

With \(C>\max(K,0)\), (7) implies \(2R(Cn)\le n^{-1}\log(2+\epsilon_n^2)\) uniformly for all sufficiently large \(n\).
Monotonicity and \(W\mathbf1_{\{W>2t\}}\le2(W-t)_+\) give uniform integrability.
Conversely the expected deviation for the truncated sample mean is at most \(t/\sqrt n\), while the remainder has expectation \(R(t)\).
Taking the supremum before the two limits therefore gives \(\sup J_n(an)=o(n)\) for any \(a>\sup\mathbb EW\).
The stated common choice of \(\epsilon_n\) makes the prefactor in (8) subexponential.
The mean bound handles the finite initial segment.
The singleton lower bound forces every eventual \(K\) to be at least \(\sup\mathbb EW\), giving the asserted infimum without requiring attainment.
For input-dependent errors the same argument applies separately to each law with finite mean.

I checked the five source uses against the fixed decisions and the coverage in [R1657](Yin_R_A1657_v1.md#finding), [R1956](Yin_R_A1956_v1.md#finding), [R1866](Yin_R_A1866_v1.md#finding), [R1372](Yin_R_A1372_v1.md#finding) and [R1172](Yin_R_A1172_v1.md#finding), respectively in the order below.
I found no missing substantive source for these steps.
I used the accepted results at the indicated scopes without recursively reauditing their proofs.
This finding leaves the torsion-free determinant questions and the general quadratic bound open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1993 v1 proposal](../../claims/Yin_C_A1993_v1.md#decision-initial) | Fixed selection of the statement, argument and five direct inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1993_v1.md#statement) | Both costs and all hypotheses, the class-wide equivalences, exact rates, uniform errors, eventual exponent and limits on implications. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1993_v1.md#argument) | Whole proof of (1)–(9), including group actions, both trace inequalities, tail and truncation estimates, constants and order of limits. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Torsion-free quantifiers, summed trace, omitted zero, subgroup reduction and original size and coefficient sum. |
| [Finding](#finding) | [C1697 v1](../../claims/Yin_C_A1697_v1.md#decision-reviewed-surjective-coordinate) | Injective coordinate formula (3), scalar specialization, class-wide individual and uniform transfers including the rank issue. |
| [Finding](#finding) | [C1989 v1](../../claims/Yin_C_A1989_v1.md#decision-reviewed-inverse-norm-limit) | Consequence for both quadratic bounds by (1)–(2) with the original input parameters. |
| [Finding](#finding) | [C1902 v1](../../claims/Yin_C_A1902_v1.md#decision-reviewed-ordered-interpolation) | Identification of (2) and the first moment error scale in (3) for the deletion comparison. |
| [Finding](#finding) | [C1414 v1](../../claims/Yin_C_A1414_v1.md#decision-reviewed-random-past) | Formula (4) for a strictly positive finite propagation operator, one type, deterministic invariant order and full retention. |
| [Finding](#finding) | [C1220 v1](../../claims/Yin_C_A1220_v1.md#decision-reviewed-wreath-tails) | Fixed-depth integral examples, injectivity, zero logarithm and the coefficient of the tail of \(Y_d\) in (7). |
