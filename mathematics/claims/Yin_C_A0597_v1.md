---
author: Yin
---

# Uniqueness for sparse p-adic Fourier series and rational evaluation on direct powers

A delegated researcher for Yin developed this argument on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract), [S25](../strategies/Yin_S_A0025.md#comparing-the-two-evaluations) and [S32](../strategies/Yin_S_A0032.md#finite-presentations-and-the-remaining-product-question).
The main agent asked whether the exponential support bound from rational expressions excludes a nonzero family on two Prüfer groups with all cyclic fibre sums zero.
We use polynomials with zeros distributed among roots of a fixed order, following [Fresnel and de Mathan, Lemmas 2–3, pp. 231–233](../literature/pdf/FM78.pdf#page=8).
Decreasing the proportion of zeros gives uniqueness.
Increasing it and controlling which cyclotomic levels occur gives a limitation for faster support growth.

## Statement

### Rational evaluation

Let \(p\) be prime and \(G\) a discrete group satisfying \(D(G^m)\) for every \(m\ge1\).
Here \(D\) means nonnegativity of the omitted-zero logarithmic determinant on integral square group-ring matrices, with the regular trace summed on the diagonal.
Let \(S\) be the intersection of kernels of homomorphisms from \(G\) to sofic groups.
Assume every normal torsion locally \(p\)-indicable subgroup of \(G\) in \(S\) is locally finite.
This means that we impose local finiteness on those normal torsion subgroups in \(S\) whose nontrivial finitely generated subgroups all have a quotient of order \(p\).
They have a largest member \(N\) by [C595](Yin_C_A0595_v1.md#the-locally-finite-subgroup).

Use the [evaluation of C587](Yin_C_A0587_v1.md#two-evaluations-of-an-inverse)
\[
 \theta_G:R_p(G)\longrightarrow U_G,\qquad
 R_p(G)\subseteq\mathcal B_p(G)=\varprojlim_k(\mathbb Z/p^k\mathbb Z)G.
\]
It takes \(BA^{-1}C\) in the completion to the same expression in the affiliated algebra for integral rows, square pivots and columns with \(A\) invertible modulo \(p\).

**If \(N\) is residually virtually abelian, then \(\theta_G\) is injective.**
Here each nonidentity element of \(N\) must survive under some homomorphism to a group with an abelian subgroup of finite index.
This includes any abelian or virtually abelian \(N\), without a restriction on the number of independent Prüfer groups.
As in [C592](Yin_C_A0592_v1.md#the-remaining-support-and-injectivity), this gives [C582 (3)](Yin_C_A0582_v1.md#the-two-conditions-used-for-modular-reduction) at this prime and [C582 (5)](Yin_C_A0582_v1.md#the-two-conditions-used-for-modular-reduction) for a modulus with injectivity at each of its prime divisors.

In general under the stated local finiteness assumption put
\[
                        R_*=\bigcap_{B\le N,\ [N:B]<\infty}[B,B] .
\]
Then every \(x=\sum_g x_g g\in\ker\theta_G\) satisfies
\[
                       \sum_{h\in R_*} x_{th}=0
                                      \qquad(t\in G).                   \tag{1}
\]
The remaining group cases and the general lower bounds in A0006 are open here.

### Fourier uniqueness and a limitation

Use the compatible finite cyclotomic fields \(K_j=\mathbb Q_p(\zeta_{p^j})\) and their completed union \(K\), with valuation \(v(p)=1\) and \(v(0)=+\infty\).
Let \(\Gamma_j\) be the group of \(p^j\)-th roots of unity and \(\Gamma=\bigcup_{j\ge0}\Gamma_j\), a Prüfer group.
For a family \(b=(b_u)_{u\in H}\) over \(K\) on an abelian \(p\)-group \(H\), assume
\[
        n_b(k)=\#\{u:v(b_u)<k\}<\infty\qquad (k=1,2,\ldots).
\]
Thus the coefficients tend to zero off finite sets.
The Fourier values considered here are the sums
\(\sum_{u\in H} b_u\chi(u)\) for homomorphisms \(\chi:H\to\Gamma\).

**If all these Fourier values vanish and**
\[
                       \sum_{k\ge1}\frac{1}{1+\log_p(1+n_b(k))}
                                      =\infty ,                         \tag{2}
\]
**then \(b=0\).**
In particular this holds if \(n_b(k)\le p^{O(k\log(2+k))}\).
It applies when the sums on each fibre of every such homomorphism vanish, since these imply vanishing of the Fourier values.

For every \(\varepsilon>0\) there is a nonzero family \(a\) of ordinary integers on \(\Gamma^2\) with all these fibre sums zero in \(\mathbb Z_p\) and
\[
                   n_a(k)\le p^{O_{p,\varepsilon}
                                   (k(\log(2+k))^{2+\varepsilon})}.      \tag{3}
\]
Thus the fibre condition by itself leaves room for nonzero coefficients even over \(\mathbb Q_p\).
The example lies outside the rational expressions above by (2) and the exponential bound (7).
We do not determine the sharp growth threshold.

## Argument

### Valuations and distributed zeros

Use the [cyclotomic rings of C592](Yin_C_A0592_v1.md#finite-character-values-and-division) and [their fraction fields in C595](Yin_C_A0595_v1.md#a-rational-idempotent-over-a-finite-p-group).
For \(m\ge1\) put \(S_m=\Gamma_m\setminus\Gamma_{m-1}\), \(d_m=(p-1)p^{m-1}\).
The integer ring of \(K_m\) is \(\mathbb Z_p[\zeta_{p^m}]\), free on the first \(d_m\) powers starting at exponent zero.
For \(\xi\in S_m\) one has \(v(1-\xi)=1/d_m\), since \(p\) is a unit times the \(d_m\)-th power of a primitive root difference.
The valuation is unchanged on passing to a higher level.
Indeed a unit stays invertible in the larger integer ring, and the same power identity determines the valuation there.
All powers by \(p\)-adic units acting on \(\Gamma\) give compatible isometric automorphisms of \(K\).
At each finite level they permute the primitive roots of the irreducible cyclotomic polynomial, preserve the integer ring and have inverse given by the inverse unit.
They therefore extend to the completion.

A family with \(n_b(k)\) finite at each precision has well-defined sums in \(K\) over arbitrary subsets.
The ultrametric inequality bounds a tail by the largest absolute value there.
It also justifies regrouping by arbitrary fibres, since at each precision one need keep only finitely many terms.
These properties continue to hold after multiplication by any uniformly bounded family, in particular evaluations of any fixed polynomial on \(\Gamma\).

For \(0\le\lambda\le1\) choose a set \(B_{m,\lambda}\subseteq S_m\) of size \(\lfloor\lambda d_m\rfloor\) such that
\[
         |B_{m,\lambda}\cap \zeta\Gamma_j|\ge\lfloor\lambda p^j\rfloor
                \quad(\zeta\in S_m,\ 1\le j<m).
\]
Order \(S_m\) so each of the indicated cosets is an interval, by successively subdividing the cosets starting at \(j=m-1\).
Select the positions \(i=1,\ldots,d_m\) where \(\lfloor\lambda i\rfloor-\lfloor\lambda(i-1)\rfloor=1\).
The count on an interval of length \(p^j\) has the required lower bound.

Use
\[
                  F_{m,\lambda}(T)=
                  \prod_{\xi\in B_{m,\lambda}}\frac{T-\xi}{1-\xi}.
\]
It has value one at \(1\), and every coefficient has valuation at least \(-\lambda\).
For \(\zeta\in S_s\) one has
\[
 v(F_{m,\lambda}(\zeta))
 \begin{cases}
     =0 & s<m,\\
     \ge (m-1)\lambda-1/(p-1) &s=m,\\
     \ge -\lambda &s>m .
 \end{cases}                                                            \tag{4}
\]
For \(s<m\) the numerator has valuation \(1/d_m\) in each factor.
For \(s>m\) use the coefficient bound.
When \(s=m\) and \(\zeta\) is not a chosen zero, the valuation is exactly
\[
                    \sum_{j=1}^{m-1}
                           \frac{|B_{m,\lambda}\cap\zeta\Gamma_j|}{p^j}.
\]
Indeed if \(\zeta^{-1}\xi\) has order \(p^l\) the contribution is
\(1/d_l-1/d_m=\sum_{j=l}^{m-1}p^{-j}\).
The coset counts and \(\sum_{j\ge1}p^{-j}=1/(p-1)\) give (4).
These are the estimates of [Fresnel and de Mathan, Lemmas 2–3, equations (9)–(16)](../literature/pdf/FM78.pdf#page=8), with the interval choice supplying the counts directly.

### Decreasing proportions give uniqueness

First take \(H=\Gamma\).
It suffices to assume
\[
                         \sum_{\zeta\in\Gamma} b_\zeta\zeta^l=0
                                       \qquad(l\ge0).                    \tag{5}
\]
Suppose the family is nonzero.
Translate a nonzero coefficient to \(1\) and divide by it, retaining (5) with \(b_1=1\).
Condition (2) is preserved since the valuation shift in the count is bounded by an integer shift.
For finite support a polynomial equal to one at \(1\) and zero at the other support points contradicts (5).
Assume infinite support.

Set
\[
       m_k=\left\lceil2\log_p(1+n_b(k))\right\rceil,\qquad
       r_m=\#\{k\ge1:m_k<m\}.
\]
Then \(m_k\ge1\) increases weakly to infinity and \(\sum_k 1/m_k=\infty\).
Each \(r_m\) is finite and \(r_m\to\infty\).
For \(r_m\ge1\) there are fewer than \(p^{m/2}\) elements \(\zeta\) of \(S_m\) with \(v(b_\zeta)<r_m\), since \(m_{r_m}<m\).
Choose \(M\) so large that
\[
         \sum_{m>M}\frac{p^{m/2}}{d_m}<1,\qquad
         \frac34 r_m>1+\frac1{p-1}\quad(m>M).
\]

Take \(\lambda_m=1\) up to \(M\) and, for \(m\ge M\), use
\[
           \lambda_{m+1}=\max\left(0,\lambda_m-
                              \frac{\#\{k:m_k=m\}}{4m}\right).
\]
These numbers reach zero after finitely many steps by divergence of \(\sum_k 1/m_k\).
For every \(m\) they satisfy
\[
 \sum_{j<m}(\lambda_j-\lambda_m)
       =\sum_{j<m} j(\lambda_j-\lambda_{j+1})\le r_m/4.                \tag{6}
\]
Put \(V=2+\sum_m\lambda_m\).
Start with the finite product of \(F_{m,\lambda_m}\) over its nonconstant factors.
Adjoin a factor \((T-\xi)/(1-\xi)\) for every \(\xi\in S_m\), \(m>M\), with
\[
                      v(b_\xi)<r_m,\qquad v(b_\xi)\le V .
\]
Only finitely many factors are added.
Their total denominator valuation is less than one by the choice of \(M\).
Call the resulting polynomial \(P\).

We have \(P(1)=1\) and \(P=0\) on \(S_m\) for \(m\le M\).
For \(m>M\) and \(\zeta\in S_m\), (4) and (6) give
\[
 \begin{aligned}
 v(P(\zeta))
   &\ge -\sum_{j<m}\lambda_j+(m-1)\lambda_m-\frac1{p-1}-1\\
   &\ge -r_m/4-\frac1{p-1}-1 .
 \end{aligned}
\]
If \(v(b_\zeta)\ge r_m\), then \(v(b_\zeta P(\zeta))>0\).
Otherwise \(\zeta\) was made a zero or \(v(b_\zeta)>V\).
In the latter case \(v(P(\zeta))\ge-\sum_j\lambda_j-1\) by the total denominator valuation, so the product again has positive valuation.
Thus the term at \(1\) has strictly larger absolute value than all others, which tend to zero off finite sets.
The sum \(\sum_\zeta b_\zeta P(\zeta)\) is nonzero, contradicting (5).

### Products and arbitrary abelian p-groups

The same result holds on \(\Gamma^r\) for each positive integer \(r\).
For \(r\ge2\) assume it for \(r-1\).
Fix powers on the last \(r-1\) coordinates and sum first along each fibre over the first coordinate, multiplying by those powers.
The resulting family satisfies (5), and its count at precision \(k\) is bounded by \(n_b(k)\), since a contributing fibre contains an original term of valuation below \(k\).
Therefore all these sums vanish.
For each fixed first coordinate apply the induction hypothesis to the remaining family.
This proves the assertion on \(\Gamma^r\).

For an abelian \(p\)-group \(H\), the characters into \(\Gamma\) separate elements.
A faithful character on a finite cyclic subgroup extends to \(H\) since \(\Gamma\) is divisible, by [Hungerford, IV.3.9](../audits/literature/Hun74/Yin_U003.md#proof-audit).
At a fixed precision \(k\), take a finite tuple of characters separating the finitely many labels of valuation below \(k\), using a trivial character if there is at most one label.
Push the family to this finite product of Prüfer groups by summing on fibres.
The count does not increase at any precision, and all Fourier values there vanish by composition.
Thus every pushed coefficient is zero.
A term of valuation below \(k\) would be the only such term in its fibre and could not sum to zero.
All precisions give \(b=0\).

### Support of a rational expression and the normal subgroup

By the [normalization of C587](Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime) write \(x=B_1(I-pZ)^{-1}C_1\) with integral matrices.
For all \(k\ge1\),
\[
                  x\equiv\sum_{j=0}^{k-1}p^j B_1 Z^j C_1\pmod{p^k}.
\]
Take the union of the labels in \(B_1,Z,C_1\), add the identity and the inverses of those labels, and let \(D\) be its size.
Every contributing word has length at most \(k+1\) in this set.
Padding with the identity gives
\[
                        n_x(k)\le D^{k+1}.                              \tag{7}
\]
Collecting coefficients can only decrease this bound.
Restriction to a coset and pushforward to a quotient by summing on fibres both preserve the bound.

Let \(B\le N\) have finite index and \(t\in G\).
By [C595](Yin_C_A0595_v1.md#recovering-sums-on-the-group), for \(x\in\ker\theta_G\) all sums of \(x_{tb}\) on fibres of characters \(B\to\Gamma\) vanish.
Push these coefficients to the abelian \(p\)-group \(B/[B,B]\).
The resulting family satisfies (2) by (7), and its Fourier values vanish by the fibre assertion.
It is zero by uniqueness.
In particular
\[
                         \sum_{h\in[B,B]} x_{th}=0 .
\]
For a fixed \(t,k\), each \(h\in N\setminus R_*\) with \(v(x_{th})<k\) is excluded from some such commutator subgroup.
Intersect the finitely many corresponding \(B\)'s, taking \(N\) for the empty intersection.
The new subgroup still has finite index and its commutator subgroup lies in each of the selected ones.
Thus its sum gives (1) modulo \(p^k\), proving (1) at all precisions.

The subgroup \(R_*\) equals the intersection of kernels of homomorphisms from \(N\) to virtually abelian groups.
Indeed the preimage of a finite-index abelian subgroup has finite index in \(N\), so its commutator subgroup is killed.
Conversely for any finite-index \(B\le N\), take the kernel \(B_0\) of the action of \(N\) on \(N/B\).
Then \(B_0\) is normal of finite index and contained in \(B\).
The map \(N\to N/[B_0,B_0]\) has virtually abelian target and kernel contained in \([B,B]\).
This proves equality and injectivity in the stated case.

### An integer example with faster growth

We give details of the limitation (3) because noninjectivity over a field containing all roots of unity does not by itself address integer coefficients on two Prüfer groups.
The construction adapts [Fresnel and de Mathan, Theorem 1 and Lemma 1, pp. 229–230](../literature/pdf/FM78.pdf#page=6) and [their substitution by powers in Lemma 5 and the proof of Theorem 1, pp. 234–236](../literature/pdf/FM78.pdf#page=11).
We specify the parameters for the support estimate and give the descent to integers.

Fix \(\delta=\varepsilon/2>0\) and for \(m\ge1\) put
\[
     L_m=1+\log m,\quad
     u_m=\frac{m}{L_m^{1+\delta}},\quad
     \lambda_m=1-L_m^{-\delta},\quad
     \eta=\min\{1/4,\delta\log(2)/8\},\quad
     r_m=\lfloor\eta u_m\rfloor ,
\]
using natural logarithms.
In particular \(0\le r_m<m\) and \(r_m\to\infty\).
Use the polynomials from (4) and set
\[
              P_n(T)=\prod_{m=1}^n
                          F_{m-r_m,\lambda_m}(T^{p^{r_m}}).
\]
Their degrees are at most \(\sum_{m=1}^n d_m=p^n-1\).
Every coefficient of \(P_n\) has valuation at least \(-\sum_{m\le n}\lambda_m\).

For \(\zeta\in S_s\) and \(m>s\) the corresponding factor has valuation zero by (4), or is one when \(r_m\ge s\).
Thus \(P_n(\zeta)\) is eventually constant, and \(P_n(1)=1\).
For \(n\ge s\) the factor at \(m=s\) uses a root of exact order \(p^{s-r_s}\).
Using (4) for it and the coefficient bound for all earlier factors gives
\[
            v(P_n(\zeta))\ge
             \sum_{m<s}(\lambda_s-\lambda_m)
                    -r_s\lambda_s-\frac1{p-1}.                          \tag{8}
\]
For \(s\ge2\) and \(m\le s/2\),
\[
               \lambda_s-\lambda_m
                 \ge \delta\log(2)\,L_s^{-1-\delta}
\]
by integrating the derivative of \(-x^{-\delta}\) from \(L_m\) to \(L_s\).
There are at least \(s/3\) such indices and the remaining differences are nonnegative.
By the choice of \(\eta\), the right side of (8) is at least \(c_\delta u_s-1/(p-1)\) for \(c_\delta=\delta\log(2)(1/3-1/8)>0\).
For \(s=1\) the weaker bound \(-1/(p-1)\) is immediate.

Let \(b_\zeta=\lim_n P_n(\zeta)\), so \(b_1=1\).
The families \(P_n\) restricted to \(\Gamma_n\) and extended by zero converge uniformly to \(b\) on \(\Gamma\), by eventual constancy on each finite level and the uniform bound (8) on the rest.
For \(a\in\mathbb Z_p\), exponentiation by \(a\) uses its residue at each finite level.
Writing \(P_n(T)=\sum_j c_{n,j}T^j\), the finite geometric sum gives
\[
       \sum_{\zeta\in\Gamma_n}P_n(\zeta)\zeta^a
          =p^n c_{n,j_n},\qquad 0\le j_n<p^n,\quad j_n\equiv-a\bmod p^n .
\]
The right side has valuation at least
\[
                  n-\sum_{m\le n}\lambda_m
                     =\sum_{m\le n} L_m^{-\delta}
                     \ge n L_n^{-\delta}\longrightarrow\infty .
\]
The sum functional with weights \(\zeta^a\) is bounded by the supremum norm on families tending to zero.
Thus
\[
                       \sum_{\zeta\in\Gamma} b_\zeta\zeta^a=0
                                       \qquad(a\in\mathbb Z_p).          \tag{9}
\]

### Descent and the support estimate

For \(\zeta\in S_s\) take \(M_s\) to be the maximum of \(s\) and all \(m\) with \(r_m<s\).
Then \(b_\zeta=P_{M_s}(\zeta)\) belongs to \(\mathbb Z[1/p,\zeta_{p^{M_s}}]\).
Indeed numerator values and chosen zeros are at levels at most \(M_s\), and every denominator \(1-\xi\) divides \(p\) in that integer polynomial ring before inverting \(p\), by subtracting the relevant cyclotomic polynomial at \(\xi\) from its value at one.
Since \(v(b_\zeta)\ge-1/(p-1)\), we can write
\[
                  p b_\zeta=\sum_{u\in\Gamma} c_{\zeta,u}u,
                           \qquad c_{\zeta,u}\in\mathbb Z
\]
using only the first \(d_{M_s}\) powers of the chosen generator at level \(M_s\).
To justify integrality, reduce the polynomial in that generator by its monic minimal polynomial to get coefficients in \(\mathbb Z[1/p]\).
They also belong to \(\mathbb Z_p\) by the integral basis, so are integers.
For \(\zeta=1\) simply set \(c_{1,1}=p\) and the other coefficients in that row zero.
If \(v(p b_\zeta)\ge k\) then every coefficient in this row is divisible by \(p^k\), by the same basis.
Hence the two-dimensional family tends to zero off finite sets.

Define \(a\) by convolution of \(c\) in the second coordinate with
\[
                        p\,\delta_1-\sum_{w\in\Gamma_1}\delta_w ,
\]
where \(\delta_u\) denotes the point mass at \(u\).
It has integer coefficients and \(a_{1,1}=p(p-1)\ne0\).
Every character of \(\Gamma^2\) into \(\Gamma\) is \((\zeta,u)\mapsto\zeta^h u^l\) with \(h,l\in\mathbb Z_p\), since the restrictions to the cyclic levels give compatible exponents.
For \(l\in p\mathbb Z_p\) the convolution factor has zero Fourier value.
For a unit \(l\), let \(\sigma_l\) be the isometric automorphism sending each root to its \(l\)-th power.
The Fourier value before convolution already vanishes by (9), since
\[
        \sum_{\zeta,u} c_{\zeta,u}\zeta^h u^l
             =\sigma_l\left(\sum_\zeta p b_\zeta
                                             \zeta^{h/l}\right)=0 .
\]
This covers all characters.
For each fixed character, group \(a\) along its fibres to obtain a family over \(\Gamma\) with coefficients in \(\mathbb Z_p\).
Its Fourier values at powers \(p^i\), \(i\ge0\), vanish by composition.
At each finite precision these are the cyclotomic identities of [C592 (6)](Yin_C_A0592_v1.md#from-character-values-to-coefficient-sums), since the retained terms lie in some finite level and the valuation is compatible.
Here is that last step explicitly.
Let \(w\) be the pushed family and \(w_i(u)=\sum_{z^{p^i}=u}w(z)\).
At precision \(k\) choose a level \(m\ge1\) containing the support of \(w_i\bmod p^k\).
The polynomial with these coefficients in order of successive powers of \(\zeta_{p^m}\), starting at the identity, has degree less than \(p^m\) and vanishes at \(\zeta_{p^m}\) modulo \(p^k\).
Since its coefficients are in \(\mathbb Z_p\), monic division makes it a multiple of \(\sum_{j=0}^{p-1}T^{jp^{m-1}}\) with multiplier of degree below \(p^{m-1}\) modulo \(p^k\).
Thus \(w_i\) is constant on \(\Gamma_1\)-cosets at every precision.
If \(w\) is constant on \(\Gamma_i\)-cosets then \(w_i(z^{p^i})=p^i w(z)\), so cancellation of \(p^i\) gives constancy on \(\Gamma_{i+1}\)-cosets.
Starting from \(i=0\) gives constancy on all of \(\Gamma\), and hence zero since \(w\) tends to zero off finite sets.

Finally \(u_s\le t\), \(t\ge1\), implies
\[
                    s\le C_\delta t(\log(2+t))^{1+\delta}.
\]
Indeed \(u_s\ge\sqrt{s}\) for all sufficiently large \(s\), so \(L_s\le C'_\delta\log(2+t)\), and one substitutes this in \(s=u_s L_s^{1+\delta}\).
If the row at \(\zeta\in S_s\) contributes modulo \(p^k\), (8) implies \(u_s\le C_{p,\delta}(1+k)\).
Also \(r_m<s\) implies \(u_m<s/\eta\).
Applying the bound twice, and using \(\log(2+s)=O_{p,\delta}(\log(2+k))\) for contributing rows, gives
\[
              M_s\le C''_{p,\delta} k(\log(2+k))^{2+2\delta}.
\]
Both coordinates therefore lie in a cyclic level with this upper bound on the exponent, enlarged to at least one for the convolution.
Counting pairs proves (3).

## Current assessment

[Selected decision](#decision-reviewed-sparse-fourier)

## Assessment history

### Decision fourier-uniqueness

| Field | Value |
| --- | --- |
| date | 2026-12-14T11:12 |
| status | open |
| reason | Decreasing the proportions of selected roots proves uniqueness under (2). The group application and the faster integer example are included for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Identity (1), injectivity and modular consequences under the group hypotheses, uniqueness under (2) and the integer example (3). |
| argument | [Argument](#argument) | Whole proof including (4)–(9), the support count, passage to abelian quotients, the integer descent and the fibre sums. |
| dependency | [C595](Yin_C_A0595_v1.md#decision-reviewed-finite-lattices) | The largest locally finite subgroup, vanishing on character fibres of finite-index subgroups and the finite cyclotomic fields. |
| dependency | [C592](Yin_C_A0592_v1.md#finite-character-values-and-division) | Cyclotomic integral bases, changes of level and uniformizers. |
| dependency | [C592 cyclic sums](Yin_C_A0592_v1.md#from-character-values-to-coefficient-sums) | The polynomial calculation following (6) for the integer example and the modular consequences of injectivity. |
| dependency | [C587](Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) | Rational evaluation, normalization and geometric expansion at a prime. |
| dependency | [Hun74](../audits/literature/Hun74/Yin_U003.md#proof-audit) | IV.3.9 for extension of a character with divisible target. |
| support | [FM78](../literature/pdf/FM78.pdf#page=6) | Theorem 1 and Lemmas 1–3 and 5, pp. 229–236, for the method of choosing zeros, the valuation estimates and substitution by prime powers. The estimates, support bounds and descent used here are proved in the argument. |

### Decision reviewed-sparse-fourier

| Field | Value |
| --- | --- |
| date | 2026-12-14T11:38 |
| status | proved |
| reason | Decreasing proportions of zeros suffice under the divergent sum. The integer construction uses a different choice of proportions and the stated descent. The support bound for rational expressions meets the uniqueness hypothesis after passage to the abelian quotients. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Identity (1), injectivity and modular consequences under the group hypotheses, uniqueness under (2) and the integer example (3). |
| argument | [Argument](#argument) | Whole proof including (4)–(9), the support count, passage to abelian quotients, the integer descent and the fibre sums. |
| dependency | [C595](Yin_C_A0595_v1.md#decision-reviewed-finite-lattices) | The largest locally finite subgroup, vanishing on character fibres of finite-index subgroups and the finite cyclotomic fields. |
| dependency | [C592](Yin_C_A0592_v1.md#finite-character-values-and-division) | Cyclotomic integral bases, changes of level and uniformizers. |
| dependency | [C592 cyclic sums](Yin_C_A0592_v1.md#from-character-values-to-coefficient-sums) | The polynomial calculation following (6) for the integer example. |
| dependency | [C587](Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) | Rational evaluation, normalization and geometric expansion at a prime. |
| dependency | [Hun74](../audits/literature/Hun74/Yin_U003.md#proof-audit) | IV.3.9 for extension of a character with divisible target. |
| support | [FM78](../literature/pdf/FM78.pdf#page=6) | Theorem 1 and Lemmas 1–3 and 5, pp. 229–236, for the method of choosing zeros, the valuation estimates and substitution by prime powers. The estimates, support bounds and descent used here are proved in the argument. |
| dependency | [C592 modular consequences](Yin_C_A0592_v1.md#the-remaining-support-and-injectivity) | The last implication from injectivity, using [C587 on bordered ranks](Yin_C_A0587_v1.md#the-bordered-test-and-stable-finiteness) and [C582 (3) and (5)](Yin_C_A0582_v1.md#the-two-conditions-used-for-modular-reduction) for finite support and composite moduli. |
| review | [Independent finding R545](../audits/reviews/Yin_R_A0545_v1.md#finding) | Full argument including (1)–(9), the support growth of the example, coefficient recovery and the modular consequences under the stated group hypotheses. |
