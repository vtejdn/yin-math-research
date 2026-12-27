---
author: Yin
---

# Four equal positive squares and an arbitrary negative square force the Lindeberg condition

<a id="statement"></a>
## A converse using the third moment

For [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) use the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) with centered strict upper entries of second absolute moment \(1/n\) in matrix units, any pseudovariances, and independent real diagonals satisfying (D-trunc).
Let
\[
           P(x)=x_1^2+x_2^2+x_3^2+x_4^2-bx_5^2,\qquad b>0 .
\]
Then weak convergence of the mean empirical probabilities of \(P(W)\) to the spectral law of \(P(s)\) for free standard semicirculars forces (L-off) on **all five** letters.
This holds for every fixed \(b\), including the coefficient in the [example matching two moments](Yin_C_F0823_v1.md#five).
The result extends to permutations of the letters and invertible complex affine changes of the output.

All the [weak and potential implications](Yin_C_F0537_v1.md#modes) hold here.
In particular (L-off) is equivalent to weak convergence in probability, almost sure weak convergence under any given coupling, or almost sure weak convergence under every coupling.
Under (D-trunc) these equivalences include local convergence of the centered logarithmic potentials in every finite \(L^q,\ q\ge1\), in the respective modes and in every positive finite moment of the disk norm errors.
The centering subtracts the respective unit disk averages.
With bounded average raw diagonal second moments the same is true of ordinary potentials.
Even with just (D-trunc), ordinary local \(L^1\) convergence in probability implies necessity.
These consequences follow by the cited argument once the mean converse is proved.

<a id="moments"></a>
## Three moments after truncation

Assume convergence of the means.
Use the [band argument](Yin_C_F0537_v1.md#tails) and [square term truncation](Yin_C_F0537_v1.md#squares), which precede any use of the coefficient condition there.
After removing the diagonals, truncating at a common \(\eta_n\downarrow0\) and centering, the inputs \(X_j\) give the same weak limit of the means.
Their strict upper entries are centered, bounded by \(2\eta_n\) and have variances at most \(1/n\).

Let \(E\) denote uniform site average, using independent uniform sites for pair averages, and \(\mathbb E\) expectation on entries.
For a real symmetric table \(D\) acting by \((Dv)(i)=E_l D(i,l)v(l)\), write \(\langle u,Dv\rangle=E_i u(i)(Dv)(i)\).
Use the same notation for the inner product of two vectors and the product average for the inner product of tables.
Write
\[
     D_j(i,l)=1-n\mathbb E|(X_j)_{il}|^2,\quad d_j=D_j\mathbf1,\quad
                       m_j=E d_j,\quad r_j=1-d_j .
\]
Here \(0\le D_j\le1\) entrywise including the diagonal.
Let \(S_j\) be the complementary table with entries \(1-D_j(i,l)\), so \(S_j\mathbf1=r_j\).

The first three moments of the weak limit agree with the limits of these moments after truncation.
Indeed the fourth moments of the mean probabilities after truncation are uniformly bounded.
For detail, expand any normalized expected trace word of length at most eight in the \(X_j\).
Classify by the equality pattern of the sites.
Every colored unordered edge must occur at least twice.
With \(v\) vertices and \(l\) such edges in a word of length \(h\) the contribution is bounded by
\[
                    n^{v-1-l}(2\eta_n)^{h-2l}.
\]
Connectivity gives \(v\le l+1\), so only trees with each edge used twice can contribute in the limit.
The two traversals have opposite directions, giving exactly the indicated variance, independently of pseudovariance.
One can sum the tree weights over all sites without distinctness at a cost \(O(1/n)\), since the scaled weights are at most one.
The same reasoning works with a fixed root site and no normalization factor, and with bounded diagonal factors inserted.
It gives the required fourth moment bound and hence uniform integrability up to order three.

Put \(Y_j=X_j^2-\operatorname{diag}(r_j)\), and let \(\operatorname{tr}_n\) be the normalized trace.
Then \(\mathbb E Y_j=0\) and
\[
 \begin{split}
       \mathbb E(Y_j^2)_{ii}&=(S_j r_j)(i)+o(1),\\
       \mathbb E\operatorname{tr}_n Y_j^3&= E r_j^3+o(1).              \tag{1}
 \end{split}
\]
Indeed the two rooted four-step trees give \(r_j(i)^2+(S_j r_j)(i)\) for the diagonal of \(\mathbb E X_j^4\), up to a uniform \(o(1)\).
The five rooted ordered three-edge trees, obtained by recording outward steps and returns of the walk, give two stars and three paths as unrooted trees.
By symmetry their averaged weights give \(2E r_j^3+3\langle r_j,S_jr_j\rangle\) for the normalized expected sixth trace moment up to \(o(1)\).
Subtracting \(3E r_j^3+3\langle r_j,S_jr_j\rangle\) and adding \(3E r_j^3-E r_j^3\) in the cyclic expansion gives (1).

In sums with index \(j\le4\) use the positive colors.
Set
\[
       D=\sum_{j\le4}D_j,\quad H=bD_5,\qquad
       S=D\mathbf1,\quad f=H\mathbf1,\quad T=S-f .
\]
Thus the output centered at the **target** mean \(4-b\) is
\(\sum_{j\le4}Y_j-bY_5-\operatorname{diag}(T)\).
The first three moments about this mean at the free tuple are \(0,4+b^2,4-b^3\) by freeness and the semicircular moments \(1,2,5\) of orders two, four and six.
Independence and centering kill all mixed terms with a single occurrence of any \(Y_j\).
In particular \(E T\to0\).
It suffices to rule out a subsequence on which \(E S\to m>0\), since then also \(E f\to m\), and vanishing of every \(m_j\) forces (L-off) by the variance removed at truncation.

Pass to further subsequences so that all bounded scalar averages below converge.
In the rest of the proof we write identities and inequalities between their limits, omitting limit signs.
All averages, kernels and orthogonal decompositions are computed at the finite sizes first.
For instance centering \(S\) or \(f\) uses its exact mean before taking the limit.
No limiting site space is assumed.

<a id="balances"></a>
## The second and third moment identities

Use the following normalized moments and differences.
\[
 \begin{split}
       r&=m^{-1}\sum_{j\le4}E d_j^2,\quad
       x=m^{-1} E f^2,\quad y=m^{-1} E S f,\\
       w&=m^{-1}E S^2,\qquad V=m^{-1} E T^2,\qquad
          t=x-m,\quad e=b+m-2x,\quad u=t+e=b-x .
 \end{split}
\]
The variables \(t,e\) are nonnegative by variance and by the pair decomposition below.
The first line of (1), averaged over sites, gives \(E r_j^2\) by symmetry of \(S_j\).
Hence matching the centered second moment gives
\[
  V=2-r+2b-x=2-r+m+3t+2e,\qquad
  w=V+2y-x=2-r+2u+2y .                                                 \tag{2}
\]
Let \(\Delta\) be the free third moment about \(4-b\) minus the limiting third moment about \(4-b\) after truncation, divided by \(m\).
We must have \(\Delta=0\).
With
\[
          L=\sum_{j\le4}\langle T,D_j d_j\rangle+\langle T,H f\rangle
\]
the same expansion gives
\[
\begin{split}
 \Delta={}&\frac{E T^3+\sum_{j\le4} E d_j^3-E f^3+3L}{m}\\
           &-3(1+b)^2+3(1+b)(2x-y).                                  \tag{3}
\end{split}
\]
Indeed \(S_j r_j=1-m_j-d_j+D_j d_j\).
The terms with one \(\operatorname{diag}(T)\) in the difference therefore contribute
\(3L/m-3[V+(1+b)(y-x)]\), using \(S+bf=T+(1+b)f\).
The terms with three equal random factors give
\(3-3r-3b^2+3bx+(\sum_{j\le4} E d_j^3-E f^3)/m\).
Substitution of (2) yields (3).

<a id="pairs"></a>
## Restrictions from the two ends of an edge

For a symmetric table \(K\), write \(k=K\mathbf1\) and
\[
                 R_K(i,l)=K(i,l)-k(i)-k(l)+E k .
\]
This remainder has both averages zero.
It is orthogonal to the functions of either site alone, giving
\(\|R_K\|_2^2=E_{il}K(i,l)^2-2E k^2+(E k)^2\).
Use the same [orthogonal decomposition](Yin_C_F0823_v1.md#argument) first on \(D_j\), then on \(H\) and \(D\).
In particular
\[
       2r\le 1+m,\quad
       \|R_H\|_2^2\le me,\qquad
       \|R_D\|_2^2\le mF,\qquad F=4+m-2w .
\]
Here \(\sum_{j\le4}m_j^2\le m^2\), \(H^2\le bH,\ D^2\le4D\) entrywise.
Moreover \(E_{il}D(i,l)H(i,l)=2my-m^2+\langle R_D,R_H\rangle\ge0\), so
\[
                          m-2y\le\sqrt{eF}.                           \tag{4}
\]

Set
\[
     A=4-4r-w+m,\quad B=4r-w,\quad A+B=F,\qquad
     Q_j=D_j-D/4,\quad q_j=d_j-S/4\quad (j\le4).
\]
We have
\[
   \sum_{j\le4} E q_j^2=mB/4,\qquad
   \sum_{j\le4} E_{il}(Q_j(i,l)-q_j(l))^2\le mA/4 .                    \tag{5}
\]
For the second inequality, summing \(\|Q_j\|_2^2\) gives at most \(m-\|D\|_2^2/4\), and \(\|D\|_2^2\ge2mw-m^2\).
Subtract the first identity of (5), since \(q_j(l)\) is the average over the first site.
Thus \(A,B,F\ge0\).

It is useful to collect sharper bounds with
\[
                  r_*=3/4-m/16,\qquad J=2m-3m^2/2 .
\]
We claim
\[
 \begin{gathered}
   0<m\le4/3,\quad r\le r_*,\quad 0\le A\le\tfrac83(r_*-r),\\
              mF\le J\le2/3,\qquad V+t\le 11/4 .                     \tag{6}
 \end{gathered}
\]
Indeed (2) and (4) give \(F=2r+m-4u-4y\le2r-m-4u+2\sqrt{eF}\), so
\[
                (\sqrt F-\sqrt e)^2\le2r-m-4t-3e=:K .
\]
In particular \(F\le(\sqrt e+\sqrt K)^2\le(4/3)(K+3e)\le(4/3)(2r-m)\).
Also
\[
      A=2-3r+m-2u-2y
           \le2-3r-2t-e+\sqrt{eK}
           \le2-3r-2t+(2r-m-4t)/6 .
\]
The last step uses \(2\sqrt{eK}\le3e+K/3\).
This gives the bound on \(A\) and hence \(r\le r_*\).
Then \(m\le2r\) gives \(m\le4/3\), and the bound on \(F\) gives \(mF\le J\).
Finally \(m+4t+3e\le2r\) gives \(V+t\le2+r\le11/4\).

<a id="third"></a>
## Comparing the three-edge paths and stars

Use \(v=S-3f/2\), so \(Ev=-m/2\).
Expanding the cube and applying Cauchy–Schwarz with weights \(S\) gives
\[
      E T^3=E S v^2+\tfrac34 E S f^2-E f^3
                      \ge E S v^2+\tfrac34 m y^2-E f^3 .
\]
Under the probability on pairs with density \(D(i,l)/m\), the mean of \(v(i)+v(l)\) is \(2(w-3y/2)\).
Its second moment gives
\[
                 E S v^2\ge2m(w-3y/2)^2-\langle v,Dv\rangle .          \tag{7}
\]
Also \(\sum_{j\le4}E d_j^3\ge m r^2\) by Cauchy–Schwarz with weights \(d_j\), and \(E f^3\le bmx\).

We now bound the term that contains all the remaining pair averages.
In the notation of (3) it satisfies
\[
 \begin{split}
 \frac{3L-\langle v,Dv\rangle}{m}\ \ge{}&
    m(w-3y/2)+m^2/4+\tfrac34 m(w-y)+3m(y-x)\\
 &-\frac{\sqrt{mF}}4(V+t+7\sqrt{Vt})
             -\frac34\sqrt{m V A B}-3\sqrt{m V e t}.                  \tag{8}
 \end{split}
\]
To see this, expand
\(\sum_{j\le4}D_j d_j=D S/4+\sum_{j\le4} Q_j q_j\).
The last sum paired with \(T\) uses only \(Q_j(i,l)-q_j(l)\) since \(E T=0\).
Its absolute contribution before the factor \(3/m\) is bounded by
\(\sqrt{mA/4}\sqrt{mV\cdot mB/4}\) by (5), using the product measure on the two sites.
Writing \(f'=f-m\), the term \(\langle T,H f\rangle\) is
\[
                  m^2(y-x)+\langle T,R_H f'\rangle ,
\]
where the remainder is at most \(\sqrt{mV\cdot me\cdot mt}\) in absolute value.

The part left is \(\tfrac34\langle T,D S\rangle-\langle v,Dv\rangle\).
Substituting \(D(i,l)=S(i)+S(l)-m+R_D(i,l)\), the terms without \(R_D\) give
\(\tfrac34 m^2(w-y)+m^2(w-3y/2)+m^3/4\).
The terms with \(R_D\) are
\[
        -\tfrac14\langle T,R_D T\rangle
         +\tfrac74\langle T,R_D f'\rangle
         -\tfrac14\langle f',R_D f'\rangle .
\]
Here \(S-m=T+f'\) and \(v-Ev=T-f'/2\), and \(R_D\) is symmetric with zero row averages.
Their absolute sum is bounded by \(\sqrt{mF}\,m(V+7\sqrt{Vt}+t)/4\).
This proves (8).

<a id="positive"></a>
## A strictly positive third moment difference

Inserting (7) and (8) in (3) gives
\[
 \begin{split}
 \Delta\ge{}&P(r,m)+m(t+2e)+(2t+e)^2+(10-8r-m/2)u+4eu\\
     &+(1-2r+5m/4-2t+e)y+\tfrac54 y^2\\
     &-\tfrac14\sqrt{mF}(V+t+7\sqrt{Vt})
                  -\tfrac34\sqrt{m V A B}-3\sqrt{m V e t},             \tag{9}\\
 P(r,m)={}&5-8r+3r^2+\tfrac74 m(2-r-m).
 \end{split}
\]
For explicit verification the polynomial part before collecting is
\[
   2(w-3y/2)^2+\tfrac34 y^2+r^2-2bx-3(1+b)^2
    +3(1+b)(2x-y)+m(w-3y/2)+m^2/4+\tfrac34m(w-y)+3m(y-x).
\]
Use \(x=m+t,\ b=m+2t+e,\ w=2-r+2u+2y,\ u=t+e\) to obtain (9).

We have \(1-2r+5m/4\ge m/4\).
Thus the square \((2t+e)^2\) and the displayed terms with \(y\) together are nonnegative, by \(4t^2-2ty+5y^2/4\ge0\).
The two linear terms in \(t,e\) outside these squares, namely \(m(t+2e)+(10-8r-m/2)u\), are at least
\(G(t+e)\) with \(G=4+m\) by (6).
Completing a square gives
\[
 G(t+e)-3\sqrt{m V e t}
 \ \ge\ \left(G-\frac{9mV}{4G}\right)t\ \ge\ \tfrac{15}4 t .
\]
For the last step use \(V\le11/4\) and
\((4+m)(m+1/4)-99m/16=m^2-31m/16+1>0\).
Consequently the term \(-7\sqrt{mF Vt}/4\) together with this lower bound costs at most \(49mFV/240\) by completing another square.

Finally
\[
 P(r,m)\ge P(r_*,m)+\tfrac72(r_*-r),\qquad
 \tfrac34\sqrt{m V A B}
           \le\tfrac34\sqrt{\tfrac83 m V F(r_*-r)} .
\]
The first bound uses the derivative in \(r\) on \(r\le r_*\), and the second uses (6) and \(B\le F\).
Completing a square in \(\sqrt{r_*-r}\) costs at most \(3mVF/28\).
Since \((49/240+3/28)11/4<7/8\), (6) yields
\[
 \begin{split}
 \Delta&\ge P(r_*,m)-\tfrac78 J-\tfrac{11}{16}\sqrt J\\
       &=\tfrac{11}{16}(1-\sqrt J)+\tfrac{21}{32}m-\tfrac{81}{256}m^2>0 .
 \end{split}
\]
Here \(J\le2/3,\ 0<m\le4/3\).
This contradicts \(\Delta=0\).
Hence all five mean deficits tend to zero.
For each fixed threshold the corresponding Lindeberg tail is eventually bounded by the missing variance up to the factor \(n/(n-1)\), because entrywise centering can only decrease the retained variance.
This proves the claim.

## Current assessment

[Selected decision](#decision-five-squares-reviewed)

## Assessment history

### Decision five-squares-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T22:16 |
| status | open |
| reason | A three-edge comparison gives a strictly positive third moment difference under the first two moment constraints and positive missing variance. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Five squares](#statement) | All positive values of the negative weight and every active letter, with mode transfers. |
| argument | [Tree moments](#moments) | Reduction to bounded entries and computation of the first three moments after truncation. |
| argument | [Moment identities](#balances) | Two scalar identities for the normalized variance deficits. |
| argument | [Two ends](#pairs) | Orthogonal decompositions, cross constraint and refined bounds. |
| argument | [Three edges](#third) | A bound for the combined path contribution and endpoint terms. |
| argument | [Positivity](#positive) | Strict lower bound and contradiction. |
| support | [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Per-letter necessity. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Array assumptions and scaling. |
| support | [example matching two moments](Yin_C_F0823_v1.md#five) | The earlier two-moment example. |
| dependency | [weak and potential implications](Yin_C_F0537_v1.md#modes) | Mode implications from weak necessity. |
| dependency | [band argument](Yin_C_F0537_v1.md#tails) | Exclusion of a surviving bounded band. |
| dependency | [square term truncation](Yin_C_F0537_v1.md#squares) | Common truncation and preservation of the weak limit. |
| support | [orthogonal decomposition](Yin_C_F0823_v1.md#argument) | Prior use of both site coordinates. |

### Decision five-squares-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T22:22 |
| status | proved |
| reason | The independent review verifies the tree expansion, the joint restrictions from the two endpoints, the positive gap at the third moment and the weak and potential implications for all positive weights on the negative term. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Five squares](#statement) | All positive values of the negative weight and every active letter, with mode transfers. |
| argument | [Tree moments](#moments) | Reduction to bounded entries and computation of the first three moments after truncation. |
| argument | [Moment identities](#balances) | Two scalar identities for the normalized variance deficits. |
| argument | [Two ends](#pairs) | Orthogonal decompositions, cross constraint and refined bounds. |
| argument | [Three edges](#third) | A bound for the combined path contribution and endpoint terms. |
| argument | [Positivity](#positive) | Strict lower bound and contradiction. |
| support | [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Per-letter necessity. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Array assumptions and scaling. |
| support | [example matching two moments](Yin_C_F0823_v1.md#five) | The earlier two-moment example. |
| dependency | [weak and potential implications](Yin_C_F0537_v1.md#modes) | Mode implications from weak necessity. |
| dependency | [band argument](Yin_C_F0537_v1.md#tails) | Exclusion of a surviving bounded band. |
| dependency | [square term truncation](Yin_C_F0537_v1.md#squares) | Common truncation and preservation of the weak limit. |
| support | [orthogonal decomposition](Yin_C_F0823_v1.md#argument) | Prior use of both site coordinates. |
| review | [Independent review](../audits/reviews/Yin_R_F0841_v1.md#finding) | Independent review of the converse for four equal positive squares and one arbitrary negative square, including the third moment and all constants. |
