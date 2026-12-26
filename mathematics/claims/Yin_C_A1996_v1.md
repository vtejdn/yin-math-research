---
author: Yin
---

# Small acting algebras for intertwiners over two finite tracial von Neumann algebras

A delegated researcher for Yin obtained this argument on 26 December 2026 UTC for [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) on [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
It extends [C1991 v1](../claims/Yin_C_A1991_v1.md#statement) to both tracial factors in the [graph problem of C1942 v1](../claims/Yin_C_A1942_v1.md#three-common-coordinates-for-every-tracial-input).
I checked both optimizations and the small free compression for the two tracial factors.
The purpose is to restrict the common algebra in the [ordinary tensor comparison of C541 v1](../claims/Yin_C_A0541_v1.md#scope-of-the-comparison).
The length problem remains open even for the finite matrix examples with [three arrows in C1966 v1](../claims/Yin_C_A1966_v1.md#three-parallel-arrows).

In place of evaluation at a single vector, one can test at a projection of arbitrarily small positive trace free from the original algebra.
This separates any finite list of linearly independent actions with no assumption on their individual ranks.
A shift symmetry of the free product ensures that the optimizing projections used for the tests belong to the two original algebras.

## Statement

Let \(\mathcal A\) be a complex unital associative algebra with unital representations
\[
 X:\mathcal A\longrightarrow M_d(L^0(\mathcal M)),\qquad
 Y:\mathcal A\longrightarrow M_e(L^0(\mathcal N)),
\]
where \(\mathcal M,\mathcal N\) have faithful normal tracial states and \(d,e\ge1\).
We allow arbitrary affiliated coefficients, with no adjoint condition on the representations.
For nonunital algebras or actions one can first adjoin a scalar unit acting as the identity, which leaves all intertwining equations unchanged.
Write
\[
 \mathcal B=M_d(\mathcal M)^{\mathrm{op}},\quad
 \mathcal C=M_e(\mathcal N),\quad
 \mathcal E=\mathcal C\bar\otimes\mathcal B,\qquad
 x(a)=X(a)^{\mathrm{op}},\quad y(a)=Y(a).
\]
Use the normalized matrix traces \(\tau_{\mathcal B},\tau_{\mathcal C}\) and their product \(\tau\) for the proof.
Thus \(x\) reverses multiplication and \(y\) preserves it.
Let \(q_0\) be the joint kernel projection in \(\mathcal E\) for
\[
                  y(a)\otimes1-1\otimes x(a),\qquad a\in\mathcal A .
\]
When a generating tuple is given, its equations suffice.
In fact the two actions commute, so equality on a solution for two elements implies equality for their product by the reversed order in \(x\).
These computations take place in the affiliated algebra, with the [support and relative inverse conventions of C837 v1](../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns).
By the [transposed opposite convention of C997 v1](../claims/Yin_C_A0997_v1.md#two-representations), with \(Y\) on the left and \(X\) on the right, this is the system \(Y(a)Z=ZX(a)\) on \(e\)-by-\(d\) arrays over \(L^0(\mathcal N\bar\otimes\mathcal M^{\mathrm{op}})\).
The dimension with the sum of the diagonal traces is
\[
                         h(X,Y)=de\,\tau(q_0).
\]

A projection \(P\in\mathcal B\) with \((1-P)x(a)P=0\) for all \(a\) gives a quotient \(X_P\).
Indeed, writing \(P=\pi^{\mathrm{op}}\), the submodule \((1-\pi)L^0(\mathcal M)^d\) is invariant since \(\pi X(a)(1-\pi)=0\).
The quotient map is \(v\mapsto\pi v\), with action \(\pi X(a)\pi\) on \(\pi L^0(\mathcal M)^d\).
A projection \(S\in\mathcal C\) with \((1-S)y(a)S=0\) gives the submodule \(Y_S\) on \(S L^0(\mathcal N)^e\), with its inclusion and the restricted action.
Call such projections invariant on their respective sides.
For arbitrary projections put
\[
        q(P,S)=q_0\wedge(S\otimes P),\qquad f(P,S)=\tau(q(P,S)).
\]
For invariant projections the equations on \(S\otimes P\) use exactly the two restricted actions, since \(x(a)P=P x(a)P\) and \(y(a)S=S y(a)S\).
Consequently \(h(X_P,Y_S)=de\,f(P,S)\), with the original trace convention.

For either action \(z=x,y\) and an invariant projection \(R\) on its side define
\[
 b_z(R)=\dim_{\mathbb C}\{z(a)R:a\in\mathcal A\},
\]
using \(+\infty\) for infinite dimension.
Fix an integer \(m\ge1\).
Choose \(P_m\) for \(x\) and \(S_m\) for \(y\) separately, each the largest invariant projection maximizing
\[
                     \tau_{\rm side}(R)-b_z(R)/m.                    \tag{1}
\]
Both exist, with \(b_x(P_m),b_y(S_m)\le m\).
Every nonzero action there has rank at least \(d/m\) on the quotient or \(e/m\) on the submodule, using the summed traces.
The separate and simultaneous losses satisfy
\[
\begin{aligned}
 0&\le h(X,Y)-h(X_{P_m},Y)\le de/m,\\
 0&\le h(X,Y)-h(X,Y_{S_m})\le de/m,\\
 0&\le h(X,Y)-h(X_{P_m},Y_{S_m})\le 2de/m.
\end{aligned}                                                       \tag{2}
\]
For a single pair one can also take \(P\le P_m,\ S\le S_m\) with the last bound, the same lower bounds on nonzero action ranks and
\[
             \operatorname{Ann}_{\mathcal A}(X_P)
                   =\operatorname{Ann}_{\mathcal A}(Y_S).            \tag{3}
\]
If \(h(X,Y)\ge\delta de\) with \(\delta>2/m\), the two sizes for (3) are at least \((\delta-2/m)d\) and \((\delta-2/m)e\), respectively.
The order of the error in the simultaneous estimate is necessary by the [coordinate algebra example in C1991](../claims/Yin_C_A1991_v1.md#separate-choices).

The [consequences for kernels and lists](#consequences-for-kernels-and-lists) below are part of the statement.
In particular \(q_0\) is the increasing join of the kernels from the separate choices.
From at least \(l^{2m+1}\) indices one can retain \(l\) with all their actions factoring through a quotient algebra of complex dimension at most \(m(2m+1)\), preserving the separate off-diagonal kernels.
The choices for recovering the lower rank bounds on the retained list are specified there.

## Argument

### Maximizing on projection lattices

We use the two optimizations of [C1991](../claims/Yin_C_A1991_v1.md#argument) with normalized traces.
In (1) the invariant projections form a complete lattice with the usual meets and joins.
For the join \(R\) of invariant projections \(R_i\), the kernel of \((1-R)z(a)\) contains each \(R_i\), hence \(R\).
For a meet \(R\), the range projection of \(z(a)R\) lies under each \(R_i\).
The annihilator for a join is the intersection of the annihilators, and for a binary meet it contains their sum.
Thus \(b_z\) is submodular on the finite values and (1) is supermodular by the projection dimension formula.
Along increasing nets of invariant projections \(b_z\) tends to its value at the join.
In fact for a finite list of independent actions at the join, the spaces of scalar relations on the net decrease to zero, so one is already zero.
Along decreasing nets the value at the meet is at most the infimum.

For the other optimization take arbitrary pairs of projections in the two factors, with componentwise order, and maximize
\[
              f(P,S)-\alpha\tau_{\mathcal B}(P)
                         -\beta\tau_{\mathcal C}(S),\qquad
                         \alpha,\beta\ge0.                          \tag{4}
\]
The meet of the two \(q\)'s is the \(q\) for the componentwise meet, by imposing both restrictions on each leg.
The \(q\) for the componentwise join dominates their join.
Hence (4) is supermodular as well.
It is continuous along monotone nets.
Indeed for nested restrictions \(D\le D'\) of the form \(S\otimes P\), the increase in \(\tau(q_0\wedge D)\) is at most \(\tau(D'-D)\) by the projection dimension formula, and \(\tau(S\otimes P)\) is the product of the two traces.

Both objectives attain their supremum and have a largest maximizer.
For either one, the deficit from the supremum is nonnegative, subadditive under joins by supermodularity, and at a monotone limit is at most the lower limit of the deficits.
Choose a sequence with deficits at most \(2^{-j}\) at index \(j\).
The join of the tail from \(n\) has deficit at most \(2^{1-n}\) by finite joins and passage to the increasing limit.
Taking the meet of these decreasing tail joins gives a maximizer.
Joining all maximizers by the net of finite joins now gives the largest one.
The same reasoning applies to (4) for any fixed projection in place of \(q_0\).

Comparison with zero proves the dimension bound in (1).
For its rank bound write \(R\) for a maximizer and \(D=z(\mathcal A)R\) for the finite-dimensional acting algebra.
Take \(0\ne v\in D\) and a basis \(v w_1,\ldots,v w_r\) of \(vD\).
The common kernel inside \(R\) has invariant projection \(T\), since \(vD\) is a right ideal of \(D\).
The restriction from \(D\) to \(T\) has kernel containing \(vD\).
Using normalized ranks on the side in question, we have
\[
 r\,\operatorname{rk}(v)\ge\tau_{\rm side}(R-T)
            \ge (b_z(R)-b_z(T))/m\ge r/m .
\]
The first inequality bounds the rank of the column with entries \(v w_i\) by the sum of their ranks.
This gives the asserted rank upon multiplying by the original matrix size.

### Enlarging the test projections while keeping the maximizers

For either normalized algebra \(\mathcal R=\mathcal B,\mathcal C\), form
\[
       \widehat{\mathcal R}=\mathcal R*\mathcal D,\qquad
       \mathcal D=L^\infty(\{0,1\}^{\mathbb Z})
\]
with the fair Bernoulli product measure and the tracial free product over the scalars.
Use the [normal inclusions, free products and expectations of C1299 v1](../claims/Yin_C_A1299_v1.md#free-amalgamation-and-subalgebras).
The identity on \(\mathcal R\) and the shift on \(\mathcal D\) induce a trace-preserving automorphism of the free product by preservation of all joint star moments.
Its fixed algebra is \(\mathcal R\).
Indeed the orthogonal complement of \(L^2(\mathcal R)\) is spanned densely by alternating centered words containing at least one centered \(\mathcal D\)-letter, with all such letters depending on finitely many coordinates.
For two such words the inner product after shifting one word is zero for all sufficiently large shifts.
To see this, compare the letters from their first positions.
Different factor patterns give zero, and matching patterns give the product of the letter inner products by successively subtracting the trace of the two facing letters in the reduced word calculation.
A pair of centered cylinder letters has inner product zero after their coordinate sets become disjoint.
Density and unitarity give weak convergence to zero on this orthogonal complement.
Thus fixed elements agree with their expectation onto \(\mathcal R\).

Take the largest maximizer of (4) in \(\widehat{\mathcal C}\bar\otimes\widehat{\mathcal B}\), keeping the image of the **original** projection \(q_0\) in the definition of \(q(P,S)\).
Both separate shifts fix \(q_0\), hence preserve this largest pair.
The pair therefore belongs to the original factors.
Its \(q(P,S)\) belongs to \(\mathcal E\) as well, since the normal inclusion preserves meets.
All original intertwining identities remain valid after inclusion, by spectral calculus for supports and relative inverses, or by writing the affiliated entries as bounded fractions.
We only use these identities on subprojections of \(q_0\).

Write \(q=q(P,S)\) and now decrease \(P,S\) in the original factors to the least projections with \(q\le1\otimes P\) and \(q\le S\otimes1\), respectively.
These least projections exist by taking meets.
This leaves \(q\) unchanged, so the pair is still a maximizer even among the enlarged tests.
The two new projections are invariant.
For example
\[
 (1\otimes(1-P)x(a))q=(y(a)\otimes(1-P))q=0 .
\]
Thus the kernel of \((1-P)x(a)\) dominates \(P\) by minimality.
The same reasoning applies to \(S\).
With \(x_P(a)=x(a)P,\ y_S(a)=y(a)S\), we have
\[
                      (1\otimes x_P(a))q=(y_S(a)\otimes1)q.          \tag{5}
\]
If one action is zero, the other has kernel containing its entire selected projection by minimality again.
This proves (3) for the resulting pair.

For any projection \(L\le P\) in \(\widehat{\mathcal B}\), the kernel of \(1\otimes L\) inside \(q\) has projection \(q(P-L,S)\).
Comparison in (4) therefore gives
\[
             \operatorname{rk}((1\otimes L)q)
                   = f(P,S)-f(P-L,S)\ge\alpha\tau_{\mathcal B}(L).  \tag{6}
\]
Here and below the same trace symbols denote the extended traces.
There is an identical bound with \(K\le S\) in \(\widehat{\mathcal C}\) and \(\beta\tau_{\mathcal C}(K)\).
In particular, for nonzero actions in (5) let \(r_x,r_y\) be their respective normalized ranks.
The rank of (5) is at least \(\alpha r_x\) and \(\beta r_y\) by testing the initial supports in (6) and its counterpart.
Its range lies in the product of the two final supports, of trace \(r_x r_y\).
It follows that \(r_y\ge\alpha,\ r_x\ge\beta\).

### Separating independent actions

We give the small projection calculation explicitly.
In \(\widehat{\mathcal R}\) take a projection \(p\in\mathcal D\) of positive trace \(t\), and let \(F\) project in the trace Hilbert space onto words beginning in \(\mathcal D\).
For \(b\in\mathcal R\) centered, \(F b F=0\) since multiplication creates an initial \(\mathcal R\)-letter.
For \(p-t\) centered in \(\mathcal D\) the same reasoning, including the empty word, gives
\[
       (1-F)p(1-F)=t(1-F),\qquad \|(1-F)p\|=\sqrt t .
\]
Writing \(b=(1-F)b+F b(1-F)\) yields
\[
                \|p b p\|\le 2\sqrt t\,\|b\|.                       \tag{7}
\]
This uses the length-one reduced word decomposition as in [C1942](../claims/Yin_C_A1942_v1.md#tracial-free-products-and-two-elementary-bounds), with the attribution to Ricard and Xu in [R1909](../audits/reviews/Yin_R_A1909_v1.md#source-scope).

Suppose \(z_1,\ldots,z_k\in L^0(\mathcal R)\) are complex linearly independent, \(k\ge1\).
Set
\[
          c=\left(1+\sum_{j=1}^k z_j z_j^*\right)^{-1/2},
          \qquad b_i=c z_i .
\]
The \(b_i\) are bounded since \(\sum_i b_i b_i^*\le1\) by the functional calculus of the row times its adjoint.
They remain independent because \(c\) has an affiliated inverse.
The scalar matrix \(G=[\tau_{\mathcal R}(b_i b_j^*)]_{i,j=1}^k\) is positive definite by faithfulness.
For the column \(Z=(p c z_i)_{i=1}^k\), (7) applied to the centered entries shows
\[
        \| Z Z^*-[G_{ij}p]_{i,j=1}^k\|
          \le 2 k\sqrt t\,
                 \max_{i,j}\|b_i b_j^*-G_{ij}\| .
\]
Choose \(p\) of sufficiently small positive trace, for instance a cylinder of trace \(2^{-n}\), so that the right side is below the least eigenvalue of \(G\).
Then \(Z Z^*\) is invertible on the diagonal corner with \(k\) copies of \(p\).
Consequently the initial support \(L\) of \(Z\) has trace \(kt\) by polar decomposition with the **summed** trace on the output.
The choice of \(t\) can depend on the entire list.

### From the tests to the separate choices

Let \(T\le S\) be any invariant subprojection.
Suppose \(a_1,\ldots,a_k\in\mathcal A\) act by zero on \(T\) and the elements \(z_i=x_P(a_i)\) are linearly independent.
Apply the preceding calculation with \(\mathcal R=\mathcal B\).
Then \(L\le P\) since \(z_i P=z_i\).
The initial support identity for \(Z\) and (6) give
\[
        \operatorname{rk}((1\otimes Z)q)
         =\operatorname{rk}((1\otimes L)q)\ge\alpha kt .
\]
Indeed \(Z=ZL\) and its relative inverse recovers \(L\).
On the other hand, (5) makes entry \(i\) of this column equal to
\[
 (1\otimes p c z_i)q
       =(y_S(a_i)\otimes1)(1\otimes p c)q
       =(y_S(a_i)\otimes1)((S-T)\otimes p)(1\otimes p c)q .
\]
The last equality uses \(y_S(a_i)T=0\), \(y_S(a_i)S=y_S(a_i)\) and \(p^2=p\).
The entire column factors through one projection of trace \(\tau_{\mathcal C}(S-T)t\).
Canceling \(t>0\) yields
\[
                           \alpha k\le\tau_{\mathcal C}(S-T).        \tag{8}
\]
There is no uniform lower bound required on the trace used to separate the list.

If \(\alpha>0\), first set \(T=0\).
Every finite independent list in the algebra acting on \(S\) gives one on \(P\) by (3), so \(b_y(S)=b_x(P)\le1/\alpha\).
For general \(T\), the restriction homomorphism from the algebra acting on \(S\) onto that acting on \(T\) has kernel of dimension \(b_y(S)-b_y(T)\).
Choose lifts of a basis of that kernel and use (3) and (8) again to obtain
\[
          \alpha\big(b_y(S)-b_y(T)\big)\le\tau_{\mathcal C}(S-T).    \tag{9}
\]
When \(\alpha=1/m\), the value of (1) at \(S\) is therefore at least its value at \(S\wedge S_m\).
By supermodularity \(S\vee S_m\) is a maximizer, hence \(S\le S_m\).
Interchanging the factors in (5)–(9) proves \(P\le P_m\) when \(\beta=1/m\).
The calculation only uses equality of the two actions on \(q\), linear independence and annihilation, so the reversed multiplication on the second side causes no change.

Finally, comparison in (4) with the full pair gives
\[
 f(1,1)-f(P,S)\le
       \alpha(1-\tau_{\mathcal B}(P))+
       \beta(1-\tau_{\mathcal C}(S)).
\]
Taking \((\alpha,\beta)=(0,1/m),(1/m,0),(1/m,1/m)\) in turn proves (2) by the corresponding containments.
The last choice provides (3) with both rank bounds.
Since \(f(P,S)\le\tau_{\mathcal B}(P)\tau_{\mathcal C}(S)\), the size bounds follow.

### Consequences for kernels and lists

The projections in (1) increase with \(m\).
Indeed if \(R_m,R_n\) are the choices for the same action and \(n>m\), comparison of \(R_m\) with \(R_m\wedge R_n\) still favors \(R_m\) when the penalty decreases from \(1/m\) to \(1/n\), since \(b_z\) is monotone.
Supermodularity at \(n\) gives \(R_m\le R_n\).
Their join is the join of all invariant projections \(T\) having \(b_z(T)<\infty\).
In fact comparison with \(R_m\vee T\) gives
\[
           \tau_{\rm side}(R_m\vee T)-\tau_{\rm side}(R_m)
                       \le b_z(T)/m .
\]
Passage to the increasing limit proves the assertion by faithfulness.
In particular (2) and normality give the exact equality of projections
\[
                         q_0=\bigvee_m q(P_m,S_m).
\]
Thus a positive intertwiner dimension always has a positive part on a quotient and submodule with finite-dimensional acting algebras.

For a list \(X_j,Y_i\), \(1\le i,j\le n\), allow all coefficient algebras and matrix sizes \(d_j,e_i\) to vary.
If \(n\ge l^{2m+1}\) for an integer \(l\ge2\), there are \(l\) indices and a two-sided ideal \(I\) with
\[
                             \dim_{\mathbb C}\mathcal A/I\le m(2m+1)
\]
such that one can further restrict each selected quotient and submodule to be killed by \(I\), preserving **all** off-diagonal kernel projections of the separate choices.
Indeed let \(L_i\subseteq\mathcal A^*\) be the annihilator in the algebraic dual of the intersection of the two annihilator ideals for the separate choices at \(i\).
It has dimension at most \(2m\).
The [finite subspace selection of C1991](../claims/Yin_C_A1991_v1.md#simultaneous-restriction-of-the-algebra) gives a sum \(W\) of some of these spaces of dimension at most \(m(2m+1)\), and \(l\) other indices with \(L_i\cap L_j\subseteq W\) for distinct retained indices.
Its annihilator \(I\) in \(\mathcal A\) is an intersection of the indicated ideals and has codimension \(\dim W\).

For \(i\ne j\) retained, let \(q_{ij}\) denote the separate kernel projection and \(x'_j,y'_i\) the corresponding restricted actions.
Every scalar linear functional on the image of
\[
          a\longmapsto (1\otimes x'_j(a))q_{ij}
                       =(y'_i(a)\otimes1)q_{ij}
\]
pulls back to \(L_i\cap L_j\), so the map vanishes on \(I\).
On both sides take the common kernel of the actions of \(I\) inside the selected projection.
These projections are invariant because \(I\) is two-sided, including for the opposite action.
They still support \(q_{ij}\) by the displayed vanishing, proving the assertion.
Diagonal kernels can only decrease.

One can also retain the lower bounds on nonzero action ranks throughout the shorter list if one only requires the last error bound of (2) off the diagonal.
For each retained \(i\ne j\) take the pair \(P_{ij},S_{ij}\) from (3) for the original \(X_j,Y_i\).
Its kernel is a subprojection of \(q_{ij}\), so both of its least supporting projections lie under the preceding cuts killed by \(I\).
Use \(\bigvee_{i\ne j}P_{ij}\) for source \(j\) and \(\bigvee_{j\ne i}S_{ij}\) for target \(i\), with joins over retained indices.
These joins are invariant and killed by \(I\), and their off-diagonal kernels contain those for the respective pairs.
Any action nonzero on a join is nonzero on at least one of its constituent projections.
Its rank there gives the original lower bound \(d_j/m\) or \(e_i/m\) on the join.
Moreover the annihilator of the whole source list equals that of the whole target list, since both are the intersection of the pair annihilators in (3).

For [C1942 (12)](../claims/Yin_C_A1942_v1.md#three-common-coordinates-for-every-tracial-input), use \(\mathcal A=\mathbb C[C_2*C_3]\) and \(d=e=1\).
Take \(\mathcal N\) to be the normalized row algebra there and \(\mathcal M\) the opposite of the normalized column algebra.
Use the two row graph coefficients as generators for \(Y\) and the opposites of the two column graph coefficients as generators for \(X\).
They satisfy the required order relations on both sides.
The first graph coordinate identifies each intersection with the simultaneous intertwining kernel.
For a zero diagonal and normalized off-diagonal lower bound \(\delta>0\), take \(m=\lceil4/\delta\rceil\).
The retained entries have zero diagonal and off-diagonal dimension at least \(\delta/2\) in the original units, with common acting quotient of dimension at most \(m(2m+1)\).
Here the new representations live on projected modules, and one keeps the ambient traces on the corners.
Their actions can still have arbitrarily large multiplicities.
The argument neither assumes nor gives finite matrix approximation of the coefficients.
[C1966](../claims/Yin_C_A1966_v1.md#three-parallel-arrows) already retains the finite matrix length question with bounded common algebra dimension, as explained in [C1991](../claims/Yin_C_A1991_v1.md#a-common-action-on-a-long-list).
Thus the reduction removes the need to control images of arbitrarily large algebra dimension on long lists, leaving the compatibility of the representations of the common algebra across different indices unresolved.

## Current assessment

[Selected decision](#decision-reviewed-tracial-actions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T19:19 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Tracial statement (1)–(3) with both normalizations and all consequences for kernels and lists, including projected representations in the graph test. |
| argument | [Argument](#argument) | Both projection optimizations, shift enlargement, invariant supports, small free projection and estimates (4)–(9), joins, list selection and the application. |
| dependency | [C1991](Yin_C_A1991_v1.md#decision-reviewed-small-acting-algebras) | The two optimizations in finite dimensions, coordinate example testing the order and finite selection of subspaces in the algebraic dual. |
| dependency | [C1942](Yin_C_A1942_v1.md#decision-reviewed-tracial-cut) | Free product word convention and graph realization of the general tracial intersection problem in (12). |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Affiliated column, support and relative inverse identities. |
| dependency | [C997](Yin_C_A0997_v1.md#decision-reviewed-quiver-pairing) | The transposed opposite formulation giving the tensor kernel and its dimension. |
| dependency | [C1299](Yin_C_A1299_v1.md#decision-reviewed-simultaneous-inclusions) | Normal free product inclusions, alternating centered words and expectations. |
| dependency | [C1966](Yin_C_A1966_v1.md#decision-reviewed-extension-arrows) | The common three-arrow example for the limitation of the result. |
| support | [R1909](../audits/reviews/Yin_R_A1909_v1.md#source-scope) | Attribution of the reduced word estimate in the tracial cut. The proof of (7) uses the explicit decomposition here. |

### Decision reviewed-tracial-actions

| Field | Value |
| --- | --- |
| date | 2026-12-26T19:24 |
| status | proved |
| reason | I accept the two optimizations and the kernel and list conclusions. The shared algebra bound controls the dimension of the action. Its multiplicity is not bounded, as the three-arrow test already shows. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Tracial statement (1)–(3) with both normalizations and all consequences for kernels and lists, including projected representations in the graph test. |
| argument | [Argument](#argument) | Both projection optimizations, shift enlargement, invariant supports, small free projection and estimates (4)–(9), joins, list selection and the application. |
| dependency | [C1991](Yin_C_A1991_v1.md#decision-reviewed-small-acting-algebras) | The two optimizations in finite dimensions, coordinate example testing the order and finite selection of subspaces in the algebraic dual. |
| dependency | [C1942](Yin_C_A1942_v1.md#decision-reviewed-tracial-cut) | Free product word convention and graph realization of the general tracial intersection problem in (12). |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Affiliated column, support and relative inverse identities. |
| dependency | [C997](Yin_C_A0997_v1.md#decision-reviewed-quiver-pairing) | The transposed opposite formulation giving the tensor kernel and its dimension. |
| dependency | [C1299](Yin_C_A1299_v1.md#decision-reviewed-simultaneous-inclusions) | Normal free product inclusions, alternating centered words and expectations. |
| dependency | [C1966](Yin_C_A1966_v1.md#decision-reviewed-extension-arrows) | The common three-arrow example for the limitation of the result. |
| support | [R1909](../audits/reviews/Yin_R_A1909_v1.md#source-scope) | Attribution of the reduced word estimate in the tracial cut. The proof of (7) uses the explicit decomposition here. |
| review | [R1963](../audits/reviews/Yin_R_A1963_v1.md#finding) | Independent verification of the entire result including the two tracial enlargements, separation of independent affiliated maps, the exact join and both list choices. |
