---
author: Yin
---
# A logarithmic obstruction to similarity detected by coincident growth subspaces

Consider an upper triangular extension of two unitaries scaled to different radii.
Using a free shift, the integral of a positive logarithm decides whether the extension is similar through an arbitrary affiliated unit to any logarithmically integrable operator.
In the divergent case the inner and outer growth spaces agree throughout the gap between the radii.
In a family, the maximal limiting mass of this coincidence measures the escaping logarithmic integral.

I obtained the criterion on 23 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It uses [C1342](Yin_C_A1342_v1.md#statement) for the size of the free sums and [C1506](Yin_C_A1506_v1.md#statement) for the effect of an unbounded change of basis.
It applies to the torsion-free question without deciding whether divergence occurs on that class.

## Statement

### A single extension

Let \(A\) be a positive bounded injective operator in a von Neumann algebra with a faithful normal tracial state \(\tau\).
Put \(X=A^{-1}\).
Use a unitary \(U\) such that \(U^j X U^{-j}\), \(j\ge0\), are free copies, for instance a free Haar letter adjoined by free product.
For \(a>0\) put \(\lambda=e^{-a}\), fix any \(\lambda<r<1\), and set
\[
  T=\begin{pmatrix}\lambda U&XU\\0&U\end{pmatrix},\qquad
  e=\begin{pmatrix}I&0\\0&0\end{pmatrix},\qquad
  f=f_T(r).
\]
Here \(e_T(r),f_T(r)\) are the projections onto the spaces \(E,F\) of [C1506 (1)](Yin_C_A1506_v1.md#statement).
Always \(e_T(r)=e\).
The following conditions are equivalent.

1. \(\tau\log^- A<\infty\), where \(\log^- t=\max(0,-\log t)\).
2. \(T\) is similar by an affiliated unit to \(\operatorname{diag}(\lambda U,U)\).
3. Even allowing a larger finite tracial algebra extending the normalized matrix trace, \(T\) is similar by an affiliated unit to some \(S\) with integrable positive logarithm of \(|S|\).
4. \(e\ne f\).
5. \(e\wedge f=0\) and \(e\vee f=I\).
6. The powers \(T_n\) are bounded in measure, meaning their singular laws are uniformly tight.

In the finite case \(f\) projects onto the graph \(\{(Yw,w):w\in\operatorname{dom}Y\}\) of the positive affiliated solution of \(Y-\lambda UYU^*=X\).
In the infinite case \(e=f\) for the whole interval \(\lambda<r<1\).
In particular no logarithmically integrable operator in a finite tracial enlargement can have this divergent \(T\) as an invariant restriction or complementary compression up to affiliated similarity in the corner with its normalized trace.

### Uniform bounds

Use a nonempty family of such \(A\) with a common norm bound, allowing the algebra to vary.
Write \(\tau_2\) for the normalized two by two matrix trace induced by \(\tau\).
Define
\[
 \Delta=\lim_{s\to\infty}\sup_A\tau(\log^- A-s)_+,\qquad
 \delta_a=\min(1,\Delta/a).
\]
At each fixed \(a\),
\[
 \begin{split}
 \lim_{R\to\infty}\sup_{A,n\ge1}
       \tau_2\mathbf1_{(R,\infty)}(|T_n|)
   &=\tfrac12\delta_a,\\
 \max_{\text{tracial ultraproducts}}\tau_{2,\omega}
        \big((e)_\omega\wedge(f)_\omega\big)
   &=\tfrac12\delta_a .                                               \tag{1}
 \end{split}
\]
The maximum uses arbitrary sequences of family members and a free ultrafilter on the positive integers.
Only the bounded projections are needed in the second line.
The meet is taken **after** passage to the ultraproduct.

Consequently
\[
       \sup_A\tau\log^- A<\infty
        \quad\Longleftrightarrow\quad
       \inf_A\|e-f\|>0\ \text{for some }a>0 .                         \tag{2}
\]
One may require \(\lambda\) to be the reciprocal of a power of two.
If the integrals are unbounded then \(\inf_A\|e-f\|=0\) for every \(a>0\).
Uniform integrability of \(\log^- A\) is equivalent to uniform tightness of all the powers over the whole family for one \(a>0\).

### Group matrices

For rectangular integral group matrices \(B\) of size \(k\)-by-\(m\) with bounded coefficient sums at fixed size, choose an order \(d\ge m\) that is a power of four.
Put \(C=B\oplus I_{d-m}\) and
\[
           A=C^*C+\pi_{\ker C},\qquad \tau=\mathrm t/d ,
\]
where \(\mathrm t\) is the group trace summed on the diagonal.
Use the one dyadic unitary \(U\) of [C1343](Yin_C_A1343_v1.md#one-free-haar-unitary-in-a-matrix-algebra) on two extra free letters, and take \(\lambda\) dyadic.
Then \(T\) is a matrix over the rational regular closure on \(G*F_2\), and for injective \(B\) it is a matrix over the rational division closure there.
The six conditions above are equivalent to \(\mathcal P_G(B)>-\infty\), with zero singular values omitted.
Equation (2) tests the uniform lower bound for \(\mathcal P_G(B)\).
The construction preserves torsion-freeness and finite presentation when present.

In particular on a finitely presented group there is a two by two matrix over the rational division closure with both diagonal entries scalar multiples of the same group unitary and no affiliated similarity to any logarithmically integrable operator, even in a finite tracial enlargement.
If [A0004](../tasks/Yin_T_A0004_v2.md#contract) fails, there is such an obstruction over a finitely presented torsion-free group allowing matrix blocks and a common matrix unitary.

## Argument

### What the two growth tests see

With \(Y_n=\sum_{j=0}^{n-1}\lambda^j U^j X U^{-j}\), direct multiplication in the affiliated algebra gives
\[
       T_n=\begin{pmatrix}\lambda^n&Y_n\\0&I\end{pmatrix}
                                  \operatorname{diag}(U^n,U^n).       \tag{3}
\]
As closed operators the right side acts on all \((v,w)\) with \(U^nw\in\operatorname{dom}Y_n\).
Indeed the displayed action is closed by closedness of \(Y_n\), and it is exactly the block operator given by adding the bounded diagonal to the closed off-diagonal part.
One can use these closed powers in both growth tests by [C1506](Yin_C_A1506_v1.md#cores-and-spectral-tests).
The first coordinate space lies in \(E(T,r)\) by the factor \(\lambda^n\).
The second coordinate of an output has the norm of the second input and must tend to zero in this test, so \(e_T(r)=e\).

Write \(H_n=Y_n^{-1}\).
By [C1342](Yin_C_A1342_v1.md#one-operator) these positive operators decrease to \(H\) strongly and are bounded by \(A\).
For finite integral \(H\) is injective, \(Y_n\to H^{-1}=Y\) in measure and \(Y-\lambda UYU^*=X\).
Thus the shear \(P\) with rows \((I,Y),(0,I)\) satisfies
\[
                   T P=P\operatorname{diag}(\lambda U,U).
\]
For the diagonal operator the second growth projection is the second coordinate, since \(\lambda^n\) times any allowed input norm tends to zero and the unitary block reaches every vector at bounded cost.
Apply [C1506 (2)](Yin_C_A1506_v1.md#statement) to both \(P\) and \(P^{-1}\).
This gives \(f\) as the final support of the column \((Y,I)^{\mathsf t}\), the graph projection asserted above.
Its meet with \(e\) is zero, and its join with \(e\) is the identity by density of \(\operatorname{dom}Y\).
The powers are bounded in measure by (3), since \(Y_n\) converges in measure and the other factors are bounded.

For infinite integral C1342 gives \(\|H_n\|\to0\).
Suppose \((v_n,w_n)\) are inputs in the second growth test with outputs converging to \((v,w)\).
Then \(\|\lambda^n U^n v_n\|\to0\), so \(Y_n U^n w_n\to v\).
Multiplication by \(H_n\) gives \(U^n w_n\to0\), forcing \(w=0\).
Every \((v,0)\) occurs by taking inputs \((0,U^{-n}H_nv)\), whose norms are bounded.
Thus \(e=f\).
The powers fail tightness since \(Y_n\) tends uniformly to infinity from below and the diagonal term in (3) has norm at most one.

This equality of growth projections persists in any allowed enlargement.
Indeed the matrix units identify the enlargement with two by two matrices over the first corner, with its normalized trace extending the original one.
Formula (3) and the norm bound on \(H_n\) still apply there.
If \(T\) were similar to a logarithmically integrable \(S\), choose any radius in the gap at which the Brown measure of \(S\) gives the circle zero mass.
Such a radius exists since only countably many circles have positive mass.
By [C1506 (3)](Yin_C_A1506_v1.md#statement) and [C1505 (2)](Yin_C_A1505_v1.md#statement) the two growth projections for \(S\) at that radius have zero meet and full join.
An invertible affiliated intertwiner and its inverse transport the corresponding right modules onto one another by (2) of C1506, which rules out coincidence.
A corner compression of a logarithmically integrable operator is still logarithmically integrable by the ring property, proving the further exclusion.
These arguments establish all six equivalences.

### Escaping mass

For the first line of (1) compare (3) to its off-diagonal part by the norm-one perturbation bound on singular values.
The latter part has half its singular law at zero and the other half distributed as \(Y_n\).
The tail above \(R\) for \(Y_n\) is the mass below \(1/R\) for \(H_n\).
Strict and closed tail conventions give identical limiting suprema by changing the threshold by a factor of two.
Thus the first line follows from [C1342 (2)](Yin_C_A1342_v1.md#family-and-weights).

In both cases the second space is \(\{(v,Hv):v\in\mathcal H\}\), where \(\mathcal H\) is the Hilbert space of \(A\).
With \(q=I-e\), the graph projection formula gives
\[
 q f q\big|_q=H^2(I+H^2)^{-1},\qquad
 (e-f)^2=\operatorname{diag}\big(H^2(I+H^2)^{-1},H^2(I+H^2)^{-1}\big).
                                                                    \tag{4}
\]
Indeed normalize the column \((I,H)^{\mathsf t}\) on the right by \((I+H^2)^{-1/2}\).
This also gives \(\tau_2(f)=\tau_2(e)=1/2\).
In a [tracial ultraproduct](../audits/literature/AP18/readme.md#tracial-ultraproducts), (4) holds for the bounded representatives since \(H\) is uniformly bounded and the formula uses continuous functional calculus on a common compact interval.
The meet of the two projections has trace equal to that of \(q\wedge(1-f)\) there by the dimension formula.
This latter projection is the kernel of \(qfq\) inside \(q\), with trace half the normalized zero mass of \((H)_\omega\).

The limiting supremum of the small tails of \(H\) equals that for the \(H_n\).
In one direction use \(H\le H_n\) and spectral comparison.
In the other use weak convergence of the laws \(H_n\to H\) for each family member and a slightly larger open threshold.
Thus
\[
                       \lim_{\epsilon\downarrow0}\sup_A
                \tau\mathbf1_{[0,\epsilon]}(H)=\delta_a .
\]
This is the maximum zero mass of an ultraproduct law.
For the upper bound integrate continuous cutoffs equal to one at zero and vanishing above \(\epsilon\), then decrease \(\epsilon\).
For attainment choose family members approaching the suprema to within \(1/j\) at thresholds \(1/j\).
Each continuous cutoff equal to one near zero then has ultralimit integral at least \(\delta_a\), so shrinking those neighborhoods gives the lower bound.
This proves the second line of (1).

If \(\Delta<a\), [C1342 (3)](Yin_C_A1342_v1.md#family-and-weights) gives a positive uniform lower bound for \(\tau H_n\), hence for \(\tau H\) and \(\|H\|\).
If \(\Delta>a\), it gives \(\inf_{A,n}\|H_n\|=0\), hence \(\inf_A\|H\|=0\).
Now use (4) and take \(a\) arbitrarily large in multiples of \(\log 2\).
This gives (2) since \(\Delta<\infty\) is equivalent to bounded integrals, whereas \(\Delta=0\) is equivalent to uniform integrability.
The first line of (1) proves the stated uniform tightness criterion.

### Algebraic realization

The construction and the rational regular closure assertion follow from [C1343](Yin_C_A1343_v1.md#one-free-haar-unitary-in-a-matrix-algebra), including the scalar freeness in the matrix amplification.
If \(B\) is injective, \(A=C^*C\) is a positive affiliated unit over the rational group ring.
Its inverse has entries in the scalar division closure by successive scalar Schur complements.
Indeed the first diagonal entry is positive injective by compression, so is invertible in the affiliated algebra.
Eliminating by the corresponding shear and its adjoint gives a positive Schur complement which is again an affiliated unit.
Repeat in the remaining corner, with every pivot and its inverse in the division closure by induction.

We have \(d\tau\log A=2\mathcal P_G(B)\) by filling the kernel with ones.
The positive logarithm is uniformly bounded at fixed size and bounded coefficient cost.
Thus the individual and uniform conclusions apply, and a free product with \(F_2\) preserves the two stated group conditions by normal form and the free product presentation.
For the unrestricted example take \(B\) from [C1114](Yin_C_A1114_v1.md#statement) with \(d=1\), when the mixing unitary is a group letter up to group conjugacy.
For the conditional torsion-free example use [C1396](Yin_C_A1396_v1.md#statement) at central order one.
In each case \(B\) is injective with infinite negative logarithmic integral.

## Current assessment

[Selected decision](#decision-reviewed-growth-obstruction)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T23:58 |
| status | open |
| reason | The equivalences, joint limits and group-ring realization await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Similarity and growth space criteria for a logarithmic integral, quantitative limiting coincidence for families and the rational group realization. |
| argument | [Argument](#argument) | Compute the closed powers, use the free sums and covariance of growth spaces, then evaluate the meets through the bounded graph parameter. |
| dependency | [C1342](Yin_C_A1342_v1.md#decision-reviewed-free-geometric-sums) | Free sums, inverse limit, uniform lower bounds and escaping logarithmic mass. |
| dependency | [C1343](Yin_C_A1343_v1.md#decision-reviewed-integer-columns) | The scalar free Haar unitary in a matrix amplification and the regular closure realization. |
| dependency | [C1505](Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Brown lattice laws. |
| dependency | [C1506](Yin_C_A1506_v1.md#decision-initial) | Closed powers, covariance under arbitrary affiliated similarity and identification of the growth spaces. |
| dependency | [AP18](../audits/literature/AP18/readme.md#tracial-ultraproducts) | Bounded representatives, normalized trace and continuous calculus in tracial ultraproducts. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Unconditional divergent injective scalar on a finitely presented group. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Conditional injective divergent integral matrix on a finitely presented torsion-free group. |

### Decision reviewed-growth-obstruction

| Field | Value |
| --- | --- |
| date | 2026-12-24T00:01 |
| status | proved |
| reason | I accept the proof with C1506 now checked separately. The shared growth subspace survives every allowed enlargement, and the graph parameter recovers the family losses including the order of the meet and the limit. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Similarity and growth space criteria for a logarithmic integral, quantitative limiting coincidence for families and the rational group realization. |
| argument | [Argument](#argument) | Compute the closed powers, use the free sums and covariance of growth spaces, then evaluate the meets through the bounded graph parameter. |
| dependency | [C1342](Yin_C_A1342_v1.md#decision-reviewed-free-geometric-sums) | Free sums, inverse limit, uniform lower bounds and escaping logarithmic mass. |
| dependency | [C1343](Yin_C_A1343_v1.md#decision-reviewed-integer-columns) | The scalar free Haar unitary in a matrix amplification and the regular closure realization. |
| dependency | [C1505](Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Brown lattice laws. |
| dependency | [C1506](Yin_C_A1506_v1.md#decision-reviewed-power-spaces) | Closed powers, covariance under arbitrary affiliated similarity and identification of the growth spaces. |
| dependency | [AP18](../audits/literature/AP18/readme.md#tracial-ultraproducts) | Bounded representatives, normalized trace and continuous calculus in tracial ultraproducts. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Unconditional divergent injective scalar on a finitely presented group. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Conditional injective divergent integral matrix on a finitely presented torsion-free group. |
| review | [R1466](../audits/reviews/Yin_R_A1466_v1.md#finding) | Independent review of the extension, all similarity and growth conditions, ultraproduct mass, uniform lower bound and group examples. |
