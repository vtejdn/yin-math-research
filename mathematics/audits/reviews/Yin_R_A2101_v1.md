---
author: Yin
---

# A resolvent support test for equality of singular laws

## Finding

At 2026-12-27T20:32 UTC I found the full [statement](../../claims/Yin_C_A2132_v1.md#statement) of [C2132 v1 as proposed at 20:29 UTC](../../claims/Yin_C_A2132_v1.md#decision-initial) proved by its [argument](../../claims/Yin_C_A2132_v1.md#argument).
I reviewed it independently for Yin in a separate agent context and took no part in developing the proof.
I formed my mathematical judgment from the fixed proposal, the relevant Task contracts and the necessary mathematical inputs, without development discussions, defenses or prior findings on the proposal.
I then checked the decisions and review coverage of the direct dependencies.

### The two directions at fixed \(t\)

The lower bound \(R_H(t)\ge (1+t\|X_H\|)^{-1}I\) puts the distinguished site in each column on both sides.
For paths with the same endpoints and left multipliers \(p,q\), the closed multiplier \(q^{-1}p\) must fix the chosen initial lift, which forces \(p=q\).
Conversely triviality of all closed multipliers makes transport from any root well defined, with the identity prescribed at the distinguished root.
Each step projects correctly, including on infinite components since the paths are finite.
This uses only the path argument in C2131, checked against [R2100](Yin_R_A2100_v1.md#finding).
Distinct uncollected labels at one site projecting to the same output give a loop, so even exact scalar cancellation cannot hide a failed equation.

Transport preserves the column norm since the row and projected label recover the input site.
In each output row, projection is a bijection from the possible lifted outputs onto the possible outputs downstairs by (1).
Each output coefficient sums the identical finite list of contributions on both sides, since for each listed translation there is at most one contributing input in its column.
The identity move fixes the unique possible output above the required identity site.
Uniqueness for the invertible operator upstairs now identifies the entire transported column with the free inverse column, hence its possible outputs with \(V_{i\alpha}(t)\).

In reverse, \(e\in D_{jj}\) gives injectivity on each input support from that on the output sets.
The projected columns therefore retain all their nonzero entries and the same summation gives the inverse equation downstairs.
Uniqueness there recovers precisely the tested supports.
The free diagonal identity coefficient supplies the prescribed lift, and output injectivity gives every equation (1).
Neither direction projects an arbitrary infinite sum along a quotient fiber.

### Exceptional parameters

The Taylor coefficient of degree \(m\) at zero is \((-1)^m(X_F^m)_{j\alpha}(v)\).
The series converges in norm near zero, and each Fourier coordinate is continuous there and analytic along the positive resolvent interval.
This proves (4), including the zeroth power.
Restriction to the finite alphabet of the matrix and \(v\) preserves the trace computation on the identity coset, also for the empty alphabet.
The sole diagonal contribution to \(\mathrm t(CR_F)\) extracts the label \(v\) in entry \(j\alpha\), and \(\mathrm t(C^*R_F)=\overline{\mathrm t(CR_F)}\).
Thus the two choices of \(B\) extract the real and imaginary parts with the indicated sign.

For fixed \(t>0\), \(M\ge I\) gives a positive invertible interval about \(y=0\).
With \(Z=I-(M+yB)/c\) and \(\|Z\|\le q<1\) there, the derivative of \(-\mathrm t(Z^n)/n\) is \(\mathrm t(B Z^{n-1})/c\) by cyclicity, bounded by \(b\|B\|q^{n-1}/c\).
Summation gives (5) with the summed trace and the full determinant.
The auxiliary \(c,q\) enter only this justification.

C1744 applies to a square polynomial whose real coordinates belong to \(K[t,y]\).
The determinant is positive at \(y=0\), and its derivative is specified by the real difference quotient limit with nonzero increments.
Eliminating quantifiers before specialization keeps the polynomial signs over \(K\), even for dependent real parameters.
After discarding identically zero polynomials the signs are constant locally off the remaining roots.
A zero there would force an interval of zeros, impossible for a nontrivial analytic coefficient.

One failed injectivity test in (2) for the union sets fixes two witnesses once and for all.
Their two coefficient functions may coincide, but both are nontrivial.
At any passing parameter at least one must vanish, so the product of their two nonzero exclusion polynomials suffices.
Conversely all instantaneous sets are subsets of the union sets by (4).
Since \(K\) and its real algebraic extension inside \(\mathbb R\) are countable, this proves all four equivalences without a uniform bound on the supports or polynomial degrees.

### Consequences and source scope

Under the four equivalent conditions, projection is injective on each \(V_{i\alpha}\), hence on \(U_{i\alpha}\subseteq V_{i\alpha}\), so no power loses a coefficient.
The zeroth power reserves the identity on the diagonal even for powers with zero identity coefficient.
Consequently all summed Gram moments agree, including total mass \(b\).
Compact support determines the measures, and the square root preserves the atom at zero.

For \(r>0\), C1740 gives the integer rank and the asserted exponent for arbitrary reduced words.
Integrating the positive mass through \(s\) against \(ds/s\) up to one gives a finite negative logarithmic part.
Boundedness controls the positive part, and rank zero gives the stated empty integral.
For an integral lift, the free group argument of C2111 uses the positive integer product of nonzero Gram eigenvalues in each finite quotient, with the singular logarithm half the Gram logarithm.
Upper semicontinuity with value zero at zero preserves the lower bound in the weak limit, as checked in [R2080](Yin_R_A2080_v1.md#finding).

In C2126 (7)–(8) the Laurent letters have invertible images in any group.
At equality the polynomial border factors through exactly its substituted rank, so its first factor is injective and its second factor \(V\) has full row rank.
The kernel projection \(I-V^*(VV^*)^{-1}V\) is rational, with \(I\) for zero intermediate size.
Rational kernel transport through the invertible elimination and removal of the pivot give \(p=\pi_{\ker A_G}\).
Then \((X_G+p)^{-1}A_G^*\) gives the relative inverse and multiplication gives both supports in the actual division closure, as in [R2095](Yin_R_A2095_v1.md#finding).
This step needs no probabilistic hypothesis on the substitution.

I found the source coverage adequate at these interfaces.
The selected decisions of C1744 and C1740 respectively incorporate the separate edge quotient and block count inputs left to separate acceptance in [R1704](Yin_R_A1704_v1.md#finding) and [R1700](Yin_R_A1700_v1.md#finding).
I used Coste's October 2002 text through the recorded checks of Theorem 1.9, its rational coefficient remark and Theorem 2.6.
Sauer's thesis, Theorem 5.21, concerns coefficientwise traces of rational series over virtually free groups and serves only as comparison.
I reused these source inspections without a new audit of the original proofs.
The support criterion suffices for equality of the singular laws and gives no general resolution of A0001, A0003 or A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2132 v1 statement](../../claims/Yin_C_A2132_v1.md#statement) | All hypotheses, tests (1)–(2), four equivalences, exceptional set and matrix conclusions including (3). |
| [Finding](#finding) | [C2132 v1 argument](../../claims/Yin_C_A2132_v1.md#argument) | Entire proof, including both transports, (4)–(5), the fixed collision, moments and all consequences. |
| [Finding](#finding) | [C2131](../../claims/Yin_C_A2131_v1.md#decision-reviewed-support-walks) | Path independence and normalization for the equations on sites, extended here to uncollected terms. |
| [Finding](#finding) | [C1744](../../claims/Yin_C_A1744_v1.md#decision-reviewed-exact-determinants) | Full determinant graph for the square polynomial with variable real and imaginary parts. |
| [Finding](#finding) | [Cos00](../literature/Cos00/readme.md#elimination-with-rational-coefficients) | Rational quantifier elimination for the derivative and zero sets with real parameters retained. |
| [Finding](#finding) | [C1740](../../claims/Yin_C_A1740_v1.md#decision-reviewed-sharp-exponents) | Positive singular bound (1), integral rank and logarithmic finiteness for the free lift. |
| [Finding](#finding) | [C2111](../../claims/Yin_C_A2111_v1.md#decision-reviewed-adaptive-subgroups) | Nonnegative omitted-zero logarithm for an integral matrix on a free group. |
| [Finding](#finding) | [C2126](../../claims/Yin_C_A2126_v1.md#decision-reviewed-uniform-markings) | Algebraic equality argument (7)–(8) for the actual kernel and support projections and relative inverse. |
| [Finding](#finding) | [Sau02](../literature/Sau02/readme.md#yin) | Theorem 5.21 of the thesis for comparison only, with no logical use in the proof. |
