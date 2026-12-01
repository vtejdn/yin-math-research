---
author: Yin
---

# No finite scalar row elimination at the four-cycle Schur core

This fixed account continues the denominator question in [L_A0081 v1](Yin_L_A0081_v1.md), retaining that earlier argument at its original scope.
It records the failure of one selected elimination procedure for [A0001](../tasks/Yin_T_A0001_v1.md#contract), not a new exclusion of noninteger rank.
The finding was developed on 2026-12-01T18:32 and independently inspected in [R_A0258](../audits/reviews/Yin_R_A0258_v1.md#no-finite-scalar-row-elimination-at-the-surviving-core).

## Scope and conclusion

Retain torsion-freeness, scalar regular injectivity, and a surviving noninteger-rank four-cycle core from [C266 v3](../claims/Yin_C_A0266_v3.md#statement).
In the normalized two-square core \(C=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)\), the necessary free-face conditions imply
\[
 \mathbb CG\,a\cap\mathbb CG\,c=0,
 \qquad \mathbb CG\,b\cap\mathbb CG\,d=0.
\]
Therefore no nonzero finite group-ring row combination of the two residual equations eliminates either variable.
The proof permits arbitrary additional mixed group relations and tracks the difference between cyclic face intersection and the common loop intersection of two complete pencils.
It does not rule out other ways of extracting a relation, and does not transfer an original anchor's subgroup support through an arbitrary rank reduction.
The required nonzero common left multiplier is absent in this residual case, so searching for one by the same procedure should stop.

## Argument

### Preparation and scope

The common loop subgroup of the two complete affine pencils in [C_A0359](../claims/Yin_C_A0359_v1.md#statement) and the intersection of two free row-face subgroups inside a single nine-monomial matrix in [C_A0277 v6](../claims/Yin_C_A0277_v6.md#statement) are distinct pieces of data.
The short test must track which one is actually cyclic.
Existing special cases will be reused rather than counted as new exclusions.

### Elimination under inspection

Write \(R=\mathbb CG\), and retain regular injectivity of every nonzero scalar in \(R\).
The tree operations in [C_A0266 v3](../claims/Yin_C_A0266_v3.md#reducing-the-branch-vertices) remove leaf pivots and propagate each binary variable by a scalar group monomial.
The only surviving three-row, four-cycle term graph has nine monomial entries.
The row and column monomial gauges put it in the form
\[
 H=\begin{pmatrix}1&1&1\\1&\alpha u&\beta v\\1&\gamma w&\delta z\end{pmatrix},
 \qquad \alpha,\beta,\gamma,\delta\in\mathbb C^\times,
 \quad u,v,w,z\in G.
\]
The first equation gives \(x_1=-x_2-x_3\), leaving
\[
 C\binom{x_2}{x_3}=0,\qquad
 C=\begin{pmatrix}a&b\\c&d\end{pmatrix}
  =\begin{pmatrix}\alpha u-1&\beta v-1\\
                  \gamma w-1&\delta z-1\end{pmatrix}.          \tag{1}
\]
All four entries are nonzero for a noninteger-rank candidate.
They are therefore affiliated units under the retained scalar hypothesis.
Every preceding elimination uses monomial or constant pivots; this is the first surviving mixed inverse step.

### The free-face condition forbids a finite scalar row elimination

The [six free-face tests](../claims/Yin_C_A0273_v1.md#the-two-row-and-two-column-subgroups) imply that each pair of fundamental labels on a two-row or two-column face freely generates its subgroup whenever \(H\) has noninteger rank.
For the first and second columns of the normalized \(H\), those labels are \(u,w\).
For its first and third columns, they are \(v,z\).
Consequently
\[
       \langle u,w\rangle\cong F_2,\qquad
       \langle v,z\rangle\cong F_2.                          \tag{2}
\]
The arbitrary nonzero complex weights in (1) do not change these label statements.

For any free pair \(s,t\in G\) and any \(\lambda,\mu\in\mathbb C^\times\),
\[
 R(\lambda s-1)\cap R(\mu t-1)=\{0\},
\]
and more strongly
\[
 f(\lambda s-1)+g(\mu t-1)=0,\quad f,g\in R
       \quad\Longrightarrow\quad f=g=0.                    \tag{3}
\]
Here is a direct proof in the actual ambient group, without a free amalgam assumption.
Put \(K=\langle s,t\rangle\) and decompose \(f,g\) over left cosets \(rK\).
Right multiplication by either denominator preserves each of these cosets, so the equation reduces to finitely many equations in \(\mathbb CK\).
Regard a coefficient of \(f\) at \(k\) as the weight on the oriented Cayley-tree edge \(k\to ks\), with endpoint coefficients \(-1,\lambda\).
Regard a coefficient of \(g\) similarly on \(k\to kt\), with weights \(-1,\mu\).
A nonzero finite edge chain has a leaf in one of its finite forest components.
Exactly one occupied edge meets that leaf, and both endpoint weights of that edge are nonzero, so its vertex coefficient cannot vanish.
This contradicts the equation.
Thus every edge coefficient vanishes, proving (3).
This is the free-pair counterpart to the [common-multiple construction for a nonfree pair](../claims/Yin_C_A0166_v2.md#a-group-relation-gives-two-binomials-a-common-left-multiple).

Applying (3) to (2) gives
\[
 Ra\cap Rc=\{0\},\qquad Rb\cap Rd=\{0\}.                    \tag{4}
\]
In particular, for a group-ring row combination of the two equations in (1),
\[
 (f,g)C=(fa+gc,\ fb+gd),
\]
vanishing of either output coordinate forces \(f=g=0\).
The group-ring row module generated by the two rows of \(C\) therefore has zero intersection with either nonzero coordinate axis.
Any finite procedure using only group-ring linear combinations of these two equations, including introduction and subsequent elimination of redundant linear equations, remains in that row module.
It cannot produce a nonzero scalar equation in just \(x_2\) or just \(x_3\).

The obstruction is forced by the necessary free-face conditions of every surviving noninteger candidate.
It is not a failure confined to one inconvenient example, a numerical coefficient choice, or the absence of a general Ore theorem.
It concerns this specific finite row-elimination method, not every possible deduction from the full system.

### The exact step reached by affiliated elimination

Over the affiliated algebra the legitimate Schur step is
\[
 x_2=-a^{-1}b\,x_3,\qquad
 Sx_3=0,\qquad S=d-ca^{-1}b.                                \tag{5}
\]
These are affiliated module equalities, with regular kernels interpreted by their closed range modules.
The rank of \(C\) is \(1+\operatorname{rk}_G S\), and its kernel dimension equals that of \(S\).
At nullity one half the right-coordinate image has the same half trace as \(p_{\ker S}\).

The tempting replacement of (5) by a group-ring scalar would choose \(f,g\in R\) satisfying \(fa=gc\), and then use \((fb-gd)x_3=0\).
Equation (4) makes that choice impossible unless both multipliers vanish.
Permuting the two rows or two residual coordinates does not repair it: the other column has the same obstruction, and scalar weights remain nonzero.
Thus the tree elimination stops at \(a^{-1}\), exactly where a finite common-left-multiple step would be required.
Further affiliated elimination may be legitimate, but it no longer gives a finite group-ring relation by this argument.

There is a corresponding absence of group-ring kernel columns.
For a noninteger candidate the row-face condition makes \(\langle u,v\rangle\) free, and the adjoint of (3) gives
\[
              ar+bs=0,\quad r,s\in R
                  \quad\Longrightarrow\quad r=s=0.
\]
So finite group-ring vectors cannot parametrize the residual kernel either.
This assertion does not say that the regular kernel is zero; that distinction is precisely the surviving obstruction.

### Why a cyclic intersection does not remove this obstruction

Suppose in addition that the two row-face groups \(A=\langle u,v\rangle\) and \(B=\langle w,z\rangle\) have infinite cyclic intersection.
Relations involving the other labels do not alter the Cayley tree of the embedded subgroup \(\langle u,w\rangle\) in (2).
The ambient-coset proof of (3) already allows arbitrary coefficients from all of \(R\), including these other labels.
Thus cyclic row-face intersection does not produce a common left multiple in (4).
This conclusion permits arbitrary additional mixed relations in \(G\).

If the cyclic group is instead the common loop intersection of the two complete affine pencils in C_A0359, the same statement applies to the row-elimination attempt on any surviving four-cycle core.
However its projection-support assertion must be tracked separately.
C_A0266 v3 proves a rank reduction, not that an original distinguished scalar support projection becomes \(p_{\ker S}\) while keeping the same subgroup support.
The binary propagation stages express each retained variable by a monomial multiple of a root variable, so at those stages a coordinate-image support is changed by the corresponding group conjugation.
The final constant pivot expresses the first coordinate as \(-x_2-x_3\), whose image support is not in general the support of either summand.
One must retain that exact coordinate map for any distinguished coordinate at this position.
Passing to the adjoint, when used in the graph reduction, likewise changes which kernel and coordinate-image problem is being followed.
Without that tracking, a cyclic-support hypothesis on the original anchor cannot be assigned to an arbitrary Schur kernel projection.

Even when the desired scalar projection is separately known to lie in the cyclic subgroup algebra, (4) remains an obstruction to deriving its relation by finite row combinations.
A relation \(qp=r\), with nonzero \(q\in R\) and \(r\in R\), would indeed force \(p\) to be a rational function on the cyclic subgroup after slicing by cosets.
No such relation has been obtained from (1), and the row-module calculation does not assert that every other way of obtaining one is impossible.

### Previously covered cyclic cases

For the row-face intersection, [C_A0277 v6](../claims/Yin_C_A0277_v6.md#statement) already excludes half nullity when the combined cyclic tree distance is at least fourteen and all four moduli are one, with its stated small-modulus neighborhood.
Its exact phase test also covers certain shorter generators, depending on endpoint colors and the actual restricted characters.
[C_A0277 v7](../claims/Yin_C_A0277_v7.md#statement) covers one balanced face with sufficiently small weighted intersection mass; a cyclic generator of distance at least twenty-two in that face suffices even for arbitrary nonzero moduli in the other.
These are retained exclusions, not new outcomes of the present test.

Short cyclic intersections and coefficient patterns outside those hypotheses remain possible inputs to that broader problem.
The present calculation applies to their surviving free faces but does not produce a new exclusion there.
It also does not supply an explicit ambient group and complete pair of pencils realizing a half kernel in this residual range.

The [four-site no-clearing example](../claims/Yin_C_A0353_v1.md#a-mixed-pencil-with-no-two-sided-group-ring-denominator) already shows that a general Schur scalar can resist even two-sided multiplication by nonzero group-ring elements while being an affiliated unit.
That example is not asserted to be the four-binomial core (1).
The stronger conclusion specific to this short test is the exact vanishing of the two row-module intersections (4), obtained from the free-face necessity of the core itself.

### Outcome and allocation consequence

The proposed finite tree-to-scalar elimination does not yield the desired one-sided group-ring relation.
Its first missing operation is not an unexamined common multiple that should be searched for: in every surviving four-cycle candidate, the required nonzero common left multiple does not exist.
The cyclic-intersection assumptions do not repair that operation.
An alternate proof would need to use the second full pencil or another structure not reduced to finite row combinations of the core, while preserving the original coordinate map.
This short test gives no new mechanism for that further step.
Do not continue searching for finite clearing multipliers for (5) under the same free-face hypotheses.

The conclusion is a limitation of this proposed mechanism under its actual scalar-injectivity and four-cycle hypotheses.
It is not a counterexample to A0001, a proof of the general subgroup-descent assertion, or a proof that every rational-realization approach fails.
The [independent whole-argument finding](../audits/reviews/Yin_R_A0258_v1.md#no-finite-scalar-row-elimination-at-the-surviving-core) verifies this obstruction and its scope, without certifying a new fractional-rank exclusion or the comparison theorems beyond their stated use.
