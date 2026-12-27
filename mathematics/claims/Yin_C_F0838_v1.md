---
author: Yin
---

# The Lindeberg converse with four arbitrary positive coefficients and one negative coefficient

<a id="statement"></a>
## Weighted square terms

For [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) retain the array hypotheses and every conclusion of the [five-square converse](Yin_C_F0837_v1.md#statement).
They all hold for
\[
            P(x)=\sum_{j=1}^4 a_j x_j^2-b x_5^2,\qquad
                        a_1,a_2,a_3,a_4,b>0 .
\]
In particular weak convergence of the means to the free law implies (L-off) on every letter regardless of the relative sizes of the five coefficients.
We prove this by keeping the variances discarded in two uses of Cauchy–Schwarz in the equal coefficient argument.
All of the following estimates concern the truncated arrays of that argument.

<a id="normalization"></a>
## Scaling by the variance lost on the positive side

Use the [tree calculation](Yin_C_F0837_v1.md#moments) for the unweighted variables \(X_j,Y_j\) with the present coefficients inserted in the combinations.
The band and truncation arguments there apply to any nonzero square coefficients, and boundedness of the fourth output moments after truncation uses just fixed coefficients.
Thus the first three moments after truncation have to agree in the limit with the free moments.
As there, pass to limits of scalar averages along a subsequence and denote all such limits without limit signs.
Let \(D_j^0\) be the original missing variance table of color \(j\) in that proof and \(p_j\) its pair mean.
The first moment says
\[
                       \sum_{j\le4}a_j p_j=b p_5=m .
\]
It suffices to exclude a positive \(m\).
In this case multiply the polynomial by the positive constant \(m/\sum_{j\le4}a_j^2p_j\), and use the new coefficients and the new common mean \(m\) throughout.
Then
\[
                 \sum_{j\le4}a_j^2 p_j=\sum_{j\le4}a_j p_j=m .         \tag{10}
\]
The scaling uses the limiting averages and is fixed on the chosen subsequence.

Use (2)–(9) of the equal coefficient argument, with the changes detailed below.
For \(j\le4\) put \(D_j=a_jD_j^0,\ d_j=D_j\mathbf1,\ m_j=E d_j=a_jp_j\).
Keep \(H=bD_5^0,\ f=H\mathbf1\).
Write
\[
             D=\sum_{j\le4}D_j,\quad S=D\mathbf1,\quad T=S-f .
\]
As in [the moment identities](Yin_C_F0837_v1.md#balances), put
\[
 \begin{split}
  r&=\sum_{j\le4} E d_j^2/m,\quad x=E f^2/m,\quad y=E S f/m,\quad
          w=E S^2/m,\quad V=E T^2/m,\\
  t&=x-m,\quad e=b+m-2x,\quad u=t+e .
 \end{split}
\]
Here \(E\) averages over uniform sites and \(E_{il}\) over two independent sites.
The second moment again gives
\(V=2-r+2b-x,\ w=2-r+2u+2y\), because the missing second moment on the positive squares apart from the site means is
\(\sum_{j\le4}(2a_j^2p_j-E d_j^2)=m(2-r)\).
The [two-endpoint estimates (4)–(6)](Yin_C_F0837_v1.md#pairs) hold without change.
Indeed only
\[
   \sum_{j\le4} E_{il}D_j(i,l)^2\le\sum_{j\le4}a_j^2p_j=m,\qquad
   E_{il}D(i,l)^2\le4m,\qquad\sum_{j\le4}m_j^2\le m^2
\]
are needed in those estimates on the positive tables, together with nonnegativity and symmetry.
The first bound uses \((D_j^0)^2\le D_j^0\) entrywise and the second uses the first by Cauchy–Schwarz.
In particular the same \(A,B,F,G,r_*,J\) will be used as in that proof, where \(G=4+m\).

<a id="covariance"></a>
## Accounting for the unequal coefficients

Use an auxiliary average \(E_*\) on triples \((j,i,l)\) with \(j\le4\), giving the pair \(i,l\) density \(D_j(i,l)/m\) against the uniform pair law and summing over \(j\).
Formally normalize by the actual total mass at each size and pass to limits, since that mass tends to \(m>0\) before division.
Under this average define
\[
           a=a_j,\qquad c=d_j(i),\qquad f_0=f(i),
           \qquad T_0=T(i),\qquad v_0=S(i)-3f(i)/2 .
\]
Then \(E_*a=1,\ E_*c=r,\ E_*f_0=y\).
Write
\[
           s=\operatorname{Var}_* a,\quad
           d=\operatorname{Cov}_*(a,c),\qquad Z=1+m-2r .
\]
Use the target mean \(\sum_{j\le4}a_j-b\) for the third moment and the same target-minus-limit sign and division by \(m\) as in (3).
The new \(\Delta\) equals the right side of (3) with the present weighted tables plus
\[
             3s-3d-3\operatorname{Cov}_*(a,T_0).                     \tag{11}
\]
Indeed in the positive terms with three equal random factors the contributions before division by \(m\) are
\[
         3\sum_{j\le4}a_j^3p_j-3\sum_{j\le4} a_j E d_j^2
                         +\sum_{j\le4} E d_j^3 .
\]
Their change relative to the expression in (3) is \(3m(s-d)\).
For the terms with one \(\operatorname{diag}(T)\), multiplication of the complementary table and row sum by the coefficient gives
\(a_j^2(1-p_j)-a_j d_j+D_j d_j\) in place of \(1-m_j-d_j+D_j d_j\).
Pairing with \(T\) removes all constants.
Thus the remaining change is \(-3m\operatorname{Cov}_*(a,T_0)\), proving (11).

In [the comparison of three-edge trees](Yin_C_F0837_v1.md#third) retain the three nonnegative remainders
\[
  \operatorname{Var}_* c,\qquad
  \tfrac34\operatorname{Var}_* f_0,\qquad
  2\operatorname{Var}_*\bar v,\qquad
              \bar v=\tfrac12(v_0+S(l)-3f(l)/2).                      \tag{12}
\]
For the positive cubic sum and the term \(3E S f^2/4\) these are exactly the first two losses after division by \(m\).
For (7) the difference after division is half the variance of the sum of the two values of \(v\), giving the last term.
The pair estimate (8) uses just the same \(D_j,d_j,D,H,f,T\) and (5), so no further change is needed.

The total of (11) and (12) is bounded below by
\[
                         -Z/2-\tfrac34 y(b-y).                       \tag{13}
\]
To prove this, first note that
\(\operatorname{Cov}_*(a,T_0)=\operatorname{Cov}_*(a,\bar v)+\operatorname{Cov}_*(a,f_0)/2\)
by symmetry of the two sites.
Cauchy–Schwarz and completion of a square give
\(2\operatorname{Var}_*\bar v-3\operatorname{Cov}_*(a,\bar v)\ge-9s/8\).
Also \(\operatorname{Var}_* c\ge 2d-s\) by nonnegativity of the variance of \(c-a\).
The orthogonal decomposition for each \(D_j\) gives
\[
 \begin{split}
     2(d+r)&=2\sum_{j\le4}a_j E d_j^2/m\\
            &\le\sum_{j\le4}(a_j^3p_j+a_jm_j^2)/m
             \le 1+s+m .
 \end{split}
\]
The last step uses \(\sum a_j m_j=m\) by (10), and \(m_j\le m\).
Thus \(d\le(s+Z)/2\).
After these three comparisons, the total is at least
\[
        -Z/2+\tfrac38 s+\tfrac34 Y-\tfrac32\sqrt{sY},
                    \qquad Y=\operatorname{Var}_* f_0 .
\]
The last three terms sum to at least \(-3Y/4\), and \(0\le f_0\le b\) gives \(Y\le y(b-y)\).
This proves (13).

<a id="positive"></a>
## The weighted lower bound

We can now use [the polynomial lower bound (9)](Yin_C_F0837_v1.md#positive) with the right side decreased by \(Z/2+3y(b-y)/4\).
The terms
\[
  (2t+e)^2+(1-2r+5m/4-2t+e)y+\tfrac54 y^2-\tfrac34 y(b-y)
\]
have sum at least \(-m^2/16\).
Indeed \(b=m+2t+e,\ 2r\le1+m\) give the lower bound \(4t^2-7ty/2+2y^2-my/2\).
Use \(4t^2-7ty/2+y^2\ge0\) and complete the remaining square in \(y\).

The terms linear in \(t,e\) in the first line of (9) still give at least \(G(t+e)\), and \(4eu\ge0\).
The same two completions of squares therefore cost at most \(49mFV/240\).
For \(P(r,m)-Z/2\), where \(P(r,m)\) denotes the polynomial in (9), the derivative in \(r\) on \(r\le r_*\) is at most \(-5/2\).
Consequently
\[
   P(r,m)-Z/2\ge P(r_*,m)-(1+m-2r_*)/2+\tfrac52(r_*-r).
\]
Since \(A\le8(r_*-r)/3,\ B\le F\), absorbing \(3\sqrt{m V A B}/4\) into this last linear term costs at most \(3mVF/20\).
By \((49/240+3/20)11/4<1,\ V+t\le11/4,\ mF\le J\), we have
\[
 \begin{split}
 \Delta&\ge P(r_*,m)-(1+m-2r_*)/2-m^2/16-J-\tfrac{11}{16}\sqrt J\\
       &=\tfrac{15}{16}-\tfrac5{32}m-\tfrac{49}{256}m^2
                                           -\tfrac{11}{16}\sqrt J\\
       &\ge\tfrac{11}{16}-\tfrac{37}{32}m+\tfrac{143}{256}m^2>0 .
 \end{split}
\]
Here \(J=2m-3m^2/2\), and \((11/16)\sqrt J\le(J+1/2)/2\) by completing a square.
The last quadratic has positive leading coefficient and negative discriminant.
This contradicts agreement of the third moments.
The normalization (10) was needed only on a subsequence with \(m>0\), so the argument excludes every positive limiting loss.
The [conclusion from the vanishing deficits](Yin_C_F0837_v1.md#positive) and the mode implications in the statement there apply to the original coefficients.

## Current assessment

[Selected decision](#decision-weighted-squares-reviewed)

## Assessment history

### Decision weighted-squares-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T22:22 |
| status | open |
| reason | Balancing the coefficients against the missing variance permits nonconstant weights. Three retained variances pay for the covariance terms. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Weighted terms](#statement) | Every positive quadruple, negative coefficient and active letter. |
| argument | [Normalization](#normalization) | Truncation, the common mass, scaling, and the unchanged second moment relations. |
| argument | [Covariance](#covariance) | Retain three variances and bound the cost of the new coefficient terms. |
| argument | [Positivity](#positive) | Revised scalar estimate and application to the original arrays. |
| support | [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Per-letter necessity. |
| dependency | [five-square converse](Yin_C_F0837_v1.md#statement) | Array conditions, all mode implications and permutations. |
| dependency | [tree calculation](Yin_C_F0837_v1.md#moments) | Truncation and the tree moments without weights. |
| dependency | [the moment identities](Yin_C_F0837_v1.md#balances) | The unweighted formulas for the common expansion. |
| dependency | [two-endpoint estimates (4)–(6)](Yin_C_F0837_v1.md#pairs) | Two-site decomposition and scalar estimates (4)–(6). |
| dependency | [the comparison of three-edge trees](Yin_C_F0837_v1.md#third) | Path terms and variances retained from (7)–(8). |
| dependency | [conclusion from the vanishing deficits](Yin_C_F0837_v1.md#positive) | The polynomial bound (9), square completions and vanishing deficit implication. |

### Decision weighted-squares-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T22:27 |
| status | proved |
| reason | The independent review verifies the scaling, the three retained variances and both covariance comparisons. The final bound is strictly positive uniformly in the normalized coefficients. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Weighted terms](#statement) | Every positive quadruple, negative coefficient and active letter. |
| argument | [Normalization](#normalization) | Truncation, the common mass, scaling, and the unchanged second moment relations. |
| argument | [Covariance](#covariance) | Retain three variances and bound the cost of the new coefficient terms. |
| argument | [Positivity](#positive) | Revised scalar estimate and application to the original arrays. |
| support | [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Per-letter necessity. |
| dependency | [five-square converse](Yin_C_F0837_v1.md#statement) | Array conditions, all mode implications and permutations. |
| dependency | [tree calculation](Yin_C_F0837_v1.md#moments) | Truncation and the tree moments without weights. |
| dependency | [the moment identities](Yin_C_F0837_v1.md#balances) | The unweighted formulas for the common expansion. |
| dependency | [two-endpoint estimates (4)–(6)](Yin_C_F0837_v1.md#pairs) | Two-site decomposition and scalar estimates (4)–(6). |
| dependency | [the comparison of three-edge trees](Yin_C_F0837_v1.md#third) | Path terms and variances retained from (7)–(8). |
| dependency | [conclusion from the vanishing deficits](Yin_C_F0837_v1.md#positive) | The polynomial bound (9), square completions and vanishing deficit implication. |
| review | [Independent review](../audits/reviews/Yin_R_F0842_v1.md#finding) | Independent review of the weighted five-square converse, including all transferred estimates and modes. |
