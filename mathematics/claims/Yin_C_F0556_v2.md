---
author: Yin
---

# From agreement on many first-channel columns to a numerical transpose bound

<a id="statement"></a>
## A test with a diagonal depending on all observations

Let \(X\) be a zero-diagonal Hermitian triangular array with [centered independent strict uppers of second absolute moment \(1/n\) and (L-off)](../tasks/Yin_T_F0013_v2.md#input-model).
Assume
\[
                        n^{-1}\mathbb E\|X+X^{\mathsf T}\|_{\rm HS}^2\to0.
\]
Use the deterministic diagonal unitary \(Z_n\) of the [phase fitting theorem](Yin_C_F0554_v1.md#statement).
Put
\[
                           U=X+C,\qquad V=-U^{\mathsf T}
\]
for a matrix \(C\) specified by independent data.
Fix \(a>0,\ 0<\delta<1/10\).
There are a positive integer \(h\) and \(0<\rho<\delta\), both independent of \(K\), with the following property.
Use any fixed \(K<\infty\) and deterministic \(M_n\ge1\) with \(\log M_n=o(n)\).
Allow a list of at most \(e^{4n}\) choices of \(Q\subseteq[n]\) with \(|Q|\le\rho n\) specified independently of \(X\).
On each choice allow a subspace \(W\subset\mathbb C^n\) of dimension at most \(\rho n\) using only the independent data and entries meeting \(Q\).
The list and all the independent data are jointly independent of \(X\).

Except with exponentially small probability on \(\|X\|\le n^2\), the following holds simultaneously when \(\nu_K(C)\le\rho n\), where \(\nu_t\) counts singular values strictly above \(t\).
Consider any list entry and \(n\)-by-\(h\) matrices \(F,G\) with
\[
       \operatorname{ran}(UF),\operatorname{ran}(VG)\subseteq W,\qquad
          s_{\min}(F_{J^c})\ge M_n^{-1}
                            \quad\text{for every }|J|\le n/4 .           \tag{1}
\]
Subscripts that are sets restrict to rows.
Suppose \(P\) is diagonal, \(\|P\|,\|P^{-1}\|\le M_n\) and, for \(0\le t\le e^{-a n}\),
\[
                        \|(G-PF)_{B^c}\|_{\rm HS}\le t
                                    \quad\text{for some }|B|\le\rho n. \tag{2}
\]
There are deterministic \(L_n\ge1\) with \(\log L_n=o(n)\) such that
\[
   \begin{split}
       &\nu_{L_n t}(V Z_n-Z_n U)\le\delta n,\\
       &\#\{i:|P_{ii}-z(Z_n)_{ii}|>L_n t\}\le\delta n
                   \quad\text{for some }(2M_n)^{-1}\le |z|\le2M_n .
   \end{split}                                                         \tag{3}
\]
The failure bound concerns failure together with the norm and rank tests, without conditioning on them.
The assertion holds almost surely off area tending to zero on bounded patches for a fixed finite set of sheets and arbitrary coupling across sizes, with the following hypotheses.
All given data, including each list and its frozen matrices and spaces, must be jointly measurable in the sample and the planar point on each measurable sheet, with the pointwise independence and exposure assumptions at each fixed point and the same deterministic bounds.
Pointwise measurability alone in the [earlier formulation](Yin_C_F0556_v1.md#statement) does not suffice.

In particular work in the deterministic gauge \(D_n^2=Z_n\), with \(D_n\) diagonal unitary.
In the conjugated system \(U'=D_n U D_n^{-1}\), \(V'=-(U')^{\mathsf T}\), the same implication holds replacing \(Z_n\) in (3) by the identity.
Use the same bounds and hypotheses in that system.
Indeed move columns \(F',G'\) back by \(F=D_n^{-1}F',\ G=D_n G'\) and \(P=Z_n P'\).
For the output space take the sum of its two unitary images when moving back, using half the original allowance on its dimension, or decrease \(\rho\) once for this convention.
This is a conclusion about the gauge **of the original laws**, without recomputing it from the conjugated entries.
The test is for the [almost-sure planar problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

<a id="argument"></a>
## Many columns leave room for the unknown diagonal

Use the phase fitting theorem at input exponent \(a/2\) and output fraction \(\delta/2\).
Use its prescribed row sets \(I\) and rank allowance \(\beta n\), reducing \(\beta\) if necessary to have \(\beta<\delta/10\).
Choose \(h\) with \(1/h<\beta/10\) and \(\rho<\beta/100\), subject also to the absolute smallness condition in the cap argument below.
The deterministic gauge is independent of \(C,K\), the sets and all of these choices.

Split \(C=C_0+C_1\) by its singular values at \(K\) with \(\|C_0\|\le K\) and \(\operatorname{rank}C_1\le\rho n\).
Use
\[
       U_0=X+C_0,\qquad V_0=-U_0^{\mathsf T},\qquad
            W_0=W+\operatorname{ran}C_1+\operatorname{ran}C_1^{\mathsf T}.
\]
Thus \(\dim W_0\le3\rho n\) and the two products in (1) for \(U_0,V_0\) have columns in \(W_0\).
For a prescribed \(I\) and \(B\) put \(I'=I\cup Q\), and define projections on the coordinate output over \(I\) onto the orthogonal complements of
\[
        \pi_I W_0,\qquad
           \pi_I(W_0+V_0\mathbb C^B)
\]
respectively, denoted by \(P_1,P_2\).
Here \(\mathbb C^B\) is the space on those axes and \(\pi_I\) means restriction.
Consider a matrix with \(n\) complex parameters
\[
                  A(x)=\binom{P_1(U_0)_{I,:}}
                                {P_2(V_0)_{I,:}\operatorname{diag}(x)}. \tag{4}
\]
Its coefficients and \(W_0\) are specified by the independent data and the entries meeting \(I'\).
In particular no full column of \(X\) on \(B\) is needed to specify the second projection, only its restriction to \(I\) or the corresponding transposed entries.
This is true for each fixed choice of the sets, including \(B\), which we enumerate.
The equations and (2) give at \(x_i=P_{ii}\)
\[
                           \|A(x) F\|_{\rm HS}\le(n^2+K)t               \tag{5}
\]
on the common norm event.
The potentially large errors on \(B\) were removed before using their sizes.

<a id="cap"></a>
## Capping all columns away from the prescribed rows

We need a single right change of basis to obtain the covariance and cap in the [many-parameter frozen test](Yin_C_F0552_v1.md#statement).
No rank loss proportional to \(h|I|\) is incurred here.
Take a small absolute \(\theta>0\), for instance \(1/1000\), and decrease \(\rho\) below \(1/1000\).
We have \(|I|\le\delta n/2<n/20\).
Choose a further set of \(m=\lfloor\theta n\rfloor\) sites off \(I'\) to minimize \(\det(F_{J^c}^*F_{J^c})\), where \(J\) denotes their union with \(I'\).
It is positive by (1).
Write
\[
             T=(F_{J^c}^*F_{J^c})^{-1/2},\qquad Z=FT .
\]
Then \(\|T\|\le M_n,\ Z_{J^c}^*Z_{J^c}=I_h\).
We show \(\max_{i\notin J}\|Z_i\|\le L/\sqrt n\) with a fixed \(L\) on simultaneous events of exponentially small failure.

For a column \(y\) of \(Z\) use \(U_0 y\in W_0\).
On \(J^c\) project off the restriction of
\[
          W_0+X\mathbb C^Q+C_0\mathbb C^J+\mathbb C^{J_1},
                   \qquad |J_1|\le\theta n ,
\]
where the last axes are chosen by [uniform leakage](Yin_C_F0399_v1.md#proof) for the restriction of \(y\) to \(J^c\).
We obtain a projected norm at most a fixed constant for \(X_{J^c,J\setminus Q}y_{J\setminus Q}\) since \(\|y_{J^c}\|=1\).
The translated [large-entry test (8)](Yin_C_F0547_v1.md#exterior) thus bounds the \(\lfloor\theta n/(2h)\rfloor\)-th largest modulus in \(y_{J\setminus Q}\) by \(C'/\sqrt n\).
Apply it to each prescribed \(J,J_1\), freezing only entries meeting \(Q\).
For precision on fractions, the phase fitting theorem permits the main and auxiliary cells arbitrarily small at the outset of its construction.
Use main cells and auxiliary cells of size at most \(n/100\), in addition to the stated bounds there.
Thus \(|J|\le (1/100+\rho+\theta)n\), and the sum of \(|J|\) and the dimension removed in the large-entry test is at most \(2|J|+(4\rho+\theta)n<n/10\), with \(|J|\le n/20\).
All lists, including the original one and all the additional sets, fit a fixed exponential bound.
No conditioning on success of (5) or choice of \(I'\) and the minimizer is used.

There is one of the \(m\) further sites where every column satisfies the upper bound by the choice of order statistic.
Swap this row with any row of \(J^c\).
The [determinant comparison](Yin_C_F0547_v1.md#frame) shows that the new row has norm at most that of the removed row, which gives the cap.
The further sites are used only to exhibit a good set of rows for the covariance, and their entries are not part of the frozen data in (4).

<a id="rank"></a>
## Applying the rank tests

Use (1) of the many-parameter frozen test with \(E=J^c\), the frozen set \(I'\), \(h\) columns, parameter count \(n\), degree one, drift \(C_0\), output \(W_0\), and deficit \(\beta/10\).
The fixed list exponent can include all prescribed \(Q,B,I\).
From (5), at
\[
                            r=n^3(n^2+K)M_n t ,
\]
the residual on \(Z\) is at most \(n^{-3}r\).
Thus
\[
             \nu_r(A(x))\le |I|+\rho n+3\rho n+n/h+\beta n/10 .
\]
At \(r=0\) use the implication for every positive scale on the zero residual and let that scale decrease to zero.
Restoring the two projected output spaces costs rank at most \(7\rho n\).
The stated choices give
\[
                 \nu_r\binom{(U_0)_{I,:}}{(V_0 P)_{I,:}}
                                               \le |I|+\beta n
\]
for all listed cells simultaneously.
For large \(n\), \(r\le e^{-a n/2}\).
The [phase fitting conclusion](Yin_C_F0554_v1.md#statement) for \(C_0\) gives (3) with half the exception allowance, with the displayed multiplier in \(r\) absorbed into \(L_n\).
Restoring \(C_1\) adds rank at most \(2\rho n\).
Changing the gauge as stated follows from unitary row and column transformations, since \(V'=D_n^{-1} V D_n\) and \(V'-U'=D_n^{-1}(VZ_n-Z_n U)D_n^{-1}\).
This proves the fixed-point assertion.
For the area statement, at fixed size the failure together with the norm and rank tests is a Borel condition in the finite-dimensional data by [real quantifier elimination](../audits/literature/Cos00/readme.md#ordered-real-field).
Under the stated joint measurability its indicator is measurable on the product of the probability space and the patch.
Its integral over the patch and the probability space is at most the area times the common exponential bound by Tonelli, for each sheet.
Summing over sizes and the fixed sheets gives an almost surely finite sum of failure areas.
Finally the common norm test holds eventually almost surely, which gives the area assertion.

## Current assessment

[Selected decision](#decision-joint-reviewed)

## Assessment history

### Decision joint-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T05:27 |
| status | open |
| reason | The area comparison now requires joint measurability in the sample and level. The fixed-point hypotheses and proof are unchanged. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Many simultaneous columns](#statement) | All witnesses, exponential scale including zero, conjugated coordinates, and area tests. |
| argument | [Constraints](#argument) | Choice of constants, discarded ranges and the family in n variables. |
| support | [Cap](#cap) | Common erasure, rectangle test and condition number bound. |
| support | [Rank](#rank) | Restoring projected rows, rank tolerances and deterministic phases. |
| support | [Model](../tasks/Yin_T_F0013_v2.md#input-model) | Array and off-diagonal conditions. |
| support | [Task](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Original planar sufficiency question. |
| dependency | [Phase fitting](Yin_C_F0554_v1.md#statement) | Prescribed sets, rank test, thresholds, gauge and accuracy. |
| dependency | [Choice of cells](Yin_C_F0554_v1.md#argument) | Sizes fixed before the output and covariance tests. |
| dependency | [Frozen estimate](Yin_C_F0552_v1.md#statement) | Degree one, n parameters, relative rank cost and width. |
| dependency | [Leakage](Yin_C_F0399_v1.md#proof) | Uniform trimmed norm of a single column. |
| dependency | [Large entries](Yin_C_F0547_v1.md#exterior) | Independent rectangle and translated output dimension allowance. |
| dependency | [Cap by exchange](Yin_C_F0547_v1.md#frame) | One replacement of a row in a Gram determinant. |
| dependency | [Real formulas](../audits/literature/Cos00/readme.md#ordered-real-field) | Borel sets of finite-size implications. |

### Decision joint-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T05:32 |
| status | proved |
| reason | The independent review verifies the simultaneous fixed-point implication, conjugated convention and area comparison under joint measurability. The area argument uses one independent matrix per point common to the entire list there. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Many simultaneous columns](#statement) | All witnesses, exponential scale including zero, conjugated coordinates, and area tests. |
| argument | [Constraints](#argument) | Choice of constants, discarded ranges and the family in n variables. |
| support | [Cap](#cap) | Common erasure, rectangle test and condition number bound. |
| support | [Rank](#rank) | Restoring projected rows, rank tolerances and deterministic phases. |
| support | [Model](../tasks/Yin_T_F0013_v2.md#input-model) | Array and off-diagonal conditions. |
| support | [Task](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Original planar sufficiency question. |
| dependency | [Phase fitting](Yin_C_F0554_v1.md#statement) | Prescribed sets, rank test, thresholds, gauge and accuracy. |
| dependency | [Choice of cells](Yin_C_F0554_v1.md#argument) | Sizes fixed before the output and covariance tests. |
| dependency | [Frozen estimate](Yin_C_F0552_v1.md#statement) | Degree one, n parameters, relative rank cost and width. |
| dependency | [Leakage](Yin_C_F0399_v1.md#proof) | Uniform trimmed norm of a single column. |
| dependency | [Large entries](Yin_C_F0547_v1.md#exterior) | Independent rectangle and translated output dimension allowance. |
| dependency | [Cap by exchange](Yin_C_F0547_v1.md#frame) | One replacement of a row in a Gram determinant. |
| dependency | [Real formulas](../audits/literature/Cos00/readme.md#ordered-real-field) | Borel sets of finite-size implications. |
| review | [Independent review](../audits/reviews/Yin_R_F0559_v2.md#finding) | Recheck of the full statement and proof, including joint measurability. |
