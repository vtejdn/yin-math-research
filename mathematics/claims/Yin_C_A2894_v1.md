---
author: Yin
---

# Two polynomial solutions and cyclic coordinates for the stationary quadratic moment test

For Yin on 1 January 2027 UTC a parallel investigation on [S117](../strategies/Yin_S_A0117.md#route) gave the second polynomial, the function field argument and the transpose calculation below.
I checked these and used a change of variable to express the test at each power of the characteristic by finite differences on a cycle.
All the tests concern the proposed stationary law in [C2218](Yin_C_A2218_v1.md#a-single-law), one possible route to a counterexample in [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).

## Statement

### The two polynomials

Let \(p\) be an odd prime, \(q\in\mathbb F_p^\times\), and assume
\(3\le r=\operatorname{ord}(q)\le m=(p-1)/2\).
Use \(y=x^2\), \(V_j=\mathbb F_p[y]_{\le j}\) and
\[
 Af=\tfrac12(f((x+1)^2)+f((x-1)^2)),\qquad
 \Delta f=\tfrac12(f((x+1)^2)-f((x-1)^2)),\qquad
 Bf=f(q(y-1)),\quad L=A-B .
\]
A certificate through \(j\) means \(1\in L(V_j)\).
Equivalently, **absence** of a certificate through \(j\) means there is a linear functional \(\Lambda\) on \(V_j\) with \(\Lambda(1)=1\) and \(\Lambda L=0\) there.

If there is no certificate through \(p+r-1\), then \(L\) kills two monic polynomials \(g,f\) of degrees \(r,d\), respectively, with
\[
           2r\le d\le p+r-1,\qquad r\mid d,\qquad
           \mathbb F_p(g,f)=\mathbb F_p(y),\qquad g'f''-f'g''\ne0.      \tag{1}
\]
For \(P(y)=(g(y),f(y))\), set \(u=4/(q-1)^2,\ v=q^2u\).
The parametrization satisfies
\[
 \begin{split}
             P(0)&=P(4),          &P'(4)&=qP'(0),\\
             P(u)&=P(v),          &P'(u)&=q^2P'(v),\\
             P(1)&=P(-q).
 \end{split}                                                           \tag{2}
\]
At \(q=-8\) these six points of the parameter line are distinct for all but finitely many primes.
Thus generating the rational function field in (1) does not give pointwise injectivity.

### A cyclic test at every power of the characteristic

Let \(Q=p^e,\ e\ge1,\ M=(Q-1)/2\).
Write
\[
      h(y)=\sum_{i=0}^{r-1}h_i y^i
\]
for the unique monic polynomial of degree \(r-1\) with \(Ah=qBh\) from [C2218 (6)](Yin_C_A2218_v1.md#reduction-at-a-prime).

On sequences \(b\) indexed by \(\mathbb Z/Q\mathbb Z\), write \((Db)_i=b_{i+1}-b_i\).
Absence of a certificate through \(Q-1\) is equivalent to existence of \(b\) over the prime field with
\[
              b_0=1,\qquad
              b_{2n}+(D^{2n}b)_0=2 q^n (D^n b)_n
                                        \quad(0\le n<Q).                \tag{3}
\]
For \(n>M\) the second term on the left vanishes.
The functional corresponding to \(b\) extends to one annihilating the rows through \(Q+r-1\) exactly when
\[
                            \sum_{i=0}^{r-1}4^i h_i b_{2i}=0 .           \tag{4}
\]
Thus only the first \(2r-1\) cyclic coordinates are needed for the additional test, independently of \(Q\).
These coordinates depend on the functional through degree \(Q-1\).

### The transpose and a finite logarithm

Use \([\,\cdot\,]_+\) for the polynomial part and define on \(V_{Q-1}\)
\[
 \mathcal D_Q H =
       AH+\frac{\Delta H}{x}-B^{-1}H
                  -2\big[y^{-M-1}(AH+x\Delta H)\big]_+.             \tag{5}
\]
Then there is no certificate in any degree if and only if for every \(Q\) there is a monic \(H\) of degree \(Q-1\) killed by (5).
For \(Q=p\) put \(R(y)=x\Delta h\),
\[
 \mathcal T G=AG-qB^{-1}G-2[x^{-p}\Delta G]_+,\qquad
 \ell(t)=\sum_{j=1}^{p-1}t^j/j .
\]
Absence of a certificate through \(p+r-1\) is equivalent to simultaneous solvability in \(G\in V_{p-1}\) of
\[
       \mathcal T G=-2\ell(y/4),\qquad
       [y^m]\big(G'(y)R(y)\big)=-(q-1)h(0).                         \tag{6}
\]
The coefficient is taken on the whole product.

At \(q=-8\) all primes congruent to one modulo three except finitely many have the required order range.
Indeed \(-8\) is a cube, and orders one and two involve only finitely many prime divisors of fixed integers.
There are infinitely many such primes, since any prime divisor of \(N^2+N+1\) for \(N\) divisible by three and all primes used so far is new and has an element of order three.
An obstruction at infinitely many primes would rule out the symmetric law \(X^2\sim1-(1-X)^2/8\) for a selfadjoint matrix over the complex group ring of **any** group, with normalized regular trace.
Indeed the rational moments would have infinitely many denominator primes by [C2218](Yin_C_A2218_v1.md#a-test-at-good-primes), contradicting its finite denominator set.
The infinitude of obstructions remains open.
These calculations do not give a determinant bound.

## Argument

### Obtaining two solutions

Assume \(1\notin L(V_{p+r-1})\).
The diagonal at \(j\) is \(1-q^j\), so any nonconstant kernel polynomial has degree a positive multiple of \(r\).
Cancelling successive terms of \(L(y^r)\) down to degree zero gives \(g\), since a nonzero constant would give the certificate.
If \(\dim\ker(L|_{V_{p-1}})>2\), cancellation of leading terms in a kernel basis gives the required further degree \(d\).
Otherwise take a functional on \(V_{p+r-1}\) annihilating the image and taking value one on \(1\).
Its restriction and extraction of the coefficient at \(y^{p-1}\) form a basis for the annihilator of \(L(V_{p-1})\) in the dual of \(V_{p-1}\).
Indeed the latter extraction kills the image because \(q^{p-1}=1\), the two functionals differ on \(1\), and the annihilator has dimension two.
Let \(h\) be the monic polynomial of degree \(r-1\) satisfying \(Ah=qBh\) from [C2218 (6)](Yin_C_A2218_v1.md#reduction-at-a-prime).
Then \(L(y^p h)=2qBh+2x^p\Delta h\) has degree at most \(m+r-1<p-1\).
Both basis functionals kill this polynomial, so it belongs to \(L(V_{p-1})\).
Subtract a preimage from \(y^p h\) to obtain \(f\) with \(d=p+r-1\).
In this two-dimensional case, given \(1\notin L(V_{p-1})\), existence of this last kernel polynomial also suffices for \(1\notin L(V_{p+r-1})\) by C2218 (6).
In both cases \(d<2p\) and \(d\ne p\) since \(r\mid d\), while \(0<d-r<p\).
Thus the determinant of derivatives in (1) has nonzero leading coefficient \(rd(d-r)\).

At either degree \(n=r,d\), the coefficient one place below the leading term of a monic polynomial killed by \(L\) is
\[
                        a_n=-2n^2/(1-q^{-1}).
\]
Indeed the corresponding coefficient of \(L(y^n)\) is \(\binom{2n}{2}+nq^n=2n^2\), and the next diagonal is \(1-q^{-1}\).
Thus \(f^r-g^d\) has degree \(rd-1\), since \(ra_d-da_r=-2rd(d-r)/(1-q^{-1})\ne0\).
The index of the subfield generated by \(g,f\) in the rational function field divides both \(r\) and \(rd-1\).
Here for a polynomial \(u_0\) of positive degree \(l\), the powers \(1,y,\ldots,y^{l-1}\) form a basis over \(\mathbb F_p(u_0)\).
The polynomial equation of \(y\) gives spanning, and independence follows after clearing denominators because the leading degrees of nonzero multiples by polynomials in \(u_0\) are distinct modulo \(l\).
This gives the field equality in (1).

The midpoint identity and its derivative are
\[
 \begin{split}
 P((x+1)^2)+P((x-1)^2)&=2P(q(x^2-1)),\\
 (x+1)P'((x+1)^2)+(x-1)P'((x-1)^2)&=2qxP'(q(x^2-1)).
 \end{split}
\]
Substitute \(x=1,(q+1)/(q-1),0\) in turn to get (2).
For the middle substitution the first and last arguments coincide at \(v\), and the other is \(u\).
At \(q=-8\) the six parameters are \(0,4,4/81,256/81,1,8\) in characteristic zero and hence are pairwise distinct outside a finite set of primes.

### A cyclic basis and the extra row

Use \(z=(y-1)/4\).
With \(t=(x+1)/2\) one has \(t(t-1)=z\).
The polynomials
\[
                     A_n(z)=\tfrac12(t^{2n}+(1-t)^{2n})
\]
have degree \(n\), since the two bases \(t^2,(1-t)^2\) have sum \(1+2z\) and product \(z^2\).
Testing \(L\) on \((y/4)^n\) gives \(A_n(z)-q^n z^n\).
The coefficient \(c(n,k)\) of \(z^{n-k}\) in \(A_n\) is
\[
 c(n,0)=1,\qquad c(n,k)=\frac{n(n+k-1)!}{(2k)!(n-k)!}
              =\frac{\prod_{i=0}^{k-1}(n^2-i^2)}{(2k)!}
                                   \quad(1\le k\le n).
\]
The fractions are evaluated before reduction.
Indeed the two geometric series give
\[
 \sum_{n\ge0} A_n(z) w^n
     =\frac{1-(z+1/2)w}{(1-zw)^2-w}
     =\frac{1}{1-zw}
         +\frac{1+zw}{2(1-zw)}
                     \sum_{k\ge1}\left(\frac{w}{(1-zw)^2}\right)^k .
\]
The coefficient for \(k\ge1\) is
\(\tfrac12(\binom{n+k}{2k}+\binom{n+k-1}{2k})\),
taking the second term to be zero at \(k=n\).
In particular for \(1\le u_0\le m\), \(c(p-u_0,k)\) equals \(c(u_0,k)\) for \(0\le k\le u_0\) in the prime field and vanishes for \(u_0<k\le m\) by the product formula.

In \(\mathbb F_p[z]/(z^Q)\) use the solution \(t\) of \(t(t-1)=z\) with constant term one, obtained by successive coefficients.
We have \(t-1=z+\cdots\) and \(t^Q=1\).
The powers of \(t-1\) through degree \(Q-1\) are a triangular basis, so \(1,t,\ldots,t^{Q-1}\) form a basis by the binomial theorem.
Identify \(V_{Q-1}\) with this vector space by the affine change of variable and reduction, using the representative of degree below \(Q\).
Put \(b_i=\Lambda(t^i\bmod z^Q)\), so (3) follows by expanding \((t-1)^{2n}\) and \(z^n=t^n(t-1)^n\).
Every cyclic vector \(b\) defines a functional by the basis just proved.
The second term on the left vanishes for \(2n\ge Q\) since \(D^Q=0\).

For \(0\le i\le M\) there is the **polynomial** identity
\[
                    A_{Q+i}(z)=z^Q A_i(z)
                            +\tfrac12(t^{2i}\bmod z^Q).                \tag{7}
\]
In fact \(t^{2Q}=t^Q+z^Q\), with the same formula for \(1-t\).
The remainder after subtracting \(z^Q A_i\) is
\(\tfrac12(t^{Q+2i}+(1-t)^{Q+2i})\).
This symmetric expression is a polynomial in \(z\) of degree at most \(M+i<Q\), by the recursion for powers of two roots with sum one and product \(-z\).
Its reduction gives the last term of (7).
For \(1\le i\le M\) we also have \(2 A_{Q-i}(z)=(t^{-2i}\bmod z^Q)\) since \(2(Q-i)\ge Q\).

For \(0\le i<r\), (7) gives the new equations on extending \(\Lambda\) by
\[
              \Lambda\big(z^Q(A_i-q^{i+1}z^i)\big)=-b_{2i}/2 .
\]
Here \(q^Q=q\).
The matrix of the high coefficients is triangular with diagonal \(1-q^{i+1}\) vanishing precisely at \(i=r-1\).
It has one independent row relation.
The coefficients \(4^i h_i\) give such a relation, since \(\sum_i4^i h_i(A_i-q^{i+1}z^i)=Ah-qBh=0\).
Applying this relation to the right side proves necessity and sufficiency of (4).

### The transpose

Take the nondegenerate pairing \(\langle H,f\rangle=[y^{Q-1}]Hf\) on \(V_{Q-1}\).
We verify that (5) is the transpose of \(L\).
For the \(B\) term substitute \(y\mapsto q(y-1)\) in \((B^{-1}H)f\).
This preserves the coefficient at \(Q-1\) on degrees through \(2Q-2\), by \(q^{Q-1}=1\) and \((1+t)^Q=1+t^Q\).
For \(A\) write \(W(x)=xH(x^2)\).
For \(\epsilon=\pm1\), the required coefficient is that at \(x^{2Q-1}\) after translating \(W(x-\epsilon)f(x^2)\) by \(\epsilon\).
On polynomials of degree at most \(4Q-3\) this gives the original coefficient plus \(2\epsilon\) times the coefficient at \(x^{3Q-1}\).
Indeed writing an exponent as \(aQ+b\) with \(0\le b<Q\), the binomial coefficient at \(2Q-1\) vanishes unless \(b=Q-1\), and then equals \(a\) modulo \(p\).
Averaging the two signs gives the first two terms of (5) and the last correction because the half difference of \(W(x+1),W(x-1)\) equals \(AH+x\Delta H\).
The correction affects the lower half of the coefficients.
Omitting it fails even for \(H=f=y^{Q-1}\), since \(Af\) has constant term one while \(AH+\Delta H/x\) has constant term \(2Q-1=-1\) in the field.

For \(e>1\) the coefficient map
\[
       C H=\sum_{i\ge0} \big([y^{pi+p-1}]H\big)y^i
\]
takes any monic solution of (5) of degree \(Q-1\) at \(Q\) to one at \(Q/p\).
Indeed \([y^{Q/p-1}](CH)u=[y^{Q-1}]H u^p\) and \(L(u^p)=(Lu)^p\).
Existence at every height would give a compatible sequence by choosing at each height a solution with arbitrarily high extensions, using finiteness of the choices.
This argument does not assert that every individual solution lifts.

### The first power

For \(Q=p\) write \(H=(y-1)^{p-1}+G'\) with \(G\in V_{p-1}\).
All monic \(H\) of degree \(p-1\) have this form by integrating the lower terms.
We have \(\mathcal D_p(G')=(\mathcal T G)'\) by the chain rule, since \(d(x^{-p})/dy=0\) and taking the polynomial part commutes with differentiation in \(y\).
For \(H_0=(y-1)^{p-1}\), expanding \((y\pm 2x)^{p-1}\) gives
\[
  AH_0=\sum_{i=0}^m4^i y^{p-1-i},\qquad
  x\Delta H_0=-2\sum_{i=0}^{m-1}4^i y^{p-1-i}.
\]
Thus \(AH_0+\Delta H_0/x-B^{-1}H_0\) equals \(2\sum_{i=1}^{m}4^{i-1}y^{p-1-i}\).
The correction in (5) contributes \(2\sum_{i=0}^{m-1}4^i y^{m-1-i}\).
Together these give \(2\sum_{j=1}^{p-1}4^{-j}y^{j-1}=2(d/dy)\ell(y/4)\) since \(4^m=1\).
Hence the first equation in (6) follows up to a constant since both sides have degree at most \(p-1\).
The constant can be removed by varying the constant of \(G\) since \(\mathcal T(1)=1-q\ne0\).

By C2218 (6) the one additional condition on \(H\) is \([y^m](HR)=0\), using \(x^p\Delta h=y^m R\).
Here \([y^m](H_0R)=R(1)=(q-1)h(0)\) by \(H_0=\sum_{j=0}^{p-1}y^j\), \(\deg R\le r-1\), and \(Ah(1)=qh(0)\).
This proves (6) in both directions.

For (5), a monic polynomial of degree \(Q-1\) in its kernel represents a normalized functional annihilating the rows through \(Q-1\), and conversely.
Every certificate has finite degree, proving the assertion for all \(Q\).
In the first power test, the lower correction in (5) is essential for the finite logarithm.
Neither the two polynomial conditions nor the cyclic coordinates prove that (6) fails at infinitely many primes.

## Current assessment

[Selected decision](#decision-reviewed-cyclic-moments)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T08:11 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A birational pair of polynomial solutions required at the first extended truncation, the cyclic tests at every height, the transpose, the finite logarithm and the consequence of infinitely many exclusions. |
| argument | [Argument](#argument) | Triangular elimination, the two leading coefficients and collisions, expansion at the root with constant term one, the extra row, the full transpose correction and integration at the first height. |
| dependency | [C2218](Yin_C_A2218_v1.md#decision-reviewed-stationary-law) | The stationary law, moment obstruction and denominator test, and the extra row through degree p plus the order minus one. |

### Decision reviewed-cyclic-moments

| Field | Value |
| --- | --- |
| date | 2027-01-01T08:17 |
| status | proved |
| reason | The independent review verifies the second polynomial, the cyclic tests with their extension row, and both transpose formulas. Infinitely many eligible primes are known at q equal to minus eight, but the argument does not give infinitely many obstructions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A birational pair of polynomial solutions required at the first extended truncation, the cyclic tests at every height, the transpose, the finite logarithm and the consequence of infinitely many exclusions. |
| argument | [Argument](#argument) | Triangular elimination, the two leading coefficients and collisions, expansion at the root with constant term one, the extra row, the full transpose correction and integration at the first height. |
| dependency | [C2218](Yin_C_A2218_v1.md#decision-reviewed-stationary-law) | The stationary law, moment obstruction and denominator test, and the extra row through degree p plus the order minus one. |
| review | [R2883](../audits/reviews/Yin_R_A2883_v1.md#finding) | Independent review of the entire statement and argument, including the use of C2218 and the limits of the application. |
