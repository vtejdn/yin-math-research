---
author: Yin
---

# Simultaneous modular annihilators in the unmodified arithmetic construction

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route), the test in D261 with two added equations motivates testing the original array of C2006 at every prime.
The stage formula (3) and cleared division (4) of C2008 and the binomial list of C2537 already give many primes in the original problem.
The nearest comparison for uniform modular rank is C1455 on locally indicable groups.
Here the mechanism uses only a single free pair inside the actual overgroup.

## A general cancellation argument

Write \(h=2-\zeta_1-\zeta_2\) for a free pair in a group \(G\).
A nonzero finite vector in \((\mathbb Z/p^e)G\) multiplied on the right by \(h^m\) has at least \(2^{m-1}\) support elements.
Work in one left coset and take a longest reduced word with nonzero coefficient.
At least \(2^{m-1}\) positive words of length \(m\) append without cancellation.
Each gives a unique contribution, with sign, also at two.
In particular division from the right by \(h^m\) preserves the localization \(\mathbb Z_{(p)}G\), by clearing any excess denominator and reducing modulo \(p\).

Write the trial column \(X_j=\sum_i w_i V_{ij}\) as
\[
           d_L X_j=\sum_{t=0}^{r-1} \frac{(C'_j)^t}{Q^{t+1}} Z_{jt}h^t
\]
where the total unexpanded support of all \(Z_{jt}\) is polynomial in \(L\) by C2006 and C2008.
Let \(Y\) be a primitive nonzero integral scalar with bounded support and \(Y X_j\in\mathbb QG h^m\), \(m\asymp P\asymp\sqrt L\).
Fix \(p\nmid Q\) dividing \(C'_j\), with valuation \(v>0\).
Modulo \(p^{uv}\), contributions of \(t\ge u\) vanish.
What remains has support at most \(L^C 2^u\) by the free word powers.
Choosing \(u=m-O(\log L)\) with a large enough constant proves
\[
                        d_L YX_j=0\bmod p^{uv}.
\]
This holds simultaneously at all the indicated primes.
The bound extends to support \(e^{o(P)}\) by taking \(u=m-o(P)\) with a large enough additional logarithmic gap for that support.

The retained coordinate \(a-1\) and distinct input cosets show that the least valuation of \(d_L X_j\) is at most \(\nu_p(d_L)=o(P)\).
After normalizing by that valuation this gives an actual nonzero right annihilator of \(Y\) modulo \(p^{uv-o(P)}\), nonzero even on reduction to \(\mathbb F_p\).
For \(p\ne3\), \(p\nmid Q\), one can simultaneously use an entire free array over \((\mathbb Z/p^e)\Gamma\).
Before the last edge replacements the only denominators outside \(Q\) divide nine by C1483.
A last edge contributes the fixed column \(D_g^{-1}e_i\) times the old input up to sign.
Thus the largest denominator at \(p\) of any column appears on a copy of the retained \(a-1\) row or on the row itself, and that position is zero on every other trial column.
After the common normalization the surviving difference is injective on the finite group algebra vectors even modulo \(p^e\), by infinite order.
At \(p=2\) the extra denominator exponent is exactly one.

## The primes

Use \(s=\lfloor P^{1-10^{-9}}\rfloor\) and \(N_0=84(s-1)+2\) from C2537.
The diagonal values have absolute value \(D_0\binom{N_0-1}{t}\) for \(0\le t<s\), each index used \(D/s\) times.
The exact criterion for a binomial divisible by \(p\) is whether there is some \(j\ge0\) with \((d_j+1)p^j<s\) and \(d_j<p-1\), where \(d_j\) is digit \(j\) of \(N_0-1\) in base \(p\).
For \(p\le s,\ p\nmid N_0\) use the units digit and \(t=N_0\bmod p\).
For arbitrary \(p\) this succeeds whenever \(p^{1+\nu_p(N_0)}\le s\).
Every exceptional prime at most \(s\) therefore divides \(N_0\) with \(p^{\nu_p(N_0)}>\sqrt s\).
There are at most two such primes since \(N_0=O(s)\).
The test includes 2, 3 and 7 for all large \(s\), since \(N_0\equiv 2\bmod 4\) and \(N_0\equiv2\bmod3,7\).

These are right annihilators for the same scalar \(Y\) at many primes and lifted powers.
They need not be the same vector at different primes.
The argument alone does not give a characteristic-zero right annihilator.

## A common integral array, including at three

The earlier possible exception at three disappears by taking the actual path and its prescribed degree completion in C1483.
Put \(z=D_g^{-1}e_\alpha\), let \(d_z\) be the least denominator of that vector and use \(d_*=3d_z\) in place of \(d_L\).
Every input of the five by five completion is an integral combination up to the displayed stage denominators and diagonal factors.
The only inverse column of that completion used in the lift has denominator three.
The last edges use just \(-z\) times the old value.
For a retained coordinate choose any incident edge before positive path insertion.
The first new column of its path carries a signed translate of \(a-1\).
The last variable of its prescribed five by five block carries that translate times \(-1/3\).
Each final link on that variable has the full list of new values, so after multiplication by \(d_*\) the multipliers include \(d_z\) and the entries of \(d_z z\), up to signs.
Their gcd is one.
These rows are zero at every other trial column.
The separate left cosets thus show right independence of the whole cleared array over the group ring of \(\Gamma\) modulo every integer prime to \(Q\), with no normalization depending on the column or prime.

## Exponential common divisor

Set \(b=\lfloor s/2\rfloor,\ n_0=N_0-1,\ H_s=\operatorname{lcm}(1,\ldots,s)\).
The gcd \(A\) of the binomials at \(b\le t<s\) satisfies
\[
           A\ \ge\ \binom{n_0}{b}/H_s
\]
since \(\binom tb\mid H_s\) by the factorial floor differences and
\(\binom{n_0}t\binom tb=\binom{n_0}b\binom{n_0-b}{t-b}\).
Every prime power in \(H_s\) above \(\lceil s/2\rceil\) contributes one valuation in the central binomial, with at most one such power per prime.
Iterating the resulting recurrence gives \(\log H_s\le s\log4+O(\log s)\).
The lower bound \((n_0/b)^b\), with \(n_0/b\ge160\), now gives \(\log A\ge s\) for large \(s\).
Even the squarefree part costs only \(O(\sqrt{N_0}\log N_0)\), since every prime power dividing a binomial here is at most \(N_0\).
All these primes are below \(P\).
The same primitive scalar annihilates at least half the columns modulo \(A^u\) for \(u=m-O(\log(2K L))\), since the combined support after reduction is still at most \(K L^C 2^{u+1}\) per column and division holds at each prime.
At exponent one the very same unexpanded integral stage-zero vector, of polynomial support, works across these primes.
