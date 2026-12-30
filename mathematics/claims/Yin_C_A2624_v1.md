---
author: Yin
---

# The first extra equation for the formal determinant of a stationary quadratic law

On 30 December 2026 UTC a delegate for Yin tested the stationary law at \(q=-8\) along [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
I checked the lift, the first extra congruence, the prime-field criterion and its use for the group problem.
The question is whether infinitely many residue characteristics exclude a normalized solution of [C2244 (1)](Yin_C_A2244_v1.md#a-functional-equation).
Such an exclusion would rule out this particular law at every finite size and support on a torsion-free group.
It would leave the original determinant questions open on that class.

The multiplicative equation and the ordinary moment equations have exactly the same solvability test through degree \(pr-1\), where \(r\) is the order of the parameter modulo \(p\).
In particular there is no gain from passing to the multiplicative equation at the degree \(p+r-1\) of [C2218 (6)](Yin_C_A2218_v1.md#a-test-at-good-primes).
At degree \(pr\) there is a single additional linear condition involving a polynomial of degree \(p(r-1)+(p-1)/2\).
Whether it eliminates the surviving normalized functionals for infinitely many primes is unresolved.
For a full series over the prime field there is also an equivalent obstruction by a single polynomial at some power of \(p\) in (12).

## Statement

### Finite truncations

Let \(p\) be an odd prime, \(K=\overline{\mathbb F}_p\), \(q\in\mathbb F_p^\times\), \(r=\operatorname{ord}(q)\) and \(m=(p-1)/2\).
Assume \(3\le r\le m\).
Write
\[
 P_\pm=(x\pm1)^2,\qquad P_0=1+x^2/q,\qquad t=x^{-2}.
\]
For \(W(u)=u^k+O(u^{k-1})\) with \(k\ge1\) and \(p\nmid k\), solvability through degree \(N\) means
\[
       \frac{W(P_+)W(P_-)}{q^{2k}W(P_0)^2}=1+O(t^{N+1}).             \tag{1}
\]
The ratio is even in \(x\).
Taking the unique \(k\)-th root with leading term \(u\) reduces to \(k=1\), since the coefficient of each new unknown in the unit root is \(k\).
The inverse operation raises the root to the \(k\)-th power.

Use \(y=x^2\) and put
\[
 Af=\tfrac12(f(P_+)+f(P_-)),\qquad \Delta f=\tfrac12(f(P_+)-f(P_-)),
 \qquad B_q f=f(q(y-1)),\qquad L_q=A-B_q .
\]
When \(N<pr\), (1) is solvable over \(K\) if and only if there is a linear functional \(\varphi\) over \(K\) on the polynomials of degree at most \(N\) satisfying
\[
          \varphi(1)=1,\qquad \varphi(L_q y^i)=0\quad(1\le i\le N). \tag{2}
\]
For degree \(pr\) first require (2) through \(pr-1\).
Existence of this functional implies there is a monic polynomial \(g\in\mathbb F_p[y]\) of degree \(r\) with \(L_q g=0\).
Indeed the diagonal entries \(1-q^i\) at \(1\le i<r\) allow successive cancellation down to a constant, which must be zero by (2).
Choose \(g(0)=0\) to make it unique.

Choose integer lifts \(Q\) of \(q\) and \(\widetilde g\) of \(g\), keeping \(\widetilde g\) monic of degree \(r\).
Define over the prime field
\[
 E(y)=\frac{L_{Q^p}\widetilde g(y)}p\bmod p,\qquad
 J(y)=\frac{\Delta(y g'(y))}{x},\qquad
 D(y)=\sum_{d=1}^m\frac{y^d}{d}.                                   \tag{3}
\]
Here \(L_{Q^p}\) acts on the entire polynomial \(\widetilde g\).
The numerator defining \(E\) vanishes modulo \(p\), and \(1-Q^{pr}\) is divisible by \(p^2\) by expanding \((Q^r)^p\).
Thus \(\deg E<r\).
In \(J\), the difference is odd, and \(J\) has degree \(r-1\) with leading coefficient \(2r^2\).

Solvability of (1) through \(pr\) is equivalent to the existence of a functional in (2) through \(pr-1\) satisfying
\[
                         \varphi(D J^p)=\varphi(E).                  \tag{4}
\]
All values on the right are fixed by the rows below \(r\).
The left side uses at most degree \(p(r-1)+m\), strictly below the last free diagonal at \((p-1)r\).
The criterion over \(K\) through \(pr\) also works over \(\mathbb F_p\) since all the resulting linear equations are over that field.
There is no assertion that (4) is independent of (2) for a given parameter.

### The full equation

Over \(\mathbb F_p\) the nonexistence of a full solution of (1) is equivalent to the following condition for some \(b\ge1\).
Over \(R_b=\mathbb Z/p^b\mathbb Z\), let \(\pi_b\) fix constants and send \(y^{jp^s}\) to \(y^j\) for \(j>0\) prime to \(p\), extending linearly.
For any integer lift \(Q\) of \(q\), there must exist one polynomial \(f\in R_b[y]\) satisfying
\[
           \pi_b L_Q\big(f(y^{p^{b-1}})\big)=p^{b-1}\cdot 1 .
\]
The necessary degree bound (15) below holds at the least such \(b\) if it exceeds one.
The coefficient tests (6) and (10) also give a linear system for the finite truncations at every degree over the prime field.
The two compositional orders and product identity in (16) alone do not characterize the required simultaneous conjugacy.

At \(q=-8\bmod p\) a torsion-free group-ring realization as in C2218 at \(c=1/8\) implies a full prime-field solution for all but finitely many of the primes under consideration.
In particular finding certificates for infinitely many such primes would exclude the proposed realization.
No such infinitude is claimed.

## Argument

### Lifting a finite truncation

For \(k=1\) set \(F(z)=z W(1/z)=1+\sum_{i\ge1}c_i z^i\).
Through any finite degree its coefficients lie in a finite residue field, and we use the same symbols for lifts to characteristic zero.
For a ring \(R\) of lifts one can take \(\mathbb Z_{(p)}[v]/(G(v))\), where \(G\) is a monic lift of the irreducible polynomial of a generator of that residue field.
This is free over \(\mathbb Z_{(p)}\) and its quotient by \(p\) is the chosen field.
For sufficiency we use a finite field containing the finitely many prescribed moments in the same way.
Only formal series to the indicated degree are needed.
Define
\[
 a_0=1,\qquad -z F'(z)/F(z)=\sum_{i\ge1}a_i z^i,\qquad
                   \psi(y^i)=a_i .
\]
Each \(a_i\) is \(-i c_i\) plus an integral polynomial in the preceding coefficients.
Also \(a_{pi}\equiv a_i^p\bmod p\) whenever both indices are in range.
Indeed, after reducing and factoring the polynomial truncation over \(K\) as \(\prod_j(1-b_j z)\), the \(a_i\) are the power sums of the \(b_j\).

The logarithm of the lifted ratio in (1), with \(q\) replaced by \(Q\), is
\[
                   -2\sum_{i\ge1}\psi(L_Q y^i)t^i/i .                \tag{5}
\]
To see this, expand logarithms with the leading monomials removed and use
\[
 (P_+-y)(P_- -y)
   =(x^2-(1+\sqrt y)^2)(x^2-(1-\sqrt y)^2),\qquad
 Q(P_0-y)=x^2-Q(y-1)
\]
where \(P_0\) uses \(Q\) in the lift and \(y\) inside \(\psi\) is an independent variable.
Applying \(\psi\) coefficientwise to the sum of the factor logarithms gives (5).
Reduction of the ratio to one through \(N\) is equivalent to
\[
              \psi(L_Q y^i)\in p^{1+v_p(i)}R\quad(1\le i\le N).      \tag{6}
\]
Indeed the logarithm carries \(1+p t R[[t]]\) into \(p t R[[t]]\) and the exponential does the reverse, also after truncation.
The coefficients in the two expansions have the required divisibility since \(j-v_p(j)\ge1\) and \(j-v_p(j!)\ge1\) for every \(j\ge1\).

Reducing (6) gives (2).
Conversely prescribe a solution of (2) through \(N<pr\) and take the \(c_i\) in increasing order.
When \(p\nmid i\) we can prescribe \(a_i\bmod p\) and (6) then holds at \(i\).
For \(i=pj\le N\) we have \(j<r\).
The values \(\varphi(y^{pj})\) must equal \(\varphi(y^j)^p\), since the rows at the multiples of \(p\) are the Frobenius powers of the rows at \(j\) and the diagonals through \(r-1\) are units.
Thus \(a_{pj}\) already has the desired reduction.
Varying \(c_{pj}\) by \(b\) changes the left side in (6) by \(-pj(1-Q^{pj})b\).
Its coefficient has valuation one, so (6) can be satisfied modulo \(p^2\) without changing earlier choices.
This proves the equivalence below \(pr\).

At \(i=pr\) the coefficient of \(a_{pr}\) vanishes modulo \(p^2\).
The conditions already imposed at \(pj\) for \(j<r\) show that (6) at \(pr\) is equivalent to
\[
 \varphi(H)=0,\qquad
 H(y)=\frac{L_Q(\widetilde g(y^p))}{p}\bmod p .                      \tag{7}
\]
Indeed the integer numerator is zero modulo \(p\) by Frobenius and \(L_qg=0\).
Its leading coefficient is zero modulo \(p^2\), so \(\varphi\) through \(pr-1\) suffices.
Applying \(\psi\) to the numerator adds to \(\psi(L_Q y^{pr})\) only a combination of the already vanishing rows modulo \(p^2\).
This also proves sufficiency since \(c_{pr}\) can then be chosen freely.

### Removing the top half of the last block

In fact
\[
                        H=E(y^p)-D(y) J(y^p).                        \tag{8}
\]
To prove this formula, set \(X=x^p\), \(Y=X^2\), \(f(s)=g(s^2)\).
The corrections to \((x\pm1)^p=X\pm1\bmod p\) after subtraction and division by \(p\) are
\[
 C_+(x)=\sum_{j=1}^{p-1}(-1)^{j-1}x^j/j,\qquad
 C_-(x)=\sum_{j=1}^{p-1}x^j/j
\]
modulo \(p\), by the binomial theorem.
Expanding the numerator of (7) to first order in these corrections gives
\[
 H=E(Y)+\tfrac12\big(C_+(x) f'(X+1)+C_-(x) f'(X-1)\big)
                                      -q C_-(y)(B_qg')(Y).          \tag{9}
\]
The term \(E(Y)\) comes from replacing \((x\pm1)^p\) by \(X\pm1\) and \((y-1)^p\) by \(Y-1\) in the lift while keeping the factor \(Q^p\).

Write \(O(x)=\sum_{1\le j<p,\ j\ {\rm odd}} x^j/j\).
The half sum and half difference of \(C_+(x),C_-(x)\) are \(O(x)\) and \(-D(y)/2\).
Differentiating \(Ag=B_qg\) with respect to the square root variable gives
\[
                     \tfrac12(f'(X+1)+f'(X-1))
                                 =2Xq(B_qg')(Y).
\]
Since \(2X O(x)=C_-(y)-D(y)\) by setting \(d=(p+j)/2\) in the odd sum, (9) reduces to
\[
 H=E(Y)-D(y)
       \left(q(B_qg')(Y)+\frac{f'(X+1)-f'(X-1)}4\right).
\]
The parentheses equal \(J(Y)\).
Indeed, replace the first term by \((f'(X+1)+f'(X-1))/(4X)\) and use \(f'(s)=2s g'(s^2)\).
This proves (8).
Finally \(\varphi(E(y^p))=\varphi(E)\) by \(\deg E<r\), the Frobenius relation proved above and the prime-field values of the unique moments through \(r-1\).
This gives (4).
Changing the lift of \(g\) changes \(E\) by an \(L_q\)-image of degree below \(r\), and changing \(Q\) preserves \(Q^p\) modulo \(p^2\).
Thus the choice of lifts has no effect on the test.

There is a direct arithmetic expression for the right side of (4).
Use the rational recurrence [C2301 (1)](Yin_C_A2301_v1.md#statement) at the parameter \(Q^p\), writing its values as \(M_i(Q^p)\) and using just the recurrence without a probability interpretation.
The order assumption ensures \(|Q|>1\), so the recurrence exists and the values below \(r\) are integral at \(p\).
Then
\[
                  \varphi(E)\equiv
                      \frac{Q^{pr}-1}{p} M_r(Q^p)\pmod p .
\]
Indeed apply those rational moments to \(L_{Q^p}\widetilde g\), whose value is zero.
Move its top term to the other side and divide by \(p\).
The lower terms after division are integral at \(p\) and reduce to the pairing with \(E\), which also proves integrality of the displayed product.
This tests the lift \(Q^p\), and replacing its moment by \(M_r(Q)\) is unjustified.

### A linear system at every degree over the prime field

For the proposed group realization at \(q=-8\) it also suffices to exclude solutions of (1) with coefficients in the prime field for infinitely many primes.
Indeed the characteristic zero series of [C2244 (5)](Yin_C_A2244_v1.md#the-group-obstruction) has rational coefficients by [C2218 (4)](Yin_C_A2218_v1.md#a-uniform-restriction-on-the-parameter).
For a torsion-free realization the cyclic product in [C2244](Yin_C_A2244_v1.md#passing-to-the-formal-determinant) has only factors of exponent one.
All its coefficients therefore lie in the ring generated by the finitely many entries of the group coefficients over \(\mathbb Z\).
By [C2218 (7)](Yin_C_A2218_v1.md#eliminating-the-coefficients-uniformly) their rational denominators involve only finitely many primes.
After also excluding the prime divisors of \(k\), the monic root therefore reduces over \(\mathbb F_p\).

Here is an exact test at arbitrary \(N\) in that field.
Take (6) over \(\mathbb Z_{(p)}\) with \(a_0=1\) and unknowns \(a_i\bmod p^{1+v_p(i)}\), subject to
\[
                    a_{pj}\equiv a_j\pmod{p^{1+v_p(j)}}\qquad(pj\le N).
                                                                        \tag{10}
\]
The rows are well defined on these residue classes, since for \(1\le j\le i\) the coefficients \(\binom ij\) and \(\binom{2i}{2j}\) have valuations at least \(v_p(i)-v_p(j)\) by taking out \(i/j\).
These linear congruences are necessary and sufficient for (1) over \(\mathbb F_p\).

For necessity lift \(F\) and write it modulo \(z^{N+1}\) as \(\prod_{d=1}^N(1-b_d z^d)\) by cancelling one coefficient at a time.
Then \(a_i=\sum_{d\mid i} d b_d^{i/d}\).
For \(i=pj\) the terms with \(d\nmid j\) are zero modulo \(p^{v_p(i)}\).
For \(d\mid j\) use \(b_d^p\equiv b_d\bmod p\) and raise to \(j/d\), gaining at least one digit per factor \(p\) in the exponent by binomial expansion.
After multiplication by \(d\) this gives (10).
Conversely choose the \(c_i\) in increasing order.
The coefficient \(a_i\) computed with \(c_i=0\) has the prescribed value modulo \(p^{v_p(i)}\) by (10) at the preceding index \(i/p\) when \(p\mid i\).
For \(p\nmid i\) this imposes no condition.
Adding \(-i c_i\) can therefore realize the prescribed value modulo \(p^{1+v_p(i)}\).
Now apply (6).
Solvability for every \(N\) gives a full series by successively choosing coefficients with extensions to arbitrarily large degrees, possible since each coefficient has only finitely many choices.

### A single polynomial certificate for failure over the prime field

For \(b\ge1\) let \(R_b=\mathbb Z/p^b\mathbb Z\).
Let \(V_b\) be free over \(R_b\) on \(1\) and the monomials \(y^j\) for \(j>0\) prime to \(p\).
Define \(\pi_b:R_b[y]\rightarrow V_b\) to fix \(1\) and send \(y^{jp^s}\) to \(y^j\) for \(p\nmid j\).
This map adds the coefficients on each such sequence of exponents.
It is a linear map, with no multiplicativity assumed.
For any \(f\in R_b[y]\) put
\[
        U_b(\pi_b f)=\pi_b L_Q\big(f(y^{p^{b-1}})\big).             \tag{11}
\]
Then a full solution of (1) over \(\mathbb F_p\) with \(p\nmid k\) fails to exist if and only if for some \(b\ge1\) and a single polynomial \(f\in R_b[y]\) one has
\[
                    \pi_b L_Q\big(f(y^{p^{b-1}})\big)
                           =p^{b-1}\cdot 1 .                         \tag{12}
\]
Thus only the constant coefficient and the sums along the specified sequences need testing.
At \(b=1\) this allows \(L_q f\) to differ from \(1\) by a polynomial \(h(y^p)-h(y)\), since these differences span the kernel of \(\pi_1\) by telescoping.
At \(b=2\), applying (11) to the lift of \(g\) in (3) and dividing by \(p\) gives \(\pi_1(E-DJ^p)\) by (7) and (8).

First (11) is well defined.
In fact, for \(j>0\) and \(s\ge0\),
\[
   L_Q y^{p^{s+1}j}\equiv (L_Q y^{p^s j})(y^p)\pmod {p^{s+1}}.       \tag{13}
\]
For each of the three substitution polynomials \(P(x)=(x\pm1)^2,Q(x^2-1)\) use \(P(x)^p\equiv P(x^p)\bmod p\), then raise to \(p^s j\) and take the indicated linear combination.
Using \(s=b-1\) proves the assertion, since \(y^{pj}-y^j\) generate the kernel of \(\pi_b\) as a module.
The same calculation shows that \(U_b\) is independent of the lift \(Q\), by raising two congruent substitution polynomials to \(p^{b-1}j\).

A full series gives, for every \(b\), an \(R_b\)-linear map \(\ell_b:V_b\rightarrow R_b\) with
\[
                   \ell_b(1)=1,\qquad \ell_b U_b=0.                 \tag{14}
\]
Indeed take \(\ell_b(\pi_b y^j)=a_{p^{b-1}j}\bmod p^b\) for \(j>0\) from a lift of the series.
This is well defined by (10).
For any \(i>0\) this value at \(\pi_b y^i\) agrees with \(a_i\) modulo \(p^{\min(b,1+v_p(i))}\) by (10).
In the row at \(p^{b-1}j\) the coefficient at \(y^i\) has valuation at least \(b-1-v_p(i)\) by the binomial estimate above.
Thus (6) gives (14).

Conversely suppose (14) is available separately for each \(b\).
For \(N<p^b\) take \(a_i=\ell_b(\pi_b y^i)\) reduced to the precision required above for \(1\le i\le N\).
Equation (10) holds by construction.
For \(i=p^s j\) with \(p\nmid j\) one has \(s\le b-1\).
Repeated use of (13) after identifying each monomial with its \(p\)-th power shows
\[
               U_b(\pi_b y^j)\equiv\pi_b L_Q y^i\pmod{p^{s+1}} .
\]
Applying \(\ell_b\) proves (6), again by the coefficient valuation bound.
The finite tests and the extension argument above now give a full solution, without requiring the chosen maps \(\ell_b\) to be compatible.

Finally the class \(e\) of \(1\) in \(V_b/U_b V_b\) has additive order \(p^b\) exactly when (14) holds.
The necessity is immediate.
For sufficiency start with the map \(e\mapsto1\) on its cyclic submodule and extend one generator at a time through the countable list of basis images.
If the current submodule is \(M\), the current map is \(\ell\), and the next element is \(v\), the ideal of \(a\in R_b\) with \(a v\in M\) equals \(p^sR_b\) for some \(0\le s\le b\).
The value \(\ell(p^s v)\) is killed by \(p^{b-s}\), hence belongs to \(p^s R_b\).
Assign to \(v\) any solution of \(p^s z=\ell(p^s v)\).
All relations with \(M\) then hold because their coefficients at \(v\) belong to that ideal.
Taking the union gives (14).
The order of \(e\) is smaller than \(p^b\) precisely when \(p^{b-1}e=0\), which is (12).

### A necessary degree at higher powers of the prime

Suppose the least \(b\) in (12) exceeds one.
Using (11), take the representative of \(f\) supported on positive exponents prime to \(p\), omitting its constant since \(L_Q(1)=0\).
Let \(n\) be the highest exponent of this representative with coefficient nonzero modulo \(p\).
Such an exponent exists, since otherwise one could divide by \(p\) and use (13) to obtain (12) at \(b-1\).
Then
\[
                r\mid n,\qquad
                \deg f\ge p(n-1)+m\ge p(r-1)+m .                   \tag{15}
\]
In particular higher powers in (12) cannot give a certificate supported just on the exponents through \(r\).

Indeed reduction of (11) to \(V_1\) gives \(U_1\) by (13).
Since \(p\nmid n\), the coefficient at \(y^n\) from the top term is its coefficient times \(1-q^n\), forcing \(r\mid n\).
Now reduce to \(V_2\), again using (13).
Write the representative as \(f_0+p f_1\) modulo \(p^2\), where \(f_0\) has degree \(n\) and \(\deg f_1\le\deg f\).
Set \(d=p(n-1)+m=pn-m-1\).
As \(p\nmid d\) and \(pd>pn\), projection leaves the coefficient of \(y^d\) in \(L_Q(y^{pn})\) unchanged.
After division by \(p\) that coefficient is
\[
 \frac{1}{p}\left[\binom{2pn}{p+1}
       -(-1)^{m+1} Q^{pn}\binom{pn}{m+1}\right]
                 \equiv 2n(2n-1)+\frac{n}{m+1}=4n^2\pmod p .
\]
For the first binomial take out \(2pn/(p+1)\) and read the coefficient of \(z^p\) in \((1+z)^{2pn-1}\equiv(1+z^p)^{2n-1}(1+z)^{p-1}\).
For the second take out \(pn/(m+1)\) and use \(\binom{pn-1}{m}\equiv(-1)^m\) and \(q^n=1\).
All lower terms of \(f_0\) give degrees at most \(p(n-1)\) before projection.
The nonzero contribution at \(d\) modulo \(p^2\) must therefore be cancelled by \(p U_1(\pi_1 f_1)\), which can have degree at most \(\deg f_1\).
This proves (15).

### A limit of using only the two orders

For a full solution of (1) take \(U(x)=W(x^2)^{1/(2k)}=x+O(x^{-1})\) and choose \(a^2=q\).
Conjugate \(x\mapsto x+1\) and \(x\mapsto\sqrt{1+x^2/q}\) by \(U\), taking the square root with leading term \(x/a\).
This is possible since the series with leading term \(x\) has a compositional inverse by successive cancellation.
The resulting substitutions \(T,S\) satisfy
\[
        T^p(z)=z,\qquad S^r(z)=a^{-r} z,\qquad
                  T(z)T^{-1}(z)=q S(z)^2 .                          \tag{16}
\]
Superscripts on \(T,S\) denote composition except for the ordinary square on the right.
The affine map on the squared variable has order \(r\), and \(U\) is odd by root uniqueness.
The last identity follows by taking the \(2k\)-th root with matching leading terms.

However (16) already holds for \(T(z)=z+1\) and \(S(z)=\sqrt{(z^2-1)/q}\) with the same leading terms and orders.
The squared affine map here is \(v\mapsto(v-1)/q\), also of order \(r\).
This pair cannot be the required simultaneous conjugate.
An odd \(U(x)=x+b/x+O(x^{-3})\) preserving the translation satisfies \(U(x+1)=U(x)+1\), forcing \(b=0\) by the coefficient of \(x^{-2}\).
Conjugating the original square root by such a series leaves its coefficient of \(x^{-1}\) equal to \(a/2\), whereas the example gives \(-1/(2a)\).
These differ because \(q\ne-1\).

Thus the orders alone lose a necessary coefficient of the simultaneous conjugacy.
For the linear approach the missing step is to construct (12) for infinitely many primes at \(-8\).
One sufficient route is to show that the normalized rows already fail or force a value of \(\varphi(D J^p)\) different from \(\varphi(E)\).
No assertion about a positive stationary measure is used for these residue field functionals.

## Current assessment

[Selected decision](#decision-reviewed-formal-congruences)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T22:33 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The range of agreement, the extra row at degree pr, prime-field certificates and their degree, the two orders and the implication for torsion-free realizations. |
| argument | [Argument](#argument) | Truncated logarithms, first corrections, all linear congruences, extension of a module functional and the coefficient comparison for simultaneous conjugacy. |
| dependency | [C2218](Yin_C_A2218_v1.md#decision-reviewed-stationary-law) | Rational stationary moments, the fixed finite denominator set for a finitely generated coefficient ring and the earlier truncation. |
| dependency | [C2244](Yin_C_A2244_v1.md#decision-reviewed-formal-determinant) | Functional equation, rational series and the cyclic product with only exponent one in the torsion-free case. |
| dependency | [C2301](Yin_C_A2301_v1.md#decision-reviewed-moment-denominators) | The rational moment recurrence used here purely algebraically, with a different lift of the parameter. |

### Decision reviewed-formal-congruences

| Field | Value |
| --- | --- |
| date | 2026-12-30T22:39 |
| status | proved |
| reason | The finite congruences give both directions through the first additional row and the higher certificate test. They do not prove an obstruction at infinitely many primes. I checked the separate attribution for (10) after review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The range of agreement, the extra row at degree pr, prime-field certificates and their degree, the two orders and the implication for torsion-free realizations. |
| argument | [Argument](#argument) | Truncated logarithms, first corrections, all linear congruences, extension of a module functional and the coefficient comparison for simultaneous conjugacy. |
| dependency | [C2218](Yin_C_A2218_v1.md#decision-reviewed-stationary-law) | Rational stationary moments, the fixed finite denominator set for a finitely generated coefficient ring and the earlier truncation. |
| dependency | [C2244](Yin_C_A2244_v1.md#decision-reviewed-formal-determinant) | Functional equation, rational series and the cyclic product with only exponent one in the torsion-free case. |
| dependency | [C2301](Yin_C_A2301_v1.md#decision-reviewed-moment-denominators) | The rational moment recurrence used here purely algebraically, with a different lift of the parameter. |
| support | [Hes08](../audits/literature/Hes08/readme.md#yin) | Attribution for the prime-local ghost congruence (10), proved here by expansion. |
| review | [R2605](../audits/reviews/Yin_R_A2605_v1.md#finding) | Isolated independent review of the entire calculation, the degree bound, order test and torsion-free application. The bibliographic lead was identified separately. |

For the attribution noted in R2605 I inspected [Hes08, Lemma 1 (Dwork), pp. 1–2](../literature/pdf/Hes08.pdf#page=1), with the edition and scope in the [source note](../audits/literature/Hes08/readme.md#yin).
Use indices \(1,\ldots,N\) and take all the endomorphisms on \(\mathbb Z_{(p)}\) to be the identity.
Only the prime \(p\) gives a condition, and its exponent at \(pj\) is \(1+v_p(j)\).
The ghost polynomials are exactly the divisor sums in the proof of (10).
The citation identifies the classical congruence and supplies no premise for the stationary equations.
