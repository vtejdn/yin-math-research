---
author: Yin
---

# An algebraic equation on a large projection from one approximation in the tracial 2-norm

On 16 December 2026 UTC I investigated the [use of finite central components](../strategies/Yin_S_A0045.md#next-tests) for [A0005](../tasks/Yin_T_A0005_v1.md#contract), [A0007](../tasks/Yin_T_A0007_v4.md#contract) and [A0008](../tasks/Yin_T_A0008_v2.md#contract).
The algebra of one level need not be central at another level.
An approximation to a graph that commutes with the abelian subgroup need not commute with the coefficients of a polynomial on the chosen level.
I apply the height estimate to the **kernel of the recurrence** before the final row.
Its dimension is one regardless of the polynomial degree.
This permits simultaneous tests at the embeddings in [C718](Yin_C_A0718_v1.md#matrices-at-all-embeddings) without requiring the coefficients to commute with the approximation.

## Statement

Let \(G\) be a discrete group satisfying \(D(G)\), the nonnegative logarithmic Fuglede–Kadison determinant bound for integral matrices over \(G\) with zero omitted.
Use left convolution, canonical trace \(\tau\), its unnormalized matrix extension \(\operatorname{tr}\) and the corresponding logarithm \(\mathcal P\).
Write \(M_G\) for the group von Neumann algebra, \(U_G\) for its affiliated algebra, \(E_K(G)\) for the rank closure of the actual regular closure of \(KG\) in \(U_G\), and \(k=\overline{\mathbb Q}\).
Take a subgroup \(A\le G\) and put
\[
                        J=M_A'\cap M_G,\qquad Z=Z(J).
\]
Fix a contraction \(f\in E_{\mathbb Q}(G)\cap Z\).

For every \(0<\delta<1\) there is \(\beta>0\) with the following property.
Take **any** algebra \(\mathcal B\subseteq J\) as in [C718 (1)](Yin_C_A0718_v1.md#statement-at-one-level), even with different groups in its finite data.
Suppose
\[
                  \|f-b\|_2<\beta\qquad\text{for some }b\in\mathcal B ,
                                                                    \tag{1}
\]
where \(\|\cdot\|_2\) uses \(\tau\).
Then there is a polynomial
\[
        P(Y)\in(\mathcal B\cap kG)[Y],\qquad
                   \operatorname{rk} P(f)<\delta,                    \tag{2}
\]
which is **not identically zero on any component** of C718 (1).
In particular its zero projection \(p\) on \(f\) is over \(E_k(G)\), has \(\tau(p)>1-\delta\) and commutes with \(f\) and \(\mathcal B\).
The leading nonzero coefficient on each component is invertible there in the affiliated algebra, so on \(p\) the relation can be taken monic over the product of the component fraction fields.
There is no bound here on its degree, the orders of the finite subgroups or the complexity of \(b\).
For \(A\) in the definition of \(J\) we do not need commutativity.
The prescribed commutative algebra \(\mathcal B\) and the centrality of \(f\) are essential to the argument.

## A graph of finite height

Use [C676, condition 2](Yin_C_A0676_v1.md#statement) for a height \(h\) on the subspaces over the actual regular closure over \(\mathbb Q\).
Write \(d(W)=\operatorname{tr}P_W\), and use distance \(\rho(V,W)=\operatorname{rk}(P_V-P_W)\) for projections of the same size.
On the subspaces over \(E_{\mathbb Q}(G)\) take the lower semicontinuous extension \(\bar h\) by infima over rank balls as in [C712](Yin_C_A0712_v1.md#a-number-field-and-its-subspaces), now without a field extension.
Approximations exist by [C417](Yin_C_A0417_v1.md#operations-and-limits).
The same proof by approximating two subspaces separately proves submodularity.
The extension is unchanged by complements and by simultaneous translations by group elements, and satisfies
\[
        \bar h(W^{\oplus n})\le n\bar h(W),\qquad
        \bar h(\ker(T|_W))+\bar h(TW)
                       \le\bar h(W)+\mathcal P(TP_W)                \tag{3}
\]
for finite \(\bar h(W)\) and rectangular integral \(T\).
The first bound uses repeated approximations.
For the second, kernels inside the input and closed images are rank continuous by C417, and \(\mathcal P\) on the right is upper semicontinuous on these approximations by [C712](Yin_C_A0712_v1.md#the-determinant-inequality-on-the-closure).
Indeed rank and trace \(2\)-norm converge under the fixed norm bound, so one can truncate below and subtract the kernel contribution.
Thus finite height passes to intersections, joins, complements, coordinate images and coordinate inclusions.
The coordinate matrices and permutations in the last assertions have norm at most one.

Fix a small \(\epsilon>0\).
The graph \(W_f\) of \(f\) is over \(E_{\mathbb Q}(G)\) and invariant under diagonal left translation by \(A\).
There is an invariant \(Y\) with finite \(\bar h\) and \(\rho(Y,W_f)<\epsilon\).
Use [C712 (5)](Yin_C_A0712_v1.md#exact-invariance-of-the-approximants), minimizing \(\bar h(Y)+M\rho(Y,W_f)\) on the rational rank closure for large \(M\).
The proof uses the largest minimizer obtained by tail joins, lower semicontinuity and the existence of an actual approximation within \(\epsilon/2\), all valid for these rational subspaces.

We can make \(Y\) a graph.
Remove its vertical part \(V=Y\cap(0\oplus \ell^2(G))\) by intersecting with \(V^\perp\).
On the orthogonal complement of the closed first-coordinate image of \(Y\), adjoin the horizontal subspace there.
The result is the graph \(W_g\) of a densely defined closed affiliated operator \(g\) with no vertical part.
It still has finite \(\bar h\) and is invariant.
In particular \(g\in U_J\), the affiliated algebra of \(J\), by commutation of its graph projection with \(A\).
For example recover \(g\) from a pair of blocks of that projection by taking the lower left block times the relative inverse of the upper left block.
Put \(a=d(Y\cap W_f)\).
The removed dimension is at most \(d(Y)-a\), since \(W_f\) has zero vertical part.
The added dimension is at most \(1-a\) by injection of the first coordinate on the intersection.
The sum is at most \(\rho(Y,W_f)\) by the dimension formula.
Thus \(\rho(W_g,W_f)<2\epsilon\) and
\[
             \operatorname{rk}(g-f)<\epsilon,\qquad
             q=P_{\ker(g-f)}\in J,\qquad qf=fq .                    \tag{4}
\]
Here the graphs both have dimension one and their intersection is the graph on the kernel of the difference, using affiliated columns as in [C699](Yin_C_A0699_v1.md#the-formula-with-three-copies).
Centrality of \(f\) in \(J\) supplies the last equality.
No commutation of \(q\) with \(\mathcal B\) is asserted.

## Restricting to the recurrence

For \(d\ge1\) take the subspace \(Z_d(g)\) of \(W_g^{\oplus d}\) cut out by
\[
                 y_j=x_{j+1}\qquad (0\le j<d-1)
\]
in its pairs \((x_j,y_j)\).
The defining rows together have norm at most \(\sqrt2\).
Consequently (3) gives
\[
       \bar h(Z_d(g))\le C_0 d,\qquad C_0=\bar h(W_g)+\log 2.        \tag{5}
\]
On affiliated columns the recurrence prescribes all coordinates as successive powers of \(g\) applied to \(x_0\).
The resulting column has first entry the identity and hence image dimension one.
This uses the kernel and image correspondence in [C516 (3)](Yin_C_A0516_v1.md#a-single-graph-for-both-tails), or just the identities for the range and kernel of an affiliated matrix given by its relative inverse.
The same is true of \(Z_d(f)\).
For every \(j\ge0\), \(g^j q=f^j q\) by (4) and induction.
The columns on \(q\) therefore give a common subspace of dimension \(\tau(q)>1-\epsilon\).
In particular
\[
                         \rho(Z_d(g),Z_d(f))\le2\epsilon             \tag{6}
\]
independently of \(d\).

For every rectangular \(T\) over \(\mathbb Z[i]G\) on \(n\) copies of \(Z_d(g)\) we have
\[
                 \mathcal P(TP_{Z_d(g)^{\oplus n}})
                                        \ge -C_0 dn.
\]
Indeed replace \(T=A_1+iA_2\) by the integral two-by-two block matrix with rows \((A_1,-A_2)\), \((A_2,A_1)\) on twice the copies.
Apply (3) and (5).
A fixed scalar unitary diagonalizes the block matrix into \(T,\overline T\) on identical domain projections.
The two logarithms agree since complex conjugation of coefficients in the group basis fixes all projections over the rational rank closure.
This follows first on rational regular expressions by the relative inverse equations and then on limits by the rank isometry.

Let \(L'\) be any fixed number field containing \(i\) and the cyclotomic field for a given level.
Let \(O'\) be an order as in [C718 (11)](Yin_C_A0718_v1.md#adjoining-coefficients-in-a-fixed-number-of-rows), with a fixed common denominator \(D\) allowed.
For any row \(T\) over \(D^{-1} O'G\) on \(2d\) coordinates, we have
\[
       \frac1s\sum_{\gamma}\mathcal P(T^\gamma P_{Z_d(g)})
                                  \ge -C_0d-C_* ,\qquad
                       s=[L':\mathbb Q(i)],                         \tag{7}
\]
where \(\gamma\) runs through the extensions of the given embedding of \(\mathbb Q(i)\).
Use the preceding inequality as C718 (10) with \(l=2d\), take one copy in (11) and one final row, with no earlier rows.
The constant \(C_*\) is independent of \(d\).
Indeed the denominator cost is on the one output row after restriction of scalars, and the domain metric need be compared on the initial support of trace at most \(s\) after restriction.
The calculation of [C718 (12)](Yin_C_A0718_v1.md#adjoining-coefficients-in-a-fixed-number-of-rows) uses only these dimensions, including when there is a kernel.
This is the reason for taking the recurrence kernel first.
The field and denominator need not be chosen until after \(C_0\).

## A polynomial small on most of the spectrum

Fix \(a_0\ge1\) and \(0<\xi<1\), to be chosen below.
Suppose
\[
       \|f-b\|_2 < e^{-20a_0}\sqrt{\xi},\qquad b\in\mathcal B .
\]
In the joint spectral algebra of \(f,\mathcal B\) let \(E\) be the event \(|f-b|>e^{-20a_0}\).
Then \(\tau(E)\le\xi\).
For a polynomial \(P=\sum_{j=0}^d p_jY^j\) use the row and the scalar function
\[
 \begin{split}
        T(P)(x,y)&=\sum_{j=0}^{d-1}p_j x_j+p_d y_{d-1},\\
        N_d(z)^2&=(1+|z|^2)\sum_{j=0}^{d-1}|z|^{2j}.
 \end{split}
\]
On \(Z_d(f)\) the singular values of this row are given by
\[
                          |P(f)|/N_d(f)                            \tag{8}
\]
with trace \(\tau\), apart from the zero extension on its domain complement.
Indeed the column of the recurrence has squared norm \(N_d(f)^2\) in spectral coordinates, and division by \(N_d(f)\) makes it isometric.
There is no assertion of injectivity in (8).

Choose \(L'\) and \(O'\) as in (7), with the denominator and order accommodating all the basis lifts of C718 (5).
For all sufficiently large \(d\) we claim a simultaneous choice of polynomial \(P\) over \(\mathcal B\cap kG\), nonzero on each component as a polynomial, with the indicated denominator for \(T(P)\) and
\[
    \left\|e^{-3a_0d\,1_E} P^\gamma(f)/N_d(f)\right\|_2
                      \le e^{-\lambda a_0 d},\qquad
           \|T(P)^\gamma\|\le e^{2a_0d}\quad\text{for all }\gamma,
                       \qquad\lambda=1/16.                         \tag{9}
\]
The superscript acts on polynomial coefficients, leaving \(f\) fixed.

Use the boxes of [C718 (6)](Yin_C_A0718_v1.md#size-of-the-invariant-spaces) with \(m=d\) and a margin allowing all shifts from \(d\) powers of \(b\).
They can be chosen invariant under the finite group of linear parts in the coefficient transports there, using the common action on the lattice before taking representatives.
For each original component separately take the unnormalized orbit basis on the full box repeated on \(1,Y,\ldots,Y^d\).
At \(\gamma\) this gives the same kind of basis on the transported component, up to phases and permutations.
At this embedding consider the linear map sending the complex coefficients in this basis to the weighted evaluation in (9) on that component.
Its norm is at most \(\exp(o(d))\) by the polynomial number of monomials, the fixed orbit sizes, \(|f|\le1\) and \(N_d(f)\ge1\).

Write \(b_i\) for the value of the original approximation \(b\) on this **transported** component \(i\).
In the complex polynomial space at this embedding use the subspace
\[
           U(x,Y)=(Y-b_i(x))^j V(x,Y),\qquad j=\lfloor d/2\rfloor ,
\]
where \(V\) uses the smaller box and \(Y\)-degree at most \(d-j\).
Its dimension is at least a quarter of the full dimension eventually by (6) of C718 and injectivity of multiplication by the monic factor.
At a given base point \(x\) on the good event, \(|b_i(x)|\le2\).
The Euclidean norm of the coefficients of \(V(x,Y)\) in \(Y\) is at most \(2^{3d}\) times that for \(U(x,Y)\).
Indeed reverse the lists through degrees \(d-j,d\) and multiply by the truncation of \((1-b_i(x)Y)^{-j}\) through degree \(d-j\).
Its sum of absolute coefficients is at most
\(2^d\sum_{l=0}^{d-j}\binom{j+l-1}{l}\le2^{2d}\) for \(j\ge1\).
Also the norm of the \(Y\)-coefficients of \(U(x,Y)\) is at most \(\exp(o(d))\) times the norm of the full coefficient vector by the monomial count.
Evaluating \(V\) at \(f\) costs at most another factor \(\sqrt{d+1}\).
The factor \(e^{-20a_0 j}\) from \((f-b_i)^j\) now makes the weighted map at most \(e^{-a_0 d}\) on this subspace for large \(d\).
On \(E\) the same bound follows from the weight alone.
This argument is pointwise on the joint spectral space and needs no expression of \(f\) as a function of \(x\).

Apply [C718 (13)](Yin_C_A0718_v1.md#simultaneous-choices-at-all-extensions-of-an-embedding) with every \(\gamma\) active, using dimension fraction \(1/4\).
The small subspaces at distinct embeddings are allowed to differ.
The nonzero vector obtained for each component is still nonzero at every embedding.
Add the lifts on the different components.
Their supports at every embedding are the permuted disjoint components.
The factor from their finite number in the first estimate and from the fixed bounds in C718 (5) in the second is absorbed in (9) for large \(d\), since (13) gives rates \(a_0/8\) and \(a_0\) respectively.
This proves (9).

## Trace estimate and choice of constants

For each \(\gamma\) put \(r_\gamma=\operatorname{rk}P^\gamma(f)\) and \(u=\lambda/2\).
By (8)–(9) the spectral mass of \(T(P)^\gamma P_{Z_d(f)}\) strictly above \(e^{-u a_0 d}\) is at most
\(\xi+e^{-\lambda a_0d}\), by the squared norm off \(E\).
By (6) and the spectral dimension comparison in [C721](Yin_C_A0721_v1.md#testing-a-root), on replacing \(Z_d(f)\) by \(Z_d(g)\) this bound increases by at most \(2\epsilon\) and the positive mass is at least \(r_\gamma-2\epsilon\).
Thus the logarithm on \(Z_d(g)\), with zero omitted, satisfies
\[
    \frac{\mathcal P(T(P)^\gamma P_{Z_d(g)})}{a_0d}
        \le -u(r_\gamma-2\epsilon)
                  +(2+u)(\xi+e^{-\lambda a_0d}+2\epsilon).          \tag{10}
\]
Indeed each positive value below or at the indicated threshold contributes at most \(-u\) after scaling, while any larger value contributes at most two.
The comparison uses just rank distance of the two projections, so requires no commutation of their common part with the row.

Choose \(\epsilon,\xi>0\) with
\[
                 2u\epsilon+(2+u)(\xi+2\epsilon)<u\delta/4 .
\]
First construct \(g\) and fix \(C_0\) using \(\epsilon\).
Choose \(a_0\ge1\) with \(C_0/a_0<u\delta/4\), and set
\(\beta=e^{-20a_0}\sqrt{\xi}\).
Only now take \(\mathcal B,b\) satisfying (1) and fix the field, denominator, boxes and \(C_*\).
Averaging (10) and using (7), we obtain
\[
       \frac{u}{s}\sum_{\gamma}r_\gamma
          \le C_0/a_0+C_* /(a_0d)+u\delta/4+(2+u)e^{-\lambda a_0d}
          <u\delta
\]
for sufficiently large \(d\).
Take \(P^\gamma\) at an embedding with \(r_\gamma<\delta\).
The coefficient symmetry of [C718](Yin_C_A0718_v1.md#the-symmetry-of-the-finite-data) keeps the resulting polynomial nonzero on every component.
This proves (2).
Its kernel projection belongs to \(E_k(G)\) by the relative inverse formula, and commutes with the stated operators by joint spectral calculus.
The leading coefficients have full support on their respective components by the Laurent polynomial test, as claimed.

The argument bounds only the measure of the exceptional part where the equation can fail.
It gives no estimate on separation between the possible values at the other points.
In particular recovering rational functions from (2) requires a separate argument.

## Current assessment

[Selected decision](#decision-reviewed-large-kernel)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T00:52 |
| status | open |
| reason | An equation can have a kernel of almost full trace. Check the use of the omitted-zero lower bound on the recurrence kernel and its independence of the degree and finite component data. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform accuracy for (1), the component condition and the kernel in (2). |
| argument | [Graph](#a-graph-of-finite-height) | Lower semicontinuous extension, invariant graph and commutation in (3) and (4). |
| argument | [Recurrence](#restricting-to-the-recurrence) | Height of the kernel of dimension one, common subspace independent of the degree and (7). |
| argument | [Polynomial](#a-polynomial-small-on-most-of-the-spectrum) | The actual singular value, weighting, control on each component and simultaneous choice. |
| argument | [Trace](#trace-estimate-and-choice-of-constants) | Counts above zero and above a threshold, (10) and the order of choices. |
| dependency | [C676](Yin_C_A0676_v1.md#statement) | Submodular nonnegative height with complements and the integral inequality. |
| dependency | [C712](Yin_C_A0712_v1.md#approximating-invariant-subspaces) | Passage to the closure and exact translation invariance by minimization. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Operations on rank limits and approximation by projections. |
| dependency | [C699](Yin_C_A0699_v1.md#the-formula-with-three-copies) | Distance of graphs. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Calculation on affiliated columns, relative inverses and subspaces. |
| dependency | [C718](Yin_C_A0718_v1.md#statement-at-one-level) | Components, symmetry, (5)–(6), [extended field tests and simultaneous lattice vectors](Yin_C_A0718_v1.md#matrices-at-all-embeddings). |
| dependency | [C721](Yin_C_A0721_v1.md#testing-a-root) | Spectral count comparison by the dimension of the kernel of the difference. |

### Decision reviewed-large-kernel

| Field | Value |
| --- | --- |
| date | 2026-12-16T00:59 |
| status | proved |
| reason | The rank error between recurrence kernels stays bounded independently of the degree. Only the single final row pays the field change cost. The simultaneous lattice construction and positive spectral counts give (2) with the choices in the stated order. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform accuracy for (1), the component condition and the kernel in (2). |
| argument | [Graph](#a-graph-of-finite-height) | Lower semicontinuous extension, invariant graph and commutation in (3) and (4). |
| argument | [Recurrence](#restricting-to-the-recurrence) | Height of the kernel of dimension one, common subspace independent of the degree and (7). |
| argument | [Polynomial](#a-polynomial-small-on-most-of-the-spectrum) | The actual singular value, weighting, control on each component and simultaneous choice. |
| argument | [Trace](#trace-estimate-and-choice-of-constants) | Counts above zero and above a threshold, (10) and the order of choices. |
| dependency | [C676](Yin_C_A0676_v1.md#statement) | Submodular nonnegative height with complements and the integral inequality. |
| dependency | [C712](Yin_C_A0712_v1.md#approximating-invariant-subspaces) | Passage to the closure and exact translation invariance by minimization. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Operations on rank limits and approximation by projections. |
| dependency | [C699](Yin_C_A0699_v1.md#the-formula-with-three-copies) | Distance of graphs. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Calculation on affiliated columns, relative inverses and subspaces. |
| dependency | [C718](Yin_C_A0718_v1.md#statement-at-one-level) | Components, symmetry, (5)–(6), [extended field tests and simultaneous lattice vectors](Yin_C_A0718_v1.md#matrices-at-all-embeddings). |
| dependency | [C721](Yin_C_A0721_v1.md#testing-a-root) | Spectral count comparison by the dimension of the kernel of the difference. |
| support | [Anantharaman and Popa](../literature/pdf/AP18.pdf#page=59) | Corollary 3.2.2 for the joint spectral algebra and §7.2 for graphs and operations. |
| support | [Jaikin-Zapirain](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Actual regular closure and matrix operations. |
| support | [Vaughan](../literature/pdf/VauND.pdf#page=4) | Theorem 3.8 for C718 (13). |
| review | [R673](../audits/reviews/Yin_R_A0673_v1.md#finding) | The full statement, including nonzero components, the available leading coefficients and (1)–(10). |
