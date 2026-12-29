---
author: Yin
---

# Independent review of prime powers in stationary moments

## Finding

At 2026-12-29T09:52 UTC I found the full [statement](../../claims/Yin_C_A2301_v1.md#statement) supported by the [argument](../../claims/Yin_C_A2301_v1.md#argument), including the finite assertions at \(c=1/8\).
I checked the 09:50 UTC proposal through its initial decision, Git blob `3003fce4fc1cb618bce469028a312713475ee5e0`.
I was the isolated reviewing agent for Yin and took no part in developing the proof.
I read the proposal and then the cited parts of C2218 without proposer discussions, defenses or prior reviews of the proposal.

### The recurrence and the valuation bound

I checked the stationary law on the full parameter interval, including the contraction in angular coordinates at \(c=1/4\) by continuous extension.
Expanding \((1-X)^{2n}\sim q^n(X^2-1)^n\) and using symmetry gives (1) with \(d=n-j\).
The diagonal is nonzero over the rationals since \(q\le-4\).
Cancelling the even factors of \((2n)!/(2n-2d)!\) against \(n!/(n-d)!\) gives (3).

For \(r\nmid n\), the strict bound \(d<(l+1)r\) in (11) kills each term crossing a block, including \(l=1\) at equality in (2).
For \(n=kr\), the higher binomial terms in (12) have valuations at least \(a(j-1)-v_p(j)>0\).
Thus \(ns/(1-q^n)\) reduces to \(r\) even if \(p\mid k\).
The constant term of \((2d)!C_d(x,1)\) cancels by the odd double factorial formula.
For \(d\le r\) the difference \((C_d(n,q^n)-C_d(n,1))/n\) vanishes modulo \(p\), since \(v_p((q^n-1)/n)=a\) and \(2r<p\).
For \(l\ge2\), (13) is strictly positive by \(d\le lr\).
These bounds prove integrality inductively and leave exactly the recursions in (4)–(5), including the polynomial evaluation at \(t=0\).
The degree bounds follow by adding the degrees of the factors in each summand.

Starting from \(B_0=1\), (5) makes \(B_{kr}\) a unit for every positive \(k\) strictly before the first zero of \(H(kr)\), with no restriction on \(k\) if there is no zero.
In the latter case \(a>r/(p-1)\) gives divergence in (6).
For every fixed matrix size the unnormalized identity coefficient trace lies in the coefficient ring.
Reducing \(bM_{kr}\) to lowest terms and applying Bézout gives \(1/p\) once its valuation is negative.
For rational entries the integrality of \(bD^{2kr}M_{kr}\) gives (7) on letting \(k\) tend to infinity and using the integer valuation of \(D\).

### Independent finite arithmetic

I recomputed the following checks with exact integer and finite field arithmetic in Python and NumPy.
For each listed prime and \(353\) I computed \(r,a\), verified (2), and formed (4) directly in ascending powers of \(t\).
I divided the final numerator by \(t\) by dropping its zero constant coefficient and evaluated at every field element.
All orders and valuations agree, including \(r=1,a=2\) at three.
I obtained \(H=7+14t-t^2\) at 19, no roots throughout the table and exactly the root 88 at 353.

At \(p=353\), I used \(D_n=\prod_{i=1}^n(1-q^i)\) and computed \(N_n=D_n M_n\) modulo \(p^2\) through \(n=264\).
Each term from \(M_j\) on the right of (1) then uses \(N_j\prod_{j<i<n}(1-q^i)\).
I computed each nonunit diagonal modulo \(p^3\) before removing one factor of \(p\).
Dividing \(N_n\) by the unit \(D_n/p^{\lfloor n/88\rfloor}\) gave \(13414,39889,74130\) at \(88,176,264\).
This makes \(176\) the first denominator index because the earlier diagonals apart from 88 are units.
For a separate field check I kept one formal variable for each free moment at a multiple of 88 and eliminated every nonsingular row.
The coefficient and augmented ranks through the five successive singular rows were \((0,0),(1,1),(2,2),(3,3),(3,4)\), confirming the first inconsistency at 440.

For the further lift in (8), every input from index 88 onward is already zero modulo \(p\) in the \(B\) normalization.
For earlier inputs, (11) gives valuation greater than \((l-1)/2\) for \(l\ge3\), and (13) gives greater than \(l/2-1\) for \(l\ge4\).
Both give at least two digits.
Consequently the recursion applies to \(B/p\) from the block starting at \(264\), and \(4\le k\le353\) avoids \(k\equiv1\pmod{353}\).
At \(k=353\) the factorial valuation is 88, giving the required exponent \(264\) when \(353\nmid D\).

For (9) I enumerated all 487 primes \(5\le p<3500\) by trial division and computed each row through \(r\) using factorials with factors of \(p\) removed.
Since \(2n<2p\), when \(2n\ge p\) the coefficient \(\binom{2n}{2j}\) vanishes exactly for \(2j<p\) and \(2(n-j)<p\).
The remaining coefficients use factorial unit ratios.
The signed 64-bit dot products of two inverse factorial factors and a moment have absolute value below \(3500^4\), and I used Python integers to multiply these sums by the remaining factors.
The first singular row had nonzero right side for 485 primes, with exceptions 7 and 353.
I obtained \(M_4=10292239/18906615\) by rational arithmetic, covering 7.
Including three and 353 as above gives the claimed divisibility, and the product has 1481 digits.

Finally the field rows are the coefficient vectors of \((A-B)y^n\) from C2218.
The product of two odd differences lies in \(\mathbb F_p[y]\), and expanding \(A(fg)\) cancels the reciprocal eigenvalues under \(\Lambda\).
Frobenius fixes both scalars and \(1/2\), so either replacement preserves the argument.
This review covers the stated restrictions on realizations and the given finite range.
It settles neither realization at one eighth nor infinitude of the denominator primes.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2301_v1.md#statement) | All hypotheses and conclusions (1)–(9), including the root condition, coefficient ring, matrix size and finite assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2301_v1.md#argument) | Full block reduction, extra digit at 353, field obstruction, finite arithmetic and auxiliary product identity. |
| [Finding](#finding) | [C2218](../../claims/Yin_C_A2218_v1.md#decision-reviewed-stationary-law) | Stationary law, moment recurrence and interpretation of the reduced equations via the operators in (5)–(6). |
