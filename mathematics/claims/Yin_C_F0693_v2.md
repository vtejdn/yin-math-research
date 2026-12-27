---
author: Yin
---

# One finite observation system for every cyclic tuple of a given order

<a id="statement"></a>
## Uniformity in all channel coefficients

For the [singular evaluation question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) we give a version of [finite row recovery](Yin_C_F0622_v1.md#statement) with no restriction on the number of varying scalar parameters.
Fix integers \(l,g\ge1\) and \(0<\rho<1/2\).
Use square complex tuples \(A_0,\ldots,A_g\) of order \(l\) with a scalar row \(b\).
Suppose the following hold.

* There is an invertible substitution \(\sum_{j=0}^g A_j\otimes U_j\) with square auxiliary matrices of some common order, \(U_0=I\).
* For any subspace \(E\subseteq\ker b\), if \(\dim\sum_{j=0}^g A_j E\le\dim E\), then \(E=0\).

Call the second condition cyclicity.
In the presence of the first condition it says exactly that the only equal pair of row spaces with the target containing \(b\) is the full pair.
Indeed use their annihilators and the inequality \(\dim\sum A_j E\ge\dim E\) obtained from the substitution.
In particular \(b\ne0\).

There is one finite system of complex spaces and maps
\[
           D_j:V\longrightarrow H,\quad 0\le j\le g,\qquad
           T:V\longrightarrow L                                      \tag{1}
\]
depending only on \(l,g,\rho\).
Use Euclidean coordinates, \(K=\bigcap_{j>0}\ker D_j\), \(V_0=K^\perp,\ V_1=\ker T,\ P_0=\pi_{(D_0 K)^\perp},\ P_1=I\).
Then \(D_0\) is injective on \(K,\ K\cap\ker T=0\), and the [weighted dimension inequality](Yin_C_F0494_v1.md#statement) holds.
Explicitly, for all \(E_s\subseteq V_s\) not both zero and \(\rho\le v\le1-\rho\),
\[
 \begin{split}
      G_s&=P_s\left(D_0 E_s+\sum_{j>0} D_j(E_0+E_1)\right),\\
            (1-v)(\dim G_0-\dim E_0)+v(\dim G_1-\dim E_1)&>0 .         \tag{2}
 \end{split}
\]

For each of the above tuples and rows there are maps \(Y:\mathbb C^l\to V,\ Z:\mathbb C^l\to H,\ u:\mathbb C\to L\) satisfying
\[
        D_jY=ZA_j\quad(0\le j\le g),\qquad TY=u b,\qquad
                \max(\|Y\|,\|Z\|,\|u\|)=1.                           \tag{3}
\]
Every such normalized triple consists of injections.
The preimage of \(K\) under \(Y\) is precisely \(\bigcap_{j>0}\ker A_j\).
On any compact family satisfying the two conditions above, all three maps have uniformly bounded left inverses.
If the original noises have zero common kernel throughout that family, \(\pi_{K^\perp}Y\) also has a uniformly bounded left inverse.

In particular the [all-site bound with extra spaces](Yin_C_F0680_v1.md#statement) holds for any compact family as above with zero common noise kernel.
Use the same array hypotheses, common preparation, fraction \(\eta\) and \(\rho<\min(\eta/3,1/4)\) as there, and replace \(B_j(z),\ell(z)\) by \(A_j,b\).
The conclusion holds simultaneously over the whole family, including choices made using the array.
The space \(V'\) there is common to the family and one may use
\[
                     \dim V'\le C(1+\log n)^C(\dim U+\dim Z') .       \tag{4}
\]
Under the degree condition there the single factor \(C(1+\log n)\) still suffices.
No recovery of the original coordinates when the noises have a nontrivial common kernel is asserted by (4).

<a id="argument"></a>
<a id="boundary"></a>
## A joint minimum for two spaces of rows

The [earlier optimization](Yin_C_F0693_v1.md#second) attempted to control the unweighted boundary on auxiliary subspaces.
The [counterexample to its intermediate comparison](../audits/reviews/Yin_R_F0697_v1.md#finding) shows why the minimum with a penalty on dimension did not suffice.
Here the minimum includes both types of sites and the cross terms of their noise equations.
We deduce (2) directly.

Choose
\[
                        0<\nu<\min(\rho,1/(l+1)).
\]
Treat every entry of all the \(A_j\) and of \(b\) as an independent indeterminate.
Write \(F\) for the rational function field in these \(a=(g+1)l^2+l\) indeterminates over \(\mathbb C\).
In the construction of the finite spaces, dimensions and duals are over \(\mathbb C\).
Let \(U_r\) be the polynomials of total degree at most \(r\), with \(h_r=\binom{r+a}{a}\).
In the spirit of [the minimum over finite spaces on a curve](Yin_C_F0493_v1.md#minimum), choose \(r\) large enough for
\[
                    l(h_{r+1}-h_r)<\nu h_r .
\]
This is possible since \(h_{r+1}/h_r\to1\).

Write \(S=U_r b\), of dimension \(h_r\), and \(\mathcal Q=U_{r+1}^{1\times l}\).
Use all pairs \(Q_0,Q_1\subseteq\mathcal Q\) with \(S\subseteq Q_1\), without imposing any relation between the two spaces.
For such a pair set
\[
 \begin{split}
 R_s(Q_0,Q_1)
    &=\{w\in F^{1\times l}:w A_0\in Q_s,\
                          w A_j\in Q_0\cap Q_1\ (j>0)\},\\
 \partial_\nu(Q_0,Q_1)
    &=(1-\nu)(\dim Q_0-\dim R_0)+\nu(\dim Q_1-\dim R_1).
 \end{split}                                                         \tag{5}
\]
The two \(R_s\) have dimension at most \(\dim Q_s\) by invertibility of the generic drift.
The minimum of (5) exists since all four dimensions have finite ranges.
Choose a minimizing pair with least \(\dim Q_0+\dim Q_1\), using \(R_s\) for its spaces.

The trial \(Q_0=Q_1=\mathcal Q\) has value at most \(l(h_{r+1}-h_r)\) since both \(R_s\) contain \(U_r^{1\times l}\).
If \(Q_0=0\) then both \(R_s=0\) by invertibility of the generic \(A_1\), giving value at least \(\nu h_r\).
Thus \(Q_0\ne0\).

Put
\[
            N=\sum_{s=0,1}\sum_{j>0} R_s A_j\subseteq Q_0\cap Q_1 .
\]
We have
\[
              Q_0=N,\qquad Q_1=N+S,\qquad
              R_0\subseteq R_1,\qquad N=\sum_{j>0} R_1 A_j .         \tag{6}
\]
In fact first replace \(Q_0\) by \(N\).
All original noise images are still allowed in the intersection, so no rows are lost on type one.
On type zero the extra drift condition costs at most \(\dim Q_0-\dim N\) dimensions on \(R_0\).
Thus (5) cannot increase, and minimality of the total dimension gives \(Q_0=N\).
Similarly replacing \(Q_1\) by \(N+S\) does not increase (5).
This gives the second equality.
The inclusion of the \(R_s\) now follows from the drift condition, yielding the last assertion of (6).

<a id="dual"></a>
## Projecting the drift

To remove any observations not used by the equations, set
\[
               Q=N+R_1 A_0\subseteq Q_1,\qquad S'=S\cap Q .
\]
Then \(Q=N+S'\), by (6).
Use complex linear duals
\[
                V=Q^*,\qquad H=R_1^*,\qquad L=(S')^* .
\]
Let \(D_j\) be the dual of the multiplication \(R_1\to Q,\ w\mapsto w A_j\) and \(T\) the dual of the inclusion of \(S'\) into \(Q\).
In particular \(K=\operatorname{ann}_V N\) by (6).
The drift \(D_0\) is injective on \(K\) since \(Q=N+R_1 A_0\), and \(K\cap\ker T=0\) by \(Q=N+S'\).
In \(R_1\) we have
\[
             \operatorname{ann}_{R_1}(D_0 K)
                   =\{w\in R_1:w A_0\in N\}=R_0 .                   \tag{7}
\]
Thus testing a subspace of \(H\) on \(R_0\) computes its image dimension after projecting off \(D_0 K\).
Indeed the restriction map \(H\to R_0^*\) has kernel \(D_0K\) by (7).

<a id="gain"></a>
## The gain at the minimizing weight

Take the subspaces \(E_0,E_1\) in (2).
Define a smaller admissible pair
\[
 \begin{split}
         Q'_0&=\{q\in N:x(q)=0\text{ for every }x\in E_0\},\\
         Q'_1&=S+\operatorname{ann}_{Q}E_1\subseteq Q_1 .
 \end{split}
\]
The two codimensions in \(Q_0,Q_1\) are exactly \(\dim E_0,\dim E_1\).
For the first, restriction of \(K^\perp\) to \(N\) is injective.
For the second, \(Q+S=Q_1\) and \(S\cap Q=S'\subseteq\operatorname{ann}_Q E_1\) because \(E_1\subseteq\ker T\).
In particular \(Q'_1\cap Q=\operatorname{ann}_Q E_1\).

For each \(s\) let \(R'_s=R_s(Q'_0,Q'_1)\).
Then
\[
                         \dim R_s-\dim R'_s=\dim G_s .                \tag{8}
\]
For \(s=1\) test \(w\in R_1\).
Its drift is in \(Q\), so the new drift condition is exactly annihilation of \(D_0 E_1\).
For \(s=0\) test \(w\in R_0\).
Its drift is in \(N\), so the new drift condition is annihilation of \(D_0 E_0\).
For either type its noises are in \(N\), so membership in \(Q'_0\cap Q'_1\) is precisely annihilation of the images of both \(E_0\) and \(E_1\) under every \(D_j,\ j>0\).
By (7) the rank on type zero is the rank after its required projection.
This proves (8).

The difference of (5) between the new and original pair now equals
\[
             (1-\nu)d_0+\nu d_1,\qquad d_s=\dim G_s-\dim E_s .
\]
It is strictly positive whenever the \(E_s\) are not both zero, since equality at the minimum with smaller total dimension was excluded.

<a id="weights"></a>
## Larger weights and low-dimensional images

For every nonzero \(E\subseteq\ker T\), we have
\[
                      \dim\sum_{j=0}^g D_j E>\dim E .                \tag{9}
\]
Indeed take \(E_1=E,\ E_0=\pi_{K^\perp}E\).
Their dimensions agree because \(K\cap\ker T=0\).
The positive-index images agree, and the two drift images agree modulo \(D_0 K\).
Thus \(d_0\le d_1=\dim\sum_j D_j E-\dim E\), yielding (9).
For arbitrary \(E_0,E_1\) we therefore have \(d_1\ge0\), also when \(E_1=0\).
The weighted expression in (2) is affine in \(v\), strictly positive at \(\nu\) for nonzero pairs and nonnegative at one.
This proves (2) throughout the required range.

A second consequence is
\[
         \dim\sum_{j=0}^g D_j E\ge\dim E
                         \qquad(E\subseteq V,\ \dim E\le l).         \tag{10}
\]
Write \(W=\sum_jD_j E\).
If \(E\subseteq K\), injectivity of \(D_0\) suffices.
Otherwise take \(E_0=\pi_{K^\perp}E,\ E_1=0\).
The type zero image is the projection of \(W\) off \(D_0K\).
Since \(D_0(E\cap K)\subseteq W\), it follows that
\[
       d_0\le \dim W-\dim(E\cap K)-\dim E_0=\dim W-\dim E .
\]
Also \(d_1=\dim\sum_{j>0}D_j E\le\dim W\).
If (10) failed, \(d_0\le-1,\ d_1\le l\).
This would give \((1-\nu)d_0+\nu d_1\le-1+\nu(l+1)<0\), a contradiction.
Only this low-dimensional comparison is needed to prevent rank loss in (3).

<a id="specialization"></a>
## Specialization even at poles of the row bases

For numerical tuples and rows where all the finite evaluations are regular define
\[
  (Yx)(q)=q x,\qquad (Zx)(w)=w x,\qquad u(1)(f b)=f
\]
on \(Q,R_1,S'\), respectively, with evaluation of the rational functions on the right.
The last definition uses the unique multiplier of the generic row.
Regularity here requires only finitely many denominators to be nonzero, using fixed complex bases.
The maps satisfy the two linear identities of (3).
They are not all zero on a dense set, since a nonzero row in \(Q\) has a nonzero rational entry.
Nonzero complex polynomials have zero sets of empty interior by induction on the variables.
Normalize the three maps together.
At **any** prescribed numerical tuple and row, take limits of normalized maps along this dense set, passing to a subsequence by compactness.
This proves existence in (3) without requiring regularity of the chosen row bases at that tuple.

Now fix a tuple and row satisfying the two hypotheses, and take any normalized solution of (3).
By the substitution, the images of \(\ker Y\) under \(A_j\), which all lie in \(\ker Z\), together span at least \(\dim\ker Y\) dimensions.
Thus \(\operatorname{rank}Z\le\operatorname{rank}Y\).
Conversely all images of \({\rm ran}\,Y\) under the \(D_j\) lie in \({\rm ran}\, Z\).
By (10) applied to \({\rm ran}\,Y\), its joint image dimension is at least \(\operatorname{rank}Y\).
The two ranks are equal.
If \(u=0\), (9) applied to \({\rm ran}\,Y\) forces both ranks to be zero, contradicting normalization.
Hence \(u\ne0\) and \(\ker Y\subseteq\ker b\).
The equal dimensions of \(\ker Y,\ker Z\) and the image inclusions now force \(\ker Y=0\) by cyclicity.
Thus \(Z\) is injective too.
Testing \(D_jY=ZA_j\) for \(j>0\) gives the asserted preimage of \(K\).
Compactness of the normalized solution set over a compact family gives all the uniform lower bounds, since failure would give a noninjective limit at one of the tested maps.

<a id="array"></a>
## Simultaneous recovery with arbitrary coefficient dependence

Use a compact family as in (4), with zero common noise kernel.
The fixed finite system (1) and the uniformly bounded solutions (3) meet [the finite map criteria](Yin_C_F0680_v1.md#criteria), except for the degree requirement on the original tuple.
The stacked original noises have a uniform lower bound by compactness.
The first inverse there uses only the fixed finite system.
Its application to the original equations uses only (3), a left inverse of \(\pi_{K^\perp}Y\) and enlargement by the fixed channel matrix units, hence holds for all the original coefficients at once.
All noise estimates outside the first recovered sites are on the scalar letters, with the original coefficient bounds used only in the reconstruction.
In particular the [exterior iteration (5)](Yin_C_F0680_v1.md#exterior) uses the same fixed site maps and at most \(1+\log_2 n\) steps.

For completeness modify only [the dimension count](Yin_C_F0680_v1.md#dimension).
At any parameter choose a bounded left inverse of the stacked original noises and use that one throughout the iteration.
Take all its entries and the entries of all \(A_j\) as formal scalar variables, a fixed number.
Starting with the same two input vectors \(v_0,u_0\) there, the output depends linearly on them with matrix entries polynomial in these scalars of degree at most twice the number of steps.
Indeed each new entry uses one left inverse and at most one original coefficient in addition to the earlier expressions.
All site maps are common, including the projections off the translations.
Take the sum of the images of the coefficient matrices of these polynomials.
The number of monomials is \(O((1+\log n)^C)\) and the original domain dimension is at most \(C(\dim U+\dim Z')\).
This gives (4), with exactly the original error bound \(e^{C(\log n)^2}\) on the sum of the two discrepancies.
If the degree hypothesis there holds, its one-variable count applies directly.
No regularity of the choice of normalized triples in (3) enters any inverse or probability estimate.

## Current assessment

[Selected decision](#decision-joint-minimum-reviewed)

## Assessment history

### Decision joint-minimum-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T05:43 |
| status | open |
| reason | The simultaneous weighted minimum replaces the two boundary comparisons. Positivity at one small weight would also suffice to prevent loss of rank at all specializations. Independent review of the repair is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Uniform finite test](#statement) | One system for every cyclic tuple of the indicated order, bounded maps and the simultaneous estimate for compact families with injective stacked noises. |
| argument | [Proof](#argument) | Whole argument from the joint minimum through the reconstruction. |
| support | [Gain](#gain) | Difference of the joint objective on the two annihilators with the correct drift projection. |
| support | [Small images](#weights) | Strict gain in the observation kernel and prevention of rank loss up to the prescribed order. |
| support | [Specialization](#specialization) | Existence of normalized triples everywhere and full rank on the specified class. |
| support | [All sites](#array) | Independence of the finite inverse and the count of monomials in the channel entries. |
| support | [singular evaluation question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use for the Moore–Penrose problem. |
| support | [finite row recovery](Yin_C_F0622_v1.md#statement) | Comparison with finite recovery over a function field. |
| dependency | [weighted dimension inequality](Yin_C_F0494_v1.md#statement) | Projected dimension condition for the two sets of sites. |
| dependency | [all-site bound with extra spaces](Yin_C_F0680_v1.md#statement) | Array hypotheses, common ordinary preparation, input and observation errors and dimension convention. |
| support | [earlier optimization](Yin_C_F0693_v1.md#second) | Earlier attempted proof and location of the replaced argument. |
| support | [counterexample to its intermediate comparison](../audits/reviews/Yin_R_F0697_v1.md#finding) | The objection to the previous boundary comparison, with no use of that comparison here. |
| support | [the minimum over finite spaces on a curve](Yin_C_F0493_v1.md#minimum) | Minimum boundary approach for one spectral variable, for comparison. |
| dependency | [the finite map criteria](Yin_C_F0680_v1.md#criteria) | Exact finite estimates and the initial recovery using the auxiliary system, with uniform bounded channel maps. |
| dependency | [exterior iteration (5)](Yin_C_F0680_v1.md#exterior) | Site inverses, iteration count and error over all the ordinary sites. |
| dependency | [the dimension count](Yin_C_F0680_v1.md#dimension) | Two formal input vectors for the dimension count and the sharper bound under the original degree condition. |

### Decision joint-minimum-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T05:47 |
| status | proved |
| reason | The independent review verifies that the two annihilator tests measure precisely the losses in the new joint objective. It checks the projection identities, the small-weight rank argument and the simultaneous finite inverse. This closes the earlier objection for this version without the false intermediate inequality. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Uniform finite test](#statement) | One system for every cyclic tuple of the indicated order, bounded maps and the simultaneous estimate for compact families with injective stacked noises. |
| argument | [Proof](#argument) | Whole argument from the joint minimum through the reconstruction. |
| support | [Gain](#gain) | Difference of the joint objective on the two annihilators with the correct drift projection. |
| support | [Small images](#weights) | Strict gain in the observation kernel and prevention of rank loss up to the prescribed order. |
| support | [Specialization](#specialization) | Existence of normalized triples everywhere and full rank on the specified class. |
| support | [All sites](#array) | Independence of the finite inverse and the count of monomials in the channel entries. |
| support | [singular evaluation question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use for the Moore–Penrose problem. |
| support | [finite row recovery](Yin_C_F0622_v1.md#statement) | Comparison with finite recovery over a function field. |
| dependency | [weighted dimension inequality](Yin_C_F0494_v1.md#statement) | Projected dimension condition for the two sets of sites. |
| dependency | [all-site bound with extra spaces](Yin_C_F0680_v1.md#statement) | Array hypotheses, common ordinary preparation, input and observation errors and dimension convention. |
| support | [earlier optimization](Yin_C_F0693_v1.md#second) | Earlier attempted proof and location of the replaced argument. |
| support | [counterexample to its intermediate comparison](../audits/reviews/Yin_R_F0697_v1.md#finding) | The objection to the previous boundary comparison, with no use of that comparison here. |
| support | [the minimum over finite spaces on a curve](Yin_C_F0493_v1.md#minimum) | Minimum boundary approach for one spectral variable, for comparison. |
| dependency | [the finite map criteria](Yin_C_F0680_v1.md#criteria) | Exact finite estimates and the initial recovery using the auxiliary system, with uniform bounded channel maps. |
| dependency | [exterior iteration (5)](Yin_C_F0680_v1.md#exterior) | Site inverses, iteration count and error over all the ordinary sites. |
| dependency | [the dimension count](Yin_C_F0680_v1.md#dimension) | Two formal input vectors for the dimension count and the sharper bound under the original degree condition. |
| review | [Independent review](../audits/reviews/Yin_R_F0697_v2.md#finding) | Independent review of the joint minimum and the simultaneous recovery theorem for cyclic tuples, including closure of the previous objection. |
