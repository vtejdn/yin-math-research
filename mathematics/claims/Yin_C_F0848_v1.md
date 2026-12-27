---
author: Yin
---

# Three squares of each sign at a positive variance deficit

<a id="statement"></a>
## A region where four moments still suffice

For [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) take the [scalar quadratic with active letters](Yin_C_F0847_v1.md#statement) with exactly three positive square coefficients \(a_j>0\), \(1\le j\le3\), and exactly three negative ones \(-b_k<0\), \(1\le k\le3\).
Allow arbitrary linear and mixed terms and other active letters without squares.
Use the finite table notation there.
Denote by \(D_j,H_k\) the missing variance tables of the two sign groups, by \(d_j,h_k\) their row means and by \(p_j,q_k\) their overall means.
The site average \(E\) uses the uniform probability.
Define
\[
  L=\sum_{j,k}(a_j^2 p_j+b_k^2 q_k),\qquad
  Q=\sum_{j,k} E(a_j d_j+b_k h_k)^2 ,
\]
where each sum uses all nine pairs.
The total missing variance \(\delta\) counts all letters, including those outside the two groups.
There exist \(c,\epsilon>0\) depending only on the polynomial such that
\[
   Q\le(1/2+\epsilon)L
       \quad\Longrightarrow\quad
      \max_{1\le l\le4}|M_l(P;J)-M_l(P;S)|\ge c\delta                 \tag{1}
\]
on all the finite tables.
For this class even at \(Q=L/2\) it does not suffice to test the first three moments for equality with the target.

In the [independent array model](Yin_C_F0843_v1.md#statement), use (D-trunc).
Define \(Q_\alpha,L_\alpha\) by the same formulas on row tails of the original letters, using for each square letter \(W\) the profile
\[
          d^\alpha(i)=\sum_{l\ne i}\mathbb E |W_{il}|^2
                                    \mathbf1_{\{|W_{il}|>\alpha\}}
\]
in place of its row means, and its average for the overall mean.
If
\[
      \limsup_{\alpha\downarrow0}\limsup_{n\to\infty}
                          (Q_\alpha-L_\alpha/2)\le0 ,                 \tag{2}
\]
then weak convergence of the means to the free semicircular evaluation law forces (L-off) on **every** letter.
The same is true with \(1/2\) in (2) enlarged to \(1/2+\epsilon/2\) using (1).
For example (2) holds if for each opposite pair the mean positive part of the sum of the two row tails minus \(1/2\) tends to zero in the same iterated upper limit.
Indeed \((a d+b h)^2\le(d+h)(a^2d+b^2h)\), and \(0\le d,h\le1\).
The additional input test alone allows positive missing variance, for instance when every limiting row tail is the same constant in \((0,1/4)\).

<a id="quadratic"></a>
## Saturation of the second moment bound

Suppose (1) fails for all positive constants and take a sequence of positive deficits with \(Q\le(1/2+o(1))L\) and moment errors \(o(\delta)\) through order four.
By [the local four-moment bound](Yin_C_F0847_v1.md#statement) the deficits stay bounded below.
Pass to subsequences so the scalar averages in use converge.
Write
\[
       z_{jk}=a_j d_j-b_k h_k,\quad w_{jk}=a_j d_j+b_k h_k,\quad
       m_{jk}=E z_{jk},\quad L_{jk}=a_j^2p_j+b_k^2q_k,
       \qquad T=\sum_j a_jd_j-\sum_k b_k h_k .
\]
Then \(E T=o(1)\).
Use the [paired second moment calculation](Yin_C_F0845_v1.md#reduction), with linear terms on the same variables permitted since the linear-quadratic products have odd length.
Write \(F\) for the full minus tested second moment about the full mean and \(G\ge0\) for its linear and mixed contributions, namely the sum of the squared linear coefficients times their mean deficits and of the squared moduli of the ordered mixed coefficients times the averages of \(d+d'-dd'\) on their two respective degrees.
We have
\[
     F=G+\sum_j a_j^2(2p_j-E d_j^2)+\sum_k b_k^2(2q_k-E h_k^2)
                                  -E T^2=o(1).
\]
Cauchy–Schwarz bounds the variance of each sign sum by three times the sum of its individual variances.
Keeping the cross covariance exactly gives
\[
 3(F-G)\ \ge\
 \sum_{j,k}\left(2 L_{jk}-\tfrac12 E w_{jk}^2-\tfrac72 E z_{jk}^2
                          +3m_{jk}^2\right)-3(E T)^2 .              \tag{3}
\]
Indeed expanding the two squares gives \(-4a_j^2 E d_j^2-4b_k^2 E h_k^2+6a_jb_k E d_jh_k\) for the degree terms on that pair.

Set \(Z_{jk}=a_jD_j-b_kH_k\).
By the [two-endpoint decomposition](Yin_C_F0823_v1.md#argument) write
\[
  2E z_{jk}^2=L_{jk}+m_{jk}^2-R_{jk},
\]
where the nonnegative \(R_{jk}\) is the sum of
\[
 \begin{split}
 &E_{il}\big(Z_{jk}(i,l)-z_{jk}(i)-z_{jk}(l)+m_{jk}\big)^2,\\
 &E_{il}\big(a_j^2D_j(1-D_j)+b_k^2H_k(1-H_k)+2a_jb_kD_jH_k\big)(i,l).
 \end{split}
\]
The two sites in the pair averages are independent and multiplication in the second line is entrywise.
Thus the right side of (3) is
\[
                \tfrac14L-\tfrac12Q+
                  \sum_{j,k}\left(\tfrac54m_{jk}^2+
                                           \tfrac74R_{jk}\right)-o(1).
\]
Since \(L\) is bounded, all the displayed nonnegative contributions tend to zero and so does \(G\).
In particular all six weighted mean deficits tend to the same limit.
It is positive, since otherwise each other active letter has vanishing deficit by \(G\to0\) and \(d+d'-dd'\ge d\), contradicting the lower bound on \(\delta\).
The same argument now shows that no linear or mixed term can involve one of the six letters.
All remaining letters have mean deficits tending to zero.

<a id="partition"></a>
## The only possible positive limit has two complementary cliques

Consider one pair with coefficients \(a,b\), suppressing indices.
Choose a limiting law of the degrees \(z(i)\in[-b,a]\).
The vanishing remainder says that \(Z(i,l)\) differs in mean square from \(z(i)+z(l)\) by \(o(1)\).
Also \((D,H)\) has mean squared distance tending to zero from
\(\{(0,0),(1,0),(0,1)\}\), by the second line of \(R\) and compactness.
Thus two independent copies of the limiting degree have sum supported on \(\{-b,0,a\}\).
Their common law has mean zero and is nonconstant since \(2 E z^2\to\lim L_{jk}>0\).
Its support has exactly two points, since three distinct points would give at least five distinct sums.
Writing the support as \(u<v\), the three sums \(2u,u+v,2v\) are \(-b,0,a\) in order.
Hence \(a=b,\ u=-a/2,\ v=a/2\), and the two masses are equal.

For this pair let \(U\) consist of sites with \(z(i)>0\).
The fraction tends to \(1/2\), and boundedness gives mean square convergence of \(z(i)\) to the two values with the indicated signs.
The table \(Z\) therefore differs by \(o(1)\) in mean square from \(a\) on \(U^2\), \(-a\) on \((U^c)^2\) and zero across.
Since the three possible limiting pairs of entries have distinct images under \((D,H)\mapsto a(D-H)\), we obtain
\[
                       D=\mathbf1_{U^2}+o(1),\qquad
                       H=\mathbf1_{(U^c)^2}+o(1)                       \tag{4}
\]
in mean absolute entry error.
These comparisons hold on a common subsequence for the nine pairs.
The approximating sets from any two pairs with a common first or second index agree up to a vanishing fraction.
Indeed the row sums of either shared table are close in mean to one half times the corresponding indicator, or its complement.
All pairs are connected by such comparisons.
Thus all six coefficient moduli have a common value \(a\), and all nine approximations use the same partition up to errors tending to zero.

<a id="fourth"></a>
## Computing the limiting fourth moment

Entrywise mean absolute errors tending to zero in (4) do not change limiting tree moments, by telescoping one edge at a time and using independent uniform labels on its ends.
The six letters have no other terms involving them.
Divide their signed sum of squares by \(a\).
In their two equal site classes the operators on column vectors for the retained variance tables on the two signs are
\[
                 S_+=\tfrac12\begin{pmatrix}0&1\\1&1\end{pmatrix},
           \qquad S_-=\tfrac12\begin{pmatrix}1&1\\1&0\end{pmatrix}.
\]
Each is repeated three times.
Swapping the classes and the signs gives zero odd scalar moments.
Use the [reciprocal tree equations](Yin_C_F0840_v1.md#formal) with \(t=1/z\) and \(G=t\mathbf1+O(t^2)\).
The series subtracted from \(z\) in \(1/G\) is
\[
       B(t)=3S_+\frac1{1-S_+G}-3S_-\frac1{1+S_-G}
                          = B_0+B_1t+B_2t^2+B_3t^3+O(t^4)
\]
with pointwise arithmetic.
Here
\[
 B_0=(-3/2,3/2)^{\mathsf T},\quad B_1=(15/4)\mathbf1,\quad
                        B_2=B_0,\qquad B_3=(429/16)\mathbf1 .
\]
Indeed \(B_0=3(S_+-S_-)\mathbf1,\ B_1=3(S_+^2+S_-^2)\mathbf1\), so the coefficient of \(t^3\) in \(G\) is \(B_0^2+B_1=6\mathbf1\).
For \(B_2\) the vectors inside the two outer tables, before their factors \(3,-3\), are \(S_+ B_0+(S_+\mathbf1)^2=\mathbf1\) and \(-S_-B_0+(S_-\mathbf1)^2=\mathbf1\).
For \(B_3\) the first vector is
\(6S_+\mathbf1+2(S_+\mathbf1)(S_+B_0)+(S_+\mathbf1)^3=(31/8,7)^{\mathsf T}\), and the second is minus its reversal.
Expanding \(G=t/(1-tB(t))\) now gives averaged moments
\[
         M_1=M_3=0,\quad M_2=6,\quad
         M_4=E(B_0^4+3B_0^2B_1+B_1^2+2B_0 B_2+B_3)=303/4 .
\]
The corresponding full moments are \(0,6,0,78\), using \(1/G=z-6G/(1-G^2)\).
Thus the gap is \(9/4\) at order four.
These very half-size tables have \(p_j=q_k=1/4,\ Q=L/2\) and positive deficit, proving the limitation of order three.

After restoring the coefficient \(a\) and any remaining terms, the gap is still \(9a^4/4\).
Indeed the other letters have full limiting tables, so the [addition through order four](Yin_C_F0847_v1.md#fourth) applies to the two disjoint polynomials.
The direct paired-word argument there uses just a polynomial on one list and full tables on the other.
Since the lower three moments agree, the fourth cumulant difference equals the fourth moment difference before and after the addition.
This contradicts the assumed convergence through order four and proves (1).

<a id="transfer"></a>
## Row tails on the original entries

Assume mean weak convergence and (2) with the enlarged constant.
Use the [compact limit reduction](Yin_C_F0843_v1.md#statement), choosing the common threshold \(\alpha_n\downarrow0\) slowly.
In its [fixed cutoff comparison](Yin_C_F0843_v1.md#linear) every fixed \(\alpha>0\) is admissible before the diagonal choice.
We can therefore arrange simultaneously \(n\alpha_n^2\to\infty\) and
\[
           Q_{\alpha_n}-(1/2+\epsilon/2)L_{\alpha_n}\le o(1)
\]
by imposing the iterated bound at each fixed stage to an error tending to zero.
For an erased diagonal and centered cutoff the degree of the missing variance differs from the original row tail by at most \(1/n+1/(n\alpha_n^2)\).
Indeed the diagonal contributes \(1/n\), and the lost mean on each retained off-diagonal entry has absolute value at most \(1/(n\alpha_n)\) by the original centering and the second moment.
Hence the resulting tables have \(Q\le(1/2+\epsilon/2)L+o(1)\).
If along a subsequence \(L\) stays bounded away from zero then (1) contradicts the moment limits of the reduction.
Thus \(L\to0\), and (3) or the second moment identity before it gives \(G\to0\), since \(E T^2\to0\).
Every remaining active letter then has vanishing deficit as well.
The tail bound of the compact reduction proves (L-off) on all active letters.

## Current assessment

[Selected decision](#decision-complementary-cliques-reviewed)

## Assessment history

### Decision complementary-cliques-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T23:22 |
| status | open |
| reason | A second moment equality at the proposed row bound forces two complementary cliques. Their explicit fourth moment differs from the target. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [A region of positive deficits](#statement) | Fourth order estimate, sharpness of the order and original row tail condition. |
| argument | [Second moment](#quadratic) | The sum of nine signed pair bounds and all equality conditions needed in the limit. |
| argument | [Partition](#partition) | Identification and alignment of the complementary cliques. |
| argument | [Fourth moment](#fourth) | Exact gap in the only positive limiting configuration and the three-moment example. |
| argument | [Transfer](#transfer) | Slow choice of threshold and the conclusion for all active letters. |
| support | [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Per-letter necessity. |
| dependency | [the local four-moment bound](Yin_C_F0847_v1.md#statement) | Hypotheses and the bound near zero. |
| dependency | [compact limit reduction](Yin_C_F0843_v1.md#statement) | Within-size assumptions and table passage. |
| dependency | [paired second moment calculation](Yin_C_F0845_v1.md#reduction) | First and second moments of the paired model. |
| dependency | [two-endpoint decomposition](Yin_C_F0823_v1.md#argument) | Signed table decomposition on both endpoints. |
| dependency | [reciprocal tree equations](Yin_C_F0840_v1.md#formal) | Calculation in two classes and one class. |
| dependency | [addition through order four](Yin_C_F0847_v1.md#fourth) | Fourth cumulant comparison when the remaining tables are full. |
| dependency | [fixed cutoff comparison](Yin_C_F0843_v1.md#linear) | Joint selection of thresholds before the limit. |

### Decision complementary-cliques-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T23:27 |
| status | proved |
| reason | Independent review verifies the nine pair decomposition, rigidity at a positive limiting deficit, the gap in the fourth moment and both transfers to the original row tails. The unrestricted three and three case stays open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [A region of positive deficits](#statement) | Fourth order estimate, sharpness of the order and original row tail condition. |
| argument | [Second moment](#quadratic) | The sum of nine signed pair bounds and all equality conditions needed in the limit. |
| argument | [Partition](#partition) | Identification and alignment of the complementary cliques. |
| argument | [Fourth moment](#fourth) | Exact gap in the only positive limiting configuration and the three-moment example. |
| argument | [Transfer](#transfer) | Slow choice of threshold and the conclusion for all active letters. |
| support | [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Per-letter necessity. |
| dependency | [the local four-moment bound](Yin_C_F0847_v1.md#statement) | Hypotheses and the bound near zero. |
| dependency | [compact limit reduction](Yin_C_F0843_v1.md#statement) | Within-size assumptions and table passage. |
| dependency | [paired second moment calculation](Yin_C_F0845_v1.md#reduction) | First and second moments of the paired model. |
| dependency | [two-endpoint decomposition](Yin_C_F0823_v1.md#argument) | Signed table decomposition on both endpoints. |
| dependency | [reciprocal tree equations](Yin_C_F0840_v1.md#formal) | Calculation in two classes and one class. |
| dependency | [addition through order four](Yin_C_F0847_v1.md#fourth) | Fourth cumulant comparison when the remaining tables are full. |
| dependency | [fixed cutoff comparison](Yin_C_F0843_v1.md#linear) | Joint selection of thresholds before the limit. |
| review | [Independent review](../audits/reviews/Yin_R_F0852_v1.md#finding) | Independent review of the positive deficit test, complementary clique structure, fourth moment computation and row tail hypotheses. |
