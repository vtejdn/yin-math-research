---
author: Yin
---

# A traversal bound without a rank assumption for compatible vertex embeddings

In the two realizations of a graph of groups used in [C1293](Yin_C_A1293_v1.md#two-copies-of-each-incidence-algebra), suppose the common group satisfies the determinant sign.
Then one height on this group suffices for both terms of the free sum.
All that has to transfer to the original graph is the minimizing projection at almost every parameter.
It may belong only to the von Neumann algebra of the edge, with no rationality assertion there.

I developed this argument on 22 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It gives the cost of [C1287](Yin_C_A1287_v1.md#statement) for certain nonabelian edges, including edges admitting no embedding in any sofic quotient of the vertex.
It uses [the extension of heights in C731](Yin_C_A0731_v1.md#heights-in-the-rank-closure).

## Statement

### Compatible embeddings and fixed elements

Assume compatible embeddings into \(P\) as in [C1293 (1)](Yin_C_A1293_v1.md#compatible-embeddings), using arbitrary discrete vertex and edge groups.
Assume only \(D(P)\) on that group, meaning the integral of the logarithm over the positive singular values omitting the zero atom is nonnegative on every square integral matrix over \(P\).
Use the group trace summed along matrix diagonals.
We require no rank lattice and impose no division hypothesis.

Choose a subgroup \(\mathcal T\) of automorphisms of \(P\) containing all inner automorphisms and amenable modulo them.
For each nontrivial incidence image \(A\) in \(P\), let \(\mathcal T_A\) be the subgroup fixing it pointwise and let \(\Pi_A\) consist of all finite permutation representations of \(P\) trivial on \(A\).
Suppose
\[
           A=\{g\in P:|\mathcal T_A g|<\infty\}\cap
                                      \bigcap_{\pi\in\Pi_A}\ker\pi . \tag{1}
\]
In particular the [centralizer test of C1293 (2)](Yin_C_A1293_v1.md#compatible-embeddings) suffices with just the inner automorphisms.
Indeed conjugation by the testing subgroup fixes \(A\) pointwise and gives infinite orbits off \(A\).
For a trivial incidence no condition is needed.

Let \(G\) be the graph group.
Take finitely many loops \(w_\alpha\) at a base vertex with \(s_\alpha\) traversals, any integral scalar coefficient matrices \(A_\alpha\) of the same rectangular size and any integral group matrix \(B_0\) over that vertex of the same size.
Then
\[
             \boxed{\quad\mathcal P_G\left(B_0+\sum_\alpha A_\alpha w_\alpha\right)
                    \ \ge -(\log 2)\sum_\alpha
                                      s_\alpha\operatorname{rank}_{\mathbb Q}A_\alpha.\quad}      \tag{2}
\]
The bound does not require the scalar coefficients or vertex labels to be bounded.
As in C1287, it gives individual determinant class also for algebraic coefficients and the [tracial limit conclusions of C726](Yin_C_A0726_v1.md#statement) for tuples of loops with bounded numbers of traversals under joint star moment convergence.

### A consequence for direct factors

Take any groups \(Y,J_i\) for which \(D\) holds on \(Y\) times each finite direct product of the \(J_i\) allowing repetitions, including the empty product.
Then (2) applies with base vertex \(Y\) to
\[
                           Y\times\left(*_i J_i\right).
\]
Use the star with outer vertices \(Y\times J_i\) joined to the base by \(Y\) in the natural way.
In particular a word with \(l_\alpha\) individual letters from the \(J_i\), and any additional elements of \(Y\), costs at most \(2l_\alpha\) traversals.
If every \(J_i\) is ICC, meaning all nonidentity conjugacy classes are infinite, it suffices to assume the direct product signs without repetitions.

For instance one can take \(Y\) and at least two of the \(J_i\) to be the nonsofic group of [C590](Yin_C_A0590_v1.md#a-single-group).
The graph then has a nonabelian edge group and every sofic quotient kills the nonidentity word (2) of C590 on that edge.
The conclusion here is the bound (2), leaving the sign on the whole group open.

## Argument

### A common height

Use the height \(h\) of [C676, condition 2](Yin_C_A0676_v1.md#statement) on the subspaces over the actual star-regular closure \(R_P\) of \(\mathbb QP\) in the affiliated algebra.
For each finite permutation representation \(\pi\) of degree \(m\), let \(\Delta_\pi(g)=g\otimes\pi(g)\).
It is a normal trace preserving embedding with the target trace divided by \(m\), implemented on the regular amplification by the fiberwise permutations of [C730](Yin_C_A0730_v1.md#the-center-and-finite-twists).
For a subspace, apply this embedding to its projection.
The heights satisfying
\[
                         h(\Delta_\pi W)=m h(W)                     \tag{3}
\]
for every \(\pi,W\) form a nonempty compact convex set by [the simultaneous choice of C731](Yin_C_A0731_v1.md#the-abelian-subgroup-that-remains-after-the-twists).
They are the fixed points of commuting continuous affine maps on the space of heights.
The set is preserved by \(\mathcal T\), since applying an automorphism just reindexes the representations and preserves the integral maps, ranks and logarithms.
Inner automorphisms fix each height by C676.
Thus there is a height satisfying (3) and invariant under \(\mathcal T\).
Indeed apply a left invariant mean on the quotient to each bounded real coordinate \(h(\theta^{-1}W)\) as a function of the automorphism class \(\theta\).
The axioms and (3) are preserved by positivity and linearity, and invariance follows by translation.
Use this one height throughout.

Let \(E_P\) denote the rank closure of \(R_P\), and \(\bar h\) the [lower semicontinuous extension of C731](Yin_C_A0731_v1.md#heights-in-the-rank-closure) by approximation in rank.
Use \(d(W)=\mathrm t P_W\) for the trace dimension associated to a projection \(P_W\), and \(r\) for rank.
For a positive boundedly invertible metric \(C\) in a matrix algebra over \(\mathcal N(P)\), let \(\ell=\mathrm t\log\), with \(\ell_W\) the trace logarithm of the compression to \(W\) in the inherited trace.
Use
\[
 J_C(W)=2\bar h(W)+\ell_W(C),\qquad
 j_C(t)=\inf_{W\ {\rm over}\ E_P}\big(J_C(W)+t d(W)\big).
\]
The same infimum is obtained on \(R_P\) with \(h\) in place of \(\bar h\).
In fact the compressed logarithm is continuous in rank on projections by applying continuous functional calculus to \(P_W C P_W+I-P_W\) on a common compact positive interval, as in [C1286](Yin_C_A1286_v1.md#locating-a-minimizing-projection).
The dimension is continuous as well.
Submodularity of \(J_C\) and additivity of \(j_C\) on block diagonal metrics follow from [C730 (4)–(5)](Yin_C_A0730_v1.md#changing-the-inner-product) with [C731 (4)](Yin_C_A0731_v1.md#heights-in-the-rank-closure) on the rank closure.
Indeed the source and target metrics in the addition argument are \(C\oplus C,C\), and the projection argument uses matching block metrics, just as in C1286.
Only finite-height trials are needed in the two inequalities.
On such trials all the corresponding kernels and images have finite height by C731 (4).

### Locating the minimizing projections

At every differentiability point of the concave Lipschitz function \(j_C(t)\) there is a unique minimizing projection \(P_t\) over \(E_P\).
The [near-minimum argument of C730](Yin_C_A0730_v1.md#almost-minimizing-projections) gives convergence of the projections of all minimizing sequences in rank to one limit.
Indeed their dimensions tend to the derivative and the same is true of joins and meets by submodularity.
Lower semicontinuity gives attainment by the limit and the same argument gives uniqueness.
One may take the sequences over \(R_P\) with the original height by the preceding infimum identity.

Suppose first that \(C\) is over \(\mathcal N(A)\) for a nontrivial incidence image.
For \(\theta\in\mathcal T_A\), applying \(\theta\) to a minimizing sequence preserves the objectives, since \(C\) is fixed.
Hence \(\theta(P_t)=P_t\).
By square summability the Fourier coefficients of each entry vanish off the finite orbits.
For \(\pi\in\Pi_A\), apply \(\Delta_\pi\) to a minimizing sequence over \(R_P\) for \(h\).
This gives a minimizing sequence on \(m\) identical copies by (3), the trace factor and block additivity, since \(\Delta_\pi C=C\otimes I_m\).
The amplified infimum function is differentiable at the same parameter, and repeating the original sequence also minimizes.
The normal embedding preserves convergence in rank up to the factor \(m\), giving
\[
                           \Delta_\pi P_t=P_t\otimes I_m.
\]
At every nonzero Fourier coefficient this forces \(\pi(g)=I_m\).
Condition (1) now puts the entries of \(P_t\) in \(\mathcal N(A)\).
For a trivial edge and a real symmetric scalar metric, use [C731 (1)](Yin_C_A0731_v1.md#statement) for the same height.
There is an original scalar rational minimizer, hence the indicated limit projection is scalar.

Use these projections for a block diagonal metric with the indicated blocks.
Their direct sums are unique minimizers at simultaneous differentiability points.
We can extend the family to all real \(t\), with ranges \(S_t\) decreasing.
Indeed for minimizers at \(t<u\), testing the join at \(t\) and meet at \(u\) forces the latter minimizer to lie inside the former by submodularity and the dimension formula.
At missing points take a right limit.
Nested projections converge in rank by normality of the trace, and lower semicontinuity and the uniform Lipschitz bound in \(t\) preserve attainment.
The entries remain in the corresponding von Neumann subalgebras by strong convergence.
This uses no finiteness of the set of slopes.

### Integrating on the rank closure

For every rectangular integral matrix \(X\) over \(P\) on the given inputs,
\[
 \begin{split}
          \int_0^\infty d(S_t)\,dt&\ge-\ell(C),\\
          \ell(X^*X+C)-\ell(C)&\ge
                          \int_0^\infty r(XP_{S_t})\,dt .           \tag{4}
 \end{split}
\]
To see this use [the integral argument of C1286](Yin_C_A1286_v1.md#common-minimizers-and-integration).
The minimizer is zero for \(t>\max(0,\log\|C^{-1}\|)\), and \(d(S_t)\) is the derivative almost everywhere, so
\[
             J_C(S_0)=-\int_0^\infty d(S_t)\,dt\le\ell(C)
\]
by the full trial and absolute continuity.
For a finite-height \(W\) the infimum under the constraint of lying inside \(W\) can be taken below \(S_t\) as well by intersecting with it.
This follows by submodularity and the minimality of \(S_t\) against the join.
Thus increasing the parameter from \(t\) to \(t+a\) increases the restricted infimum by at most \(a\,d(W\cap S_t)\).
Summing and integrating the bounded decreasing function gives
\[
                    J_C(W)\ge-\int_0^\infty d(W\cap S_t)\,dt .
\]

Take \(W=S_0\cap\ker X\), of finite height by C731 (4).
The same compression of the Gram matrix to \(S_0\) and pivot on \(W\) as in C1286 gives
\[
 \begin{split}
          \ell(X^*X+C)-\ell(C)
            &\ge\ell_W(C)+2\mathcal P(XP_{S_0})-\ell_{S_0}(C)\\
            &\ge J_C(W)-J_C(S_0).
 \end{split}
\]
The first inequality uses only the Hilbert space projections and the metric.
The second is C731 (4) and nonnegativity on the image.
Now \(d(S_t)-d(W\cap S_t)=r(XP_{S_t})\) for \(t\ge0\), proving (4).

### Transfer through the common base

Use the two [incidence placements of C1293](Yin_C_A1293_v1.md#two-copies-of-each-incidence-algebra) and [C1287 (3)–(4)](Yin_C_A1287_v1.md#the-cost-of-the-shared-inputs).
The freeness and regularized identities are in the graph group.
Write \(Z\) for the stack of the integral vertex and edge rows \(X_1,X_2\), with the latter supported on the shared inputs \(E_0\).
Use \(E_1=I-E_0\), \(n_i=\mathrm t E_i\), \(T=Z^*Z\), \(\nu=\mathrm t\pi_{\ker Z}\).
For \(0<s<1\) take \(c\) the incidence part of the inverse expected resolvent \(E((T+sI)^{-1})^{-1}\), with \(E\) the trace preserving expectation onto the base.
Put \(g=(c+sE_0)/2\).
Then
\[
  \ell(T+sI)\ge
       \ell(X_1^*X_1+sE_1+g)
          +\ell_{E_0}(X_2^*X_2+g)-\ell_{E_0}(c).                  \tag{5}
\]
As in C1287, private and trivial incidence metrics are real symmetric.
In fact the integral matrices have real entries in the group basis and the expectation uses block compression and subgroup Fourier selection.

Both positive logarithms on the right can be read in \(P\), since they use the individual algebras with their common base.
Use (4) there with the two metrics \(sE_1+g\) and \(g\) on their respective inputs.
On each incidence the metric and height are identical in the two applications, so use the same \(S_t\) for \(g\).
On \(E_1\) the full space minimizes below \(-\log s\) by nonnegativity of height.
All the families vanish above this parameter since \(g\ge sE_0\).

The projection \(P_{S_t}\) belongs to the common base.
Thus writing \(U_t=E_1+P_{S_t}\) on \(0\le t<-\log s\), both ranks
\[
               r(X_1 U_t)+r(X_2 P_{S_t})\ \ge\ n_1+d(S_t)-\nu
\]
can be computed in the graph group, where the inequality follows by taking the joint kernel within \(U_t\).
Integrate and substitute in (5), using the first inequality of (4) for \(g\).
This gives
\[
           \ell(T+sI)-\nu\log s\ge
             \ell_{E_0}(g)-\ell_{E_0}(c)\ge -n_0\log 2 .
\]
Monotone convergence off zero gives \(2\mathcal P_G(Z)\ge -n_0\log 2\).
For no incidence inputs the vertex estimates follow directly by subgroup restriction from \(P\).

Use [the chain and two inputs per traversal of C1287](Yin_C_A1287_v1.md#two-inputs-per-traversal), with this stack estimate in place of its (2).
For chain length \(h\) there are \(4h\sum_\alpha s_\alpha\operatorname{rank}_{\mathbb Q}A_\alpha\) shared inputs.
After triangular elimination the chain logarithm is \(2h\) times the left side of (2) here, with shear error bounded independently of \(h\), even when the tested matrix is singular.
Divide the doubled estimate by \(4h\) and let \(h\) tend to infinity.
This proves (2).
The stated [consequences](Yin_C_A1287_v1.md#consequences) use only that bound.

### Direct factors and shifts

For the star in the statement, use
\[
                        P=Y\times\bigoplus_i J_i^{(\mathbb Z)} .
\]
This has the sign by restriction to the finite subproducts carrying each test matrix.
Use the position-zero copy of \(J_i\) at each outer vertex, with common \(Y\) and identity transporters.
Allow the simultaneous shift and all inner automorphisms in \(\mathcal T\).
Modulo inner automorphisms this is cyclic, hence amenable.
The shift fixes \(Y\) and every element off \(Y\) has infinite shift orbit, proving (1).
The presentation of the tree of groups gives exactly the stated direct product, since \(Y\) commutes with each \(J_i\) and only the individual factor relations remain after killing \(Y\).
A visit to one outer vertex and return costs two traversals.

In the ICC case use \(P=Y\times\bigoplus_i J_i\).
Take the second direct factor as testing subgroup in C1293 (2), since all nonidentity elements there have infinite conjugacy classes.
For the example, [C590 (1)](Yin_C_A0590_v1.md#a-single-group) gives all the required signs with repetitions.
Its word (2) is a nontrivial commutator killed in any homomorphism to a sofic group, by restriction and heredity of soficity to subgroups.

## Current assessment

[Selected decision](#decision-reviewed-compatible-heights)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T18:23 |
| status | open |
| reason | The common height argument with arbitrary ranks, transfer through the base and applications await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Assumptions with automorphisms and permutation representations, (2), its consequences and both direct product hypotheses. |
| argument | [Argument](#argument) | Invariant height, rank closure, decreasing projections, (3)–(5), traversal count and examples. |
| dependency | [C676](Yin_C_A0676_v1.md#statement) | Compactness, existence and inner invariance of heights. |
| dependency | [C730](Yin_C_A0730_v1.md#changing-the-inner-product) | Metric changes, block submodularity, rank convergence of minimizing sequences and permutation twists. |
| dependency | [C731](Yin_C_A0731_v1.md#decision-reviewed-arbitrary-groups) | Fixed height for all twists, scalar exception and the rank closure estimates. |
| dependency | [C1286](Yin_C_A1286_v1.md#common-minimizers-and-integration) | Compression and integration with the new minimizers. |
| dependency | [C1293](Yin_C_A1293_v1.md#two-copies-of-each-incidence-algebra) | Graph and common group placements, using no division property in these constructions. |
| dependency | [C1287](Yin_C_A1287_v1.md#decision-reviewed-path-bound) | Free stack estimate at positive regularization, chain and consequences using just the traversal bound. |
| dependency | [C726](Yin_C_A0726_v1.md#statement) | Tracial limits for tuples with bounded traversal lengths. |
| dependency | [C590](Yin_C_A0590_v1.md#a-single-group) | Nonsofic example, all direct powers and the fixed word. |

### Decision reviewed-compatible-heights

| Field | Value |
| --- | --- |
| date | 2026-12-22T18:28 |
| status | proved |
| reason | The review checks the invariant choice of height, its extension and transfer of the two rank tests on the common base, without a rank lattice or an assertion about the rational edge ring. The chain and direct product applications are covered. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Assumptions with automorphisms and permutation representations, (2), its consequences and both direct product hypotheses. |
| argument | [Argument](#argument) | Invariant height, rank closure, decreasing projections, (3)–(5), traversal count and examples. |
| dependency | [C676](Yin_C_A0676_v1.md#statement) | Compactness, existence and inner invariance of heights. |
| dependency | [C730](Yin_C_A0730_v1.md#changing-the-inner-product) | Metric changes, block submodularity, rank convergence of minimizing sequences and permutation twists. |
| dependency | [C731](Yin_C_A0731_v1.md#decision-reviewed-arbitrary-groups) | Fixed height for all twists, scalar exception and the rank closure estimates. |
| dependency | [C1286](Yin_C_A1286_v1.md#common-minimizers-and-integration) | Compression and integration with the new minimizers. |
| dependency | [C1293](Yin_C_A1293_v1.md#two-copies-of-each-incidence-algebra) | Graph and common group placements, using no division property in these constructions. |
| dependency | [C1287](Yin_C_A1287_v1.md#decision-reviewed-path-bound) | Free stack estimate at positive regularization, chain and consequences using just the traversal bound. |
| dependency | [C726](Yin_C_A0726_v1.md#statement) | Tracial limits for tuples with bounded traversal lengths. |
| dependency | [C590](Yin_C_A0590_v1.md#a-single-group) | Nonsofic example, all direct powers and the fixed word. |
| review | [R1246](../audits/reviews/Yin_R_A1246_v1.md#finding) | All statement and argument clauses including the two realizations, private terms, and the direct factors with and without repetition. |
