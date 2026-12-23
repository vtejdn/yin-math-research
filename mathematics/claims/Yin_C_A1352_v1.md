---
author: Yin
---

# Weighted translation identities and the obstruction to rounding a local trace

On 23 December 2026 UTC Yin proposed using the variational construction of Bunina, Miasnikov and Muliarchyk with the ordinary finite-rank commutator equation in [S99](../strategies/Yin_S_A0099.md#breakthrough-target-and-mechanism) for [A0001](../tasks/Yin_T_A0001_v1.md#contract).
I developed this test with three delegated researchers working on the weighted estimate, the boundary pairing and the local trace.
The local trace recovers the von Neumann rank exactly.
Even on the integers, every optimal realization for a suitable integral matrix has a local compression with two eigenvalues equal to one half.
The same example forces large errors for all scalar cutoffs approaching one in the weighted commutator estimate.

[BMM26, §4 and Example 7.3](../literature/pdf/BMM26--arxiv-v1.pdf#page=8) give the variational selection and an example where a choice of realization matters for subgroup compression.
Here we fix the radial weight, vary over **all** optimal realizations and compress at a single site.
We use the [argument of §4](../audits/literature/BMM26/Yin_U001.md#the-variational-argument-in-4) with an elementary large-exponent convolution bound.
We do not assume the geometric estimates of §§5–6.

## Statement

### Setup

Use a finite generating list of length \(d\ge1\) for \(G\), with word length defined using the generators and their inverses.
Write \(H_k=\ell^2(G)^k\), \(D=D_t\) for multiplication by \(e^{t|x|}\) with its maximal domain and
\[
             t>0,\qquad c=\sum_{x\in G}e^{-2t|x|}<\infty .
\]
For example \(2t>\log(2d)\) suffices.
We write \(\rho_s\delta_x=\delta_{xs}\) as in [C1057](Yin_C_A1057_v1.md#the-commutator-equation), so \(R_g=\rho_{g^{-1}}\) is a representation.
Use the same notation on different multiplicity spaces.
The usual trace is \(\operatorname{Tr}\).
Write \(\tau\) for the group trace summed on matrix diagonals, including countable sums on positive operators.

Let \(B\) be a finite matrix over \(\mathbb CG\) with \(k\) columns, acting by left convolution.
Set \(Q=I-\pi_{\ker B}\), \(r=\tau(Q)>0\).
With \(J=\{1,\ldots,k\}\times G\), use an output copy of \(H_k=\ell^2(J)\) at each site.
Write \(E:H_k\to\ell^2(G,\ell^2(J))\) for injection at the identity.
Call \(M=M^*\in\mathcal B(H_k)\) admissible if \(M=MQ\) and \(c\|DM\|_{\mathrm{HS}}^2\le1\), requiring \(M H_k\subseteq\operatorname{Dom} D\).
Write
\[
          (T_M u)(x)=M R_x u,\qquad A_M=T_M^* T_M .
\]
Here \(R_xu\) has value \(u(yx)\) at \(y\).
An optimal realization means an admissible \(M\) satisfying
\[
        \tau((A_M+\varepsilon I)^{-1}A_L)\le r
               \qquad(\varepsilon>0,\ L\text{ admissible}).                \tag{1}
\]
Such an \(M\) exists.
Let \(T=T_M,\ P=\pi_{\overline{\operatorname{ran}T}},\
P_g=E^*P R_g E,\ C=P_e\) and \(W=\sqrt{rc}\,DM\).

### The weighted pairing

For every optimal realization one has
\[
 \begin{split}
 C&=W^*W,\qquad \operatorname{Tr} C=r,\\
 P_g&=W^*(D R_g D^{-1})W=W^*(D^{-1} R_g D)W,\\
 \sum_{g\in G}\|P_g\|_{\mathrm{HS}}^2&=r,\qquad
 \operatorname{Tr}(C-C^2)=\sum_{g\ne e}\|P_g\|_{\mathrm{HS}}^2 .
 \end{split} \tag{2}
\]
The conjugated translations denote their bounded extensions.
Thus the two exponential weights cancel in a precise pairing.
For finitely supported scalar \(a\), the Hilbert–Schmidt norm of \(\sum_g a_g W^*(D R_g D^{-1})W\) is at most \(\sqrt r\|a\|_2\).

For a finite-rank tuple on \(H_k\) let \(F=\partial K=\sum_s[\rho_s,K_s]\).
If the ranges of all \(K_s,K_s^*\) are in \(\operatorname{ran}M\), then
\[
                         \operatorname{Tr}(D F D)=0.                       \tag{3}
\]
Here the weighted expression extends from \(\operatorname{Dom}D\) to a bounded finite-rank operator.
For arbitrary finite-rank \(K_s\), \(\operatorname{Tr}(A F)=0\) for every bounded right-equivariant \(A\) on the same space.
In particular one can always use \(Q\), or \(P\) for tuples on the output space.
Changing a tuple by any element of \(\ker\partial\) leaves all defined pairings with its boundary unchanged.

### A lower bound for scalar compressions

Assume \(G\) torsion-free.
Let \(0\le f\le1\) be in \(\ell^1(G)\) and act by scalar multiplication at the sites.
Then \(C_f=P f P\) is trace class, and
\[
 \begin{split}
 \operatorname{Tr} C_f&=r\sum_x f(x),\\
 \operatorname{Tr}(C_f-C_f^2)
  &=\sum_g\|P_g\|_{\mathrm{HS}}^2
                      \sum_x f(x)(1-f(gx))
    \ \ge\ \|f\|_\infty\operatorname{Tr}(C-C^2).
 \end{split} \tag{4}
\]
If \(\sum f=1\), the last lower bound can be replaced by \(\operatorname{Tr}(C-C^2)\).
For every finite-rank orthogonal projection \(L\) on the output space,
\(\|C_f-L\|_1\ge\operatorname{Tr}(C_f-C_f^2)\).
These assertions use only the equivariance and finite group trace of \(P\).

### An integral example forcing the defect for all choices

Let \(G=\mathbb Z\times H\) for any finitely generated group \(H\), including the trivial group, with the sum word length.
For every integer \(q>(2d)^2\) take \(t=\tfrac12\log q\).
There is a finite integral group-ring row \(B\) with \(r=1\) and no positive spectral gap on the complement of its kernel, such that **every** optimal realization has
\[
           C=\tfrac12\pi_{\mathcal V}
           \quad\text{for the same two-dimensional }\mathcal V.
                                                                         \tag{5}
\]
In fact \(P\) has finite propagation.
For some \(\kappa>0\), independent of the realization, every scalar \(f\in c_0(G)\) satisfies
\[
 \big\|(I-P)(fT-Tf)D\big\|
 \ \ge\ \kappa\sup_{x\in\mathbb Z} e^{t|x|}
       |f(x+1,e_H)-f(x-1,e_H)|.                                         \tag{6}
\]
The norm on the left is the supremum on finitely supported unit vectors and may be infinite.
For \(f=1\) on the radius \(m\) ball this is at least \(\kappa(1-e^{-2t})e^{t(m+1)}\) for integers \(m\ge0\).
No sequence of such scalar functions converging pointwise to one has a uniform bound in (6), even without a prescribed plateau.
For the indicator of the ball of radius \(m\ge1\) the norm is at least \(\kappa e^{tm}\) even with \(D\) truncated to that ball.

This concerns direct scalar compression and the indicated weighted commutator.
It leaves open the use of other cuts and signed index pairings.
Neither (3) nor the ordinary trace pairing gives the rank of the boundary.

## Argument

### Selection with a large exponent

We detail the change in hypotheses from [BMM26, §4, pp. 8–10](../literature/pdf/BMM26--arxiv-v1.pdf#page=8).
For a block convolution \(S\) from \(k\) inputs with blocks \(S_g\),
\[
 \|S\|\le\sum_g\|S_g\|_{\mathrm{HS}}
       \le\sqrt c\left(\sum_g e^{2t|g|}\|S_g\|_{\mathrm{HS}}^2\right)^{1/2}.
\]
On a tail one can replace \(c\) in this estimate by the tail sum.
For \(S=T_M\) the columns of \(S_g\) are \(M\delta_{i,g^{-1}}\).
Thus the weighted sum is \(\|DM\|_{\mathrm{HS}}^2\) by self-adjointness, and \(0\le A_M\le Q\) by equivariance of \(Q\).
The \(M\)'s form a norm compact set since both tails off a radius \(m\) ball have Hilbert–Schmidt norm bounded by \(c^{-1/2}e^{-tm}\), and the column constraints are closed by finite partial sums.
The tail estimate and norm continuity of each finite-column block give norm continuity of \(T_M\).
The Gram set is convex by using \((bM^2+(1-b)L^2)^{1/2}\) for \(0\le b\le1\) and summing squared norms on translates.

This proves the hypotheses of [Proposition 4.2](../audits/literature/BMM26/Yin_U001.md#the-variational-argument-in-4), which gives (1).
For clarity, on this compact convex set minimize the trace of \(\sum_{j=1}^n(I-A)^j/j\).
The one-sided derivative towards \(A_L\) and cyclicity give
\(\sum_{j=0}^{n-1}\tau((I-A)^j A_L)\le\tau(I-(I-A)^n)\le r\).
The summands are nonnegative, so the closed sets cut out by the upper bound \(r\) for all tests are nested in \(n\).
A common point satisfies (1) by the geometric series for the resolvent.

For any admissible \(L\) and bounded positive equivariant \(Z\) on \(H_k\),
\[
                 \tau(Z A_L)=\|L Z^{1/2}\|_{\mathrm{HS}}^2 .
\]
Indeed \(T_L Z^{1/2}\) has identity row \(L Z^{1/2}\) and summing the squared column norms at the identity equals the squared norm of that row over all input sites by equivariance.
Use \(Z=(A_M+\varepsilon I)^{-1}\).
Testing with \(L^2=uu^*/(c\|Du\|^2)\), \(L\ge0\), for \(0\ne u\in QH_k\cap\operatorname{Dom}D\), gives
\[
        \langle u,(A_M+\varepsilon I)^{-1}u\rangle\le rc\|Du\|^2 .
\]
The kernel of \(A_M\) is perpendicular to every such \(u\) by letting \(\varepsilon\) decrease to zero.
The translates of the rows of \(B\) as adjoint columns span a dense subspace of \(QH_k\) and are finitely supported.
Thus \(\ker T=\ker B\) and polar decomposition gives \(\tau(P)=r\).
By the spectral theorem \(A_M^{-1/2}u\) on the support has norm at most \(\sqrt{rc}\|Du\|\).
Applying the polar partial isometry of \(T\) gives the unique \(v(u)\in\operatorname{ran}P\) with \(T^*v(u)=u\).
This is the estimate of BMM26 (9) on its specified domain.

### Equality on translates and the boundary

Since \(T^* E=M\), one has \(v(Mx)=PEx\) and \(C\le W^*W\).
But \(\operatorname{Tr} C=r\) and \(\operatorname{Tr} W^*W\le r\), proving equality.
The positive form
\[
      rc\langle Du,Dz\rangle-\langle v(u),v(z)\rangle
\]
therefore vanishes if either argument belongs to \(\operatorname{ran}M\), by Cauchy–Schwarz.
Every \(R_g\) preserves the form domain \(QH_k\cap\operatorname{Dom}D\) and \(v(R_gu)=R_gv(u)\).
Taking \(u=Mx,\ z=R_gMy\) proves the first formula for \(P_g\).
Taking the adjoint of the formula at \(g^{-1}\) gives the second one, since the ratios of translated weights are bounded by \(e^{t|g|}\) in both directions.
Summing squared block norms uses \(\|PE\|_{\mathrm{HS}}^2=\operatorname{Tr} C\), and subtracting the identity block gives the defect in (2).
The bound for \(a\) is Cauchy–Schwarz.

With inner products linear in the second variable, each term of \(K_s\) can be taken to be \(u z^*\) with \(u,z\in\operatorname{ran}M\) by singular value decomposition under the stated range conditions.
Its contribution to (3) is
\[
             \langle Dz,D\rho_s u\rangle-
                        \langle D\rho_s^*z,Du\rangle=0
\]
by (2), interpreted as forms.
Only one weight is needed on each vector.
For bounded equivariant \(A\), cyclicity gives \(\operatorname{Tr}(AF)=\sum_s\operatorname{Tr}([A,\rho_s]K_s)=0\).
For a rank-one \(F=\xi\eta^*\) this says \(\langle\eta,A\xi\rangle=0\).
In particular \(F^2=0\) by taking \(A=I\).
The rank is the trace of the range projection, whereas the trace of \(F\) vanishes.
The [approximation of C1057](Yin_C_A1057_v1.md#the-commutator-equation) preserves ranks and equations in the regular closure but supplies no range condition involving \(M\).

### Torsion-free orbits

Since \(\|f^{1/2}P\|_{\mathrm{HS}}^2=r\sum_x f(x)\), the operator \(C_f\) is positive trace class with that trace.
Its squared trace moment is \(\|f^{1/2}P f^{1/2}\|_{\mathrm{HS}}^2\).
The block from \(x\) to \(gx\) in \(P\) is \(P_g\).
This gives the identity in (4) by nonnegative summation.

For \(g\ne e\) all points \(g^j x\), \(j\ge0\), are distinct and \(f(g^j x)\) tends to zero.
Since \(a(1-b)\ge a-b\) on the unit square, the sum on this forward orbit alone is at least \(f(x)\).
Take the supremum over \(x\).
When \(\sum f=1\), write \(P f P\) as a convex sum of the translates of \(P E E^* P\).
Its squared Hilbert–Schmidt norm is at most \(\operatorname{Tr} C^2\), giving the second bound.
For a finite-rank projection \(L\), test \(C_f-L\) against the contraction \(I-2L\).
The resulting trace minus \(\operatorname{Tr}(C_f-C_f^2)\) is \(\operatorname{Tr}((C_f-L)^2)\ge0\).
This proves the distance bound.

### Arranging two forced directions

Write \(S=\lambda(1,e_H)\), \(L=(q+1)^2\).
Take six integer columns \(b_j\in\mathbb Z^k\), \(-3\le j\le2\), of squared length \(L\), with nonadjacent pairs orthogonal and
\[
           (h_j)_{j=-2}^2=(q,-q^2-1,0,q^2+1,-q),
                  \qquad h_j=b_j^* b_{j-1}.
\]
For each adjacent pair use \(|h_j|\) separate coordinates carrying the two signs \(1,\operatorname{sgn} h_j\), and add private entries equal to one to reach squared length \(L\).
This is possible since the shared count per column is at most \(q^2+q+1<L\).
Put
\[
              U=(6L)^{-1/2}\sum_{j=-3}^2 b_j S^j,\qquad
              B=\sqrt{6L}\,(I-S)U^* .
\]
Then \(U^*U=I\) since the \(h_j\) sum to zero.
The integral row has support projection \(Q=UU^*\) of trace one, since \(I-S\) has trivial kernel by constancy along infinite orbits.
On \(U\) applied to normalized indicators of increasingly long intervals on the integer axis, \(B\) tends to zero in norm.
The more regular row \(\sqrt{6L}\,U^*\) gives exactly the same selection problem.

Consider the form \(\|DUz\|^2\).
Its domain equals the weighted scalar domain because \(U\) and its left inverse \(U^*\) are finite sums of shifts with bounded weight ratios.
Finitely supported vectors are a form core by truncation.
On each line \(\mathbb Z\times\{h\}\) the matrix of the form is \(q^{|h|}\) times a tridiagonal matrix with diagonal \(d_n\) and entry \(w_n\) from \(n+1\) to \(n\), where
\[
             d_n=\frac16\sum_{j=-3}^2 q^{|n+j|},\qquad
             w_n=\frac1{6L}\sum_{j=-2}^2 h_j q^{|n+j|}.
\]
Indeed the overlap at \(n+j\) uses the columns \(b_j,b_{j-1}\).
The diagonal is strictly convex in the discrete sense and symmetric about \(1/2\), with minimum at \(0,1\).
The identity
\[
 q^{|p-1|}+q^{|p+1|}-(q+q^{-1})q^{|p|}
                        =(q-q^{-1})\mathbf1_{\{p=0\}}
\]
gives \(w_{-1}=(1-q^2)/(6L)\), \(w_1=-w_{-1}\), and all other entries \(w_n=0\).
The two blocks on \((-1,0)\) and \((1,2)\) have identical eigenvalues by reflection and a change of sign.
Their smaller eigenvalue \(\mu\) is positive since \(D\ge I\) and \(U\) is isometric, and is strictly below \(d_0=d_1\) since the off-diagonal entries are nonzero.
Thus the global lowest eigenspace lies on the line \(h=e_H\) and has an orthonormal basis
\[
             p_-=\alpha\delta_{-1}+\beta\delta_0,\qquad
             p_+=\beta\delta_1-\alpha\delta_2,\qquad
             \alpha,\beta>0,\quad\alpha^2+\beta^2=1 .
\]
Set \(\mathcal V=\operatorname{span}\{Up_-,Up_+\}\), \(a=1/(c\mu)\).

### All optimal realizations

Every admissible \(N\) has range in \(QH_k\) by self-adjointness, so
\[
           \tau(A_N)=\|N\|_{\mathrm{HS}}^2
             \le\mu^{-1}\|DN\|_{\mathrm{HS}}^2\le a.                        \tag{7}
\]
Equality forces \(\operatorname{ran} N\subseteq\mathcal V\) by applying the form inequality to each column.
Now take \(M_0=\sqrt{a/2}\,\pi_{\mathcal V}\), which attains equality and is admissible.
In the ordered label basis \(Up_-,Up_+\), set
\[
 F_-=\alpha S+\beta I,\qquad F_+=\beta S^{-1}-\alpha S^{-2},\qquad
 V=2^{-1/2}\binom{F_-}{F_+}.
\]
The two coordinates of \(M_0 R_x u\) are the values at \(x\) of \(\sqrt{a/2}\, F_\pm U^*u\) in the displayed order.
Thus \(T_{M_0}=\sqrt a\,V U^*\) with zero remaining labels.
One has \(V^*V=I\) since the cross terms cancel, so \(A_{M_0}=aQ\).
All tests in (1) hold by (7).

For any other optimal \(M\), use \(A_{M_0}\) as test in (1).
The trace on the corner of \(Q\) is a state.
Cauchy–Schwarz there gives \(1\ge a/(\tau(A_M)+\varepsilon)\), so (7) is an equality.
Consequently \(M\) is supported on \(\mathcal V\).
If \(Y\) is the matrix of \(M^2\) in its displayed basis, then
\[
           U^*A_M U=(F_-^*,F_+^*)Y\binom{F_-}{F_+}=a I.
\]
For the last equality, the same test and monotone convergence give \(\tau_Q(A_M^{-1})\le 1/a\) on the support \(Q\).
Equality in Cauchy–Schwarz for the positive spectral variable and its reciprocal with means \(a\) and at most \(1/a\) forces the variable to equal \(a\) almost surely.
Faithfulness gives the operator equality.

The coefficient of \(S^{-3}\) is \(-\alpha^2 Y_{12}\), so both off-diagonal entries vanish.
The coefficient of \(S\) is now \(\alpha\beta(Y_{11}-Y_{22})\).
Since \(\operatorname{Tr}Y=a\), it follows that \(Y=(a/2)I_2\).
Every optimal realization differs from \(M_0\) by a constant unitary on the two active labels, extended by the identity off them.
For \(M_0\), \(P=VV^*\) there, and its identity block is \(I_2/2\) by the disjoint supports of the two filters.
This proves (5) for every choice, also showing finite propagation.

### Scalar commutators

Use \(M_0\) since the label change commutes with every scalar cutoff.
In the two labels let \(J_0=(F_+,-F_-)/\sqrt2\).
The filters are commuting Laurent polynomials in a unitary, so \(J_0V=0\) and \(J_0^*J_0=I-VV^*\).
Take a private coordinate \(i\) of \(b_0\), and write \(\delta_x\) for the site \((x,e_H)\).
With \(\gamma=\sqrt{a/(12L)}\),
\[
 T\delta_{i,x}
  =\gamma\binom{\alpha\delta_{x+1}+\beta\delta_x}
                    {\beta\delta_{x-1}-\alpha\delta_{x-2}} .
\]
The component at \(x\) of \(J_0 f T\delta_{i,x}\) is
\(\gamma\alpha\beta(f(x+1,e_H)-f(x-1,e_H))/\sqrt2\).
Since \(J_0Tf=0\), this gives (6) with \(\kappa=\gamma\alpha\beta/\sqrt2\).
For a sharp ball use \(x=m\), which is still available for the truncated weight.
For arbitrary \(f\) sum the differences at \(x=m+1,m+3,\ldots\) and use \(f\in c_0\).
The norm is at least \(\kappa(1-e^{-2t}) e^{t(m+1)}|f(m,e_H)|\).
Taking the lower limit for pointwise convergence to one and then taking \(m\) arbitrarily large proves the remaining assertion.

These estimates concern the term obtained when commuting a scalar cutoff past \(T\) before applying the weighted bound.
The cutoffs do not model the extra geometric separation used in [BMM26, §5, equation (11)](../literature/pdf/BMM26--arxiv-v1.pdf#page=11).
In particular the lower bounds do not imply slow decay of the coefficients of \(P\).

## Current assessment

[Selected decision](#decision-reviewed-weighted-translations)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T03:02 |
| status | open |
| reason | The weighted pairing, lower bound and example for all optimal choices await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Selection, (1)–(6), summability, trace pairing, distance and scalar cutoffs including the truncated weight. |
| argument | [Argument](#argument) | Whole proof, including domains, trace normalization, forced extremal subspace, frequency test and smooth cutoff bounds. |
| support | [BMM26, §4](../audits/literature/BMM26/Yin_U001.md#the-variational-argument-in-4) | Variational inequality and adjoint bound, proved here using the large-exponent estimate. |
| support | [BMM26, Example 7.3](../literature/pdf/BMM26--arxiv-v1.pdf#page=15) | Model for the two-label realization and distinction between Gram and range projection. |
| support | [C1057](Yin_C_A1057_v1.md#the-commutator-equation) | Right translation convention and comparison with rank-preserving approximation. |

### Decision reviewed-weighted-translations

| Field | Value |
| --- | --- |
| date | 2026-12-23T03:07 |
| status | proved |
| reason | I accept the equality in the weighted pairing and the lower bounds. The extremal subspace and both relevant Fourier coefficients force the same two local eigenvalues for every optimal realization. This rules out direct scalar rounding and the proposed uniform cutoff estimate. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Selection, (1)–(6), summability, trace pairing, distance and scalar cutoffs including the truncated weight. |
| argument | [Argument](#argument) | Whole proof, including domains, trace normalization, forced extremal subspace, frequency test and smooth cutoff bounds. |
| support | [BMM26, §4](../audits/literature/BMM26/Yin_U001.md#the-variational-argument-in-4) | Variational inequality and adjoint bound, proved here using the large-exponent estimate. |
| support | [BMM26, Example 7.3](../literature/pdf/BMM26--arxiv-v1.pdf#page=15) | Model for the two-label realization and distinction between Gram and range projection. |
| support | [C1057](Yin_C_A1057_v1.md#the-commutator-equation) | Right translation convention and comparison with rank-preserving approximation. |
| review | [R1307](../audits/reviews/Yin_R_A1307_v1.md#finding) | Independent check of the full statement and argument, including all optimal choices, the domain of the weighted expressions, the original source interfaces and the limits of the example. |
