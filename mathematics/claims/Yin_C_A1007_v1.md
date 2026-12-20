---
author: Yin
---

# Conditional atoms and generic rank at a commuting unitary

Let a unitary \(u\) commute with a von Neumann algebra \(D\).
An atom may have different locations on different central parts of \(D\).
Its location must therefore be tested by a central unitary of \(D\).
We show that this detects all the possible excess kernel dimension even for nonnormal, unbounded and rectangular coefficients.
We also recover the independent uniform coordinate in the atomless case.

## Statement

### Conditional atoms

Let \(D\subseteq M\) be a unital inclusion of von Neumann algebras with a faithful normal tracial state \(\tau\) on \(M\).
Let \(u\in D'\cap M\) be unitary and let \(E_D\) be the trace-preserving expectation.
Write \(Z=Z(D)\) and \(C=W^*(Z,u)\), an abelian algebra commuting with \(D\).
Let \(\mathcal I_l\) be the \(2^l\) consecutive half-open dyadic arcs of the unit circle in normalized argument \([0,1)\).
The decreasing limit
\[
           a=\lim_l\max_{I\in\mathcal I_l} E_D(1_I(u))\quad\text{in }Z   \tag{1}
\]
is the **attained maximum** of \(E_D(1_{\{u=z\}})\) over all unitary \(z\in Z\).
The event is the kernel projection of \(u-z\).
No separability assumption is needed.

Successively take a largest remaining conditional atom.
This gives orthogonal \(e_j\in C\), unitaries \(z_j\in Z\) and \(a_j=E_D(e_j)\) with
\[
         e_j=\left(I-\sum_{i<j} e_i\right)1_{\{u=z_j\}},\qquad
                   a_1=a,\qquad a_j\downarrow0.
\]
Use zero projections if the procedure terminates.
On \(e_\infty=I-\sum_j e_j\) the maximum in (1), with \(e_\infty\) inserted inside the expectations, is zero in the limit.

If \(a=0\), there is a positive contraction \(V\in C\) satisfying
\[
             E_D(g(V))=\left(\int_0^1 g(t)\,dt\right)I
                \quad(g\text{ bounded Borel}),\qquad C=W^*(Z,V).     \tag{2}
\]
In particular \(D\) and \(V\) generate a copy of the tracial spatial product of \(D\) and the uniform interval.
Conversely even the expectation condition in (2) for some \(V\in C\) forces \(a=0\).

### The largest loss of rank

Use the summed trace \({\rm t}\) and write \(\nu_c\) for the kernel trace weighted by \(c\in Z\) on matrices over \(L^0(D)\).
For \(A,B\in M_{b',b}(L^0(D))\) set
\[
            r_c=\min_{\lambda\in\mathbb C}\nu_c(A-\lambda B)
                                                    \qquad(c\in Z_+),
                       \qquad r=r_I .
\]
Then
\[
 \begin{split}
 \nu(A-uB)&=r+\sum_{j\ge1}\big(\nu_{a_j}(A-z_j B)-r_{a_j}\big),\\
                  0&\le \nu(A-uB)-r\le b\,\tau(a).                 \tag{3}
 \end{split}
\]
Here \(u\) acts diagonally on the output and the left side is computed in \(M\).
The terms of the sum are nonnegative.
In particular for **each** positive integer \(b\),
\[
         \max_{T\in M_b(L^0(D))}\frac1b\,\nu(T-uI_b)=\tau(a),         \tag{4}
\]
attained by \(T=z_1 I_b\).
Consequently the absence of all nonzero central equality events is equivalent to generic ranks upon substitution of \(u\) into every rectangular pencil over \(L^0(D)\).
When \(a=0\) the same generic conclusion holds for all Laurent polynomial matrices in \(u\) and for matrix expressions obtained by additionally allowing adjoints and relative inverses.
For those expressions generic means the value for every scalar on the circle outside a countable set, evaluating the whole fixed expression with that scalar in place of \(u\).

## Argument

### Choosing largest atoms without a probability kernel

Use the [trace pairing of C839](Yin_C_A0839_v1.md#gluing-the-tracial-data).
For \(x\in C\) the expectation belongs to \(Z\) by bimodularity.
Fix any projection \(e\in C\) and use the weights \(p_I=E_D(e1_I(u))\).
For a dyadic arc \(I\) let \(b_I\) be the decreasing limit of the largest \(p_J\) among its descendants at level \(l\) as \(l\to\infty\).
It is the maximum of the two values on the children.
All these operations take place in the commutative projection and function calculus of \(Z\).

Starting with central coefficient \(c_{\mathbb T}=I_D\) at the root, divide the coefficient \(c_I\) of each arc between its two children according to the central projection where the first child's \(b\) is at least the second's, assigning ties to the first.
At each level the \(c_I\)'s are disjoint projections summing to the identity.
They satisfy \(c_I b_I=c_I b_{\mathbb T}\).
The projections
\[
                    q_l=\sum_{I\in\mathcal I_l}c_I e1_I(u)
\]
decrease, and
\[
                    b_{\mathbb T}\le E_D(q_l)\le\max_{I\in\mathcal I_l}p_I.
\]
Choose one point \(\zeta_I\) in each arc.
The central unitaries \(\sum_I c_I\zeta_I\) converge in norm to a unitary \(z\) because the chosen arcs are nested on each central piece and their diameters tend uniformly to zero.
For \(q=\bigwedge_l q_l\) we obtain \(uq=zq\) and \(E_D(q)=b_{\mathbb T}\).

For any other central unitary \(w\), the event \(e1_{\{u=w\}}\) has expectation bounded by \(\sum_I 1_I(w)p_I\), since on the event \(1_I(u)\) and \(1_I(w)\) agree.
This is at most \(\max_I p_I\) at each level.
Taking the limit proves attainment by \(z\).
This also avoids any need to choose which side of a dyadic endpoint contains a limiting branch.
Apply the result successively on the remainders.
The maxima decrease, and \(j a_j\le\sum_{i\le j}a_i\le I\), so the remaining maximum vanishes.
For \(i<j\), on the central support of \(a_j\) the equality event \(z_i=z_j\) is zero.
Indeed the corresponding central cut kills \(e_j\) by the earlier removal, hence kills \(a_j\).

### An independent uniform coordinate

For the comparison with the scalar conditional splitting criterion and independent atomless sigma fields see [Delbaen, Theorem 2 and Lemma 3](../audits/literature/Del20/readme.md#yin).
Here we also retain generation by this coordinate together with \(Z\).
Under \(a=0\) use \(e=I\) in the preceding construction and put
\[
       s_I=\sum_{J<I,\ J\in\mathcal I_l}p_J,\qquad
                     V_l=\sum_{I\in\mathcal I_l}s_I 1_I(u)
\]
with the order from the normalized argument.
Then \(V_l\) increases to a positive contraction \(V\in C\).
On \(1_I(u)\) it lies between \(s_I\) and \(s_I+p_I\).
For Lipschitz \(g\) on the interval,
\[
               E_D(g(V_l))=\sum_{I\in\mathcal I_l}p_I g(s_I).
\]
The right side differs from the constant integral by at most
\(\operatorname{Lip}(g)\max_I p_I\), by the ordinary estimate on the Riemann sums in the abelian functional calculus.
Passing to the limit proves the expectation formula in (2), first for continuous functions by uniform approximation and then for bounded Borel functions by normality and monotone classes.

For any \(Z\)-valued endpoint \(s\) in the unit interval the equality event \(V=s\) has trace zero, by partitioning \([0,1]\) into intervals of length at most \(2^{-l}\) and using (2) with the corresponding central cuts of \(s\).
The bounds by the two endpoints on each of the disjoint pieces \(1_I(u)\) now give
\[
                      1_I(u)=1_{\{s_I<V<s_I+p_I\}}
\]
up to null projections, since those open intervals are disjoint in the joint calculus.
This proves generation.
Independence gives the product inner product on tensors of elements of \(D\) and functions of \(V\).
The resulting isometry on their trace Hilbert spaces intertwines left actions and has dense image by generation, giving the asserted spatial product.

Conversely, on \(e_z=1_{\{u=z\}}\) every member of \(C\) restricts to a member of \(Z e_z\).
This holds for the generators, and \(Z e_z\) is weakly closed since multiplication by \(e_z\) is a normal representation of \(Z\), as in [C911](Yin_C_A0911_v1.md#normal-extension-as-a-central-condition).
In particular \(V e_z=s e_z\) for a positive contraction \(s\in Z\), using truncation of a selfadjoint lift.
The zero trace of the endpoint event just proved gives \(e_z=0\), and hence \(a=0\).

### Why the atomless remainder contributes no eigenmodule

Let \(L\) be a matrix projection of size \(b\) over \(D\) and \(T=LTL\) affiliated to that corner.
For the moment restrict the equation \(T\xi=u\xi\) to \(Le_\infty\), and denote its kernel projection there by \(P\).
It belongs to matrices over \(D\vee C\), and commutes with the diagonal \(u\) since the latter is central in this algebra.
Let \(H=E_D(P)\), with support \(p\le L\).
Then \(P\le p\) by [C981](Yin_C_A0981_v1.md#subspaces-and-the-upper-bound), and
\[
                               T H T^*=H.                           \tag{5}
\]
Indeed \(TP=uP\) implies \(TPT^*=P\).
Cut this identity on both sides by the projection \(d_n=1_{[0,n]}(|T^*|)\).
The matrix \(d_n T\) is bounded over \(D\), so applying \(E_D\) gives the same cut of (5).
Now \(d_n\to I\) in measure and multiplication is [continuous in measure](../audits/literature/FK86/Yin_U001.md#measure-topology-interface), giving (5) with no unbounded expectation.

The matrix \(S=H^{-1/2}T H^{1/2}\), using the inverse on \(p\) and zero elsewhere, is a unitary in \(p\).
Indeed \(SS^*=p\) by (5), \(S=pSp\), and the other support has the same trace in this finite corner.
The zero corner is immediate.
Set \(J=H^{-1/2}P\).
Then \(SJ=uJ\), \(J\) commutes with the diagonal \(u\), and the range projection \(l\) of \(J\) has trace \({\rm t}(P)\) by injectivity of \(H^{-1/2}\) on \(p\).
Also \(l\le p e_\infty\).
The closed range lies in the equality space of \(S,u\) on \(p\), by the support identities on affiliated columns in [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns).
These unitaries commute, so
\[
                 l\le\sum_{I\in\mathcal I_j}1_I(S)\, e_\infty 1_I(u)
\]
for each \(j\), with the spectral projections of \(S\) taken in \(p\).
The trace of the right side is at most
\[
                     b\,\tau\!\left(\max_{I\in\mathcal I_j}
                                              E_D(e_\infty 1_I(u))\right),
\]
by positivity and orthogonality of the \(1_I(S)\)'s over \(D\).
This tends to zero.
Thus \(P=0\).

On \(e_j\) the same equation is the equation at \(z_j\).
Its kernel projection equals \(e_j\) times the kernel projection in the original \(D\)-corner at \(z_j\), by central cutting in \(D\vee C\).
Consequently its contribution is \({\rm t}(a_j K_j)\) for \(K_j\) that original kernel projection.
The sum of these contributions is bounded by \({\rm t}(a L)\).
To see this first multiply each \(K_j\) by \(s(a_j)\).
The resulting summands form an algebraic direct sum on every finite list.
On each Boolean piece of the finitely many central supports, the active \(z_j\)'s have pairwise differences invertible in the affiliated center on the piece.
In a putative dependence apply the product of the \(T-z_i L\) for the other active indices to isolate one summand, then invert the resulting product of central differences.
Thus dimension addition holds for the sum, also with the common weight \(a\), by polar decomposition on every central cut.
Now \(a_j\le a\) gives the claimed bound by finite summation and normality.
Taking \(L=I\) proves the upper bound in (4), and \(z_1 I_b\) attains it.

### Rectangular coefficients

Use the construction of [C993](Yin_C_A0993_v1.md#decision-reviewed-corner-pencil) in \(D\) for the constant and linear terms \(A,-B\).
Its constant contribution on every central cut is the difference of the two dimensions from the increasing sequence, and the remaining system is \(T-\lambda L\) on its corner \(L\).
The same construction works for the commuting variable \(u\) in place of its independent variable.
Here are the needed details of that change.

All the original subspaces extend to the larger algebra by the same projection matrices.
At the increasing step, the image of the new input projection under \(A-uB\) is the corresponding output projection because the image already contains the preceding output and the \(uB\) term lies in it.
The latter uses commutation of \(u\) with the old coefficient algebra, including its affiliated entries by truncation.
The same is true in the limit by continuity of supports in rank.
The constant contribution is therefore unchanged, by the same quotient map as [C993, (6)](Yin_C_A0993_v1.md#the-increasing-sequence).
On the quotient the two equations are the fixed constraint and the equation \(T_0 x=u x\) of [C993, (7)](Yin_C_A0993_v1.md#the-endomorphism-on-the-quotient).
Commuting \(u\) through the constraint and all powers of \(T_0\) gives exactly the corner \(L\) and equation \(T x=u x\) there.
All these steps work also for each \(z_j\) in the initial algebra.
No independence was used in those steps.

For scalar specializations, outside the countably many eigenvalues of \(T\) the full kernel has just the constant contribution, simultaneously on every central cut.
Nonnegativity of the remaining terms on positive cuts makes that constant exactly \(r_c\) at weight \(c\), by step approximation.
Thus the contribution \({\rm t}(a_j K_j)\) computed above is \(\nu_{a_j}(A-z_j B)-r_{a_j}\).
This proves (3).

For a Laurent matrix multiply by a large enough power of the unitary, then use the [polynomial graph system of C1001](Yin_C_A1001_v1.md#two-tests-after-any-number-of-steps) to reduce to a pencil.
The graph is isomorphic to the original kernel by projection to its first coordinate whether the substituted unitary is \(u\) or scalar, since it commutes with all coefficients.
For relative inverses and adjoints use the [systems of C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns), pushing adjoints inward.
The resulting ranks are differences of two projected-system kernel dimensions for Laurent matrices in the unitary, with fixed coefficients over \(L^0(D)\).
When \(a=0\), both kernels agree with their generic scalar specializations, so taking the union of the two countable exceptions proves the assertion.

## Current assessment

[Selected decision](#decision-reviewed-conditional-atoms)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T18:44 |
| status | open |
| reason | Test if the largest conditional atom is exactly the worst rank loss over all affiliated coefficients commuting with the substituted unitary. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Attained central atoms, the generating independent uniform variable, the exact kernel formula for arbitrary affiliated endomorphisms and pencils, and generic ranks including relative inverse systems. |
| argument | [Argument](#argument) | Measurable central choices by dyadic maxima, conditional cumulative sums, the support identity (5) with truncations, elimination of the atomless remainder, and the commuting version of the pencil quotient. |
| dependency | [C839](Yin_C_A0839_v1.md#gluing-the-tracial-data) | Normal expectations and trace pairings. |
| dependency | [C911](Yin_C_A0911_v1.md#normal-extension-as-a-central-condition) | Weak closure of the normal image of the central algebra on an equality event. |
| dependency | [C981](Yin_C_A0981_v1.md#subspaces-and-the-upper-bound) | Smallest projection containing a module by the support of its expectation. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Truncation and continuity of products in measure. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Support dimensions and finite graph equations for relative inverses. |
| dependency | [C993](Yin_C_A0993_v1.md#decision-reviewed-corner-pencil) | Increasing sequence, saturated quotient and decreasing constraint space, with the change to a commuting variable checked here. |
| dependency | [C1001](Yin_C_A1001_v1.md#two-tests-after-any-number-of-steps) | Linearizing the polynomial by its consecutive powers. |
| support | [Del20](../audits/literature/Del20/readme.md#yin) | Scalar comparison with conditional splitting and existence of an independent uniform variable. |

### Decision reviewed-conditional-atoms

| Field | Value |
| --- | --- |
| date | 2026-12-20T18:48 |
| status | proved |
| reason | The dyadic procedure selects the largest remaining conditional atom. The conditional kernel projection on the remainder would intertwine two unitaries after a change of metric, forcing trace zero. The normal-image locator has been corrected. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Attained central atoms, the generating independent uniform variable, the exact kernel formula for arbitrary affiliated endomorphisms and pencils, and generic ranks including relative inverse systems. |
| argument | [Argument](#argument) | Measurable central choices by dyadic maxima, conditional cumulative sums, the support identity (5) with truncations, elimination of the atomless remainder, and the commuting version of the pencil quotient. |
| dependency | [C839](Yin_C_A0839_v1.md#gluing-the-tracial-data) | Normal expectations and trace pairings. |
| dependency | [C911](Yin_C_A0911_v1.md#normal-extension-as-a-central-condition) | Weak closure of the normal image of the central algebra on an equality event. |
| dependency | [C981](Yin_C_A0981_v1.md#subspaces-and-the-upper-bound) | Smallest projection containing a module by the support of its expectation. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Truncation and continuity of products in measure. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Support dimensions and finite graph equations for relative inverses. |
| dependency | [C993](Yin_C_A0993_v1.md#decision-reviewed-corner-pencil) | Increasing sequence, saturated quotient and decreasing constraint space, with the change to a commuting variable checked here. |
| dependency | [C1001](Yin_C_A1001_v1.md#two-tests-after-any-number-of-steps) | Linearizing the polynomial by its consecutive powers. |
| support | [Del20](../audits/literature/Del20/readme.md#yin) | Scalar comparison with conditional splitting and existence of an independent uniform variable. |
| review | [R965](../audits/reviews/Yin_R_A0965_v1.md#finding) | All assertions including the generating uniform coordinate, equality events, corner metric change, generic ranks and expression scope. The reviewer used the actual C911 section. |
