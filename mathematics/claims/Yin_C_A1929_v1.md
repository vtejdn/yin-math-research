---
author: Yin
---

# Simultaneous left and right deletions in the critical list

On 26 December 2026 UTC a delegated researcher for Yin obtained the interpolation and the projection restrictions for [A0003](../tasks/Yin_T_A0003_v3.md#contract) on [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
I checked this calculation and added bounds from characters of the full and shorter lists.
The argument concerns the first unresolved length in [C1924](Yin_C_A1924_v1.md#decision-reviewed-critical-lists).
For any two distinct positions one can interpolate the left and right parts of the answer by a single rational element using only the other positions.
Positions refer to occurrences, so equal group elements can still appear in the remaining list.
Even if the shorter kernel projections are rational, the projections that permit a change of one coefficient would have to be nonrational intersections of pairs of rational projections.
The two sorts of projections play different roles.

## Statement

Use the fixed marking, torsion-free group, \(M=\mathcal N(G)\), \(U=L^0(M)\), \(D_G\) and group trace \(\tau\) of C1924, with unnormalized matrix traces.
Write \(s_\ell(x)\) for the left support of \(x\) and \(s_r(x)\) for its right support.
All images, kernels and sums below are over \(U\).
A matrix is rational if its entries are in \(D_G\).
If either support of a rational matrix is rational, then so are its relative inverse and the other support, by [the relative inverse formula](Yin_C_A1924_v1.md#what-rational-projections-on-the-shorter-lists-would-imply).
In particular, applying a rational matrix to a module with rational projection preserves rationality of the image projection whenever the map is injective there.
Indeed compose the matrix with the initial projection, which is then its right support.
This also gives invariance of rationality of kernel projections under invertible rational changes of coordinates, using [matrix inversion](Yin_C_A0132_v1.md#argument) in both directions.

Suppose that \(u\notin D_G\) admits a solution of [the original equation (1)](../tasks/Yin_T_A0003_v3.md#contract) at \(k=m+1\), where \(m\) is the smallest total input rank for a nonzero commutator sum of ordinary rank one.
Use [C1924 (2)](Yin_C_A1924_v1.md#the-fixed-solution), [the changes at one position](Yin_C_A1924_v1.md#deleting-one-term-in-a-minimum-rank-solution) and [the critical dimensions (7) and (8)](Yin_C_A1924_v1.md#two-endpoint-bounds).
Thus the tensor is \(\delta u=\sum_t\Psi_{g_t}(l_t\otimes r_t)\).
Let \(P_i=1-q_i\) for the left side in C1924 and \(Q_j=1-q_j^{\mathrm{rev}}\) for the adjoint reversal.
In particular the allowed changes in the left coordinate \(l_i\) form \(Up_i\), and \(\tau(p_i)=\gamma\).
Write \(\beta_j=\tau(Q_j)\), so \(0<\gamma\le\beta_j<1\).

* For every \(i\ne j\) there is a rational \(v_{ij}\) using only the labels outside \(i,j\), with a tensor representation of \(\delta v_{ij}\) on this very sublist, such that
  \[
                   P_i u=P_i v_{ij},\qquad uQ_j=v_{ij}Q_j.              \tag{1}
  \]
  Every nonzero affine polynomial in \(v_{ij}\) is an affiliated unit.
  In particular if \(u\) is a projection and \(Q_j\) is rational, then \(\beta_j<\min\{\tau(u),1-\tau(u)\}\).
  For distinct \(i,j,h\),
  \[
       s_\ell(v_{ij}-v_{ih})=1-P_i,\qquad
       s_r(v_{ji}-v_{hi})=1-Q_i.                                        \tag{2}
  \]
* For each fixed \(i\) there are projections \(E_i^j\) for **all** \(j\), including \(j=i\), with
  \[
       \tau(E_i^j)=\beta_j,\qquad
       E_i^j\in D_G\ \Longleftrightarrow\ Q_j\in D_G,\qquad
       E_i^j\wedge E_i^h=p_i\notin D_G\quad(j\ne h).                       \tag{3}
  \]
  Each \(E_i^j\) belongs to the group von Neumann algebra on the list omitting position \(j\).
  The rationality equivalence is in the ambient \(D_G\).
  Thus rationality of the shorter projections at any two positions \(j,h\) forces
  \[
                              \beta_j+\beta_h<1+\gamma.                  \tag{4}
  \]
  In particular one commuting pair of the corresponding rational \(E_i^j,E_i^h\) would exclude the counterexample.
  All conclusions have their adjoint reversals with the two sides exchanged.

The projections in (3) will be given by left kernels of differences of rational elements.
For each fixed \(i\), all the differences have rational supports if all the \(Q_j\) are rational.

There is a further restriction on the orders seen by characters.
Write \(H=\langle g_t:1\le t\le k\rangle\) for the group of the actual list.
Let \(n_i\) denote the order of the class of \(g_i\) in the cyclic quotient of \(H\) obtained by killing all the other occurrences.
For \(j\ne i\), use \(n_{ij}\) for the analogous order when starting with the subgroup on the list **without** \(j\) and killing the remaining occurrences other than \(i\).
These orders are all finite, and
\[
           n_i\gamma\le\beta_i,\qquad
           n_{ij}\beta_j\le1,\qquad n_i\mid n_{ij}.                   \tag{C}
\]
If \(Q_i\) is rational the first inequality is strict.
Equality in the second forces \(Q_j\) rational.
The same assertions hold for the reversed list, with \(P\) replacing \(Q\) and the corresponding traces replacing \(\beta\).

## Argument

### Solving the equations outside two positions

Write \(F=[f_t]_t,\ J=[h_t]_t,\ C=[c_t]_t,\ D=[d_t]_t\) for the constant matrices of C1924, with \(C,D\) assembled from rows.
Use \(b_t=g_t c_t-d_t\) for row \(t\) of \(B\).
The coordinates of both endpoint spaces start with \(1,u\).
Thus the tensor identity gives
\[
           JC-FD=e_2e_1^*-e_1e_2^*,\qquad
           \operatorname{im}\binom C D=\ker(-\bar J,\bar F),            \tag{5}
\]
where bars omit the first two rows.
The second identity is the dimension argument of C1924 (7).
For columns \(w\in U^{m+2}\) it identifies \(Bw=0\) with \(K_0 r=0\) by \(r=Cw\) and \(Dw=\operatorname{diag}(g_t)r\), where \(K_0\) has columns \(\bar f_t g_t-\bar h_t\).
For \(Bw=0\) we have \(w_2=u w_1\) by \(lB=(-u,1,0,\ldots,0)\).

Put
\[
 \mathcal W_i=\{w:b_t w=0\ (t\ne i)\},\qquad
 \mathcal Z_j=\{w:Bw=0,\ c_jw=d_jw=0\},\qquad
 \mathcal Z_{ij}=\{w\in\mathcal W_i:c_jw=d_jw=0\}\quad(i\ne j).
\]
The graph identification sends \(\mathcal Z_j\) to the kernel of \(K_0\) with column \(j\) deleted, viewed inside \(U^k\) by inserting zero at \(j\).
Its dimension is \(\beta_j\) by the reversed (8).
Moreover \(w\mapsto w_1\) identifies \(\mathcal Z_j\) with \(Q_j U\).
Indeed, setting \(K=[f_t g_t-h_t]_t\), the reversed \(A\) of C1924 is obtained from \(K\) by deleting its first row.
By (5), \(Kr=(w_2,-w_1,0,\ldots,0)^{\mathsf T}\).
The reversed \(A_j\) thus sends the shorter kernel to \(-e_1 w_1\), and [the isomorphism in the proof of the first rationality assertion](Yin_C_A1924_v1.md#what-rational-projections-on-the-shorter-lists-would-imply) gives the claim.
The same proof and the constant graph identification show that the projection onto \(\mathcal Z_j\) is rational exactly when \(Q_j\) is rational.

We use two elementary consequences of [C167 v2](Yin_C_A0167_v2.md#statement) on the fixed marking, as in [C1924 (6)](Yin_C_A1924_v1.md#two-endpoint-bounds).
Systems with at most \(m-1\) labeled rows \(g_t c-d\) have integral rank even after adding constant rows, by taking adjoints and eliminating constants.
On \(m\) labeled rows a fractional rank must exceed \(m-1\), since a first fractional increment after discarding redundant rows must involve all \(m\) rows.
In particular deleting two columns from \(K_0\) leaves full column rank, since each single deletion has rank strictly between \(m-1\) and \(m\).

The equations for \(\mathcal Z_{ij}\) have \(m-1\) labeled rows and two constant rows.
Its dimension is an integer at least one, and imposing \(b_iw=0\) leaves dimension \(\beta_j<1\).
Hence \(\dim\mathcal Z_{ij}=1\).
In fact every constant row \(a\) outside \(\operatorname{span}_{\mathbb C}\{c_j,d_j\}\) takes \(\mathcal Z_{ij}\) isomorphically to \(U\).
Otherwise it vanishes there by integrality, so also on \(\mathcal Z_j\).
Restrict the \(m\) rows of \(B\) off \(j\) to the constant kernel of \(c_j,d_j,a\).
These three rows are independent by [the critical pair independence](Yin_C_A1924_v1.md#every-position-at-the-first-possible-rank) and the choice of \(a\).
In a constant basis of that kernel the restricted matrix would have \(m-1\) columns and kernel of dimension \(\beta_j\), giving the impossible rank \(m-1-\beta_j\).
In particular any nonzero combination of the first two coordinate functionals works by the same independence modulo those coordinates.
Also \(c_t\) works for \(t\ne j\), since vanishing of \(c_t\) on \(\mathcal Z_j\) would contradict full column rank of the double deletion of \(K_0\).

Let \(w^{ij}\) be the unique column in \(\mathcal Z_{ij}\) with first entry one.
The defining square system, including this normalization, is an affiliated unit by the preceding calculation.
Consequently \(w^{ij}\) has entries in the division closure of the subgroup on the list omitting \(i,j\).
Indeed invertibility of a subgroup matrix is unchanged on passing to the whole group by coset decomposition, and Gram elimination applies in that subgroup.
Set \(v_{ij}=w^{ij}_2\).
The unit assertion about its affine polynomials follows from the coordinate tests above.
Since \(\mathcal Z_j=w^{ij}Q_jU\), we have \(uQ_j=v_{ij}Q_j\).
If \(u\) is a projection and \(Q_j\) is rational, \(v_{ij}Q_j\) and \((1-v_{ij})Q_j\) have rational image projections, both of trace \(\beta_j\), dominated respectively by \(u\) and \(1-u\).
Equality with either upper bound would make \(u\) rational, proving the strict bound.

Apply this construction to the adjoint reversal with the roles of \(i,j\) interchanged and take adjoints.
This gives a row \(\lambda\) starting with one, with \(\lambda f_i=\lambda h_i=0\) and \(\lambda h_t=\lambda f_t g_t\) off \(j\).
It satisfies \(P_i u=P_i\lambda_2\).
Contract (5) with \(\lambda,w^{ij}\).
At \(i\) the left pair vanishes, at \(j\) the right pair vanishes, and at every other position the two products cancel.
Thus \(\lambda_2=w^{ij}_2\), proving (1).
The same calculation with the two factors kept separate gives
\[
         \delta v_{ij}=\sum_{t\ne i,j}
            \Psi_{g_t}\big(\lambda f_t\otimes c_t w^{ij}\big).
\]

### The projection governing a change at one position

Fix \(i\) and choose \(j,h\) distinct from each other and from \(i\).
Such choices exist by the independence of a pair in \(m\) coordinates.
By [full column rank of \(A_i\)](Yin_C_A1924_v1.md#every-position-at-the-first-possible-rank), the space \(\mathcal W_i\) has dimension two.
The two columns \(w^{ij},w^{ih}\) form a basis, since testing at \(c_j,c_h\) gives a matrix with zero diagonal and affiliated units off the diagonal.
Thus the part of \(\mathcal W_i\) with first entry zero is freely generated by \(z=w^{ij}-w^{ih}\).
Put
\[
                  T=b_i z,\qquad \Delta_j=b_i w^{ij}.
\]
The right support of \(z\) is one.
In this paragraph \(\Delta_j\) depends on \(i\) as well.

We have \(s_\ell(z_2)=1-P_i\).
Indeed the columns with first entry zero in \(\mathcal W_i\), after removing that entry, are \(\ker A_i^*\).
The image of their first remaining coordinate is \(e_1^*\ker A_i^*\), with projection \(s_r((I-A_iA_i^{[-1]})e_1)=q_i\) by [C1924 (5)](Yin_C_A1924_v1.md#deleting-one-term-in-a-minimum-rank-solution).
This proves the first equality in (2), and the reversed construction with \(\lambda_2=v_{ij}\) gives the other.

The image of \(b_i\) on \(\mathcal W_i\) equals \(TU\).
Indeed one may subtract the original column solving \(Bw=0,\ w_1=1\), multiplied on the right by the given first entry.
The image equals \((1-p_i)U\).
To see this, remove the first column of \(B\) to obtain \(B'\) as in C1924.
Then \(e_i x\in\operatorname{im}B'\) precisely for \(x\in TU\), by the description using \(z\).
This is equivalent to \(y_i x=0\) for every row \(y\) with \(yB'=0\), by the projection onto the image complement.
The possible \(y_i\) form \(Up_i\), giving the equality.

If \(p_i\) were rational, \(T\) would have rational relative inverse.
Since \(\Delta_j\in TU\), the rational column
\[
                          w^{ij}-zT^{[-1]}\Delta_j
\]
would solve \(Bw=0\) with first entry one.
Its second entry would be \(u\), a contradiction.
This proves \(p_i\notin D_G\), without assuming rationality on either shorter list.

### Pairwise intersections of the shorter projections

Write, for \(j\ne i\),
\[
          x_j=(d_i w^{ij})(c_i w^{ij})^{-1},\qquad
          E_i^j=1-s_\ell(g_i-x_j).
\]
Here \(x_j\) depends on \(i\) and uses neither position \(i\) nor position \(j\).
The right factor in \(\Delta_j=(g_i-x_j)c_i w^{ij}\) is a unit.
Also \(\ker\Delta_j=Q_j U\) by the description of \(\mathcal Z_j\).
Hence \(\tau(E_i^j)=\beta_j\), and \(E_i^j\) is rational exactly when \(Q_j\) is.
Since \(w^{ij},w^{ih}\) span \(\mathcal W_i\), we have
\[
              (g_i-x_j)U+(g_i-x_h)U=(1-p_i)U.                         \tag{6}
\]

For \(j,h\) as above put \(E_i^i=1-s_\ell(x_j-x_h)\).
This is independent of \(j,h\).
In fact the image of \(w\mapsto(c_iw,d_iw)^{\mathsf T}\) on \(\mathcal W_i\) has columns
\[
                          \begin{pmatrix}1&1\\ x_j&x_h\end{pmatrix}
\]
as generators in the basis obtained by normalizing each of \(w^{ij},w^{ih}\) to have \(c_i\)-value one.
Its intersection with the second coordinate is exactly \(0\oplus (x_j-x_h)U\).
The kernel in \(\mathcal W_i\) is \(\mathcal Z_i\), of dimension \(\beta_i\), and in the normalized coordinates it consists of \((a,-a)^{\mathsf T}\) for \(a\in\ker(x_j-x_h)\).
These identifications are rational injections in both directions on the relevant submodules.
For the inverse coordinates one may use the relative inverse of the two normalized basis columns together, since they have full column rank.
Thus \(E_i^i\) has trace \(\beta_i\) and is rational precisely when \(Q_i\) is.
The description by subgroup matrices proves the claimed subgroup membership for every \(E_i^j\).
In (6) replacing either summand by \((x_j-x_h)U\) preserves the sum by subtraction.
Taking complements now proves all pairwise meets in (3).

Finally, if \(E_i^j,E_i^h\) are rational, the complementary ranges in (6), or in its version using \(E_i^i\), must have nonzero intersection.
Otherwise addition is injective on their external direct sum, with rational initial projection, so its image projection \(1-p_i\) is rational.
The intersection has dimension \((1-\beta_j)+(1-\beta_h)-(1-\gamma)\), proving (4).
Commuting rational projections have rational meet by multiplication.

The nonrational meet in (3) concerns the coordinate changes \(p_i\).
It does not settle whether the common meet of the residual projections \(1-P_i\) in C1924 can be nonzero.
The argument needs a rational projection onto the sum in (6) to recover \(u\) by this inversion, and having rational projections onto its separate summands leaves this step open.

### Character orders on the two lists

We use the [character operation of C167 v2](Yin_C_A0167_v2.md#an-isolated-label-of-finite-character-order) separately on the group of the full list and on the relevant subgroups.
All the operators \(x_j,E_i^j,p_i\) for the calculation at \(i\) are over \(H\), by their formulas.
In particular \(p_i\) is the meet in (3).
Kernel dimensions can be computed before or after subgroup inclusion by right coset decomposition.

First work over \(H_j=\langle g_t:t\ne j\rangle\) with \(j\ne i\).
Use the rational multiplier \(A=x_j g_i^{-1}\) and put \(T=A^*\).
The image \(E_i^j U\) is the kernel of \(I-T\) on affiliated columns, since \(g_i-x_j=(1-A)g_i\).
A unitary character trivial on all remaining labels except \(g_i\) acts by a trace-preserving automorphism of the subgroup algebra, implemented on the group basis by multiplication by the character.
It fixes \(x_j\), which is defined on the list omitting both positions, and sends \(T\) to \(\zeta T\) when the character sends \(g_i\) to \(\zeta\).
Thus the image of \(E_i^j U\) under this operation over the subgroup is an eigenspace for the value \(\zeta^{-1}\), of dimension \(\beta_j\).

The possible \(\zeta\) are all \(n_{ij}\)-th roots of unity for finite order, and the full circle for infinite order.
For any finite list of distinct values the corresponding eigenspaces have internal direct sum by interpolation polynomials in \(T\).
The trace dimensions add by polar decomposition on the sum map from the external direct sum of the submodules.
Since \(\beta_j>0\), this proves \(n_{ij}<\infty\) and \(n_{ij}\beta_j\le1\).
The quotient defining \(n_i\) is an image of the one defining \(n_{ij}\), by the restriction of the map on \(H\), giving the divisibility.

If \(n_{ij}\beta_j=1\), the direct sum spans the whole module.
The Lagrange polynomial in \(T\) selecting the value one therefore has image \(E_i^j U\).
It is a rational idempotent.
For any rational idempotent \(Z\), its image projection is rational since
\[
             ZZ^*\big(ZZ^*+(1-Z^*)(1-Z)\big)^{-1}
\]
is that projection, by complementary supports of the two positive summands.
Thus \(E_i^j\) is rational, and so is \(Q_j\) by (3).

Now twist by the characters of \(H\) corresponding to the \(n_i\) possible values.
The submodule \(p_iU\) lies in \(E_i^j U\) and also in \(E_i^i U\).
The projection \(E_i^i\) is fixed under these twists since its formula omits \(i\).
The \(n_i\) images of \(p_i U\) therefore form a direct sum inside \(E_i^i U\), lying in the respective distinct eigenspaces of the same \(T\).
This gives \(n_i\gamma\le\beta_i\).
At equality they span \(E_i^i U\).
The interpolation polynomial selecting one for these \(n_i\) eigenvalues, applied after \(E_i^i\), then gives an idempotent with image \(p_iU\).
If \(Q_i\) is rational, so is \(E_i^i\) by (3), and the rational idempotent would imply rationality of \(p_i\), a contradiction.
This proves (C) and the strictness, including the case \(n_i=1\).
Inverting the marking preserves the cyclic orders and the argument applies to the adjoint reversal.

## Current assessment

[Selected decision](#decision-reviewed-critical-interpolation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T09:03 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Critical deletion, interpolation, supports and rationality, common meets, character orders and reversed assertions. |
| argument | [Argument](#argument) | Calculations through (1)–(6), the shorter subgroup realizations and (C). |
| dependency | [C1924](Yin_C_A1924_v1.md#decision-reviewed-critical-lists) | Critical dimensions, endpoint maps, allowed changes, shorter kernel identifications and supported inverses. |
| dependency | [C132](Yin_C_A0132_v1.md#decision-maximal-fiber) | Matrix inversion on affiliated units by Gram elimination. |
| dependency | [C167 v2](Yin_C_A0167_v2.md#decision-prescribed-list-rank-increments) | Rank conclusions on shorter lists and the use of character actions. |

### Decision reviewed-critical-interpolation

| Field | Value |
| --- | --- |
| date | 2026-12-26T09:08 |
| status | proved |
| reason | I accept the simultaneous interpolation, the nonrational meet and the two cyclic order bounds at the first possible rank above the threshold. This does not decide whether a critical deletion counterexample exists. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Critical deletion, interpolation, supports and rationality, common meets, character orders and reversed assertions. |
| argument | [Argument](#argument) | Calculations through (1)–(6), the shorter subgroup realizations and (C). |
| dependency | [C1924](Yin_C_A1924_v1.md#decision-reviewed-critical-lists) | Critical dimensions, endpoint maps, allowed changes, shorter kernel identifications and supported inverses. |
| dependency | [C132](Yin_C_A0132_v1.md#decision-maximal-fiber) | Matrix inversion on affiliated units by Gram elimination. |
| dependency | [C167 v2](Yin_C_A0167_v2.md#decision-prescribed-list-rank-increments) | Rank conclusions on shorter lists and the use of character actions. |
| review | [R1895](../audits/reviews/Yin_R_A1895_v1.md#finding) | Independent review of the complete argument with all three dependency scopes. |
