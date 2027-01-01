---
author: Yin
---

# Recovering the regular logarithm at any one positive scale by copying the index of a minor

On 1 January 2027 UTC a strategic investigation for Yin on [S49](../strategies/Yin_S_A0049.md#route) proposed copying a maximal-minor index to two sites and testing the price at scale two.
I extended this to any fixed positive scale and to a formula with an explicit error tending to zero, including the kernel correction of [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
The input and output in the comparison are column spaces of finite arrays.
The arrays come from actual group-ring columns with a common choice of translates.
The freedom to select the translates does not change the limiting answer.

## Statement

### Price of a copied index

For a finite real array \(V\) of full column rank \(m\), let
\[
  w(V)_I=\det V_{I,:},\qquad v(V)=\|w(V)\|_2=\sqrt{\det(V^*V)},
  \qquad \pi_V(I)=|w(V)_I|^2/v(V)^2 ,
\]
where \(I\) runs through the \(m\)-element sets of row indices in their fixed order.
The volume identity is Cauchy–Binet.
For a fixed scale \(u>0\) put \(p=u/(1+u/2)\), so \(0<p<2\), and set
\[
  \Phi_p(V)=\log\frac{\|w(V)\|_p}{v(V)}
           =\left(\frac1p-\frac12\right)H_{p/2}(\pi_V),\qquad
  H_\alpha(\pi)=\frac{\log\sum_I\pi(I)^\alpha}{1-\alpha}.
\]
For \(0<p<1\) use the usual sum of \(p\)-th powers raised to \(1/p\).
All logarithms are natural.
Changing the column basis multiplies the minors by a common scalar, so both \(\Phi_p\) and \(\pi_V\) depend only on the subspace.

For the determinant tensor of [OpenAI, Arithmetic tensor geometry, Appendix B, p. 97](../literature/pdf/Ope26j.pdf#page=97), take a single color with the rows of \(V\) as the spanning list.
The subset data specify the chosen basis indices \(I\), with coefficients \(w(V)_I\) and zeros on dependent choices.
Gather the membership bits into one index and copy it to two sites at distance one.
This gives the diagonal matrix with diagonal \(w(V)\).
The archimedean expression from [Theorem A.1, p. 6](../literature/pdf/Ope26k.pdf#page=6) then gives
\[
       J_u(\operatorname{diag}w(V))
       =(1+u/2)\log\sum_I |w(V)_I|^p,\qquad
       \Phi_p(V)=u^{-1}J_u(\operatorname{diag}w(V))-\log v(V).          \tag{1}
\]
Indeed each nonzero scalar contributes \(u\log|w(V)_I|\) and the direct sum has width \(1+u/2\).
Use the complex place over \(\mathbb Q(i)\) for rational entries.
For general real entries (1) denotes the same explicit numerical expression.
The argument uses no extension theorem for tensor prices.
The copying is an additional operation on the determinant tensor.
The ordinary prices on \(V\) itself have different behavior.

### Finite selections

For a regular injective square \(T\) of size \(k\) over a rational group ring, take \(d\) direct copies and an orthogonal word \(Q\) on \(N=kd\ge5\) as in [C2870 v2](Yin_C_A2870_v2.md#collecting-coefficients-and-splitting-the-spectral-law).
In particular allow the free product extension there.
Select a nonempty finite set \(E\) of pairs \((i,x)\) of input type \(1\le i\le N\) and group label \(x\).
Use ordinary coefficient arrays
\[
   D_E=(Q e_i x)_{(i,x)\in E},\qquad
   S_E=(T^{\oplus d} Q e_i x)_{(i,x)\in E},\qquad
   \Delta_p(T,Q,E)=\frac{\Phi_p(S_E)-\Phi_p(D_E)}{|E|}.                \tag{2}
\]
The displayed lists are columns, with \(e_i\) the coordinate at the identity.
Call \(E\) balanced if there is the same positive number of labels for each type.
Let
\[
     \mathcal B_p(T)=\sup_{d,Q}\ \underset{E}{\operatorname{ext}}\,
                                 \Delta_p(T,Q,E),                      \tag{3}
\]
where \(\operatorname{ext}\) may be a supremum or an infimum over balanced \(E\).
All bounds below also hold if for each \(d,Q\) one uses just one prescribed balanced \(E\), for example the identity in every type.
Use the summed regular trace \(\mathrm t\) and let \(\mathcal P(T)\) be the integral of the logarithm on the positive singular values omitting the kernel.

If on finite columns of the full site space
\[
                       c\|f\|_p\le\|Tf\|_p\le C\|f\|_p,
                        \qquad 0<c\le C,                              \tag{4}
\]
then
\[
        \log c-\mathcal P(T)/k\le\mathcal B_p(T)
                                      \le\log C-\mathcal P(T)/k .       \tag{5}
\]
Here and below infinite loss is allowed.
At \(u=2\), \(p=1\), one can take \(c=1\) for the injective cases of the signed lifts from [C2865](Yin_C_A2865_v1.md#statement), and \(C\) the absolute column sum bound.
Thus at that **single scale** a bound for one balanced choice per word on these injective tests suffices for the two lower-bound questions on the torsion-free class.
In particular the unbounded slope losses on the pairs of [C2871](Yin_C_A2871_v1.md#statement) become unbounded differences of the copied prices after the normalization in (1)–(2), uniformly over all balanced choices.

### An explicit calibration at every scale

Let \(X\in M_n(\mathbb ZG)\) for any discrete group \(G\).
Write
\[
   A_s=X^*X+sI,\qquad J_s^X=\tfrac12\mathrm t\log A_s
\]
for rational \(0<s\le1\), also allowing \(s=0\) when \(X\) is injective.
The superscript distinguishes this trace logarithm from the matrix price in (1).
For \(r\ge2\), let \(L\) be the \(r\)-by-\(2r\) matrix of distinct free generators of a free group on \(2r^2\) letters.
On the direct product with \(G\) form the \(2rn\)-square
\[
            T_{r,s}=L^*L\otimes I_n+I_{2r}\otimes A_s .
\]
In computing (3) scalar denominators can be cleared, since (2) is invariant under scaling \(T\) by a positive constant.
Put
\[
 \begin{split}
   g_r&=(\sqrt{2r-1}-\sqrt{r-1})^2,\\
   h_r&=\log r+2\log(2-1/r)+(3-2r)\log\frac{2r}{2r-1},\\
   B_{r,p}&=p^{-1}\log(2r^2)-h_r/2,\qquad
   M=1+\|X\|_1^2 .
 \end{split}
\]
Here \(\|X\|_1\) is the total absolute coefficient sum.
There is an explicit \(\epsilon_{r,p,M}\to0\) as \(r\to\infty\) such that, for all sufficiently large \(r\),
\[
 \boxed{\quad
      \left|\mathcal B_p(T_{r,s})-B_{r,p}
                         +\frac{J_s^X}{n}\right|
                \le\epsilon_{r,p,M} .\quad}                           \tag{6}
\]
At \(s=0\) with infinite loss read this as \(\mathcal B_p(T_{r,0})=\infty\).
The threshold for \(r\) and the error do not depend on \(s\), the group or the number of translates selected.
In particular with \(\nu=\mathrm t\mathbf1_{\{0\}}(|X|)\),
\[
  -\frac{\mathcal P(X)}{n}
      =\lim_{r\to\infty}\sup_{j\ge1}
         \left(\mathcal B_p(T_{r,2^{-j}})-B_{r,p}
                        -\frac{\nu\,j\log2}{2n}\right).               \tag{7}
\]
For injective \(X\) one can just use \(s=0\) in (6).
All auxiliary groups are torsion-free when \(G\) is.
The scale \(u\) is fixed before choosing \(r\) or any of the arrays.

## Argument

### Exterior norms of the translated columns

Put \(m=|E|\).
All columns of \(D_E\) are orthonormal since the full convolution by \(Q\) is orthogonal.
The output array has full rank by injectivity.
The bounds (4) pass to direct sums and group extensions by summing \(p\)-th powers over copies and right cosets.

On the finitely many sites supporting the columns of \(D_E\), restrict \(T^{\oplus d}\) to an ordinary rectangular matrix \(U\), keeping all its incident outputs.
Represent the exterior coordinates of \(D_E\) by the alternating array on **ordered** \(m\)-tuples, with zero at repetitions.
Applying \(U\) in each of the \(m\) coordinates gives the corresponding alternating array of \(S_E\), by multilinearity of the determinant.
At each step (4) applies on each line separately and one sums \(p\)-th powers over the remaining coordinates.
Each unordered minor is counted \(m!\) times at both ends.
Consequently
\[
 c^m\|w(D_E)\|_p\le \|w(S_E)\|_p\le C^m\|w(D_E)\|_p,\qquad
 \log c\le \Delta_p(T,Q,E)+\frac{\log v(S_E)}m\le\log C .             \tag{8}
\]
The scale in (1) is important here.
At \(p=1\) the ordinary absolute sum of minors appears, and any signed left inverse with at most one signed entry per column gives the lower inequality with \(c=1\).
Indeed applying that inverse to a finite output cannot increase its absolute sum.
For the selfadjoint matrices in C2865 use the transpose of the finite right inverse.

For balanced \(E\) say \(m=bN\).
We have
\[
    \frac{\mathcal P(T)}k
      \le\frac{\log v(S_E)}m
      \le \frac1N\sum_{i=1}^{N}\log\|T^{\oplus d} Q e_i\|_2=:\ell_T(Q). \tag{9}
\]
Hadamard gives the upper bound since the \(b\) right translates have the same norm.
For the lower one, let \(Y=(T^{\oplus d})^*T^{\oplus d}+\delta I\), \(\delta>0\).
Take an orthonormal eigenbasis of the compression \(D_E^*Y D_E\).
Applying scalar Jensen to the spectral measure of \(Y\) at each image basis vector gives
\[
       \log\det(D_E^*Y D_E)\ge \operatorname{Tr}(D_E^*(\log Y)D_E).
\]
By the balanced choice the right side is \(b\) times the summed regular trace of \(Q^*(\log Y)Q\), hence \(bd\,\mathrm t\log(T^*T+\delta I)\).
Divide by \(2m\) and decrease \(\delta\) to zero.
Use injectivity of \(T\) and monotone convergence after subtracting from a constant.
This proves (9).

Now \(\inf_{d,Q}\ell_T(Q)=\mathcal P(T)/k\) by [C2870 v2 (4)](Yin_C_A2870_v2.md#the-omitted-zero-logarithm), clearing a scalar denominator by scaling both sides.
Combining (8) and (9) proves (5) with either extremum or any prescribed choices.
It follows in particular that if for each \(d,Q\) there is **one** balanced set with \(\Delta_1\le B\) on the signed tests, then \(\mathcal P(T)\ge-kB\).
Conversely finiteness of the logarithm bounds \(\Delta_1\) for every such set by \(\log C-\mathcal P(T)/k\).
The reductions to the signed tests and back, including explicit bounds when given, use [C2870 v2 (6)–(7)](Yin_C_A2870_v2.md#transfer-to-the-torsion-free-questions).
The words there may be taken on the indicated free product extension, which preserves the column inequalities and the trace on the original subgroup.

### What changes in the equal-height example

For the common word in C2871 use the maps \(H,F\) of that claim on exactly the same \(D_E\).
The estimates (8) hold also for their rectangular outputs with \(p=1,\ c=1\) and an absolute column sum bound \(K\) fixed along the family.
Since \(F^*F\ge I\), the volume of \(F^{\oplus d}D_E\) is at least one.
With (9) for \(H\), this gives
\[
  \Delta_1(H,Q,E)-\Delta_1(F,Q,E)\ge-\ell_H(Q)-\log K
                            \ge-\Delta'(0)-2\log K .
\]
Here \(\Delta'(0)=\ell_H(Q)-\ell_F(Q)\) is the original slope in C2871, since its cleared arrays have disjoint columns.
The common clearing cancels and the norm of the comparison map \(F\) is at most \(K\).
The lower bound diverges along that sequence on the same group, independently of the balanced sets.
The convolution sizes grow there.

### An almost constant expansion in each prescribed exponent

The bipartite graph of the new \(L\) is a forest.
In any closed walk a cancellation of two consecutive letters forces immediate reversal, since each letter at either endpoint identifies a unique edge.
The two degrees are \(r\) on the column side and \(2r\) on the row side.
Orient toward an end in each component, as in [C2865](Yin_C_A2865_v1.md#the-two-incidence-estimates).
Set \(a=r-1,\ b=2r-1\).
At \(L\) the parent term repeats each entry \(a\) times and the child sums use each entry once in groups of \(b\).
For \(L^*\) the counts interchange.
This holds with all untouched factors and types included.

If \(1\le p<2\), use the triangle inequalities and Hölder on the child groups.
For large \(r\) valid constants in (4) for \(T_{r,s}\) are
\[
  c_r=(a^{1/p}-b^{1-1/p})(b^{1/p}-a^{1-1/p})-M,\qquad
  C_r=(a^{1/p}+b^{1-1/p})(b^{1/p}+a^{1-1/p})+M .                      \tag{10}
\]
Indeed the two lower factors are positive for sufficiently large \(r\), and \(\|A_s\|_{p\to p}\le M\) by summing the norms of the translated matrix units.
For \(0<p<1\), use subadditivity of the \(p\)-th power of the absolute value, including its reverse inequality by moving one term across.
The child groups cost at most one copy in these powers.
Also \(X^*X\) is a sum of at most \(\|X\|_1^2\) signed translated matrix units since \(X\) is integral, and \(sI\) costs at most one copy.
Thus one can take
\[
           c_r^p=(a-1)(b-1)-M,\qquad C_r^p=(a+1)(b+1)+M .              \tag{11}
\]
In each case \(c_r,C_r\) are positive for all sufficiently large \(r\) and both divided by \((2r^2)^{1/p}\) tend to one.
The displayed strict inequalities and eventual bounds use only \(p,M\).

### The row logarithm of the tree

At \(p=2\) the comparison for \(L^*\) gives \(LL^*\ge g_r I\), so the kernel of \(L\) on the column side has summed trace \(r\).
We calculate
\[
                        \frac1r\mathrm t\log(LL^*)=h_r .               \tag{12}
\]
To do so, use the selfadjoint bipartite adjacency with off-diagonal block \(L/\sqrt r\) and its adjoint, denoted by \(W\).
For \(t>0\) the inverse of \(tI+iW\) has row diagonal
\[
           g=t\,\frac1r\mathrm t\big((t^2 I+LL^*/r)^{-1}\big).
\]
Indeed Schur complementation gives this inverse on the row block with prefactor \(t\), and every rooted row tree is isomorphic with the others.
After deleting the edge to a parent, let \(x,y\) be the root diagonal of the inverse on the remaining branch of row and column type, respectively.
These diagonals are positive by the same block formula.
At the root, removing that vertex separates the remaining branches, each incident edge having weight \(1/\sqrt r\).
A one-site Schur complement gives, with \(A=2-1/r,\ B=1-1/r\),
\[
             x=\frac1{t+A y},\qquad y=\frac1{t+B x},\qquad
             g=\frac1{t+2 y}.
\]
All inverses exist on the infinite subtrees since their adjacency operators are bounded and selfadjoint and \(t>0\).

Put \(z=t^2,\ w=xy\), so \(tx=1-Aw,\ ty=1-Bw\).
Then
\[
             z=\frac{(1-Aw)(1-Bw)}w,\qquad
             t g=\frac{1-Aw}{1+w/r}.
\]
On \(0<w<1/A\) the first relation decreases strictly from infinity to zero, since its derivative is \(-1/w^2+AB<0\).
For \(F(z)=r^{-1}\mathrm t\log(zI+LL^*/r)\), one has \(z F'(z)=tg\).
Using \(A-B=1,\ B+1/r=1\) gives
\[
 \frac{d}{dw}F(z(w))
    =-\frac1w+\frac{B}{1-Bw}
                         +\frac{3-2r}{r(1+w/r)} .
\]
Since \(F(z)-\log z\to0\) as \(z\to\infty\) and \(zw\to1\), integration gives
\[
           F(z)=-\log w-\log(1-Bw)+(3-2r)\log(1+w/r).
\]
At \(z\downarrow0\) the gap permits substitution of \(w=1/A\), with \(1-Bw=1/A\) and \(1+w/r=2/A\).
Adding \(\log r\) proves (12).

### Removing the tree contribution

The spectral summands in \(T_{r,s}\) commute and have product trace on their respective factors.
On the kernel of \(L\) the input contributes \(r\,\mathrm t\log A_s=2r J_s^X\).
The remaining part of \(L^*L\) has the law of \(LL^*\) by polar decomposition.
Each positive tree value is at least \(g_r\).
Adding a spectral value of \(A_s\) changes its logarithm by a number between zero and \(\log(1+M/g_r)\).
The remaining part has mass \(rn\), so
\[
       \frac{\mathcal P(T_{r,s})}{2rn}
              =\frac{J_s^X}{n}+\frac{h_r}{2}+e_{r,s},\qquad
       0\le e_{r,s}\le\tfrac12\log(1+M/g_r).
\]
Here \(T_{r,s}\) is injective because \(A_s\) is.
A divergent integral can occur only in the first part.
Thus (5) proves (6) with the explicit error
\[
       \epsilon_{r,p,M}=\tfrac12\log(1+M/g_r)
             +\max_{b'\in\{c_r,C_r\}}
                   \left|\log\frac{b'}{(2r^2)^{1/p}}\right| .
\]
It tends to zero since \(g_r/r\to(\sqrt2-1)^2\) and (10)–(11) give the two ratios.
For \(s=2^{-j}\) the term \(J_s^X+\tfrac12\nu j\log2\) decreases to \(\mathcal P(X)\) by integration on the positive singular values.
The error bound holds at every \(j\) before taking the supremum, proving (7) for finite and infinite loss.

The normalized price is thus sufficient at one fixed positive scale on the modified arrays.
The remaining question is whether its increase above the explicit tree term can be bounded independently of the direct multiplicity and the words, with the indicated kernel correction.
The construction alone gives no such bound.

## Current assessment

[Selected decision](#decision-reviewed-copied-index)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T05:00 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One fixed scale on copied exterior coordinates, arbitrary balanced translates, the signed tests, explicit approximation and the exact limit including kernels. |
| argument | [Argument](#argument) | Alternating arrays, compression and volume, expansion on a tree with twice as many column types, and its row logarithm. |
| dependency | [C2870 v2](Yin_C_A2870_v2.md#decision-reviewed-dyadic-transfer) | The dyadic word class, infimum of column energies and quantitative transfer through the injective tests. |
| dependency | [C2865](Yin_C_A2865_v1.md#decision-reviewed-signed-lifts) | Signed inverse property, and the two incidence comparisons with degrees adapted in (10)–(12). |
| dependency | [C2871](Yin_C_A2871_v1.md#decision-reviewed-equal-heights) | The equal-height example and its slope formula, for the explicit separation at scale two. |
| support | [Ope26j, Appendix B](../literature/pdf/Ope26j.pdf#page=97) | One color in the determinant tensor, before copying the index. |
| support | [Ope26k, Theorem A.1](../literature/pdf/Ope26k.pdf#page=6) | The archimedean scalar and direct sum rule on two sites. |

### Decision reviewed-copied-index

| Field | Value |
| --- | --- |
| date | 2027-01-01T05:05 |
| status | proved |
| reason | The per-column change in the copied price recovers the regularized log trace with a uniform error at every prescribed scale. The full limiting formula accounts for any kernel. The signed and equal-height comparisons hold with the stated selections. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One fixed scale on copied exterior coordinates, arbitrary balanced translates, the signed tests, explicit approximation and the exact limit including kernels. |
| argument | [Argument](#argument) | Alternating arrays, compression and volume, expansion on a tree with twice as many column types, and its row logarithm. |
| dependency | [C2870 v2](Yin_C_A2870_v2.md#decision-reviewed-dyadic-transfer) | The dyadic word class, infimum of column energies and quantitative transfer through the injective tests. |
| dependency | [C2865](Yin_C_A2865_v1.md#decision-reviewed-signed-lifts) | Signed inverse property, and the two incidence comparisons with degrees adapted in (10)–(12). |
| dependency | [C2871](Yin_C_A2871_v1.md#decision-reviewed-equal-heights) | The equal-height example and its slope formula, for the explicit separation at scale two. |
| support | [Ope26j, Appendix B](../literature/pdf/Ope26j.pdf#page=97) | One color in the determinant tensor, before copying the index. |
| support | [Ope26k, Theorem A.1](../literature/pdf/Ope26k.pdf#page=6) | The archimedean scalar and direct sum rule on two sites. |
| review | [R2863 supplement](../audits/reviews/Yin_R_A2863_v1.md#supplement-on-the-comparison-map) | The actual comparison map in C2871 has diagonal Gram matrix bounded below by the identity. This verifies the remaining interface for arbitrary balanced choices. |
| review | [R2863](../audits/reviews/Yin_R_A2863_v1.md#finding) | The price expression, alternating arrays, volume comparison, signed tests, tree calibration and correction for the kernel, with the separate interface check above. |
