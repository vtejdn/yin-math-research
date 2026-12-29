---
author: Yin
---

# Sharp logarithmic cost for correlated substitutions on graph products

On 29 December 2026 UTC I obtained this comparison for Yin on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
[C2214](Yin_C_A2214_v1.md#correlated-substitutions) left up to \(\log 2\) per call between the commuting and general bounds.
The cost below is sharp even with the target distribution prescribed when commuting coefficients are available.
The main step is to put independent copies of the original scalar law on the spectral projections of each target.
The local cost of changing one copy is proportional to the trace of its projection.

## Statement

### Correlated values

Use the graph product and circuit of [C2214](Yin_C_A2214_v1.md#counting-calls).
Thus a countable group \(K\) permutes the vertices of a countable simple graph, preserves adjacency and transports identical vertex groups along its orbits.
Use the regular graph product trace with the product trace at the identity of \(K\) after crossing, allowing a finite tracial coefficient algebra \(D\) with trace-preserving \(K\)-action.
Write \(\tau\) for scalar tracial states, faithful and normal, \(\mathrm t\) for their sums on matrix diagonals, and
\[
  J_s(P)=\tfrac12\mathrm t\log(P^*P+sI),\quad s>0,\qquad
  \ell(P)=\lim_{s\downarrow0}J_s(P).
\]
Here \(\ell\) counts the whole kernel.
In a finite linear circuit for a rectangular matrix, a call at \(x\) on a changing orbit \(O\) multiplies one scalar coordinate on the left by a positive contraction \(f_x\) in its vertex algebra.
The law is \(\rho_O\) on \([0,1]\), with identical choices under transport.
Write \(N_O\) for the number of such calls on \(O\), counting each call once even when reused.

Replace the \(f_x\) by arbitrary equivariant positive contractions \(w_x\in D\) commuting across edges.
In both evaluations allow scalar coefficients, the acting group, unchanged vertex groups and any coefficients in a \(K\)-invariant subalgebra of \(D\) commuting with all \(w_x\).
The \(w_x\)'s need not commute with one another off the edges.
Use the law \(\nu_O\) of each \(w_x\) on orbit \(O\).
Set
\[
 \begin{split}
 U_\rho(z)&=\int\log|z-u|\,d\rho(u),\\
 b_\rho(t)&=\sup_{z\notin\mathbb R}
                      (\log|z-t|-U_\rho(z)),\\
 c(\rho,\sigma)&=\sup_{z\notin\mathbb R}(U_\sigma(z)-U_\rho(z)).
 \end{split}
\]
All costs are nonnegative by taking \(z\) to infinity.
Then
\[
     \boxed{\quad J_s(P(f))\ge J_s(P(w))-
           \sum_O N_O\int b_{\rho_O}(t)\,d\nu_O(t) .\quad}             \tag{1}
\]
Sum only over orbits used.
For a fixed pair of laws the cost per call is best possible under the stated coefficient permission.
Without prescribing the target law, even with just scalars and the action, the optimal universal cost per call is exactly
\[
                 b(\rho)=\max\{b_\rho(0),b_\rho(1)\}
\]
from C2214.
In general no finite cost is possible if arbitrary coefficients in \(D\) are permitted without the commutation condition.

Here is a version allowing additional randomness at a vertex.
Use equivariant finite partitions of unity \(p_{x,i}\) in \(D\) by orthogonal projections.
Require the projections to commute across edges and with the permitted coefficients in \(D\).
Replace \(f_x\) by
\[
                         \sum_i p_{x,i} v_{x,i}
\]
where the \(v_{x,i}\) are independent commuting positive contractions of laws \(\sigma_{O,i}\) in a fresh abelian vertex algebra, again transported identically along the orbit.
Use the graph product of these new vertex algebras with the unchanged ones, in tensor product with \(D\) before crossing.
The cost in (1) per call can now be taken to be
\[
                         \sum_i\tau(p_{x,i})c(\rho_O,\sigma_{O,i}),   \tag{2}
\]
omitting zero projections.
This includes the independent-law comparison of C2214.

### Integral realization at positive regularization

For each changing vertex take \(g,h\) of common height one under an integer character of \(\langle g,h\rangle\), with \(g^{-1}h\) of infinite order.
As in [C2214](Yin_C_A2214_v1.md#a-marker-with-an-integral-realization), let
\[
         x=1-g,\quad y=1-h,\quad A=x^*x+y^*y,\quad
                       f=xA^{-1}x^*,\qquad d=\ell(A).
\]
Use the appropriate data at each site.
Then for this law
\[
                     b_\rho(t)=d+\log\max(t,1-t)
                                 \qquad(0\le t\le1).                 \tag{3}
\]
Realize each call on \(v\) by a new scalar variable \(u\), the additional equation \(Au=x^*v\), and output \(xu\).
Write \(\widehat P\) for the enlarged system, integral for integral group-ring coefficients.
For the correlated values in (1), at **every** \(s>0\),
\[
        \boxed{\quad
        J_s(\widehat P)\ge J_s(P(w))+
                  \sum_O N_O\int-\log\max(t,1-t)\,d\nu_O(t) .
                 \quad}                                               \tag{4}
\]
The gain is strictly positive on any used orbit whose target is not a projection.
The estimate still holds on appending output rows to the enlarged system.

The comparisons with finite costs pass to \(\ell\).
They imply rank on the left at least rank on the right, with the number of auxiliary variables added to the right in (4).
More precisely nullity cannot increase, and at equal nullities the same comparisons hold with logarithms omitting zero.

## Argument

### Splitting one coefficient by trace

Use the local upper half-plane comparison of [C2214](Yin_C_A2214_v1.md#from-one-potential-to-the-whole-circuit) in a matrix algebra of size \(m\) over a finite tracial base.
Let \(X(z)=X_0+z B\) with \(X_0,B\) selfadjoint, and \(\operatorname{Im} Z\ge\epsilon I\), \(\epsilon>0\).
Suppose \(B=eB\) for a projection \(e\) of summed trace \(r\).
Then
\[
 \int\mathrm t\log|Z-X(u)|\,d\sigma(u)
      -\int\mathrm t\log|Z-X(u)|\,d\rho(u)
                             \le r\,c(\rho,\sigma).                  \tag{5}
\]
We only need positive \(r\) and finite cost, since for \(r=0\) there is no change.

In detail, for \(l>0\) the smooth subharmonic function
\[
               v(z)=\tfrac12\mathrm t\log(I+Y(z)Y(z)^*),
                 \qquad Y(z)=l(Z-X(z)),
\]
has growth at most \(C_l+r\log^+|z|\).
Indeed \(Y Y^*\le2l^2(\|Z-X_0\|^2 I+|z|^2\|B\|^2 e)\).
The [differentiation and disk estimate of C468](Yin_C_A0468_v1.md#a-local-logarithmic-comparison) give a Riesz measure of mass at most \(r\).
By the [averaging formula of C508](Yin_C_A0508_v1.md#averaging-the-logarithmic-kernel) the difference of the means of \(v\) is the integral of \(U_\sigma-U_\rho\) against this measure.
It has a smooth density so the real axis is null.
The bound follows first for \(v\), then after subtracting \(m\log l\) in both means and letting \(l\to\infty\), since for real \(u\) the singular values are at least \(\epsilon\).

In particular if one scalar variable on a corner of size \(m\) is replaced by \(\sum_i p_i u_i\) in isolated scalar entries with the same projections in every entry, the \(u_i\)-coefficient has output projection bounded by \(I_m\otimes p_i\).
Here each entry uses the sum by itself up to a scalar multiple.
For independent real scalar coordinates \(u_i\), change the laws one at a time from \(\rho\) to \(\sigma_i\).
Condition on the others, apply (5), and integrate.
The total cost on the corner is at most \(m\sum_i\tau(p_i)c(\rho,\sigma_i)\).
The argument places no centrality requirement on \(p_i\) in the upper half-plane base.

### Why independent copies give the original law

For each changing vertex introduce an abelian vertex algebra with independent copies \(f_{x,i}\) of law \(\rho_O\), and the independent variables \(v_{x,i}\) from (2).
One can realize this by a finite product of Haar circles, using the quantile functions independently on the coordinates.
Thus these can be actual discrete abelian vertex group von Neumann algebras.
Use
\[
                        \widetilde f_x=\sum_i p_{x,i} f_{x,i}.
\]
The source evaluation at these new elements has exactly the same joint trace law as the one at the original \(f_x\), with the permitted coefficients.

To prove this move all shifts to the right, using equivariance, and discard terms with nonidentity final shift.
The \(D\)-coefficients then commute with the new elements and can be collected separately.
A centered polynomial in \(\widetilde f_x\) expands as \(\sum_i p_{x,i}\) times the corresponding centered polynomial in \(f_{x,i}\), with each projection multiplying its own summand.
Indeed orthogonality and the common law give the polynomial identity and its scalar centering.
Elements at adjacent vertices commute, by the hypotheses on their projections and the graph relations.
Thus in a reduced word of centered vertex elements, expanding all these sums gives terms with zero graph trace.
Here reduced means that repeated vertices are always separated by a vertex not commuting by the graph relations.
For unchanged vertices use centered elements of their own groups.
The vanishing is the regular graph word rule, first on finite centered group sums and then on bounded vertex elements by separate normality.
General words reduce to these and constants by centering, commuting adjacent vertices allowed by the graph and multiplying two factors at a common vertex when possible.
The same reduction with the original variables has identical scalar moments at every step.
This proves the assertion, including mixed moments with adjoints.

### Transport and resampling

Linearize the calls and their inputs as in C2214, using unit triangular equations for intermediate variables.
Use that realization and its adjoint in the two off-diagonal positions of \(\left(\begin{smallmatrix}sI&P^*\\-P&I\end{smallmatrix}\right)\), then Hermitize.
As there, the resulting selfadjoint matrix \(T\) has \(\mathrm t\log|T|=4J_s(P)\) and exactly \(4N_O\) occurrences on orbit \(O\), paired by adjunction.
Each occurrence is isolated in a scalar entry with no group shift attached.
This construction works for the sums at each site by leaving the whole sum in that entry.

Change one orbit at a time by the [Bernoulli resampling of C1905](Yin_C_A1905_v1.md#resampling-on-the-orbit), choosing between \(\widetilde f_x\) and \(\sum_i p_{x,i}v_{x,i}\) with a single mark per site.
Fix a site \(o\) and its stabilizer \(H\).
For an occurrence at \(x\) only the coset \(rH\) with \(ro=x\) changes when the mark at \(o\) is forced.
The entries on this coset have been translated by \(r^{-1}\), so all forced occurrences use exactly the same \(p_{o,i}\).
These projections are fixed by \(H\).
The affected principal corner therefore has size \(m\le4N_O\) and the projections in the preceding calculation have the same scalar traces as at \(o\).

For any finite compression in cosets containing this corner, [the decomposition of C1905](Yin_C_A1905_v1.md#the-comparison-on-finitely-many-cosets) applies unchanged.
The base includes \(D\), the other marks, the link algebra and the stabilizer shifts.
The forced pencils are in its tensor product with the vertex algebra at \(o\), since the stabilizer acts trivially there.
The remainder uses no such vertex letters and is free from that tensor algebra over the base.
The products with \(p_{o,i}\in D\) in the pencils do not change either membership.
Thus [C1808 (1)](Yin_C_A1808_v1.md#statement) for the matrix base turns the difference of the two traces of \(\log|i\epsilon I-T|\) into an average of local differences at strictly upper half-plane arguments.
Taking the common Schur complement off the changed corner preserves this condition and cancels the other logarithm.
On that corner the independent coordinates are tensor scalars, so (5) with the summed projection costs applies.
The decrease on changing the target to the source is at most \(4N_O\) times (2).

The finite-path identity C1905 (5) and the [uniform derivative approximation there](Yin_C_A1905_v1.md#passing-from-polynomials-to-logarithms) apply since the shifts are unchanged, the norm is uniformly bounded and the affected corner size is independent of the compression.
In particular one can first differentiate polynomial traces by forcing one mark, then bound the approximation error by a constant times \(N_O\) times the uniform derivative error.
Integration in the Bernoulli parameter, followed by \(\epsilon\downarrow0\) and division by four, proves (2).
No assertion of the original joint law is needed at intermediate times.

For a finite-spectrum \(w_x\) take its spectral projections and point masses as the new laws.
This gives (1).
In general \(b_\rho(t)\) is Borel since the supremum can be taken over a countable dense set off the real axis.
When the right-hand cost is finite, partition the interval into sets of diameter at most \(\eta\) and on each set of positive target probability choose a point there at which \(b_\rho\) is at most its conditional mean plus \(\eta\).
The same spectral functions on each orbit preserve equivariance, the edge commutations and the commutation with the coefficients.
The resulting evaluations converge in norm to the target, hence \(J_s\) converges for each fixed \(s>0\).
Let \(\eta\downarrow0\).
This also avoids any continuity assumption on the cost.

### Sharpness and the coefficient condition

For one vertex use \(D=L^\infty(\nu)\), \(w(t)=t\).
Let \(z_1,z_2,\ldots\) be dense off the real line.
For the first \(l\) points choose measurably a maximizing index of
\(\log|z_j-t|-U_\rho(z_j)\), and let \(a(t)\) be the chosen point.
Use the one-call matrix \(P(f)=f-a(t)\) with this commuting coefficient.
As \(s\downarrow0\) the difference \(J_s(P(w))-J_s(P(f))\) tends to the mean of this finite maximum, since the finite set stays off the real line.
As \(l\to\infty\) the means increase to the claimed cost by monotone convergence after subtracting the first function.
Without prescribing \(\nu\), the bound by the larger endpoint cost follows from \(|z-t|\le\max(|z|,|z-1|)\).
The two endpoint targets give sharpness with scalar coefficients.

For the obstruction take \(D=M_2(\mathbb C)\) with normalized trace and use
\[
           w=\tfrac12\begin{pmatrix}1&1\\1&1\end{pmatrix},\qquad
           a=\begin{pmatrix}0&L\\0&0\end{pmatrix},\qquad P(f)=f-a
\]
with \(L>0\).
Take the uniform law on \([0,1]\) at one independent vertex, for which \(b(\rho)\) is finite by integration of the logarithm.
The source full logarithm is \(\int_0^1\log t\,dt=-1\) by triangularity in each fiber.
The target full logarithm is \(\frac12\log(L/2)\).
This rules out a finite constant independent of the noncommuting coefficient, even if comparison is requested just for all \(s>0\).

### The marker and the auxiliary variables

For the common-height marker, C2214 (2) gives \(U_\rho(z)\ge\log\max(|z|,|1-z|)-d\), with \(U_\rho(0)=U_\rho(1)=-d\).
Also \(d=b(\rho)\ge\log2\) by \(M(\rho)\ge\log4\) and \(b(\rho)\ge M(\rho)-\log2\) there.
For \(a,t\in[0,1]\) the difference \(a-t=a(1-t)-(1-a)t\) satisfies
\[
                |a-t|\le\max(a,1-a)\max(t,1-t).
\]
Thus the harmonic function \(\log|z-t|-U_\rho(z)\) off the interval has upper boundary limits at most \(d+\log\max(t,1-t)\) by the displayed potential bound.
It tends to zero at infinity and this upper bound is nonnegative.
The maximum principle gives the upper estimate of (3).
Approaching the endpoint farther from \(t\) vertically and using monotone convergence for its logarithmic potential gives equality.

Order auxiliary variables by calls.
Write the enlarged matrix in blocks as
\[
                     \widehat P=\begin{pmatrix} B&C\\ L&D_1\end{pmatrix}.
\]
The lower equations are the call equations.
Here \(D_1\) is triangular with diagonal blocks \(A\), so has full logarithm \(\sum_O N_O d_O\) and is invertible in the [logarithmic ring](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms).
Its Schur complement is \(P(f)=B-CD_1^{-1}L\) by successive substitution.
In particular this complement is bounded, even when some auxiliary solution maps are unbounded.

In the Gram matrix defining \(J_s(\widehat P)\) retain the regularization \(sI\) on the original inputs only.
This gives a lower bound by monotonicity of the trace logarithm, including the limit from positive scalar shifts.
The resulting Gram matrix is that of \(\widehat P\) with rows \([\sqrt s I,0]\) appended.
Apply on the right the lower shear with off-diagonal block \(-D_1^{-1}L\) to this tall matrix.
The Gram logarithm is unchanged by multiplicativity for the two square shear factors, both of full logarithm zero by C2214.
The resulting tall matrix is bounded with rows
\[
                  [P(f),C],\qquad [0,D_1],\qquad [\sqrt s I,0].
\]
In its Gram matrix the first pivot is \(P(f)^*P(f)+sI\).
The Schur complement is
\[
       D_1^*D_1+C^*\big(I-P(f)(P(f)^*P(f)+sI)^{-1}P(f)^*\big)C
                        \ \ge\ D_1^*D_1 .
\]
This proves \(J_s(\widehat P)\ge J_s(P(f))+\sum_O N_O d_O\).
Now apply (1) and (3), proving (4).
Appending rows increases the Gram matrix.
The gain is positive for a nonprojection by faithfulness, since \(-\log\max(t,1-t)>0\) on the open interval.

Finally division by \(\frac12\log s\) as \(s\downarrow0\) gives the nullity comparisons by bounded convergence at fixed size.
For equal nullities subtract the common kernel contribution before passing to the monotone limit off zero.
This proves the remaining statements.

## Current assessment

[Selected decision](#decision-reviewed-correlated-cost)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T03:08 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sharp correlated costs, conditional independent changes, coefficient boundary, all positive regularizations and omission of zero. |
| argument | [Argument](#argument) | Projection costs, preserving the source law, resampling, pointwise potential, sharpness and the extra equations. |
| dependency | [C2214](Yin_C_A2214_v1.md#decision-reviewed-marker-cost) | Circuit linearization, potential of the two-letter marker, logarithmic pivots and basic cost bounds. |
| dependency | [C1905](Yin_C_A1905_v1.md#decision-reviewed-orbit-logarithms) | Stabilizer decomposition, finite-path differentiation, freeness over the base and approximation of the logarithm. |
| dependency | [C1808](Yin_C_A1808_v1.md#decision-reviewed-free-interpolation) | Trace comparison via interpolation in the upper half-plane. |
| dependency | [C468](Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Differentiation for subharmonicity and the Riesz mass bound. |
| dependency | [C508](Yin_C_A0508_v1.md#decision-reviewed-conditional-lamp-rates) | Disk formula comparing two means against the potentials. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | The logarithmic ring for finite tracial algebras and multiplicativity for the square changes to the Gram matrix. |

### Decision reviewed-correlated-cost

| Field | Value |
| --- | --- |
| date | 2026-12-29T03:13 |
| status | proved |
| reason | Independent copies on the spectral projections preserve the joint source law. The local Riesz mass is bounded by the projection trace, giving the sharp means. R2197 verifies the stabilizer argument, the coefficient restriction and the Gram calculation at every positive scale. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sharp correlated costs, conditional independent changes, coefficient boundary, all positive regularizations and omission of zero. |
| argument | [Argument](#argument) | Projection costs, preserving the source law, resampling, pointwise potential, sharpness and the extra equations. |
| dependency | [C2214](Yin_C_A2214_v1.md#decision-reviewed-marker-cost) | Circuit linearization, potential of the two-letter marker, logarithmic pivots and basic cost bounds. |
| dependency | [C1905](Yin_C_A1905_v1.md#decision-reviewed-orbit-logarithms) | Stabilizer decomposition, finite-path differentiation, freeness over the base and approximation of the logarithm. |
| dependency | [C1808](Yin_C_A1808_v1.md#decision-reviewed-free-interpolation) | Trace comparison via interpolation in the upper half-plane. |
| dependency | [C468](Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Differentiation for subharmonicity and the Riesz mass bound. |
| dependency | [C508](Yin_C_A0508_v1.md#decision-reviewed-conditional-lamp-rates) | Disk formula comparing two means against the potentials. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | The logarithmic ring for finite tracial algebras and multiplicativity for the square changes to the Gram matrix. |
| review | [R2197](../audits/reviews/Yin_R_A2197_v1.md#finding) | Independent inspection of (1)–(5), optimality, the coefficient obstruction, the integral realization and six input interfaces. |
