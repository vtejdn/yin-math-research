---
author: Yin
---
# The stationary formal determinant through degree \(pr\) and over the prime field

## Finding

At 2026-12-30T22:35 UTC an isolated agent for Yin independently checked the entire statement and argument of C2624 v1.
The reviewer had no part in developing the proof and received the fixed mathematics, the A0006 v2 contract and the cited mathematical inputs without earlier reviews, development discussions or defenses.
The argument establishes the stated equivalences, degree bound, counterexample to sufficiency of (16) and implication for group realizations.

For \(p\nmid k\), taking the monic root preserves every truncation because the first coefficient at which a unit differs from one is multiplied by \(k\) on taking its \(k\)-th power.
The even product of the two translated factors has leading monomial \(x^{4}\) for \(k=1\).
Factoring it with the independent moment variable and using \(\psi(1)=1\) accounts for the leading factors in (5), including \(Q P_0=x^2+Q\).
At each finite degree a finite residue field suffices and its proposed lift is free over \(\mathbb Z_{(p)}\).
The logarithm and exponential preserve the indicated congruences after truncation by the two valuation bounds in the proof, giving exactly (6) since \(2\) is a unit.

Below \(pr\), each positive multiple \(pj\) of \(p\) has \(j<r<p\).
The rows on these multiples form the Frobenius transform of the triangular system through \(j\), with all positive diagonals invertible there.
Thus the prescribed reductions agree with the power sums at those indices, and varying \(c_{pj}\) supplies the remaining digit through the unit \(-j(1-Q^{pj})\).
At the other indices one prescribes the reduction directly.
This includes \(p+r-1<pr\), the degree of the test in C2218 (6).

At \(r\) the lower positive diagonals determine the monic \(g\) with zero constant term, and the normalized functional kills the residual constant.
At \(pr\), \(Q^{pr}\equiv1\bmod p^2\) makes the top moment immaterial.
Adding the lower rows indexed by \(pj\) with the coefficients of \(\widetilde g\) gives precisely (7), with the constant row zero.
Modulo \(p\) the half difference of the two binomial corrections is \(-D/2\), and twice \(x^p\) times their half sum gives \(\sum_{d=m+1}^{p-1}y^d/d\).
Using the derivative of \(Ag=B_qg\) in (9) therefore leaves the coefficient of \(-D\) equal to
\[
 \frac{(X+1)^2 g'((X+1)^2)-(X-1)^2 g'((X-1)^2)}{2X}=J(X^2).
\]
The unique moments below \(r\) lie in the prime field, so the pairing with \(E(y^p)\) equals that with \(E\).
Changing the lift of \(g\) adds an annihilated image and \(Q^p\bmod p^2\) depends only on \(q\).
The leading coefficient \(2r^2\) of \(J\) is nonzero and the degree in (4) falls short of \((p-1)r\) by \(m+1-r\ge1\).
All remaining equations are linear over the prime field, so extension to \(K\) cannot change consistency.
The extra equation need not be assumed independent.
In C2301 (1) the substitution \(Q^p\) uses only the recurrence, whose lower denominators are units at \(p\).
Moving the top term before division gives the stated positive sign on \((Q^{pr}-1)M_r(Q^p)/p\), even if the moment itself is nonintegral.

For arbitrary truncations over the prime field the divisor sum from the product expansion gives (10).
For \(d\mid j\) the difference of the two powers gains at least \(1+v_p(j/d)\) digits before multiplication by \(d\).
The other divisors of \(pj\) already contain \(p^{1+v_p(j)}\).
Conversely the lower digits of \(a_i\) follow from \(a_{i/p}\) when \(p\mid i\), and \(-i c_i\) supplies the last digit.
Taking out \(i/j\) in both binomial coefficients proves that the row precision survives these choices.
Finite branching then gives a full series from solutions at arbitrarily large degrees.

For (11), (13) kills all the telescoping relations after projection at \(s=b-1\).
The same binomial lifting gives independence of \(Q\).
The replacement of \(a_i\) by its value on the projected exponent loses no required digit because the row at \(p^{b-1}j\) supplies at least \(b-1-v_p(i)\) factors of \(p\) when this is positive.
Conversely for \(i=p^s j<p^b\) with \(p\nmid j\), descent by (13) preserves precision \(s+1\), so a single map in (14) suffices for that truncation.
No compatibility across \(b\) is required.
In the quotient the extension from the cyclic submodule of \(1\) works because the annihilator of \(p^{b-s}\) in \(R_b\) is \(p^sR_b\), including both endpoint ideals.
Thus failure at level \(b\) means exactly that \(p^{b-1}\) times the constant lies in the image, giving (12).
At \(b=1\) projection kills precisely the stated differences, and at \(b=2\) division of the projected row for \(\widetilde g\) by \(p\) gives \(\pi_1(E-DJ^p)\).

For least \(b>1\), divisibility of the entire representative by \(p\) would give a certificate one level lower by (13).
The highest unit coefficient therefore has an exponent \(n\) prime to \(p\) and its projected diagonal forces \(q^n=1\).
At \(d=pn-m-1\) neither a lower term of \(f_0\) nor an exponent \(pd\) can contribute.
After division by \(p\) the two signed contributions per unit of the leading coefficient are \(2n(2n-1)\) and \(2n\), with nonzero sum \(4n^2\).
Only \(pU_1(\pi_1 f_1)\) can cancel this term modulo \(p^2\), which proves (15).

In (16) the invertibility of \(2k\) gives the unique odd series \(U\) with leading term \(x\), and the leading coefficient \(a^{-r}\) selects the sign after iterating either affine map on the square.
The proposed example has product \(z^2-1\).
Preservation of translation forces the coefficient of \(x^{-1}\) in the conjugating series to vanish, leaving \(a/2\) in the original square root instead of the example's \(-1/(2a)\).
Equality would require \(q=-1\), excluded by \(r\ge3\).

For \(q=-8\) the summed traces in C2244 (5) equal \(kM_n\) by C2218 (4).
The determinant identity holds in characteristic zero and only order-one products of primitive words contribute in a torsion-free group.
Consequently all coefficients are rational and lie in the same finitely generated coefficient ring.
C2218 (7) bounds their denominator primes simultaneously, and excluding also divisors of \(k\) permits the monic root over the prime field.
This proves the implication for each fixed realization.
Infinitely many obstructing primes remain to be established, and exclusion of this law would leave the torsion-free A0006 questions open.

The cited local inputs suffice for the mathematical deductions.
For attribution, the divisor-sum congruences in (10) are the prime-local form of the Witt ghost component criterion commonly called Dwork's lemma.
The proof here verifies the needed finite version directly.
The restricted inputs supply no external source locator for that identification, which remains to be checked separately.
This review covers the uses below and makes no assessment of the other results of the cited Claims or of Task completion.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2624 v1 statement](../../claims/Yin_C_A2624_v1.md#statement) | All parameters, truncations, fields, full series, degree bound and application. |
| [Finding](#finding) | [C2624 v1 argument](../../claims/Yin_C_A2624_v1.md#argument) | Entire proof through (16), including both directions of the tests and the group implication. |
| [Finding](#finding) | [C2218 v1 statement](../../claims/Yin_C_A2218_v1.md#statement) | Stationary law, trace normalization, recurrence and comparison degree in (6). |
| [Finding](#finding) | [C2218 v1 argument](../../claims/Yin_C_A2218_v1.md#argument) | Symmetric moment expansion, finite denominator set in (7) and the good-prime test. |
| [Finding](#finding) | [C2244 v1 functional equation](../../claims/Yin_C_A2244_v1.md#a-functional-equation) | Substitutions and the monic normalization in (1). |
| [Finding](#finding) | [C2244 v1 group obstruction](../../claims/Yin_C_A2244_v1.md#the-group-obstruction) | Summed trace identities and series (5). |
| [Finding](#finding) | [C2244 v1 determinant argument](../../claims/Yin_C_A2244_v1.md#passing-to-the-formal-determinant) | Characteristic-zero identity and cyclic product on torsion-free groups. |
| [Finding](#finding) | [C2301 v1 statement](../../claims/Yin_C_A2301_v1.md#statement) | Recurrence (1) alone at the lifted parameter. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Scope of the conditional exclusion relative to the torsion-free questions. |
