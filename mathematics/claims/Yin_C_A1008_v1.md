---
author: Yin
---

# Conditional atoms order all reduced ranks for free adjoining over subalgebras

A unitary commuting with a coefficient algebra has a possibly zero conditional mass at each unitary in the center of that algebra.
For several such letters, adjoined freely over possibly different subalgebras, the entire rank on words is determined by these atoms.
It is the greatest Sylvester rank under just the corresponding bounds on scalar tests.
The competing ranks need not be realized by operators.

## Statement

### Data and comparison

Let \(M\) be a von Neumann algebra with a faithful normal tracial state \(\tau\), \(U=L^0(M)\).
For \(1\le i\le g<\infty\), take a unital von Neumann subalgebra \(D_i\subseteq M\), a finite tracial extension \(N_i\) of \(D_i\) with the same state on \(D_i\), and a unitary \(u_i\in D_i'\cap N_i\).
Take the reduced tracial graph with center vertex \(M\) and a separate leaf \(N_i\) attached over each \(D_i\), with the [law of C839](Yin_C_A0839_v1.md#a-loop-and-a-graph).
Write \(\rho_u\) for the matrix rank obtained by \(x_i\mapsto u_i\) and the given coefficient inclusion on the ring
\[
          \mathcal R=U\langle x_1^{\pm1},\dots,x_g^{\pm1}
                         \mid x_i d=d x_i,\ d\in D_i\rangle .
\]
Use summed matrix traces.
For \(z\in\mathcal U(Z(D_i))\) set
\[
                        a_i^u(z)=E_{D_i}(1_{\{u_i=z\}})\in Z(D_i).
\]
The event is the kernel projection of \(u_i-z\).
All its central cuts are allowed.

Among normalized Sylvester matrix ranks \(\sigma\) on \(\mathcal R\) agreeing with the tracial rank on \(U\) and satisfying
\[
             \sigma((x_i-z)c)\le \tau(c)-\tau(c\,a_i^u(z))
                   \qquad(c\in\operatorname{Proj} Z(D_i))            \tag{1}
\]
for every \(i,z\), the rank \(\rho_u\) is the greatest.
For another such reduced family \(v\) with the same coefficient algebras this gives
\[
           \rho_v\le \rho_u\ \text{on all matrices}
                  \quad\Longleftrightarrow\quad
           a_i^v(z)\ge a_i^u(z)\ \text{for all }i,z.                \tag{2}
\]
In particular equality is equivalent to equality of all the conditional atoms.
When all \(a_i^u\) vanish the reduced rank is the greatest with the coefficient algebra fixed, including for non-Haar marginals.
This also gives the rank of the free commuting letters in [C1003](Yin_C_A1003_v1.md#several-transport-relations) with the respective \(D_i\).

### A quantitative version

For each \(i\) put
\[
                \delta_i=\sup_z\tau\big((a_i^u(z)-a_i^v(z))_+\big).
\]
Then
\[
  \max_i\delta_i
       \le \sup_T\frac{\rho_v(T)-\rho_u(T)}{b}
       \le \min\left(1,\sum_i\delta_i\right),                       \tag{3}
\]
where the supremum uses all positive sizes \(a,b\) and pencils
\(T=Y_0+\sum_i Y_i x_i\) with \(Y_i\in M_{a,b}(U)\).
For one letter this is an identity.
The sum in the upper bound is sharp even if the base algebra is finite-dimensional and abelian.
The rank order (2) also applies to matrices with inverse letters.
The normalization by \(b\) in (3) refers specifically to the displayed pencils.

## Argument

### Submodules fixed by a central value

Fix \(i\), abbreviating \(x_i,D_i,u_i\) by \(x,D,u\).
The letter \(x\) commutes with \(L^0(D)\) in \(\mathcal R\).
Indeed an affiliated coefficient \(y\) has bounded numerator \(y(I+|y|)^{-1}\) and bounded denominator \((I+|y|)^{-1}\), which is already invertible over \(U\).
For a left \(\mathcal R\)-module \(L\) put \(K_z(L)=\ker(x-z:L\to L)\).
This is a left \(L^0(D)\)-submodule.
Use the dimensions \(d_\sigma\) of [C982](Yin_C_A0982_v1.md#dimensions-of-projected-equations).
All expressions below concern finite projected equations on arbitrary left modules.
For a matrix projection \(p\) of size \(l\) over \(D\) let
\[
                       \mu_z(p)=d_\sigma(p K_z^l).
\]
The image formula also equals \(pL^l\cap K_z^l\).
These numbers add on direct sums and orthogonal sums.
They are monotone under subequivalence over \(L^0(D)\), since the comparison maps and their inverses on the identified submodules preserve the equations for \(K_z\).
By (1),
\[
                       \mu_z(c)=\tau(c)-\sigma((x-z)c)
                                            \ge\tau(c\,a_i^u(z)).
\]
Here the kernel on \(cL\) is exactly \(cK_z\).
We claim
\[
                            \mu_z(p)\ge {\rm t}(a_i^u(z)p).         \tag{4}
\]
Write \(d(p)\) for the summed center-valued dimension over \(D\).
For any positive integer \(m\), partition the center by the values \(j\) of \(\lfloor m d(p)\rfloor\), and denote the corresponding projections by \(c_j\).
On \(c_j\) the sum of \(m\) copies of \(p c_j\) dominates \(j\) copies of \(c_j\) up to subequivalence by [the comparison of C991](Yin_C_A0991_v1.md#central-projections-and-comparison-inside-the-closure) on the full affiliated ring.
Consequently \(m\mu_z(p)\ge\sum_j j\tau(c_j a_i^u(z))\).
Divide by \(m\) and let \(m\to\infty\) to obtain (4).
The same proof uses only module dimensions even if \(\sigma\) has no tracial realization.

### A single pencil over an edge

Consider \(A-x B\) with coefficients \(A,B\) over \(L^0(D)\) and \(l\) inputs.
Use the constant input and output projections \(P_0,Q_0\) in [C993](Yin_C_A0993_v1.md#the-increasing-sequence), meaning the **limits** there for the constant term \(A\) and slope \(-B\).
Then \(A P_0,B P_0\) have images in \(Q_0\).
For a central unitary \(z\) put
\[
       p_z=\pi_{\ker\left((I-Q_0)(A-z B)|_{I-P_0}\right)}
                         \quad\text{on the input }I-P_0 .
\]
By the quotient argument for [C1007, (3)](Yin_C_A1007_v1.md#rectangular-coefficients) and its enumeration of the conditional atoms \(e_j,z_j,a_j=E_D(e_j)\) for \(u\),
\[
                   \nu(A-uB)
                      =\dim P_0-\dim Q_0+\sum_j {\rm t}(a_j p_{z_j}). \tag{5}
\]
For \(c_j=s(a_j)\), the support in \(Z(D)\), the values \(z_j\) are pairwise distinct on overlaps of the \(c_j\)'s.
Also \(c_j a_i^u(z_j)=a_j\), since the events previously removed meet \(u=z_j\) only where those earlier labels agree with \(z_j\).

In every left module use the subspace given by the sum of \(P_0 L^l\) and any finite list of \(c_j p_{z_j} K_{z_j}^l\).
This is a direct sum.
The initial block is disjoint from the others by the complementary projection.
Split the remaining sum along the finitely many Boolean cuts of the \(c_j\)'s.
On such a cut each difference of active values is invertible in the affiliated center on the cut.
Apply to a dependence the product of \(x-z_j\) for all but one active index to isolate the remaining vector.
Its coefficient is invertible there, proving independence.
All these operations respect the cut since \(x\) commutes with \(L^0(D)\).

The pencil maps this sum into the image of \(Q_0\), by the defining equations of \(p_{z_j}\).
The kernel on this sum has dimension at least
\[
            \dim P_0-\dim Q_0+\sum_j\mu_{z_j}(c_j p_{z_j})
\]
with the sum over the chosen finite list, by the dimension calculus in C982.
Applying (4) and taking all finite lists gives at least the full right hand side of (5).
Hence \(\sigma(A-xB)\le\operatorname{rk}(A-uB)\).
There is no use of infinite intersections on an abstract module.

### Making all letters act on the same input

Take the pencil \(T\) in (3).
Use \(g\) inputs of width \(2b\), each written \((s_i,t_i)\).
The output at the central vertex is the coefficient matrix \(C\) acting by
\[
                \left(Y_0 s_1+\sum_iY_i t_i,\quad
                                      (s_i-s_1)_{2\le i\le g}\right).
\]
The output at leaf \(i\) is \(x_i s_i-t_i\).
Denote the stacked matrix by \(S\).
Its kernel is the graph over the kernel of \(T\), by taking all \(s_i=s_1\) and \(t_i=x_i s_1\).
Thus the nullities agree for every rank by projection of the solution systems, where nullity means input width minus rank.

Use projections \(R_i\in M_{2b}(D_i)\) and \(R=\bigoplus_i R_i\).
The [incidence formula of C981](Yin_C_A0981_v1.md#the-two-extreme-optimizers) on this tree gives
\[
       b-\rho_u(T)=\max_{(R_i)}
         \left(\sum_i\dim R_i-\operatorname{rk}(C R)
                    -\sum_i\operatorname{rk}\big([u_i I_b,-I_b]R_i\big)\right).
                                                                    \tag{6}
\]
The central join of ranges is exactly the image of \(C R\), and the edge transports are identities on the tree.
For the competing rank, splitting off \(I-R\) from the input of \(S\) gives the same lower bound on nullity for each trial, with the leaf ranks replaced by \(\sigma\) of their formal counterparts.
Indeed the rank after restricting by \(R\) is at most the sum of the row-block ranks, and the rank of \(I-R\) is the complementary dimension.
The edge comparison just proved bounds each formal leaf rank by the corresponding evaluated one in (6).
Thus \(b-\sigma(T)\ge b-\rho_u(T)\).

The [linearization of C1003](Yin_C_A1003_v1.md#comparison-on-the-presented-ring) for identity transports passes this comparison to every matrix over \(\mathcal R\), by the same rank shift for every input rank.
The reduced evaluation itself gives equality in (1) by the trace pairing with the commuting cut.
This proves greatestness.
For (2), test the central cuts for necessity and use greatestness for sufficiency.
With no conditional atoms (1) follows from the rank bound on the right factor \(c\).
Thus this greatest rank is also the one given by C1003.

### The sharp comparison

On one edge let \(C_1-u C_2\) be a pencil over \(L^0(D)\) of input width \(l\).
In (5) for \(u\) retain the first \(J\) terms.
For \(v\) the excess nullity over the same constant is at least the sum of the contributions from these \(J\) labels on the same cuts \(c_j\), with weights \(c_j a_i^v(z_j)\).
This follows from the finite-subspace argument of (5) with \(K_{z_j}\) computed for \(v\), since the active labels remain distinct and (4) holds for the actual weights of \(v\).
Consequently the finite excess for \(u\) less the full excess for \(v\) is bounded by
\[
              \sum_{j\le J}{\rm t}\big(d\, c_j p_{z_j}\big),\qquad
              d=\max_{j\le J} c_j(a_i^u(z_j)-a_i^v(z_j))_+ .
\]
This is at most \(l\,\tau(d)\).
Indeed the \(c_j p_{z_j}\) have independent ranges on every central piece by [the endomorphism reduction](Yin_C_A0993_v1.md#the-endomorphism-on-the-quotient).
On the complementary input the quotient kernels are the eigenspaces of one affiliated endomorphism at the \(z_j\), by the commuting adaptation in C1007.
The same central polynomial interpolation as there gives directness, hence the bound even for the common central weight \(d\).
Choosing a maximizing label on each central piece and pasting the corresponding \(z_j\)'s gives one central unitary whose positive discrepancy has trace at least \(\tau(d)\).
This uses \(a_i^u(z)c=a_i^u(w)c\) whenever \(zc=wc\), and likewise for \(v\).
Sending \(J\to\infty\) gives
\[
              \operatorname{rk}(C_1-v C_2)
                      -\operatorname{rk}(C_1-u C_2)\le l\delta_i.
\]

For each leaf in (6) use its adjoint, of input width \(b\), for this estimate.
The adjoint is again a pencil with coefficients over \(L^0(D_i)\), now in \(u_i^*\) or \(v_i^*\).
The discrepancy is unchanged since \(z\mapsto z^*\) bijects the central unitaries.
Thus the difference of the two maxima in (6), taken in the order of the \(u\)-nullity minus the \(v\)-nullity, is bounded by \(b\sum_i\delta_i\).
The trivial width bound gives the other upper bound.
For the lower bound take the rank difference at \((x_i-z)c\) with \(c\) the support of the positive discrepancy.
This is a width-one pencil by the relations.

For sharpness take \(M=D_i=\mathbb C^g\) with the uniform trace, and \(c_i\) its coordinate projections.
Use \(N_i=M\bar\otimes L^\infty(\mathbb T)\) with Haar measure and coordinate \(w\).
Take \(u_i=c_i+(I-c_i)w\), \(v_i=w\) on their respective leaves.
Then each \(\delta_i=1/g\), and \(\sum_i c_i(x_i-I)\) evaluates to zero for \(u\) and has full rank for \(v\) by the central cuts \(c_i\).
This gives equality in the sum bound.

## Current assessment

[Selected decision](#decision-reviewed-atom-order)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T18:50 |
| status | open |
| reason | Test if the entire order on the ranks of the reduced graph is exactly the reverse order on the scalar conditional atoms, even against abstract competitors. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Greatest rank under just (1), the order equivalence (2) and the quantitative bound (3) including sharpness. |
| argument | [Argument](#argument) | Submodule comparison by central cuts, the finite sum of different central labels, one-edge pencil bound, the tree formula, inverse-letter elimination and the two directed estimates. |
| dependency | [C1007](Yin_C_A1007_v1.md#decision-reviewed-conditional-atoms) | The enumeration on the remaining support, generic term and exact excess of a commuting substitution on each central cut. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Formula dimensions on arbitrary modules, kernel and image addition, isomorphisms and direct sums. |
| dependency | [C991](Yin_C_A0991_v1.md#central-projections-and-comparison-inside-the-closure) | Comparison on the full affiliated edge ring by center-valued traces. |
| dependency | [C993](Yin_C_A0993_v1.md#decision-reviewed-corner-pencil) | The fixed two projections and quotient endomorphism whose central eigenspaces measure the excess. |
| dependency | [C981](Yin_C_A0981_v1.md#decision-reviewed-incidence) | Simultaneous optimality over the projections of the edge algebras for the reduced tree. |
| dependency | [C839](Yin_C_A0839_v1.md#a-loop-and-a-graph) | Reduced tracial graph and trace-preserving inclusions. |
| dependency | [C1003](Yin_C_A1003_v1.md#decision-reviewed-transports) | The greatest rank in the absence of further restrictions and the common shift for word linearization. |

### Decision reviewed-atom-order

| Field | Value |
| --- | --- |
| date | 2026-12-20T19:00 |
| status | proved |
| reason | The cut test controls arbitrary projected kernels on each edge. The incidence maximum then propagates the comparison to all word matrices and gives the sharp pencil bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Greatest rank under just (1), the order equivalence (2) and the quantitative bound (3) including sharpness. |
| argument | [Argument](#argument) | Submodule comparison by central cuts, the finite sum of different central labels, one-edge pencil bound, the tree formula, inverse-letter elimination and the two directed estimates. |
| dependency | [C1007](Yin_C_A1007_v1.md#decision-reviewed-conditional-atoms) | The enumeration on the remaining support, generic term and exact excess of a commuting substitution on each central cut. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Formula dimensions on arbitrary modules, kernel and image addition, isomorphisms and direct sums. |
| dependency | [C991](Yin_C_A0991_v1.md#central-projections-and-comparison-inside-the-closure) | Comparison on the full affiliated edge ring by center-valued traces. |
| dependency | [C993](Yin_C_A0993_v1.md#decision-reviewed-corner-pencil) | The fixed two projections and quotient endomorphism whose central eigenspaces measure the excess. |
| dependency | [C981](Yin_C_A0981_v1.md#decision-reviewed-incidence) | Simultaneous optimality over the projections of the edge algebras for the reduced tree. |
| dependency | [C839](Yin_C_A0839_v1.md#a-loop-and-a-graph) | Reduced tracial graph and trace-preserving inclusions. |
| dependency | [C1003](Yin_C_A1003_v1.md#decision-reviewed-transports) | The greatest rank in the absence of further restrictions and the common shift for word linearization. |
| review | [R966](../audits/reviews/Yin_R_A0966_v1.md#finding) | All statements including unrestricted Sylvester competitors, the edge comparison, linearization and the sharp examples. |
