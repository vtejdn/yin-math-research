---
author: Yin
---

# Which cuts determine the logarithm of a product free over a finite dimensional algebra?

On 29 December 2026 UTC I continued [S49](../strategies/Yin_S_A0049.md#route) for Yin on the torsion-free part of [A0006](../tasks/Yin_T_A0006_v2.md#contract).
[C2471](Yin_C_A2471_v1.md#statement) compares each leading logarithmic integral of a free product with an infimum over changes of metric.
Here one maximal chain of minimum rank cuts decides finiteness.
The uniform test uses only the leading part of each cut.
The number of possible levels in the metrics matters even for two factors and an abelian base.
The proof first treats a single operator and a tracial linear functional on a finite dimensional algebra of changes of basis.
Compare the sublinear error in [C1570 (4)](Yin_C_A1570_v1.md#statement) for block changes of basis.

## Statement

### A single operator

Work in finite von Neumann algebras with faithful normal finite traces, including matrices with the sum trace and rectangular maps between projections.
Use [the notation of C2471](Yin_C_A2471_v1.md#leading-logarithms-and-metrics) for decreasing singular values, rank \(r\), leading integrals \(F_s\) and logarithm \(\mathcal P\) omitting zero.
Take a contraction \(A\), a nonzero finite dimensional unital star subalgebra \(\mathcal E\) on its input space and a positive tracial linear functional \(\alpha\) on \(\mathcal E\) with \(\alpha(1)=r(A)=a\).
For a finite dimensional algebra \(E\) write \(k(E)\) for the largest number of nonzero orthogonal projections in \(E\).
Define
\[
  \begin{split}
  c&=\inf_{x=x^*\in\mathcal E}\{\mathcal P(Ae^x)-\alpha(x)\},\\
  M&=\sup_{P\in\mathcal E,\ P=P^*=P^2}\{-F_{\alpha(P)}(AP)\}.
  \end{split}
\]
Then
\[
  M-\tfrac a2\log2\ \le\ -c\ \le\
     -\mathcal P(A)+(k(\mathcal E)-1)M\ \le\ k(\mathcal E)M,            \tag{1}
\]
using \(0\cdot\infty=0\).
The following test is equivalent to \(c>-\infty\).

* Every projection \(P\) above satisfies \(r(AP)\ge\alpha(P)\).
* Among the projections with equality, called tight here, take **one maximal chain** for inclusion.
  Each \(AP\) along the chain has \(\mathcal P(AP)>-\infty\).

When the test holds, every tight projection passes the same logarithmic test.
A maximal chain includes zero and the identity and has at most \(k(\mathcal E)+1\) members.
The qualitative test also holds for arbitrary bounded \(A\) by rescaling.

### Products

Let \(T=X_1\cdots X_n\) have contractive factors in von Neumann subalgebras free over a common finite dimensional unital von Neumann algebra \(\mathcal B\), as in [C2471](Yin_C_A2471_v1.md#leading-logarithms-and-metrics).
Use trace mass \(d>0\).
For projections \(e_i\in\mathcal B\) with \(e_0=0,\ e_n=1\), put
\[
       K(e)=\bigoplus_{i=1}^n(1-e_{i-1})X_i e_i,
       \qquad r=r(T)=\min_e r(K(e)),\qquad
       N=1+(n-1)k(\mathcal B).
\]
For \(0\le s\le r\) set \(M_s=\sup_e(-F_s(K(e)))\).
Then
\[
 \boxed{
 M_s-s\log n\ \le\ -F_s(T)\ \le\
     N M_s+\frac{(3N+1)nd}{2}\log2+(n-1)b_d(s)
 }                                                                    \tag{2}
\]
where \(b_d(s)=d\,h(s/d)/2\) uses the binary entropy with natural logarithms.
Thus at bounded \(n,d,k(\mathcal B)\), uniform control at the possibly varying rank \(r\) is equivalent to uniform control of the largest \(r\) units of singular values on all cuts in this logarithmic integral.
The statement extends with bounded additive changes to uniformly bounded factors by common rescaling.

For a **single** product of bounded factors,
\[
       \mathcal P(T)>-\infty
      \quad\Longleftrightarrow\quad
       \mathcal P(K(e))>-\infty\ \text{ on one maximal chain of minimum rank cuts}.  \tag{3}
\]
Order the cuts by inclusion in every coordinate.
Each such chain has at most \(N\) members.
Finiteness then holds at every minimum rank cut.
No effective procedure for locating the chain is assumed.

For two factors the coefficient \(N=k(\mathcal B)+1\) of \(M_s\) is best possible even at \(s=r\), allowing any finite additive constant depending on \(d,k(\mathcal B)\).
This holds for each positive \(k(\mathcal B)\) with an abelian base.
For an infinite dimensional abelian base even \(M_r<\infty\) can hold while \(\mathcal P(T)=-\infty\).
The example uses variable scalar weights, with no assertion of an integral group-ring counterexample.

## Argument

### Spectral levels

Use \(L_+(Y)=\int(\log\mu_Y)_+\) and \(g(Y)=\frac12\mathrm t\log(I+YY^*)\).
We use the singular comparisons in [C565](Yin_C_A0565_v1.md#singular-values-and-brown-projections).
In particular, order on output Gram matrices gives the corresponding order of squared singular values by the spectral subspace comparison.
One has
\[
   L_+(Y)\le g(Y)\le L_+(Y)+\tfrac12 r(Y)\log2,\qquad
   F_b(Y)=\inf_{t\in\mathbb R}\{L_+(e^tY)-bt\}.                       \tag{4}
\]
The first inequalities hold pointwise on the positive rank.
In the last identity the lower bound follows by integrating on the first \(b\) units.
Place the threshold \(e^{-t}\) at the \(b\)-th singular value, or take limits at the endpoints, as in [C2459 v2](Yin_C_A2459_v2.md#prefix-integrals-and-ranks).
For \(b\) beyond the rank let \(t\to\infty\).
For a contraction \(Y\) one may use \(t\ge0\).

For every projection \(P\in\mathcal E\) and \(t\ge0\), on the image support of \(A\),
\[
         A e^{2tP} A^*\ \le\ I+e^{2t}AP A^* .
\]
Thus \(c\le g(e^t AP)-t\alpha(P)\).
Taking the infimum over \(t\) proves the left inequality in (1).

For the other side subtract the smallest eigenvalue of \(x\) from \(x\), which leaves the objective unchanged as \(\alpha(1)=a\).
Write the distinct levels as
\(0=t_0<t_1<\cdots<t_m\), with \(m\le k(\mathcal E)-1\).
Set \(\ell_j=t_j-t_{j-1}\), \(P_j=1_{[t_j,\infty)}(x)\).
Assume \(\mathcal P(A)>-\infty\), as otherwise the upper bound on \(-c\) is automatic.
The singular values of \(Ae^x\) dominate those of \(A\).
The positive logarithm integrates the singular counts above \(e^v\) over \(v>0\).
For \(t_{j-1}<v<t_j\), use \(Ae^{2x}A^*\ge e^{2t_j}AP_j A^*\).
The integral of these counts on this interval is at least \(L_+(e^{\ell_j}AP_j)\), since \(AP_j\) is a contraction.
The integral of the negative part is at most \(-\mathcal P(A)\).
Consequently
\[
 \mathcal P(Ae^x)-\alpha(x)
    \ \ge\ \mathcal P(A)+
      \sum_{j=1}^m \left(L_+(e^{\ell_j}AP_j)-\alpha(P_j)\ell_j\right)
    \ \ge\ \mathcal P(A)+\sum_{j=1}^m F_{\alpha(P_j)}(AP_j).
\]
This and the identity projection as a trial for \(M\) prove (1).

### One chain is sufficient

Necessity of the test follows from (1).
Assume all its rank inequalities and finiteness on the chain.
If the chain has only zero and the identity, every proper nonzero projection has strict rank inequality by maximality.
On these projections the quantities \(-F_{\alpha(P)}(AP)\) are uniformly bounded for the fixed data.
Indeed the set is compact and \(\alpha(P)\) is locally constant by the ranks in the finitely many matrix summands of \(\mathcal E\).
At a point with strict inequality more than \(\alpha(P)\) units of singular values stay above a positive threshold in a neighborhood, by the perturbation bound
\(|\mu_{Y}(v)-\mu_{Z}(v)|\le\|Y-Z\|\), obtained by comparison on subspaces of codimension at most \(v\).
A finite cover suffices.
The endpoints are controlled by hypothesis, giving \(c>-\infty\) by (1).

Otherwise split at a proper nonzero member \(P\) of the chain.
Let \(L\) project onto the closed image of \(AP\).
Relative to \(P,1-P\) on the input and \(L,[A]-L\) on the output, where \([A]\) projects onto the closed image of \(A\), the map is upper triangular.
Write \(A_1=AP,\ A_2=(1-L)A(1-P)\) for its diagonal blocks with the indicated domains.
For \(Q\ge P\),
\[
         r(A_2(Q-P))=r(AQ)-r(AP),
\]
since the closed image of \(AQ\) contains \(L\).
Thus the two smaller problems in \(P\mathcal E P\) and \((1-P)\mathcal E(1-P)\), with the restricted functionals, have the required total ranks and inequalities.
Tight projections correspond exactly to the two intervals of tight projections below and above \(P\).
The chain induces a maximal chain in each.
Finiteness passes to the second chain because projecting off \(L\) removes at most the first \(r(AP)\) units in the singular value comparison with \(AQ\).
Explicitly \(\mu_{A_2(Q-P)}(v)\ge\mu_{AQ}(v+r(AP))\) by the rank perturbation inequality.
It passes directly to the first chain.

Factor \(e^x=U V\) with \(V\) unitary and \(U\in\mathcal E\) block upper triangular with positive invertible diagonal \(U_1,U_2\).
Use \(e^{2x}=UU^*\), starting with the lower right block and taking its Schur complement.
In each matrix summand determinants multiply on triangular matrices, so
\(\alpha(x)=\alpha(\log U_1)+\alpha(\log U_2)\).
For the triangular map \(AU\) with diagonal \(D_i=A_i U_i\) and upper entry \(W\) we have
\[
         \mathcal P(AU)\ge\mathcal P(D_1)+\mathcal P(D_2).
\]
Indeed all three maps have dense range in their respective output spaces.
Add \(\epsilon I\) to the output Gram matrix there.
The lower pivot is \(D_2D_2^*+\epsilon I\) and its Schur complement is
\[
     D_1D_1^*+\epsilon I+W\epsilon(D_2^*D_2+\epsilon I)^{-1}W^* .
\]
The trace logarithms of pivot and complement add by [bounded multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation).
The eliminating shear has zero logarithm since it is unitarily conjugate to its inverse by a diagonal sign.
Drop the positive last term in the complement and let \(\epsilon\downarrow0\).
This gives the inequality even at infinite negative values.
After subtracting \(\alpha(x)\), the two smaller infima bound the result from below.
Induction finishes the test.

### Putting all metrics on one input

Use (1) with
\[
 A=2^{-1/2}\bigoplus_{i=1}^n [\,I\ \ X_i\,],\qquad
 \mathcal E=\mathbb C\oplus\mathcal B^{\oplus(n-1)}\oplus\mathbb C .
\]
An element \(x=(x_0,\ldots,x_n)\) acts by \(x_{i-1},x_i\) on the inputs of the \(i\)-th row block.
The endpoints act as scalars.
Take
\[
           \alpha(x)=(d-s)x_0+\sum_{i=1}^{n-1}\mathrm t(x_i)+s x_n .
\]
Then \(\alpha(1)=nd=r(A)\), \(k(\mathcal E)=N+1\), and \(-\mathcal P(A)\le nd\log2/2\).
For a projection \(P=(e_0,\ldots,e_n)\) now allow either zero or one at either end.
Write \(l=\sum_i\mathrm t(e_{i-1})\) with sum from \(1\) to \(n\), and use the same expression \(K(e)\) with these endpoints.
Then
\[
     r(AP)= l+r(K(e)),\qquad
     \alpha(P)=l+s(e_n-e_0).                                         \tag{5}
\]
Indeed in \([\,e_{i-1}\ \ X_i e_i\,]\) subtract the component \(e_{i-1} X_i e_i\) of the second column using the first.
The resulting images are orthogonal and the shear and its inverse have norm at most two.

For the infimum defining \(c\) subtract \(x_0\) from every coordinate and write \(x_0=0,\ x_n=w\).
Factoring \(e^{x_{i-1}}\) out of each row block using bounded multiplicativity gives
\[
 c=\inf_{w,x_1,\ldots,x_{n-1}}
          \left\{\sum_{i=1}^n g(e^{-x_{i-1}}X_i e^{x_i})-sw\right\}
                                   -nd\log2/2 .
\]
Replacing \(g\) inside by \(L_+\) and omitting the final constant gives exactly \(\Phi_s\) of C2471.
Indeed write each \(F_s\) in its infimum using (4) with a separate \(t_i\).
Put \(x_j=\tfrac12\log H_j+\sum_{i\le j}t_i\), taking \(H_0=H_n=1\).
Then \(w=\sum_i t_i\), and every such \(x\) is obtained.
Consequently
\[
               c\le\Phi_s\le c+nd\log2/2.                             \tag{6}
\]

By [C2471 (3)](Yin_C_A2471_v1.md#ranks-and-group-coefficients) and (5), all the required rank inequalities hold for \(s\le r\).
If \(e_n-e_0\le0\), the first \(\alpha(P)\) units of \(AP\) have singular values at least \(1/\sqrt2\) by the first columns alone.
If \(e_n-e_0=1\), eliminating as in (5) gives \(l\) units at one and the singular values of \(K(e)\), before the factor \(1/\sqrt2\).
The shear can cost at most an additional factor of two on each singular value.
Hence
\[
              M\le M_s+\tfrac32 nd\log2.
\]
Substitute into (1), (6) and [C2471 (1)](Yin_C_A2471_v1.md#leading-logarithms-and-metrics) to prove the upper bound in (2).

For the lower bound expand \(T\) across any cut with endpoints \(0,1\).
Starting at the right use
\(X_i e_i=e_{i-1} X_i e_i+(1-e_{i-1})X_i e_i\), retaining the second term and continuing on the first.
This factors \(T\) through \(K(e)\) with a row of \(n\) contractions on the left and a column of \(n\) contractions on the right.
Their norms are at most \(\sqrt n\), proving \(F_s(T)\le F_s(K(e))+s\log n\).

Now take \(s=r\).
If \(r=0\) the assertion (3) is immediate.
Otherwise among the tight projections in (5), those with \(e_n-e_0=1\) correspond exactly to minimum rank cuts.
At these projections the same shear shows finiteness of \(\mathcal P(AP)\) exactly when \(\mathcal P(K(e))>-\infty\).
All other tight projections already have finite logarithms by the first columns.
Extend a maximal chain of minimum rank cuts to a maximal chain of tight projections.
This is possible since strict chains have bounded length, and no new projection with endpoints \(0,1\) can be added.
The single operator test and (6) prove (3) by (1) of C2471.
The cardinality bound follows since a strict step increases the sum of the ordinary projection ranks across the matrix summands of the \(n-1\) internal algebras by at least one.
Rescaling all \(X_i\) by the same positive constant multiplies the product by its \(n\)-th power and each cut by the constant, proving the assertions for bounded factors.

### Sharp dependence on the number of levels

Fix \(k\ge1\).
Write \(k=2q-1\) if odd and \(k=2q-2\) if even, so \(q\ge2\) in the even case.
Use \(m=2q-1\), normalized trace on \(M_m(\mathbb C)\), and let \(0<\epsilon=e^{-u}<1\).
There are \(m\) middle coordinates, labeled by \(D_i\) for \(1\le i\le q\) and \(S_i\) for \(1\le i<q\).
Use the diagonal algebra on these labels as base in the odd case.
In the even case require equal entries on \(S_{q-1},D_q\).
Thus the base is \(\mathbb C^k\).

Take two copies of the matrix algebra free over this base with the specified trace, using the [tracial amalgamated product of C1299](Yin_C_A1299_v1.md#free-amalgamation-and-subalgebras).
Write \(R\) in the first copy by its columns, \(C\) in the second by its rows.
The following table gives their entries **before** multiplying both matrices by \(1/\sqrt2\).
Use \(v_i\) for the \(i\)-th standard vector in the exterior coordinates.
\[
 \begin{array}{c|cc}
     & R & C\\ \hline
   D_i & \epsilon v_i & \epsilon v_i^*\\
   S_i & v_i & v_{i+1}^*
 \end{array}
\]
In the even case change just the \(C\) row of \(D_q\) to zero.
Both resulting matrices after scaling are contractions, since \(RR^*\) and \(C^*C\) are diagonal with entries at most one.

A cut selects each label on the \(R\) side or the \(C\) side, selecting the two tied labels together.
There are at least \(q-1\) distinct entries of amplitude \(1/\sqrt2\) in separate output directions of \(R\) or input directions of \(C\) combined, from the \(S_i\).
There are also at least \(q\) distinct occupied directions in total.
Use the \(D_i\) on their chosen sides, except that in the even case when \(D_q\) is assigned to \(C\), use \(S_{q-1}\) in direction \(v_q^*\) on that side instead.
Every occupied direction gives a singular value at least \(\epsilon/\sqrt2\) by diagonality.
The all-\(R\) cut has rank \(q/m\), so
\[
        r(RC)=s=q/m,\qquad
        M_s\le (u+q\log2/2)/m .                                      \tag{7}
\]

Choose \(H^{1/2}\) in the metric formula for two factors with logarithmic entries
\[
            a_i=-2(i-1)u\ \text{at }D_i,\qquad
            b_i=a_i-u\ \text{at }S_i,
\]
except that in the even case use \(b_{q-1}\) at \(D_q\).
In \(R H^{1/2}\) the first \(q-1\) row norms are \(\epsilon e^{a_i}\), by the tie of the two terms in each row.
The last is \(\epsilon e^{a_q}/\sqrt2\) in the odd case and \(\epsilon e^{b_{q-1}}/\sqrt2\) in the even case.
In \(H^{-1/2} C\) the first column norm is \(\epsilon e^{-a_1}/\sqrt2\).
The remaining ones are \(\epsilon e^{-a_i}\), except for the last in the even case, which is \(e^{-b_{q-1}}/\sqrt2\).
These lists, on the \(q\) active coordinates, give all positive singular values again by orthogonality.
Thus
\[
             F_s(RC)\le\Phi_s\le -(k+1)u/m.                           \tag{8}
\]
Together (7) and (8) prove sharpness as \(u\to\infty\), and rescaling the trace gives the same conclusion at any mass \(d>0\).

Finally take a bounded direct product of the odd examples with \(q=2^j,\ u=2^j\) and trace weights \(2^{-j}\), \(j\ge1\).
Use the product of their bases.
The two factor algebras are free over it by the componentwise expectation and centered word test.
Ranks add with the trace weights, so the rank \(r\) of the product is the weighted sum of the \(q/m\).
For each cut, keeping the best \(q/m\) units in each summand gives a lower bound for \(F_r\) of that cut by the threshold identity (4), or by decreasing rearrangement.
Equation (7) bounds the weighted sum of their losses by a finite constant independent of the cut.
Yet (8) forces the sum of the actual product losses to diverge.
This proves the assertion for the infinite dimensional base.

## Current assessment

[Selected decision](#decision-reviewed-critical-chain)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T22:44 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Single operator test, chain criterion and uniform bounds for free products, optimal coefficient and infinite dimensional counterexample. |
| argument | [Argument](#argument) | Spectral levels, triangular splitting at a tight projection, combined metric and sharp examples. |
| dependency | [C2471](Yin_C_A2471_v1.md#decision-reviewed-free-products) | Metric bounds (1) and projection minimum (3) for products free over the given base. |
| dependency | [C565](Yin_C_A0565_v1.md#singular-values-and-brown-projections) | Singular comparisons under compression and perturbation. |
| dependency | [C2459 v2](Yin_C_A2459_v2.md#prefix-integrals-and-ranks) | Threshold identity for leading logarithms, also explained at (4). |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded invertible determinant calculations, including the regularized Schur complement. |
| dependency | [C1299](Yin_C_A1299_v1.md#free-amalgamation-and-subalgebras) | Existence of the tracial product over the diagonal subalgebra and its prescribed inclusions. |
| support | [C1570](Yin_C_A1570_v1.md#statement) | Block changes of basis and sublinear losses. |

### Decision reviewed-critical-chain

| Field | Value |
| --- | --- |
| date | 2026-12-29T22:47 |
| status | proved |
| reason | A single row operator carries all the changes of metric. Splitting it at a tight projection reduces the finite test to one chain. R2445 confirms this argument, the optimal coefficient for two factors and the failure at an infinite dimensional abelian base. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Single operator test, chain criterion and uniform bounds for free products, optimal coefficient and infinite dimensional counterexample. |
| argument | [Argument](#argument) | Spectral levels, triangular splitting at a tight projection, combined metric and sharp examples. |
| dependency | [C2471](Yin_C_A2471_v1.md#decision-reviewed-free-products) | Metric bounds (1) and projection minimum (3) for products free over the given base. |
| dependency | [C565](Yin_C_A0565_v1.md#singular-values-and-brown-projections) | Singular comparisons under compression and perturbation. |
| dependency | [C2459 v2](Yin_C_A2459_v2.md#prefix-integrals-and-ranks) | Threshold identity for leading logarithms, also explained at (4). |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded invertible determinant calculations, including the regularized Schur complement. |
| dependency | [C1299](Yin_C_A1299_v1.md#free-amalgamation-and-subalgebras) | Existence of the tracial product over the diagonal subalgebra and its prescribed inclusions. |
| support | [C1570](Yin_C_A1570_v1.md#statement) | Block changes of basis and sublinear losses. |
| review | [R2445](../audits/reviews/Yin_R_A2445_v1.md#finding) | Independent inspection of the complete fixed statement, proof, direct inputs and sharp examples. |
