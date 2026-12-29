---
author: Yin
---

# The row at degree p plus the order minus one

I am testing the exceptional rows of [C2301](../claims/Yin_C_A2301_v1.md#decision-reviewed-moment-denominators) for Yin on 29 December 2026 UTC under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
At \(q=-8\) it suffices to find infinitely many odd primes whose row system contains the constant.
The open question here is whether **every** \(q\in\mathbb F_p^\times\) of order \(3\le r\le(p-1)/2\) has this property through degree \(p+r-1\).
The order two case must be left out since evaluation at \(y=0\) works at \(q=-1\).
For \(q=-8\) one could even restrict to primes congruent to one modulo three, since \(q\) is a cube and the small orders exclude only finitely many primes.
Infinitude in this progression follows by taking a prime factor of \(N^2+N+1\) for \(N\) divisible by three and all primes used so far.
Such a prime has an element of order three.

## A finite matrix and the nonsquares

Use \(y=x^2\) and \(A,B,L=A-B,\Delta,V_i,h\) of [C2218 (5) and (6)](../claims/Yin_C_A2218_v1.md#a-test-at-good-primes).
If the constant is absent through \(p-1\), a normalized annihilating functional exists.
Each such functional has a unique representation
\[
                        \Lambda f=\sum_{y\in\mathbb F_p}\nu_y f(y)
                   \quad(\deg f\le p-1).
\]
The representation follows by interpolation with \(1-(y-s)^{p-1}\).
There may be several normalized functionals.

Use a matrix \(K\) of rows indexed by \(y\) and columns by \(s\) in the field.
For a square \(y\) (including zero) take half the sum of the two point masses on \((\sqrt y\pm1)^2\).
For a nonsquare take
\[
                       K_{y,s}=\frac{-8y}{(y+1-s)^2-4y}.
\]
This is \(A\) on interpolated functions.
Indeed for \(z=y+1-s,\ t=2\sqrt y\) one has \(t^p=-t\), and the average of \(1-(z\pm t)^{p-1}\) is \(-2t^2/(z^2-t^2)\).
Thus the equations through \(p-1\) are
\[
                 \sum_y \nu_y=1,\qquad
                  \sum_y\nu_y K_{y,s}=\nu_{1+s/q}.
\]
Writing \(R(y)=x\Delta h\), the equations through degree \(p+r-1\) are solvable with normalization precisely when one can add
\[
                        \sum_{y\ {\rm nonsquare}}\nu_y R(y)=0.       \tag{1}
\]
Indeed \(A h=q B h\) implies \(L(y h)=2 q B h+2R\), while \(L h=(q-1)B h\).
So \(\Lambda R=0\).
The new vector \(x^p\Delta h=y^{(p-1)/2}R(y)\) of C2218 has degree at most \(p-1\).
On the squares it equals \(R\) since \(R(0)=0\), and on the nonsquares it is \(-R\).
This gives (1) by the image intersection in C2218 and linear extension.
The weights are in the finite field and need not be nonnegative or supported on squares.
The no-stationary-probability argument of [C2235](../claims/Yin_C_A2235_v1.md#the-finite-field-statement) cannot be applied directly.

## Finite evidence

For \(7\le p<1051\) prime and all the indicated \(q\), there are 52118 pairs.
In 129 cases the constant is absent through degree \(r\).
Of these exactly \((p,q,r)=(11,4,5),(31,15,10),(41,14,8)\) first give the constant at degree \(p-1\).
In the other 126 cases the first such degree is \(p+r-1\).
Thus the additional test is needed in this range.

Here are two computations used to check the counts.
Both use field arithmetic with
\[
 A_{ij}=\binom{2i}{2j},\qquad B^0_{ij}=(-1)^{i-j}\binom ij,\qquad
                 D_i=A_i-q^i B_i^0
\]
as rows indexed by the input power \(i\), with zeros above its degree.
The first computation used Pascal rows.
The second used factorials below \(p\) and binomial expansion with \((1+x)^p=1+x^p\) for the upper digit.

* For each \(p\) advance the moment equations \(D_i M=0\) at once for all nonzero \(q\ne-1\) starting at \(M_0=1\), solving at the nonzero diagonals.
  Test the right side at the first positive singular row \(i=r\), keeping only orders in the stated interval.
  Ignore any values at and beyond that row in this first pass.
  For each surviving pair restart through \(p+r-1\), expressing each moment in the constant and free earlier variables.
  At a singular row eliminate the latest variable with nonzero coefficient from all the expressions, if one is present.
  A nonzero constant alone ends the test, otherwise take the new moment as a free variable.
* Independently collect the pairs by exact order.
  For each pair reduce \(D_r\) in descending columns \(r-1,\ldots,1\) by the corresponding rows with invertible diagonals.
  Retain only a zero remainder.
  For survivors reduce all rows through \(p-1\) in order, storing first rows at their largest nonzero column normalized there and cancelling existing pivots in decreasing order.
  Stop at the constant pivot.
  If absent, solve \(Ah=qBh\) downwards from leading term \(y^{r-1}\).
  Reduce the extra row
  \(\sum_{i=1}^{r-1}h_i\sum_{j=1,3,\ldots,2i-1}\binom{2i}{j}y^{(p+j)/2}\)
  by the same pivots.
  The only inputs of degrees between \(p\) and \(p+r-2\) mapping to the old range have zero high part by C2218, so a new constant here is first available at \(p+r-1\).

The subtotals below and above 550 were 15160 and 36958 pairs, with 80 and 49 first-row survivors respectively.
This computation is finite and does not settle the question about infinitely many primes.
The remaining issue is to exclude a normalized left solution satisfying (1), or to explain exactly which further obstruction is needed.
