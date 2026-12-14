---
author: Yin
---

# The exact growth condition for sparse p-adic Fourier uniqueness

The main researcher for Yin developed this deduction on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S32](../strategies/Yin_S_A0032.md#finite-presentations-and-the-remaining-product-question).
We close the gap between the [uniqueness theorem and the integer example in C597](Yin_C_A0597_v1.md#fourier-uniqueness-and-a-limitation).
We retain its method of selecting zeros from [Fresnel and de Mathan, pp. 229–236](../literature/pdf/FM78.pdf#page=6).
Instead of substituting a power of the variable to keep earlier values fixed, we invert each new factor modulo a polynomial vanishing at the earlier roots.
We also identify exactly which completed elements on locally finite \(p\)-groups fail to admit the [finite tests in C603](Yin_C_A0603_v1.md#finite-tests-for-a-completed-element).

## Statement

Fix a prime \(p\).
Use \(v(p)=1\), \(v(0)=+\infty\), the compatible fields \(K_m=\mathbb Q_p(\zeta_{p^m})\) and their completed union \(K\).
Let \(\Gamma_m\) be the group of \(p^m\)-th roots of unity and \(\Gamma=\bigcup_{m\ge0}\Gamma_m\) the Prüfer \(p\)-group.
For a family \(a=(a_h)_{h\in H}\) over \(K\) write
\[
                        n_a(k)=\#\{h:v(a_h)<k\}\qquad(k\ge1)
\]
and suppose these counts are finite.
When \(H\) is an abelian \(p\)-group the Fourier values are
\[
                      \widehat a(\chi)=\sum_h a_h\chi(h),\qquad
                                 \chi:H\to\Gamma
\]
for group homomorphisms \(\chi\).
All sums converge independently of the ordering by the ultrametric inequality and the count hypothesis.

Let \(N(k)\) be a nondecreasing sequence of positive integers.
**The following conditions are equivalent.**

1. We have
   \[
                   \sum_{k\ge1}\frac{1}{1+\log_p(1+N(k))}=\infty.       \tag{1}
   \]
2. On every abelian \(p\)-group, vanishing of all the Fourier values and \(n_a(k)\le N(k)\) for all sufficiently large \(k\) imply \(a=0\).
3. Even on \(H=\Gamma^2\) there is no family of ordinary integers with \(a_{(1,1)}=1\), \(n_a(k)\le N(k)\) for all sufficiently large \(k\), and
   \[
                      \sum_{\chi(h)=u}a_h=0
                                   \quad(\chi:H\to\Gamma,\ u\in\Gamma). \tag{2}
   \]
4. On every locally finite \(p\)-group, for a family over \(\mathbb Z_p\) with \(n_a(k)\le N(k)\) for all sufficiently large \(k\), the [simultaneous bounds \(P^*(H,a)\) of C600](Yin_C_A0600_v1.md#the-simultaneous-bounds) imply \(a=0\).

For example, for every \(\varepsilon>0\) the integer example with (2) is possible within
\(N(k)=\lceil p^{k(\log(2+k))^{1+\varepsilon}}\rceil\).
It is impossible within \(N(k)=\lceil p^{C k\log(2+k)}\rceil\) for any positive constant \(C\).
The eventual qualification allows an arbitrary finite initial segment of the proposed bound.
For families allowed to have zero reduction modulo \(p\), one can also meet the bound at **all** precisions in the nonuniqueness construction by multiplying by a fixed power of \(p\), at the cost of the normalization at the identity.

### A criterion for the finite tests

Use [C603 (4)–(6)](Yin_C_A0603_v1.md#finite-tests-for-a-completed-element) as the definition of a strict test on \(a\in\mathcal B_p(H)=\varprojlim_j(\mathbb Z/p^j\mathbb Z)H\).
Keep the same formal identity, reduction and strict rank and determinant inequality, without a count bound besides finite support at each precision, and allow zero first reduction.
For **any** locally finite \(p\)-group \(H\),
\[
                  P^*(H,a)\quad\Longleftrightarrow\quad
                      \text{there is no strict test on }a .             \tag{3}
\]
On an abelian \(p\)-group these are also equivalent to vanishing of all Fourier values.

Consequently (1) is the exact criterion for guaranteeing a strict test on every nonzero such family with counts eventually under \(N\), even just on families of ordinary integers on \(\Gamma^2\) with identity coefficient one.
The failure statement concerns the tests on arbitrary elements of the completion.
The constructed family lies outside the ring of values \(BA^{-1}C\) with a pivot invertible modulo \(p\) considered in [C602](Yin_C_A0602_v1.md#statement).
It gives no failure of the rank bound on that ring or of determinant class for integral matrices.

## Argument

### Correcting a factor at lower roots

Put \(S_m=\Gamma_m\setminus\Gamma_{m-1}\), \(d_m=(p-1)p^{m-1}\), \(m\ge1\).
We use the integral bases and valuation facts of [C597](Yin_C_A0597_v1.md#valuations-and-distributed-zeros).
The ring of integers \(O_m\) of \(K_m\) has basis \(1,\zeta_{p^m},\ldots,\zeta_{p^m}^{d_m-1}\) over \(\mathbb Z_p\).
For \(\xi\in S_m\) one has \(v(1-\xi)=1/d_m\).

For \(0\le\lambda\le1\) take the polynomials of [C597 (4)](Yin_C_A0597_v1.md#valuations-and-distributed-zeros),
\[
              F(T)=F_{m,\lambda}(T)=
                    \prod_{\xi\in B_{m,\lambda}}\frac{T-\xi}{1-\xi}.
\]
Here \(B_{m,\lambda}\subset S_m\) has size \(\lfloor\lambda d_m\rfloor\) and is distributed among the cosets as specified there.
Thus \(F(1)=1\), its coefficient valuations are at least \(-\lambda\), and
\[
              v(F(\zeta))\ge(m-1)\lambda-1/(p-1)\quad(\zeta\in S_m).
                                                                         \tag{4}
\]
At roots of lower order every factor is a unit.

Let \(q=p^r<d_m\), \(r\ge0\).
There is a polynomial \(R\) of degree less than \(q\) over \(\mathbb Z[1/p,\zeta_{p^m}]\) such that
\[
 \begin{split}
       FR&\equiv1\bmod(T^q-1),\\
       v(\text{each coefficient of }R)&\ge-(q-1)/d_m,\\
       v(R(\zeta))&=0\qquad(\zeta\in\Gamma_{m-1}).
 \end{split}                                                            \tag{5}
\]
First \(T-\xi\) has inverse
\((\sum_{j=0}^{q-1}T^{q-1-j}\xi^j)/(1-\xi^q)\) modulo \(T^q-1\).
Here \(1-\xi^q\) divides \(p\) in \(\mathbb Z[\zeta_{p^m}]\) by evaluating the cyclotomic polynomial of \(\xi^q\) at one and at \(\xi^q\).
Thus the unique representative of the inverse of \(F\) of degree below \(q\) has the claimed coefficient ring.

For the valuation estimate put \(D=1-\zeta_{p^m}\) and \(T=1+D V\).
In the monic polynomial
\[
              D^{-q}\big((1+DV)^q-1\big)
                 =V^q+\sum_{j=1}^{q-1}\binom qj D^{j-q}V^j
\]
each coefficient of degree less than \(q\) belongs to the maximal ideal of \(O_m\).
Indeed the intermediate binomial coefficients are divisible by \(p\) by Frobenius, and \(1-(q-j)/d_m>0\).
In the resulting free quotient algebra over \(O_m\), the polynomial \(F(1+D V)\) is integral with constant term one, since each \(D/(1-\xi)\) is a unit.
It is invertible modulo the maximal ideal because \(V^q=0\) there.
The determinant of multiplication is therefore a unit in \(O_m\), and the adjugate gives an inverse over \(O_m\).
Its representative \(\sum_{j<q}u_j V^j\) has \(u_0=1\) by evaluating at zero.
By uniqueness over \(K_m\) it gives precisely
\[
                           R(T)=\sum_{j<q} u_j D^{-j}(T-1)^j .
\]
This proves the coefficient bound.
For any lower root \(\zeta\) the argument \((\zeta-1)/D\) has positive valuation, so the value of \(R\) is a unit as well.
This proves (5).

### Choosing the levels from an arbitrary convergent sum

Suppose (1) fails.
Set \(r_m=\lfloor m/2\rfloor\), \(q_m=p^{r_m}\).
Choose \(M\) so large that \(q_m<d_m\) for \(m>M\) and
\[
                      E=\sum_{m>M}(q_m-1)/d_m<1 .
\]
This is possible by geometric decay.
For sufficiently large \(k\), put \(m_k'=\lfloor(\log_p N(k))/3\rfloor\).
These integers are nondecreasing and tend to infinity.
Since \(m_k'\) is then comparable to \(1+\log_p(1+N(k))\), choose \(k_0\) so that
\[
                  m_k'\ge M\quad(k\ge k_0),\qquad
                              \sum_{k\ge k_0}3/m_k'\le1/2.
\]
Use the densities
\[
               \lambda_m=\sum_{\substack{k\ge k_0\\m_k'<m}}3/m_k'.
\]
For \(m>M\) put \(F_m=F_{m,\lambda_m}\) and take \(R_m\) as in (5) with \(q=q_m\).
For \(m\le M\) put \(F_m=R_m=1\), consistent with \(\lambda_m=0\).
Define
\[
                             P_n(T)=\prod_{m=1}^n F_m(T)R_m(T).
\]
Its coefficients have valuations at least \(-n/2-E\) by the ultrametric inequality.
It satisfies \(P_n(1)=1\).
For \(\zeta\in S_s\), every factor pair with \(m\ge 2s\) evaluates to one by the congruence in (5) or by its definition at small \(m\).
Thus \(b_\zeta=\lim_n P_n(\zeta)\) is attained at a finite stage, and
\[
                          b_\zeta\in\mathbb Z[1/p,\zeta_{p^{2s}}].
\]
Put \(b_1=1\).

For \(n\ge s\), the later pairs of factors with \(m>s\) have valuation zero at \(\zeta\).
If \(\lambda_s=0\) the earlier pairs and the pair at \(s\) are identically one.
Otherwise (4) and the coefficient bounds give
\[
 \begin{split}
 v(P_n(\zeta))&\ge\sum_{j<s}(\lambda_s-\lambda_j)-1/(p-1)-E\\
              &=3\,\#\{k\ge k_0:m_k'<s\}-1/(p-1)-E .                    \tag{6}
 \end{split}
\]
The equality counts each increment \(3/m_k'\) once for every \(1\le j\le m_k'\).
In this case the count is at least one, so (6) is positive even for \(p=2\).
Consequently all \(b_\zeta\) are integral at \(p\), and the valuations tend uniformly to infinity off finite sets.
The families obtained by evaluating \(P_n\) on \(\Gamma_n\) and extending by zero converge uniformly to \(b\).
Indeed the convergence stabilizes on each fixed level and (6) bounds the remaining values uniformly for \(s\le n\).

For every \(h\in\mathbb Z_p\), write \(P_n(T)=\sum_j c_{n,j}T^j\).
Summing on the finite cyclic group gives
\[
                  \sum_{\zeta\in\Gamma_n}P_n(\zeta)\zeta^h
                        =p^n\sum_{j\equiv-h\bmod p^n}c_{n,j}.
\]
All exponents in the indicated residue class are included, so the degrees of the correcting factors need no further bound.
The valuation is at least \(n/2-E\), tending to infinity.
Passing to the limit by uniform convergence and the ultrametric inequality gives
\[
                           \sum_{\zeta\in\Gamma}b_\zeta\zeta^h=0
                                               \quad(h\in\mathbb Z_p). \tag{7}
\]

### An integer family on two Prüfer groups

For \(\zeta\in S_s\), expand \(b_\zeta\) in the first \(d_{2s}\) powers of \(\zeta_{p^{2s}}\).
The coefficients are in \(\mathbb Z[1/p]\) by monic reduction and are in \(\mathbb Z_p\) by integrality and the integral basis, so are ordinary integers.
Write this expansion as
\[
                 b_\zeta=\sum_{u\in\Gamma} c_{\zeta,u}u ,
\]
using zeros elsewhere.
For \(\zeta=1\) use \(c_{1,1}=1\) alone.
When \(v(b_\zeta)\ge k\), all the corresponding coefficients are divisible by \(p^k\) by the same basis.
For a primitive \(p\)-th root \(\omega\) put
\[
                       a_{\zeta,u}=c_{\zeta,u}-c_{\zeta,u\omega^{-1}} .
\]
Then \(a_{1,1}=1\).

For \(k\ge2k_0\) and \(s>m_k'\), the count in (6) is at least \(k-k_0+1\).
Thus \(v(b_\zeta)\ge k\) there.
For all such \(k\), increasing the starting index if necessary, the support of \(a\bmod p^k\) is contained in
\[
                              \Gamma_{m_k'}\times\Gamma_{2m_k'} .
\]
In particular \(n_a(k)\le p^{3m_k'}\le N(k)\), and also \(c\) has finite counts.
To meet a prescribed finite initial segment as well, choose an integer \(j\) beyond that segment and the starting index for this bound.
Then \(p^j a\) vanishes modulo \(p^k\) for \(k\le j\) and for \(k>j\) its count is at most \(n_a(k)\).
It is still nonzero.

Every character of \(\Gamma^2\) is \((\zeta,u)\mapsto\zeta^h u^l\) with \(h,l\in\mathbb Z_p\), by restriction to the finite levels.
For \(l\in p\mathbb Z_p\) the factor \(1-\omega^l\) gives zero Fourier value for \(a\).
For \(l\) a unit, the compatible isometric automorphism \(\sigma_l\) of \(K\) taking roots to their \(l\)-th powers gives
\[
            \sum_{\zeta,u}c_{\zeta,u}\zeta^h u^l
                    =\sigma_l\left(\sum_\zeta b_\zeta\zeta^{h/l}\right)=0
\]
by (7), so again the value for \(a\) is zero.
Here we used the [cyclotomic automorphisms in C597](Yin_C_A0597_v1.md#valuations-and-distributed-zeros).
For each \(\chi\), the family of fibre sums has coefficients in \(\mathbb Z_p\) on \(\Gamma\), with all Fourier values at powers \(p^i\) zero by composition.
It vanishes by the [cyclic calculation in C597](Yin_C_A0597_v1.md#descent-and-the-support-estimate).
Explicitly, the pushforward by each \(p^i\)-power map is constant on cosets of \(\Gamma_1\) by monic division at each finite precision.
If the original family is constant on \(\Gamma_i\)-cosets then the value of that pushforward at \(z^{p^i}\) is \(p^i\) times the original value at \(z\).
Cancelling \(p^i\) proves constancy on \(\Gamma_{i+1}\)-cosets, starting at \(i=0\).
A constant family with finite counts on \(\Gamma\) is zero.
This proves (2).

### Character values and simultaneous bounds

We recall \(P^*(H,a)\) explicitly.
For each precision \(k\), finite subgroup \(F\) containing the support modulo \(p^k\), and \(r\ge0\), take the algebra in \(\mathbb Q_p[F^{r+1}]\) generated over \(\mathbb Z_p[F^{r+1}]\) by
\[
               p^{-k}\sum_{h\in F}a_h\,h^{(0)}
                               \prod_{j\in U}h^{(j)}
                       \qquad(U\subseteq\{1,\ldots,r\}) .               \tag{8}
\]
Here the superscripts are the coordinate inclusions.
The valuations of **all** coefficients in this algebra must be bounded below by a common constant, allowed to depend on \(F,r,k,a\).
Changing the lifts within precision \(k\) preserves the algebra.

For an abelian \(p\)-group \(H\), this property implies Fourier vanishing.
Take \(r=0\) and evaluate arbitrary powers of (8) at the restriction of \(\chi\) to \(F\).
The resulting scalar powers are bounded, so the scalar has nonnegative valuation.
Thus the Fourier value over \(F\) has valuation at least \(k\) before the division by \(p^k\).
The other terms of the full Fourier value have this same lower bound, and \(k\) was arbitrary.

Conversely, suppose every Fourier value vanishes.
Each character of \(F^{r+1}\) on the labels of a generator (8) gives one character of \(F\).
Extend it to \(H\) by [Hungerford, IV.3.9](../audits/literature/Hun74/Yin_U003.md#proof-audit), since the group of roots is divisible.
The valuation of the sum restricted to \(F\) is at least \(k\).
Hence all character values on the entire generated algebra are integral.
Every coefficient is bounded in denominator by the order of the finite character group, by summing the character values against the inverse label as in [C592](Yin_C_A0592_v1.md#from-character-values-to-coefficient-sums).
This proves \(P^*\).

Now (1) implies condition 2 by [C597 (2)](Yin_C_A0597_v1.md#fourier-uniqueness-and-a-limitation) and condition 4 by [C601 (2)](Yin_C_A0601_v1.md#statement).
Changing finitely many counts does not affect the required divergence.
Condition 2 implies condition 3 by regrouping, and condition 4 implies condition 3 by the abelian calculation.
Our constructed family shows that failure of (1) contradicts condition 3.
The two sample rates follow from the integral test for \(1/(k(\log k)^\alpha)\), or by grouping on dyadic intervals.
The constructed family cannot come from the stated rational expressions because [C597 (7)](Yin_C_A0597_v1.md#support-of-a-rational-expression-and-the-normal-subgroup) gives an exponential count bound for each such expression, so its Fourier vanishing would force it to be zero.

### Why the strict tests are exact on locally finite p-groups

First suppose \(P^*(H,a)\) fails.
The [existence proof in C603](Yin_C_A0603_v1.md#existence-of-a-strict-test-before-any-determinant-assumption) applies from the unbounded algebra (8) onwards.
In detail, its largest normal locally finite \(p\)-subgroup is now \(H\) itself.
Take \(t=1\) and \(b=a\) in that proof.
The nonzero first reduction and the divergent count sum there were used to infer failure of \(P^*\), which is already our hypothesis.
For the given \(k,F,r\) the distinct finite coordinates of C603 put all the diagonal copies in one expansion.
Their unbounded products give the formal identity (8) there by the consecutive lattices.
The remaining row argument uses only this identity, the prescribed reductions and the normal-closure alternatives in the auxiliary product.
It therefore gives the data of C603 (4)–(6) without a restriction on the counts at other levels.
This proves one direction of (3).

For the converse assume \(P^*(H,a)\) and take candidate data as in [C603 (4)–(5)](Yin_C_A0603_v1.md#finite-tests-for-a-completed-element) over \(L=H^r\times J\).
We recall the notation.
Let \(a_k,a_{k+1}\) be the integral representatives at the two precisions there, \(b_k=(a_{k+1}-a_k)/p^k\bmod p\) and \(\Delta_i\) the copies on nonempty subsets of the \(r\) coordinates.
For the \(d\)-square matrix \(W(y)\) of affine polynomials with coefficients over \(\mathbb Z_{(p)}L\), the formal identity expresses \(P W(y)\) as a sum of left and right multiples of \(\Delta_i(a_k)+p^k y_i\), with \(P\) a rational group-ring row of length \(d\).
The \(d\)-square integral matrices \(A,U,V\) satisfy
\[
                        \bar A=\bar U\,\bar W((\Delta_i b_k)_i)\bar V .
                                                                         \tag{9}
\]
Choose a finite \(F\le H\) containing all the labels used, including the coordinates from \(H^r\) and the supports of \(a_k,a_{k+1}\).
We can work throughout on \(E=F^r\times J\).
For \(A,P\) the regular traces on \(L\) agree with those on \(E\) by right-coset decomposition.

We need a **single bounded algebra** in \(\mathbb Q_p E\) containing \(\mathbb Z_p E\) and the elements
\[
                    p^{-k-1}\Delta_i(a_{k+1})
                       \quad\text{and their adjoints}.                  \tag{10}
\]
Here adjoint on rational elements reverses group labels and transposes matrices.
To see this, apply [C601 (4)](Yin_C_A0601_v1.md#word-maps-in-the-simultaneous-bounds) to \(F\) at precision \(k+1\), using (8) at that precision for all numbers of coordinates.
One may take the coefficients of \(a_{k+1}\) as lifts.
Use \(r\) word outputs and project away the mandatory coordinate zero.
The word in each output is the variable, its inverse or the constant identity.
This realizes all the selected diagonal copies and the copies with inverted labels simultaneously in a bounded algebra on \(F^r\).
Projection preserves the coefficient bound since it just sums over fibres.
Adjoining the direct factor \(J\) preserves the bound as well, by allowing a coefficient from that algebra at each element of \(J\) and using the product convolution formula.
This proves the assertion about (10).

Let \(\Lambda\) be that algebra viewed as a \(\mathbb Z_p\)-lattice in the regular module of \(E\).
It is a free full lattice since it is between the integral group algebra and a fixed power of \(p^{-1}\) times that algebra, as in [the lattice argument of C601](Yin_C_A0601_v1.md#word-maps-in-the-simultaneous-bounds).
Substitute
\[
      y_i=-p^{-k}\Delta_i(a_k)
          =\Delta_i((a_{k+1}-a_k)/p^k)
                             -p\big(p^{-k-1}\Delta_i(a_{k+1})\big).
\]
These values and their adjoints preserve \(\Lambda\) by left multiplication, and on this lattice they agree modulo \(p\) with the indicated integral lifts of \(\Delta_i b_k\) and their adjoints.
The rational matrix \(B=U W(y)V\) satisfies \(P W(y)=0\) by the formal identity.
Both \(A-B\) and \(A^*-B^*\) carry \(\Lambda^d\) into \(p\Lambda^d\) by (9) and the substitutions.
For the adjoint this uses the inverted words in (10), since a basis of the lattice need not be orthonormal.

Put \(t=|E|\), and let \(h,j,f\) be the ordinary matrix ranks of \(A,B,P\) in the finite regular representation.
They are the same over \(\mathbb Q_p\) and \(\mathbb C\), by the rational minors.
Since \(P W(y)=0\), we have \(j\le dt-f\).
In a lattice basis every minor of order \(h\) of \(A\) has valuation at least \((h-j)_+\).
Indeed expand the columns as those of \(B\) plus differences divisible by \(p\).
Every term using more than \(j\) columns from \(B\) vanishes.
The same is true of \(A^*\), since \(B^*\) has rank \(j\).
Consequently the sum of the principal minors of order \(h\) of \(A^*A\) has valuation at least \(2(h-j)_+\) by Cauchy–Binet.
For each such minor, expanding in the intermediate indices gives products of the two indicated minors since repeated indices vanish by alternation.
This sum is basis independent as a signed coefficient of the characteristic polynomial.
In the original group basis it is a positive integer, the product of the nonzero squared singular values of \(A\), interpreted as one for \(h=0\).
Compare the [singular product calculation of C347 v6](Yin_C_A0347_v6.md#the-singular-product-on-an-open-time-chain).
Thus
\[
     2t\,\mathcal P_L(A)\ \ge\ 2(h-j)_+\log p,\qquad
     \operatorname{rk}_L A+\operatorname{rk}_L P-d
             =\frac{h+f-dt}{t}\le \frac{\mathcal P_L(A)}{\log p} .
\]
This excludes the strict inequality C603 (6), proving (3).

## Current assessment

[Selected decision](#decision-reviewed-sharp-completed-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T12:38 |
| status | open |
| reason | The correction at earlier roots gives integer examples at every convergent rate. A common lattice including inverted word maps tests the converse implication in (3). The full proof awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All four conditions, normalizations, eventual and all-precision bounds, and the finite-test equivalence (3) without a growth hypothesis. |
| argument | [Argument](#argument) | Whole proof including (4)–(10), the correction, descent, Fourier values, simultaneous bounds, formal identities, lattices and minors. |
| dependency | [C597](Yin_C_A0597_v1.md#decision-reviewed-sparse-fourier) | Fourier uniqueness, integral bases, distributed zeros, cyclic fibre sums and exponential bound for rational expressions. |
| dependency | [C601](Yin_C_A0601_v1.md#word-maps-in-the-simultaneous-bounds) | Word maps with inverses, the bounded lattice and its algebraic uniqueness implication (2). |
| dependency | [C603](Yin_C_A0603_v1.md#existence-of-a-strict-test-before-any-determinant-assumption) | The strict test and its construction from an unbounded algebra at one precision. |
| dependency | [C600](Yin_C_A0600_v1.md#the-simultaneous-bounds) | Definition of the simultaneous product condition. |
| dependency | [Hun74](../audits/literature/Hun74/Yin_U003.md#proof-audit) | IV.3.9 for extension of a character to an abelian group. |
| support | [FM78](../literature/pdf/FM78.pdf#page=6) | Theorem 1 and Lemmas 1–3 and 5, pp. 229–236, for the method in C597, with the new correction replacing the power substitution. |
| support | [C347 v6](Yin_C_A0347_v6.md#the-singular-product-on-an-open-time-chain) | Comparison with its Cauchy–Binet calculation, repeated here for the two different lattice matrices. |

### Decision reviewed-sharp-completed-tests

| Field | Value |
| --- | --- |
| date | 2026-12-14T13:00 |
| status | proved |
| reason | Inverting the new factor on the scaled quotient preserves earlier values with summable denominator costs. The descent keeps an ordinary integer at each position. The common lattice for word maps and their inverses gives the converse to the strict test on locally finite groups of the indicated prime. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All four conditions, normalizations, eventual and all-precision bounds, and the finite-test equivalence (3) without a growth hypothesis. |
| argument | [Argument](#argument) | Whole proof including (4)–(10), the correction, descent, Fourier values, simultaneous bounds, formal identities, lattices and minors. |
| dependency | [C597](Yin_C_A0597_v1.md#decision-reviewed-sparse-fourier) | Fourier uniqueness, integral bases, distributed zeros, cyclic fibre sums and exponential bound for rational expressions. |
| dependency | [C601](Yin_C_A0601_v1.md#word-maps-in-the-simultaneous-bounds) | Word maps with inverses, the bounded lattice and its algebraic uniqueness implication (2). |
| dependency | [C603](Yin_C_A0603_v1.md#existence-of-a-strict-test-before-any-determinant-assumption) | The strict test and its construction from an unbounded algebra at one precision. |
| dependency | [C600](Yin_C_A0600_v1.md#the-simultaneous-bounds) | Definition of the simultaneous product condition. |
| dependency | [Hun74](../audits/literature/Hun74/Yin_U003.md#proof-audit) | IV.3.9 for extension of a character to an abelian group. |
| support | [FM78](../literature/pdf/FM78.pdf#page=6) | Theorem 1 and Lemmas 1–3 and 5, pp. 229–236, for the method in C597, with the new correction replacing the power substitution. |
| support | [C347 v6](Yin_C_A0347_v6.md#the-singular-product-on-an-open-time-chain) | Comparison with its Cauchy–Binet calculation, repeated here for the two different lattice matrices. |
| dependency | [C592](Yin_C_A0592_v1.md#from-character-values-to-coefficient-sums) | Character orthogonality and recovery in a cyclic group at finite precision. |
| support | [Lyo03](../literature/pdf/Lyo03--arxiv-v4.pdf#page=11) | ArXiv v4, §4, (4.1) and the [exterior-power formula](../literature/pdf/Lyo03--arxiv-v4.pdf#page=7) for attribution of Cauchy–Binet as checked in R555. |
| review | [Independent finding R556](../audits/reviews/Yin_R_A0556_v1.md#finding) | Second independent full review of the sharpness construction and both implications for the strict tests, including nonabelian locally finite groups at the given prime. |
| review | [Independent finding R555](../audits/reviews/Yin_R_A0555_v1.md#finding) | Whole proof of (1)–(10), including arbitrary envelopes, the integer normalization, the two precision conventions, the lattice comparison and exclusion from rational evaluation. |
