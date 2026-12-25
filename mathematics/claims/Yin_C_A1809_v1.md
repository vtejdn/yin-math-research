---
author: Yin
---

# Uniform comparison of regular expressions from tests on separate free factors

To compare the logarithms of two evaluations of a regular expression in free families, it suffices to compare bounded selfadjoint affine matrices in one family at a time.
The output estimate holds on every interval of logarithmic scales, even if a relative inverse has infinite logarithmic moment.
A separate affine test compares the entire singular distribution function.
The Brown measures agree on all polar sets whenever they are defined by integrable positive logarithms.

I obtained the transfer on 25 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It combines [the interpolation in C1808](Yin_C_A1808_v1.md#statement) with [the two scales of C1753](Yin_C_A1753_v1.md#monotone-regularization).
For comparison, [Bercovici and Voiculescu, Theorem 4.11](../audits/literature/BV93/readme.md#yin), give uniform distribution estimates for selfadjoint polynomials in individual scalar free variables in terms of their distribution functions.

## Statement

Fix a von Neumann algebra \(B\) with faithful normal tracial state.
For \(1\le i\le k\) consider two versions \(x_{i,0},x_{i,1}\) of a finite tuple of bounded operators.
Use tracial extensions with faithful normal tracial states, and use the trace \(\mathrm t\) summed on matrix diagonals.
Assume we have joint realizations over \(B\) of the lists with the first \(j\) tuples in version one and the rest in version zero for \(0\le j\le k\).
In each list the tuple algebras containing \(B\) are free over \(B\) with respect to the trace-preserving expectation.
The individual \(B\)-valued star laws for each version are unchanged throughout.
This includes the successive free products of marked groups over the trivial subgroup with scalar base, by the reduced word rule.

Use rectangular expressions \(X\) formed by arithmetic, blocks, adjoints, relative inverses in the affiliated algebra and optional ordinary square inversions, with coefficient slots in \(B\).
Use identical coefficients in the two endpoint evaluations, indexed by zero and one.
The relative inverse acts as the inverse between the supports and as zero on the orthogonal complement.
Write \(\delta\) for the value in version one minus that in version zero.
Let \(\mu_X\) be the singular measure on the input side, including zero, and put
\[
          J_s(X)=\tfrac12\mathrm t\log(X^*X+sI),\qquad s>0,
          \qquad p(H)=\mathrm t\mathbf1_{(0,\infty)}(H)\quad(H=H^*).
\]

There is a finite size \(N\) depending only on the expression and tuple format with the following property.
Test each tuple separately on all selfadjoint affine matrices \(H\) of size at most \(N\), allowing constant terms and finite sums of terms \(b x c\) for a letter or adjoint \(x\) and \(b,c\in B\) in each entry.
Assume for tuple \(i\) that
\[
             |\delta J_1(H)|\le e_i<\infty .                          \tag{1}
\]
Optionally assume also
\[
             |\delta p(H)|\le f_i .                                    \tag{2}
\]
Set \(e=\sum_i e_i,\ f=\sum_i f_i\), taking \(f_i=N\) in the absence of (2).
No common norm bound on the letters or coefficients is needed.

Then ordinary inverse domains agree and the ranks of defined expressions agree.
For every such \(X\),
\[
 \begin{split}
 \left|\delta\int \log\big(\min(b,\max(a,v))\big)\,d\mu_X(v)\right|
                       &\le C e \qquad (0<a<b<\infty),\\
            \sup_{r\ge0}|\delta \mu_X([0,r])|&\le f.                  \tag{3}
 \end{split}
\]
Here and below \(C\) is absolute with the size \(N\) chosen sufficiently large.
The spectral masses of selfadjoint evaluations on any half-line satisfy the same bound \(f\).
The positive and negative logarithmic parts on the nonzero singular spectrum are separately finite simultaneously for the two evaluations, or separately infinite on both sides.
At finite values their differences are bounded by \(Ce\), as are the difference of the logarithms omitting zero and the differences of \(J_s\) uniformly for \(s>0\).

For square \(X\) with integrable positive logarithm write \(\sigma_X\) for its Brown measure of mass the matrix size.
Then for every smooth compactly supported planar test \(\phi\),
\[
                \left|\int\phi\,d(\delta\sigma_X)\right|
                         \le C e\,\|\Delta_{\mathbb R^2}\phi\|_1 .       \tag{4}
\]
The two measures have equal restrictions to every polar Borel set.
We use the [logarithmic energy convention](../audits/literature/Saf10/readme.md) in which no nonempty compact subset of a polar set supports a probability with finite logarithmic energy.

## Argument

### Combining the affine tests

Take a selfadjoint affine matrix in all tuples, using the given size bound.
It can be written as a sum of selfadjoint matrices in the individual tuples by taking the selfadjoint part of the expression.
Apply this also when only the endpoint evaluations are assumed selfadjoint.
Change one tuple at a time in this sum.
Over the amplified base, that term and the sum of all the others are free, by expanding centered products in entries and grouping free algebras.
The law of the second summand stays the same by freeness, since successive centering computes its moments from the individual laws.

For a selfadjoint affine \(H\) of one tuple and \(Z=D+iQ\) over the amplified base with \(Q>0\), the congruence calculation of [C1808](Yin_C_A1808_v1.md#the-same-real-shifts-for-the-two-components) gives
\[
       \operatorname{Re} L_H(Z)=\mathrm t\log Q+
                   J_1\big(Q^{-1/2}(H-D)Q^{-1/2}\big).
\]
Thus (1) compares the real parts at every such argument, with the same error.
By C1808 (1) it compares the free sums at \(Z=iI\).
For (2) we already have all base shifts and can use the positive mass assertion of C1808 directly.
Telescoping gives the two bounds \(e,f\) for the full affine matrix.
Scaling it by \(1/\sqrt s\) gives the bound \(e\) for \(J_s\) at every \(s>0\).

For a bounded rectangular affine matrix \(D\) with \(m\) rows and \(n\) columns, test
\[
                  H=\begin{pmatrix}0&D^*\\ D&0\end{pmatrix}.
\]
The two Gram matrices have the same positive law by polar decomposition, hence \(J_s(H)=2J_s(D)+(m-n)\log(s)/2\).
Consequently \(|\delta J_s(D)|\le e/2\), provided \(m+n\le N\).
Dividing by \(\tfrac12\log s\) and taking \(s\downarrow0\) gives equal kernel traces by bounded spectral convergence and hence equal ranks.

### Graphs and their spectral counts

Temporarily use the relative inverse for every inverse.
By [C1753](Yin_C_A1753_v1.md#graph-equations) there is a bounded affine system \(D\) with disjoint coordinate selectors \(J_x,J_y\) such that, on affiliated columns, the maps \(J_x,J_y\) on the kernel of \(D\) give exactly the graph of \(X\).
Coefficients from \(B\) can be treated as further bounded letters.
Writing \(P=\pi_{\ker D}\), we have \(J_yP=XJ_xP\) and \(J_xP\) is onto on affiliated columns.
In particular
\[
             \operatorname{rank}X
              =\operatorname{rank}\binom D{J_y}-\operatorname{rank}D,
\]
by subtracting the trace of the common kernel from the trace of \(P\).
Apply this also to every subexpression.
A square operator is invertible in the affiliated algebra precisely at full rank, by polar decomposition and finiteness.
Testing from the inside out proves domain agreement and rank equality for the original expressions.

For a bounded selfadjoint matrix \(Q\) on the input side of \(D\) there is an exact formula
\[
        p\begin{pmatrix}Q&D^*\\ D&0\end{pmatrix}
                         =\operatorname{rank}D +p(PQP).               \tag{5}
\]
Indeed use the decomposition by \(P,I-P\) on the input and by the final support of \(D\) and its complement on the output.
The complementary output block vanishes.
The block \(D_0\) from \(I-P\) to the final support is invertible between these corners over the affiliated ring.
On this pair the pivot
\(\begin{pmatrix}Q_{22}&D_0^*\\ D_0&0\end{pmatrix}\)
has inverse with zero upper left block, by solving its two equations.
It is congruent to the pivot with \(Q_{22}\) removed by the change of output coordinate \(y\mapsto y-(D_0^*)^{-1}Q_{22}x/2\).
The resulting off-diagonal matrix has no kernel there and is unitarily conjugate to its negative, giving positive mass \(\operatorname{rank}D\).
Eliminating the pivot by a triangular congruence leaves \(PQP\) on the first input because the coupling meets only the upper left block of the inverse.
All congruences preserve positive mass by [C1805 (3)](Yin_C_A1805_v1.md#congruence-in-the-affiliated-ring), extending by the identity on the other corners.

Choose
\[
             Q=J_y^*J_y-r^2 J_x^* J_x.
\]
Then \(PQP=(J_xP)^*(X^*X-r^2 I)(J_xP)\).
The affiliated map \(J_xP\) has full final support, and restricted to its initial support it is an invertible positive change followed by a partial isometry onto the full input of \(X\).
The partial isometry identifies spectral projections with equal trace, and the same congruence rule applies on the initial support.
Thus \(p(PQP)=\mu_X((r,\infty))\) for \(r\ge0\).
The matrix in (5) is affine, so (2) after transfer and exact rank equality give the second bound of (3).
For selfadjoint evaluations and any real \(r\) take instead
\[
             Q=(J_x^*J_y+J_y^*J_x)/2-rJ_x^*J_x.
\]
This gives \(p(X-rI)\) on the compressed side of (5).
Complements and monotone limits give all endpoint conventions.

### Comparing logarithms without an integrability hypothesis

For any of the fixed expressions \(Y\) used below with graph \(D,J_x,J_y\), [C1753 (2)](Yin_C_A1753_v1.md#monotone-regularization) gives
\[
    \mathrm t\log(I+Y^*Y)
            =\sup_{b>0}\inf_{a>0}
              \big(2J_1(D_{xy})-2J_1(D_x)\big),
\quad
 D_x=\binom{\sqrt a D}{\sqrt b J_x},\quad
 D_{xy}=\binom{D_x}{\sqrt b J_y}.
\]
The right sides at each pair of scales differ by at most \(2e\).
Thus the two limits are simultaneously finite or infinite, and at finite values their difference is bounded by \(2e\).
Applying this to \(Y/\sqrt s\) gives \(|\delta J_s(Y)|\le e\) whenever the positive logarithms are integrable.
If \(Y\) is bounded at each evaluation, the full \(\mathrm t\log|Y|\) then has the same simultaneous finiteness and error bound by taking \(s\downarrow0\).
The full logarithm here counts zero.

Set \(V=X^*X\) for the possibly unbounded expression of interest.
For \(c>0\) and \(0<\theta<2\pi\) use the bounded regular expression
\[
                  Y=(V-c^2 e^{i\theta} I)(V+I)^{-1}.
\]
Its modulus has a positive lower bound at fixed \(c,\theta\) by calculus of the ratio on \([0,\infty]\).
The preceding full logarithm estimate holds with the same \(e\) for all these parameters.
Averaging its value over the circle gives
\[
        \int\big(\log\max(v^2,c^2)-\log(1+v^2)\big)\,d\mu_X(v).         \tag{6}
\]
Indeed the angular mean of \(\log|x-r e^{i\theta}|\) for \(x\ge0,r>0\) is \(\log\max(x,r)\).
For unequal radii this follows by the logarithm series after factoring out the larger radius.
At equality take the limit from below using
\(|1-u e^{i\theta}|^2=(1-u)^2+4u\sin^2(\theta/2)\) for \(1/2\le u\le1\), with an integrable logarithmic majorant.
The same estimates bound the mean absolute value of the logarithm of the ratio for fixed \(c\), uniformly in \(v\), since \(\max(v^2,c^2)/(1+v^2)\) stays between positive constants.
Thus (6) uses only integrable differences.

Subtract (6) at \(c=b\) from (6) at \(c=a\), divide by two and add the common input trace times \(\log b\).
This gives exactly the first integral of (3), with error at most \(e\).
Taking \(a=1\) and increasing \(b\) proves the positive logarithm assertion.
Taking \(b=1\), subtracting the common kernel trace times \(\log a\) and decreasing \(a\) to zero proves the negative part assertion.
Together these yield the omitted-zero estimate.

### Brown measures and polar sets

Use the estimates also on \(X-zI\) with \(z\) a scalar slot.
If \(X\) has integrable positive logarithm, so does this shift by the [logarithm ring property](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms).
By [Haagerup and Schultz, Theorem 2.7](../audits/literature/HS07/Yin_U002.md#hs07-u002) in summed trace,
\[
     U_X(z)=\mathrm t\log|X-zI|=\int\log|z-w|\,d\sigma_X(w)
\]
is locally integrable and has distributional Laplacian \(2\pi\sigma_X\).
The estimate for \(J_s(X-zI)\) gives \(|\delta U_X(z)|\le e\) wherever both potentials are finite, by taking \(s\downarrow0\).
This holds almost everywhere in the plane and gives (4).
It also holds almost everywhere on each circle of positive radius.
Indeed the absolute logarithm integrated around such a fixed circle is bounded by a constant depending on the circle plus \(\log(1+|w|)\), by the same calculation as for (6).
Both Brown measures integrate the latter function by the same theorem.
The circle means at center \(z\) and radii one and \(\exp(-n)\) thus give
\[
      \left|\int k_n(z,w)\,d(\delta\sigma_X)(w)\right|\le 2e,\qquad
      k_n(z,w)=\min\{n,\log^+(1/|z-w|)\},                            \tag{7}
\]
with value \(n\) on the diagonal.

Let \(K\) be a nonempty compact subset of a polar Borel set.
For each integer \(n\ge1\) minimize the double integral of \(k_n\) over probabilities on \(K\).
The continuous bounded kernel and weak compactness give a minimizer \(\lambda_n\) with minimum \(I_n\).
Then \(I_n\) increases to infinity.
Otherwise a weak subsequential limit of the minimizers would have bounded energy for every fixed \(k_m\) by comparison for \(n\ge m\).
Increasing \(m\) would give finite logarithmic energy since \(K\) is bounded.

Put \(u_n(w)=\int k_n(z,w)\,d\lambda_n(z)\).
Testing the derivative along mixtures with a point mass at \(w\in K\) gives \(u_n(w)\ge I_n\).
Equality holds on the support of \(\lambda_n\) by continuity and the mean.
At every point of the plane \(u_n\le I_n+\log 2\).
Indeed if \(y\) is a nearest point of that support to \(w\), then \(|z-y|\le2|z-w|\) throughout the support.
Off \(K\) the functions \(u_n\) are pointwise bounded in \(n\).
Thus \(u_n/I_n\) for sufficiently large \(n\) tend boundedly to \(\mathbf1_K\).
Integrating (7) against \(\lambda_n\) and dividing by \(I_n\) gives equality of the two masses on \(K\).
Inner regularity proves equality on all Borel subsets of the polar set.

Only finitely many graph formats were used, including the graphs for the shifts and the ratio in (6), the scaled expressions and every argument of an ordinary inverse.
Choose \(N\) to dominate every tested square size, including the row plus column totals for rectangular tests and the borders in (5).
These sizes depend only on syntax.
The bounds above allow \(C=2\).

## Current assessment

[Selected decision](#decision-reviewed-free-affine-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T00:17 |
| status | open |
| reason | The finite test sizes, graph congruences, logarithmic limits and transfer on polar sets await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Transfer from finitely many sizes of affine tests to ranks, domains, clipped and regularized logarithms, distribution functions and Brown measures, including equality on all polar sets. |
| argument | [Argument](#argument) | Compare the affine matrices by free interpolation, compute inertia on the graph by a border, and average bounded ratios over circles. Minimize truncated energies on compact sets to detect polar mass. |
| dependency | [C1808](Yin_C_A1808_v1.md#decision-reviewed-free-interpolation) | Interpolation (1), real part under congruence and positive mass comparison at amplified bases. |
| dependency | [C1753](Yin_C_A1753_v1.md#decision-reviewed-sparse-difference) | Affine system for the graph on affiliated columns and the monotone formula (2). |
| dependency | [C1805](Yin_C_A1805_v1.md#decision-reviewed-spectral-phase) | Invariance of positive mass under affiliated invertible congruences in (3) of that claim. |
| dependency | [HS07 U1](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Stability of the positive logarithm condition under scalar shifts. |
| dependency | [HS07 U2](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Theorem 2.7 on the Brown potential, Laplacian and positive logarithm. |
| support | [Saf10](../audits/literature/Saf10/readme.md) | Convention for logarithmic energy and polar sets. |
| support | [BV93](../audits/literature/BV93/readme.md#yin) | Earlier scalar polynomial comparison for the uniform distribution distance in Theorem 4.11. |

### Decision reviewed-free-affine-tests

| Field | Value |
| --- | --- |
| date | 2026-12-25T00:20 |
| status | proved |
| reason | I accept the proof. Only finitely many graph formats are needed, the angular ratios separate every interval of scales without subtracting infinities, and the bounded potentials give equality on polar sets. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Transfer from finitely many sizes of affine tests to ranks, domains, clipped and regularized logarithms, distribution functions and Brown measures, including equality on all polar sets. |
| argument | [Argument](#argument) | Compare the affine matrices by free interpolation, compute inertia on the graph by a border, and average bounded ratios over circles. Minimize truncated energies on compact sets to detect polar mass. |
| dependency | [C1808](Yin_C_A1808_v1.md#decision-reviewed-free-interpolation) | Interpolation (1), real part under congruence and positive mass comparison at amplified bases. |
| dependency | [C1753](Yin_C_A1753_v1.md#decision-reviewed-sparse-difference) | Affine system for the graph on affiliated columns and the monotone formula (2). |
| dependency | [C1805](Yin_C_A1805_v1.md#decision-reviewed-spectral-phase) | Invariance of positive mass under affiliated invertible congruences in (3) of that claim. |
| dependency | [HS07 U1](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Stability of the positive logarithm condition under scalar shifts. |
| dependency | [HS07 U2](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Theorem 2.7 on the Brown potential, Laplacian and positive logarithm. |
| support | [Saf10](../audits/literature/Saf10/readme.md) | Convention for logarithmic energy and polar sets. |
| support | [BV93](../audits/literature/BV93/readme.md#yin) | Earlier scalar polynomial comparison for the uniform distribution distance in Theorem 4.11. |
| review | [R1772](../audits/reviews/Yin_R_A1772_v1.md#finding) | Independent inspection of the full transfer with constant two, the graph and scaling arguments, the example, polar sets and cited interfaces. |
