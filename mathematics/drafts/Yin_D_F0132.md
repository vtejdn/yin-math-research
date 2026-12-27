---
author: Yin
---

# Complementary variance tables beyond the row bound

<a id="scope"></a>
## Working question

For [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) take the homogeneous six-square polynomial with three coefficients one and three coefficients \(-b\), \(b>0\).
Use the [variance table reduction](../claims/Yin_C_F0843_v1.md#statement).
This is a working calculation for Yin of 27 December 2026 UTC, without independent review.
It tests the case in which all three positive letters have the same missing table \(D\) and all three negative letters have missing table \(J-D\).
Here \(J\) is the all-ones table.
In particular sharing the entries of a variance table does not mean sharing the input random variables.

Let \(p=E D,\ q=1-p,\ d=D\mathbf1\), where \(E\) averages over independent uniform sites and \(D\) acts by averaging against a row.
Assume the first two moments match in the limit.
As in the [tree calculation](../claims/Yin_C_F0837_v1.md#moments), use scalar limits after extraction in the following formulas.
The first moment forces \(p=bq\), so \(0<p<1\).
By interchanging signs and scaling take \(p\le1/2\).
Put
\[
  x=d-p,\quad X=E x^2,\quad C=E x^3,\quad K=E_i x(i)(Dx)(i),
                 \quad u=pq,\quad R=u-2X .
\]
Then the second moment difference about the common mean is
\[
        3(2p-p^2-X)+3b^2(2q-q^2-X)-9X/q^2 .
\]
Indeed \(T=3(d-b(1-d))=3x/q\) is the loss of the site mean.
Consequently
\[
                    X=\frac{u(1-u)}{2-u},\qquad R=\frac{u^2}{2-u}.      \tag{1}
\]
The [degree bound (1)](../claims/Yin_C_F0839_v1.md#degrees) gives \(X\le q^{3/2}-q^2\) since \(p\le1/2\).
After division by \(pq\) this requires \(1-pq\le\sqrt q\).

<a id="third"></a>
## Third moment test

Let \(\Delta_3\) denote the full minus tested third moment about the common mean.
The following reduction keeps just two third-order quantities.
\[
 \frac{q^3\Delta_3}{3X}
           =(10-3u)\frac C X+9(1-2u)\frac K X
                                      -6(1-2p)(1-2u).                \tag{2}
\]
To check it, the two retained degree functions are \(q-x,\ p+x\).
The variance contribution at a site from the three letters of each sign together is
\[
     3\big((J-D)(q-x)+b^2D(p+x)\big)
      =3\big(q(q-x)+b^2p(p+x)+(1+b^2)Dx\big).
\]
Here and below constants inside a table action denote constant vectors.
Thus in the tested centered third moment the term from three mean differences is \(-27 C/q^3\).
The term with one mean difference and two random factors is
\(-27[(-q+b^2p)X+(1+b^2)K]/q\).
The other term is \(3 E((q-x)^3-b^3(p+x)^3)\), by [the cubic tree identity](../claims/Yin_C_F0837_v1.md#balances).
Subtracting the sum from \(3(1-b^3)\) gives the coefficients of \(C,K\) in (2).
The remaining expression there is
\[
   \frac{(q^3-p^3)(1-q^3-p^3)}{X}-9(q^3-p^3)-3(q^4-p^4)
                          =-6(1-2p)(1-2u)
\]
by (1).

Two bounds follow directly from the pairs of sites.
First \(E_{il}D(i,l)d(i)d(l)\le p^2\) by nonnegativity and \(D\le1\) entrywise.
Subtracting the constant and linear terms gives \(K\le pR\).
Second apply the squared mean inequality to \(x(i)+x(l)\) with pair density \(D(i,l)/p\).
Its mean is \(2X/p\) and second moment \(2(pX+C+K)/p\).
Thus \(C+K\ge 2X^2/p-pX\).
The coefficient of \(K\) after using this bound for \(C\) in (2) is negative.
We obtain
\[
 \frac{q^3\Delta_3}{3X}
    \ \ge\ (4+9u)(1-2p)
              -(10-3u)\frac{qu}{2-u}-(1+15u)\frac{pu}{1-u}.           \tag{3}
\]
For \(0<p\le3/8\) this is positive.
Indeed the first term has derivative \(1-54p(1-p)\) and is at least \(391/256\) at the smaller of the two endpoint values on \([0,3/8]\).
The subtracted terms are at most \(160/189\) and \(19/32\) by \(pq^2\le4/27,\ pq\le1/4,\ p\le3/8\).
Their sum is smaller than \(391/256\).

<a id="next"></a>
## Scope and next comparison

This includes \(p=9/25\) and \(b=9/16\) of the [two-class interpolation](../claims/Yin_C_F0849_v1.md#example).
Thus the working calculation indicates why the exact match through two moments in that example fails at the third.
It does not prove a converse for arbitrary tables of the six letters.

For the complementary case the other range is \(3/8<p\le1/2\) with \(1-pq\le\sqrt q\), after the possible exchange of signs.
In (3) the crude upper bound \(K\le pR\) loses exactly \(E_{il}(1-D(i,l))d(i)d(l)\).
It can be improved by at least \(E_i d(i)(p-d(i))_+\), since \(E_l D(i,l)d(l)\le d(i)\).
The following attempt uses the near maximality of the second moment in this range.
Keep the original table question open outside this family.

<a id="cubic"></a>
## A proposed bound for the rest of the complementary case

Assume \(3/8\le p\le1/2\) and (1).
The degree condition \(1-u\le\sqrt q\) forces \(\sqrt q>3/4\).
Indeed \(1-r^2+r^4-r=(r-1)(r^3+r^2-1)\) with \(r=\sqrt q<1\), and the second factor is increasing and negative at \(3/4\).
In particular \(p<7/16\).

The proposed improvement uses the objective \(E\phi(d)\) at \(\phi(z)=10z^2-z^3\).
Its maximum bound at density \(p\) is the larger of the values at the star and the clique.
Here are the changes in the [diagram argument](../claims/Yin_C_F0839_v1.md#rectangle).
The graph approximation, nesting and first reduction to a rectangle apply because \(\phi\) is strictly convex and \(\phi'\) concave.
In (4) there, keep area \(a\), clique fraction \(c\) and variable height \(w\).
The second derivative of that objective is
\[
                        a^2(20-6c-6a/w)/w^3-2a.
\]
It decreases on the allowed interval, since \(a/w\le1-c\).
If it is nonnegative at \(w=c\), convexity suffices.
Otherwise for positive area \(k=a/c<c^2/7\) by evaluating the second derivative at \(c\).
The first derivative there is
\(k[c(10-2c)-(10-3c)k+2k^2]>0\).
Concavity of the first derivative then again bounds the objective by the larger endpoint value.
The case of zero area is immediate.

For the full height diagram, write \(U_i\) for the value of the objective \(z^i\) at density \(p\).
Differentiating (5) there gives
\[
  U_2'=\frac{p-c^2}{4c^2}(3c^2-p),\qquad
  U_3'=\frac{p-c^2}{4c^2}(6c^3-pc-p^2/c).
\]
In \(10U_2'-U_3'\) the factor after removing \((p-c^2)/(4c^2)\) is increasing, since its derivative \(60c-18c^2+p-p^2/c^2\) is positive for \(c\ge1-\sqrt{1-p}>1/5\) and \(p/c\le2\).
Thus the maximum is at an endpoint.
The complementary full height problem for the full width diagram uses \(\phi(1-z)=9-17z+7z^2+z^3\) at density \(q\).
The linear and constant terms are fixed.
The corresponding derivative factor has derivative \(42c+18c^2-q+q^2/c^2>0\), since the complementary clique fraction is at least \(1-\sqrt p>1/5\).
This gives the proposed bound for either diagram.

Let \(X_e,C_e\) be the variance and third centered moment at the endpoint with the larger value of the objective for \(\phi\).
Then
\[
                 \frac C X\ge\frac{C_e}X-(10-3p)(X_e/X-1).
\]
For the star put \(r=\sqrt q\).
We have
\[
    C_e/X_e=2q-r\ge3/8,\qquad
    X_e/X-1=\frac{r-1+u}{(1+r)(1-u)}\in[0,1/50].
\]
Indeed \(r-1+u\) decreases with \(p\) here and is less than \(13/500\) at \(3/8\).
The denominator is at least \(21/16\).
Thus \(C/X>3/20\).
For the clique use \(r=\sqrt p<2/3\).
Then \(C_e/X_e=r-2p\ge-1/4\), and \(1-X_e/X=(1-r-u)/((1+r)(1-u))\ge1/20\), giving the same strict bound since \(10-3p>8\).

Finally use \(C+K\ge 2X^2/p-pX\) directly in (2).
It gives
\[
  \frac{q^3\Delta_3}{3X}
      \ge (1+15u) C/X + (1-2u)\left(3(1-2p)-9qu/(2-u)\right)>0 .
\]
Indeed \(15/64\le u\le1/4,\ 1-2p>1/8,\ q\le5/8\).
This working extension would exclude the entire complementary family by the first three moments.
It still needs independent verification of the extremal comparison, the constants and the passage to the arrays before use as a fixed result.
