---
author: Yin
---
# The kernel dimension after independent erasure on a free product

For a sum of two positive operators from the free factors, retain each column independently and compress to the retained sites.
The kernel dimension of this compression can be evaluated at a pair of probabilities for vanishing energies.
They satisfy two equations involving only the closed spans of independently sampled columns on the individual factors.
An estimate with convex conjugates then bounds this dimension without having to select a solution of the equations.

I obtained the identities on 24 December 2026 UTC for Yin on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S3](../strategies/Yin_S_A0003.md#route) for [A0004](../tasks/Yin_T_A0004_v2.md#contract).
The small singular values enter through the [branch energies of C1656](Yin_C_A1656_v1.md#truncation-and-the-branch-energies), used here for the original operators.

## Statement

On \(G=H_1*H_2\) take the positive contraction
\[
                        K=B_1+B_2,\qquad B_i=\alpha_i P_i
\]
from [C1653](Yin_C_A1653_v1.md#statement).
Let \(R_i\) be the support of \(B_i\) on the factor and set \(p_i=\tau_i(R_i)>0\) with the group trace there.
Use the functions \(f_i=f_{R_i}\) and \(h_i=h_{R_i}\) of [C1657](Yin_C_A1657_v1.md#statement).
For an independent Bernoulli mask \(Y\) on \(G\) of probability \(0<q<1\), put \(A=YKY|_Y\), with restricted expected trace \(\mathrm t_Y\).
Write
\[
                           \delta=\mathrm t_Y\mathbf1_{\{0\}}(A).
\]

View sites as edges of the [coset tree](Yin_C_A1653_v1.md#ordering-by-removal-times).
For \(s\ge0\), delete edge \(g\) and on the component on side \(H_i g\) minimize
\[
           \sum_{C=H_j h}\langle B_j(w|_C),w|_C\rangle
                             +s\sum_{b\ne g}|w_b|^2,                \tag{1}
\]
summing over the coset vertices and the other edges of that component.
Here \(w_g=1\) at the entering edge regardless of its bit, and all other coefficients have finite support on the selected edges of the component.
Let \(U_{g,i}(s)\) be the infimum, and put \(u_i=\mathbb P(U_{g,i}(0)=0)\), independent of \(g\).
Then
\[
    \boxed{\quad
       u_1=h_1(q u_2),\qquad u_2=h_2(q u_1),\qquad
       \delta=f_1(q u_2)+f_2(q u_1)-q u_1u_2 .
          \quad}                                                     \tag{2}
\]
In particular for \(i\ne j\),
\[
         0\le\delta=f_i(q u_j)-f_j^*(u_j)
              \le \Phi_{p_i}(q u_j)-\Phi_{1-p_j}(u_j)
                              \quad\text{if }0<p_j<1,               \tag{3}
\]
where \(\Phi_p(x)=x-p+p(1-x)^{1/p}\).
The probabilities in (2) refer to the variational definition (1).
The first two equations alone need not specify the pair uniquely.

## Argument

### Zero energy and zero cost competitors

Fix side \(i\) at \(g\), writing \(j=3-i\).
On \(C=H_i g\) the incoming variables \(U_{b,j}(s)\), \(b\in C\), are independent and identically distributed and independent of all the bits on \(C\).
Indeed they use disjoint components beyond the incident edges, without using the entering bits.
All the quantities are measurable by countable approximation of coefficients.
As \(s\downarrow0\) each infimum decreases to the one at zero by testing fixed competitors.
By homogeneity and disjointness the branch formula is
\[
 U_{g,i}(s)=\inf_v\left\{
      \|B_i^{1/2}(\delta_g+v)\|^2+
             \sum_{b\in C\setminus\{g\}}(s+U_{b,j}(s))|v_b|^2
                         \right\},                                 \tag{4}
\]
where \(v\) has finite support in \((C\setminus\{g\})\cap Y\).
Every competitor in (1) costs at least the displayed value for its coset coefficients.
Conversely only finitely many entering coefficients are used, so each outgoing contribution can be approximated to arbitrary accuracy by a finite competitor in its branch.
The same splitting at a selected \(g\) and the minimum formula in [C1656](Yin_C_A1656_v1.md#truncation-and-the-branch-energies) give
\[
        \langle(A+sI_Y)^{-1}\delta_g,\delta_g\rangle
                    =(s+U_{g,1}(s)+U_{g,2}(s))^{-1}\qquad(s>0).     \tag{5}
\]

On the coset let \(E=Y|_C\) and use the incoming diagonal
\[
             Z_s(b)=s+U_{b,j}(s),\qquad D=E\mathbf1_{\{0\}}(Z_0).
\]
Thus \(D\) has independent bits of probability \(q u_j\).
All operators in this coset calculation are stationary under the factor action after identifying the coset with the factor.
Use its expected root trace \(\mathrm t_i\).
The incoming variables are bounded for bounded \(s\) by using the entering edge alone.

We prove the first two equations of (2) by conditioning on \(g\notin Y\), an event of positive probability independent of (4) and of the other bits of \(D\).
On this event, \(U_{g,i}(0)=0\) precisely if
\[
          (B_i^{1/2}\delta_g,0)
                \in W:=\overline{\operatorname{ran}
                              \binom{B_i^{1/2}E}{Z_0^{1/2}E}} .
\]
This follows from (4) by density of finite competitors.
Inside the stationary algebra, before conditioning, we have almost surely
\[
        W\cap(\ell^2(C)\oplus0)
                      =\overline{\operatorname{ran} B_i^{1/2}D}
                                                          \oplus0.  \tag{6}
\]
Indeed the projection to the second coordinate on \(W\) has range dense in the space of \(E-D\).
The original stack on \(E\) has kernel \(D\wedge(1-R_i)\) there.
Subtracting the second range dimension from the dimension of \(W\) by polar decomposition gives exactly the rank of \(B_i^{1/2}D\).
Inclusion and faithfulness give (6).

In the space of \(R_i\), the inverse image of \(\overline{\operatorname{ran} B_i^{1/2}D}\) under \(B_i^{1/2}\) equals \(\overline{\operatorname{ran} R_iD}\).
Indeed it contains the latter space and maps injectively into the target.
The target and the latter space have equal dimensions by the common kernel on \(D\), so again there is equality.
Consequently on \(g\notin Y\) the zero energy event agrees almost surely with
\[
                  R_i\delta_g\in\overline{\operatorname{ran}R_iD}.
\]
This is the closed span test on the other sites with probability \(q u_j\), giving \(u_i=h_i(q u_j)\).

### Trace of the incoming contribution

For \(s>0\) work on \(E\) with the operator
\[
           C_s=E(B_i+Z_s)E|_E,\qquad
           L_s=Z_s^{1/2} C_s^{-1} Z_s^{1/2}
\]
using restrictions of diagonal operators to this space.
Thus \(0\le L_s\le I_E\).
We claim
\[
                      \lim_{s\downarrow0}\mathrm t_i(D L_s)
                                                 = f_i(q u_j).      \tag{7}
\]
The kernel of \(C_0\) in \(E\) is \(D\wedge(1-R_i)\), with trace \(f_i(q u_j)\).
For a lower bound, \(L_s\) is identity on the space \(Z_s^{1/2}(D\wedge(1-R_i))\), meaning the image of the corresponding range under \(Z_s^{1/2}\).
Indeed \(C_s w=Z_s w\) for each vector \(w\) in that intersection.
This space lies in \(D\) and has unchanged dimension since \(Z_s\ge sI\).

For an upper bound use cyclicity to take the trace of
\[
                     C_s^{-1/2} D Z_s C_s^{-1/2}\le I_E .
\]
On the spectral space of \(C_s\) up to \(a>0\) this contributes at most \(\mathrm t_i\mathbf1_{[0,a]}(C_0)\), using \(C_s\ge C_0\) and dimension comparison by intersection with the complementary spectral space.
The rest contributes at most \(\mathrm t_i(D Z_s)/a\).
This tends to zero as \(s\downarrow0\) for fixed \(a\), by bounded convergence.
Decrease \(a\) to zero to prove (7).

At a site \(g\in Y\), the diagonal of \(L_s\) from side \(i\) is
\[
             l_i(s)=\frac{s+U_{g,j}(s)}
                                {s+U_{g,1}(s)+U_{g,2}(s)}
\]
by minimizing the quadratic form of \(C_s\) with coordinate one, using (4).
Hence the left side in (7) before the limit is the expectation at the root of
\[
              \mathbf1_{g\in Y}\mathbf1_{\{U_{g,j}(0)=0\}}\,l_i(s).
\]
On the event where exactly one of the two limiting energies vanishes, any term with both indicators one tends to zero.
Both indicators for a side cannot be one when neither energy vanishes.
When both vanish and the site is selected, the terms sum to
\[
                      1+\frac{s}{s+U_{g,1}(s)+U_{g,2}(s)}.
\]
By (5) the second term converges to the diagonal of the kernel projection of \(A\), which is zero if either limiting energy is positive.
All terms are bounded and the two energies are independent of one another and of the entering bit.
Adding (7) for the two sides gives \(f_1(q u_2)+f_2(q u_1)=q u_1u_2+\delta\).
This proves (2).
Applying [C1657 (3)](Yin_C_A1657_v1.md#statement) gives (3).

For the nonuniqueness observation take both projections to be averaging on factors of order three and use positive weights summing to one.
Then \(h_i(x)=1-(1-x)^2\).
For \(1/2<q<1\) the first two equations admit both equal coordinates zero and both equal to \((2q-1)/q^2\).

## Current assessment

[Selected decision](#decision-reviewed-branch-nullity)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T12:46 |
| status | open |
| reason | The zero energy equivalence, the trace limit in singular corners and the combination of the two branches await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact equations for the zero energy probabilities and the nullity of the compressed sum, an upper bound using conjugates and the ambiguity of the first two equations. |
| argument | [Argument](#argument) | Split the variational problem on the two branches, identify zero energy by the dimensions in a stack and evaluate the trace of the incoming diagonal fraction at vanishing shift. |
| dependency | [C1653](Yin_C_A1653_v1.md#decision-reviewed-free-factor-comparison) | Factor conventions and coset tree. |
| dependency | [C1656](Yin_C_A1656_v1.md#decision-reviewed-branch-energies) | Inverse diagonal by minimization and disjoint branch domains. |
| dependency | [C1657](Yin_C_A1657_v1.md#decision-initial) | Supporting probability, convex conjugate and universal upper bound on the kernel dimension in one factor. |
| dependency | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | Traces and dimension calculations for stationary subspaces. |

### Decision reviewed-branch-nullity

| Field | Value |
| --- | --- |
| date | 2026-12-24T12:50 |
| status | proved |
| reason | I accept the proof after independent inspection of the zero cost identification, trace localization on incoming sites, and the sum of the two fractions at zero shift. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact equations for the zero energy probabilities and the nullity of the compressed sum, an upper bound using conjugates and the ambiguity of the first two equations. |
| argument | [Argument](#argument) | Split the variational problem on the two branches, identify zero energy by the dimensions in a stack and evaluate the trace of the incoming diagonal fraction at vanishing shift. |
| dependency | [C1653](Yin_C_A1653_v1.md#decision-reviewed-free-factor-comparison) | Factor conventions and coset tree. |
| dependency | [C1656](Yin_C_A1656_v1.md#decision-reviewed-branch-energies) | Inverse diagonal by minimization and disjoint branch domains. |
| dependency | [C1657](Yin_C_A1657_v1.md#decision-reviewed-sampled-rank) | Supporting probability, convex conjugate and universal upper bound on the kernel dimension in one factor. |
| dependency | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | Traces and dimension calculations for stationary subspaces. |
| review | [R1618](../audits/reviews/Yin_R_A1618_v1.md#finding) | The full equations, upper bound and nonuniqueness example with the supporting inequalities on each factor. |
