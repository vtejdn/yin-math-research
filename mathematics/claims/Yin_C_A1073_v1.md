---
author: Yin
---
# Extension of relative observations without logarithmic integrability

We evaluate inverse operations by introducing auxiliary variables.
Each equation gets a large weight and each auxiliary variable gets a small weight.
In the [argument for logarithmic observations](Yin_C_A1064_v1.md#observations-with-auxiliary-variables) the error estimates involve an absolute logarithmic quantity.
Here the observation \(W\) itself bounds the effect of any increase in the base.
This allows the same elimination to work even when no finite logarithmic potential is given.

## Statement

### The extension theorem

Let \(A\) be a unital complex \(*\)-algebra.
Use the quadratic form coordinates \(W(P,E)\) of [C1072](Yin_C_A1072_v1.md#quadratic-forms), with \(P\ge cI\) for some \(c>0\) and \(E\ge0\).
Write \(|Y|^2=Y^*Y\) and use the order of sums of hermitian squares, with arbitrary rectangular factors and all finite sizes including zero.
We call such a base \(P\) admissible.
Tightness means \(W(I,s|Y|^2)\rightarrow0\) as \(s\downarrow0\) for every \(Y\).

Let \(\Sigma\) be a set of square matrices over \(A\), closed under adjoints, such that
\[
             H^*H\ge b_H I,\qquad HH^*\ge b_H I
                    \qquad(H\in\Sigma,\ b_H>0).
\]
Use the [universal localization \(A\rightarrow B\) and the iterated localization \(A\rightarrow A_\infty\) of C1064](Yin_C_A1064_v1.md#definition-of-the-extensions-and-continuity-at-scale-zero).
The first inverts \(\Sigma\), and the second inverts \(I+Y^*Y\) for all finite matrices \(Y\) at each successive stage.

For either map, restriction is an affine homeomorphism of the spaces of tight \(W\) with the pointwise topology on pairs.
Every extension satisfying normalization, comparison and splitting is automatically tight when its restriction is tight.
No injectivity of the algebra map is assumed.
The extensions commute with pullback whenever a unital \(*\)-homomorphism induces a map of the localizations.
Each extension to \(B\) is computed by the joint limit below.

### Finite estimates for evaluating an inverse

The estimates here only require that the indicated matrix become invertible in the target.
Let \(A\rightarrow D\) be any unital \(*\)-homomorphism and \(W_D\) a tight point on \(D\) with restriction \(W\).
Use \(q=\binom xz\) for columns of formal variables of sizes \(n,m\).
For a matrix \(F\) of width \(n+m\) we write \(|Fq|^2\) for the form with coefficient matrix \(F^*F\).
Take matrices \(S=(S_x,S_z),L,U\) over \(A\) of that width, with \(S_z\) square of size \(m\) and invertible over \(D\).
In the target, omitting the map on coefficients, put
\[
 \begin{aligned}
 Z&=-S_z^{-1}S_x,\qquad J=\binom I Z,\qquad
 D_F=F_z S_z^{-1}\quad(F=L,U),\\
 P&=\gamma I_n+|LJ|^2,\qquad E=|UJ|^2
 \end{aligned}
\]
where \(\gamma>0\) and \(F_z\) selects the last \(m\) columns.
For \(\delta,t>0\) set
\[
 Q=\gamma|x|^2+\delta|z|^2+t|S q|^2+|L q|^2,\qquad
                    a_{\delta,t}(W)=W(Q,|Uq|^2).
\]
For every \(\epsilon>0\), with \(\kappa=(1+\epsilon^{-1})/t\),
\[
 \begin{aligned}
   W_D(P,E)-W_D(\gamma I,\delta|Z|^2)
      &\le a_{\delta,t}(W)\\
      &\le W_D(P,E)+\frac{(n+m)\epsilon}{1+\epsilon}
                    +W_D(\gamma I,\epsilon E)\\
      &\hspace{16mm}+W_D(I,\kappa |D_L|^2)+W_D(I,\kappa |D_U|^2).
 \end{aligned}                                                        \tag{1}
\]
In particular \(a_{\delta,t}(W)\rightarrow W_D(P,E)\) as \(\delta\downarrow0,\ t\rightarrow\infty\) jointly.
For a family of target points, suppose at a given restriction that for each \(\eta>0\) there are a neighborhood of that restriction and \(s_0>0\) such that
\(W_D(I,s|Y|^2)<\eta\) for \(Y=Z,UJ,D_L,D_U\), \(0<s\le s_0\) and every member restricting into the neighborhood.
Then for each desired error the joint limit holds within that error throughout some such neighborhood for all sufficiently small \(\delta\) and sufficiently large \(t\).
For the universal map \(A\rightarrow B\) of the theorem this condition is automatic.

## Argument

### Estimates for a change of base

We use [the identities and comparisons of C1072](Yin_C_A1072_v1.md#argument).
At size \(n\), \(0\le W(P,E)\le n\) and \(W(P,sP)=ns/(1+s)\) for \(s\ge0\).
The observation is invariant under simultaneous positive scalar scaling, decreases with \(P\), increases with \(E\), and is subadditive in \(E\).
In particular \(W(P,0)=0\).
Square pullback gives equality
\[
                     W(X^*P X,X^*E X)=W(P,E)                         \tag{2}
\]
whenever \(X\) is square and \(X^*P X\) is admissible.
Also, for \(T\ge0\),
\[
       0\le W(P,E)-W(P+T,E)\le W(P,T).                             \tag{3}
\]
Indeed the difference \(d_{P+E}-d_{P+E+T}\) on \(E\) is bounded by its value on \(P+E\), which is \(W(P+E,T)\).
For \(k>0\), increasing the base by \(k|Z|^2\) in (3) and comparing by \(\sqrt k\,Z\) yields
\[
              W(P,|D_0 Z|^2)
                \le W(P,k|Z|^2)+W(I,k^{-1}|D_0|^2).                  \tag{4}
\]
These estimates use no bound of \(E\) by a multiple of \(P\).

### Proof of the finite estimates

Work in \(D\).
Restricting to \(J\) gives \(J^*QJ=P+\delta|Z|^2\).
Comparison and (3) give the lower bound in (1).

For the upper bound let \(Kq=x\) be the input projection.
For \(F=L,U\) the identity \(Fq=FJx+D_F S q\) is exact.
The square bound \(|u+v|^2\le(1+\epsilon)|u|^2+(1+\epsilon^{-1})|v|^2\) gives
\[
 \begin{aligned}
 K^*P K&\le Q+\epsilon|Lq|^2+(1+\epsilon^{-1})|D_L S q|^2,\\
 |Uq|^2&\le K^*E K+\epsilon|UJx|^2+(1+\epsilon^{-1})|D_U S q|^2 .
 \end{aligned}
\]
Use subadditivity for the observation, then (3) to add the two errors in the first line to the base.
Comparison by \(K\) now bounds the main term by \(W_D(P,E)\).
The error for \(\epsilon|Lq|^2\) is at most \(W_D(Q,\epsilon Q)\).
Use \(K\) and \(Q\ge\gamma |x|^2\) for \(\epsilon|UJx|^2\), and \(\sqrt t\,S\) for the two terms containing \(S\).
This gives (1).
Take \(\epsilon=t^{-1/2}\).
Tightness and simultaneous scaling give the joint limit and its stated local form.

For any universal localization at a family closed under adjoints, every matrix expression over the target can be applied to \(x\) by the [successive linear equations of C1064 (7)](Yin_C_A1064_v1.md#observations-with-auxiliary-variables).
Evaluate products from right to left, using a fresh block \(z_j\) with equation
\[
                  H_j z_j=B_j q_{<j}                                \tag{5}
\]
for each inverse application.
Here \(H_j\) is to be inverted, \(q_{<j}\) stacks \(x\) with preceding auxiliary columns, and the coefficients belong to \(A\).
Coordinate inclusions and projections give individual entries of inverses.
Stack the residuals \(H_j z_j-B_j q_{<j}\) into \(S q\).
The lower triangular \(S_z\) has invertible diagonal blocks over the target, so exact solution gives \(q=Jx\).
For any admissible \(P\) and positive \(E\) over the localization, choose
\(P=\gamma I+|L_0|^2\), \(E=|U_0|^2\) there.
Evaluate both factors on a common system to obtain \(LJ=L_0,\ UJ=U_0\).
Thus (1) gives uniqueness of a tight extension whenever one exists.

### Eliminating an auxiliary equation

We now prove existence for the stated \(\Sigma\).
Scale each \(H\) and its adjoint by the same positive constant to take \(b_H=1\), which leaves the universal localization unchanged up to canonical isomorphism.
Use (5) with \(H_j\in\Sigma\).
Write \(r,u\) for arbitrary columns of linear expressions over \(A\) in the variables \(q\).
For \(\gamma>0\) define
\[
 \begin{aligned}
      R_{\delta,t}&=\delta|z|^2+t|S q|^2,\\
      \mathcal W_\gamma(r,u)&=
          \lim_{\delta\downarrow0}\lim_{t\rightarrow\infty}
                W(\gamma|x|^2+R_{\delta,t}+|r|^2,|u|^2),\\
      \Phi_\gamma(u)&=\mathcal W_\gamma(0,u).
 \end{aligned}                                                        \tag{6}
\]
Both limits exist by monotonicity and the bound \(n+m\).
The function \(\Phi_\gamma\) respects order of squares and is subadditive under stacking.
Every \(D_0 S q\) has value zero under \(\Phi_\gamma\) since comparison by \(\sqrt t\,S\) bounds its observation by \(W(I,t^{-1}|D_0|^2)\).

We prove that adding more equations leaves existing values of (6) unchanged and that \(\Phi_\gamma(su)\rightarrow0\) as \(s\downarrow0\).
The assertion about scaling follows from tightness with no equations.
Given the previous system, let \(M=\gamma|x|^2+R_{\delta,t}+|r|^2\) and append a single equation \(Hh=B_0q\), with new variables \(h\).
For an old output \(u\),
\[
 \begin{aligned}
 W(M,|u|^2)&\ge
 W\big(M+\delta|h|^2+t|Hh-B_0q|^2,|u|^2\big)\\
 &\ge W(M+2\delta|B_0q|^2,|u|^2).
 \end{aligned}                                                        \tag{7}
\]
The first inequality uses the projection onto \(q\).
For the second increase \(\delta|h|^2\) to \(\delta|Hh|^2\).
By (2) with the substitution \((q,h)\mapsto(q,Hh)\), the new value equals the value for \(H=I\) in the middle line.
The shear \(h\mapsto h+B_0q\) also preserves that value by (2), since the transformed base dominates \(M+t|h|^2\).
It is bounded above as a form by
\(M+2\delta|B_0q|^2+(t+2\delta)|h|^2\).
Monotonicity and direct sums prove (7).

The outer terms of (7) differ by at most \(W(M,2\delta|B_0q|^2)\) by (3).
After \(t\rightarrow\infty\) this is bounded by the previous \(\Phi_\gamma(\sqrt{2\delta}\, B_0q)\), tending to zero by induction.
This proves invariance for old outputs.
For the new output \(h\) use
\[
                   |h|^2\le |Hh|^2
                            \le2|Hh-B_0q|^2+2|B_0q|^2 .
\]
This gives \(\Phi_\gamma(sh)\rightarrow0\) using invariance and the zero value of residuals.
From (4) we get \(\Phi_\gamma(sD_0h)\le\Phi_\gamma(\sqrt s\,h)+W(I,s|D_0|^2)\) for \(s>0\).
The two-term square bound now gives the assertion for every new output.

### Representatives and the order on the localization

The remaining passage to classes uses the [module construction](Yin_C_A1064_v1.md#passing-to-the-localization) and [lifting of quadratic inequalities](Yin_C_A1064_v1.md#lifting-an-inequality-of-quadratic-forms) from C1064.
We specify why the relative estimates suffice and how they treat both arguments of \(W\).

Use free left \(A\)-module expressions in \(x\) and fresh symbols for (5), allowing every choice of \(H_j\) and right hand side on preceding symbols.
Each finite collection, including its recursive dependencies, uses finitely many equations.
Their order subject to the dependencies is immaterial by (2) for permutations.
By (7) we can work in a common finite system for any finite collection under consideration.

Call \(u\) null if \(\Phi_1(u)=0\).
Simultaneous scaling gives \(\Phi_\gamma(u)=\Phi_1(u/\sqrt\gamma)\).
By order and subadditivity, nullity holds componentwise and is preserved by scalar multiplication and addition.
Thus it is independent of \(\gamma\).
For a matrix \(D_0\) over \(A\), (4) gives
\[
           \Phi_1(D_0u)\le\Phi_1(\sqrt k\,u)+W(I,k^{-1}|D_0|^2).
\]
Sending \(k\rightarrow\infty\) for null \(u\) shows that the null expressions form a left submodule.

In the quotient \(M_n\) each \(H\in\Sigma\) of size \(j\) acts bijectively on \(M_n^j\).
Indeed \(|h|^2\le |Hh|^2\) gives injectivity and adjoining (5) gives surjectivity because residuals are null.
The algebra map to \(\operatorname{End}_{\mathbb C}(M_n)\) therefore extends to \(B\) by the underlying algebra presentation.
Use brackets for classes, so \(u\) represents \(U_0[x]\) when \([u]=U_0[x]\) for a matrix \(U_0\) over \(B\).
In particular with no inputs every expression is null, by successive solution of (5).

If \(|U_0|^2\le |V_0|^2\) over \(B\), any representatives \(u,v\) of \(U_0[x],V_0[x]\) satisfy
\[
       |u|^2\le |v|^2+|e_\eta|^2,\qquad
                   \Phi_\gamma(e_\eta)\rightarrow0
                    \quad(\eta\downarrow0)                            \tag{8}
\]
over \(A\) in some common finite system.
Indeed the argument of C1064 (11) transfers an adjoint across a pairing modulo sums of pairings with one null factor.
For \(H^{-1}\) this inserts \(H^*\) on the opposite side using the zero residuals for both inverse equations.
Sums and products preserve the transfer.
Using the square witness for \(|V_0|^2-|U_0|^2\) and taking the selfadjoint part of the resulting error gives (8) as in C1064 (12).
The error column stacks \(\sqrt\eta\,p\) and \(\eta^{-1/2}d\) with \(p,d\) fixed and \(d\) null, so (6) makes its value tend to zero.
This reasoning applies to stacks that include scalar multiples of the input.

For \(P=\gamma I+|L_0|^2,\ E=|U_0|^2\) over \(B\), set
\[
                  \widetilde W(P,E)=\mathcal W_\gamma(r,u),
       \qquad [r]=L_0[x],\quad [u]=U_0[x].                            \tag{9}
\]
For \(P\ge P'\), \(E\le E'\), the lifted inequalities (8) give
\[
  \gamma'|x|^2+|r'|^2\le\gamma|x|^2+|r|^2+|e_\eta|^2,\qquad
                  |u|^2\le |u'|^2+|f_\eta|^2
\]
for the corresponding choices.
Subadditivity in the observation, (3) and monotonicity bound the value in (9) by
\(\mathcal W_{\gamma'}(r',u')+\Phi_\gamma(e_\eta)+\Phi_\gamma(f_\eta)\).
Sending \(\eta\downarrow0\) proves the order comparison and, by using both directions for equal forms, independence of all choices.
The restriction is \(W\) by using no auxiliary equations, so \(\widetilde W(1,1)=1/2\).
In particular \(B\) cannot be zero when \(W\) exists, as the class of a single input is nonzero by \(\Phi_1(x)=1/2\).

Direct sums hold by using disjoint systems with a common \(\gamma\) on the two input blocks.
The splitting identity
\[
         \widetilde W(P,E+F)
          =\widetilde W(P+F,E)+\widetilde W(P+E,F)
\]
holds at finite scales by using a single system of expressions for \(P,E,F\) and adding the same \(R_{\delta,t}\) to each base.
Tightness follows from \(\Phi_1(su)\rightarrow0\).

### Comparison under an arbitrary substitution

Suppose \(X^*N X\le P\) and \(E\le X^*F X\) over \(B\).
By monotonicity in the observation it suffices to take \(E=X^*F X\).
Lift \(P\) by \(P_0=\gamma|x|^2+|r|^2\), and take an expression \(y\) representing \(X[x]\).
For the pair \((N,F)\) choose a separate system with inputs \(y_0\), auxiliary columns \(z'\), variables \(q'=\binom{y_0}{z'}\), and residuals \(S' q'\).
Use exact evaluation by (5) to represent \(N,F\) by
\[
             N_0=\gamma'|y_0|^2+|L'q'|^2,\qquad |U'q'|^2.
\]
Substitute \(y\) for \(y_0\) and append fresh copies of the right equations to the left system.
Write \(Kq=\binom{y}{z'}\) for this substitution on the enlarged system.
The fresh residuals \(S'Kq\) occur among \(S q\).
By successive solution in \(M_n\), \(K^*N_0K\) and \(|U'Kq|^2\) represent \(X^*N X\) and \(X^*F X\) as sums of squares.
Thus \(K^*N_0K\le P_0+|e_\eta|^2\) by (8), allowing further auxiliary variables if needed.

Put \(M=P_0+R_{\delta,t}\) and \(M'=N_0+\delta'|z'|^2+t'|S'q'|^2\).
Then \(K^*M'K\le M+T\), where
\[
                  T=|e_\eta|^2+\delta'|z'|^2+t'|S'Kq|^2
\]
is an observation on the left.
By (3) and comparison over \(A\),
\[
                W(M,|U'Kq|^2)\le W(M',|U'q'|^2)+W(M,T).
\]
Take \(t\rightarrow\infty\) and then \(\delta\downarrow0\).
The error is bounded in this limit by
\(\Phi_\gamma(e_\eta)+\Phi_\gamma(\sqrt{\delta'}\,z')+\Phi_\gamma(\sqrt{t'}\,S'Kq)\).
The last summand is zero for each fixed \(t'\).
Now send \(t'\rightarrow\infty\), \(\delta'\downarrow0\) and finally \(\eta\downarrow0\).
This gives \(\widetilde W(P,E)\le\widetilde W(N,F)\) as claimed.
We have verified C1072 (4), the scalar normalization and tightness, so (1) identifies the constructed point uniquely and gives the joint limit.

### Topology and iteration

Fix a tight \(W\) on \(A\).
For each matrix \(Y\) over \(B\) and each \(\eta>0\) we claim there is a neighborhood of \(W\) and \(s_0>0\) such that
\[
                     W_D(I,s|Y|^2)<\eta\qquad (0<s\le s_0)           \tag{10}
\]
for every tight point \(W_D\) on \(D=B\) restricting into that neighborhood.
For \(Y\) over \(A\) choose \(s_0\) by tightness and use monotonicity and continuity of evaluation at \(s_0\).
For an adjoined inverse of size \(j\), \(|H^{-1}|^2\le I\) by congruence in \(H^*H\ge I\) after rescaling.
The common upper bound \(js/(1+s)\) gives (10).
Sums preserve this property by the two-term square bound and subadditivity.
Products preserve it by (4) with \(k=\sqrt s\), giving
\[
 W_D(I,s|Y_1Y_2|^2)
      \le W_D(I,\sqrt s\,|Y_2|^2)+W_D(I,\sqrt s\,|Y_1|^2).
\]
Since the family includes adjoints, all expressions follow by these operations and scalar coordinate matrices.
This proves (10).
The same argument for one fixed extension needs only tightness on the original algebra, since the bounds from C1072 hold before tightness is imposed.

Each \(a_{\delta,t}\) is a coordinate on the base spectrum.
Estimates (1) and (10) therefore give continuity of the extended observations.
Restriction is continuous and affine by definition, so its unique inverse is affine as well.
Pullback preserves the comparisons, all identities and tightness, and uniqueness gives the stated compatibility.

On iterating at \(I+Y^*Y\), each finite pair over \(A_\infty\) and every finite collection of witnesses for positivity or comparison are represented at some common finite stage.
Two such choices agree at a later stage by the defining equivalence relation of the direct limit.
Thus the unique successive extensions define a point on the limit and give uniqueness there.
All continuity, tightness and compatibility assertions follow at the finite stages of the corresponding coordinates.

## Current assessment

[Selected decision](#decision-reviewed-relative-extension)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T11:22 |
| status | open |
| reason | The relative estimates propose extension and uniqueness on arbitrary algebras without an absolute potential. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Extension, affine homeomorphism, iteration and the independent finite estimates with only invertibility in the target. |
| argument | [Argument](#argument) | Relative errors, auxiliary variables, order, comparison, splitting, normalization, automatic tightness, joint limits and topology. |
| dependency | [C1072 statement](Yin_C_A1072_v1.md#statement) | The axioms, tightness, comparison for the linear measurements, calibration and behavior on scalar increments. |
| dependency | [C1072 argument](Yin_C_A1072_v1.md#argument) | Invariance on square substitutions, error when increasing the base, and the relative product estimate. |
| dependency | [C1064 localization](Yin_C_A1064_v1.md#definition-of-the-extensions-and-continuity-at-scale-zero) | Underlying algebra presentation, involution and the iterated universal maps. |
| dependency | [C1064 equations](Yin_C_A1064_v1.md#observations-with-auxiliary-variables) | Triangular representation of inverse operations by fresh variables. |
| dependency | [C1064 module](Yin_C_A1064_v1.md#passing-to-the-localization) | Passage to the module of expressions modulo null outputs with the relative estimates in (6) and (7). |
| dependency | [C1064 order](Yin_C_A1064_v1.md#lifting-an-inequality-of-quadratic-forms) | Transfer of adjoints modulo pairings with a null factor and the order estimate (8). |

### Decision reviewed-relative-extension

| Field | Value |
| --- | --- |
| date | 2026-12-21T11:27 |
| status | proved |
| reason | The contribution of a residual equation is controlled by a bounded observation. Triangular elimination gives extension, and the two finite estimates give uniqueness and continuity. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Extension, affine homeomorphism, iteration and the independent finite estimates with only invertibility in the target. |
| argument | [Argument](#argument) | Relative errors, auxiliary variables, order, comparison, splitting, normalization, automatic tightness, joint limits and topology. |
| dependency | [C1072 statement](Yin_C_A1072_v1.md#statement) | The axioms, tightness, comparison for the linear measurements, calibration and behavior on scalar increments. |
| dependency | [C1072 argument](Yin_C_A1072_v1.md#argument) | Invariance on square substitutions, error when increasing the base, and the relative product estimate. |
| dependency | [C1064 localization](Yin_C_A1064_v1.md#definition-of-the-extensions-and-continuity-at-scale-zero) | Underlying algebra presentation, involution and the iterated universal maps. |
| dependency | [C1064 equations](Yin_C_A1064_v1.md#observations-with-auxiliary-variables) | Triangular representation of inverse operations by fresh variables. |
| dependency | [C1064 module](Yin_C_A1064_v1.md#passing-to-the-localization) | Passage to the module of expressions modulo null outputs with the relative estimates in (6) and (7). |
| dependency | [C1064 order](Yin_C_A1064_v1.md#lifting-an-inequality-of-quadratic-forms) | Transfer of adjoints modulo pairings with a null factor and the order estimate (8). |
| review | [R1030](../audits/reviews/Yin_R_A1030_v1.md#finding) | All conclusions and both estimates, the module construction, the order transfer and their inputs. |
