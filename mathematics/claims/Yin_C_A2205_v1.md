---
author: Yin
---

# Exact descent and failure of a multiplication map for products with a two-generator solvable group

I obtained this project deduction for Yin on 28 December 2026 UTC on [S13](../strategies/Yin_S_A0013.md#route), [S3](../strategies/Yin_S_A0003.md#route) and [S10](../strategies/Yin_S_A0010.md#route).
It concerns the integral rank questions [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract), [A0002](../tasks/Yin_T_A0002_v2.md#contract) and complete deletion in [A0003](../tasks/Yin_T_A0003_v3.md#contract).
[C158 v2](Yin_C_A0158_v2.md#statement) relates exact supports of expectations to an algebraic tensor product.
Here the same scalar example distinguishes the trace of a projection, the trace of the support of its expectation and the complex matrix ranks available on the two groups.
We use two independent readings as in [C2197](Yin_C_A2197_v1.md#two-independent-readings), a third-order commutator and the geometric inverse of [C1079](Yin_C_A1079_v1.md#the-scalar-projection-and-the-full-kernel).

## Statement

### Three scopes

Write \(M_H=\mathcal N(H)\) for the group von Neumann algebra, \(U_H\) for its ring of affiliated operators and \(R_H\) for the actual star-regular closure of \(\mathbb CH\) in \(U_H\).
Use \(R_{\mathbb Q}(H)\) for the analogous ring with rational coefficients and \(D_{\mathbb Q}(H)\) for the division closure of \(\mathbb QH\), using actual inverses only.
Use the regular trace and sum it on matrix diagonals.
For a pair \(B\le A\) write
\[
           C(B,A)=R_A\cap U_B,\qquad
           \mu_{B,A}:R_A\otimes_{C(B,A)}U_B\longrightarrow U_A
\]
for the intersection and the algebraic multiplication map.
Write \(\mathbb E_B\) for the trace-preserving expectation and \(s\) for support of a positive operator.

Take one row.

| Question | Groups \(H\) |
| --- | --- |
| Complex integral rank on all finitely presented torsion-free groups | The single universal finitely presented torsion-free group \(U\) of [C2174](Yin_C_A2174_v1.md#two-scopes) |
| Complex integral rank on all torsion-free groups | All finitely generated torsion-free groups |
| A0002 | All finitely generated torsion-free amenable groups |

Take the family of two-generator groups \(L\) in [the construction below](#two-indices-from-three-copies-of-one-letter).
Each is a central extension of the **same marked group** by an infinite cyclic group.
Each also has an infinite cyclic quotient with nilpotent kernel of class at most three.
The groups are torsion-free and locally indicable.
Let
\[
                     J=H\times L,\qquad G=J\times\langle z\rangle
\]
with \(z\) infinite cyclic.
In each row the following universal assertions are equivalent.

1. The indicated question has a positive answer.
2. \(C(H,J)=R_H\).
3. \(\mu_{H,J}\) is injective.
4. \(\mu_{J,G}\) is injective.

For either map it suffices to test that
\[
              p\otimes(1-Q)=0,\qquad Q=s(\mathbb E_B p)               \tag{1}
\]
for scalar projections \(p\in R_{\mathbb Q}(A)\) in the indicated pair \(B\le A\).
Their products \(p(1-Q)\) are always zero.
In 2 it suffices to require \(R_{\mathbb Q}(J)\cap U_H\subseteq R_H\), and in 3 and 4 one may also balance over \(R_B\).
For the second row one may even use only projections from \(D_{\mathbb Q}\) in these scalar tests and test just \(D_{\mathbb Q}(J)\cap U_H\subseteq R_H\) in 2.
In that row the question also tests complete deletion of the local hypothesis in A0003 by [C2090](Yin_C_A2090_v1.md#statement).
These equivalences do not decide the questions.

There is a distinction between the two pairs.
Unconditionally \(C(J,G)=R_J\), so 4 tests a map for which the intersection is already known.
The first row only requires the base \(U\) to be finitely presented.
The solvable group need not be recursively presented.

### A strict increase at both operations

Under failure in a row there are a single allowed \(H\) and an oracle \(Y\) such that for every \(X\) of strictly greater Turing degree than \(Y\) there is one \(L\) with the following simultaneous properties.
Use fixed finite markings and write \(W\) for word problems.
All finite matrix ranks over \(R_H\) are computable in \(Y\), and all over \(R_G\) in \(X\), with algorithms allowed to depend on the matrix.
We have
\[
                    W_L\equiv_T W_J\equiv_T W_G\equiv_T X .
\]
There are projections
\[
          e\in R_{\mathbb Q}(J)\cap M_H,\qquad
          p_1\in R_{\mathbb Q}(J),\qquad p_2\in R_{\mathbb Q}(G)
\]
with
\[
 \begin{split}
        &\tau(e)=\tau(p_1)=\tau(p_2)\equiv_T X,\qquad e\notin R_H,\\
        &s(\mathbb E_H p_1)=s(\mathbb E_J p_2)=Q\in M_H,\qquad
               \boxed{\quad\tau(Q)\equiv_T X',\quad Q\notin R_G .\quad} \tag{2}
 \end{split}
\]
Here \(X'\) is the relative halting set.
In the second row all three input projections may use only actual inverses.
The two tensors in (1) for \(p_1,p_2\) are nonzero.
Furthermore for \(Z=\mathbb E_H p_1\) and \(Z=\mathbb E_J p_2\) one has
\[
                  \int_{(0,1]}|\log x|^\eta\,d\mu_Z(x)=\infty
                               \qquad(\eta>0).                        \tag{3}
\]
These last assertions concern an expectation, without a determinant conclusion on integral group-ring matrices.

## Argument

### Two indices from three copies of one letter

We detail the solvable group to keep just two generators, as in [the one-index construction of C2090](Yin_C_A2090_v1.md#a-family-of-solvable-factors).
Let \(T:\mathbb Z^2\to\{0,1\}\) vanish unless both indices are positive and require \(T(1,1)=1\).
Take the nonunital graded ring with free abelian groups in degrees 1, 2 and 3, with respective bases \(a_i,\ b_{ij},\ c\) for integer indices.
Use
\[
       a_i a_j=b_{ij},\qquad b_{ij}a_k=a_i b_{jk}=T(j-i,k-i)c ,
\]
with all higher products zero.
These rules give associativity by the equality on three degree-one letters, since every other triple has total degree at least four.
For this nilpotent ring \(I\) take the group \(1+I\) in its unital extension, with inverses given by finite geometric sums.
The subgroups starting in degree \(r\) have commutators with those starting in degree \(s\) starting at degree \(r+s\).
The successive quotients are free abelian.
Shift all indices by one, fixing \(c\), by an automorphism implemented by an external infinite cyclic \(v\).

Let \(x=1+a_0,\ x_i=v^ixv^{-i},\ d=1+c\).
Use \(L=L_T\) generated by \(v,x\) inside this semidirect product.
With \([u,w]=u w u^{-1}w^{-1}\), for \(i,j>0\),
\[
                         [[x,x_i],x_j]=d^{T(i,j)} .                   \tag{4}
\]
Indeed the degree-two part of the inner commutator is \(b_{0i}-b_{i0}\).
Commuting again leaves the coefficient
\[
                T(i,j)-T(-i,j-i)-T(-j,i-j)+T(i-j,-j)=T(i,j).
\]
In particular \(d\) belongs to \(L\) and is central of infinite order.
Forgetting degree three gives a fixed marked image with kernel precisely \(\langle d\rangle\).
The filtration proves the stated properties of \(L\), including amenability by solvability.
For local indicability use the first nonzero image of a nontrivial finitely generated subgroup, first in the shift and then in the degree layers, giving a nonzero finitely generated free abelian image.
A finite word can be multiplied using just finite lists and calls to \(T\), so \(W_L\equiv_T T\) by (4).

### When ranks on the base are integral

In the first two rows assume integrality, and in the last assume A0002.
Then \(H\) has integer ranks in all three cases.
For the last row the Ore and injectivity argument of [C2189](Yin_C_A2189_v1.md#the-scalar-case) places the group ring in a division ring of fractions inside \(U_H\), so elimination gives integer ranks.
Integrality passes from \(H\) to \(J\) and \(G\).
Indeed crossing a normal subgroup by an infinite cyclic quotient preserves integrality by [C136](Yin_C_A0136_v1.md#statement), since the window increments are integers converging to nullity.
For a free abelian quotient one can restrict to the preimage of a finitely generated part covering the finite support and repeat along its basis.
Apply this to the layers above in succession, using that in a free abelian layer the finite list of projected labels generates a finitely generated free abelian subgroup.
More explicitly for a subgroup of a layer one may choose the finite list within the subgroup itself.
Right cosets preserve ranks at all these restrictions.

We justify exact descent and injectivity in both pairs, using the [criterion of C158 v2](Yin_C_A0158_v2.md#statement).
For \(A=B\times V\) with \(V=L\) or \(\mathbb Z\), let \(P\) be the kernel projection of any finite complex group-ring matrix.
The kernel is generated densely by solutions on finite \(V\)-sets.
Indeed take a finite left Følner set \(F\) of inputs in \(V\), keeping all \(B\)-coordinates.
Let \(S\) contain the identity and the \(V\)-support.
The space of solutions supported there has \(B\)-dimension between
\[
         |F|\operatorname{tr}_A(P)-m |SF\setminus\bigcap_{s\in S}sF|
                       \quad\text{and}\quad |F|\operatorname{tr}_A(P) , \tag{5}
\]
with \(m\) output rows.
The compression of \(P\) has trace \(|F|\operatorname{tr}_A(P)\), dominates the projection onto supported solutions and has image closure contained in the closure of restrictions of solutions.
Restrictions solve the equations in the common interior, and the remaining rows cost at most the boundary term by dimension.
This proves (5) as in [C1092](Yin_C_A1092_v1.md#densities-of-finite-solutions-and-outputs).
The projection onto the closure of all solutions with finite support in the \(V\) coordinate is invariant under right translation, so the upper bound applied to that projection proves density by the lower bound along Følner sets.

The least base projection dominating \(P\) is \(s(\mathbb E_B P)\) by faithfulness.
It is the join of the image supports of the coordinate restrictions of these finite-window solutions at all sites, by the density just proved.
For each finite collection the projection onto its closed span has entries in \(R_B\) by the finite kernel matrices and relative inverses.
Its trace is an integer, since every matrix over \(R_B\) has rank a difference of two complex group-ring nullities by [the graph argument of C158 v2](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems).
The bounded increasing integer traces therefore attain the full trace, and the join has entries in \(R_B\).
C158 v2 now gives \(C(B,A)=R_B\) and injectivity over it.

For \(J\le G\) the intersection assertion alone holds with no hypotheses on ranks.
As in [the central variable calculation of C132](Yin_C_A0132_v1.md#argument) use Fourier transformation in \(z\).
The finite affiliated operations are fiberwise, including relative inverse since the support equations characterize it and hold almost everywhere, with the adjoint equations for selfadjoint supports.
A finite expression representing an element constant in the circle coordinate thus gives an expression over \(\mathbb CJ\) for it on any fiber of a common conull set for the finitely many steps.
This proves \(C(J,G)=R_J\).

### An oracle for all coefficient choices on the fixed base

For any given finitely generated \(H\) choose a single oracle \(Y\) computing \(W_H\) and the following countable information.
For each finite complex tuple \(\lambda\), consider all matrices of polynomials in its coordinates with coefficients in \(\mathbb QH\), presented by finite words.
Only countably many **sequences** of ranks of these lists occur over all \(\lambda\).

Indeed by [C1025](Yin_C_A1025_v1.md#one-group-and-one-auxiliary-group) the rank sublevels are Zariski closed over
\[
                        F=R_{\mathbb Q}(H*\mathbb F_2)\cap\mathbb C .
\]
This field is countable by the finite expressions.
Only countably many patterns of polynomial zeros over \(F\) occur for finite tuples.
Choose among the coordinates a transcendence basis over \(F\).
Start with the rational function field in these finitely many independent coordinates, and adjoin the remaining coordinates successively, recording their minimal polynomials over the fields already obtained.
There are only countably many choices at each stage and the resulting field with the marked tuple determines which polynomials vanish.
It therefore determines all the ranks by their rational sublevels.
Allow in \(Y\) an enumeration of these rank sequences by arbitrarily accurate rational approximations at each index.
This is the choice of a set as oracle, with no effective procedure for classifying tuples.

Consequently, if \(X\ge_T Y\) and \(X\) computes \(T\), every matrix rank over \(R_G\) is computable in \(X\).
Indeed the graph procedure reduces to two complex group-ring matrices, and for each fixed coefficient tuple one may hard-code its sequence index.
Use (5) with base \(H\) and quotient \(L\times\mathbb Z\).
One can find \(F\) with arbitrarily small normalized boundary term by enumeration with \(X\), since the quotient is amenable and its word problem is decidable with \(X\).
Each window matrix over \(H\) uses the same coefficient tuple by collecting its entries, and all its rank approximations are available from the one sequence.
Division by \(|F|\) and (5) give both bounds.
For \(H\) alone all ranks over \(R_H\) are computable in \(Y\) by the same graph procedure.
This is individual computability for arbitrary complex coefficients.

### A projection in the base with new trace

Under failure of the question take a finitely generated torsion-free \(K\) with a bit \(b\in R_{\mathbb Q}(K)\) of trace \(1/2\), meaning a scalar projection.
Use the following choices.

* In the first row [C2196](Yin_C_A2196_v1.md#fixed-algebraic-resources) gives such a recursively presented \(K\).
* In the second row restrict a fractional rank witness to its finitely generated support group.
  The [actual half projection of C1394](Yin_C_A1394_v1.md#an-actual-half-projection) with trivial central group gives \(b\in D_{\mathbb Q}(K)\).
* In the third row take the support of the rank-\(1/2\) positive integral scalar of [C1402](Yin_C_A1402_v1.md#the-amenable-question), keeping \(K\) amenable.

Use
\[
                       (K\wr\mathbb Z)\times(K\wr\mathbb Z)
\]
for the fixed base \(H\), except in the first row where we embed this group in \(H=U\).
Indeed recursive presentations of the two restricted wreath products follow by listing lamp relations and commutation between distinct sites, and the direct product preserves recursive presentation.
Use the embedding of C2174.
In every case the base is fixed before \(Y\) and \(X\).
The regular operations and traces persist in an overgroup by right cosets.

Call the two shift letters \(S,t\).
Use the respective independent bit streams to form cylinders \(F_l,E_j\) of traces \(2^{-l-2},2^{-j-2}\), requiring a one, then the indicated number of zeros, then a one starting at the origin.
They are disjoint within each list.
For the second stream use \(b_i=t^{-i}b t^i\) at position \(i\), with the analogous convention for \(S\).
Fix \(X>_T Y\), and choose a graph \(\mathcal A\) with at most one \(j\) in each row \(l\) as follows.

* For \(l=2h\), set \(j=0\) exactly for \(h\in X\).
* For \(l=2h+1\), if machine \(h\) with oracle \(X\) on input \(h\) halts first at step \(m\), set
\[
          j=2(\langle h,m\rangle+2)^3-2h .
\]
  Use a computable pairing with computable inverse and value at least either argument.
  All other rows are empty.

Graph membership is decidable in \(X\), since in the odd case a candidate pair determines at most one proposed time which can be tested by bounded simulation.
The graph computes \(X\) and its domain has degree \(X'\).
Set \(T(l+2,j+2)=\mathbf1_{\mathcal A}(l,j)\) at nonnegative indices \(l,j\), retaining \(T(1,1)=1\) and using zero elsewhere.
This gives the claimed word problem degrees.

In \(J\) we claim that the projection
\[
                          e=\sum_{(l,j)\in\mathcal A} F_l E_j          \tag{6}
\]
is in \(R_{\mathbb Q}(J)\).
Use the [weighted returns of C2197](Yin_C_A2197_v1.md#two-independent-readings).
For the first stream the two returns
\[
               W_s=b(1-S s(1-b))^{-1}S s b,\qquad s=1,v,
\]
act to the next one with the weights \(1,v^{l+1}\) on \(F_l\).
The independent bits almost surely give both a next and a preceding one.
Thus the inverse is actual by the finite geometric sums until the next stop, and \(W_1^* W_v v\) acts by \(v^{l+2}\) in that corner.
Extend by the identity off the starting marker.
Use the same construction for \(v^{j+2}\) with the second shift.
The resulting unitaries act diagonally on the joint cylinders and commute with these cylinder projections.
Substituting in (4) and using adjoints to undo powers therefore gives \(d^{\mathbf1_{\mathcal A}(l,j)}\) on \(F_l E_j\).
Subtract one, divide by the actual unit \(d-1\) and cut by both initial markers.
This proves (6), and it uses only actual inverses after the bit has been produced.
The inverse of \(d-1\) exists by infinite order and the bilateral shift on its cosets.

Now \(\tau(e)=\sum_{(l,j)\in\mathcal A}2^{-l-j-4}\).
The even rows use distinct even digit positions \(2h+4\).
The odd rows use distinct odd positions \(2(\langle h,m\rangle+2)^3+5\).
Hence there are no carries, and the trace has degree \(X\).
In detail the digits are decidable in \(X\) since any digit position requires checking only finitely many pairs.
The expansion cannot represent a dyadic number because the even digits starting at position four compute \(X\), a noncomputable set.
Thus arbitrary approximations recover each digit by strict comparisons.
Since \(X>_T Y\), this excludes \(e\) from \(R_H\), while (6) puts it in \(M_H\).

### Taking the support adds another jump

For \(p_1\) use \(u=d\) in \(J\), taking expectation to \(H\).
For \(p_2\) use \(u=z\) in \(G\), taking expectation to \(J\).
In both cases write
\[
           V=(1-tu/2)^{-1}e,\qquad
                  p=V(V^*V+1-e)^{-1}V^* .
\]
This is the range projection, of trace \(\tau(e)\), since \((4/9)e\le V^*V\le4e\) by the geometric series and the bound \(\|1-tu/2\|\le3/2\).
Only actual inverses after (6) occur.
Here \(u\) commutes with \(t,e\) and its nonzero powers have zero expectation to the indicated base.
Therefore, as in [C1079](Yin_C_A1079_v1.md#the-scalar-projection-and-the-full-kernel),
\[
             \tfrac14 B_0\le \mathbb E_B p\le\tfrac94 B_0,\qquad
                      B_0=\sum_{n\ge0}4^{-n}t^n e t^{-n}.              \tag{7}
\]
In each case \(B_0\) belongs to \(M_H\).

Its support is the join of all the indicated translates.
On a selected \(F_l\) this is all of \(F_l\).
Indeed the translates of the corresponding \(E_j\) with spacing \(j+2\) are independent events with positive probability, using disjoint bits.
On the rest the sum vanishes.
It follows that
\[
                Q=\sum_{l\in\operatorname{dom}\mathcal A} F_l,\qquad
                     \tau(Q)=\sum_{l\in\operatorname{dom}\mathcal A}2^{-l-2}.
\]
It has degree \(X'\) by the same binary argument, since the odd digits encode \(X'\) and the even ones encode \(X\).
The rank computation over \(R_G\) thus excludes \(Q\).
By [C2204 (3)](Yin_C_A2204_v1.md#support-arithmetic-and-a-pure-tensor), the tensor in (1) is nonzero for both projections, even over the indicated intersections.
It remains nonzero if balanced over the smaller ring \(R_B\), by the quotient map.
This proves the equivalences.

Finally on any selected odd row choose \(n_*=2^j\).
Remove from \(F_l\) the first \(n_*\) translates of \(F_l E_j\).
This leaves a projection inside \(Q\) of trace at least \(\tfrac34\,2^{-l-2}\), since each removed event has relative trace \(2^{-j-2}\).
The compression of \(\mathbb E_B p\) there is at most \(3\cdot4^{-n_*}\) by (7).
By the spectral dimension inequality on \(Q\), at least the displayed trace lies in \((0,3\cdot4^{-n_*}]\).
The lower bound for the integral in (3) therefore grows without bound for every \(\eta>0\) along the infinitely many selected odd rows, since \(j\) grows at least quadratically in \(l\).
This finishes the proof.

## Current assessment

[Selected decision](#decision-reviewed-solvable-descent)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-28T14:25 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both products in all three scopes, including weakened tests, trace degrees and logarithmic divergence. |
| argument | [Argument](#argument) | Solvable marks, positive implication, oracle comparison, one projection and the two expected supports. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Exact supports, graph equations, intersections and the multiplication criterion. |
| dependency | [C136](Yin_C_A0136_v1.md#decision-interval-increments) | Integrality across infinite cyclic quotients. |
| dependency | [C1092](Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Window inequalities adapted to an amenable direct factor. |
| dependency | [C132](Yin_C_A0132_v1.md#decision-maximal-fiber) | Fiberwise affiliated operations with a central circle variable. |
| dependency | [C1025](Yin_C_A1025_v1.md#decision-reviewed-single-group-field) | Zariski closed rank sublevels over a countable field. |
| dependency | [C2174](Yin_C_A2174_v1.md#decision-reviewed-injectivity-orbit) | Fixed universal group and embedding. |
| dependency | [C2196](Yin_C_A2196_v1.md#decision-reviewed-ineffective-decay) | Recursively presented half projection under failure in the first scope. |
| dependency | [C1394](Yin_C_A1394_v1.md#decision-reviewed-shared-center) | Half projection by actual inverses in the second scope with trivial central group. |
| dependency | [C2189](Yin_C_A2189_v1.md#decision-reviewed-two-letters) | Amenable Ore and injectivity implication. |
| dependency | [C1402](Yin_C_A1402_v1.md#decision-reviewed-scalar-windows) | Amenable scalar of rank one half. |
| dependency | [C2197](Yin_C_A2197_v1.md#decision-reviewed-common-kernel-determinants) | The two independent readings. |
| dependency | [C1079](Yin_C_A1079_v1.md#decision-reviewed-logarithm-after-averaging) | Projection estimate for the geometric inverse. |
| dependency | [C2204](Yin_C_A2204_v1.md#decision-reviewed-averaged-scalar) | Scalar pure tensor test over the intersection. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Equivalence with A0003 in the second scope. |

### Decision reviewed-solvable-descent

| Field | Value |
| --- | --- |
| date | 2026-12-28T14:31 |
| status | proved |
| reason | The commutator reads the graph inside a central extension fixed after quotienting. The two support comparisons recover its row domain and separate the degrees of the traces even with all complex matrix ranks allowed. R2170 verified the construction and both implications at the declared inputs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both products in all three scopes, including weakened tests, trace degrees and logarithmic divergence. |
| argument | [Argument](#argument) | Solvable marks, positive implication, oracle comparison, one projection and the two expected supports. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Exact supports, graph equations, intersections and the multiplication criterion. |
| dependency | [C136](Yin_C_A0136_v1.md#decision-interval-increments) | Integrality across infinite cyclic quotients. |
| dependency | [C1092](Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Window inequalities adapted to an amenable direct factor. |
| dependency | [C132](Yin_C_A0132_v1.md#decision-maximal-fiber) | Fiberwise affiliated operations with a central circle variable. |
| dependency | [C1025](Yin_C_A1025_v1.md#decision-reviewed-single-group-field) | Zariski closed rank sublevels over a countable field. |
| dependency | [C2174](Yin_C_A2174_v1.md#decision-reviewed-injectivity-orbit) | Fixed universal group and embedding. |
| dependency | [C2196](Yin_C_A2196_v1.md#decision-reviewed-ineffective-decay) | Recursively presented half projection under failure in the first scope. |
| dependency | [C1394](Yin_C_A1394_v1.md#decision-reviewed-shared-center) | Half projection by actual inverses in the second scope with trivial central group. |
| dependency | [C2189](Yin_C_A2189_v1.md#decision-reviewed-two-letters) | Amenable Ore and injectivity implication. |
| dependency | [C1402](Yin_C_A1402_v1.md#decision-reviewed-scalar-windows) | Amenable scalar of rank one half. |
| dependency | [C2197](Yin_C_A2197_v1.md#decision-reviewed-common-kernel-determinants) | The two independent readings. |
| dependency | [C1079](Yin_C_A1079_v1.md#decision-reviewed-logarithm-after-averaging) | Projection estimate for the geometric inverse. |
| dependency | [C2204](Yin_C_A2204_v1.md#decision-reviewed-averaged-scalar) | Scalar pure tensor test over the intersection. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Equivalence with A0003 in the second scope. |
| review | [R2170](../audits/reviews/Yin_R_A2170_v1.md#finding) | Independent check of all three scopes, including both multiplication maps, the degree separations and the logarithmic moments. |
