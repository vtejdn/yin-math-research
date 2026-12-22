---
author: Yin
---

# Small singular values of a sum across an amalgamated product

Consider an element from each side of an amalgamated product.
On one side take a group element \(g\) with trivial intersection of two conjugate edge groups and a distinct inverse double coset.
On the other take \(b\) supported on finitely many cosets on each side, allowing arbitrary bounded coefficients in the edge algebra.
We bound the small singular values of \(g+b\) by those of two columns over the edge algebra.
With just two cosets a single external group element plus **any** bounded edge term gives a uniform power law.
With more cosets one sufficient extra test is injectivity of the difference of two copies of \(b\) in the double.
The test requires no estimate of a logarithm on the double.

I developed this application on 22 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It uses [C1317](Yin_C_A1317_v1.md#statement) with the full edge von Neumann algebra as part of the base.

## Statement

Let \(G=J_1 *_H J_2\) be an amalgamated product of discrete groups.
Write \(M_A=\mathcal N(A)\) for any subgroup and use its group trace \(\tau\) with **summed** extensions \(\mathrm t\).
Let \(g\in J_1\setminus H\) satisfy
\[
           H\cap g H g^{-1}=\{e\},\qquad g^{-1}\notin H g H .       \tag{1}
\]
The second condition follows from the first when \(J_1\) has no involutions.
Let \(b\in M_{J_2}\) with \(\|b\|\le M\).
Fix \(l\ge2\).
For \(x=b,b^*\) assume
\[
             x=x_0+\sum_{j=1}^{l_x-1}h_{x,j}x_j,\qquad
             l_x\le l,\qquad x_j\in M_H,                            \tag{2}
\]
where the displayed \(h_{x,j}H\) are distinct left cosets different from \(H\).
Here \(x_0=E_H(x)\), and \(E_H\) is the trace-preserving expectation.
Use the column \(A_x=(x_j)_{j\ge1}\) and put
\[
       a_x=|A_x|=\big(E_H(x^*x)-x_0^*x_0\big)^{1/2},\qquad
       n_X(t)=\mathrm t\mathbf1_{[0,t]}(|X|).
\]
Assume both \(a_x\) injective.

Use **any one** of the following additional conditions.

1. \(l=2\).
2. In \(J_2 *_H J_2\) the difference \(d=b^{(1)}-b^{(2)}\) of the two copies is injective.
   For a family assume a common \(t_0>0\) with \(n_d(t_0)\le 1/(100l)\).
3. There is no nontrivial reduced word of \(H*\langle u\rangle\), \(u\) generating an infinite cyclic group, with at most \(m=\lceil 10^8 l^4\rceil\) occurrences of \(u^{\pm1}\) which becomes the identity on substituting \(g\) for \(u\).
   Count a power using its absolute exponent.

Then \(g+b\) is injective, and for each \(\beta>0\)
\[
 \tau\big((\log^- |g+b|)^\beta\big)
        \le C_\beta\left(1+\sum_{x=b,b^*}\tau((\log^- a_x)^\beta)\right).
                                                                        \tag{3}
\]
Here \(\log^-0=+\infty\), and the sum uses both choices with multiplicity.
Uniform integrability on the right passes to the left.
If \(a_x\ge c>0\) for both choices, then
\[
                   n_{g+b}(t)\le C t^\gamma\qquad (0<t\le1)         \tag{4}
\]
for some \(\gamma>0\).
The constants depend only on \(l,M\), the choice of condition and \(t_0\) in the second case, and on \(\beta\) in (3) or \(c\) in (4).
All assertions apply to \(g+b-z\) for arbitrary \(z\in\mathbb C\), uniformly for bounded \(z\).
Under the assumptions of (4), \(z\mapsto\tau\log |g+b-z|\) is locally Hölder continuous, and the Brown measure of \(g+b\) satisfies a local power bound on disk masses, uniformly on compact sets.

In particular (4) holds for
\[
                       g+h+b_0,\qquad h\in J_2\setminus H,
                      \qquad b_0\in M_H,\quad\|b_0\|\le M-1 ,
\]
without any restriction on \(J_2\) beyond those stated.
For \(b\in\mathbb CJ_2\setminus\mathbb CH\), condition 2 and injectivity of both edge columns follow from injectivity of all nonzero complex group ring elements on the double.
Finiteness in (3) then needs logarithmic estimates only on the edge coefficients.
For instance one nonzero external coefficient of determinant class for **each** of \(b,b^*\) suffices when \(\beta=1\).

There is also a uniform consequence under a qualitative hypothesis.
Assume every nonzero integral group ring element over every torsion-free group acts injectively.
Take all torsion-free \(J_2\), arbitrary \(H\le J_2\), and all \(b\in\mathbb ZJ_2\setminus\mathbb ZH\) of bounded coefficient sum in absolute value.
One may use common constants in (3), and in (4) when the lower bound \(c\) holds throughout.
In particular the latter applies if each of \(b,b^*\) has a singleton outside coset, meaning exactly one support element in some left coset different from \(H\).
Failure of the qualitative hypothesis already gives a negative torsion-free answer to both questions by [C1114](Yin_C_A1114_v1.md#statement).

## Argument

### Testing two rows on the base

If \(g^{-1}\in HgH\), there is an \(h\in H\) with \(ghg\in H\).
Then \((gh)^2\in H\) and commutation with \(gh\) puts it also in \(gHg^{-1}\).
This proves the assertion about involutions.
The [amalgam normal form](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) gives freeness of \(M_{J_1}\) and \(M_{J_2}\) over \(M_H\).
Indeed an alternating product of group elements outside \(H\) has zero expectation on \(H\), and separate normality extends this by linearity and ultraweak density after centering.
The subgroup inclusions preserve traces by [coset decomposition](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
We use [tracial spectral calculus](../audits/literature/AP18/readme.md#central-spectral-variables) and [trace-preserving expectations](../audits/literature/AP18/readme.md#expectation-as-orthogonal-projection).

In size two take the rows
\[
              L_1=[g,\,1],\qquad L_2=[b,\,-1],\qquad
              P_i=L_i^*(L_i L_i^*)^{-1}L_i,\qquad K_i=I-P_i .
\]
These are projections \(P_i\) free over \(M_2(M_H)\) by the entrywise expansion of products, with \(\mathrm t P_i=1\).
The complementary row spaces for \(K_i\) are those of \([1,-g^*]\) and \([1,b^*]\) by orthogonality and dimension.
Put \(T=P_1+P_2\).
Then
\[
                       n_{g+b}(t)\le \mathrm t\mathbf1_{[0,t^2]}(T).
                                                                        \tag{5}
\]
Indeed \(L_i L_i^*\ge1\), so \(T\le\sum_i L_i^*L_i\).
Take the graph \((\xi,b\xi)\) over the cut through \(t\) for \(|g+b|\).
Its dimension is \(n_{g+b}(t)\), and the quadratic form of \(T\) on it is at most \(t^2\) times the squared norm.
Use [intersection of spectral subspaces](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold), here and below.

For a projection \(p\in M_2(M_H)\) write \(a=\mathrm t p\le1\), and use \(r_\epsilon(X)=\mathrm t\mathbf1_{(\epsilon,\infty)}(|X|)\).
We will apply C1317 after dividing all size-two traces by two.
In the next bounds choose \(Q_i=P_i\) for both rows or \(Q_i=K_i\) for both.

### Two moments on the first side

Write \(Q_1=(I\pm S)/2\) with \(S_{12}=g^*,\ S_{21}=g,\ S_{11}=S_{22}=0\).
The trace of \(pS\) vanishes.
In \(\mathrm t(p S p S)\), terms containing \(g\) twice or \(g^*\) twice vanish by (1).
The mixed terms each give \(\tau(p_{11})\tau(p_{22})\) by the trivial intersection, first for group ring entries and then by separate normality.
Thus
\[
        \mathrm t(p Q_1 p)=a/2,\qquad
        \mathrm t((p Q_1 p)^2)
           =\tfrac14(a+2\tau(p_{11})\tau(p_{22}))
           \le\tfrac14(a+a^2/2).
\]
Cauchy–Schwarz on the part above \(\epsilon^2\) gives, for \(0<\epsilon<1/2\),
\[
             r_\epsilon(Q_1 p)\ge
                   \frac{(1-2\epsilon^2)^2}{1+a/2}\,a .             \tag{6}
\]
Indeed at most \(\epsilon^2 a\) in the first moment lies below or at the cut.
For \(\epsilon\le1/(10\sqrt l)\) this gives at least \(0.64a\), and at least \((1-1/(4l))a\) if \(a\le1/(4l)\).

### Two bounds on the second side

Use \(V=[b,-1]\) for \(P_2\) and \(V=[1,b^*]\) for \(K_2\), with \(x=b,b^*\), respectively.
Then \(V=VQ_2\), \(\|V\|\le D=\sqrt{1+M^2}\).
Separate its left cosets as \(V=\sum_j h_j V_j\), \(h_0=e\), with \(V_0\) the row having \(x_0\) in place of \(x\) and the other rows supported only in that column.
Stack the \(V_j\) in \(\widetilde V\).
The argument of [C1311 (7)](Yin_C_A1311_v1.md#recovering-a-stack-of-coefficients) gives
\[
 \begin{split}
      r_\epsilon(Q_2p)&\ge r_{D\epsilon}(V p)
          \ge \frac{15}{16l} r_{4D\epsilon}(\widetilde V p)\\
                       &\ge\frac{15}{16l}
                                 \left(a-n_{a_x}(C_1\epsilon)\right)
                                                        \tag{7}
 \end{split}
\]
for a constant \(C_1\) depending only on \(M\), whenever \(C_1\epsilon<1\).

Indeed let \(e_0\) be the right cut above \(4D\epsilon\) for \(\widetilde Vp\).
For \(Z=V p|\widetilde Vp|^\dagger e_0\), with the inverse zero on the kernel, we have
\(\|Z\|_2^2=\mathrm t e_0\) by orthogonality of the Fourier supports \(h_j H\) and the initial projection \(e_0\) of the corresponding normalized stack.
Also \(Z=Ze_0\), \(\|Z\|\le\sqrt l\) by Cauchy–Schwarz on the rows.
Splitting at \(1/4\) gives \(\mathrm t e_0\le \mathrm t e_0/16+l r_{1/4}(Z)\), and \(r_{1/4}(Z)\le r_{D\epsilon}(V p)\) by the norm of the right multiplier.
For the last inequality in (7), in the source coordinates of \(\widetilde V\) use the input \(\xi\) of \(x\) and the output of the first row as the two new coordinates.
This invertible change and its inverse have norm at most \(2+M\).
The resulting outputs are that first row and \(A_x\xi\).
Thus the cut through \(4D\epsilon\) on the full domain has trace at most \(n_{a_x}(C_1\epsilon)\) with \(C_1=4D(2+M)\).
Restriction to \(p\) loses at most this much dimension there.

Under condition 2 stack \(V^{(1)}, V^{(2)}\) in the double.
The two tests against \(p\) have identical singular laws there.
For the stack \(W\) this gives
\[
             2r_\epsilon(Q_2p)\ge r_{\sqrt2 D\epsilon}(W p)
                                \ge a-n_d(C_2\epsilon)               \tag{8}
\]
when \(C_2\epsilon<1\), with \(C_2=4D(2+M)\).
For the first inequality intersect the two subspaces in \(p\) of singular values through \(D\epsilon\) for the respective rows.
For the second, subtract the first row from the second at norm cost at most two and make the same domain change using the first row.
The remaining map on \(\xi\) is \(\pm d\) or \(\pm d^*\), with the same small singular mass including the kernel.
In particular for \(a\ge1/(4l)\) the lower bound on \(r_\epsilon(Q_2p)\) is at least \(0.48a\) when also \(C_2\epsilon\le t_0\).

### Matching finitely many moments

For condition 3 first work in \(H*\langle u\rangle\) with \(V=[u,\pm1]\) and \(Q=V^*V/2\).
Use the contraction on its regular space given by
\[
             D'\delta_y=-\delta_{yu^{-1}}
                     \quad\text{if the reduced word ends in }u ,
\]
and zero otherwise, counting terminal letters individually.
As in [C1292](Yin_C_A1292_v1.md#rank-with-free-group-coefficients) it commutes with the left action of \(M_H\) and \([u,D']=\pi_{\delta_e}\), the rank-one orthogonal projection.
Indeed left multiplication by \(H\) does not change the terminal test, and for \(u\) the only discrepancy is on the empty word.

Let \(R\le p\) be the spectral cut through \(t\) for \(|V p|\) **within** \(p\), and \(U\) the full cut through \(t\) for \(|(V p)^*|\).
For \(r=\mathrm t R\), \(\tau U=1-a+r\) by polar decomposition.
Writing \(D'_2\) for the diagonal action on two coordinates, we have
\[
        \sqrt{\tau U\,\tau R_{11}}
            =\|U(V D'_2-D'V)R\|\le 2t.
\]
The equality uses the rank-one formula in the first entry.
The two terms are bounded separately using \(D'_2R=pD'_2R\), \(\|U Vp\|\le t\) and \(\|V R\|\le t\).
Since \(\|VR\|_2\le t\sqrt r\), the difference of the two row norms \(\sqrt{\tau R_{jj}}\) is at most \(t\sqrt r\).
Thus for \(t\le1/4\) we have \(\tau R_{11}\ge r/8\) and \(r\le 6t\), using \(\tau U\ge r\).
The bound \(r\le 6t\) holds also for larger \(t\) by \(r\le1\).

Consequently the cut through \(y\) for \(p Q p\) within \(p\) has trace at most \(9\sqrt y\).
Integration against the decreasing function \((1-y)^m\) gives
\[
                 \mathrm t (p-pQp)^m\le 20/\sqrt m\qquad (m\ge2).
\]
Indeed bound the mean square root by the square root of the mean \(1/(m+1)\) for the probability density \(m(1-y)^{m-1}\), giving even \(9/\sqrt{m+1}\) after the factor nine.

Both choices of \(Q\) transfer to \(Q_1\) on replacing \(u\) by \(g\).
The trace of the polynomial just used is preserved by condition 3, since each factor uses at most one \(u^{\pm1}\) in each term.
For arbitrary \(p\) first allow independent group ring entries at each occurrence and extend separately by ultraweak continuity.
On \(0\le y\le1/(2m)\) the polynomial is at least \(1/2\).
It follows for \(\epsilon\le 1/\sqrt{2m}\) and \(a\ge1/(4l)\) that
\[
             r_\epsilon(Q_1p)\ge a-40/\sqrt m
                                    \ge (1-1/(4l))a.                \tag{9}
\]

### Applying the two tests

Choose \(0<\epsilon_0<1\) satisfying the preceding smallness requirements whenever used, including \(C_1\epsilon_0<1\).
For \(0<\epsilon\le\epsilon_0\) the estimates give
\[
       r_\epsilon(Q_1 p)+r_\epsilon(Q_2 p)
       \ge (1+1/(10l))a-\sum_{x=b,b^*}n_{a_x}(C_1\epsilon).           \tag{10}
\]
Indeed use (6) and (7) at \(a\le1/(4l)\).
On the remaining interval use \(0.64+15/32>1+1/20\) under condition 1, (6) and (8) under condition 2, and (9) and (7) under condition 3.
Apply [C1317 (3)–(4)](Yin_C_A1317_v1.md#statement) with \(\delta=1/(10l)\) and, for example,
\[
           \psi(v)=2\mathbf1_{\{e^{-v}>\epsilon_0\}}
                     +\sum_{x=b,b^*} n_{a_x}(C_1 e^{-v}).
\]
Its limit is zero.
The integral of \(v^{\beta-1}\psi(v)\) is bounded by the right side of (3) up to constants, by integration of distribution functions and the fixed shift \(\log C_1\).
The same argument transfers uniform tail integrability by applying it on rays.
When \(a_x\ge c\) use the fixed threshold in C1317 at \(\min\{\epsilon_0,c/(2C_1)\}\), where the error in (10) is zero.
Now (5) gives the assertions for \(g+b\), including (4).
Shifting \(b\) by a scalar preserves the exterior coefficients and \(d\), changing only the norm bound needed in the proof.

### Consequences

For the power case let \(U(z)=\tau\log|g+b-z|\) on a bounded disk.
Replacing \(\log t\) by \(\log\max(t,\eta)\), \(0<\eta<1\), changes \(U\) by at most \(C\eta^\gamma/\gamma\) on the disk by (4).
The truncated function of \(z\) is \(1/\eta\)-Lipschitz.
Indeed the singular quantiles move by at most the norm of the perturbation, by testing the same spectral subspaces with the threshold increased by that norm in each direction.
Take \(\eta=|z-w|^{1/(1+\gamma)}\) for distinct nearby points.
This gives Hölder exponent \(\alpha=\gamma/(1+\gamma)\).
By [Haagerup and Schultz, Theorem 2.7](../audits/literature/HS07/Yin_U002.md#affiliated-brown-probability) the Brown measure is the distributional Laplacian of \(U\) divided by \(2\pi\).
Test with a fixed nonnegative smooth function at least one on the unit disk, supported in the disk of radius two, translated to the chosen center and dilated by \(r\).
Subtract \(U\) at the center in the resulting integral against the Laplacian of the test function.
The \(L^1\)-norm of that Laplacian is unchanged by the dilation, giving an \(O(r^\alpha)\) disk bound locally.

For the example \(b=h+b_0\) the two columns each have modulus one.
For a group ring element outside \(\mathbb CH\), the difference in the double is nonzero by normal form and each column has at least one nonzero entry.
The modulus of that entry is dominated in singular quantiles by the column modulus.
This proves the individual consequences.

For the last uniform assertion, a double of a torsion-free \(J_2\) is torsion-free since every cyclically reduced word of alternating length at least two stays reduced in positive powers, and every element is conjugate into one factor or to such a word.
The difference \(d\) has bounded integral coefficient sum in absolute value and \(\tau(d^*d)\ge1\).
If no common \(t_0\) worked, take a sequence with \(n_d(1/j)>1/(100l)\).
Pass to a common coefficient list, marking by its group labels, and to a subsequence on which each word is eventually trivial or eventually nontrivial.
The quotient of the free group by the eventually trivial words is torsion-free by testing each positive power.
Every moment of \(d^*d\) passes to that quotient by expansion, including its nonzero first moment.
The laws converge weakly on a common compact interval by polynomial approximation.
Every closed interval starting at zero of positive length therefore has limiting law of mass at least \(1/(100l)\) there.
This contradicts injectivity in the quotient.
The qualitative hypothesis also applies to the exterior coefficients.
Its failure gives a nonzero scalar with kernel of trace strictly between zero and one, so C1114 applies.
The proof gives no uniform rate of decay at zero for arbitrary exterior coefficients from this hypothesis alone.

## Current assessment

[Selected decision](#decision-reviewed-amalgam-tails)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T22:04 |
| status | open |
| reason | The coset and double tests, finite moment comparison and applications await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three alternatives, (3) and (4), Brown measure, and the individual and uniform consequences. |
| argument | [Argument](#argument) | Equations (5)–(10), freeness, compression and all applications. |
| dependency | [C1317](Yin_C_A1317_v1.md#statement) | Equations (1)–(4) on the doubled inputs with normalized trace. |
| dependency | [C1311](Yin_C_A1311_v1.md#recovering-a-stack-of-coefficients) | Coset normalization in (7) with a different threshold. |
| dependency | [C1292](Yin_C_A1292_v1.md#rank-with-free-group-coefficients) | Last-letter commutator adapted to a free product here. |
| dependency | [C377 v5](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | Normal form on both amalgams. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusions preserve traces. |
| dependency | [C448](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Intersecting spectral subspaces and comparing singular laws. |
| dependency | [C1114](Yin_C_A1114_v1.md#statement) | Torsion-free consequence of failure of scalar injectivity. |
| dependency | [HS07](../audits/literature/HS07/Yin_U002.md#affiliated-brown-probability) | Theorem 2.7 in the bounded case. |
| dependency | [AP18 spectral calculus](../audits/literature/AP18/readme.md#central-spectral-variables) | Functional calculus, cuts and support projections. |
| dependency | [AP18 expectation](../audits/literature/AP18/readme.md#expectation-as-orthogonal-projection) | Normal trace-preserving expectation. |

### Decision reviewed-amalgam-tails

| Field | Value |
| --- | --- |
| date | 2026-12-22T22:08 |
| status | proved |
| reason | The first-side moments and the coset stack cover the small projections. The other tests cover the remaining traces, and R1271 confirms the full argument, including the qualitative compactness input. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three alternatives, (3) and (4), Brown measure, and the individual and uniform consequences. |
| argument | [Argument](#argument) | Equations (5)–(10), freeness, compression and all applications. |
| dependency | [C1317](Yin_C_A1317_v1.md#statement) | Equations (1)–(4) on the doubled inputs with normalized trace. |
| dependency | [C1311](Yin_C_A1311_v1.md#recovering-a-stack-of-coefficients) | Coset normalization in (7) with a different threshold. |
| dependency | [C1292](Yin_C_A1292_v1.md#rank-with-free-group-coefficients) | Last-letter commutator adapted to a free product here. |
| dependency | [C377 v5](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | Normal form on both amalgams. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusions preserve traces. |
| dependency | [C448](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Intersecting spectral subspaces and comparing singular laws. |
| dependency | [C1114](Yin_C_A1114_v1.md#statement) | Torsion-free consequence of failure of scalar injectivity. |
| dependency | [HS07](../audits/literature/HS07/Yin_U002.md#affiliated-brown-probability) | Theorem 2.7 in the bounded case. |
| dependency | [AP18 spectral calculus](../audits/literature/AP18/readme.md#central-spectral-variables) | Functional calculus, cuts and support projections. |
| dependency | [AP18 expectation](../audits/literature/AP18/readme.md#expectation-as-orthogonal-projection) | Normal trace-preserving expectation. |
| review | [R1271](../audits/reviews/Yin_R_A1271_v1.md#finding) | Independent review of all three alternatives and their consequences, including Brown measure and the uniform hypothesis. |
