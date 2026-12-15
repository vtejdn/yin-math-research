---
author: Yin
---

# Two classes of external row changes on a successful central cube

<a id="statement"></a>
## Linear row tests from products of two responses

Use a sequence indexed by \(n\), allowing a subsequence tending to infinity.
Use the open unit disk with variable \(z\) and its concentric subdisk \(D_*\) of radius \(1/4\).
Fix \(a>0\) and a positive integer \(m\).
Use homogeneous variables \(x=(x_0,\ldots,x_m)\) with corners
\[
                  x_0=1,\qquad x_1,\ldots,x_m\in\{0,1\}.
\]
In a fixed family at each size consider the matrices
\[
           M_Y(x)=\begin{pmatrix} A&b(x)\\ c(x)&Y\end{pmatrix},
\]
of size \(n\), with holomorphic entries.
Here \(b,c\) are homogeneous linear in \(x\), with the same coefficients for every member, and \(A\) is a common scalar independent of \(x\).
All differences in \(Y\) are supported on the row and column of one fixed index \(i\) of the lower block and have zero diagonal.
For each ordered pair write \(Y'=Y+e_i u+v e_i^{\mathsf T}\) with \(u_i=v_i=0\), a row \(u\) and a column \(v\).
The family is finite with no restriction on its size.

Take a common normalizing constant \(L>0\), allowed to depend on \(n\), and put
\[
       d=\det Y/L,\quad J=\operatorname{adj}(Y)/L,\quad H=Y^{-1},
       \qquad y(x)=-Hc(x),\quad w(x)=-b(x)H .
\]
Here \(w\) is a row.
The inverse expressions can be read as meromorphic identities.
Use subscripts \(0,\ldots,m\) on a parenthesized expression to denote its linear coefficients, so \((y_i)_r\) denotes the coefficient of \(x_r\) at site \(i\).

Suppose \(|d|,\|J\|\), the coefficient norms of \(b,c\) and the norms of \(u,v\) are bounded by \(e^{o(n)}\) throughout the unit disk, and
\[
 \begin{split}
        & |d(0)|,\quad |(d y_i)_0(0)|,\quad |(d w_i)_0(0)|
                                            \ \ge e^{-o(n)},\\
        & \sup_{z,\ {\rm corners}}\ |\det M_Y(x)|/L\le e^{-a n}.         \tag{1}
 \end{split}
\]
All asymptotic bounds are uniform in the indicated families.

There are \(\tau>0,\ \nu>0\) depending only on \(a\), independent of \(m\), with the following property for all sufficiently large \(n\).
Call a member usable at \(i\) if at \(z=0\) either
\[
 \begin{split}
      &|H_{ii}|\ge e^{-\tau n},\qquad\text{or}\\
      &|(y_i)_0(w_i)_r-(w_i)_0(y_i)_r|\ge e^{-\tau n}
                                     \quad\text{for at least 13 }
                                                r\in\{1,\ldots,m\}.      \tag{2}
 \end{split}
\]
The family can be partitioned into two classes, allowing an empty class.
For every usable \(Y\) and **every** \(Y'\) in the same class,
\[
     \sup_{D_*}
       \left| (d y_i)_0 (u\,d y)_r-(d y_i)_r (u\,d y)_0 \right|
                                    \le e^{-\nu n}                      \tag{3}
\]
except at at most 12 indices \(r\in\{1,\ldots,m\}\).
The exceptions may depend on the pair.
No lower bound is needed on the other member's test (2).
With a fixed ordering of the family the classes can be chosen measurably for Borel input data.

This is a deterministic part of the [central cube proposal](../ledger/Yin_L_F0080_v8.md#cube) in [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).
The central variables enter both a row and a column, with no proportionality assumption between their coefficients.

<a id="calculus"></a>
## Estimates on one fixed smaller disk

Use quotients with holomorphic numerator and denominator bounded above in modulus by \(e^{o(n)}\) on the unit disk and denominator at zero of modulus at least \(e^{-o(n)}\).
All expressions below use such representations, except for quantities with explicitly weaker lower tests which will be left as factors.
For such quotients say an estimate has exponent \(s>0\) if on a subset of relative area \(1-o(1)\) of \(D_*\) the modulus is at most \(e^{-s n+o(n)}\).
Use exponent zero for an upper bound \(e^{o(n)}\) there.
Intersecting any fixed number of these sets is permitted.
Only uniform bounds are used, and sets may depend on the finite collection of members under comparison.

A holomorphic \(f\) bounded by \(e^{o(n)}\) on the unit disk satisfies
\[
            \fint_{D_*} \log|f|
                          \ \ge\ 4\log\sup_{D_*}|f|-o(n).              \tag{4}
\]
Indeed the nonnegative deficit from a common upper bound \(o(n)\) on the log modulus has mean on \(D_*\) at most four times its value at any point there.
Use submean on the disk of radius \(1/2\) at that point, containing \(D_*\).
An identically zero function is treated separately in products.
In particular a denominator has modulus at least \(e^{-o(n)}\) on relative area \(1-o(1)\) by Markov, proving the exponent-zero bound.
For example take a threshold for the deficit equal to the square root of \(n\) times the square root of one plus its mean upper bound.

Sums and products of a fixed number of quotients can be taken by common denominators.
An exponent bound on a quotient gives that same exponent bound for its numerator on the good set.
If a product of \(k\) quotients has exponent \(s>0\), then at least one numerator has supremum at most \(e^{-s n/(8k)}\) on \(D_*\) for large \(n\).
Indeed the integral average of the summed log numerators is at most \(-s n+o(n)\), so apply (4).
In particular one factor has exponent \(s/(8k)\), and a holomorphic expression with exponent \(s\) has supremum at most \(e^{-s n/8}\) there.

We will use two elementary consequences.

1. If \(fg\) has exponent \(s>0\) and \(|f(0)|\ge e^{-\tau n+o(n)}\) with \(\tau<s/32\), then \(g\) has exponent \(s/16\).
   The denominator of \(f\) has a lower bound at zero, so its numerator cannot be the small factor.
2. If all coefficients of the product of two linear forms have exponent \(s\), with quotient coefficients as above, all coefficients of one form have exponent \(s/32\).
   To see this, write the coefficients as \(p_l,q_l\).
   Each \(p_l q_k\) satisfies a monic quadratic equation with the two roots \(p_l q_k,p_k q_l\), whose sum has exponent \(s\) and product has exponent \(2s\) by the diagonal bounds.
   The quadratic formula gives exponent \(s\) for every \(p_l q_k\), including the immediate diagonal case.
   Apply the two-factor test to each pair.
   Either every \(p_l\) has numerator bounded on \(D_*\) by \(e^{-s n/16}\), or some \(p_l\) fails that bound, forcing it for all \(q_k\).
   This proves the claimed weaker exponent, also with the indicated numerator criterion for choosing a form.

<a id="corners"></a>
## What a cube determines

Suppose a homogeneous quadratic form with quotient coefficients has symmetric matrix of rank at most four over the meromorphic functions and has exponent \(a\) at every corner.
The coefficient of \(x_0^2\) has exponent \(a\).
The coefficient of \(x_r x_s\) for distinct positive indices has exponent \(a\) by taking a mixed difference.
For positive \(r\), the sum of the two coefficients at \(x_0x_r\) and \(x_r^2\) has exponent \(a\) by a single difference.

In particular, on removing at most four positive indices, every remaining coefficient has exponent
\[
                                  b_0=a/100 .
\]
Indeed the determinant on any five positive indices vanishes identically.
Every term apart from the product of the diagonal entries has at least one factor of exponent \(a\).
So the product of those five diagonal entries has exponent \(a\).
At least one of their numerators has supremum at most \(e^{-an/40}\) by (4) and the product test.
There are at most four indices failing that numerator bound.
Use the single differences on the retained indices.
These arguments cost a fixed number of operations for each coefficient, independently of \(m\).

<a id="classes"></a>
## Matching the factors using one reference member

Write \(s=A-bHc\), so \(d s=\det M_Y/L\).
With prime denoting the other member, deleting external index \(i\) in the full matrix gives the common ratio
\[
                   d(s H_{ii}+y_i w_i)
                        =d'(s' H'_{ii}+y'_i w'_i).                    \tag{5}
\]
This is the block cofactor formula, also at \(s=0\) by polynomial continuation in \(A\).
At every corner both terms involving \(s,s'\) have exponent \(a\).
The difference of the two remaining products is homogeneous quadratic with rank at most four.
Hence outside at most four axes it has coefficient estimates of exponent \(b_0\).

Normalize by the coefficients at \(x_0\),
\[
            P=y_i/(y_i)_0,\qquad Q=w_i/(w_i)_0 ,
\]
and similarly \(P',Q'\).
Their coefficients and all reciprocals used for normalization have the required quotient representations by (1).
The bound for the coefficient at \(x_0^2\) shows that the scalars \(d(y_i)_0(w_i)_0\) and \(d'(y'_i)_0(w'_i)_0\) differ with exponent \(b_0\).
Both reciprocals have exponent zero.
Thus \(P'Q'-PQ\) has all coefficients of exponent \(b_0\) on the retained axes, including \(x_0\).
The coefficients at \(x_0 x_r\) give the same comparison of \(P'+Q'\) with \(P+Q\), since the four forms have coefficient one at \(x_0\).
It follows that
\[
                           (P'-P)(P'-Q)
\]
has all coefficients of exponent \(b_0\), by expanding and using those two comparisons.
Consequently \(P'\) agrees coefficientwise with \(P\) or with \(Q\) to exponent \(b_1=b_0/32\), after at most four deletions.
Correspondingly \(Q'\) agrees with the remaining form to that exponent.

Take the first member as a common reference for this comparison, and put each member into its indicated orientation class.
Use the reference orientation for the reference member.
On ties take the first permissible class.
This can use the fixed numerator thresholds in the product and diagonal tests, which are Borel by countable dense evaluation on the disk.
Thus for any two members of a class we have
\[
                        P'-P,\quad Q'-Q
             \quad\text{of coefficient exponent }b_1                   \tag{6}
\]
off at most eight positive axes, by comparison with the reference.
Throughout, selection based on thresholds is made separately at each size.
All subsequent estimates on those selections have uniform errors, since the upper bounds and the center lower bounds in (1) are uniform.

<a id="row"></a>
## Extracting the row test

For a pair in the same class define
\[
 \begin{split}
   A_1&=1+uH e_i,\quad B_1=1+e_i^{\mathsf T} H v,\quad
       D=H_{ii},\quad C_1=uH v,\quad
       \Delta=A_1 B_1-C_1D=d'/d,\\
   p&=u y,\qquad q=w v .
 \end{split}
\]
Inverting the rank-two change gives
\[
 \begin{split}
              \Delta y'_i &= A_1 y_i-D p,\\
              \Delta w'_i &= B_1 w_i-D q,\\
         \Delta(s'-s)&= B_1 w_i p-C_1 w_i y_i-D q p+A_1 q y_i.          \tag{7}
 \end{split}
\]
Indeed the middle two-by-two matrix in the inverse correction is the inverse of
\(\begin{pmatrix}A_1&C_1\\ D&B_1\end{pmatrix}\)
between \(H[e_i,v]\) and \(\binom{u}{e_i^{\mathsf T}}H\), with the latter denoting stacked rows.
These are the [central and external site identities](../ledger/Yin_L_F0080_v8.md#cube) for nonsymmetric changes.

Set \(\tau=b_1/100,\ \nu=b_1/1000\).
Restrict to the retained axes of (6) and substitute
\[
                     x_0=-\sum_{r>0}P_r x_r
\]
on them, killing \(y_i\).
Write a tilde for this substitution.
It uses only coefficients of exponent zero.
Then \(\widetilde y'_i\) and \(\widetilde w'_i-(w'_i)_0\widetilde Q\) have coefficient exponent \(b_1\) by (6).
If the first test in (2) holds, the first line of (7) gives that every coefficient of \(D\widetilde p\) has exponent \(b_1\).
The lower test at the center gives exponent \(b_1/16\) for each coefficient of \(\widetilde p\).

In the second case, the right side of the last line of (7) is a quadratic form through four linear forms \(y_i,w_i,p,q\), hence of symmetric rank at most four.
Its values at the corners have exponent \(a\) by (1) and the inverse bounds for \(d,d'\) on most of \(D_*\).
Apply the cube argument before substitution, dropping at most four additional positive axes.
After substitution it gives exponent \(b_0\) for the coefficients of
\[
                        \Delta\widetilde w'_i\widetilde p .
\]
Consequently \(\widetilde Q\widetilde p\) has coefficient exponent \(b_1\) by (6) and the reciprocal bounds for \(\Delta,(w'_i)_0\).
At least one of the 13 indices in (2) remains.
At that index the coefficient of \(\widetilde Q\) at zero spectral parameter has modulus at least \(e^{-\tau n-o(n)}\), by division by \((w_i)_0(y_i)_0\).
Thus its numerator cannot meet the bound \(e^{-b_1 n/16}\).
The two-linear-form test gives exponent \(b_1/32\) for the coefficients of \(\widetilde p\).

In both cases, multiplying \((\widetilde p)_r\) by \(d^2(y_i)_0\) gives exactly the holomorphic expression in (3).
It has exponent at least \(b_1/32\) on the good area, so (4) gives the required supremum bound.
This proves (3) with at most twelve deletions, with uniform rates even though the sets of good area for different comparisons need not coincide.

## Current assessment

[Selected decision](#decision-cube-reviewed)

## Assessment history

### Decision cube-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T20:20 |
| status | open |
| reason | The common cofactor compares two orientations of a product. Substitution in the rank-two inverse identities transfers these orientations to a linear test. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Row tests on a central cube](#statement) | Two classes with a bounded loss of axes and explicit exponential precision. |
| argument | [Holomorphic product tests](#calculus) | Full proof beginning with the area and numerator estimates. |
| support | [Binary corners](#corners) | Using the rank bound to recover all but four diagonal coefficients. |
| support | [Common reference](#classes) | Measurable selection between the two possible assignments of the factors. |
| support | [Linear constraint](#row) | Using either part of the test on the base configuration. |
| support | [Central cube proposal](../ledger/Yin_L_F0080_v8.md#cube) | Origin of the comparison. The algebra and estimates are proved here. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Planar singular loss under the affine hypotheses. |

### Decision cube-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T20:23 |
| status | proved |
| reason | The common cofactor compares the two product factors. Independent inspection confirms uniform orientation selection and the transfer to analytic row tests by substitution. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Row tests on a central cube](#statement) | Two classes with a bounded loss of axes and explicit exponential precision. |
| argument | [Holomorphic product tests](#calculus) | Full proof beginning with the area and numerator estimates. |
| support | [Binary corners](#corners) | Using the rank bound to recover all but four diagonal coefficients. |
| support | [Common reference](#classes) | Measurable selection between the two possible assignments of the factors. |
| support | [Linear constraint](#row) | Using either part of the test on the base configuration. |
| support | [Central cube proposal](../ledger/Yin_L_F0080_v8.md#cube) | Origin of the comparison. The algebra and estimates are proved here. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Planar singular loss under the affine hypotheses. |
| review | [Independent review](../audits/reviews/Yin_R_F0441_v1.md#finding) | All deterministic estimates, including the bounded number of lost axes for each ordered pair. |
