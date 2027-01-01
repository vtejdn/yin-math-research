---
author: Yin
---

# Recovery of the formal parameter at thirteen primes

## Finding

At 2027-01-01T18:34 UTC an isolated agent for Yin independently checked the full statement and argument of C2940 v1, including the arithmetic application, the cited interfaces and the finite computation.
The reviewer took no part in development and received the fixed mathematics and scoped inputs below without proposer discussion, defenses or prior verdicts.
I find (I)–(IV) and the stated consequences supported.
There is one local omission in the list of dominant indices for \(g\) at three, detailed below.
It affects neither the degree bound nor the list in (4).
No mathematical dependency of this claim remains unresolved at the inspected scope.

### Common factors and boundary radii

At the parameter \(1/8\) the symmetric law of C2218 gives the recurrence of C2301 by expanding the two equal moments, in particular \(M_1=7/9\).
I checked the order and valuation conditions of C2301 (2), its normalization by \(n!\), and the passage to the row at \(kr\) including \(p\mid k\).
The factor \(C_d(t,1)/t\) there is evaluated after polynomial division.
As a check of the table I evaluated (4) of C2301 at each element of each of the thirteen prime fields.
Using \(C_d(x,z)=(-1)^d(z-\prod_{i=0}^{d-1}(1-2x/(2i+1)))/d!\), the value of \(C_d(t,1)/t\) at zero is \((-1)^d\sum_{i=0}^{d-1}2/(2i+1)/d!\).
All denominators are units and there were no roots of \(H\).
This gives the required valuation equality on every multiple of \(r\).

The weighted division works over the base field because the tail divided by the last maximal coefficient has norm strictly below \(s^{n_s}\).
Each successive correction is bounded by the previous error times this norm divided by \(s^{n_s}\).
The normalized unit reduces to one, so substituting \(w=\psi(x)\) preserves the indicated reduction of \(W_s\).
A putative pole of an integral coefficient of a monic factor would give a unique term of highest pole order in its integral equation.
After scalar preparation and cancellation over a splitting field the remaining series descends by its formal expansion.
This places both monic factors in the disk ring, so multiplicativity gives norm one for each scaled monic factor.
Monic division of \(C\) and separate normalization therefore allow the common reduction test.
On restriction the difference of the two series still has both preparations up to units.
Reduced monic degree gives uniqueness of the remainder, hence \(W_t\mid W_s\) for \(t<s\).
The Bézout identity for the larger disk persists in the smaller fraction field, giving \(G_t\mid G_s\).

For \(f\) the free digit at position \(j\) and the condition \(r\mid n\) give exactly the indices \(kp^j-1\) listed in the proof.
They have gcd \(r\) and are units modulo \(p\).
Cancellation of coincident leading exponents in the rational presentation leaves \(C\) unchanged.
Its binomial reduction forces common factors onto the two axes or lines through the origin.
The difference excludes the axes, and differentiation makes each of its allowed lines simple.

For \(g\) the digit maximum in (1) occurs at \(kp^j\) with \(1\le k\le p\), and the fractional part requires \(r\mid k\) for equality.
At \(p=3\) one has \(r=1\), so the list just after (1) omits \(n=3^{j+1}\).
Indeed \(s_3(n-1)=2(j+1)\) there and (1) is an equality with right hand side \(j\).
The gcd remains \(rp^j\) and the extra monomial creates no additional possible common line.
For \(l=p^j\) its binomial coefficient reduces to \(p=0\) in the residue field, and all other \(l\) are covered by the strict bounds in the argument.
Thus this endpoint belongs only to the initial maximum for \(g\), leaving (4) unchanged.

### Separation of roots

The powers of \(\eta_j\) have distinct values modulo \(\mathbb Z\) through degree \(p^j(p-1)-1\), and their span is the whole coefficient field by its defining equation.
The Gauss field has the same discrete value group and the residue of \(u\) is transcendental.
Multiplying the valuation by \(p^j(p-1)\) before applying The26b U001 and dividing afterwards preserves the intended normalization on the finite splitting extension.
A root of the scaled monic polynomial is integral and its residue lies on one of the indicated nonzero lines.
Coprimality excludes denominator zeros, and repeated roots of \(C\) would be critical points of a nonconstant rational function in characteristic zero with transcendental image.
Consequently all the roots are simple before reduction.
Completion permits evaluation of the prepared series at each root.

For \(l<p^j\), a loss of one \(p\)-adic digit when \(v_p(l)<v_p(n)\) exceeds the target loss \(1/(p-1)\).
Otherwise digit \(a=v_p(n)\) of \(n-1\) loses at least one unit of weight \((1-p^{a-j})/(p-1)\).
The remaining loss from \(T^l\) is at least \(p^{a-j}/(p-1)\) at the test radius.
Equality forces the second row of (4), with binomial residue \(-1\).
For \(l\ge p^j\) the bound on \(g\) and the residue \(k\) of the binomial coefficient give exactly the first row.
At each such \(l\) the distinct leading powers of \(Y/\lambda_j\) survive by transcendence.
Uniform decay in \(n\) justifies grouping the sums.
Rescaling \(T\) down makes the linear term unique, while rescaling up within the unit disk makes \(l=p^j\) unique, using the common coefficient bound above this index.
This proves (2).

The substitution in \(C(Y,Y+Y^2U/\rho)\) is injective on the polynomial ring by comparison of the highest \(U\)-degree.
The eventually unique dominant power of \(Y\) gives a fixed nonzero residue polynomial in \(U\), so the unit residue of \(U\) is algebraic over the prime field.
The residue of \(Y/\lambda_j\) remains transcendental over it.
In the reduction of (3) the coefficient at degree \(p^j\) therefore vanishes separately, with only \(n=p^j-p^a\) contributing.
The factor \(\eta_j^{n+p^a}=\theta\) cancels the normalizing denominator.
The unit part of \(n!\) is \((-1)^{j-a}\) modulo \(p\) by block products and even \(v_p(n!)\).
The sign of \(n/p^a\) cancels the binomial sign in (5).
Changing the C2301 normalization gives precisely the factors \(d_i\), with \(h\) extra factors only for \(a=0\) after full periods.
For arbitrarily large \(j\) as chosen in the argument, the terms with \(a>0\) sum to zero in characteristic \(p\), whereas \(E_*C_*^{-h}\bar U\ne0\).
The finite residue set is independent of \(j\), so this excludes repeated residues on a cofinal sequence and bounds every \(d_s\) by \(r\).

### Descent and exact computation

The diagonal gives equality \(d_s=1\) at three.
Elsewhere the base field coefficient bound rounds to \(p^{-1}\) below total degree \(d\), and the only possible equality after scaling is killed by \(G_s(0,0)=0\).
Above degree \(d\) the strict inequality \(s>s_0\) suffices.
The resulting homogeneous monic reduction divides the lowest form of the difference, a nonzero multiple of \(v^r-u^r\).
The two layers use lifts in \(\mathbb Z_p\), whose ambiguity vanishes modulo \(\pi^2\).
Only the logarithm can retain the degree \(p\) term.
On a nonidentity line the complementary reduction is a nonzero scalar times \(u^{r-d}P'(u^r)\).
Dividing the specialized identity by \(\pi\) gives (6) because \(P'(0)\ne0\) and substitution of \(u^r\) preserves the strict degree bound on a remainder.
Since \(h<p\), the derivative has degree \(h-1\), giving exactly the two vanishing tests.

I inspected and ran J24 using its stated command.
The row starts at \(r\lfloor(n-1)/r\rfloor\) because all earlier scaled moments acquire a positive power of \(p\).
The exact division of \(1-q^n\) by \(p\) on multiples of \(r\) leaves a unit through \(3r<p\).
For \(g\), differentiation of \(P\) cancels the index \(i\) in \(b_i/(ir)\), leaving \(b_i/r\).
The quotient routine solves the triangular product equations with invertible constant coefficients.

Independently I used the full integer recurrence through degree 180 with common denominators \(L_n=\prod_{m=1}^n(1-q^m)\).
For \(N_n=L_nM_n\) each earlier moment in the unscaled row contributes its original multiplier times \(N_i\prod_{m=i+1}^{n-1}(1-q^m)\).
Through \(3r\) I reduced \(N_n/(L_n/p^{\lfloor n/r\rfloor})\) and obtained the quotient coefficients by expanding the reciprocal through degree two.
Every entry in the twelve rows agreed, with both \(F_1\) and \(G_2\) nonzero throughout.
I also recovered the example at nineteen and \(P_*=5513062036097587007546911\).
This finite check excludes the required divisibilities at precisely the twelve primes tested.

### Formal and arithmetic consequences

Weighted division expresses the whole disk field as \(F_0(x)\).
The minimal polynomial over \(F_0(A(x))\) still divides both fiber polynomials after scalar extension, hence has degree one.
For any \(\tau<1\) in the specified value group the unbounded norms give a coefficient disk containing the composed series.
Formal Laurent substitution is injective for every nonzero \(Z\) of positive order, even when \(A\) has a pole at zero.
It gives meromorphicity on that disk before any analytic substitution of \(Z\) is needed.
The monic equation then gives analyticity and the leading term forces \(|Z|_\tau\le s\).
Taking the limit coefficient by coefficient proves (II).
The logarithm converges on each such disk for an integral power with constant one, and division by any fixed nonzero integer preserves convergence.
The two inverse germs have unit linear coefficient away from three in \(S\), as required for the example.

Applying (II) to \(c\chi\) forces the factor \(9P_*\) locally in \(c\) at \(S\).
Outside \(S\) the linear coefficient \(\pm7kc/9\) allows precisely the removal of the factors of \(k\) supported on \(S\).
Thus (III) implies \(|c|_\infty\ge9P_*/(7k_0)\).
C2936 (1) applies to \(c\phi\) with independent small linear maps at the finite places and gives (IV), also immediate for a constant map.
Nonzero powers of the determinant and nonzero scalar multiples of the moment series preserve the algebraicity test.
The strict inequality excludes the derivative condition even at the stated threshold.

### Source coverage and limits

The cited inputs suffice for the uses checked.
I used the specified The26b source inspection for existence of a normalized valuation extension and C2936 for the complex estimate, without a new audit of the underlying external proofs.
I read CDT25 in the author PDF, printed and PDF page 9.
Theorem 2.0.1 requires the rational auxiliary function regular at zero, an integral pullback by a formal parameter tangent to the identity, and a complex map of derivative magnitude greater than one at zero.
Its analyticity conditions on the pulled back series imply the needed meromorphic algebraicity and impose no convergence condition on the formal parameter at the listed primes.
Only the compatibility of hypotheses is used.
The review covers the upstream interfaces at their indicated scopes and gives no general denominator-prime conclusion, group realization or completion of either lower-bound question of A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2940 v1 statement](../../claims/Yin_C_A2940_v1.md#statement) | Both series, all thirteen primes, all indicated radii, (I)–(IV), example and application. |
| [Finding](#finding) | [C2940 v1 argument](../../claims/Yin_C_A2940_v1.md#argument) | Whole proof including the endpoint observation at three and the exact tests. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Scope comparison only. |
| [Finding](#finding) | [C2218 v1 statement](../../claims/Yin_C_A2218_v1.md#statement) | Symmetric law and moment recurrence. |
| [Finding](#finding) | [C2218 v1 argument](../../claims/Yin_C_A2218_v1.md#argument) | Stationary construction and expansion giving the moments. |
| [Finding](#finding) | [C2301 v1 statement](../../claims/Yin_C_A2301_v1.md#statement) | Equations (1)–(6) and thirteen-prime table. |
| [Finding](#finding) | [C2301 v1 argument](../../claims/Yin_C_A2301_v1.md#argument) | Normalized recurrence and root test at the listed primes. |
| [Finding](#finding) | [C2936 v1 statement](../../claims/Yin_C_A2936_v1.md#statement) | Series, places and complex estimate (1). |
| [Finding](#finding) | [C2936 v1 argument](../../claims/Yin_C_A2936_v1.md#argument) | Complex estimate interface and coefficient norm conventions. |
| [Finding](#finding) | [C2937 v1 statement](../../claims/Yin_C_A2937_v1.md#statement) | Disk rings and fields with the indicated change of constants. |
| [Finding](#finding) | [C2937 v1 argument](../../claims/Yin_C_A2937_v1.md#argument) | Closed disk division, cancellation and finite pullback. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#finite-extension-valuation) | Normalization on a finite extension of the Gauss field. |
| [Finding](#finding) | [CDT25 author PDF](../../literature/pdf/CDT25--author.pdf#page=9) | Theorem 2.0.1 hypotheses on page 9. |
| [Finding](#finding) | [J24 reproduction](../../computations/programs/Yin_J_A0024/readme.md#reproduction) | Parameters, command, report and finite scope. |
| [Finding](#finding) | [J24 program](../../computations/programs/Yin_J_A0024/layers.py) | All rows, scaling, quotients and product in the inspected version. |
