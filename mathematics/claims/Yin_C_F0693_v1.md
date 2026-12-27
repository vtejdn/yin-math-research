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
## Two bounds for one finite space of rows

We first construct a system satisfying two stronger dimension bounds for
\[
                          d(E)=\dim\sum_{j=0}^g D_j E-\dim E .
\]
For a constant \(c>0\) to be fixed before a small \(\epsilon>0\), the bounds are
\[
 \begin{array}{ll}
       d(E)\ge c\dim E & (E\subseteq\ker T),\\
       d(E)\ge-\epsilon\dim E & (E\subseteq V).
 \end{array}                                                         \tag{5}
\]
The two optimizations below replace the one-variable minimum and saturation in [the construction on a curve](Yin_C_F0493_v1.md#minimum).

Treat every entry of all the \(A_j\) and of \(b\) as an independent indeterminate.
Write \(F\) for the rational function field in these \(a=(g+1)l^2+l\) indeterminates over \(\mathbb C\).
In this construction all subspace dimensions are over \(\mathbb C\) unless specified otherwise.
For a finite-dimensional subspace \(Q\subset F^{1\times l}\) set
\[
 R(Q)=\{w\in F^{1\times l}:w A_j\in Q\ (0\le j\le g)\},
 \quad \partial Q=\dim Q-\dim R(Q),\quad S(Q)=Q\cap F b .
\]
The generic drift \(A_0\) is invertible, so \(\partial Q\ge0\).
The boundary is invariant under multiplication by nonzero field elements.
It satisfies
\[
        \partial(Q_1+Q_2)+\partial(Q_1\cap Q_2)
                         \le\partial Q_1+\partial Q_2.                \tag{6}
\]
Indeed \(R\) preserves intersections, and the sum of the two \(R\) spaces is contained in the \(R\) space of the sum.
Also \(\partial Q'\le\partial Q+\dim(Q'/Q)\) for any enlargement \(Q'\).

For a fixed \(c>0\) call the following the first bound on \(Q\),
\[
        \partial H'-\partial Q\ge c\dim(Q/H')
                            \quad(S(Q)\subseteq H'\subseteq Q).       \tag{7}
\]
Here \(H'\) denotes a row subspace, unrelated to the output space \(H\).
The bound is invariant under nonzero scalar translates.
It is preserved by finite sums.
For two summands take \(H'\) in (7) for their sum, \(H_1=H'\cap Q_1\) and \(H_2=(H'+Q_1)\cap Q_2\).
They contain \(S(Q_i)\) respectively.
Applying (6) first to \(H',Q_1\) and then to \(H'+Q_1,Q_2\) gives
\[
  \partial H'-\partial(Q_1+Q_2)
         \ge(\partial H_1-\partial Q_1)+(\partial H_2-\partial Q_2).
\]
The two codimensions add to that of \(H'\), proving the assertion.

<a id="seed"></a>
### A space spanning the full row module over the field

Let \(U_r\) be the polynomials of total degree at most \(r\), with \(h_r=\binom{r+a}{a}\).
For \(c=1/(16l^2)\) and sufficiently large fixed \(r\), minimize
\[
                        \partial Q+c\dim Q
                 \quad\text{subject to } U_r b\subseteq Q .
\]
The trial \(Q=U_{r+1}^{1\times l}\) has boundary at most \(l(h_{r+1}-h_r)\), since \(R(Q)\) contains \(U_r^{1\times l}\).
The trial value is less than \(h_r/(2l)\) for large \(r\), as \(h_{r+1}/h_r\to1\).
A minimum is attained since this value bounds the dimension of any competitor doing as well, leaving only finitely many numerical possibilities.
A minimizer \(Q_*\) satisfies (7) by comparison with \(H'\) there.

We check that \(Q_*\) spans all rows over \(F\).
Put \(B=A_0^{-1}A_1\).
The subspace \(R(Q_*)A_0\subseteq Q_*\) has codimension \(\partial Q_*\), and multiplication by \(B\) takes it into \(Q_*\).
Successively require \(f b B^i\in R(Q_*)A_0\) for \(0\le i<l-1,\ f\in U_r\).
At each step the row is already in \(Q_*\), so the total cost is at most \((l-1)\partial Q_*<h_r\) complex conditions.
There is a nonzero \(f\) with \(f b B^i\in Q_*\) for all \(0\le i<l\).
These rows are independent over \(F\).
Indeed the determinant before multiplication by \(f\) is nonzero at \(A_0=I,\ A_1\) the upper shift and \(b\) the first coordinate.
This proves the spanning assertion, including \(l=1\).

Consequently finite sums of scalar translates of \(Q_*\) can have boundary divided by dimension arbitrarily close to zero.
Use \(W_k=U_k Q_*\), the complex span of these products.
Choose \(l\) rows independent over \(F\) from \(Q_*\) and express the standard rows in them.
Clearing denominators, there is a fixed nonzero polynomial \(f_0\) with \(f_0 U_{k-C}^{1\times l}\subseteq W_k\) for fixed \(C\) and large \(k\).
Hence \(R(W_k)\) contains \(f_0 U_{k-C-1}^{1\times l}\) by the degree of the generic coefficients.
Clearing the denominators of a fixed complex basis of \(Q_*\) gives \(\dim W_k\le l h_{k+C'}\).
Thus the boundary ratio tends to zero.
Each \(W_k\) satisfies (7) by the sum property.

<a id="second"></a>
### Loss on arbitrary subspaces

Take any \(\epsilon>0\) and set \(\lambda=c\epsilon/(1+c)\).
Choose \(k\) so large that \(\partial W_k-\lambda\dim W_k<0\).
Among subspaces of \(W_k\) satisfying (7), minimize
\[
                             \partial Q-\lambda\dim Q .
\]
Again there are finitely many possible values, and the minimum is negative, so \(Q\ne0\).
We claim
\[
             \partial H'-\partial Q\ge-\epsilon\dim(Q/H')
                              \quad\text{for all }H'\subseteq Q .      \tag{8}
\]

Suppose \(\partial H'<\partial Q\), and set \(r'=\dim(Q/H')\).
Among \(S(H')\subseteq J'\subseteq H'\) minimize \(\partial J'+c\dim J'\).
Then \(S(J')=S(H')\), so \(J'\) satisfies (7) and \(\partial J'\le\partial H'\).
The dimension cost \(s'=\dim((J'+S(Q))/J')\) is at most \(r'\), since \(S(Q)\cap H'=S(H')\subseteq J'\).
Applying (7) on \(Q\) gives
\[
 \begin{split}
      c\big(\dim(Q/J')-s'\big)
       &\le\partial(J'+S(Q))-\partial Q\\
       &\le\partial J'+s'-\partial Q .
 \end{split}
\]
The second minimization on \(Q\) gives
\[
          \partial Q-\partial J'\le\lambda\dim(Q/J') .
\]
With this choice of penalty the preceding two displays yield
\[
        \partial Q-\partial H'\le\lambda\dim(Q/J')
               \le\lambda(1+c)s'/c\le\epsilon r'.
\]
This proves (8).

<a id="dual"></a>
## The finite equations and the unobserved directions

Take \(V=Q^*,\ H=R(Q)^*,\ L=S(Q)^*\), using complex linear duals.
Use as \(D_j\) the duals of \(w\mapsto w A_j\) from \(R(Q)\) to \(Q\), and as \(T\) the dual of the inclusion of \(S(Q)\).
For \(E\subseteq V\) with annihilator \(H'\subseteq Q\), the annihilator of \(\sum D_j E\) inside \(R(Q)\) is precisely \(R(H')\).
Therefore
\[
                         d(E)=\partial H'-\partial Q .
\]
The condition \(E\subseteq\ker T\) means \(H'\supseteq S(Q)\).
Equations (7) and (8) prove (5).

Choose
\[
             0<\epsilon<\min\left(\frac1l,\
                    \frac{\rho c}{g(g+2)(1+c)}\right).
\]
Since a line in \(K\cap\ker D_0\) would have gain \(-1\), \(D_0\) is injective on \(K\).
A line in \(K\cap\ker T\) would have gain at most zero, also impossible.

For (2) put \(d_s=\dim G_s-\dim E_s\).
Let \(W=D_0 E_0+\sum_{j>0}D_j E_0\).
Use \(K'\subseteq K\) mapping bijectively under \(D_0\) onto \(W\cap D_0K\).
Since \(\dim K'\le(g+1)\dim E_0\) and \(E_0\cap K'=0\),
\[
      d_0\ge \dim W-\dim K'-\dim E_0
            =d(E_0+K')\ge-\epsilon(g+2)\dim E_0 .                    \tag{9}
\]
This uses only the part of the unobserved drift that meets the images of \(E_0\).
Charging all of \(K\) in (9) could destroy the inequality on small \(E_0\).

On type one we have
\[
          d_1\ge\max(c\dim E_1,\ \dim E_0/g-\dim E_1)
                \ge \frac{c}{g(1+c)}\dim E_0 .
\]
Indeed the stacked noise maps are injective on \(E_0\), so the sum of their ranges there has dimension at least \(\dim E_0/g\).
This gives (2) if \(E_0\ne0\), and the first bound for \(d_1\) suffices otherwise.

<a id="specialization"></a>
## Specialization even at poles of the row bases

For numerical tuples and rows where all the finite evaluations are regular define
\[
  (Yx)(q)=q x,\qquad (Zx)(w)=w x,\qquad u(1)(f b)=f
\]
on \(Q,R(Q),S(Q)\), respectively, with evaluation of the rational functions on the right.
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
By (5)
\[
 \operatorname{rank}Z\ge (1-\epsilon)\operatorname{rank}Y
                                      >\operatorname{rank}Y-1 .
\]
The two ranks are equal.
If \(u=0\), the first line of (5) applied to \({\rm ran}\,Y\) forces both ranks to be zero, contradicting normalization.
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

[Selected decision](#decision-universal-system-gap)

## Assessment history

### Decision universal-system-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T05:29 |
| status | open |
| reason | Two finite optimizations give separate gain and loss bounds before specialization. The specialization and uniform array application await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Uniform finite test](#statement) | One system for every cyclic tuple of the indicated order, bounded maps and the simultaneous estimate for compact families with injective stacked noises. |
| argument | [Proof](#argument) | Whole argument from the two finite optima through the reconstruction. |
| support | [Second optimization](#second) | Bound on dimension loss for every unobserved subspace. |
| support | [Specialization](#specialization) | Existence of normalized triples everywhere and full rank on the specified class. |
| support | [All sites](#array) | Independence of the finite inverse and the count of monomials in the channel entries. |
| support | [singular evaluation question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use for the Moore–Penrose problem. |
| support | [finite row recovery](Yin_C_F0622_v1.md#statement) | Equal pair of rows and comparison with finite recovery over a function field. |
| dependency | [weighted dimension inequality](Yin_C_F0494_v1.md#statement) | Projected dimension condition for the two sets of sites. |
| dependency | [all-site bound with extra spaces](Yin_C_F0680_v1.md#statement) | Array hypotheses, common ordinary preparation, input and observation errors and dimension convention. |
| support | [the construction on a curve](Yin_C_F0493_v1.md#minimum) | Minimum boundary approach for one spectral variable, for comparison. |
| dependency | [the finite map criteria](Yin_C_F0680_v1.md#criteria) | Exact finite estimates and the initial recovery using the auxiliary system, with uniform bounded channel maps. |
| dependency | [exterior iteration (5)](Yin_C_F0680_v1.md#exterior) | Site inverses, iteration count and error over all the ordinary sites. |
| dependency | [the dimension count](Yin_C_F0680_v1.md#dimension) | Two formal input vectors for the dimension count and the sharper bound under the original degree condition. |

### Decision universal-system-gap

| Field | Value |
| --- | --- |
| date | 2026-12-27T05:37 |
| status | open |
| reason | The independent review exhibits a smaller space with larger boundary inside the second minimizer. Comparing the penalized values does not justify the boundary comparison used to obtain (8). This leaves simultaneous gain and loss unproved here, including the specialization and array conclusions depending on them. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Uniform finite test](#statement) | One system for every cyclic tuple of the indicated order, bounded maps and the simultaneous estimate for compact families with injective stacked noises. |
| argument | [Proof](#argument) | Whole argument from the two finite optima through the reconstruction. |
| support | [Second optimization](#second) | Bound on dimension loss for every unobserved subspace. |
| support | [Specialization](#specialization) | Existence of normalized triples everywhere and full rank on the specified class. |
| support | [All sites](#array) | Independence of the finite inverse and the count of monomials in the channel entries. |
| support | [singular evaluation question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use for the Moore–Penrose problem. |
| support | [finite row recovery](Yin_C_F0622_v1.md#statement) | Equal pair of rows and comparison with finite recovery over a function field. |
| dependency | [weighted dimension inequality](Yin_C_F0494_v1.md#statement) | Projected dimension condition for the two sets of sites. |
| dependency | [all-site bound with extra spaces](Yin_C_F0680_v1.md#statement) | Array hypotheses, common ordinary preparation, input and observation errors and dimension convention. |
| support | [the construction on a curve](Yin_C_F0493_v1.md#minimum) | Minimum boundary approach for one spectral variable, for comparison. |
| dependency | [the finite map criteria](Yin_C_F0680_v1.md#criteria) | Exact finite estimates and the initial recovery using the auxiliary system, with uniform bounded channel maps. |
| dependency | [exterior iteration (5)](Yin_C_F0680_v1.md#exterior) | Site inverses, iteration count and error over all the ordinary sites. |
| dependency | [the dimension count](Yin_C_F0680_v1.md#dimension) | Two formal input vectors for the dimension count and the sharper bound under the original degree condition. |
| review | [Independent review](../audits/reviews/Yin_R_F0697_v1.md#finding) | Counterexample to the intermediate comparison and conditional verification of the remaining argument. |
