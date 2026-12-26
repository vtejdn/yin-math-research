---
author: Yin
---

# Moving positive factors in a three-term product to the pairwise intersections

Let three affiliated units multiply to the identity.
Suppose each belongs to one of three tracial subalgebras, with conditional expectation from each algebra to either other one taking values in their intersection.
Then there are positive changes of coordinates at the three intermediate spaces making **all three factors unitary**.
Each change belongs to the intersection of just the two incident algebras.
No logarithmic moment, boundedness or equality of the three intersections is needed.

I obtained the result on 26 December 2026 UTC for Yin's [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
The [relative resolvent of C872](Yin_C_A0872_v1.md#center-of-a-family-of-positive-affiliated-units) and the [conditional normalization of C1302](Yin_C_A1302_v1.md#statement) have different averaging operations and different right sides.
Here I impose an exact constant conditional expectation.
A spectral comparison gives uniqueness by testing only the spectral projections of the change between two solutions.
The resulting identity for the two periods of [C1922](Yin_C_A1922_v1.md#two-equations-and-their-spectral-cost) holds over a subgroup intersection.
For an injective group-ring numerator, centrality of even one of the two neighboring intersections in the supporting subgroup precludes these periods.

## Statement

### Conditional normalization

Use a von Neumann algebra \(M\) with faithful normal tracial state \(\tau\), writing \(U_M=L^0(M)\) for its affiliated algebra.
For a unital von Neumann subalgebra \(N\) let \(E_N\) be the trace-preserving conditional expectation.
Write \(f(t)=t/(1+t)\) for \(t\ge0\), with spectral evaluation for operators.
For every positive unit \(P\) of \(U_M\) there is a **unique** positive unit \(D=m_N(P)\) of \(U_N\) such that
\[
                E_N f(D^{-1/2} P D^{-1/2})=\tfrac12 I .                 \tag{1}
\]
The expectation is always applied to a bounded operator.
For \(h\in U_N^\times\) we have
\[
        m_N(hPh^*)=h\,m_N(P)\,h^*,\qquad m_N(P^{-1})=m_N(P)^{-1}.
\]
The operation preserves order and for \(L>0\), \(\epsilon=1,-1\), it satisfies
\[
       \tau\mathbf1_{(4L,\infty)}(D^\epsilon)
          \le4\tau\mathbf1_{(L,\infty)}(P^\epsilon).                      \tag{2}
\]
If \(P\) belongs to \(U_B\) for a unital von Neumann subalgebra \(B\) with \(E_N(B)\subset N\cap B\), then
\[
                             m_N(P)=m_{N\cap B}(P).
\]

### Three factors

Take three unital von Neumann subalgebras \(M_i\subseteq M\), indexed by \(\mathbb Z/3\).
Suppose \(E_{M_i}(M_j)\subset M_i\cap M_j\) for \(i\ne j\).
Write \(N_i=M_{i-1}\cap M_i\).
For \(Y_i\in U_{M_i}^\times\) suppose \(Y_2Y_1Y_0=I\).
Then there are positive units \(P_i\in U_{N_i}\) such that
\[
                 Y_i P_i Y_i^*=P_{i+1}\qquad (i\bmod 3).                 \tag{3}
\]
In particular \(P_{i+1}^{-1/2}Y_i P_i^{1/2}\) are unitaries in the respective \(M_i\), with the same product.
If a trace-preserving automorphism \(\beta\) with \(\beta^3=\mathrm{id}\) cycles the three algebras and factors, the \(P_i\) can be taken to satisfy \(P_{i+1}=\beta(P_i)\).
The assertions include matrix algebras with normalized matrix trace.

### The periodic equations

Let \(\Gamma\) be a discrete group with automorphisms \(\alpha^2=\beta^3=\mathrm{id}\), acting on its regular algebra by the corresponding permutations of the group basis.
For \(H\le\Gamma\) use the notation \(U(H)=L^0(\mathcal N(H))\) and set
\[
             J=H\cap\beta^2(H),\qquad \beta J=H\cap\beta(H).
\]
No invariance of \(H\) under \(\alpha\) is required.
Suppose \(X\in U(H)^\times\) satisfies
\[
                   \alpha(X)=X^{-1},\qquad \beta^2(X)\beta(X)X=8 .       \tag{4}
\]
Then there is a positive unit \(P\in U(J)\) with
\[
                              X P X^*=4\beta(P).                       \tag{5}
\]
At least one of the positive and negative logarithmic integrals of \(P\) diverges.
In particular \(J\) cannot be finite.

For a scalar \(u\in\mathbb C\Gamma\) acting injectively, if \(X=\alpha(u)^{-1}u\), then
\[
                         u P u^*=4\alpha(u)\beta(P)\alpha(u)^*.          \tag{6}
\]
In this case **neither** \(XX^*\) **nor** \(X^*X\) can be affiliated to a locally indicable subgroup algebra.
Consequently if \(\Gamma\) is torsion-free, neither \(J\) nor \(\beta J\) can be central in \(H\).
Here central means contained in \(Z(H)\).
These are necessary conditions for (4).
Equation (5) alone leaves a unitary product to check in (3).

## Argument

### A comparison on a spectral subspace

Use the [affiliated operations and spectral calculus](../audits/literature/AP18/readme.md#central-spectral-variables) and the [tracial conditional expectation](../audits/literature/AP18/readme.md#expectation-as-orthogonal-projection).
All products are in the affiliated algebra.
For positive units \(S,P\) of \(U_M\), put \(e=\mathbf1_{(r,\infty)}(S)\) with \(r>0\).
Then
\[
                    \tau(e f(SPS))\ \ge\ \tau(e f(r^2 P)).            \tag{7}
\]
For \(e=\mathbf1_{(0,r)}(S)\) the inequality reverses.

Indeed set \(V=S P^{1/2}\), \(A=V^*eV\) and \(B=V^*(I-e)V\).
Then \(f(SPS)=V(I+V^*V)^{-1}V^*\), by polar decomposition, and
\[
      \tau(e f(SPS))
        =\tau\big(A^{1/2}(I+A+B)^{-1} A^{1/2}\big).
\]
For this equality compare \(WW^*\) and \(W^*W\) for the contraction \(W=eV(I+A+B)^{-1/2}\), then use the same trace identity for \(A^{1/2}(I+A+B)^{-1/2}\).
The right side decreases as \(B\) increases.
Indeed inversion reverses positive unit order, by conjugating a comparison by the inverse square root of the smaller unit and applying scalar spectral inversion above one.
The displayed trace is also
\[
              1-\tau\big((I+B)^{1/2}(I+A+B)^{-1}(I+B)^{1/2}\big)
\]
by adding the two contributions after placing \(A,I+B\) between the inverse square roots.
Thus it increases as \(A\) increases.
Here monotonicity allows equality.
Relative to the choice \(S=rI\) with the same projection \(e\), \(A=P^{1/2} eS^2 P^{1/2}\) increases and \(B=P^{1/2}(I-e) S^2 P^{1/2}\) decreases for the upper cut.
The changes reverse on the lower cut.
This proves (7).

### Covariance, uniqueness and the tail bound

If \(D\) solves (1) for \(P\), then \(h D h^*\) solves it for \(h P h^*\).
The relative operators are conjugate by the unitary
\[
                        (hDh^*)^{-1/2}hD^{1/2}
\]
in \(N\), so use bimodularity of the expectation.
Inverting \(P,D\) inverts the relative operator, replacing \(f\) by \(1-f\).
These calculations are as in the [covariance argument of C872](Yin_C_A0872_v1.md#tail-control-and-covariance).

Given two solutions, congruence by the inverse square root of the first gives two solutions \(I,S^{-2}\) for the transformed \(P\), which we again call \(P\).
For \(r>1\) and \(e=\mathbf1_{(r,\infty)}(S)\in N\), (7) gives
\[
         \tfrac12\tau(e)=\tau(e f(SPS))\ge\tau(e f(r^2P))
                                          \ge\tau(e f(P))=\tfrac12\tau(e).
\]
Since \(f(r^2P)-f(P)\) is positive with zero kernel, equality forces \(e=0\).
The lower cut for \(r<1\) gives the other bound, so \(S=I\).
This also proves the two covariance formulas whenever a solution exists.

For \(e=\mathbf1_{(4L,\infty)}(D)\), \(S=D^{-1/2}\), use the lower cut of (7) at \((4L)^{-1/2}\).
Then
\[
                 \tfrac12\tau(e)\le\tau(e f(P/(4L)))
                      \le\tfrac14\tau(e)+\tau\mathbf1_{(L,\infty)}(P)
\]
by scalar spectral comparison.
This proves (2), also for inverses by covariance.

### Construction with no moment assumption

We adapt the [bounded iteration of C872](Yin_C_A0872_v1.md#bounded-intervals) and the [conditional iteration of C1302](Yin_C_A1302_v1.md#bounded-positive-inputs).
For a finite family in a bounded positive interval the scalar-weighted average version of the relative resolvent equation is the generalized Karcher equation at parameter one half of [Pálfia](../audits/literature/Pal16/readme.md#yin), as noted in C872.
Here the equation uses a conditional expectation and the proof is direct.

First let \(aI\le P\le bI\), \(0<a\le b<\infty\).
On this same interval in \(N\), (1) is equivalent by bimodularity to
\[
                          D=\big(2E_N (D+P)^{-1}\big)^{-1}.            \tag{8}
\]
The right side maps the interval into itself and preserves order in both variables by positivity and the two inversions.
Iteration from \(aI\) increases to a bounded limit in the strong topology and in trace square norm by normality and the common bound.
The resolvent identity gives continuity of both inversions in trace square norm under the separate lower bounds, and \(E_N\) is contractive there.
This proves (8) at the limit.
Taking a common interval for two ordered inputs shows order preservation by uniqueness.

For an arbitrary positive affiliated unit \(P\), take
\[
        P_{a,b}=aI+bP(bI+P)^{-1},\qquad 0<a\le1,\quad b\ge1.
\]
These bounded, boundedly invertible inputs increase in \(a,b\) and in the operator \(P\).
For the last assertion use \(bI-b^2(bI+P)^{-1}\) for the second summand.
They are between \(f(P)\) and \(I+P\), so their upper tails and those of their inverses vanish uniformly at infinity.
By (2) the same holds for the solutions \(D_{a,b}\).
Pass first along positive integers \(b\to\infty\), then along reciprocals of positive integers \(a\downarrow0\).
The positive contractions \(f(D_{a,b})\) have monotone limits at each step by inverse order and the monotonicity on bounded intervals.
Both limits are strong and in trace square norm.
There is no spectral mass at either endpoint \(0,1\) for the limits.
Indeed the uniform bounds for \(D_{a,b}\) and their inverses give arbitrarily small uniform mass in open relative neighborhoods of those endpoints.
The same estimates pass twice to the limits by approximating the open-set indicators from below by continuous functions on \([0,1]\), using polynomial approximation and the trace square convergence.

If \(F\) denotes either limiting contraction, \(D=F(I-F)^{-1}\) therefore defines a positive affiliated unit over \(N\).
The corresponding solutions converge to it in measure in each passage.
We use the [finite tracial measure topology](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) and [the functional calculus and continuity of inversion used in C872](Yin_C_A0872_v1.md#tail-control-and-covariance).
Explicitly, \(F_j(I-F_j)^{-1}\to F(I-F)^{-1}\) in measure by inversion at a unit and multiplication.
The same calculus applies to inverse square roots.
The inputs \(P_{a,b}\) have successive limits \(aI+P\) and \(P\) by spectral calculus.
The relative resolvents therefore converge in measure, hence in trace square norm by their uniform contraction bound, splitting the difference at an arbitrarily small spectral threshold.
Passing through \(E_N\) gives (1).
The limiting construction preserves order by applying bounded monotone comparison to \(f(D_{a,b})\) and then using \(F(I-F)^{-1}=(I-F)^{-1}-I\).

Finally if \(P\in U_B\), the iteration (8) on the bounded inputs stays inside \(N\cap B\) under \(E_N(B)\subset N\cap B\).
All limits also lie in its affiliated algebra.
On \(B\) this expectation agrees with the trace-preserving expectation to the intersection by testing against the intersection.
This proves the claimed identification.

### The three changes of coordinates

Since \(Y_1 Y_0 Y_2=I\) by cyclic permutation,
\[
                 Y_0(Y_2Y_2^*)Y_0^*=(Y_1^*Y_1)^{-1}.
\]
Apply \(m_{M_0}\) on both sides.
Covariance and the intersection assertion show that
\[
        P_0=m_{M_0}(Y_2Y_2^*)\in U_{N_0},\qquad
        P_1=m_{M_0}((Y_1^*Y_1)^{-1})\in U_{N_1}
\]
satisfy \(Y_0 P_0Y_0^*=P_1\).
Set
\[
             P_2=Y_1P_1Y_1^*
                         =Y_2^{-1}P_0(Y_2^{-1})^* .
\]
This belongs to both \(U_{M_1}\) and \(U_{M_2}\), hence to \(U_{N_2}\) by the spectral projections.
This gives (3).
The displayed changes in the statement are unitaries because they are affiliated units whose products with their adjoints are the identity.
Their product telescopes to the identity.
With \(\beta\) as in the statement replace each \(P_i\) by
\[
                       \frac13\sum_{j=0}^2\beta^j(P_{i-j}).
\]
The three terms belong to \(U_{N_i}\), and their sum remains a positive unit by the zero kernel of each positive term.
The three equations are preserved by linearity in the positive operators, giving the required cyclic symmetry.

### Subgroups and the periodic product

Use the [actual subgroup inclusions](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
For subgroups \(H_i\) the trace-preserving expectation to \(\mathcal N(H_i)\) on bounded elements keeps their \(H_i\) Fourier coefficients, by trace square projection.
Its restriction to \(\mathcal N(H_j)\) therefore lands in \(\mathcal N(H_i\cap H_j)\), since applying the expectation onto that subgroup gives identical coefficients.
The two algebras intersect in precisely this subgroup algebra.

Take \(M_i=\mathcal N(\beta^i H)\), \(Y_i=\beta^i(X)/2\).
The second identity in (4) gives the product hypothesis, and (3) with the cyclic choice gives (5) with \(P=P_0\).
If \(P\) and its inverse have finite positive logarithmic integrals, the same holds for their square roots and translates.
The factorization
\[
                     X=2\beta(P)^{1/2} V P^{-1/2}
\]
with a unitary \(V\) would give finite positive logarithmic integral for \(X\) by [the logarithmic ring of C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
This contradicts [C1922 (3)](Yin_C_A1922_v1.md#two-equations-and-their-spectral-cost), which gives both divergent tails using the two identities of (4).
For finite \(J\) its affiliated algebra is finite dimensional and every positive unit has both integrals finite.

### The group-ring numerator

For the ratio in the statement, (6) follows by multiplying (5) on the left by \(\alpha(u)\) and on the right by \(\alpha(u)^*\).
Suppose \(XX^*\in U(L)\) for a locally indicable subgroup \(L\le\Gamma\).
Then \(W=|X^*|\) belongs there, and \(W\alpha(u)^*\) is bounded by the polar decomposition of \(X\) and \(X^*\alpha(u)^*=u^*\).
Write
\[
                        \alpha(u)^*=\sum_{i=1}^h a_i g_i,
           \qquad 0\ne a_i\in\mathbb C L,\quad Lg_i\text{ distinct}.
\]
Each \(W a_i\) is bounded.
Indeed cut \(W\) on the left by \(e_n=\mathbf1_{[0,n]}(W)\).
Applying subgroup expectation to \(e_n W\alpha(u)^*g_i^{-1}\) gives \(e_n W a_i\) by the cosets.
It also gives \(e_n\) times the expectation of the bounded product \(W\alpha(u)^*g_i^{-1}\).
Letting \(n\) tend to infinity in measure proves the assertion.

Every \(a_i\) is a unit with inverse of finite positive logarithmic integral by [C513](Yin_C_A0513_v1.md#statement), since \(L\) is locally indicable.
Thus \(W=(W a_i)a_i^{-1}\) has finite positive logarithmic integral, a contradiction to (4) by C1922.
If \(X^*X\) is affiliated to such a subgroup algebra, then
\(\alpha(X^*X)=(XX^*)^{-1}\) puts \(XX^*\) over the locally indicable subgroup \(\alpha L\), equally impossible.

If \(J\) is central in \(H\), then \(P\) commutes with \(X\) and (5) gives \(XX^*=4\beta(P)P^{-1}\).
If \(\beta J\) is central in \(H\), then \(\beta(P)\) commutes with \(X\) and (5) gives \(P=4\beta(P)(X^*X)^{-1}\).
In either case \(J,\beta J\) are abelian and commute with one another, so the indicated square is over the abelian subgroup they generate.
For torsion-free \(\Gamma\) this subgroup is locally indicable, which finishes the exclusion.

The argument does not place \(P\) in the group ring or its regular closure.
When all three supports generate the same subgroup the intersection condition on its own imposes no reduction of that subgroup.

## Current assessment

[Selected decision](#decision-reviewed-conditional-product)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T08:41 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Unique conditional normalization, three changes of coordinates, cyclic symmetry and the restrictions on subgroup supports. |
| argument | [Argument](#argument) | Spectral comparison, existence and uniqueness without moment assumptions, the intersection formulas and group-ring tests. |
| dependency | [C872](Yin_C_A0872_v1.md#decision-reviewed-resolvent-center) | Relative resolvent, the bounded iteration and measure continuity used for the conditional version proved here. |
| dependency | [C1302](Yin_C_A1302_v1.md#decision-reviewed-conditional-normalization) | Conditional iteration and passage through expectation, with the new constant right side treated here. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Actual inclusions of subgroup algebras and affiliated inverses. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring and scalar invertibility with finite logarithm on locally indicable groups. |
| dependency | [C1922](Yin_C_A1922_v1.md#decision-reviewed-orbit-products) | Divergence of both logarithmic tails under the two periodic equations. |
| dependency | [AP18 operations](../audits/literature/AP18/readme.md#central-spectral-variables) | Affiliated operations and spectral calculus. |
| dependency | [AP18 expectation](../audits/literature/AP18/readme.md#expectation-as-orthogonal-projection) | Trace orthogonal projection, order and bimodularity. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Finite tracial convergence in measure and continuity of operations. |
| dependency | [BHL21](../audits/literature/BHL21/Yin_U001.md#separability-in-the-applications) | Continuity of scalar functional calculus on the sequences used here. |
| support | [Pal16](../audits/literature/Pal16/readme.md#yin) | Attribution for the related bounded generalized Karcher equation at parameter one half. |

### Decision reviewed-conditional-product

| Field | Value |
| --- | --- |
| date | 2026-12-26T08:46 |
| status | proved |
| reason | I accept the exact normalization, the three changes of coordinates in the actual pairwise intersections and the exclusions for the two periods. The positive equation alone does not impose the full product identity. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Unique conditional normalization, three changes of coordinates, cyclic symmetry and the restrictions on subgroup supports. |
| argument | [Argument](#argument) | Spectral comparison, existence and uniqueness without moment assumptions, the intersection formulas and group-ring tests. |
| dependency | [C872](Yin_C_A0872_v1.md#decision-reviewed-resolvent-center) | Relative resolvent, the bounded iteration and measure continuity used for the conditional version proved here. |
| dependency | [C1302](Yin_C_A1302_v1.md#decision-reviewed-conditional-normalization) | Conditional iteration and passage through expectation, with the new constant right side treated here. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Actual inclusions of subgroup algebras and affiliated inverses. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring and scalar invertibility with finite logarithm on locally indicable groups. |
| dependency | [C1922](Yin_C_A1922_v1.md#decision-reviewed-orbit-products) | Divergence of both logarithmic tails under the two periodic equations. |
| dependency | [AP18 operations](../audits/literature/AP18/readme.md#central-spectral-variables) | Affiliated operations and spectral calculus. |
| dependency | [AP18 expectation](../audits/literature/AP18/readme.md#expectation-as-orthogonal-projection) | Trace orthogonal projection, order and bimodularity. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Finite tracial convergence in measure and continuity of operations. |
| dependency | [BHL21](../audits/literature/BHL21/Yin_U001.md#separability-in-the-applications) | Continuity of scalar functional calculus on the sequences used here. |
| support | [Pal16](../audits/literature/Pal16/readme.md#yin) | Attribution for the related bounded generalized Karcher equation at parameter one half. |
| review | [R1892](../audits/reviews/Yin_R_A1892_v1.md#finding) | Independent review of the entire argument, including the unbounded limits, scalar numerator and direct sources. |
