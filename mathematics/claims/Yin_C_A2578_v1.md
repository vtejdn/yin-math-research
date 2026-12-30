---
author: Yin
---

# Relative maximality and filtrations for tracial crossed products without rank denominators

I obtained this comparison on 30 December 2026 UTC for Yin on the mixed rank test of [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
With one fixed group and one varying integral matrix tuple the ranks can be tested after taking a limit on the second factor.
The [test in C2502](Yin_C_A2502_v1.md#statement) uses a finite rank denominator for its step through a regular group algebra.
Here the other factor can have diffuse ranks, even when the groups in that step have unbounded finite subgroups.
The comparison uses all Sylvester ranks above the analytic one.
The main point is to recover projections over a subgroup from the greatest rank on two copies, instead of using stable flatness as in [C1443](Yin_C_A1443_v1.md#passing-to-the-copies-at-a-fixed-quotient).

## Statement

### Groups and crossed products

Let \(\mathcal F\) be the smallest class of discrete groups containing the trivial group and closed under the following operations.

* Take a group acting on a nonempty set with stabilizers in the class, if for every finite \(S\) containing the identity and every \(\varepsilon>0\) there is a nonempty finite set \(F\) of points with \(|SF|\le(1+\varepsilon)|F|\).
* Take a group acting without inversions on a tree with vertex stabilizers in the class.
* Take extensions and directed unions of subgroups in the class.

This includes all amenable groups by their actions on themselves, using the Følner definition.
Graph edge groups can be arbitrary subgroups of their incident groups.
No assertion is needed that \(\mathcal F\) contains all locally indicable groups.

Take a finite von Neumann algebra with a faithful normal tracial state, a bounded unital complex star subalgebra \(A\), and unitaries \(u_g\) indexed by a discrete group \(G\).
Assume
\[
  u_e=I,\qquad
  u_g A u_g^*=A,\qquad
  u_g u_h u_{gh}^*\in A,\qquad
  \tau(a u_g)=0\quad(a\in A,\ g\ne e).
\]
Thus we allow a unitary twist with coefficients in \(A\).
For \(H\le G\) put \(A_H=\sum_{h\in H} A u_h\) using finite sums, \(M_H=W^*(A_H)\), and let \(E_H\) be the following subring of affiliated operators.
Start with \(A_H\) inside \(L^0(M_H)\), take the star-regular closure and then the rank closure.
Ranks \(r\) and dimensions use the trace summed on matrix diagonals.
Compare normalized Sylvester matrix ranks on all finite rectangular matrices, with the usual conventions of [C679](Yin_C_A0679_v1.md#statement).

Suppose \(N\lhd G,\ G/N\in\mathcal F\).
Then
\[
 \boxed{\quad r\le\rho\text{ on }A_G,\qquad
         \rho=r\text{ on }A_N
                      \quad\Longrightarrow\quad \rho=r\text{ on }A_G .\quad}     \tag{1}
\]
There is no assumption of a tracial realization of \(\rho\).
For \(G/N\) acting without inversions on a tree with vertex stabilizers in \(\mathcal F\), the greatest rank with the analytic restrictions at the vertex preimages equals the analytic one.
In this assertion comparison from below is unnecessary.

### Subgroups and projections

Say the filtrations agree for \(H\le G\) with these coefficients if for every matrix projection \(P\) over \(M_H\) and \(0<t<1\) the largest maximizers of
\[
                    \dim(P\wedge W)-t\dim W                            \tag{2}
\]
over projections \(W\) of the same size over \(E_H\) and \(E_G\) coincide.
We use [C984 (1)–(2)](Yin_C_A0984_v1.md#conditional-spectral-projections) for existence, including the convention at a jump.
An inclusion of tracial von Neumann algebras here is normal and preserves all affiliated operations and ranks.
The closure and projection conventions are those of [C987](Yin_C_A0987_v1.md#the-edge-formulas-and-the-two-domains).

Under the same quotient hypothesis, for **every** \(H\le G\),
\[
 \boxed{\quad
     \text{agreement for } H\le G
             \quad\Longleftrightarrow\quad
     \text{agreement for } H\cap N\le N .\quad}                       \tag{3}
\]
In particular there is agreement if \(N\le H\), also for every subgroup of \(G\in\mathcal F\) with the original coefficient algebra \(A\).
In any case of agreement,
\[
                     E_G\cap L^0(M_H)=E_H .                           \tag{4}
\]
For \(A=\mathbb C\) and ordinary group unitaries, (1) and (3) have no need of the finite denominators in [C2497](Yin_C_A2497_v1.md#statement) and C1443 on the indicated class.
The conclusion (4) uses **rank closures**.
We do not infer stable flatness, integer ranks, or determinant class.

## Argument

### Cosets for a single matrix

First take \(H\le G\) arbitrary and suppose \(r\le\rho\) on \(A_G\).
Let \(X\) have \(m\) rows and \(n\) columns, with its finite set of group labels contained in \(S\ni e\).
For finite nonempty \(F\subset G/H\) choose representatives \(g_c\in c\) for \(c\in SF\).
Use the row \(J=[u_{g_c} I_n]_{c\in F}\), and \(K=[u_{g_c}I_m]_{c\in SF}\).
There is a matrix \(C\) over \(A_H\) from sites \(F\) to \(SF\) with \(XJ=K C\).
Indeed the term \(a u_s\) in an entry sends site \(c\) to \(sc\) with coefficient \(u_{g_{sc}}^* a u_s u_{g_c}\), which belongs to \(A_H\) by normalization and the twist.
We have
\[
        0\le \rho(X)-r(X)
           \le \frac{r(C)}{|F|}-r(X)+\rho(C)-r(C)
           \le \frac{|SF|-|F|}{|F|}\,r(X)+\rho(C)-r(C).               \tag{5}
\]

For the first upper bound use the algebraic matrix
\[
                     \begin{pmatrix} C&0\\J&I_n\\0&X \end{pmatrix}.
\]
Its \(\rho\)-rank is at least \(\rho\binom C J+\rho(X)\) by the block triangular inequality.
Subtracting \(X\) times the middle row from the bottom and adding \(K\) times the top gives a zero bottom row.
Column elimination then gives exactly \(\rho(C)+n\).
Consequently
\[
              n-\rho(X)\ \ge\
                 r\binom C J-r(C)-\big(\rho(C)-r(C)\big).
\]
For the analytic rank, the first difference on the right is \(r(JP_C)\), where \(P_C\) projects onto \(\ker C\), by restriction to the kernel.
Now \(J P_C J^*\le |F|I_n\) and its summed trace is \(\dim P_C\).
For the trace, a term \(u_{g_c}b u_{g_d}^*\) with \(b\in M_H\) has trace zero for \(c\ne d\), first for finite sums by the distinct left cosets and then by trace Hilbert space density.
This gives \(r(JP_C)\ge\dim P_C/|F|\), proving the first upper estimate.

For the other one, \(L^2(M_G)\) is the orthogonal sum of \(u_{g_c}L^2(M_H)\) over the left cosets.
In these coordinates \(C\) is the full restriction of \(X\) to the indicated input sites.
The projection onto its closed image is dominated on the output sites by the compression of the range projection of \(X\).
The trace of that compression is \(|SF|r(X)\).
Indeed the trace vectors there are \(u_{g_c}\) in each output coordinate, and the original projection acts by left multiplication, so traciality gives the same diagonal sum at each site.
These compressed blocks belong to \(M_H\) since they commute with the right \(M_H\)-action in its trace representation, or by compressing the finite sums and taking weak limits.
Thus \(r(C)\le |SF|r(X)\), completing (5).
This adapts the finite coset comparison of [C134](Yin_C_A0134_v1.md#finite-coset-matrices) and the folding of [C1384](Yin_C_A1384_v1.md#recovering-the-trace-of-the-kernel-on-cosets) to ranks without a state on the kernel projections.

### Graphs with coefficients

For a fixed group \(Q\), consider the assertion that (1) holds in every such system with quotient \(Q\).
It suffices to prove this with the acting group equal to \(Q\) and trivial normal subgroup.
Indeed \(A_G\) is a crossed product over \(A_N\) with the unitaries of a section of \(G/N\).
Take the identity representative at the identity coset.
Normality gives the normalization, the product corrections are unitaries in \(A_N\), and the trace rule holds outside the identity coset.

We record the graph implication that we use.
For an action of a group on a tree without inversions, take the tracial crossed products of the vertex and edge stabilizers with the same base algebra.
Use conjugated embeddings at the incidences.
If the filtrations agree at every edge inclusion, the greatest rank with the prescribed analytic vertex ranks is the analytic rank on the whole crossed product.
Here and below we use the group tree presentations and subgroup actions of [C399 v3](Yin_C_A0399_v3.md#classes-and-tree-actions).

In detail, choose vertex lifts along a spanning tree and orient the remaining edges.
The edge algebras embed by the subgroup inclusions at one end and by conjugation by the representative unitary at the other, in the convention that the stable unitary carries the terminal copy to the initial one.
This uses conjugation also on the coefficient algebra.
The unitary on the tree is the identity.
Each image is the crossed product for the corresponding incident subgroup because all changes of homogeneous units in a given degree are by unitaries of the base algebra.
The graph ring maps onto the crossed product since the vertex groups and stable letters generate, and any corrections in multiplying representatives lie in the base.
Its analytic rank is the reduced one of [C839](Yin_C_A0839_v1.md#a-loop-and-a-graph).
Indeed the expectation onto a subgroup keeps just its degrees by orthogonality.
At a centered return, finite sums retain no term on the corresponding edge subgroup.
Each reduced closed path of positive length therefore yields only degrees outside the initial vertex group by the group normal form.
Bounded approximation in trace square norm followed by subtracting the edge expectations gives the same reduced trace rule on the von Neumann algebras.
This determines the tracial law, including ranks by spectral calculus.
For a finite graph, [C987 (3)](Yin_C_A0987_v1.md#an-estimate-at-one-trial) identifies the greatest rank with this rank because the conditional projections agree.
Any competing rank on the crossed product pulls back to the graph ring.
For an infinite graph use finite connected subgraphs with the needed paths in the spanning tree.
Each finite list of expressions is covered, as in [C983](Yin_C_A0983_v1.md#general-matrices-and-the-value-on-subgraphs).

For a single amalgamation along a common subgroup the algebraic graph map is also injective.
In fact, in each vertex group choose representatives of the left cosets of the common subgroup including the identity representative.
The vertex algebra is a free right module over the edge algebra on the corresponding unitaries.
Expand successive factors from the left, passing the edge coefficients to the right, and shorten whenever the identity representative occurs.
This spans the graph ring by alternating products of nonidentity representatives followed by a coefficient over the edge, including the empty product.
Their group degrees before the last coefficient represent distinct left cosets in the amalgam by the group normal form.
Consequently these products are independent over the edge algebra in the crossed product, proving injectivity.

### Recovering a projection by comparing two copies

Take a group \(L\) with subgroup \(H\).
Use the same coefficient system on two copies of \(L\) amalgamated over \(H\), pulled back by the fold.
For clarity, for any homomorphism \(f:G'\to G\) this pullback has base \(A\otimes I\) and unitaries
\[
                          u_{f(g)}\otimes\lambda_{G'}(g)
\]
in the spatial tensor product with the group von Neumann algebra of \(G'\).
This realizes all the required relations and the trace rule.
On subgroups on which \(f\) is injective the corresponding tracial systems are identified with those at the images, since the finite sums have the same joint moments.
Such trace identifications give normal isomorphisms on the generated algebras by the induced trace Hilbert space unitaries, and preserve operations on affiliated matrices.

Suppose that on the double \(L*_H L\) the greatest rank with the analytic restrictions on both copies equals the analytic rank.
We claim that any projection over \(E_L\) belonging to the matrix algebra over \(M_H\) is over \(E_H\).
First take an arbitrary projection \(X\) of size \(n\) over the star-regular closure of \(A_L\), before rank closure.
Write \(X_1,X_2\) for its images on the two copies.
Then
\[
     \dim(X_1\wedge X_2)
        = \max_{W\ \mathrm{over}\ E_H}
                   \big(2\dim(X\wedge W)-\dim W\big),                \tag{6}
\]
over projections of size \(n\).
Here meets on the right are taken in \(M_L\).

Indeed choose equations \(B y+C z=0\) over \(A_L\), with \(n\) retained coordinates \(y\) and \(b\) witness coordinates \(z\), whose projected solution space on affiliated columns is the range of \(X\).
This is [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns), by using the graph of \(X\) with unrestricted input.
It continues to work after inclusion into the double, since the projections of kernels and ranges defining the projected system are preserved under the normal embeddings.
Take the single matrix of both systems, with common \(y\) and separate \(z_1,z_2\).
Its analytic nullity is
\[
                     \dim(X_1\wedge X_2)+2(b-r(C))
\]
by projecting onto the \(y\) coordinates.
To use the greatest rank formula of [C987 (2)](Yin_C_A0987_v1.md#two-ranks-on-one-presentation), use the common edge for \(y\) and attach an extra leaf at each vertex by an identity amalgamation for the private variables.
The new edges have width \(b\), with coefficient \(C\) in the corresponding copy and zero at the new leaf.
This does not change the ring or its allowed ranks.
The edge trials for the private variables may be the full spaces, since enlargement increases the trial dimension by at least the increase in image dimension.
For the common trial \(W\) over \(E_H\) the image dimension at each vertex is
\[
                r(C)+\dim W-\dim(X\wedge W).
\]
In fact modulo the range of \(C\) the kernel of \(B\) on \(W\) is precisely the intersection with the projected solution space.
Thus the greatest rank gives nullity equal to the right side of (6) plus \(2(b-r(C))\).
The graph map here is an isomorphism by the single amalgamation calculation.
The hypothesis proves (6).

Now let \(P\) be a projection over \(E_L\) with entries in \(M_H\).
Take \(X\) as above with \(r(X-P)\le\varepsilon\), using projection approximation in [C987](Yin_C_A0987_v1.md#the-edge-formulas-and-the-two-domains).
The two images of \(P\) are the same, so \(r(X_1-X_2)\le2\varepsilon\).
For projections \(U,V\) the rank of their difference is
\[
                   r(U-V)=\dim U+\dim V-2\dim(U\wedge V).
\]
Indeed the kernel consists of the common range and the common orthogonal complement, by writing any kernel vector as its equal projection and its orthogonal remainder.
For a maximizing \(W\) in (6) this gives
\[
          r(X-W)=\dim X-\dim(X_1\wedge X_2)
                    =\tfrac12 r(X_1-X_2)\le\varepsilon.
\]
It follows that \(P\) is over \(E_H\) by rank closedness.
This argument uses neither attainment before rank closure nor a retraction of modules over an Artinian ring.

### Agreement from relative maximality of the quotient

Assume the fixed-quotient assertion (1) for \(Q\), allowing arbitrary tracial coefficient systems.
Take \(G/N=Q\) and suppose that the filtrations agree for \(K=H\cap N\le N\).
We prove agreement for \(H\le G\).

Use
\[
                    \Omega=*_{H,\,i\ge1}G_i,\qquad
                    f:\Omega\to G,\quad
                    V=\ker(\Omega\xrightarrow{f}G\to Q)
\]
with \(f\) the identity on the copies, and pull back the coefficient system.
The following argument works for any countably infinite list of copies.
Every rank above the analytic one that is analytic on each \(A_{G_i}\) agrees with the analytic one on \(A_V\).
Indeed \(V\) acts on the Bass–Serre tree of the amalgam, and at a lifted incidence its subgroups are a simultaneous conjugate of
\[
                         K\ \le\ N_i,
\]
by normality and the restriction of the quotient map to each copy.
Use the tree of copies with common edges \(H\) as in C1443.
Conjugation by the corresponding homogeneous unitary transports the crossed products and the filtrations, including the coefficient algebra.
The rank restrictions on the vertex algebras are analytic by conjugation invariance of both ranks.
The graph implication therefore applies to \(V\).
Now \(\Omega/V=Q\) gives equality of the two ranks on \(A_\Omega\) by the hypothesis for \(Q\).

In particular in the double \(\Omega*_H\Omega\) every rank above the analytic one agreeing on the two large vertex algebras is analytic, since the group is just an amalgam of countably many copies with the same pullback.
The greatest rank exists by [C983](Yin_C_A0983_v1.md#compatible-ranks-and-the-graph-ring) and the isomorphism for one amalgamation, and it dominates the analytic one.
Consequently the projection conclusion of (6) applies with \(L=\Omega\).

For an input projection \(P\) over \(M_H\), take the largest maximizer of (2) over \(E_\Omega\).
It is fixed by all finite permutations of the copies.
Indeed these preserve the representation data by the fold, including the trace, and fix \(M_H\) pointwise.
An element of \(\Omega\setminus H\) has infinite orbit because its nonempty list of copy indices in reduced form can be moved to disjoint lists.
The orthogonal Fourier spaces of \(L^2(M_\Omega)\) are copies of \(L^2(W^*(A))\) indexed by these group elements, permuted with the indices.
The bounded entries of the maximizing projection have square summable coefficients and therefore vanish outside the degrees of \(H\).
This puts them in \(M_H\), by the trace preserving expectation or its action as orthogonal projection.
By the preceding paragraph the maximizer belongs to the matrix ring over \(E_H\).
It must thus be the largest maximizer also on \(E_G\) in the first copy and on \(E_H\), proving the forward passage from \(K\le N\) to \(H\le G\).

### Induction and the reverse passage

Construct \(\mathcal F\) in stages by the displayed operations, taking unions of earlier stages at limit ordinals.
Each stage is closed under subgroups.
For actions on sets simply restrict the action with the same finite-set condition, intersecting stabilizers.
For trees use the same tree with the restricted action.
For extensions take the intersection with the kernel and the image in the quotient, and for directed unions take intersections.
This construction gives the smallest class since the data for each single operation form a set.

Prove the assertion (1) for a fixed quotient by induction, in the version with that group \(Q\) acting over the base algebra \(A\).
It is immediate for the trivial group.
For an action on a set as in the first operation, the candidate rank and the analytic one coincide on every stabilizer algebra by induction.
Given \(S\) and \(\varepsilon\), one orbit meeting the finite set has expansion at most \(1+\varepsilon\) on its part, by taking a weighted average over the orbits.
Identify that orbit with the cosets of a point stabilizer.
Apply (5) with \(\rho(C)=r(C)\) and let \(\varepsilon\) tend to zero.
Directed unions follow by finite supports, and extensions by applying (1) first to the normal subgroup over the base algebra and then with its crossed product as the new base.

For a tree, the candidate rank agrees on all vertex algebras by induction.
At each incidence apply the passage just proved for the vertex group with **trivial** kernel, and subgroup the incident edge group.
The hypothesis on the intersection with the kernel is agreement for the identity inclusion.
Thus all the incidences have agreement.
The graph implication proves equality on the whole group.
It proves also the assertion about the greatest rank with the vertex restrictions, including an action pulled back from a quotient by \(N\) when the vertex groups in that quotient belong to \(\mathcal F\).
In that case take \(A_N\) as base and the preimages of the vertex and edge groups.
This finishes the induction.

We have now proved one direction of (3).
Conversely, for \(K=H\cap N\) we have agreement for \(K\le H\), since \(H/K\le Q\) is in \(\mathcal F\) and the kernel inclusion in this application is the identity.
Agreement for \(H\le G\) then gives it for \(K\le G\) by comparing the largest maximizers at the same \(P,t\).
For inputs over \(M_K\) this also gives agreement at the intermediate \(E_N\), proving (3).

Finally if a projection over \(E_G\) is in the matrix ring over \(M_H\), take that projection as \(P\) in (2).
It is the unique maximizer over \(E_G\), since the loss at \(W\) is
\[
       (1-t)\big(\dim P-\dim(P\wedge W)\big)
                   +t\big(\dim W-\dim(P\wedge W)\big).
\]
Thus agreement puts it over \(E_H\).
For any \(x\in E_G\cap L^0(M_H)\), apply this to the projection onto the graph of \(x\).
Its upper left and lower left entries are \((I+x^*x)^{-1}\) and \(x(I+x^*x)^{-1}\), which belong to \(E_H\).
Right division of the second by the first recovers \(x\) there by star regularity.
This proves (4).

### Comparison with earlier inputs

The finite section argument uses the one-sided comparison on all matrices, while C1384 uses a compatible tracial state on graph projections.
For amenable normal extensions compare the canonical extension problem in [JL21](../audits/literature/JL21/Yin_U001.md#the-applicable-interface).
A search for maximal Sylvester ranks on coamenable subgroups and amenable crossed products also returned that source.
I use no new theorem from that search.
The key extra calculation for the tree induction is (6), which only uses one amalgamation and equations on affiliated columns.
The test for the logarithmic questions still requires ruling out the joint rank increase for the actual scalar tuple of a proposed residual or finding such an increase.

## Current assessment

[Selected decision](#decision-reviewed-crossed-products)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T17:15 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Relative maximality, graph ranks, subgroup filtrations and intersections in rank closure for the stated tracial systems. |
| argument | [Argument](#argument) | Coset compression, double of the amalgam, descent of projections and induction through the group operations. |
| dependency | [C399 v3](Yin_C_A0399_v3.md#decision-reviewed-relative-graph-quotients) | Tree presentations, vertex and edge stabilizers, actions of subgroups. |
| dependency | [C839](Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Reduced tracial graph path criterion in the computation with coefficients. |
| dependency | [C983](Yin_C_A0983_v1.md#decision-reviewed-graph-maximum) | Greatest rank with compatible vertex restrictions and reduction to finite subgraphs. |
| dependency | [C984](Yin_C_A0984_v1.md#decision-reviewed-conditional-refinement) | Largest maximizer for a projection and a rank-closed star-regular algebra. |
| dependency | [C987](Yin_C_A0987_v1.md#decision-reviewed-incidence-defect) | Rank comparison by the conditional projections, greatest rank formula on the double, projection approximation and rank closure. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Finite projected systems for actual regular expressions on affiliated columns. |
| support | [C679](Yin_C_A0679_v1.md#decision-reviewed-greatest-extension) | Sylvester rank conventions. |
| support | [C134](Yin_C_A0134_v1.md#decision-coamenable-annihilators) | Earlier finite coset estimate. |
| support | [C1384](Yin_C_A1384_v1.md#decision-reviewed-compressions) | Earlier state comparison. |
| support | [C1443](Yin_C_A1443_v1.md#decision-reviewed-quotient-filtrations) | Permutation argument and comparison with finite denominators. |
| support | [C2497](Yin_C_A2497_v1.md#decision-reviewed-relative-maximality) | Earlier relative maximality under a denominator hypothesis. |
| support | [C2502](Yin_C_A2502_v1.md#decision-reviewed-scalar-distance) | Mixed rank motivation. |
| support | [JL21](../audits/literature/JL21/Yin_U001.md#the-applicable-interface) | Background on the canonical extension question only. |

### Decision reviewed-crossed-products

| Field | Value |
| --- | --- |
| date | 2026-12-30T17:19 |
| status | proved |
| reason | The double gives the rank distance to the smaller projection lattice, which suffices for the induction without a rank denominator. I made the closed path convention of the reduced trace computation explicit after the review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Relative maximality, graph ranks, subgroup filtrations and intersections in rank closure for the stated tracial systems. |
| argument | [Argument](#argument) | Coset compression, double of the amalgam, descent of projections and induction through the group operations. |
| dependency | [C399 v3](Yin_C_A0399_v3.md#decision-reviewed-relative-graph-quotients) | Tree presentations, vertex and edge stabilizers, actions of subgroups. |
| dependency | [C839](Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Reduced tracial graph path criterion in the computation with coefficients. |
| dependency | [C983](Yin_C_A0983_v1.md#decision-reviewed-graph-maximum) | Greatest rank with compatible vertex restrictions and reduction to finite subgraphs. |
| dependency | [C984](Yin_C_A0984_v1.md#decision-reviewed-conditional-refinement) | Largest maximizer for a projection and a rank-closed star-regular algebra. |
| dependency | [C987](Yin_C_A0987_v1.md#decision-reviewed-incidence-defect) | Rank comparison by the conditional projections, greatest rank formula on the double, projection approximation and rank closure. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Finite projected systems for actual regular expressions on affiliated columns. |
| support | [C679](Yin_C_A0679_v1.md#decision-reviewed-greatest-extension) | Sylvester rank conventions. |
| support | [C134](Yin_C_A0134_v1.md#decision-coamenable-annihilators) | Earlier finite coset estimate. |
| support | [C1384](Yin_C_A1384_v1.md#decision-reviewed-compressions) | Earlier state comparison. |
| support | [C1443](Yin_C_A1443_v1.md#decision-reviewed-quotient-filtrations) | Permutation argument and comparison with finite denominators. |
| support | [C2497](Yin_C_A2497_v1.md#decision-reviewed-relative-maximality) | Earlier relative maximality under a denominator hypothesis. |
| support | [C2502](Yin_C_A2502_v1.md#decision-reviewed-scalar-distance) | Mixed rank motivation. |
| support | [JL21](../audits/literature/JL21/Yin_U001.md#the-applicable-interface) | Background on the canonical extension question only. |
| review | [R2557](../audits/reviews/Yin_R_A2557_v1.md#finding) | Independent review of the entire comparison, including the block inequality, graph rings, projection recovery and all induction steps. |
