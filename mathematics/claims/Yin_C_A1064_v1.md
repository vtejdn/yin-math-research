---
author: Yin
---
# Extension of quadratic observations to universal matrix localizations

A matrix inverse can enter an observation through an extra unknown and one linear equation.
As the equation is enforced and the weight on the unknown tends to zero, the gain from an observation should approach the gain obtained by substitution.
We prove this directly from the comparison of finite systems.
In particular, adjoining all inverses of \(I+Y^*Y\) preserves the points continuous at scale zero, even when some elements of the original algebra vanish in the localization.

## Statement

### Definition of the extensions and continuity at scale zero

Let \(A\) be a unital complex \(*\)-algebra.
Use the [quadratic points of C1059](Yin_C_A1059_v1.md#definition-of-the-spectrum-of-finite-systems) without imposing (3) there.
All matrices have finite sizes, possibly zero.
Write \(|F|^2=F^*F\), and use the order \(P\le Q\) if \(Q-P=|F|^2\) for a rectangular matrix \(F\).
This order need not be antisymmetric.
A point is **continuous at scale zero** if
\[
                        \lim_{s\downarrow0}V(sF)=0                       \tag{1}
\]
for each matrix \(F\) over \(A\).

Let \(\Sigma\) be any set of square matrices \(H\) over \(A\) such that for each \(H\) there is a real \(b_H>0\) with
\[
                  H^*H\ge b_H I,\qquad HH^*\ge b_H I.                    \tag{2}
\]
Include the adjoints in \(\Sigma\).
Let \(A\rightarrow B\) be the [universal matrix localization](../audits/literature/Lin06/Yin_U001.md#matrix-localization-and-fixed-ambient-closures) at this enlarged set, in the following complex algebra presentation.
Adjoin entries of matrices \(J_H\) and impose \(H J_H=J_H H=I\).
The involution extends by \(J_H^*=J_{H^*}\), since this prescription on the free extension preserves the relations.
The underlying algebra has the same presentation without the involution.
Thus any unital complex algebra map inverting the specified matrices extends uniquely, and an extension of a \(*\)-map into a \(*\)-algebra preserves adjoints.
The zero algebra is allowed.

Write \(A_\infty\) for the direct limit starting at \(A\) and adjoining at each step all inverses of \(I+Y^*Y\) for rectangular matrices \(Y\) over the preceding algebra.
These matrices satisfy (2) with \(b_H=1\).

### The extension theorem

1. Condition (1) on single entries implies (1) at all matrix sizes.
   Every quadratic point on \(A\) satisfying (1) extends to a **unique quadratic point** on \(B\).
   Every such extension automatically satisfies (1).
   Restriction gives an affine homeomorphism of the two spaces of points satisfying (1), with the pointwise topologies on matrices.
   When inverse operations are evaluated by [successive linear equations](#observations-with-auxiliary-variables), the formula for the extension in (8) and (10) holds with a joint limit.
2. The same conclusions hold for \(A\rightarrow A_\infty\).
   This map is universal among unital \(*\)-maps into algebras in which every \(I+Y^*Y\) is invertible.
   The same universal object results from iterating just the scalar inversions
   \[
                       \left(1+\sum_{j=1}^k a_j^*a_j\right)^{-1}
                       \quad(k<\infty).
   \]
   The correspondences commute with pullback by unital \(*\)-homomorphisms whenever the maps on the localizations are induced.
   No injectivity of any localization map is required.

For the proof we also establish a [congruence identity](#the-congruence-identity) that holds without continuity, even with zero normalization.

## Argument

### Comparison on forms bounded below

For this section and the congruence identity allow an arbitrary finite normalization \(\alpha=V(1)\), keeping zero on zero maps, direct sums and quadratic comparison.
For \(Q=|F|^2\) put \(v(Q)=(\log 2)V(F)\).
By [C1059, the argument for (6)–(8)](Yin_C_A1059_v1.md#slopes-in-a-quadratic-background), equal Gram matrices have equal values, \(v\) is nonnegative and increasing, and
\[
                 v(sI+(1+s)Q)=\alpha n\log(1+s)+v(Q)
                 \qquad(s\ge0)
\]
in size \(n\).
Indeed the comparison in both directions under scalar dilation gives this equality with \(v(sI)\) as the first term.
The increasing additive function \(u\mapsto v(e^u-1)\) on nonnegative scalars has value \(\alpha\log 2\) at \(\log 2\), which gives the formula including \(\alpha=0\).

Call a form \(P\) admissible if \(P\ge cI\) for some \(c>0\).
For \(a>0\) with \(aP\ge I\) set
\[
 f(P)=v(aP-I)-\alpha n\log a,\qquad
 \Gamma_P(Q)=f(P+Q)-f(P) \quad(Q\ge0).
\]
Scalar dilation gives independence of \(a\) and \(f(tP)=f(P)+\alpha n\log t\) for \(t>0\).
Using a common \(a\) gives additivity of \(f\) under direct sums.
Scaling two admissible bases by the same sufficiently large number in C1059 (6) gives
\[
 X^*NX\le P,\qquad Q\le X^*D X
          \quad\Longrightarrow\quad
 \Gamma_P(Q)\le\Gamma_N(D) \qquad(Q,D\ge0).                         \tag{3}
\]
In particular \(f\) is increasing, \(\Gamma_I(Q)=v(Q)\), and \(\Gamma_P(Q)\) decreases in \(P\) and increases in \(Q\).
Splitting an increment into two successive increments shows that \(\Gamma_P\) is subadditive.
For any \(k>0\),
\[
 \Gamma_P(|DZ|^2)
 \le \Gamma_P(k|Z|^2)+v(k^{-1}|D|^2).                                \tag{4}
\]
Indeed add \(k|Z|^2\) to the base at the indicated cost and apply (3) with \(X=\sqrt k\,Z\) and \(N=I\).

### The congruence identity

For invertible \(U\) of size \(n\) and admissible \(P,U^*P U\), one has
\[
 f(U^*P U)-f(P)=c(U),\qquad c(U)=(\log 2)\big(V(U)-V(U^{-1})\big).     \tag{5}
\]
By (3) with \(U\) and \(U^{-1}\), increasing \(P\) by any positive form does not change the difference.
Any two possible bases can be compared with their sum.
The choice \(P=I+|U^{-1}|^2\) gives (5).
For a product \(U W\) take \(P=I+|U^{-1}|^2+|(U W)^{-1}|^2\).
Then \(P,U^*P U,(U W)^*P U W\) are admissible, so \(c(U W)=c(U)+c(W)\).
Direct sums add the values of \(c\), which is therefore unchanged on adjoining identity blocks.
Every block shear is conjugate to its inverse by a diagonal sign change, so its value is zero.
In particular a shear preserves \(f\) whenever both forms are admissible.
Scalar unitary congruences preserve \(f\) by taking \(P=I\) in (5).

### An estimate for one extra equation

Henceforth \(\alpha=1\) and (1) holds.
It suffices to assume (1) on entries.
For a sum \(F=\sum_{i=1}^m F_i\) of single-entry matrices use \(|F|^2\le m\sum_i |F_i|^2\), by the sum of the squares of all pairwise differences.
Subadditivity of \(v\), permutations and padding by zeros give (1) for \(F\).

After replacing \(H\) and \(H^*\) by the same positive multiple of each, assume both lower bounds in (2) are \(I\).
This gives a canonically isomorphic localization by the defining relations.
Zero sizes cause no change and may be omitted from \(\Sigma\).
We describe forms by their expressions on columns of formal variables.
Thus for \(q\) consisting of these variables, \(|Fq|^2\) denotes the form with coefficient matrix \(F^*F\).
All equalities and orders of forms concern the coefficient matrices.

For an admissible \(P\) on \(x\), a new column \(z\) of size \(r\), and \(H\in\Sigma\) of that size, put
\[
     L=P(x)+\delta|z|^2+t|Hz-B_0x|^2,\qquad \delta,t>0
\]
with \(B_0\) any compatible matrix over \(A\).
We claim
\[
 0\le f(L)-f(P)-f(\delta I+tH^*H)
   \le \Gamma_P(2\delta|B_0|^2)+r\log(1+2\delta/t).                   \tag{6}
\]
For the lower bound apply (3) to the increment \(t|Hz-B_0x|^2\) at \(P\oplus\delta I\), restricting the input to \(x=0\).
For the upper bound increase \(\delta |z|^2\) to \(\delta|Hz|^2\).
The substitution \((x,z)\mapsto(x,Hz)\) in (3) bounds the resulting gain by the one for \(H=I\).
Consequently
\[
 f(L)\le f(\delta H^*H)-f(\delta I)
       + f\big(P(x)+\delta|z|^2+t|z-B_0x|^2\big).
\]
In the last form replace \(z\) by \(z+B_0x\).
The transformed form dominates \(P\oplus tI\), so (5) applies.
The bound \(|z+B_0x|^2\le 2|z|^2+2|B_0x|^2\) gives an upper estimate of \(f(P+2\delta |B_0|^2)+f((t+2\delta)I)\) for this last term.
Subtracting the terms in (6) and using \(f(\delta I+tH^*H)\ge f(tH^*H)\) proves (6).

### Observations with auxiliary variables

Fix a column \(x\) of \(n\) inputs.
Use a finite sequence of equations with coefficients in \(A\)
\[
 S_j q=H_j z_j-B_j q_{<j},\qquad
 q=(x,z_1,\ldots,z_m)^{\mathsf T},\qquad H_j\in\Sigma,                \tag{7}
\]
where the notation means stacking columns, \(q_{<j}\) consists of the inputs and preceding auxiliary columns, and the intended equations are \(S_j q=0\).
Stack all auxiliary columns into \(z\), and the residuals into \(Sq\).
Define
\[
 P_{\delta,t}=|x|^2+\delta|z|^2+t|Sq|^2,\qquad
 \Phi(Fq)=\lim_{\delta\downarrow0}\lim_{t\rightarrow\infty}
                \Gamma_{P_{\delta,t}}(|Fq|^2).                        \tag{8}
\]
Here \(F\) is any matrix over \(A\) of the indicated width.
The finite gains decrease with increasing \(t\) and increase with decreasing \(\delta\) by (3).
The inner values are finite and nonnegative.
For the moment allow the outer limit to be infinite.
The order, subadditivity on sums of squares and (4) pass to these limits.
Every output \(D S q\) has value zero, since (3) with \(X=\sqrt t\,S\) bounds its gain by \(v(t^{-1}|D|^2)\).

We verify that \(\Phi\) is finite, that \(\Phi(sFq)\rightarrow0\) as \(s\downarrow0\), and that adding further equations of the form (7) leaves existing values unchanged.
With no equations \(\Phi(Fx)=v(|F|^2)\).
Suppose the assertions hold up to the previous equation and append just \(Hz_m=B_m q_{<m}\).
Use (6) with \(P\) the previous base \(P_{\delta,t}\), first alone and then increased by the square of an old output.
The difference of the errors in (6) is bounded in absolute value by the upper bound there for the first base, by (3).
After \(t\rightarrow\infty\), this upper bound is at most the previous \(\Phi(\sqrt{2\delta}\, B_m q_{<m})\).
It tends to zero by the induction hypothesis.
This proves invariance for old outputs.
For the new column,
\[
                 |z_m|^2\le |Hz_m|^2
                 \le 2|S_m q|^2+2|B_m q_{<m}|^2.
\]
Thus \(\Phi(z_m)\) is finite and \(\Phi(s z_m)\rightarrow0\).
By (4), for \(s>0\),
\[
       \Phi(sD z_m)\le\Phi(\sqrt s\,z_m)+v(s|D|^2).
\]
Using \(|u+w|^2\le2|u|^2+2|w|^2\) now proves both assertions for every output.

For common comparisons take a free left \(A\)-module of linear expressions in the input symbols and auxiliary symbols.
Start with just the inputs.
At each successive finite stage, for every \(H\in\Sigma\) and compatible column \(b\) of expressions from the preceding stage, allow fresh copies of the symbols \(z_j\) with equation \(H z_j=b\).
The symbols are free until we take the quotient below.
Every finite collection of expressions, including all its recursive dependencies, uses only finitely many equations.
Their union can be ordered as in (7).
In (8) reordering independent equations and their variables only permutes coordinates, and extending the finite collection does not affect the old values.
Hence \(\Phi\) on a column of expressions \(u\) is well defined.

### Passing to the localization

Call \(u\) null if \(\Phi(u)=0\).
This holds exactly when every component is null, by order and subadditivity.
A constant multiple of a null column is null, by comparison with an integer multiple of its square and subadditivity.
Null expressions are closed under sums by the two-term square bound.
For a matrix \(D\) over \(A\), (4) gives
\[
                 \Phi(Du)\le\Phi(\sqrt{k}\,u)+v(k^{-1}|D|^2).
\]
Taking \(k\rightarrow\infty\) shows that the null expressions form a left submodule.
Also \(\Phi\) is unchanged by a null perturbation \(w\).
Indeed for \(\epsilon>0\),
\[
 |u+w|^2\le(1+\epsilon)|u|^2+(1+\epsilon^{-1})|w|^2.                  \tag{9}
\]
The right side gives the upper estimate \(\Phi(u)+\Phi(\sqrt\epsilon\,u)\) for \(\Phi(u+w)\).
Let \(\epsilon\downarrow0\) and interchange \(u\) and \(u+w\).

Write \(M_n\) for the quotient of the free left module by the null expressions and \([u]\) for a column of classes.
Every \(H\in\Sigma\) of size \(r\) acts bijectively on \(M_n^r\).
The bound \(|u|^2\le |Hu|^2\) gives injectivity.
For surjectivity introduce \(z_j\) with equation \(H z_j=u\), whose residual is null by (8).
The algebra map \(A\rightarrow\operatorname{End}_{\mathbb C}(M_n)\) therefore extends to \(B\) by the underlying algebra presentation.
This needs no involution on the endomorphism algebra.
For a matrix \(C\) over \(B\) of width \(n\), define
\[
                     (\log 2)\,\widetilde V(C)=\Phi(u)
                     \qquad\text{if } [u]=C[x].                     \tag{10}
\]
A representative can be obtained by evaluating any expression for \(C x\) from right to left, using (7) for each application of \(J_H\).
Single entries of \(J_H\) can be used by coordinate inclusions and projections.
Equality in \(B\) forces equality of the resulting classes, and null perturbations preserve \(\Phi\).
This proves well-definedness without cancellation in \(A\).

The value restricts to \(V\) by taking no equations, is zero on zero maps, and satisfies (1) by (8).
For a direct sum use separate input columns and disjoint auxiliary systems.
The finite bases and observations split as direct sums up to permutations, giving additivity in (10).
This includes empty inputs and outputs.
In particular, if \(V\) exists then \(B\) cannot be the zero algebra, since (10) restricts to \(V(1)=1\).

### Lifting an inequality of quadratic forms

We need control of adjoints as well as equality of classes.
View a pairing \(u^*w\) of columns of expressions as a matrix of coefficients in the common finite set of variables, enlarging the set by padding with zeros when necessary.
Write \(\equiv\) for equality modulo finite sums of such pairings having a null factor.
Changing representatives preserves pairings modulo this relation.

Suppose \([u']=C[u]\) and \([w']=C^*[w]\) for a matrix \(C\) over \(B\).
Then
\[
                              (u')^* w\equiv u^* w'.                  \tag{11}
\]
For \(C\) over \(A\) this follows by matrix multiplication.
For \(C=J_H\) the differences \(Hu'-u\) and \(H^*w'-w\) are null.
Inserting \(H^*w'\) in place of \(w\) gives (11).
This also proves it for entries of \(J_H\) by coordinate inclusions and projections.
Addition and successive application give (11) in general.

Suppose \(C^*C\le D^* D\) in \(B\), with witness \(D^*D-C^*C=Z^*Z\).
Choose \(u,w,h\) representing \(C[x],D[x],Z[x]\), respectively.
By (11), \(|u|^2+|h|^2-|w|^2\equiv0\), since the paired second factors after transferring the adjoints sum with their signs to the zero class.
This selfadjoint difference is a finite sum of pairings with a null factor.
Averaging with its adjoint and using the squares of \(\sqrt\epsilon\,p\pm\epsilon^{-1/2}d\) for each such pairing \(p^*d\) gives
\[
       |u|^2\le |w|^2+|e_\epsilon|^2,\qquad
       e_\epsilon=\binom{\sqrt\epsilon\,p_0}{\epsilon^{-1/2}d_0},
       \quad \Phi(d_0)=0,\quad\Phi(e_\epsilon)\rightarrow0            \tag{12}
\]
as \(\epsilon\downarrow0\).
Here \(p_0,d_0\) are fixed stacks of the corresponding factors, absorbing scalar coefficients.
The order in (12) is the original order over \(A\) after taking a common finite system of variables.
In particular \(\widetilde V(C)\le\widetilde V(D)\) by (8).
The same reasoning applies to stacks with a common background.

### Comparison after extension

Consider matrices over \(B\) satisfying
\[
           |C|^2\le |D X|^2,\qquad
           |X|^2+|T X|^2\le I+|L|^2.                                 \tag{13}
\]
The goal is \(\widetilde V(C\mid L)\le\widetilde V(D\mid T)\) in the notation of C1059.
By (12) applied with the common background \(L\), it suffices to treat \(C=D X\).

In the left system on \(x\) represent \(L[x]\) and \(X[x]\) by \(l\) and \(y\).
Independently, on inputs \(y_0\) of the size of \(y\), use (7) to evaluate \(T y_0,D y_0\) by their expressions with auxiliary columns \(r\).
Write the resulting outputs as \(G q',F q'\), the residuals as \(R q'\), and \(q'=\binom{y_0}{r}\).
Substitute \(y\) for \(y_0\) and append fresh copies of the right equations to the left system.
Denote by \(U\) the matrix over \(A\) taking the enlarged left variables \(q\) to \(\binom{y}{r}\), with \(r\) now the fresh variables.
The residuals \(R Uq\) are included among \(Sq\).
Consequently \(G Uq\) and \(F Uq\) represent \(T X[x]\) and \(D X[x]\), by successive solution in \(M_n\).
Further enlarge the left system if necessary for (12) applied to the second inequality of (13).
Then
\[
            |y|^2+|G Uq|^2\le |x|^2+|l|^2+|e_\epsilon|^2.
\]

For positive \(\delta,t,\delta',t'\) put
\[
 M=P_{\delta,t}+|l|^2,\qquad
 N=|y_0|^2+\delta'|r|^2+t'|R q'|^2+|G q'|^2.
\]
We have \(U^*N U\le M+E\) for
\[
                    E=|e_\epsilon|^2+\delta'|r|^2+t'|R Uq|^2
\]
on the left variables.
By adding \(E\) to the base before taking the observation and applying (3),
\[
 \Gamma_M(|F Uq|^2)\le \Gamma_N(|F q'|^2)+\Gamma_M(E).
\]
Take first \(t\rightarrow\infty\) and then \(\delta\downarrow0\).
The left side tends to \((\log 2)\widetilde V(D X\mid L)\), by writing it as the difference of the gains for the stack and for \(l\) at \(P_{\delta,t}\).
The last term is bounded in the limit by
\[
              \Phi(e_\epsilon)+\Phi(\sqrt{\delta'}\,r)
                            +\Phi(\sqrt{t'}\,R Uq).
\]
The third summand vanishes for each fixed \(t'\), since the residuals belong to the left equations.
We can now send \(t'\rightarrow\infty\), then \(\delta'\downarrow0\), and finally \(\epsilon\downarrow0\).
The first term on the right of the comparison yields \((\log 2)\widetilde V(D\mid T)\), while the errors disappear.
This proves the required quadratic comparison.

### Uniqueness and the pointwise topology

Let \(W\) be any quadratic point on \(B\) restricting to \(V\).
The entries introduced by localization satisfy (1), since \(J_H^*J_H\le I\) by congruence with \(J_H\) in \(H^*H\ge I\).
They have the common estimate \(W(sJ_H)\le r\log(1+s^2)/\log 2\) for size \(r\), which also bounds each entry by (3) and coordinate restriction.
By (4) with base \(I\) and \(k=1\),
\[
                       W(sD Z)\le W(\sqrt s\,D)+W(\sqrt s\,Z).
\]
The corresponding estimate for a sum follows from the two-term square bound and subadditivity.
Thus every matrix expression over \(B\) satisfies (1).

More precisely, for a fixed \(V\), fixed matrix \(Y\) over \(B\) and any \(\eta>0\), there exist \(s_0>0\) and a pointwise neighborhood of \(V\) in the space of points satisfying (1) on \(A\) such that
\[
                   W'(sY)<\eta\qquad (0<s\le s_0)                     \tag{14}
\]
for every quadratic point \(W'\) extending a point in that neighborhood.
For \(Y\) over \(A\), choose \(s_0\) by (1) and use the single coordinate \(s_0Y\) and monotonicity.
The inverse estimate, the sum and product bounds and reduction to finitely many entries prove (14) by induction on expressions.

Now choose a finite system (7) and output \(Fq\) evaluating \(C x\) for a fixed \(C\) over \(B\).
Write \(S=(S_x,S_z)\), \(F=(F_x,F_z)\).
The block triangular \(S_z\) is invertible over \(B\) by successive solution.
Hence with \(Z=-S_z^{-1}S_x\) and \(D=F_z S_z^{-1}\) we have
\[
     S\binom I Z=0,\qquad F\binom I Z=C,\qquad Fq=Cx+D S q
\]
as exact identities over \(B\).
When there are no auxiliary variables the same formulas use empty blocks.
The finite observation
\[
                 a_{\delta,t}(V)=\frac{\Gamma_{P_{\delta,t}}(|Fq|^2)}{\log 2}
\]
depends continuously on \(V\) by the scaling formula for \(f\).
It has the same value after applying the map to \(B\) and using \(W\).
For every \(\epsilon>0\),
\[
\begin{aligned}
 W(C)-W(\sqrt\delta\,Z)
     &\le a_{\delta,t}(V)\\
     &\le W(C)+W(\sqrt\epsilon\,C)
                     +W\left(\sqrt{(1+\epsilon^{-1})/t}\,D\right).
\end{aligned}                                                        \tag{15}
\]
Indeed restrict to \(\binom I Z\) in (3).
The pulled back base is \(I+\delta |Z|^2\), so its gain for \(C\) is at least \((\log 2)(W(C)-W(\sqrt\delta\,Z))\) by monotonicity of \(f\).
For the upper bound apply (9) to \(Cx+D S q\).
Use (3) with the projection onto \(x\) for the first term and with \(\sqrt t\,S\) for the second.

In (15) let \(t\rightarrow\infty\) and \(\delta\downarrow0\) jointly, then \(\epsilon\downarrow0\).
Both bounds tend to \(W(C)\), so the joint limit exists and equals the iterated limit \(\widetilde V(C)\) of (8) and (10).
This argument applies to any representative in (10).
Indeed any output \(Fq\) in (7) evaluates \(C'=F\binom I Z\) after exact solution over \(B\).
If it has class \(C[x]\), then \(C'[x]=C[x]\), so the joint limit for \(C'\) equals \(\widetilde V(C)\) as well.
Moreover (14) lets us make the errors in (15) arbitrarily small throughout some neighborhood by fixing first \(\delta,\epsilon\) and then \(t\).
Continuity of \(a_{\delta,t}\) gives continuity of the extended coordinate.
Restriction is continuous and affine by definition, and its inverse is affine by uniqueness.

### Iteration and scalar inversions

Each finite matrix over the direct limit is represented at a finite stage.
Every equality between finitely many such expressions holds at some common later stage, by the equivalence relation defining the direct limit.
Thus the unique successive extensions give a well-defined point on the limit.
For comparison include the two finite witnesses for the order in (13) when choosing the common stage.
Condition (1), uniqueness, affineness and continuity hold coordinate by coordinate at finite stages.
A matrix \(I+Y^*Y\) obtains its inverse at the next stage after \(Y\) appears.
The successive universal properties therefore give the asserted universal property of \(A_\infty\).
Pullbacks are compatible with extension by uniqueness, since unital \(*\)-homomorphisms preserve the comparisons and (1).

Finally, suppose a unital \(*\)-algebra has inverses for all \(1+\sum_j a_j^*a_j\).
Write \(Y=(c,D)\) with first column \(c\), and \(a=1+c^*c\).
Eliminating the invertible block \(a\) in \(I+Y^*Y\) gives the Schur complement \(I+D^*K D\), where
\[
                      K=I-ca^{-1}c^*
                       =K^*K+(a^{-1}c^*)^*(a^{-1}c^*).
\]
The second equality follows by expanding the square using \(c^*c=a-1\).
Thus the complement has the same form with one fewer column, so induction gives its inverse and hence the inverse of \(I+Y^*Y\).
Conversely, single columns give all the specified scalar elements.
Iterating the scalar construction gives the same universal property and completes the proof.

## Current assessment

[Selected decision](#decision-reviewed-extension)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T10:35 |
| status | open |
| reason | The argument proposes extension and uniqueness from the original finite systems, including continuity of the extended observations. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both matrix bounds, arbitrary universal localization at such matrices, automatic continuity of extensions, joint limits, pointwise topology, iteration and scalar inversions. |
| argument | [Argument](#argument) | The congruence identity, auxiliary equations, quotient module, adjoints, comparison, quantitative uniqueness, iteration and scalar reduction. |
| dependency | [C1059](Yin_C_A1059_v1.md#slopes-in-a-quadratic-background) | Comparison on Gram forms and scalar dilation in (6)–(8) before the boundedness assumption, with arbitrary finite normalization as justified above. |
| dependency | [Lin06](../audits/literature/Lin06/Yin_U001.md#matrix-localization-and-fixed-ambient-closures) | Definition of universal matrix localization in Section 3, specialized to matrices satisfying (2). The complex algebra presentation and involution are given in the statement. |

### Decision reviewed-extension

| Field | Value |
| --- | --- |
| date | 2026-12-21T10:40 |
| status | proved |
| reason | Auxiliary equations give a well-defined extension through the quotient by null expressions. The finite estimate recovers every extended coordinate and forces uniqueness and continuity. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both matrix bounds, arbitrary universal localization at such matrices, automatic continuity of extensions, joint limits, pointwise topology, iteration and scalar inversions. |
| argument | [Argument](#argument) | The congruence identity, auxiliary equations, quotient module, adjoints, comparison, quantitative uniqueness, iteration and scalar reduction. |
| dependency | [C1059](Yin_C_A1059_v1.md#slopes-in-a-quadratic-background) | Comparison on Gram forms and scalar dilation in (6)–(8) before the boundedness assumption, with arbitrary finite normalization as justified above. |
| dependency | [Lin06](../audits/literature/Lin06/Yin_U001.md#matrix-localization-and-fixed-ambient-closures) | Definition of universal matrix localization in Section 3, specialized to matrices satisfying (2). The complex algebra presentation and involution are given in the statement. |
| review | [R1022](../audits/reviews/Yin_R_A1022_v1.md#finding) | Both directions, congruence, adjoints, limits and topology at each finite stage, scalar reduction and both inputs. |
