---
author: Yin
---

# Independent review of the stationary quadratic moment test in C2894 v1

## Finding

At 2027-01-01T08:14 UTC, an isolated reviewing agent for Yin checked the complete statement and argument of C2894 v1 and found them valid in the stated range.
The reviewer had no part in proof development and received only the fixed mathematical inputs listed below, the claim's introductory text, the review instructions and the applicable rules.
No prior assessment, review, development discussion or author response was consulted.
The review treats C2218 v1 as a supplied result and checks its applications here.

### Two solutions and the parametrization

The normalized annihilator exists precisely when the class of \(1\) in the quotient by the image of \(L\) is nonzero.
On reducing \(L(y^r)\), the lower positive diagonals are invertible and a nonzero constant remainder would give a certificate.
This yields \(g\) and, with the constants, at least two independent kernel elements in \(V_{p-1}\).
Distinct leading degrees of a triangular kernel basis are multiples of \(r\), so any third degree there is at least \(2r\).
In dimension two the restricted normalized functional and top coefficient extraction span the annihilator by rank-nullity.
Both vanish on \(L(y^p h)\), the first by extension and the second because \(m+r-1\le p-2\), including at \(r=m\).
Subtracting a preimage therefore gives the degree \(p+r-1\) solution.
Conversely, the high part of a monic solution of that degree must be \(y^p h\) by uniqueness in the kernel of \(A-qB\).
Its low part puts \(2qBh+2x^p\Delta h\) in \(L(V_{p-1})\), and \(Lh=(q-1)Bh\) puts \(Bh\) there as well.
Thus \(x^p\Delta h\) lies in the same image, and C2218 (6) gives the converse with the stated lower-degree hypothesis.

Since \(r\mid d\) and \(3\le r<p\), we have \(d\ne p\).
Together with \(d<2p\) and \(0<d-r\le p-1\), this excludes vanishing of \(rd(d-r)\) modulo \(p\).
This checks the derivative determinant and, using the next diagonal \(1-q^{-1}\) and the coefficient \(2n^2\) for \(n=r,d\), the nonzero term of degree \(rd-1\) in \(f^r-g^d\).
The polynomial degree argument for the extension index uses distinct leading degrees modulo the polynomial degree and needs no separability hypothesis.
The index divides \(\gcd(r,rd-1)=1\).
The midpoint identity and its derivative at \(1\) give the first pair of equalities.
At \((q+1)/(q-1)\) the derivative gives \(qP'(v)+P'(u)=q(q+1)P'(v)\), and \(x=0\) gives the final identification.
For \(q=-8\) the displayed rational parameters are distinct, so only primes dividing denominators or nonzero differences can cause collisions among the six parameters.

### Cyclic coordinates

The two geometric series give the stated generating function, with coefficient \(\tfrac12(\binom{n+k}{2k}+\binom{n+k-1}{2k})\) for \(k\ge1\).
This verifies the factorial and product expressions before reduction and the symmetry and vanishing for \(k\le m\), where \((2k)!\) is invertible.
In the truncated ring \(t-1\) starts with \(z\), so its successive powers give an invertible triangular change of basis and \(t^Q=1\).
Consequently \(D\) on the coordinates amounts to multiplication by \(t-1\) inside the functional.
The two even powers and \(z^n=t^n(t-1)^n\) yield (3) in both directions, including \(n=0\) and the vanishing for \(2n\ge Q\).

For (7) the symmetric sum of powers of exponent \(Q+2i\) has degree at most \(M+i\le Q-1\) in \(z\).
Thus reduction determines the entire remainder after subtracting \(z^Q A_i\), even at \(i=M\).
For \(1\le i\le M\) the exponent \(2(Q-i)\ge Q\) kills the other branch modulo \(z^Q\), giving the inverse-power identity as well.
The new unknowns are the values on \(z^Q,\ldots,z^{Q+r-1}\).
Since \(q^Q=q\), the first \(r-1\) diagonals are nonzero and the last vanishes.
The relation from \(Ah=qBh\) has final coefficient \(4^{r-1}\ne0\), so (4) is the sole compatibility condition for each given functional.

### Transpose and first power

The coefficient pairing is nondegenerate by its antidiagonal matrix.
The substitution for \(B\) preserves the paired coefficient since powers \(Q,\ldots,2Q-2\) contribute zero and \(q^{Q-1}=1\).
In the translation for \(A\), expanding \((1+t^Q)^a(1+t)^b\) for \(aQ+b\le4Q-3\) leaves only \(2Q-1,3Q-1\) as contributing exponents.
The translated coefficients have weights \(1,2\epsilon\).
The signed correction therefore uses \(W(x-1)-W(x+1)=-2(AH+x\Delta H)\).
Since \((3Q-1)/2=(Q-1)+(M+1)\), truncating after the downward shift loses no term paired with \(f\) of degree below \(Q\).
The uncorrected constant coefficient at \(H=y^{Q-1}\) would be \(1+2(Q-1)=-1\), in conflict with \(Af(0)=1\) for \(f=y^{Q-1}\).

Monicity represents normalization and the degrees \(Q-1\) are cofinal.
The coefficient map preserves the leading term at the smaller height and pairs with \(u\) by pairing the original polynomial with \(u^p\).
Frobenius commutes with \(L\), so descending solutions remain solutions.
Finiteness at each height permits successive choices with arbitrarily high extensions when all heights are nonempty, without assuming surjectivity.

At \(Q=p\) the lower terms integrate in \(V_{p-1}\).
The chain rule gives \((\Delta G)'=\Delta G'+AG'/x\), hence the correction after differentiating is exactly the one in (5).
For \(H_0=(y-1)^{p-1}\), \(B^{-1}H_0=y^{p-1}\).
The even and odd binomial terms give the upper coefficients \(2\cdot4^{i-1}\) at \(p-1-i\) for \(1\le i\le m\) and the correction gives \(2\cdot4^i\) at \(m-1-i\) for \(0\le i<m\).
These disjoint ranges give \(2(d/dy)\ell(y/4)\) since \(4^m=1\).
The derivative kernel in degrees below \(p\) consists of constants, removable by \(\mathcal T(1)=1-q\).
For the additional row, pairing with \(x^p\Delta h=y^mR\) extracts \([y^m](HR)\).
Here \(\deg R\le r-1\le m\) and \(R(1)=(h(4)-h(0))/2=(q-1)h(0)\), confirming the sign and the product coefficient in (6).

### Sources and limits

The [prime reduction](../../claims/Yin_C_A2218_v1.md#reduction-at-a-prime) applies throughout the stated order range and supplies the exact image intersection used in both tests.
For \(q=-8\), the cube condition bounds the order by \((p-1)/3\) for \(p\equiv1\bmod3\), and orders one and two require \(p\mid63\).
A prime dividing \(N^2+N+1\) for a positive multiple \(N\) of three and the previous primes divides neither \(N\) nor \(N-1\), so the construction produces a new prime of the required congruence.
At \(c=1/8\), C2218's [good-prime test](../../claims/Yin_C_A2218_v1.md#a-test-at-good-primes) forces a denominator prime for each obstruction.
Its [finite denominator argument](../../claims/Yin_C_A2218_v1.md#eliminating-the-coefficients-uniformly) applies to rational moments with finitely many complex matrix coefficients and \(1/k\) for the normalized trace.
I found no missing substantive source for these deductions.
The strategy reference is provenance only.
This review establishes neither infinitely many obstructions nor realizability, and covers no determinant bound or completion of A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2894 v1 statement](../../claims/Yin_C_A2894_v1.md#statement) | All hypotheses and conclusions, including the conditional application at \(q=-8\). |
| [Finding](#finding) | [C2894 v1 argument](../../claims/Yin_C_A2894_v1.md#argument) | Entire proof, cyclic extensions, transposition, first-power test and source applications. |
| [Finding](#finding) | [C2218 v1 statement](../../claims/Yin_C_A2218_v1.md#statement) | Supplied stationary law, rational moments, finite denominator set and good-prime reduction. |
| [Finding](#finding) | [C2218 v1 argument](../../claims/Yin_C_A2218_v1.md#argument) | Applicability of the denominator and prime reduction arguments only. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison with both lower-bound questions and the limits of this test. |
