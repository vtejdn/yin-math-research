---
author: Yin
---

# Simultaneous denominators and finite support eigenvectors at the last Gram square

I obtained this project deduction for Yin on 29 December 2026 UTC for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route).
In [C2200](Yin_C_A2200_v1.md#statement) the later squares act as fractional powers on an earlier cut, but they need not commute on the whole space.
Here the functions go in the opposite direction.
They commute on the whole space, at the cost of denominators and of taking a product at an irreducible quadratic step.
The test uses the reductions of just the last square, with no bound on the degrees of the rational functions, their poles or the numbers of conditional points.

## Statement

### The last square of a run

Use any infinite signed Gram string of [C2074](Yin_C_A2074_v1.md#a-fixed-negative-factor-at-every-step) on a torsion-free group \(G\).
Its width is \(k\), its denominator is \(q\), and \(\|q T_j\|_{\ell^1}\le K\) for the integral matrices \(q T_j\), summing absolute values over labels and entries.
Use the regular trace summed on matrix diagonals for spectral masses.
Renumber a finite interval of the string to start at zero and put
\[
 X_j=I-T_j^2,\qquad S_j=\operatorname{spec}(X_j),\qquad
 b=q^2,\qquad D=bX_n,\qquad J=\langle\operatorname{supp}D\rangle .
\]
For \(1\le j\le n\) impose the [finite conditional moment hypotheses of C2190](Yin_C_A2190_v1.md#a-single-gram-comparison) on \(Y=X_{j-1},\, X=X_j\).
Thus the expectation \(E_j\) deletes coefficients outside a subgroup containing the support of \(X\).
The moments \(E_j(Y^h)=r_h(X)\) for \(0\le h\le2m_j\) are rational functions without poles on \(S_j\), with the Hankel matrix through order \(m_j-1\) strictly positive and the next determinant zero everywhere on \(S_j\).
The subgroups need not be nested.

At each step retain the following points of the conditional law at \(x\in S_j\).

* If the root which is least near zero is rational over \(\mathbb Q(x)\), retain just its rational continuation \(f_j(x)\) on \(S_j\).
* Otherwise retain both points \(y_+(x),y_-(x)\).
  This happens only for an irreducible quadratic over \(\mathbb Q(x)\).

For \(0\le i\le n\), start at level \(i\) with \(z(x)=bx\).
Advance from level \(j-1\) to \(j\) by replacing \(z\) with the indicated function
\[
    z(f_j(x)) \qquad\text{or}\qquad z(y_+(x))z(y_-(x)),             \tag{1}
\]
respectively.
Denote the final function by \(z_i\), the number of two-point choices from \(i\) to \(n\) by \(r_i^*\), and put \(Z_i=z_i(X_n)\).
The notation \(r_i^*\) counts steps and is independent of the moment notation \(r_h\).

These are positive injective matrices over \(\mathbb QJ\), given by rational functions over \(\mathbb Q\) regular on \(S_n\).
With \(M=1+(K/q)^2\) one has
\[
    \operatorname{ord}_0 z_i=2^{n-i},\qquad
    \|Z_i\|\le (bM)^{2^{r_i^*}}.                                   \tag{2}
\]
Write \(d_i\) for the least positive integer with \(B_i=d_iZ_i\) integral.
For any integers \(r\ge0,\ L\ge1\) there is a bound
\[
     \boxed{\quad
     \#\{0\le i\le n:r_i^*\le r,\ d_i\le L\}\le N(k,q,K,r,L).
     \quad}                                                        \tag{3}
\]
No hypothesis on the ranks of group-ring matrices is used.

### What the denominators require

There is a single positive boundedly invertible \(A\in M_k(\mathbb ZJ)\), a rational function of \(X_n\) over \(\mathbb Q\) regular on \(S_n\), such that
\[
           A\prod_{i=0}^n Z_i^{h_i}\in M_k(\mathbb ZJ)
                      \qquad(h_0,\ldots,h_n\ge0\text{ integers}).    \tag{4}
\]
One can arrange \(A\ne0\bmod p\) simultaneously for every prime \(p\) dividing some \(d_i\).
In particular, for \(p\mid d_i\),
\[
  \overline A\ne0,\qquad \overline B_i\ne0,\qquad
       \overline A\,\overline B_i=0,\qquad
       A B_i^h\in d_i^h M_k(\mathbb ZJ)\quad(h\ge1),                 \tag{5}
\]
where bars denote reduction modulo \(p\).
Both factors in the zero product are reductions of integral rational functions of the same matrix.
Every such \(p\) has the following additional properties.

1. \(\overline D\) admits an eigenvector of finite nonempty support over some finite extension of \(\mathbb F_p\), acting by left multiplication on group-ring columns.
2. If \(z_i\) is a polynomial, then \(\overline D\) itself satisfies a nonzero polynomial over \(\mathbb F_p\).
   This condition on \(z_i\) holds in particular if all choices from \(i\) to \(n\) are single polynomial roots.

Consequently, if the last square \(D\) has no such finite support eigenvector at any prime, the length of a run with at most \(r\) two-point choices is bounded in terms of \(k,q,K,r\) alone.
In the single polynomial case it suffices that \(\overline D\) be transcendental over the prime field at every prime.
One may also apply (5) directly if reductions of the integral rational functions have no nonzero zero products.
These tests leave open runs with the indicated modular defects or with unbounded numbers of irreducible quadratic choices.

## Argument

### Transferring an integral sequence

The Gram identity at the step is \(Y=(I-T_j)^*D_{j-1}(I-T_j)\) with the uniformly positive factors of C2074, distinct in notation from the terminal integral matrix \(D\) here.
The sign gives the same tracial law for \(T_j\) and \(-T_j\).
By [C2074](Yin_C_A2074_v1.md#a-spectral-test-for-an-infinite-string) all \(X_j\) are injective with spectrum accumulating at zero.
Indeed \(I\pm T_j\) are injective, and \(\|X_j v\|\le(1+K/q)\|(I-T_j)v\|\) gives the same lower tail up to a change in threshold.
In particular, for each \(j\) and all sufficiently large \(t\), the spectral mass of \(X_j\) in \((0,e^{-t}]\) is at least \(c/t\) for some \(c>0\).

By [C2190](Yin_C_A2190_v1.md#statement) the conditional points are distinct with positive weights and give the expectation of every continuous function of \(Y\).
The least point near zero has weight one half and order two, and all points at \(x>0\) are positive by the [inverse comparison](Yin_C_A2190_v1.md#locating-the-least-point).
Only that least point at \(x=0\) is zero.
The coefficients of the monic polynomial for the points and the moment functions can be taken over \(\mathbb Q\) by [C2191](Yin_C_A2191_v1.md#reading-a-branch-from-finite-conditional-laws).
When there are more than two points the distinguished root is rational over \(\mathbb Q(x)\) with weight one half everywhere by [C2192](Yin_C_A2192_v1.md#obtaining-the-transfer-and-taking-limits).
For two points the weights are both one half.
If the quadratic splits over \(\mathbb Q(x)\), take the rational root agreeing with the small germ.
The roots in a splitting have no poles on the spectrum by monicity and regularity of the polynomial coefficients.

Inductively, (1) takes rational functions regular on the preceding spectrum to rational functions regular on the next one.
In the two-point case this follows by taking the product of the numerator evaluations and of the denominator evaluations separately.
Both are symmetric polynomials in the two roots, and the denominator stays nonzero.
The functions stay positive at positive spectral points and vanish at zero.
At every step the order doubles since only one contributing root vanishes at zero and it has order two.
The norm estimate follows from \(0\le X_i\le M I\) and (1).

Keep a second rational function \(g\), strictly positive on the current spectrum, such that the matrices
\[
                            g(Y) z(Y)^h,\qquad h\ge0,                 \tag{6}
\]
are all integral.
Initially use \(g=1\).
Here and below the rational functions have rational coefficients.

For a single root, form the polynomial in \(u\) which is one at \(f_j(x)\) and zero at all the other roots,
\[
                 \frac{P(x,u)}{(u-f_j(x))P_u(x,f_j(x))}
                             =\sum_l a_l(x)u^l ,
\]
where \(P\) is the monic polynomial for the conditional points.
All \(a_l\) are regular on \(S_j\) by simplicity.
Choose a polynomial \(Q\) strictly positive there so that
\[
                           V=\sum_l Y^l (Q a_l)(X)
\]
is integral.
Indeed take the square of a common denominator and then clear the finitely many remaining numerical denominators by a positive integer.
For any continuous \(\rho\) on the preceding spectrum the conditional law and right module property give
\[
                   2 E_j(\rho(Y)V)= Q(X)\rho(f_j(X)).
\]
This is the interpolation used in [C2192](Yin_C_A2192_v1.md#obtaining-the-transfer-and-taking-limits), also valid for a split pair.
Use \(\rho=g z^h\) and replace \(g\) by \(Q(g\circ f_j)\).
The new sequence is integral since coefficient deletion preserves integrality.

For a two-point choice set \(R=g(Y)z(Y)^h\).
The integral matrix
\[
                     2 E_j(R)^2-E_j(R^2)
\]
evaluates the product of the two values of \(g z^h\), since their average and mean square are the two expectations.
Thus the new \(g\) is \(g(y_+)g(y_-)\), strictly positive with the same rationality and regularity as in (1).
This step needs no denominator depending on \(h\).

### Removing the multiplier from the support condition

At level \(n\) we have for each \(i\) a function \(g_i\) strictly positive on \(S_n\), with \(g_i(X_n) Z_i^h\) integral for every \(h\ge0\).
These matrices lie over \(J\), since continuous functions of \(X_n\) are supported there by polynomial approximation.

We spell out the pole argument of [C2192](Yin_C_A2192_v1.md#passing-poles-through-a-transfer) for the new sequence.
Write \(z_i=P_0/Q_0\) in lowest terms.
Multiply by a common polynomial denominator of \(g_i\) to obtain a nonzero polynomial \(a\) with all \(a(X_n)Z_i^h\) over \(\mathbb QJ\).
Bézout gives \(1/Q_0\) as a polynomial combination of \(1,z_i\).
For any root \(c\) of \(Q_0\) the same holds over \(\mathbb C\) for \(1/(x-c)\).
Raising to powers gives \(a(X_n)(X_n-cI)^{-h}\) over \(\mathbb CJ\) at every order.
If \(a=(x-c)^l a_0\) with \(a_0(c)\ne0\), use \(h=l+1\) and subtract the polynomial part to obtain the inverse itself over \(\mathbb CJ\).
Thus \(Z_i\) has finite support by partial fractions, including the case of no poles.
Its coefficients are rational since \(Q_0(X_n) Z_i=P_0(X_n)\) on that finite support is a consistent rational linear system with unique solution, by invertibility of \(Q_0(X_n)\).
This proves all the assertions in (2) and the finite support assertion.

### Counting the functions

If \(d_i\le L\) and \(r_i^*\le r\), the nonzero integer coefficients of \(B_i\) give
\[
       |\operatorname{supp} Z_i|
                \le \mathrm t(B_i^* B_i)
                \le k L^2 (bM)^{2^{r+1}},
\]
where \(\mathrm t\) is the summed regular trace.
All these \(Z_i\) commute globally with \(X_n\), which has at most \(1+K^2\) labels.
They are rational functions with distinct orders at zero by (2).
Use [C2200](Yin_C_A2200_v1.md#a-local-spectral-test) with the ceiling of this support bound, a common sufficiently small interval for the finite list, and their actual leading orders.
At the threshold number of matrices there, \(X_n\) would have a power upper bound at zero.
This contradicts the lower tail already established.
Taking \(N\) one less than that threshold proves (3).

### A common primitive multiplier

Write \(G_0=\prod_i g_i(X_n)\), a positive boundedly invertible integral matrix.
All the matrices
\[
                         C_{\mathbf h}=G_0\prod_i Z_i^{h_i}
\]
are integral by (6) and commutation.
They are nonzero by injectivity.
For each prime \(p\) dividing some \(d_i\) minimize the exponent of \(p\) dividing all coefficients of \(C_{\mathbf h}\) over all nonnegative multi-indices.
The minimum \(a_p\) exists among nonnegative integers.
Take one minimizer \(\mathbf h(p)\) and put \(A_p=p^{-a_p} C_{\mathbf h(p)}\).
Then \(A_p\) is positive, integral and nonzero modulo \(p\).
It still clears every monomial as in (4), since adding any nonnegative multi-index preserves divisibility by \(p^{a_p}\).
For the squarefree product \(l\) of the primes under consideration take
\[
                         A=lG_0+\sum_{p\mid l}(l/p) A_p .
\]
This includes \(l=1\).
It is bounded below by \(lG_0\), satisfies (4) and is nonzero modulo every indicated prime.
Minimality of \(d_i\) makes \(B_i\) nonzero modulo each \(p\mid d_i\).
Now (4) gives (5) at all powers.

### Detecting a finite support eigenvector

Suppose every nonzero \(P\in\mathbb F_p[x]\) gives an injective map \(P(\overline D)\) on group-ring columns.
For any integral rational function \(W\) of \(X_n\) with nonzero reduction write
\[
                    Q(D)W=P(D),\qquad P,Q\in\mathbb Z[x],
\]
clearing denominators and cancelling common powers of \(p\) until the two polynomials are not both zero modulo \(p\).
If \(\overline Q=0\) then \(\overline P(\overline D)=0\), contradicting the hypothesis.
If \(\overline P=0\) the nonzero column of \(\overline W\) gives the same contradiction.
Thus for any two such matrices their product is nonzero modulo \(p\), by multiplying their equations and using the product of the two nonzero numerator polynomials.
This contradicts (5).
A nonzero column killed by a polynomial spans with its iterates a nonzero finite-dimensional invariant space of finitely supported columns.
An eigenvector there over a finite splitting field proves assertion 1.

If \(z_i\) is polynomial, suppose just that \(\overline D\) is transcendental.
For a nonzero rational polynomial \(P\) write \(v(P)\) for the minimum \(p\)-adic valuation of its coefficients.
This equals the minimum valuation of the group-ring coefficients of \(P(D)\) by scaling to a nonzero reduction and using transcendence.
It is additive under multiplication of polynomials by reduction over the field.
Write \(Z_i=F(D)\) for the polynomial \(F(x)=z_i(x/b)\).
Clearing a polynomial denominator of \(g_i(X_n)\) by multiplying with an integral polynomial in \(D\) gives a nonzero rational polynomial \(a\) with \(a(D)F(D)^h\) integral for every \(h\ge0\).
Thus \(v(a)+h v(F)\ge0\) for all \(h\), forcing \(v(F)\ge0\).
This contradicts \(p\mid d_i\), proving assertion 2.

### A limit of the arithmetic argument

One cannot discard the modular question merely because the same positive multiplier works at every power.
For an infinite cyclic generator \(u\), put \(s=2+u+u^{-1}\), \(v=(1,N)^t,\ w=(-N,1)^t\), and \(d=1+N^2\) with \(N\ge1\).
The matrices
\[
       B=s vv^t+ww^t,\qquad Z=B/d,\qquad A=B+dI
\]
are functions of the same integral matrix \(B\).
Then \(Z\) is positive injective of norm four and has least denominator \(d\) by its upper left coefficient at \(u\).
Orthogonality and the two squared lengths \(d\) give
\[
                      AZ^h=(1+s)s^h vv^t+2ww^t
                      \qquad(h\ge0).
\]
Here \(A\) is positive boundedly invertible and primitive at every prime, yet \(B^2=0\bmod d\).
This example concerns (4) alone.
The coefficient sum of \(B\) grows and no signed Gram string is claimed.

## Current assessment

[Selected decision](#decision-reviewed-terminal-denominators)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T01:09 |
| status | open |
| reason | The argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Mixed branch products, counting bound, simultaneous divisibility and the two tests on the last square. |
| argument | [Argument](#argument) | Interpolation and the quadratic product, pole removal, sparse functions, primitive multiplier, reduction and the example. |
| dependency | [C2074](Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Signed Gram data, injectivity and the spectral lower tail on every infinite string. |
| dependency | [C2190](Yin_C_A2190_v1.md#decision-reviewed-conditional-half) | Nondegenerate conditional laws, order of the small root, positivity away from zero and the half weights. |
| dependency | [C2191](Yin_C_A2191_v1.md#decision-reviewed-branch-length) | Rational coefficients of the moments and the polynomial of conditional points. |
| dependency | [C2192](Yin_C_A2192_v1.md#decision-reviewed-rational-poles) | Rationality over the prime field of the distinguished root for more than two points and the interpolation and pole arguments adapted here. |
| dependency | [C2200](Yin_C_A2200_v1.md#decision-reviewed-local-powers) | Uniform bound on the number of distinct orders from sparse matrices commuting with a matrix that fails a power estimate. |

### Decision reviewed-terminal-denominators

| Field | Value |
| --- | --- |
| date | 2026-12-29T01:14 |
| status | proved |
| reason | The product on a pair and interpolation on a single point preserve integrality with a fixed multiplier. The common multiplier and the sparse local power bound give the two restrictions. R2181 verifies the argument including the reductions and the example. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Mixed branch products, counting bound, simultaneous divisibility and the two tests on the last square. |
| argument | [Argument](#argument) | Interpolation and the quadratic product, pole removal, sparse functions, primitive multiplier, reduction and the example. |
| dependency | [C2074](Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Signed Gram data, injectivity and the spectral lower tail on every infinite string. |
| dependency | [C2190](Yin_C_A2190_v1.md#decision-reviewed-conditional-half) | Nondegenerate conditional laws, order of the small root, positivity away from zero and the half weights. |
| dependency | [C2191](Yin_C_A2191_v1.md#decision-reviewed-branch-length) | Rational coefficients of the moments and the polynomial of conditional points. |
| dependency | [C2192](Yin_C_A2192_v1.md#decision-reviewed-rational-poles) | Rationality over the prime field of the distinguished root for more than two points and the interpolation and pole arguments adapted here. |
| dependency | [C2200](Yin_C_A2200_v1.md#decision-reviewed-local-powers) | Uniform bound on the number of distinct orders from sparse matrices commuting with a matrix that fails a power estimate. |
| review | [R2181](../audits/reviews/Yin_R_A2181_v1.md#finding) | Independent review of both transfers, the count, simultaneous divisibility, the eigenvector and algebraicity tests and their limits. |
