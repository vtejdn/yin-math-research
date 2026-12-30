---
author: Yin
---

# An interval test for the determinant with arbitrary double coset stabilizers

On 30 December 2026 UTC I extended the [interval test in v1](Yin_C_A2517_v1.md#statement) for Yin on [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
The two uses of finite stabilizers are separate.
[C2516 v2](Yin_C_A2516_v2.md#statement) removes the restriction in splitting the outputs.
To recover the equations over the right subgroup, I replace the finite coefficient array of v1 by initial projections on copies amalgamated over the stabilizer.
The costs of these copies can be charged before testing the right subgroup.
The earlier estimate in v1 uses fewer auxiliary tests at individual thresholds when the stabilizers are finite.

## Statement

Let \(G\) be a discrete group with left regular representation, \(M_G\) its group von Neumann algebra, \(U_G\) its affiliated ring and \(\mathrm t\) the regular trace summed on matrix diagonals.
Use the same notation on subgroups, with \(E_H\) denoting Fourier restriction to \(H\).
Use the inverse between the supports extended by zero, denoted by \(\dagger\).
Write
\[
 b_V(t)=\mathrm t\mathbf1_{(0,t]}(|V|),\quad
 N_V(t)=\mathrm t\mathbf1_{(t,\infty)}(|V|),\quad
 L_-(V)=\int_0^1 b_V(t)\,\frac{dt}{t}.
\]
Thus zero is omitted from the logarithm, and \(\operatorname{rk} V=N_V(0)\).

Take \(A\in M_{m,n}(\mathbb ZG)\) and a finite list \(M_v\in M_{n,l_v}(\mathbb ZG)\).
Take a subgroup \(K\), subgroups \(H_v\) each with a locally indicable subgroup of index at most \(j\), and unions \(\Omega_v\) of double cosets \(H_v xK\).
Let \(\mathcal V_v\) be the closure in measure of finite complex sums on \(\Omega_v\).
Local indicability means that each nontrivial finitely generated subgroup maps onto the infinite cyclic group.
As in [v1 (1)](Yin_C_A2517_v1.md#supports-and-equations), remove zero products and write
\[
    AM_v=L_v D_v=\sum_i a_{vi}D_{vi},\qquad
    D_v=\operatorname{col}_i D_{vi},\quad L_v=[\,a_{vi}I_m\,]_i,
\]
with \(D_{vi}\) over \(\mathbb ZH_v\) and pairwise distinct \(a_{vi}H_v\) for each \(v\).

Impose [C2516 v2](Yin_C_A2516_v2.md#statement) on the list
\[
   (a_{vi}H_v a_{vi}^{-1},\,a_{vi}\Omega_v)_{v,i}
\]
with right subgroup \(K\).
Thus the two types of graphs have the stated colorings of bound \(d\), any two of the translated supports share at most \(b\) left \(K\)-cosets, and the left groups at distinct indices intersect in finite groups of order at most \(j\).
There is **no** condition on \(H_v\cap gKg^{-1}\).

Fix \(b,d,j\), the sizes and number of the given matrices, and bounds on their numbers of occupied pairs of position and group label.
Take \(B\ge2+|A|_1+\sum_v|M_v|_1\) using the absolute coefficient sum.
For \(u\ge2\) take the same deficit as in v1,
\[
 \begin{split}
 \Delta(u)&=\inf\left(\operatorname{rk} A
           -\mathrm t\mathbf1_{(1,u]}(|A(X+E)|)\right),\\
 X&=\sum_v M_v Z_v,\qquad Z_v\in M_{l_v,q}(\mathcal V_v),\qquad
 E\in M_{n,q}(M_G),\quad\|E\|\le u .                              \tag{1}
 \end{split}
\]
Take all finite \(q\ge1\).
The deficit is nonnegative and nonincreasing.

There is an integral matrix \(C_0\) over \(K\) of bounded sizes and term count with \(|C_0|_1\le B^c\).
There is also a bounded list \(\mathcal W\) of bounded matrices over group von Neumann algebras of locally indicable groups, with bounded sizes.
They satisfy
\[
 \begin{split}
   \Delta(u)&\le b_A(2/u),\qquad
   \sum_{W\in\mathcal W} L_-(W)\le c\log B,\\
   b_A(t^3/(B^c u))
     &\le\sum_v b_{D_v}(t)+\sum_{W\in\mathcal W} b_W(t)
                  +b_{C_0}(t)+c\Delta(u) \qquad(0<t\le1).             \tag{2}
 \end{split}
\]
All tests are chosen before \(u,t\) and the trial in (1), with constants depending only on the fixed bounds.
An empty system may be padded by zeros.
In particular
\[
  \boxed{\quad
  \int_2^\infty\Delta(u)\,\frac{du}{u}\le L_-(A)
       \le c\left(\log B+L_-(C_0)+\int_2^\infty\Delta(u)\,\frac{du}{u}\right).
  \quad}                                                            \tag{3}
\]
If \(K\) also has a locally indicable subgroup of bounded index, absorb \(L_-(C_0)\) into the logarithmic term at the cost of dependence on that index bound.
If \(A^\dagger=X+Y\) with \(X\) in the measure closure of the allowed sums at \(q=m\), then the integral of \(\Delta\) is at most \(2\mathrm t\log^+|Y|\), with \(\log^+0=0\).

Suppose all \(H_v\) and \(K\) have torsion-free abelian subgroups of index at most \(j\).
Then for fixed \(c_1,\beta>0\) depending only on the bounds above,
\[
           b_A(1/(B^{c_1}u^3))\le c_1 u^{-\beta}+c_1\Delta(u).
                                                                    \tag{4}
\]
In this case we can take the infimum in (1) also over all such data, varying even with \(u\), with the same bounds and \(B\).
Then (3) holds with this smaller deficit and without the \(C_0\) term.

## Argument

### What is needed from the coefficient equations

Use [C2516 v2](Yin_C_A2516_v2.md#decision-reviewed-arbitrary-stabilizers) with its constant independent of \(q\).
For a trial in (1) write \(a\) for the deficit before taking the infimum.
The image \(A(X+E)\) has count at most \(a\) above \(u\).
Removing \(AE\) increases the threshold by at most \(Bu\), so \(N_{AX}((1+B)u)\le a\).
The summands \(a_{vi}D_{vi}Z_v\) have the required supports in measure.
Undo their translations after splitting as in [v1 (10)](Yin_C_A2517_v1.md#from-a-trial-to-small-singular-values).
This gives
\[
       D_v Z_v=R_v+J_v Y_v,\qquad \sum_v L_v J_v Y_v=0,\qquad
                    \sum_v N_{R_v}(B^c u)\le c a .                  \tag{5}
\]
Here \(J_v\) inserts blocks \(x I_m\) into the row \(i\) of blocks, one per coset \(xK\) for which \(a_{vi}xK\) is shared with another index.
These lists are bounded and fixed.
The unknowns \(Y_v\) are over \(U_K\).
The sum vanishes by the zero-sum changes in C2516 v2.
As throughout, \(c\) can be increased in terms of the fixed bounds.

Put \(P_v=I-D_v D_v^\dagger\).
We need equations over \(K\) which imply for each solution \(y\)
\[
                 \sum_v L_v J_v y_v=0,\qquad
                 P_v J_v y_v=0\quad\text{for all }v.                \tag{6}
\]
In the first equation read the coefficients on separate left \(K\)-cosets as in v1.
This gives integral equations and is exact on the \(Y_v\).
For the others we have only \(P_v J_vY_v=-P_v R_v\).
We will control the counts of their coefficient outputs using these residuals.

### Passing to a locally indicable left group

Fix \(v\), and use a normal locally indicable subgroup \(H\lhd H_v\) of index at most \(j!\).
Take the kernel of the permutation action on the cosets of the given subgroup.
Use the regular representation on the left cosets of \(H\) in \(H_v\).
Each integral matrix on \(H_v\) used here becomes an integral matrix on \(H\) of boundedly increased sizes and term count, multiplying the coefficient sum by at most \(j!\).
The matrix of \(P_v\) is obtained from the matrix of \(D_v\) by the same relative inverse and arithmetic.
This follows directly by the unitary identification of the Hilbert spaces, including both supports.

In particular each entry of \(P_v\) has an expansion \(\sum_\rho \rho p_\rho\) over the left coset representatives, read from the column of the identity coset.
Here \(p_\rho\) are bounded entries of matrix expressions on \(H\), formed with integers, group labels, arithmetic, adjoints and relative inverses.
The formulas have bounded size and the scalar integer parameters are bounded by \(B^2\).
Consequently the expression \(P_v J_vY_v\) splits into a bounded list of parts, one on each relevant \(H g K\), of the form
\[
                        T_g=V_g g B_g Y_v .                             \tag{7}
\]
In this formula terms \(\rho p_\rho x\) are written as \((\rho p_\rho\rho^{-1})h g k\) when \(\rho x=h g k\).
Conjugation preserves \(H\) and carries the expression to one on the conjugated labels.
Here \(B_g\) is a matrix over \(\mathbb ZK\) selecting and translating the corresponding rows, allowing repetitions.
Use one column of \(V_g\) for each term before collection, with its remaining row positions zero.
All \(V_g\) are bounded regular expressions over \(H\) of bounded format.
The sum of these parts is the original output.

The coloring for \(\Omega_v\) first follows by undoing one \(a_{vi}\) on the first vertices.
Refining the left group \(H_v\) to \(H\) multiplies the bound by at most \(j!\), since each first vertex splits into at most \(j!\) vertices, and an edge keeps its color.
Therefore [C2159 (2)](Yin_C_A2159_v1.md#bounds-on-the-given-support) separates (7) with
\[
                 \sum_g N_{T_g}(c s)\le c N_{P_v J_vY_v}(s).
                                                                    \tag{8}
\]
This holds for the affiliated variables in (7) by the product assertion in that result.
All these uses involve only actual terms on the indicated double cosets.

### Recovering one equation over the intersection

Write \(K'=gKg^{-1}\), \(L=H\cap K'\) and \(Z=g B_gY_v g^{-1}\), so \(T_g g^{-1}=V_g Z\).
The graph on \(H g K\) corresponds to the pair \(H,K'\) as in C2159.
We have a common bound for its coloring.

Let \(r\) be the number of columns of \(V_g\), omitting an empty list.
In the amalgam \(H_* = *_{L,\,i=1}^{r} H_i\) of \(r\) copies of \(H\) over \(L\), stack the copies of \(V_g\) as
\[
                   W=\operatorname{col}_{i=1}^{r} (V_g)_i.
\]
Write \(p=V_g^\dagger V_g\).
By [C1596 (2)](Yin_C_A1596_v1.md#statement) with trivial normal subgroup, base group \(H\), coefficient ring \(\mathbb Z\), index bound one and expression \(V_g^*\),
\[
                Q=s(E_L(p))=\bigvee_i p_i=W^\dagger W .             \tag{9}
\]
Here \(s\) denotes positive support, and the last equality holds because the kernel of the stack is the intersection of its kernels.
Part 2 of that result expresses \(Q\) over \(L\) by finitely many alternatives of bounded format on the original integer parameters and words in the original group letters that belong to \(L\).
The choices use only word memberships.
The group \(H_*\) is locally indicable by the fold with free kernel in [C1596](Yin_C_A1596_v1.md#central-ranks-and-copies).
Use [C1597 (2)](Yin_C_A1597_v1.md#statement) on \(W^*W\), a positive form with weight the identity on this group.
Its negative logarithmic integral is \(2 L_-(W)\), proving the logarithmic bound for the list of these stacks.
There are only boundedly many expression formats because the slots, indices and numbers of labels are bounded.
In particular the bound is independent of \(q\).

Work now in \(H_* *_L K'\).
Each pair \(H_i,K'\) generates its own free product over \(L\) by normal form and has coloring bound one.
[C2156 (3)](Yin_C_A2156_v1.md#comparisons) transfers the upper counts from \(V_g Z\) to every \((V_g)_i Z\), with the **same** \(Z\).
Thus \(N_{WZ}(c s)\le c N_{T_g}(s)\), by cutting each block and stacking.
The identity \(QZ=W^\dagger WZ\) and the upper count for a product give
\[
                   N_{Q Z}(c s/t)\le b_W(t)+cN_{T_g}(s).             \tag{10}
\]
The left side is computed entirely on \(K'\) by (9), so it has the same value in the original group.
Also \(V_g Q=V_g\) in the original \(H\), since \(p\le Q\) in the first copy and \(Q\) belongs to \(M_L\).
Thus imposing
\[
                         (g^{-1}Qg) B_g y_v=0                         \tag{11}
\]
over \(K\) implies \(V_g g B_g y_v=0\) in \(G\).
This use of the support and of the transported product requires no identification of inverses between different ambient groups.

### An integral system and the counts

Adjoin variables to realize the graph of every left hand side in (11) over \(K\), then impose that the output equals zero.
Keep the first equations of (6).
This gives a single integral matrix \(C_0\) on the enlarged list of variables.
Indeed [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) represents the graph of each regular expression by a finite linear system on affiliated columns, simultaneously using the graph of its adjoint.
For example \(y=X^\dagger v\) requires \(y=X^*w\) for some \(w\) and \(X^*(X y-v)=0\).
Use new variables for intermediate operations.
The group letters of (11) lie in \(K\) since \(g^{-1} L g\le K\).
The finite formats and original parameters thus give the claimed bounds on sizes, term counts and coefficient sum.
Write \(J\) for the block diagonal insertion of the \(J_v\) on the original variables, extended by zero on the additional ones.

On the trial \(Y=\operatorname{col}_v Y_v\) of (5), take exact auxiliary variables \(\widetilde Y\) including \(Y\) itself, imposing the graph equations but allowing the displayed outputs to be nonzero.
They exist column by column.
Thus (8) and (10), summing over the bounded lists and using \(P_vJ_v Y_v=-P_v R_v\), give
\[
           N_{C_0\widetilde Y}(B^c u/t)
                  \le\sum_{W\in\mathcal W} b_W(t)+c a.              \tag{12}
\]
The right multiplication by \(g^{-1}\) and conjugation in (10) preserve singular counts.
For a column in the kernel of \(C_0\), its original coordinates satisfy (6).

Write \(D=\operatorname{diag}_v D_v\), \(M=[M_v]_v\), \(R=\operatorname{col}_v R_v\), \(Q_0=A^\dagger A\).
As in [v1 (11)](Yin_C_A2517_v1.md#from-a-trial-to-small-singular-values), (6) suffices for
\[
             Q_0 X=Q_0 M D^\dagger
                         (R+J C_0^\dagger C_0\widetilde Y).
\]
Indeed \(Q_0 M\) kills \(\ker D\) since \(AM=[L_v]_v D\).
For \(y\in\ker C_0\), the equations with \(P_v\) give \(DD^\dagger J y=J y\) and the first equation gives \(AM D^\dagger J y=0\).
Apply this to the columns of \((I-C_0^\dagger C_0)\widetilde Y\).
If there are no terms, \(Q_0 X=0\) suffices.

Cut the two inverses at \(1/t\), \(R\) at \(B^c u\) as in (5), and the last output at \(B^c u/t\) as in (12).
The product retained, including \(Q_0 E\) as a summand, has norm at most \(s=B^c u/t^3\) upon increasing \(c\).
By [C1867](Yin_C_A1867_v1.md#logarithms-and-singular-values) and rank subadditivity the discarded rank is at most the right hand side of (2) with \(a\) in place of \(\Delta(u)\).
As in v1 use
\[
         \operatorname{rk} A-a\le N_{A(X+E)}(1)
                    \le N_A(1/s)+N_{Q_0(X+E)}(s).
\]
Absorb the extra \(a\) into the constant and take the infimum.
The trial with twice the truncated relative inverse and the error comparison in [v1](Yin_C_A2517_v1.md#integration-and-varying-the-supports) use only (1), so both apply unchanged, including the case of a measure limit.
Integrating with \(t=1/u\) now gives a factor \(1/4\) on the left up to the bounded logarithmic length \(\log(16B^c)\).
Each \(D_v\) has bounded size and term count and coefficient sum at most \(B^2\).
Use [C1271 (3)](Yin_C_A1271_v1.md#statement) for these matrices and for \(C_0\) when the extra index bound holds, with the positive logarithms bounded by their norm bounds.
This proves (3).

### When finite coset sets suffice

Here is a second way to obtain (6).
It avoids the additional matrices \(W\) in (2), and replaces the exponent three on \(t\) by two.
This suffices for (4).

Fix \(v\), put \(H=H_v\), \(D=D_v\), \(P=P_v\), and let \(D\) have size \(a\)-by-\(l\).
In this paragraph \(a\) denotes the row count.
Separate \(J_v\) as a sum of matrices \(J_g\) on the different double cosets \(H g K\), retaining its original input slots.
For each such coset take a subgroup \(L\le H\), a nonempty finite set \(F\) of left \(L\)-cosets in \(H\), and representatives \(f\) for them.
These data may depend on \(g\).
For \(S=\{1\}\cup\operatorname{supp}D^*\) require
\[
  \frac{|SF|-|F|}{|F|}<\frac1{j\max(1,l)},\qquad
  L f^{-1}x K\text{ is a finite union of left }K\text{-cosets}          \tag{13}
\]
for each \(f\) and each label \(x\) of \(J_g\).
Bound \(|F|\) and these latter coset counts in addition to the earlier bounds.

Let \(N\) insert the \(F\)-coordinates by summing \(f I_a\) times the separate blocks.
Let \(U\) be the matrix over \(\mathbb Z L\) of the restriction of \(D^*\) to the inputs on \(F\) and all outputs on \(SF\), and put \(P_F=I-U^\dagger U\).
Then
\[
                   \operatorname{lp}(N P_F)=P ,                     \tag{14}
\]
where \(\operatorname{lp}\) denotes range projection on \(H\).
In fact the [finite coset calculation in C775 (8)](Yin_C_A0775_v1.md#lifting-compressed-kernels-from-a-coamenable-subgroup) for this one \(F\) gives
\[
     \mathrm t_H(P)\ge \operatorname{rk}_H(N P_F)
             \ge a-\frac{\operatorname{rk}_L U}{|F|}
             \ge a-\frac{|SF|}{|F|}\operatorname{rk}_H D^* .
\]
Only the compression calculation is used.
The columns lift into the kernel by \(D^*N=N' U\), where \(N'\) inserts the output blocks.
Their range contains the embedded kernel of \(U\) on \(F\), and the trace of the compression of an \(H\)-projection to \(F\) is \(|F|\) times its \(H\)-trace, now measured on \(L\).
The same trace comparison on the outputs bounds \(\operatorname{rk}_L U\).
Both outer projection dimensions compared in (14) are multiples of \(1/d_0\) for one \(d_0\le j\).
Indeed \(d_0\) is the index of the locally indicable subgroup, as in [C2162](Yin_C_A2162_v1.md#bounding-the-coefficients-of-a-complex-linear-relation), and the rank of \(N P_F\) is the rank of \(\binom U N\) minus the rank of \(U\) by [C837 (1)](Yin_C_A0837_v1.md#projecting-a-solution-space).
The gap is strictly less than \(1/j\) by (13) and \(\operatorname{rk}_H D^*\le l\).
This proves (14) by inclusion.

Let \(\mathcal E\) be the union of the finitely many left \(K\)-cosets in (13) at this \(g\).
It is left \(L\)-invariant.
Reading coefficients there identifies \(U^*\) with an integral matrix over \(K\), by the same coset construction.
On those coordinates use the equations
\[
                        N^*J_g y_v-U^* z_g=0,                       \tag{15}
\]
with \(z_g\) having its own coordinates on \(\mathcal E\).
Equality of all the coefficient rows is equivalent to equality over \(U_G\) by independence of these cosets on affiliated \(K\)-columns.
For a solution, \(P_F N^* J_g y_v=0\), hence \(P J_g y_v=0\) by (14).
Summing over \(g\) gives the needed implication.

For a trial choose \(z_g=(U^*)^\dagger N^* J_g Y_v\).
These variables belong to the prescribed coordinates because the coefficient space on \(\mathcal E\) reduces each left \(L\)-translation.
More explicitly, on \(\ell^2(\mathcal E)\) the restriction to these coordinates preserves adjoints, products and spectral calculus.
For bounded input supported there, bounded truncations of the relative inverse stay there and converge in measure.
The supported closure on finitely many left cosets consists of the sums of their representatives times affiliated \(K\)-coefficients by [C2161 (8)](Yin_C_A2161_v1.md#separating-the-translates-in-the-inverse-equation).
Right truncation of \(Y_v\) then gives the assertion for arbitrary trials.
The residual equals
\[
                  P_F N^*J_g Y_v=P_F N^*P J_g Y_v
\]
by (14).
Its count at threshold \(c s\) is at most \(N_{P J_gY_v}(s)\) since \(N\) is bounded in terms of \(|F|\).
The latter output is the restriction of \(P J_vY_v\) to \(H g K\).
Apply C2159 (2) to this restriction, and again to extract the individual coefficient rows of the residual in (15) using trivial left subgroup and the finite union \(\mathcal E\).
This controls the count of the integral coefficient outputs by \(c N_{P J_vY_v}(s/c)\) at threshold \(c s\).
All constants are independent of \(q\).

Consequently (12) now holds at \(B^c u\) with no sum of extra counts.
The matrix \(C_0\) formed by (15) and the first equations in (6) still has bounded sizes, term counts and coefficient sum at most \(B^c\).
The reconstruction and the two inverse cuts therefore prove (2) in the stated stronger form under (13).
For instance, a normal subgroup \(L\) contained in \(H\cap g K g^{-1}\) with amenable quotient supplies (13) using a finite Følner set in the quotient.
Indeed \(x=h g k\) gives \(x^{-1} f L f^{-1}x\subseteq K\).
Uniform estimates by this method require uniform bounds on the chosen finite sets.

### The power estimate

For \(H\) with a torsion-free abelian subgroup of index at most \(j\), one can take \(L=1\) and uniformly bounded \(F\) in (13).
To see this, fix right coset representatives of that abelian subgroup including the identity.
In a word of length \(r\) on \(S\), rewrite the representative times each successive letter as an element of the abelian subgroup times the next representative.
At most \(j|S|\) different subgroup elements occur as factors.
They commute, so
\[
                          |S^r|\le j(r+1)^{j|S|}.
\]
Thus some \(F=S^r\) with \(r\) uniformly bounded has the required expansion, since otherwise the sizes would grow at least geometrically up to any proposed bound.
Each \(L f^{-1}x K\) is a single coset.

Finally restrict \(D_v\) and this new \(C_0\) to torsion-free abelian subgroups of bounded index on the corresponding groups.
Coset coordinates multiply the spectral traces by the respective indices, and keep sizes and term counts bounded and coefficient sums at most \(B^c\).
As in [v1](Yin_C_A2517_v1.md#integration-and-varying-the-supports), the nonzero determinant of a maximal minor gives a uniform sublevel estimate by [C1790 (4)](Yin_C_A1790_v1.md#sublevel-sets-independent-of-the-frequencies).
This bounds the sum of the subgroup counts at \(t\) by \(C(B^C t)^\beta\) with \(\beta>0\) independent even of the exponents and the choices of subgroups.
Set \(t=B^{-C}/u\) in the strengthened (2) to obtain (4).
Since all constants are uniform before making the choices in (1), the moving infimum and its integrated version follow.

The test gives no unconditional construction with integrable deficit for arbitrary \(A\).
With \(X=0\) one already has \(\Delta(u)\to0\) for every \(A\), so mere convergence would not decide either question in A0006.

## Current assessment

[Selected decision](#decision-reviewed-unrestricted-stabilizers)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T07:11 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Estimates (2)–(4) for arbitrary shared stabilizers, the error bound on the relative inverse, the finite coset improvement under (13) and varying virtually abelian data. |
| argument | [Argument](#argument) | The reduction, transfer of products to the amalgam, finite expressions on the subgroup, augmented equations, kernel elimination, and the alternative using finite coset sets. |
| dependency | [C2517](Yin_C_A2517_v1.md#decision-reviewed-interval-test) | The interval trial, translated insertion convention, two kernel cancellations, rank comparisons and integration for a measure limit. |
| dependency | [C2516 v2](Yin_C_A2516_v2.md#decision-reviewed-arbitrary-stabilizers) | Splitting over arbitrary stabilizers on shared cosets with constants independent of the number of input columns. |
| dependency | [C2159](Yin_C_A2159_v1.md#decision-reviewed-double-coset-multipliers) | Single coset and double coset separation by (2), subgroup colorings and passage to the measure closures. |
| dependency | [C2156](Yin_C_A2156_v1.md#decision-reviewed-coset-comparison) | Comparison (3) on each product and tree colorings on the copies amalgamated with the right subgroup. |
| dependency | [C1596](Yin_C_A1596_v1.md#decision-reviewed-finite-support-formulas) | The finite join (2), finite formula over the subgroup, and local indicability of the group of copies. |
| dependency | [C1597](Yin_C_A1597_v1.md#decision-reviewed-positive-expectations) | Bound (2) on the negative logarithm of the positive form on the copies with integer parameters. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Integral graph equations for regular expressions and the rank of a projected kernel in (1). |
| dependency | [C1867](Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Discarded ranks at strict thresholds and reciprocation on the positive supports. |
| dependency | [C1271](Yin_C_A1271_v1.md#decision-reviewed-coefficient-heights) | Bound (3) for integral matrices of bounded format. |
| dependency | [C775](Yin_C_A0775_v1.md#decision-reviewed-radical) | Finite coset compression and lifting in (8) and the next display for a single set of cosets. |
| dependency | [C2162](Yin_C_A2162_v1.md#decision-reviewed-nonabelian-equations) | Rank gap at bounded index for the finite coset alternative. |
| dependency | [C2161](Yin_C_A2161_v1.md#decision-reviewed-inverse-equations) | Measure closure on a finite union of left cosets as in (8). |
| dependency | [C1790](Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Sparse sublevel bound (4) independent of all frequencies. |

### Decision reviewed-unrestricted-stabilizers

| Field | Value |
| --- | --- |
| date | 2026-12-30T07:16 |
| status | proved |
| reason | The review checks the counts on amalgamated copies with one common right factor, the kernel elimination, and both logarithmic and power estimates. The deficit still needs control on arbitrary inputs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Estimates (2)–(4) for arbitrary shared stabilizers, the error bound on the relative inverse, the finite coset improvement under (13) and varying virtually abelian data. |
| argument | [Argument](#argument) | The reduction, transfer of products to the amalgam, finite expressions on the subgroup, augmented equations, kernel elimination, and the alternative using finite coset sets. |
| dependency | [C2517](Yin_C_A2517_v1.md#decision-reviewed-interval-test) | The interval trial, translated insertion convention, two kernel cancellations, rank comparisons and integration for a measure limit. |
| dependency | [C2516 v2](Yin_C_A2516_v2.md#decision-reviewed-arbitrary-stabilizers) | Splitting over arbitrary stabilizers on shared cosets with constants independent of the number of input columns. |
| dependency | [C2159](Yin_C_A2159_v1.md#decision-reviewed-double-coset-multipliers) | Single coset and double coset separation by (2), subgroup colorings and passage to the measure closures. |
| dependency | [C2156](Yin_C_A2156_v1.md#decision-reviewed-coset-comparison) | Comparison (3) on each product and tree colorings on the copies amalgamated with the right subgroup. |
| dependency | [C1596](Yin_C_A1596_v1.md#decision-reviewed-finite-support-formulas) | The finite join (2), finite formula over the subgroup, and local indicability of the group of copies. |
| dependency | [C1597](Yin_C_A1597_v1.md#decision-reviewed-positive-expectations) | Bound (2) on the negative logarithm of the positive form on the copies with integer parameters. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Integral graph equations for regular expressions and the rank of a projected kernel in (1). |
| dependency | [C1867](Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Discarded ranks at strict thresholds and reciprocation on the positive supports. |
| dependency | [C1271](Yin_C_A1271_v1.md#decision-reviewed-coefficient-heights) | Bound (3) for integral matrices of bounded format. |
| dependency | [C775](Yin_C_A0775_v1.md#decision-reviewed-radical) | Finite coset compression and lifting in (8) and the next display for a single set of cosets. |
| dependency | [C2162](Yin_C_A2162_v1.md#decision-reviewed-nonabelian-equations) | Rank gap at bounded index for the finite coset alternative. |
| dependency | [C2161](Yin_C_A2161_v1.md#decision-reviewed-inverse-equations) | Measure closure on a finite union of left cosets as in (8). |
| dependency | [C1790](Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Sparse sublevel bound (4) independent of all frequencies. |
| review | [R2492](../audits/reviews/Yin_R_A2492_v1.md#finding) | Independent review of the full statement and argument including the variable data in (4) and all direct dependencies as used. |
