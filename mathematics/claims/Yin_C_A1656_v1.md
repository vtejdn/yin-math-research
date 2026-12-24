---
author: Yin
---
# A power bound on the low spectrum after Bernoulli restriction on two free factors

Independent restriction on the input side of a sum of two kernels can turn an arbitrary logarithmic tail into a power bound.
The exponent below uses the ranks on the two free factors and the retention probability.
The proof estimates the squared distance to all the other selected columns, by putting lower bounds on the cost of coefficients in disjoint branches of the coset tree.

I derived this estimate for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
It continues the [comparison by removal on free factors](Yin_C_A1653_v1.md#statement), where only distances from earlier columns were needed.

## Statement

Let \(G=H_1*H_2\) and use the operators
\[
               K=\alpha_1 P_1+\alpha_2 P_2
\]
of [C1653](Yin_C_A1653_v1.md#statement).
Let \(r_i\) be the group trace of the support of \(P_i\) on its own factor.
Choose independent Bernoulli sites \(Y\) on \(G\) with probability
\[
                             0<q<\sqrt{r_1r_2}.
\]
Use \(Y\) also for the coordinate projection and \(A=YKY|_Y\) for the compression.
At a selected site \(g\) use the extended inverse diagonal
\[
              V_g=\lim_{s\downarrow0}\langle(A+sI_Y)^{-1}
                                              \delta_g,\delta_g\rangle .
\]
For \(0<\epsilon_i<r_i\) with \(q^2<\epsilon_1\epsilon_2\), put
\[
       \eta=\frac{2\log(\epsilon_1\epsilon_2/q^2)}
                       {\log(1/((r_1-\epsilon_1)(r_2-\epsilon_2)))} .
\]
For each \(0<\gamma<\eta\) and every \(g\),
\[
              \mathbb E[V_g^\gamma\mid g\in Y]<\infty .             \tag{1}
\]
In particular \(A\) is injective almost surely.
For \(0<\gamma\le1\) still satisfying \(\gamma<\eta\), the restricted expected trace satisfies
\[
          \mathrm t_Y A^{-\gamma}<\infty,\qquad
          \mathrm t_Y\mathbf1_{[0,u]}(A)\le u^\gamma
                               \mathrm t_Y A^{-\gamma}\quad(u>0).   \tag{2}
\]
No lower spectral bound on the nonzero part of either \(P_i\) is assumed.
The moments need not be uniform as those operators vary.
In particular the [smooth injective examples of C1654](Yin_C_A1654_v1.md#half-circles-and-injectivity) have divergent logarithm on the full group, yet satisfy (2) for some positive exponent at every \(q<1/2\) with \(q>0\).

## Argument

### Truncation and the branch energies

Fix \(\gamma\) as in (1).
Choose cutoffs \(t_i>0\) small enough that the projections \(R_i=\mathbf1_{[t_i,1]}(P_i)\) of traces \(p_i\) satisfy \(p_i>\epsilon_i\) and
\[
          d_i=p_i-\epsilon_i,\qquad D=d_1d_2,\qquad
          \theta=q^2/(\epsilon_1\epsilon_2),\qquad
                         \theta^2 D^{-\gamma}<1.                    \tag{3}
\]
This is possible since the traces increase to \(r_i\).
Write \(\beta_i=\alpha_i t_i\), so \(K\ge\sum_i\beta_i R_i\).

Use the [coset tree of C1653](Yin_C_A1653_v1.md#ordering-by-removal-times), with sites as edges.
For a finitely supported coefficient vector \(w\) the lower quadratic form is the sum over cosets \(C=H_i h\) of
\[
                        \beta_i\|R_i(w|_C)\|^2 ,
\]
where the projection is used in that coset.
Delete edge \(g\) and consider the component containing the vertex \(H_i g\).
Let \(U_{g,i}\) be the infimum of the sum over vertices in that component, fixing the coefficient of \(g\) at one and allowing arbitrary finitely supported coefficients on the selected edges of the component.
The coefficient of \(g\) is used at \(H_i g\) regardless of its bit.
The infimum is measurable by rational real and imaginary parts and depends only on the bits in that component.
In particular \(U_{g,1},U_{g,2}\) are independent and both are independent of the bit of \(g\).

When \(g\in Y\), the reciprocal of \(V_g\) is the infimum of \(\langle Kw,w\rangle\) over finitely supported \(w\) on \(Y\) with \(w(g)=1\), using \(1/\infty=0\).
Indeed the corresponding shifted minimum is the reciprocal of the shifted inverse diagonal by Cauchy–Schwarz with equality using the inverse column, and finite competitors are dense under the coordinate constraint.
Letting the shift decrease gives the infimum by testing each fixed competitor.
Splitting the lower form on the two sides gives
\[
                         V_g^{-1}\ge U_{g,1}+U_{g,2}.               \tag{4}
\]

### Penalties from the other branches

Fix \(a>0\) and at \(H_i g\) set
\[
                F=\{h\in (H_i g\setminus\{g\})\cap Y:
                                            U_{h,3-i}<a\}.
\]
Suppose the loss \(\Delta_i(g,F)\) of [C1653](Yin_C_A1653_v1.md#one-coset), computed for \(R_i\), is at most \(\epsilon_i\).
Then
\[
                    U_{g,i}\ge \frac{\beta_i d_i a}{\beta_i+a}.     \tag{5}
\]
Indeed the other coefficients on \(F\) can leave no smaller norm than \(\sqrt{d_i}\) in the coset before adding the other selected neighbors.
Let \(v\) be the coefficients on these remaining neighbors, of norm \(b\).
They reduce the norm by at most \(b\), since \(R_i\) is a contraction.
In turn the disjoint branches beyond them cost at least \(ab^2\), by homogeneity in their entering coefficients and the definition of \(U\).
Thus the total is at least
\[
                   \beta_i(\sqrt{d_i}-b)_+^2+ab^2
                             \ge \beta_i d_i a/(\beta_i+a).
\]
This holds for every finite competitor, proving (5).

By branch independence and right invariance, \(F\) uses independent bits of probability \(q\mathbb P(U_{g,3-i}<a)\) on the other sites of the coset.
The estimate [C1653, (4)](Yin_C_A1653_v1.md#one-coset) and (5) now give
\[
        \mathbb P\!\left(U_{g,i}<\frac{\beta_i d_i a}{\beta_i+a}\right)
              \le \frac{q}{\epsilon_i}\mathbb P(U_{g,3-i}<a).        \tag{6}
\]

### Iteration

Define \(a_{0,i}=1\) and \(a_{l+1,i}=\beta_i d_i a_{l,3-i}/(\beta_i+a_{l,3-i})\).
Two applications of (6) at each step give
\[
                        \mathbb P(U_{g,i}<a_{2k,i})\le\theta^k.
\]
At the same time
\[
      a_{2k+2,i}^{-1}
         =D^{-1}a_{2k,i}^{-1}+ (D\beta_{3-i})^{-1}
                                      +(d_i\beta_i)^{-1}.
\]
Thus \(a_{2k,i}\ge cD^k\) for some \(c>0\) independent of \(k,i\), by summing a geometric series after multiplying by \(D^{k+1}\).
By (4) and independence,
\[
           \mathbb P(V_g>c^{-1}D^{-k}\mid g\in Y)\le\theta^{2k}.
\]
Summing over consecutive intervals of these thresholds and using (3) proves (1).

A finite inverse diagonal excludes any component of the coordinate vector in the kernel.
Countability over selected sites therefore gives injectivity.
For \(0<\gamma\le1\), concavity applied to the spectral measure at the selected root bounds the diagonal of \((A+sI_Y)^{-\gamma}\) by \(V_g^\gamma\) there.
Taking expectation including the root selection indicator and then decreasing \(s\) to zero proves finiteness in (2).
Spectral integration gives its second bound.
Both support traces in the [smooth example](Yin_C_A1654_v1.md#half-circles-and-injectivity) are \(1/2\), so for \(0<q<1/2\) one may take both \(\epsilon_i\) strictly between \(q\) and \(1/2\), as asserted.

## Current assessment

[Selected decision](#decision-reviewed-branch-energies)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T12:38 |
| status | open |
| reason | The branch infima, moment exponent and spectral interpretation await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Negative moments of inverse-distance denominators on independent sites with probability below the geometric mean of the two support traces, with a spectral estimate and a divergent-logarithm example. |
| argument | [Argument](#argument) | Truncate to two projections, bound the two costs at the endpoints of an edge, iterate a one-coset lower-tail inequality and integrate the resulting geometric estimate. |
| dependency | [C1653](Yin_C_A1653_v1.md#decision-reviewed-free-factor-comparison) | Factor conventions, coset tree and one-coset projection loss estimate. |
| dependency | [C1654](Yin_C_A1654_v1.md#decision-reviewed-free-group-examples) | Divergence and support traces in the stated application. |

### Decision reviewed-branch-energies

| Field | Value |
| --- | --- |
| date | 2026-12-24T12:41 |
| status | proved |
| reason | I accept the argument after independent checks of the variational domain, the disjoint branches, the exponent in the recursion and the trace bound on the compressed space. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Negative moments of inverse-distance denominators on independent sites with probability below the geometric mean of the two support traces, with a spectral estimate and a divergent-logarithm example. |
| argument | [Argument](#argument) | Truncate to two projections, bound the two costs at the endpoints of an edge, iterate a one-coset lower-tail inequality and integrate the resulting geometric estimate. |
| dependency | [C1653](Yin_C_A1653_v1.md#decision-reviewed-free-factor-comparison) | Factor conventions, coset tree and one-coset projection loss estimate. |
| dependency | [C1654](Yin_C_A1654_v1.md#decision-reviewed-free-group-examples) | Divergence and support traces in the stated application. |
| review | [R1616](../audits/reviews/Yin_R_A1616_v1.md#finding) | Full independent check including unbounded inverse diagonals and the example with prescribed low spectrum. |
