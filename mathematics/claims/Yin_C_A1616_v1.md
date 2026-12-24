---
author: Yin
---
# Testing determinant class of free equations by one subspace at a time

The negative logarithm of a stack of free measurements can be estimated by imposing a common positive form on the base.
This works to an additive error of half the input dimension for the regularized logarithm, even over an infinite-dimensional base.
For a finite-dimensional base a simpler test suffices.
One may hold a single subspace fixed throughout each logarithmic integral and optimize afterwards.
In particular all graph substitutions in a norm ball have uniformly bounded negative logarithms exactly when the substitutions in the same ball over the base do, provided the base tests are injective.

I developed this argument on 24 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It uses the [logarithmic identity in C1282](Yin_C_A1282_v1.md#several-summands-and-the-logarithmic-identity) and the [common inverse over a general base in C1613](Yin_C_A1613_v1.md#the-easy-direction-and-the-common-metric).
Compare the [exact two-summand variational formula in C691](Yin_C_A0691_v1.md#positive-summands), which uses an additional optimization for each summand.

## Statement

Use [the setup of C1613](Yin_C_A1613_v1.md#statement).
Thus \(Z\) stacks \(m\ge2\) bounded measurements \(X_i\) with \(A_i=X_i^* X_i\) free over a unital von Neumann base \(\mathcal B\) in a finite von Neumann algebra with faithful normal finite trace \(\mathrm t\), for the trace preserving expectation \(E\).
Write \(T=Z^*Z\), \(n=\mathrm t(I)>0\) on the inputs, \(\ell=\mathrm t\log\) on positive invertibles, and use summed traces in rectangular matrix problems.
Only the Grams matter, so one can take the measurements to be their positive square roots.
For an operator \(B\) use
\[
 \begin{split}
   p_B(q)&=\mathrm t\mathbf1_{[0,q]}(|B|),\qquad
   r_q(B)=\mathrm t\mathbf1_{(q,\infty)}(|B|),\qquad \nu_B=p_B(0),\\
   K_u(B)&=\int_0^u p_B(e^{-v})\,dv,\qquad
   J_u(B)=K_u(B)-u\nu_B,\qquad \nu=\nu_Z .
 \end{split}
\]
Thus \(J_\infty\), by passage to the limit, is the negative logarithmic integral with zero omitted.

### Positive forms

For \(s>0\) and \(Q\) positive boundedly invertible in the base put
\[
      \Phi_s(Q)=-\ell(Q)+s\,\mathrm t(Q)
                     +\sum_i\ell(I+X_i Q X_i^*).
\]
Then
\[
 \boxed{\quad
     \ell(T+sI)\le\inf_Q\Phi_s(Q)\le
         \Phi_s\big(E((T+sI)^{-1})\big)\le\ell(T+sI)+n .\quad}       \tag{1}
\]
Consequently \(Z\) is injective of determinant class if and only if \(\inf_Q\Phi_0(Q)>-\infty\).
With an arbitrary kernel, \(J_\infty(Z)<\infty\) if and only if
\[
               \inf_{u\ge0,\,Q}\big\{\Phi_{e^{-2u}}(Q)+2u\nu\big\}
                         >-\infty .
\]

### A fixed projection in each integral

For any projection \(W\) in the base use \(d_q(W)=\mathrm t(W)-\sum_i r_q(X_i W)\).
For \(0\le u<\infty\) put
\[
 \begin{split}
 D_u
 &=\sup_W\int_0^u (d_{e^{-v}}(W)-\nu)_+\,dv\\
 &=\sup_{\substack{W\\0\le w\le u}}
       \left\{\sum_i K_w(X_i|_W)-\big((m-1)\mathrm t(W)+\nu\big)w\right\},
 \qquad
 L=\frac n2\left(1+\log(2\max(1,\|Z\|)^2)\right).
 \end{split}
\]
Here \(X_i|_W\) counts only the input corner \(W\).
For every integer \(k\ge1\),
\[
       D_u-\tfrac n2\log m\le J_u(Z)
                        \le kD_u+nu/k+L .                            \tag{2}
\]
If every selfadjoint element of the base has at most \(d\) distinct spectral values, the suprema in \(D_u\) are attained and
\[
           \boxed{\qquad J_u(Z)\le d D_u+L .\qquad}                \tag{3}
\]
In particular for this base, determinant class is equivalent to \(D_\infty=\sup_u D_u<\infty\).
The two bounds give the same equivalence for uniform bounds on families with bounded \(m,n,d,\|Z\|\).

### A norm ball of graphs

In the setting of [C1615 (3)](Yin_C_A1615_v1.md#substitution-on-a-bounded-graph) let \(T(Y)=X_0+X_1Y\), \(A=[X_0,X_1]\), and take \(\|Y\|\le M\) in the second algebra.
In this paragraph denote the column counts of \(X_0,X_1\) by \(a,b\), so the stack
\[
                        Z_Y=\binom{A}{[-Y,I]}
\]
has \(n=a+b\) columns.
Let \(d\) be the bound on spectral values in the amplified base on \(n\) inputs.
Assume \(T(B)\) is injective for every \(b\)-by-\(a\) matrix \(B\) over the base with norm at most \(M\).
Write
\[
   H_u=\max_{\|B\|\le M}J_u(T(B)),\qquad
   C=2(1+M)(1+\|X_1\|),\qquad
   L_*=\frac n2\left(1+\log\big(2(\|A\|+1+M)^2\big)\right).
\]
Then for finite \(u\),
\[
    H_u\ \le\ \sup_{\|Y\|\le M}J_u(T(Y))
     \ \le\ d H_u+dn\log\max(4,C)+L_* .                             \tag{4}
\]
Every \(T(Y)\) here is injective.
The same bounds hold with suprema at infinity.
Thus uniform boundedness of the truncated integrals can be tested on the base at each given truncation.
At infinity finiteness of the supremum is also equivalent to a uniform finite lower bound on the full logarithmic determinant, by the norm bound.

## Argument

### Comparing positive forms

For positive \(U,V\) one has
\[
           \ell(I+U+V)\le\ell(I+U)+\ell(I+V).
\]
Factor out \(I+U\) by congruence and use [bounded multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation).
The remaining logarithm equals \(\ell(I+V^{1/2}(I+U)^{-1}V^{1/2})\) by polar decomposition, and is at most \(\ell(I+V)\).
After congruence by \(Q^{1/2}\) we can majorize \(Q^{1/2}(T+sI)Q^{1/2}\) by adding \(I\).
Applying the preceding inequality repeatedly, using \(\ell(I+sQ)\le s\,\mathrm t(Q)\) and moving between the two supports of \(X_i Q^{1/2}\), proves the lower comparison in (1).

For the other comparison put \(C=E((T+sI)^{-1})^{-1}\).
With \(E_i\) the expectation onto the algebra generated by the base and \(A_i\), use
\[
              H_i=E_i((T+sI)^{-1})^{-1}-A_i .
\]
As in [C1613 (4)](Yin_C_A1613_v1.md#the-easy-direction-and-the-common-metric) and [C1287 (3)](Yin_C_A1287_v1.md#the-cost-of-the-shared-inputs), these are in the base,
\[
          sI\le H_i\le C,\qquad E((A_i+H_i)^{-1})=C^{-1},
                 \qquad \sum_i H_i=(m-1)C+sI .
\]
Here \(sI\le C\le(\|T\|+s)I\).
For clarity, the derivative argument in [C1282 (4)](Yin_C_A1282_v1.md#several-summands-and-the-logarithmic-identity) works over this general base.
The \(H_i,C\) are norm differentiable in \(s>0\).
The traced logarithm has derivative \(\mathrm t(B^{-1}B')\) at positive invertible \(B\), by local power series and cyclicity.
Hence
\[
      \ell(T+sI)=\sum_i\ell(A_i+H_i)-(m-1)\ell(C).
\]
Indeed differentiation on the right gives \(\mathrm t(C^{-1})\) by the two identities above, and division of all logarithm arguments by \(s\) shows the difference vanishes at infinity.

Increasing \(H_i\) to \(C\) costs at most \(\mathrm t(C^{-1}(C-H_i))\) by integration along the segment, inverse order and the expectation.
These costs sum to \(n-s\,\mathrm t(C^{-1})\).
Factoring out \(C\) in each new logarithm now proves the last bound in (1).
By exchanging the infima in \(Q\) and \(s>0\) we get the assertion at zero, since a kernel makes \(\ell(T+sI)\) tend to \(-\infty\).
More explicitly, for \(s=e^{-2u}\), spectral integration gives
\[
    -2K_u(Z)\le\ell(T+sI)
               \le -2K_u(Z)+n\log(2\max(1,\|Z\|)^2).                \tag{5}
\]
Indeed \(x^2+s\) is at least \(\max(\min(1,x)^2,s)\) and at most \(2\max(1,\|Z\|)^2\) times this quantity for \(x\in[0,\|Z\|]\).
This proves the assertion for arbitrary kernel after adding \(2u\nu\).

### From the metric to one projection at a time

The function \(v\mapsto d_{e^{-v}}(W)-\nu\) is nonincreasing.
Its positive part therefore integrates to the largest prefix integral, which proves the second expression for \(D_u\).
For a finite-dimensional base the projection space is compact, and each \(K_w(X_i|_W)\) depends continuously on \(W,w\) at finite \(w\).
Indeed the integrand on singular values is \(\min(w,\log^- x)\) with value \(w\) at zero, and one subtracts \(w(n-\mathrm t(W))\) from the unrestricted expression for \(X_i W\).
The bound on the number of spectral values ensures finite dimension by [C1613](Yin_C_A1613_v1.md#the-exact-kernel-and-the-tails).
This proves attainment.
The lower comparison in (2) follows by integrating
\[
            (d_{e^{-v}}(W)-\nu)_+\le p_Z(\sqrt m\,e^{-v})-\nu
\]
from C1613 (1), using \(n\) on the initial interval up to \(\tfrac12\log m\).

For the upper bounds take \(s=e^{-2u}\) and \(C\) as above.
We may assume \(u>0\).
Write \(F=(-\tfrac12\log C)_+\), so \(0\le F\le uI\).
Choose a nonnegative finite-valued function \(F_0\) of \(F\) with \(0\le F_0\le F\).
List its distinct positive values in decreasing order
\[
              u_1>\dots>u_h>0,\qquad u_{h+1}=0,\qquad
              W_j=\mathbf1_{[u_j,\infty)}(F_0),\qquad
              I_j=(u_{j+1},u_j] .
\]
Allow the empty list with \(u_1=0\).
Then
\[
         \ell(C)\ge-2\sum_j\mathrm t(W_j)|I_j|
                                  -2\mathrm t(F-F_0),\qquad
         C^{-1}\ge e^{2u_j}W_j .
\]
The latter inequality compares the output Grams of \(X_i C^{-1/2}\) and \(e^{u_j} X_i W_j\), so by intersection of spectral subspaces,
\[
 \begin{split}
    \ell(I+X_i C^{-1}X_i^*)
       &\ge 2\int_0^\infty r_{e^t}(X_i C^{-1/2})\,dt\\
       &\ge 2\sum_j\int_{I_j}r_{e^{-(u_j-t)}}(X_i W_j)\,dt .
 \end{split}
\]
The first inequality uses \(\log(1+x^2)\ge2\log^+x\).
Insert these estimates into \(\Phi_s(C^{-1})\), discard its nonnegative linear term, and use (1) and (5).
After subtracting the kernel contribution, this gives
\[
 \begin{split}
 J_u(Z)&\le L+\mathrm t(F-F_0)
          +\sum_j\int_0^{|I_j|}(d_{e^{-v}}(W_j)-\nu)\,dv
                                      -\nu(u-u_1)\\
       &\le L+\mathrm t(F-F_0)+hD_u .
 \end{split}
\]
Rounding \(F\) down to multiples of \(u/k\) gives \(h\le k\) and \(\mathrm t(F-F_0)\le nu/k\).
Taking \(F_0=F\) for a base with at most \(d\) spectral values gives \(h\le d\) and no rounding error.
This proves (2) and (3), and monotone limits give the uniform assertions.

### One graph for all thresholds of a trial

By C1615 (3), each \(T(Y)\) is injective, so \(Z_Y\) is injective by its second equation.
The graph embedding gives \(p_{T(Y)}(q)\le p_{Z_Y}(q)\) as in [C1615](Yin_C_A1615_v1.md#projection-of-a-graph).
The maximum defining \(H_u\) exists by continuity as above, since the kernels vanish and the base ball is compact.

Fix a trial projection \(W\) for \(Z_Y\).
We claim there is a **single** \(B\) over the base of norm at most \(M\) such that
\[
                  d_q(W)\le p_{T(B)}(Cq)\qquad (0<q<1/4).           \tag{6}
\]
Indeed let \(\pi\) be first-coordinate projection from the two blocks, and decompose the space \(W\) into the singular spaces of \(\pi|_W\).
They are mutually orthogonal in the first coordinates and also in the second coordinates, since the full spaces are mutually orthogonal and the first-coordinate Gram acts diagonally.
For every positive singular value \(\sigma\), write the corresponding space as a graph from its first-coordinate image to its second-coordinate image.
The graph map has norm \(\sqrt{1-\sigma^2}/\sigma\).
Contract it radially to norm at most \(M\) and take the orthogonal sum of these contracted maps, extending by zero off the first-coordinate images.
This gives the required base matrix \(B\).

For threshold \(q\), the upper space \(W_1\) in the [proof of C1615](Yin_C_A1615_v1.md#projection-of-a-graph) uses precisely the positive singular spaces of slope at most \(M'=M+2q(1+M)\).
On their first-coordinate images the new map differs from the original by at most \(2q(1+M)\) in norm, by orthogonality of both the domains and the images.
This is the only approximation needed there.
Indeed the other spaces contribute their whole dimension to \(r_q([-Y,I]W)\), while intersecting \(W_1\) with the low space of \(A W\) leaves dimension at least \(d_q(W)\).
On projection to the first coordinates the norm of \(T(B)\) on this intersection is at most
\(q\sqrt{1+(M')^2}+2q(1+M)\|X_1\|\le Cq\).
This proves (6).

Use \(n\) on \(0\le v\le\log\max(4,C)\).
For larger \(v\) integrate (6) at \(q=e^{-v}\), replacing \(v\) by \(v-\log C\) on the right.
Since the same \(B\) is used throughout, this proves
\[
                      D_u(Z_Y)\le n\log\max(4,C)+H_u .
\]
Apply (3) and the bound \(\|Z_Y\|\le\|A\|+1+M\).
The opposite inequality in (4) follows by inclusion of the base.
The limit assertion follows by exchanging suprema, completing the proof.

## Current assessment

[Selected decision](#decision-reviewed-fixed-integrals)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T08:50 |
| status | open |
| reason | The metric error, truncation at the kernel and fixed graph comparison require independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Positive-form estimates over arbitrary bases, fixed-subspace integrals, determinant class and norm-bounded free substitutions at every truncation. |
| argument | [Argument](#argument) | Use subordination and a tangent bound for a common positive form. Split its logarithm into levels and restart the integral at each level. Clip the orthogonal graph components simultaneously at all thresholds. |
| dependency | [C1613](Yin_C_A1613_v1.md#decision-reviewed-free-thresholds) | Setup, inverse identities, intersection comparison and compactness. |
| dependency | [C1282](Yin_C_A1282_v1.md#decision-reviewed-moving-scales) | Logarithm identity and tangent argument, repeated here for the general base. |
| dependency | [C1287](Yin_C_A1287_v1.md#decision-reviewed-path-bound) | Positive resolvent identities for two grouped summands. |
| dependency | [C1615](Yin_C_A1615_v1.md#decision-reviewed-free-subspaces) | Injectivity on a norm ball and the two graph subspaces at a given threshold. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Logarithms under bounded invertible congruence. |
| support | [C691](Yin_C_A0691_v1.md#positive-summands) | Comparison with an exact variational formula for two summands. |

### Decision reviewed-fixed-integrals

| Field | Value |
| --- | --- |
| date | 2026-12-24T08:53 |
| status | proved |
| reason | I accept the metric comparison and the tests on fixed projections after checking the independent finding. The linear term cancels in the tangent estimate, the unused kernel term has the favorable sign, and orthogonality permits a single graph throughout each integral. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Positive-form estimates over arbitrary bases, fixed-subspace integrals, determinant class and norm-bounded free substitutions at every truncation. |
| argument | [Argument](#argument) | Use subordination and a tangent bound for a common positive form. Split its logarithm into levels and restart the integral at each level. Clip the orthogonal graph components simultaneously at all thresholds. |
| dependency | [C1613](Yin_C_A1613_v1.md#decision-reviewed-free-thresholds) | Setup, inverse identities, intersection comparison and compactness. |
| dependency | [C1282](Yin_C_A1282_v1.md#decision-reviewed-moving-scales) | Logarithm identity and tangent argument, repeated here for the general base. |
| dependency | [C1287](Yin_C_A1287_v1.md#decision-reviewed-path-bound) | Positive resolvent identities for two grouped summands. |
| dependency | [C1615](Yin_C_A1615_v1.md#decision-reviewed-free-subspaces) | Injectivity on a norm ball and the two graph subspaces at a given threshold. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Logarithms under bounded invertible congruence. |
| support | [C691](Yin_C_A0691_v1.md#positive-summands) | Comparison with an exact variational formula for two summands. |
| review | [R1576](../audits/reviews/Yin_R_A1576_v1.md#finding) | Independent inspection of the common metric, truncations, projection intervals, graph clipping and all limiting comparisons. |
