---
author: Yin
---

# Approximating a rank limit by one determined by finitely many scalars

A delegated researcher for Yin obtained this argument on 16 December 2026 UTC for [A0007](../tasks/Yin_T_A0007_v4.md#contract) and [S44](../strategies/Yin_S_A0044.md#question-and-criterion).
The [finite parameter reduction](Yin_C_A0714_v1.md#statement) used a field assumption on an intersection to make all transports agreeing on a fixed list of coefficients act identically on the element in question.
Here we obtain that conclusion on an arbitrarily good approximation, without any field assumption.
The main researcher asked for the reduction to a fixed matrix over a rational rank closure in this setting.

## Statement

Let \(G\) be any discrete group satisfying \(D(G)\), the nonnegative logarithmic Fuglede–Kadison determinant bound for integral group-ring matrices with zero omitted.
Use left convolution, canonical trace and its sum over the diagonal, the group von Neumann algebra \(M_G\) and its affiliated algebra \(U_G\).
Write \(R_K(G)\) and \(E_K(G)\) for the actual regular closure of \(KG\) in \(U_G\) and its rank closure for \(K=\mathbb Q,\mathbb C\), with the [conventions of C417](Yin_C_A0417_v1.md#comparing-two-projection-lattices).
For an abelian subgroup \(A\le G\) put
\[
           J=M_A'\cap M_G,\qquad Z=Z(J),\qquad
           \mathcal B=E_{\mathbb C}(G)\cap U_Z.
\]
Thus \(\mathcal B\) is commutative and we allow nontrivial idempotents.
Write \(d(x,y)=\operatorname{rk}(x-y)\) for rank distance, using the trace of the range projection.
For \(f\in\mathcal B\) and \(\varepsilon>0\), take \(g\in R_{\mathbb C}(G)\) with \(d(f,g)\le\varepsilon\) and fix finite graph equations for \(g\).
Let \(L_0\) be any finitely generated field over \(\mathbb Q\) containing their scalar coefficients.

1. There is \(f_0\in\mathcal B\) with
   \[
                    d(f,f_0)\le6\varepsilon,\qquad
                 \sigma(f_0)=f_0
                      \quad(\sigma\in\operatorname{Aut}(\mathbb C/L_0)).
                                                                         \tag{1}
   \]
   Here \(\sigma\) acts by graph transport on the regular closure and by isometry on its rank closure.
   In particular the transport of \(f_0\) under an embedding of the countable coefficient field of any approximating sequence, enlarged to contain \(L_0\), depends only on the restriction to \(L_0\).
2. Choose a transcendence basis \(t=(t_1,\ldots,t_r)\) for \(L_0/\mathbb Q\) and a primitive element \(z\) for the finite extension over \(\mathbb Q(t)\), of degree \(s\).
   With \(G_0=G\times\mathbb Z^r\) there is an \(s\)-square matrix
   \[
                F_0\ \text{over }\ E_{\mathbb Q}(G_0)
                             \cap U_{Z\ \bar\otimes\ L^\infty(\mathbb T^r)}.
                                                                         \tag{2}
   \]
   For almost every \(\theta\in\mathbb T^r\) there are \(s\) embeddings \(\sigma_i:L_0\to\mathbb C\) taking \(t\) to \(\theta\).
   Write \(z_i=\sigma_i(z)\) and \(V_\theta=(z_i^l)_{1\le i\le s,\,0\le l<s}\).
   Then
   \[
               V_\theta F_0(\theta)V_\theta^{-1}
                               =\operatorname{diag}(\sigma_i(f_0))_i ,
                                                                         \tag{3}
   \]
   where any extensions of the \(\sigma_i\) to automorphisms of \(\mathbb C\) give the same answer.
   Allow \(r=0\) with a one-point parameter space, and \(s=1,\ z=0\) in the trivial algebraic extension.

All sizes in (2)–(3) may depend on the approximation \(g\) and its chosen field.
No bound on these sizes as \(\varepsilon\downarrow0\) is asserted.
For every \(\sigma\in\operatorname{Aut}(\mathbb C)\), the images of \(f\) and \(f_0\) are still at rank distance at most \(6\varepsilon\).
This does not require the automorphism group to be countable or amenable.

## Action on the commutative intersection

By [the graph transport argument](Yin_C_A0714_v1.md#convergence-and-independence-of-the-equations), using [C476, part 2](Yin_C_A0476_v1.md#statement) on \(G\), every automorphism of \(\mathbb C\) acts on \(R_{\mathbb C}(G)\) by a ring automorphism preserving ranks of all matrices.
This step uses no field assumption on \(\mathcal B\).
To recall the argument, represent graphs by finite systems over \(\mathbb CG\).
The dimensions of the projected solution modules are differences of nullities and are unchanged by transport of the scalar coefficients.
The input and pair dimensions show that the transported equations still represent a graph.
Combined systems for sums, products and differences of outputs preserve ranks by the same calculation.
This proves independence of the equations, and applying two automorphisms to the same successive systems proves the action law.
The action extends by continuity to \(E_{\mathbb C}(G)\), which is complete in rank distance by the graph proof cited above.
No commutation with adjoints is asserted.

The action preserves \(\mathcal B\).
Indeed an element of this intersection commutes with every integral sum over a finite \(A\)-conjugacy orbit in \(G\).
Its image still commutes with every such sum since the sums are fixed.
The same is true of their adjoints.
They generate \(J\) as a von Neumann algebra since the Fourier coefficients in \(J\) are constant on the orbits and vanish on the infinite ones.
They include \(A\), so the entries of the graph projection commute with \(J\) and belong to \(J\), as in [the commutation test](Yin_C_A0714_v1.md#the-use-of-the-field-assumption) before the use of the field assumption there.
This proves the assertion.

For \(x,y\in\mathcal B\) write \([x=y]\) for the projection in \(Z\) onto their equality set, meaning the kernel projection of \(x-y\).
We have
\[
                [x=y]\in\mathcal B,\qquad
                \tau([x=y])=1-d(x,y).
\]
Here \(\tau\) denotes the trace.
Indeed the relative inverse of \(x-y\) belongs both to \(U_Z\) and to the rank closure by [C417](Yin_C_A0417_v1.md#operations-and-limits).
The complement of the indicated projection is the product of \(x-y\) with this inverse.
It is the unique idempotent generating \((x-y)\mathcal B\), by commutativity.
Thus every automorphism as above carries \([x=y]\) to \([\sigma(x)=\sigma(y)]\), even though it need not preserve adjoints on the entire algebra.
It also preserves traces of these idempotents and their finite Boolean combinations, since every idempotent in \(U_Z\) is a projection.

Finally \(\mathcal B\) is complete in rank distance.
A rank Cauchy sequence has a limit in \(E_{\mathbb C}(G)\).
The commutation tests with the orbit sums persist by continuity of multiplication in the rank metric, so the limit is still in \(\mathcal B\).

## A fixed element near a uniformly small orbit

The next argument applies to any group of rank-preserving automorphisms of \(\mathcal B\) preserving the indicated equality projections.
Use \(H=\operatorname{Aut}(\mathbb C/L_0)\).
The system for \(g\) is fixed by \(H\), so
\[
                         d(\sigma(f),f)\le 2\varepsilon
                                              \qquad(\sigma\in H).   \tag{4}
\]

### Vectors for equality of values

Use real unit vectors \(e_x\) indexed by \(x\in\mathcal B\) with Gram matrix
\[
                            \langle e_x,e_y\rangle=\tau([x=y]).
\]
For any finite list this matrix is positive semidefinite.
To see it, form the finite partition by equality patterns on the list, using products of the equality projections and their complements.
On each nonzero part the equality relation partitions the list into classes.
The corresponding zero-one matrix is the Gram matrix of the standard basis vectors indexed by those classes, with the same vector at repeated values.
The given matrix is the weighted sum of these Gram matrices with the traces as weights.
This constructs the vectors in a real Hilbert space by taking the span modulo zero norm and completing.
The action \(e_x\mapsto e_{\sigma(x)}\) preserves the Gram matrix and hence gives an orthogonal action.

The closed convex hull of the orbit of \(e_f\) has a unique point \(v\) of minimum norm.
A sequence approaching the infimum of norms is Cauchy by the parallelogram identity applied to midpoints.
Uniqueness follows from the same identity and gives invariance under every member of \(H\).
Choose finite convex combinations \(p_n\) of orbit vectors with \(\|p_n-v\|\to0\).
Then
\[
                  \sup_{\sigma\in H}\|\sigma p_n-p_n\|
                                   \le2\|p_n-v\|\longrightarrow0.   \tag{5}
\]
The entire orbit need not fit in any separable Hilbert space.
Only the sequence approaching the infimum is used here.

### Selecting one value on each part

For a finite convex combination
\(p=\sum_i a_i e_{x_i}\) of orbit vectors use its partition by equality patterns.
On each part give an equality class the mass \(\sum_{i\text{ in the class}}a_i\).
Define \(m(p)\in Z\) to have on each part the maximum class mass.
For \(1/2<t_*<1\), if the maximum is strictly greater than \(t_*\), select the common value \(x_i\) on the unique such class.
Otherwise select zero.
Using the partition projections to combine these choices gives an element \(D_{t_*}(p)\in\mathcal B\).
All that is required of the \(a_i,t_*\) here is a numerical comparison to choose the class.
They do not occur as scalars multiplying the \(x_i\) in this element.
Consequently
\[
                        D_{t_*}(\sigma p)=\sigma D_{t_*}(p)
                                                \qquad(\sigma\in H), \tag{6}
\]
with the same convex coefficients on the permuted vectors.

For two combinations \(p,p'\) take the common equality partition on all entries.
Write \(\Delta(p,p')\) for the nonnegative function whose value on each part is the Euclidean distance of the two mass vectors on the joint list of classes, using zero for unrepresented classes.
By the Gram formula,
\[
          \|\Delta(p,p')\|_2=\|p-p'\|,\qquad
                  |m(p)-m(p')|\le\Delta(p,p').
\]
Here \(\|\cdot\|_2\) is the tracial \(2\)-norm on \(Z\).
In particular these selections are well defined if a vector has more than one convex representation, since equal mass lists on every nonzero part give the same choices.
For \(\delta>0\) the choices agree unless \(|m(p)-t_*|\le\delta\) or \(\Delta(p,p')>\delta\).
Indeed if a mass exceeds \(t_*+\delta\) that same class still has mass above \(t_*\), and if every mass is below \(t_*-\delta\) both choices are zero.
Thus
\[
       d(D_{t_*}(p),D_{t_*}(p'))
           \le\tau\big(1_{\{|m(p)-t_*|\le\delta\}}\big)
                                  +\delta^{-2}\|p-p'\|^2 .           \tag{7}
\]

The functions \(m(p_n)\) are Cauchy in the tracial \(2\)-norm and take values in \([0,1]\).
They have a limit \(m_\infty\) in that norm with \(0\le m_\infty\le1\).
For instance work in the commutative von Neumann algebra generated by the countably many partition projections, where the assertion follows from ordinary \(L^2\) completeness and closedness of the functions valued in that interval.
Choose \(1/2<t_*<2/3\) with \(\tau(1_{\{m_\infty=t_*\}})=0\), possible since a probability measure has at most countably many atoms.
Then
\[
        \lim_{\delta\downarrow0}\limsup_n
           \tau\big(1_{\{|m(p_n)-t_*|\le\delta\}}\big)=0 .
\]
Indeed bound this trace by the mass for \(m_\infty\) within \(2\delta\) of \(t_*\) plus \(\delta^{-2}\|m(p_n)-m_\infty\|_2^2\).
Use (7) for \(p_n,p_l\), first letting both indices tend to infinity and then \(\delta\downarrow0\).
Thus \(D_{t_*}(p_n)\) is rank Cauchy and has a limit \(f_0\in\mathcal B\).
Use (7) also for \(p_n,\sigma p_n\), now with (5)–(6).
The resulting distances tend to zero uniformly in \(\sigma\), proving invariance of \(f_0\).
In particular the argument does not take a common full-measure set over an uncountable family of automorphisms.

For the distance to \(f\), refine the partition for \(p_n\) by including \(f\).
Let \(a_f\) be the mass assigned to its equality class, with zero allowed.
Then \(\tau(a_f)=\langle p_n,e_f\rangle\ge1-2\varepsilon\) by (4).
The selection can disagree with \(f\) only where \(a_f\le t_*\).
It follows that
\[
          d(D_{t_*}(p_n),f)
                     \le\frac{\tau(1-a_f)}{1-t_*}
                     \le6\varepsilon .
\]
Pass to the rank limit for (1).

## Extension of embeddings and the rational matrix

Let \(L\) be generated by \(L_0\) and the coefficients in finite graph equations for a sequence in \(R_{\mathbb C}(G)\) approximating \(f_0\) in rank.
This is countable.
Every embedding \(\iota:L\to\mathbb C\) extends to an automorphism of \(\mathbb C\).
Indeed the transcendence bases of \(\mathbb C\) over \(L\) and over \(\iota(L)\) both have the cardinality of \(\mathbb C\).
A finite or countable basis would give a countable algebraic closure, and for an uncountable basis both the rational function field and its algebraic closure have the cardinality of that basis, by counting finite expressions and polynomials.
Extend \(\iota\) by any bijection of these bases.
The two copies of \(\mathbb C\) are splitting fields for the sets of all positive-degree polynomials over the corresponding base fields.
Thus [Hungerford, Theorem V.3.8, p. 260](../literature/pdf/Hun74.pdf#page=286) extends the isomorphism to their algebraic closures.
For two resulting automorphisms agreeing on \(L_0\), their quotient in the order \(\sigma_2^{-1}\sigma_1\) belongs to \(H\).
Equation (1) gives equal images of \(f_0\).
The graph construction on \(L\) uses only the restriction to \(L\) of any extension, so its value depends only on \(\iota|_{L_0}\).

This last conclusion replaces the **only** use of the field assumption in [the finite parameter reduction](Yin_C_A0714_v1.md#the-use-of-the-field-assumption).
Use there \(f_0\) for the element to transport, the present \(L_0\) as the fixed field of coefficients, and the chosen approximations to \(f_0\) for the subsequent finite systems.
The field \(L_0\) need not contain the coefficients of any one of these subsequent systems.
We detail the application.

* For almost every \(\theta\) the coordinates are algebraically independent over \(\mathbb Q\).
  Use the [measurable extensions on the torus](Yin_C_A0714_v1.md#the-fixed-matrix-on-a-torus) into \(\mathbb C\) on \(L\), first ordering the distinct primitive roots, taking fixed independent numbers for the remaining transcendence basis, and then choosing roots measurably through a countable algebraic tower.
  The extension from \(L\) to an automorphism of \(\mathbb C\) was only needed for the equality of values.
  It is unnecessary to choose those automorphisms measurably.
  The graph projections are measurable rank limits of the transported coordinate images.
  Their entries lie in \(Z\) since all transports lie in \(\mathcal B\).
  The graph of the matrix in (3) therefore gives a projection \(P_0\) over \(Z\ \bar\otimes\ L^\infty(\mathbb T^r)\).
  Even if \(G\) is uncountable, the sequence of graph equations involves countably many group labels.
  The projection calculations and their limits can be made in that countable subgroup and then included in \(M_G\).
  The inclusion preserves rank and graph recovery, and the identification with \(Z\) uses the commutation tests in the original group.
* For an approximation \(g_j\) with \(\varepsilon_j=d(g_j,f_0)\), enlarge \(L_0\) by just its finitely many coefficients.
  Use \(b_j\) further transcendental variables and an algebraic extension of degree \(e_j\) over \(L_0\) with those variables adjoined.
  The [product basis calculation](Yin_C_A0714_v1.md#rational-approximation-on-the-fixed-group) gives a projection over \(R_{\mathbb Q}(G_0\times\mathbb Z^{b_j})\) at rank distance \(2s e_j\varepsilon_j\) from \(P_0^{\oplus e_j}\).
  Indeed after evaluating the basis the two graphs in each branch differ by twice the operator rank distance, independent of the embedding.
  The \(e_j\) copies of the target over each fixed embedding of \(L_0\) are identical by (1).
  Mixing identical copies does not change their sum.
  Thus the change of basis is used for ranks of intersections only.
* By the [coordinate image inequality and the additional variable specialization](Yin_C_A0714_v1.md#two-reductions-of-finite-equations) there is a projection over \(R_{\mathbb Q}(G_0)\) at distance at most \(2s\varepsilon_j+1/j\) from \(P_0\).
  In particular \(P_0\) is over the rank closure on this fixed group, and graph recovery gives (2).

This proves the assertion.
It permits the [common reducing projection](Yin_C_A0714_v1.md#a-common-reducing-projection) to be used with \(P_0\) once \(g\) and \(L_0\) are fixed.
The argument supplies no bound on the height of \(P_0\), nor does it turn (1) into equality with the original element in the presence of arbitrary small nonzero idempotents.

The proof of (1) uses only finite equality partitions and an orthogonal action on the resulting Hilbert space.
The extension theorem of Hungerford was checked at statement level on 16 December 2026 UTC at the cited page, for the case of an arbitrary set of polynomials.
All uses of finite graph equations, rank preservation and specialization are as in the indicated upstream arguments.

## Current assessment

[Selected decision](#decision-reviewed-invariant-approximation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T00:40 |
| status | open |
| reason | The argument selects values in finite partitions by equality to pass from a small orbit to an invariant approximation. Check the selection at the threshold and its use for nonseparable orbits. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Approximation by an invariant with one fixed coefficient field, its rational matrix on a product and the exact size dependence in (1)–(3). |
| argument | [Commutative intersection](#action-on-the-commutative-intersection) | Graph action on the rank closure and preservation of equality idempotents. |
| argument | [Selection](#a-fixed-element-near-a-uniformly-small-orbit) | Orthogonal action, partitions, threshold, rank convergence and invariance. |
| argument | [Embeddings](#extension-of-embeddings-and-the-rational-matrix) | Applying the fixed parameter construction after invariant approximation. |
| dependency | [C714](Yin_C_A0714_v1.md#graph-transport-in-rank-distance) | Graph transport and the [fixed matrix construction](Yin_C_A0714_v1.md#the-fixed-matrix-on-a-torus) without the part using the field assumption. |
| dependency | [C476](Yin_C_A0476_v1.md#statement) | Part 2 for the same group under its determinant bound. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Relative inverses in rank closures. |
| support | [Hungerford](../literature/pdf/Hun74.pdf#page=286) | Theorem V.3.8 on extending isomorphisms to splitting fields. |

### Decision reviewed-invariant-approximation

| Field | Value |
| --- | --- |
| date | 2026-12-16T00:53 |
| status | proved |
| reason | The equality partitions and uniform displacement give an invariant rank limit, without any countability condition on the action. The matrix reduction in C714 then applies for this approximation with no field hypothesis. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Approximation by an invariant with one fixed coefficient field, its rational matrix on a product and the exact size dependence in (1)–(3). |
| argument | [Commutative intersection](#action-on-the-commutative-intersection) | Graph action on the rank closure and preservation of equality idempotents. |
| argument | [Selection](#a-fixed-element-near-a-uniformly-small-orbit) | Orthogonal action, partitions, threshold, rank convergence and invariance. |
| argument | [Embeddings](#extension-of-embeddings-and-the-rational-matrix) | Applying the fixed parameter construction after invariant approximation. |
| dependency | [C714](Yin_C_A0714_v1.md#graph-transport-in-rank-distance) | Graph transport and the [fixed matrix construction](Yin_C_A0714_v1.md#the-fixed-matrix-on-a-torus) without the part using the field assumption. |
| dependency | [C476](Yin_C_A0476_v1.md#statement) | Part 2 for the same group under its determinant bound. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Relative inverses in rank closures. |
| support | [Hungerford](../literature/pdf/Hun74.pdf#page=286) | Theorem V.3.8 on extending isomorphisms to splitting fields. |
| support | [Bekka, de la Harpe and Valette](../literature/pdf/BHV08--draft-2007.pdf#page=394) | Exercise C.6.6(i) and Theorem C.1.4 for equivalence relation vectors and the positive kernel construction. The proof of Proposition 1.1.5 uses the invariant minimum. |
| support | [Hörmander](../literature/pdf/Hor89.pdf#page=37) | Theorem 2.3.5, (2.3.3) on the closest point of a closed convex set, used here at zero. |
| review | [R668](../audits/reviews/Yin_R_A0668_v1.md#finding) | All quantifiers of (1)–(3), with size possibly increasing as the required accuracy increases. |
