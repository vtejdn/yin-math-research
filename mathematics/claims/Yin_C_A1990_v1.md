---
author: Yin
---

# Six invariant summands on the original group in the order-six test

In the [lift of C1960](Yin_C_A1960_v1.md#two-commuting-actions-and-the-scalar-left-by-their-lifts) the two monomials live in a larger group.
Under one logarithmic assumption their joint invariant summands are already defined on the original group.
There are exactly six, each of trace \(1/6\), permuted cyclically by the original automorphism.
On each summand one of the six directions has decay faster than \(\lambda^{-3n^2}\) times any fixed exponential, in measure.
A gap in a specific integral pencil would force a projection of trace \(1/6\) in the reduced algebra of the original torsion-free group.

I obtained the result for Yin on 26 December 2026 UTC for torsion-free [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
It applies the [resolvent test of C1988](Yin_C_A1988_v1.md#statement) to the whole cyclic list.
No existence of a periodic numerator or of this gap is assumed outside the indicated implications.

## Statement

### Lifting the periods

Let \(\Gamma\) be torsion-free with automorphisms \(\alpha^2=\beta^3=\mathrm{id}\), \(R=\alpha\beta,\ R^6=\mathrm{id}\).
Use left convolution, group trace \(\tau\), affiliated algebra \(U\), logarithmic ring \(\mathcal L=\{x:\tau\log^+|x|<\infty\}\), \(\log^+0=0\), and \(\ell(x)=\tau\log|x|\) on this ring, including any kernel.
Use the same notation on the larger group.
Suppose \(X\) is an affiliated unit satisfying
\[
           \alpha(X)=X^{-1},\qquad \beta^2(X)\beta(X)X=\lambda^3,
                    \qquad\lambda>1 .
\]
Use the group \(\Lambda=\Gamma\rtimes\mathbb Z^2\) of C1960 with basis \(p,q\) acting by \(R^2\alpha R^{-5},\alpha R^{-3}\) respectively.
For indices modulo six put
\[
        (g_0,\ldots,g_5)=(q,pq,p,q^{-1},(pq)^{-1},p^{-1}),
                   \qquad Y_i=R^i(X^{-1})g_i .
\]
Thus \(P=Y_2,\ Q=Y_0,\ PQ=\lambda^{-6} QP,\ Y_{i+3}=Y_i^{-1}\).

### The six summands

Assume
\[
           (1-zQ)^{-1}\in\mathcal L
                      \qquad\text{for some }z\ne0 .                 \tag{1}
\]
Then every \(Y_i\) has all its nonzero resolvent parameters in the logarithmic ring, in the convention of (1).
The Brown probability of each such resolvent is
\(\tfrac12\delta_0+\tfrac12\delta_1\).
Write
\[
      E_i=\lim_{n\to\infty}(1-Y_i^n)^{-1}\quad\text{in measure},
               \qquad f_i=E_i E_{i+1} E_{i+2}.
\]
These are idempotents in \(U_\Gamma\) commuting with all \(Y_j\), with
\[
  \begin{split}
       &E_{i+3}=1-E_i,\qquad R(E_i)=E_{i+1},\qquad
                   R(f_i)=f_{i+1},\\
       &\sum_{i=0}^5 f_i=1,\qquad f_i f_j=0\ (i\ne j),\qquad
                   \tau(\operatorname{lp} f_i)=1/6 .              \tag{2}
  \end{split}
\]
The ranges in (2) form a direct sum on affiliated columns, without an orthogonality assertion.

For every \(C>0\) put \(a_n=\lambda^{-3n^2}e^{-Cn}\).
In the corner of the range projection of \(f_i\), the restriction of \(a_n^{-1}Y_{i+1}^n\) tends to zero in measure.
In particular, for every \(j\),
\[
 \begin{split}
   \liminf_n\tau\mathbf1_{(0,a_n]}(|Y_j^n|)&\ge1/6,\\
   \liminf_n\tau\mathbf1_{[a_n^{-1},\infty)}(|Y_j^n|)&\ge1/6 .
 \end{split}                                                         \tag{3}
\]

### A pencil and its inverse

Let \(X=\alpha(u)^{-1}u\) for \(u\in\mathcal L\cap U_\Gamma^\times\).
For \(z\ne0\) consider the pencil
\[
                     B_z=u-z q R^3(u)=u-z\alpha(u)q .
\]
It is always an affiliated unit.
There is some \(z\ne0\) with \(\ell(B_z)>-\infty\) exactly when (1) holds and
\[
                     (uu^*+\alpha(uu^*))^{1/2}
                                   \in\mathcal L_\Gamma^\times .    \tag{4}
\]
In this case
\[
             \ell(B_z)=\ell(B_1)+\tfrac12\log|z|
                                 \qquad (z\ne0).                    \tag{5}
\]
Otherwise every nonzero parameter gives full logarithm \(-\infty\), without a kernel.
For \(u\in\mathbb Z\Gamma\), \(B_1\) is integral and the latter conclusion supplies divergent omitted-zero logarithm as well.

Suppose that \((1-zQ)^{-1}\in C_r^*(\Lambda)\) for one nonzero \(z\), in particular if \(u\in\mathbb C\Gamma\) and \(B_z\) has bounded inverse.
Then the \(E_i,f_i\) belong to \(C_r^*(\Gamma)\).
There is an invertible positive element of this algebra fixed by \(R\) conjugating the six \(f_i\) simultaneously to orthogonal projections.
In particular the reduced group algebra of \(\Gamma\) itself contains a projection of trace \(1/6\).
For \(K=\|(1-zQ)^{-1}\|\), the ordinary operator norm satisfies
\[
          \|Y_{i+1}^n f_i\|
           \le K^2 \|f_i\|\,\lambda^{-3n^2}
                      \min(|z|,|z|^{-1})^{2n}\qquad(n\ge1).         \tag{6}
\]
Finally \((1-zQ)^{-1}\) cannot belong to \(\ell^1(\Lambda)\) at any nonzero \(z\).
In particular for \(u\in\mathbb C\Gamma\) the inverse of \(B_z\) cannot be absolutely summable.
No projection obstruction in the reduced algebra is assumed to hold for all torsion-free groups.

## Argument

### Rotation and descent to the group

Use [C1987 (7)](Yin_C_A1987_v1.md#applying-the-six-tests-to-the-periods), with the six lattice vectors \(v_i\) there.
For \(d=6\log\lambda\) one has \(Y_i=W_{v_i}\), and conjugation by \(g_i\) acts by \(a_i=R^i\alpha R^{-3-i}\).
The transformation of \(\mathbb Z^2\) specified by \(q\mapsto pq,\ p\mapsto q^{-1}\) takes \(g_i\) to \(g_{i+1}\) and has order six.
Since \(R a_i R^{-1}=a_{i+1}\), this transformation and \(R\) on the base define an automorphism \(\rho\) of \(\Lambda\) with \(\rho(Y_i)=Y_{i+1}\).
It preserves trace, affiliated algebra operations and the reduced algebra.

By [C1988 (1)–(2)](Yin_C_A1988_v1.md#the-dichotomy), the hypothesis for \(Q\) gives the resolvent property at every parameter in question for \(Q\), hence for all six letters.
The idempotents \(E_i\) exist and satisfy
\[
                   \rho(E_i)=E_{i+1},\qquad E_{i+3}=1-E_i .
\]
They commute with one another and with every monomial by [the simultaneous assertion there](Yin_C_A1988_v1.md#simultaneous-directions).
The trace of each range projection is the same by rotation.
Since two complementary idempotents have range dimensions adding to one, each gives \(1/2\), proving the Brown probability assertion.

Each character of \(\mathbb Z^2\) acts by multiplying group elements of \(\Lambda\) by the character of their image in the quotient.
This preserves the trace and operations, as seen by conjugation by the diagonal unitary multiplying basis vectors by the same phases.
It scales \(Y_i\) by a nonzero scalar and hence fixes \(E_i\) by C1988.
A bounded element fixed by all these actions is supported on \(\Gamma\), since each other coefficient is multiplied by a nontrivial phase for some character.
It belongs to the subgroup von Neumann algebra by the trace-preserving subgroup expectation.
For an affiliated element apply the bounded assertion to its polar part and the spectral truncations of its modulus.
This proves descent to \(U_\Gamma\) and identifies \(\rho\) on these elements with \(R\).

Take the eight products given by choosing \(E_i\) or \(E_{i+3}\) once for each \(i=0,1,2\).
They kill one another and sum to the identity.
The products with indices \(0,2,4\) and \(1,3,5\) are zero since the corresponding triples of lattice vectors sum to zero, excluded by C1988.
The six other products are the \(f_i\).
Their range projections need not sum to the identity as operators, but the dimensions add to one by the direct module decomposition.
Rotation makes these dimensions equal, proving (2).

### Consecutive directions and the logarithm

The range of \(f_i\) is invariant under every monomial and its inverse.
On that range \(Y_i,Y_{i+2}\) both belong to the corner logarithmic ring with Brown probability \(\delta_0\) by C1988.
Since \(v_i+v_{i+2}=v_{i+1}\) and \(\det(v_i,v_{i+2})=-1\), the multiplication law of [C1962](Yin_C_A1962_v1.md#oriented-products) gives
\[
              Y_i^n Y_{i+2}^n=\lambda^{3n^2}Y_{i+1}^n .             \tag{7}
\]
On that corner the powers of each factor times \(e^{Cn/2}\) tend to zero in measure, by the root law of [C1505](Yin_C_A1505_v1.md#statement).
Indeed for a fixed positive threshold the corresponding \(n\)-th root threshold tends to \(e^{-C/2}>0\).
Continuity of multiplication in measure now proves the claimed limit for the middle direction.
The restricted low space at \(a_n\) therefore has trace tending to \(1/6\) in the original trace.
It meets the full strictly higher spectral space only at zero, so the first inequality in (3) follows by projection as in [C1988](Yin_C_A1988_v1.md#algebraic-splitting-and-limits).
Use \(Y_{j+3}=Y_j^{-1}\) and polar decomposition for the second.

For the pencil, \(qR^3(u)=\alpha(u)q\) since \(a_0=\alpha R^{-3}\).
Thus \(Q=u^{-1}\alpha(u)q\) and \(B_z=u(1-zQ)\).
The affiliated unit assertion follows from C1988 without (1).
The row in [the left fraction test](Yin_C_A1988_v1.md#pencils-over-the-logarithmic-ring) is \([u\ \alpha(u)q]\) and its Gram on the output is \(uu^*+\alpha(uu^*)\).
The inverse of its positive square root has the same singular law in the subgroup and over \(\Lambda\) by right coset decomposition.
Thus the row condition is exactly (4).
The pencil dichotomy and slope \(1/2\) now follow from C1988.

### An average of bounded inverses

Suppose \(F=(1-zQ)^{-1}\in C_r^*(\Lambda)\) for one nonzero \(z\).
This holds for the indicated bounded inverse of the group-ring pencil, since \(F=B_z^{-1}u\) and a boundedly invertible element of a unital reduced algebra has its inverse there by continuous calculus of its Gram.
Rotate by \(\rho\) and then by the characters already used above.
As \(g_i\) is primitive in the lattice, all phases occur.
For each \(i\) the function
\[
             F_i(\zeta)=(1-\zeta zY_i)^{-1},\qquad |\zeta|=1
\]
is norm continuous in the reduced algebra with common norm \(K\).
In fact the character action is norm continuous on finite sums of group elements, hence on the reduced algebra by isometry, and one may use a circle of characters sending \(g_i\) to \(\zeta\).

For every \(N\ge1\),
\[
         \frac1N\sum_{\zeta^N=1}F_i(\zeta)
                         =(1-z^N Y_i^N)^{-1}
\]
by the geometric sum identity in the affiliated algebra.
The left side tends in norm to the circular average, and the right side tends in measure to \(E_i\) by C1988.
Thus the average is \(E_i\), which belongs to \(C_r^*(\Gamma)\) since the subgroup expectation retains just the terms on \(\Gamma\) and is norm contractive on the reduced algebra.
For example this expectation is compression to the subgroup Hilbert space, and the image of the group ring is the subgroup ring.
This proves the assertion also for \(f_i\).

For each fixed \(n\ge1\), multiply the same average by \((zY_i)^n\) on the left.
At \(N>n\), using
\[
     (zY_i)^n F_i(\zeta)
       =\zeta^{-n}\left(F_i(\zeta)-\sum_{j=0}^{n-1}\zeta^j(zY_i)^j\right)
\]
kills the polynomial terms on averaging.
Passing to the limit in measure on the left and in norm on the right gives
\[
                \|(zY_i)^n E_i\|\le K .
\]
For \(Y_{i+3}=Y_i^{-1}\) one also has
\[
          (1-z^{-1}Y_i)^{-1}=1-(1-z Y_{i+3})^{-1}.
\]
Thus the same formula at \(z^{-1}\) has Fourier coefficients of orders \(n\ge1\) bounded by \(K\), since the constant one has zero coefficient and inversion of the circle interchanges the signs of the orders.
Equivalently apply the preceding averaging proof to \(z^{-1}\), using the identity with phase \(\zeta^{-1}\) on \(Y_{i+3}\).
Multiply the bounds for \(i,i+2\) and use (7) on \(f_i\), noting that the idempotents commute with the monomials.
This proves (6).

Set \(H=\sum_i f_i^* f_i\) in \(C_r^*(\Gamma)\).
Since \(\sum_i f_i=1\), Cauchy–Schwarz gives \(H\ge I/6\).
The algebraic identities (2) give \(H f_i=f_i^* H\), and \(R(H)=H\).
Thus \(H^{1/2} f_i H^{-1/2}\) are selfadjoint idempotents with pairwise zero products.
Their trace dimensions stay \(1/6\) since the invertible change of coordinates maps the range modules isomorphically.

Finally if \(F\) were in \(\ell^1(\Lambda)\), the same character averages would converge in that norm, by approximation by finite sums and isometry.
Thus \(E_0\in\ell^1(\Gamma)\).
The augmentation, summing all coefficients, is a unital homomorphism on this algebra by absolute convergence, invariant under \(R\).
It would take \(E_0\) to zero or one but also take \(E_0\) and \(1-E_0=R^3(E_0)\) to the same number.
This contradiction proves the assertion, including the consequence for \(B_z^{-1}\) by multiplication by \(u\).

## Current assessment

[Selected decision](#decision-reviewed-six-summands)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T18:34 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Order-six lift, Brown probabilities, six invariant ranges on the original group, quadratic power tails, pencil dichotomy, norm and summability assertions. |
| argument | [Argument](#argument) | The entire proof of (1)–(7), including rotation, all descents, sector power bounds, row test and circle averages. |
| dependency | [C1960](Yin_C_A1960_v1.md#decision-reviewed-sixth-power) | Torsion-free semidirect product and its two commuting actions giving the scalar commutation pair. |
| dependency | [C1987](Yin_C_A1987_v1.md#decision-reviewed-adjacent-columns) | Identification of the six monomials, their inverses and their actions on the base. |
| dependency | [C1988](Yin_C_A1988_v1.md#decision-reviewed-dilation-resolvents) | Logarithmic resolvent dichotomy, idempotent limits, left fraction test and restrictions on signed products. |
| dependency | [C1962](Yin_C_A1962_v1.md#decision-reviewed-log-area) | Normalized monomial law and its direction of multiplication. |
| dependency | [C1505](Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Convergence of the singular laws of the roots of powers on logarithmic corners and the associated measure limit. |

### Decision reviewed-six-summands

| Field | Value |
| --- | --- |
| date | 2026-12-26T18:42 |
| status | proved |
| reason | I accept the proof under the stated period and resolvent assumptions. The six idempotents are the nonzero joint products of these complementary pairs. There is no assertion of irreducibility, existence of a periodic numerator or a bounded inverse. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Order-six lift, Brown probabilities, six invariant ranges on the original group, quadratic power tails, pencil dichotomy, norm and summability assertions. |
| argument | [Argument](#argument) | The entire proof of (1)–(7), including rotation, all descents, sector power bounds, row test and circle averages. |
| dependency | [C1960](Yin_C_A1960_v1.md#decision-reviewed-sixth-power) | Torsion-free semidirect product and its two commuting actions giving the scalar commutation pair. |
| dependency | [C1987](Yin_C_A1987_v1.md#decision-reviewed-adjacent-columns) | Identification of the six monomials, their inverses and their actions on the base. |
| dependency | [C1988](Yin_C_A1988_v1.md#decision-reviewed-dilation-resolvents) | Logarithmic resolvent dichotomy, idempotent limits, left fraction test and restrictions on signed products. |
| dependency | [C1962](Yin_C_A1962_v1.md#decision-reviewed-log-area) | Normalized monomial law and its direction of multiplication. |
| dependency | [C1505](Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Convergence of the singular laws of the roots of powers on logarithmic corners and the associated measure limit. |
| review | [R1957](../audits/reviews/Yin_R_A1957_v1.md#finding) | Independent review of the entire result, including the two restrictions of powers, descent to the original group, the pencil and the norm estimates, with the five selected inputs. |
