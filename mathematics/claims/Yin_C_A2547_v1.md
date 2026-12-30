---
author: Yin
---

# Nearly parallel translates and an obstruction at the small singular values

For Yin on [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) on 30 December 2026 UTC I asked for a parallel investigation of how to use [C2545](Yin_C_A2545_v1.md#statement) at the small positive end.
The investigating agent obtained (1)–(5) and the examples by counting nearly parallel translates.
I obtained the same packing estimate independently, checked the agent's constants and added (6)–(12), including the use of integer coefficients in (9).
The normalized Schur square from [C2167 v2](Yin_C_A2167_v2.md#statement) necessarily loses almost all the spectral mass of interest in the shrinking band under the conditions of (5).

## Statement

I give two estimates, one using the trace of a positive kernel and one using the sum of squares of an arbitrary kernel.
They do not require a spectral gap or a bound on the number of types.
For a low positive spectral projection of an integral matrix, its relative Hilbert–Schmidt distance from the entire class in (6) is bounded away from zero in terms of just the original size and coefficient sum.
The comparison (12) relates the logarithm in A0006 to these distances for a family of bounded resolvents with the kernel removed.

Use a torsion-free discrete group \(G\), finitely many copies of its free right action on itself and the sum \(\mathrm t\) of the regular diagonal traces.
Let \(U,H\) be positive contractions commuting with right translation, possibly with complex entries.
Assume there are positive numbers \(r_i\) indexed by type such that
\[
        \sum_{j,g}|H_{(i,e),(j,g)}|r_j\le r_i.
\]
Write \(p=\mathrm t U>0\), \(a=\mathrm t H\).
For \(0<\epsilon\le1/2\) I obtain
\[
  a\le 1/2,\qquad \mathrm t(UH)\ge(1-\epsilon)p
       \quad\Longrightarrow\quad
                    p\le512a\sqrt\epsilon.                         \tag{1}
\]
In particular this bounds the trace of the upper spectral band of \(H\) by choosing \(U=\mathbf1_{[1-\epsilon,1]}(H)\).
No gap below that band is needed.
The coefficient \(a\) matters for kernels whose whole trace tends to zero.
The edge comparisons in [C1885](Yin_C_A1885_v1.md#scalar-bound) and [C1889](Yin_C_A1889_v1.md#statement) use individual edge or path weights.
Here the weights can all be tiny and the number of types need not be bounded.

## Argument

### Counting translates simultaneously over the types

Write \(p_i=U_{(i,e),(i,e)}\) and omit types with \(p_i=0\) in sums involving normalized vectors.
Put \(v_{i,g}=U^{1/2}\delta_{(i,g)}/\sqrt{p_i}\).
The distance \(d(v,w)=\sqrt{1-|\langle v,w\rangle|^2}\) on their lines is the Hilbert–Schmidt distance of the rank one projections divided by \(\sqrt2\), as in [C1646](Yin_C_A1646_v1.md#correlations-of-one-orbit).
It is invariant under simultaneous right translation.
For \(0<b\le1/8\) let
\[
 A_{ij}=\{g:d(v_{i,e},v_{j,g})\le b\},\qquad
             \sum_{j,g}p_j|\langle v_{i,e},v_{j,g}\rangle|^2
               = (U^2)_{(i,e),(i,e)}/p_i\le1.                       \tag{2}
\]
In particular every \(A_{ij}\) is finite and \(A_{ji}=A_{ij}^{-1}\).
For every \(i\),
\[
                \sum_j p_j|A_{ij}|\le\max(p,96b).                   \tag{3}
\]

Indeed, the bound \(p\) suffices when each \(A_{ij}\) has at most one element.
Otherwise let \(S=\{g:d(v_{i,e},v_{i,g})\le2b\}\).
It is finite, symmetric and contains \(e\).
For every \(g_0\in A_{ij}\) one has \(A_{ij}\subset g_0 S\), since for \(g\in A_{ij}\) the two lines at \((i,e)\) and \((i,g_0^{-1}g)\) are both within \(b\) of the line at \((j,g)\).
Consequently \(S\) has a nonidentity member and generates an infinite subgroup.

Use the right invariant word metric of \(S\) in that subgroup, with balls \(S^n x\).
Take a shortest path from \(e\) of length \(L=\lfloor1/(8b)\rfloor\), possible since every finite radius ball is finite.
This is the elementary geodesic packing used for diameter bounds in [C44](Yin_C_A0044_v1.md#girth-conditioning-and-bounded-patterns).
Choose the vertices \(x\) at distances \(0,3,6,\ldots\) along it, at least \(1/(48b)\) vertices because \(L\ge1/(16b)\).
The \(Sx\) are disjoint, hence for each \(j\) so are the translates \(A_{ij}x\).
On all these translates the distance to the line at \((i,e)\) is at most \(b+2Lb\le3/8\) by the triangle inequality and translation invariance.
Their squared correlations exceed \(1/2\).
Summing (2) over these disjoint contributions gives the bound \(96b\).
The same path works for all \(j\), including those with just one nearly parallel translate.

### The two trace factors

Set \(a_i=H_{(i,e),(i,e)}\) and \(w_{ijg}=|H_{(i,e),(j,g)}|\sqrt{p_i p_j}\).
Their sum is at most \(p\) by the row bound, symmetry and
\(2\sqrt{p_i p_j}\le p_i r_j/r_i+p_j r_i/r_j\).
On the sets \(A_{ij}\), positivity gives
\[
   \sum_{i,j}\sum_{g\in A_{ij}}w_{ijg}
      \le\sum_{i,j}|A_{ij}|\sqrt{a_i p_j a_j p_i}
      \le\sum_i a_i\sum_j p_j |A_{ij}|
      \le a\max(p,96b),                                            \tag{4}
\]
using arithmetic and geometric means and \(|A_{ij}|=|A_{ji}|\).
The trace of \(UH\) is at most the sum of \(w_{ijg}|\langle v_{i,e},v_{j,g}\rangle|\).
Off the indicated sets the absolute correlation is at most \(1-b^2/2\).
Thus the weight off the sets is at most \(2\epsilon p/b^2\), and the total weight is at least \((1-\epsilon)p\).

For \(\epsilon\le1/1024\) use \(b=4\sqrt\epsilon\).
At least \(3p/4\) remains on the sets, so (4) and \(a\le1/2\) give \(3p/4\le384a\sqrt\epsilon\).
For \(1/1024<\epsilon\le1/2\) use \((1-\epsilon)p\le a\).
This proves (1).

The order of (1) is attained on \(G=\mathbb Z\).
With generator \(g\), set \(V=m^{-1}\sum_{j=0}^{m-1}g^j\) and \(H=V^*V\) for \(m\ge2\).
It has row sum one and trace \(a=1/m\).
On the circle its symbol satisfies \(1-H(t)=m^{-2}\sum_{j,k=0}^{m-1}(1-\cos((j-k)t))\le m^2 t^2/2\).
Thus the upper band has trace at least \(a\sqrt\epsilon/\pi\).
The test \(U=\mathbf1_{\{|t|\le\sqrt\epsilon/m\}}\) even comes from the low singular spectrum of \(1-g\).

### The loss for a Schur square

For \(U\) as above the matrix
\[
       H_{(i,x),(j,y)}
          =\frac{|U_{(i,x),(j,y)}|^2}{\sqrt{p_i p_j}}
\]
with zero rows and columns at vanished types is positive by the tensor product Gram formula.
It satisfies the weighted row bound with \(r_i=\sqrt{p_i}\) on the retained types, since the sum of the squared entries of the row is \((U^2)_{(i,e),(i,e)}\le p_i\) for the original kernel \(U\).
Take \(r_i=1\) on omitted types.
The weighted bound and symmetry give contractivity by the same two-term estimate used above.
Here \(a=p\), so for \(p\le1/2\),
\[
       \mathrm t\mathbf1_{[1-\epsilon,1]}(H)
                    \le512p\sqrt\epsilon.                           \tag{5}
\]
For the scalar probability normalization in [C2167 v2](Yin_C_A2167_v2.md#resolvent-scale-identity-freiman-conductance-and-l1-polarization) use \(H_{xy}=|U_{xy}|^2/\tau(U^2)\).
On the good scales its trace is \(p^2/\tau(U^2)\le2p\).
Thus (5) holds with \(1024\) for \(p\le1/4\).
The same obstruction applies to every positive kernel with the weighted row bound and trace \(O(p)\) as \(p\) tends to zero.
Equation (1) also rules out \(\mathrm t(UH)=(1-o(1))p\) there.

Even if the middle band is empty, the upper band of such a Schur square cannot contain a fixed fraction of the original low mass at a resolution tending to zero.
This loss precedes the rounding in C2545.
For comparison, if \(H\) has \(N\) types and upper and middle band traces \(q,m\) at the cutoffs of C2545, take \(n=\lfloor R/2048^2\rfloor\ge1\).
Then \(\mathrm t H^n\le q+m+NR^{-n}\), and powers inherit the weighted absolute row bound.
If this upper estimate is at most \(1/2\), (1) applied to \(H^n\) and the original upper projection gives \(q\le(q+m+NR^{-n})/4\), since \((1-1/R)^n\ge1-n/R\).
This only treats the small trace case.

### An arbitrary operator dominated by a scalar matrix of norm one

Use \(\|V\|_2^2=\mathrm t(V^*V)\).
For an equivariant operator \(V\) on \(k\) types put
\[
  L(V)_{ij}=\sum_g |V_{(i,e),(j,g)}|,\qquad
  {\cal C}=\{V:\|L(V)\|_{\mathbb C^k\to\mathbb C^k}\le1\}.            \tag{6}
\]
Require finite sums for membership, allowing infinite support.
The operator norm of \(V\) is then at most one by the triangle inequality between the \(k\) spaces and within each convolution.
The weighted bound for a selfadjoint \(H\) in (1) implies this condition by symmetry and the weighted two-term inequality before (4).

Take \(U,p\) as in (1) and \(V\in{\cal C}\).
Write \(v=\|V\|_2^2\) and \(\Delta=1-\operatorname{Re}\mathrm t(UV)/p\ge0\).
Use \(w_{ijg}\) with \(V\) in place of \(H\).
Its sum is bounded by \(p\) by applying (6) to \((\sqrt{p_i})_i\).
The trace pairing is still bounded above by the sum of the weights times the absolute correlations, by expanding \(\mathrm t(U^*V)\).
For \(0<b\le1/8\) the total weight off the sets in (2) is at most \(2\Delta p/b^2\).
On those sets the weight is at most
\[
          \sqrt{v\sum_i p_i\sum_j p_j|A_{ij}|}
                    \le\sqrt{v p\max(p,96b)} .                     \tag{7}
\]
This is Cauchy–Schwarz and (3), with no positivity assumption on \(V\).

If \(v\le\beta<1\) and \(\Delta\le\epsilon\le1/2\), with \(\epsilon>0\), it follows that
\[
                p\le 1100 v\sqrt{\frac{\epsilon}{1-\sqrt\beta}}.    \tag{8}
\]
Indeed put \(h=1-\sqrt\beta\).
For \(\epsilon\le h/512\) take \(b=\sqrt{8\epsilon/h}\).
At least \((1-h/2)p\) of the weight is on the sets in (7).
Since \(1-h/2>\sqrt\beta\), the maximum there must be \(96b\).
Thus \(p\le384 b v\), as required.
For \(\epsilon>h/512\) the trace pairing alone gives \(p\le4v\) since \(\mathrm t U^2\le p\).

For example take any signed target \(Y\) with the absolute degree hypotheses of [C2546](Yin_C_A2546_v1.md#statement) over a torsion-free group.
Use \(l\to\infty\), \(\gamma=c(1+\log l)^{-a}\) for fixed \(c,a>0\).
Suppose only that
\[
                   F_Y(3-2/l)\ge c_0/l,\qquad
                   F_Y(3-\gamma/2)\le C_0/l
\]
for fixed \(c_0,C_0>0\).
Even without matching the band masses to high precision this gives \(k\ge c_1 l\).
Indeed for the bipartite adjacency take \(U\) to be the spectral projection strictly above \(3-2/l\), and \(V=\exp(-T(3I-\mathcal A_Y))\) with \(T=2(\log l)/\gamma\).
The row bound follows by the exponential series.
As in [the two counts](Yin_C_A2546_v1.md#the-denominator-in-the-target), \(p\ge c_0 k/l\), \(v\le C_0 k/l+2k/l^2\) and \(\Delta\le2T/l\).
For \(k\le l/(2(C_0+2))\), (8) with \(\beta=1/2\) would give \(p=o(k/l)\).
This is a contradiction for all sufficiently large \(l\).

### An integral matrix at its small positive spectrum

Let \(B\in M_k(\mathbb ZG)\) and \(K\ge\max(1,\|B\|_{\ell^1})\) in the total coefficient convention.
Write
\[
  \nu=K^{1-k},\qquad \rho=(16 K^{2k})^{-1},\qquad b=1/384,\qquad
  c_*=\frac{\rho}{4+4/b^2}.
\]
For every orthogonal projection \(P\) in the equivariant algebra satisfying \(P\le\mathbf1_{(0,\nu/2]}(|B|)\),
\[
             \operatorname{dist}_2(P,{\cal C})
                     \ge c_* \sqrt{\mathrm t P}.                    \tag{9}
\]
There is no injectivity assumption here.
We use the absolute group coefficients of the operator in (6) in the original site basis.

For a finite set \(S\) of sites containing at most one per type, let \(B_S\) denote the restriction to vectors supported there, with all outputs kept.
The Gram matrix \(B_S^*B_S\) has integer entries and dimension at most \(k\).
Its product of positive eigenvalues, if any, is the absolute value of a nonzero characteristic coefficient, at least one.
Their upper bound \(K^2\) gives a least positive singular value of \(B_S\) at least \(\nu\).
For a unit vector \(\xi\) in the range of \(P\), the restriction \(f=\mathbf1_S\xi\) is perpendicular to \(\ker B_S\), since that kernel extends by zero into \(\ker B\).
If \(\|\xi-f\|^2\le\rho\), then
\[
     \nu\sqrt{1-\rho}\le\|B_S f\|
                      \le\nu/2+K\sqrt\rho=3\nu/4 ,
\]
which is impossible.
The lower bound also holds when the restriction has rank zero since then \(f=0\).

Apply (2) to \(U=P\) and a type \(i\) with \(p_i>0\).
If some \(A_{ij}\) contains two elements, its packing proof gives the upper bound \(96b=1/4\) for the entire sum in (3).
Otherwise all the sites \((j,g)\) with \(g\in A_{ij}\) form an admissible set \(S\) for the preceding restriction.
Apply it to \(P\delta_{(i,e)}/\sqrt{p_i}\).
In either case
\[
            \sum_{j}\sum_{g\in A_{ij}}|P_{(i,e),(j,g)}|^2
                         \le(1-\rho)p_i.                            \tag{10}
\]
If \(p=\mathrm t P>0\) and \(V\in{\cal C}\), let \(d=\|P-V\|_2/\sqrt p\).
Then \(\Delta\le d\), \(\sqrt v\le(1+d)\sqrt p\).
Using (10) in the trace pairing on the near sets and the earlier estimate off them gives
\[
          1-d\le \sqrt{1-\rho}(1+d)+2d/b^2 .
\]
This gives (9) since \(1-\sqrt{1-\rho}\ge\rho/2\).
The zero projection satisfies (9) directly.

### Integrating the distances

Use the full summed trace and put
\[
 U_s=(I+e^s B^*B)^{-1}-\mathbf1_{\{0\}}(B^*B),\quad
 p(s)=\mathrm t U_s,\quad D(s)=-p'(s)=\mathrm t(U_s-U_s^2)
               \qquad(s\ge0).
\]
Scalar integration and differentiation on the spectrum, with the kernel omitted, give
\[
       I_B:=\int_0^\infty p(s)\,ds
          =-2\mathcal P_G(B)+\mathrm t\log(I+B^*B),\qquad
       \int_0^\infty D(s)\,ds=p(0)\le k.                             \tag{11}
\]
Indeed the first integrand at \(t>0\) integrates to \(\log(1+t^{-2})\) for a singular value \(t\), and the differentiated scalar functions are bounded on bounded intervals in \(s\).
The positive term on the right is at most \(k\log(1+K^2)\).
These are the resolvent identities of [C2167 v2 (1)](Yin_C_A2167_v2.md#statement) applied directly on the positive spectrum.

Put \(s_0=2\log(2/\nu)\) and \(J_B=\int_{s_0}^\infty\operatorname{dist}_2(U_s,{\cal C})^2\,ds\).
Then
\[
           J_B\le I_B
               \le k s_0+2 c_*^{-2}(J_B+k)+2k .                    \tag{12}
\]
For the lower bound use zero in (6) and \(\mathrm t U_s^2\le p(s)\).
The integrand is measurable since distance is Lipschitz and \(U_s\) is continuous in the trace norm and Hilbert–Schmidt norm.
On \(s\ge s_0\) set \(P_s=\mathbf1_{[1/2,1]}(U_s)=\mathbf1_{(0,e^{-s/2}]}(|B|)\).
By scalar comparison \(\|P_s-U_s\|_2^2\le D(s)\) and \(p(s)\le\mathrm t P_s+2D(s)\).
Use (9) and the triangle inequality to bound
\[
        \mathrm t P_s
        \le 2 c_*^{-2}\big(\operatorname{dist}_2(U_s,{\cal C})^2+D(s)\big).
\]
Integration proves (12).

Thus for the torsion-free class the individual question is equivalent to \(J_B<\infty\) for every \(B\), and the uniform question is equivalent to a common finite bound on \(J_B\) at each fixed \(k,K\).
These equivalences give the same conversion for explicit estimates.
They leave open the actual cost of approximation on the scales where the trace decays slowly.
In particular taking zero in (6) uses precisely the integrability still to be proved.

For these estimates I checked the local projection, convolution, resolvent and signed kernel arguments, including the comparison search of [C2545](Yin_C_A2545_v1.md#scope).
The geodesic count and all threshold and finite restriction estimates are included above.

## Current assessment

[Selected decision](#decision-reviewed-near-translates)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T13:03 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two trace factors, the Schur square, the arbitrary comparison, applications to cubic covers and omitted positive low values, through (12). |
| argument | [Argument](#argument) | Counting translates of lines, the trace pairings, restriction to distinct types, rounding the resolvent and integrating. |
| dependency | [C2167 v2](Yin_C_A2167_v2.md#decision-reviewed-resolvent-conductance) | The scalar resolvent normalization at good scales and the scalar integral comparison. |
| dependency | [C2546](Yin_C_A2546_v1.md#decision-reviewed-top-band) | Cubic graph conventions, the heat kernel comparison and spectral counts for the two-scale application. |
| support | [C1646](Yin_C_A1646_v1.md#decision-reviewed-entropy-gap) | Comparison of lines and their translates. |
| support | [C44](Yin_C_A0044_v1.md#decision-prescribed-finite-quotient) | Elementary packing along a geodesic. |
| support | [C2545](Yin_C_A2545_v1.md#decision-reviewed-isolated-band) | The two cutoffs in the comparison with signed kernels. |

### Decision reviewed-near-translates

| Field | Value |
| --- | --- |
| date | 2026-12-30T13:08 |
| status | proved |
| reason | I accept the bounds including the count with arbitrary multiplicities, the positive spectrum restriction with a kernel, and the conversion of both original questions to the integrated distances. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two trace factors, the Schur square, the arbitrary comparison, applications to cubic covers and omitted positive low values, through (12). |
| argument | [Argument](#argument) | Counting translates of lines, the trace pairings, restriction to distinct types, rounding the resolvent and integrating. |
| dependency | [C2167 v2](Yin_C_A2167_v2.md#decision-reviewed-resolvent-conductance) | The scalar resolvent normalization at good scales and the scalar integral comparison. |
| dependency | [C2546](Yin_C_A2546_v1.md#decision-reviewed-top-band) | Cubic graph conventions, the heat kernel comparison and spectral counts for the two-scale application. |
| support | [C1646](Yin_C_A1646_v1.md#decision-reviewed-entropy-gap) | Comparison of lines and their translates. |
| support | [C44](Yin_C_A0044_v1.md#decision-prescribed-finite-quotient) | Elementary packing along a geodesic. |
| support | [C2545](Yin_C_A2545_v1.md#decision-reviewed-isolated-band) | The two cutoffs in the comparison with signed kernels. |
| review | [R2526](../audits/reviews/Yin_R_A2526_v1.md#finding) | Independent verification through (12), constants, trace pairing, near sets, examples and uniformity at fixed complexity. |
