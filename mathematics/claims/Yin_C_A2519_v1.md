---
author: Yin
---

# No loss per crossing when the quotients by normal abelian subgroups are sofic

I obtained this result on 30 December 2026 UTC for Yin on the torsion-free part of [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
In [C2354 v2](Yin_C_A2354_v2.md#statement) the loss depends on the number of times a path crosses an edge.
Here the determinant sign holds for arbitrary path lengths, including on certain nonsofic groups with the entire edge group killed in every sofic quotient.
At a vertex we use permutations of the quotient to separate letters **outside** the incidence group.
The entries carried by these permutations retain the original vertex labels.
This permits using the angles in [C2369 (8)](Yin_C_A2369_v1.md#using-the-angles-in-a-flag) with a conditional expectation onto much smaller subgroups.

## Statement

For a discrete group \(J\) use the left regular representation, the group von Neumann algebra \(M_J\), and the regular trace \(\mathrm t\) summed on matrix diagonals.
Let \(\mathcal P\) denote the trace logarithm of the positive singular values omitting the kernel.
Write \(D(J)\) for \(\mathcal P\ge0\) on every square integral group matrix.
This includes rectangles by zero padding.
Use the finite table convention for soficity in [C695](Yin_C_A0695_v1.md#permutation-matrices-with-group-entries).

Take a connected graph of discrete groups with injective edge maps and fundamental group \(G\).
Allow arbitrary graphs, loops and multiple edges.
Assume the following at each vertex with group \(J\).

* \(J\) is torsion-free and satisfies \(D(J)\).
* There is a normal abelian subgroup \(N\lhd J\) with \(J/N\) sofic.
* Every incident edge image \(A\le J\) is abelian and contains this \(N\).

The subgroup \(N\) can be different at every vertex.
The two inverse images in one edge group need not coincide.
There is no normality requirement on the edge images themselves.
Then
\[
                        \boxed{\quad D(G).\quad}                        \tag{1}
\]
Thus both lower bounds of A0006 hold with zero loss throughout this family.
The groups \(G\) are torsion-free.
Below we give a nonsofic vertex at which one can use a nontrivial \(N\) killed in **all** sofic quotients, and glue copies even by arbitrary isomorphisms of \(N\).

### The vertex estimate

For a positive boundedly invertible matrix \(D\) write \(\ell(D)=\mathrm t\log D\).
Write \(r\) for the trace rank.
At a vertex as above take finitely many input blocks, with groups \(A_i\) abelian and containing \(N\).
On each take a metric \(C_i\) over \(M_{A_i}\), and use \(C=\bigoplus_i C_i\).
Take a rectangular integral matrix \(T\) over \(J\) on these inputs and a bounded positive matrix \(H\) over \(M_J\).
Suppose \(C,H\ge s I\) where \(s=e^{-L}\), \(L>0\), and
\[
              E_{A_i}\big(((T^*T+H)^{-1})_{ii}\big)\le C_i^{-1}.       \tag{2}
\]
Here \(ii\) denotes compression to the whole block and \(E_A\) is entrywise Fourier restriction, the trace preserving expectation.
In each \(A_i\) use the minimizing projection of [C1286 (3)](Yin_C_A1286_v1.md#metrics-over-a-subgroup) for \(C_i\) **on that abelian group itself**.
Denote by \(P_t(C)\) the direct sum of these projections.
Use differentiability points of the infima, ignoring countably many parameters throughout.
We prove
\[
          \boxed{\quad \ell(T^*T+H)-\ell C
                 \ \ge\ \int_0^L r(TP_t(C))\,dt .\quad}              \tag{3}
\]
The right side carries no factor depending on the sizes of permutation models.

## Argument

### An error in the inverse expectation

Recall the metric construction on a group with \(D\).
Choose a height \(h\) as in [C676](Yin_C_A0676_v1.md#statement).
On subspaces \(W\) whose projections belong to the actual star-regular closure of the rational group ring, take
\[
     j_C(t)=\inf_W\{2h(W)+\ell_W(C)+t d(W)\},\qquad d(W)=\mathrm t P_W .
\]
Here \(\ell_W\) uses compression to \(W\) with inherited trace.
We also use the minimizing projections in the rank closure at differentiability points, with the extended height, as in [C2352](Yin_C_A2352_v1.md#integration-without-discrete-ranks).
For metrics on separate full coordinate blocks these projections split by block.
In this paragraph compute the projections \(P_t^J\) over the whole group.

Let \(\mathcal D\) be the algebra of all block diagonal matrices with full blocks over \(M_J\), and suppose \(C\in\mathcal D,\ C\ge sI\).
For \(H\ge sI\) put \(Y=C^{-1/2}(T^*T+H) C^{-1/2}\).
Then
\[
       \ell(Y)\ge \int_0^L r(TP_t^J(C))\,dt
                 -\mathrm t\big[(\mathbb E_{\mathcal D}(Y^{-1})-I)_+\big] .    \tag{4}
\]
The last term denotes the trace of the positive part.
Indeed, for any projection \(Q\in\mathcal D\), the Schur comparison preceding [C2369 (9)](Yin_C_A2369_v1.md#using-the-angles-in-a-flag) gives
\[
    \ell(Y)=\ell_Q(Y)-\ell_{I-Q}(Y^{-1})
       \ge\ell_Q(Y)-\mathrm t\big[(\mathbb E_{\mathcal D}(Y^{-1})-I)_+\big]
\]
by \(\log x\le x-1\).
In the rest of that proof take price zero and use the same increasing flag, changing one full block at a time.
The projections of the spaces \(B_i\) there are in \(\mathcal D\) because each is supported in the changing block.
The argument through (10) uses the height, \(C\) and \(T\) only.
On \(Q=P_{S_*[C]}-P_B\) it bounds the compression logarithm from below using \(Y\ge C^{-1/2}T^*T C^{-1/2}\).
This is the only use of \(H\) after the Schur comparison.
Consequently \(H\) itself need not be block diagonal and the error enters only once, also after both limits in that proof.
This gives (4).
In particular no free generator or automorphism is needed in this step.

### Transferring the minimizing projections

We record three facts about abelian groups.
First, by [C1286 (1)](Yin_C_A1286_v1.md#value-of-every-height-on-an-abelian-subgroup) the height on a torsion-free abelian group is unique.
In this proof the groups have \(D\) by restriction from \(J\).
For a metric over a subgroup of a torsion-free abelian group the infimum and projection on the larger group are those over the subgroup, by C1286 (2)–(3).
Likewise for metrics over \(N\) the projections calculated on \(J\) coincide with those on \(N\).
Indeed if \(x\in J\) has finite conjugacy orbit under \(N\), then the homomorphism
\[
                         a\longmapsto a x a^{-1}x^{-1}
                  \quad(N\longrightarrow N)
\]
has finite image by normality and commutativity of \(N\), hence trivial image by torsion-freeness.
The centralizer in \(J\) is torsion-free as well.

Second, an action \(\rho\) of a torsion-free abelian group \(A\) on \(m\) points gives the twist
\[
      \Delta_\rho(a)=a\otimes \rho(a)\quad(a\in A)
\]
using permutation matrices.
The infimum for \(\Delta_\rho C\) is \(m j_C\) and its projection is \(\Delta_\rho P_t(C)\) when working over \(A\).
This is [C2352 (1)–(2)](Yin_C_A2352_v1.md#statement), since the height on \(A\) is unique.
Conjugation by a diagonal of group labels also transports these projections, by the height invariance in C676.

Third, consider a sequence of pairs of metrics in each of a sequence of abelian group algebras with the same height on the two sides at each site.
Use the summed trace divided by a positive integer \(m\) that can vary with the site.
Assume this normalized trace has uniformly bounded mass and divide the objectives by \(m\) as well.
Suppose both metrics have spectra in a common compact subinterval of \((0,\infty)\), with difference tending to zero in this trace norm.
If the normalized infima converge pointwise to a function \(j\), then at common differentiability points of the infima and \(j\) the two minimizing projections differ by rank \(o(m)\).
Indeed the normalized objective difference is \(o(1)\) uniformly on all trials, by integrating the trace derivative of the logarithm on the segment between the compressions.
The inverse norm is bounded by the reciprocal of the common lower bound.
Thus both projections are nearly minimizing in the first problem.
So are their meet and join by submodularity.
All these projections are over the fraction field in the abelian case by C1286.
For a nearly minimizing trial its normalized dimension lies, up to \(o(1)\) at each fixed \(b>0\), between the slopes from \(t\) to \(t+b\) and from \(t-b\) to \(t\) of the normalized infimum.
Letting \(b\downarrow0\) after taking limits shows that the normalized dimensions all converge to \(j'(t)\).
The difference of the normalized dimensions of the join and the meet bounds the normalized rank of the projection difference.
This proves the assertion.

### Finite sets of copies

For (3) we can work with countable \(J\).
Take the subgroup generated by the supports of all the entries of \(H,C,T\), which are countable by square summability.
Intersect \(N,A_i\) with it.
The new quotient embeds in \(J/N\) and inherits its finite permutation tests.
The sign passes by trace preservation, the compressions in (2) are unchanged, and the abelian minimizing projections are unchanged by the first fact above.

Write \(Q=J/N\), \(q:J\to Q\), \(B_i=q(A_i)\).
In particular \(q^{-1}(B_i)=A_i\).
Take increasing finitely generated subgroups \(B_{i,k}\) exhausting \(B_i\) and put \(A_{i,k}=q^{-1}(B_{i,k})\).
Use one sequence of permutation models \(\pi_k:Q\to\operatorname{Sym}(X_k)\), of sizes \(m_k\ge1\).
They preserve the identity, respect each fixed product on a proportion tending to one and have vanishing fixed proportions for each nonidentity element.
We use extra data **separately for each input block** \(i\).

1. There is a genuine action \(\rho_{i,k}\) of \(B_{i,k}\) on \(X_k\) which agrees with \(\pi_k\) on a proportion tending to one for every fixed \(b\in B_i\).
2. There is a partition of \(X_k\) for this block, and labels \(b_i(x)\in B_{i,k}\).
   For fixed \(b\in B_i\), at all but a vanishing fraction of \(x\), the points \(x,y=\pi_k(b)x\) lie in the same part and \(b_i(y)=b b_i(x)\).
   For each fixed \(g\in Q\setminus B_i\), the points \(x,\pi_k(g)x\) lie in different parts for all but a vanishing fraction.

Here are the choices.
At stage \(k\) impose finite tests exhausting \(Q\), with errors tending to zero, testing members of each \(B_i\) only once included in \(B_{i,k}\) for its extra conditions.
Use [C695 (5)](Yin_C_A0695_v1.md#matching-two-actions-of-an-edge-group) on the finitely generated abelian group \(B_{i,k}\).
The second model there can be a regular action of a finite quotient separating all the required tests.
Indeed write the group as a finite group times a free abelian group of finite rank, and use reduction modulo a sufficiently large integer on the free part.
Boxes on this part times the finite group supply the required Følner sets.
Use enough disjoint repetitions on both sides to equalize sizes and transport the second action by the matching bijection.
This gives 1.

Use the center construction in the proof of that same result on the first model for 2.
In each ordering copy partition into sets with common center.
For a fixed finite test and the corresponding finite Følner set \(F\subset B_{i,k}\), the good parts have points \(\pi_k(r)c\) with recorded label \(r\in F\) at center \(c\).
The estimate there gives the common center and label multiplication for the prescribed \(b\)'s up to the required errors.
For the prescribed \(g\notin B_i\), require additionally
\[
                \pi_k(g)\pi_k(r)c\ne\pi_k(r')c
                         \qquad(r,r'\in F)
\]
at good centers.
This is possible since \(gr\ne r'\).
Choose the table accuracy before forming the repetitions so the extra bad centers have proportion \(o(1)/|F|\), using only finitely many requirements at each stage.
At most \(|F|\) points belong to any one center.
This gives 2 with arbitrary recorded labels on discarded points.
Choose all finite tests before selecting the model of \(Q\).
One can make all the repetitions for each \(i\) separately and then repeat to a common multiple, with a different identification of the copies of the original model for each \(i\).
No compatibility between the partitions is needed.

### Matrices on these copies

Use the trace \(\mathrm t_k=\mathrm t/m_k\) on the enlarged matrices.
For a fixed group label \(g\in J\) the matrix used in a finite sum is
\[
                         g\otimes\pi_k(q(g)).
\]
Write \(T_k\) for the corresponding integral matrix.
For an entry over \(M_{A_i}\), first restrict by expectation to \(A_{i,k}\) and use the exact twist of that group by \(\rho_{i,k}\circ q\).
Write \(\widehat C_k\) for the resulting block diagonal metric from \(C\).
Choose \(a_i(x)\in A_{i,k}\) lifting each \(b_i(x)\).
Write \(U_k\) for the block diagonal unitary given on each coordinate at \(x\) of block \(i\) by this group label.
Work on inputs in the new coordinates, with
\[
            T'_k=T_k U_k,\qquad
            C'_k=\mathbb E_{\mathcal D_{N,k}}(U_k^*\widehat C_k U_k).
\]
Here \(\mathcal D_{N,k}\) has one full matrix block **over \(N\)** on each part of each partition, including all the original coordinates of that block.
Write \(\mathcal D_{J,k}\) for the same blocks over \(J\).

For clarity, we describe the approximation of arbitrary bounded matrices in these computations.
Say a uniformly bounded sequence represents a bounded matrix over \(M_J\) if finite Fourier sums arbitrarily close to that matrix in trace square norm have substitutions on the copies arbitrarily close to the sequence in limiting \(\mathrm t_k\)-square norm.
Precisely, both errors, using the limit superior in the second, must be below each prescribed positive tolerance for a suitable one sum.
Fixed finite sums respect products and adjoints up to errors tending to zero in that norm by the permutation tests.
Their traces and square norms converge to those on \(J\), by the group labels themselves.
A representing sequence has convergent traces and square norms by approximation.
It is approximated in the same sense by **any** sequence of successively closer finite sums, by the triangle inequality and the limiting square norm on differences of fixed sums.

Products of representing sequences represent the products.
First replace the left sequence by one fixed finite sum to the required accuracy using the uniform right norm bound.
Then replace the right one using the bound on the substituted left sum by its fixed coefficient sum.
The same estimates work on the original matrices.
Adjoints and linear combinations also pass, so continuous functional calculus on common compact spectral intervals passes for selfadjoint matrices by polynomial approximation.
Every bounded selfadjoint matrix admits representing sequences respecting any fixed closed interval bounds containing its spectrum.
To see this take selfadjoint finite Fourier approximations in square norm and symmetrize their substitutions.
For each fixed approximation clip these substitutions to the interval.
The clipped and unclipped difference has limiting square norm equal to the original clipping error by continuous functional calculus for that fixed sum.
That error is at most the initial approximation error, since clipping minimizes square distance to the order interval.
Indeed the trace pairing of the excess above the upper endpoint with any admissible matrix minus the clipped matrix is nonpositive, and likewise for the negative excess below the lower endpoint.
A diagonal choice now gives the assertion.
In particular choose \(H_k\) representing \(H\), between \(sI\) and a fixed upper bound.

Before the change of coordinates \(\widehat C_k\) represents \(C\).
Indeed the restrictions converge in square norm and the exact twists preserve it with our normalization.
The substitutions on each fixed finite sum in the block agree up to vanishing square norm by property 1 of the models.
For a fixed label \(g\in A_i\), at the good points of 2 the entry of its substitution after conjugation is
\[
                     a_i(y)^{-1}g a_i(x)\in N
\]
within a part.
Thus \(C'_k-U_k^*\widehat C_k U_k\) tends to zero in normalized square norm by finite approximation and orthogonal projection.
The same observation for arbitrary matrices \(Z_k\) representing \(Z\) gives
\[
 \left\|\mathbb E_{\mathcal D_{J,k}}(U_k^* Z_k U_k)
                -U_k^*\widehat{E Z}_k U_k\right\|_{2,\mathrm t_k}\longrightarrow0 ,
                                                                         \tag{5}
\]
where \(E\) keeps the diagonal blocks and restricts each to \(A_i\), and the hat uses the exact twists after subgroup restriction as above.
Indeed labels outside \(A_i\) disappear under the block compressions up to a vanishing error by 2, and the other labels agree by properties 1 and 2 of the models.
Both sides respect square norm approximation.

### The logarithm and the ranks

In (4) use \(T'_k,\ H'_k=U_k^*H_k U_k,\ C'_k\) with the full blocks \(\mathcal D_{J,k}\), dividing both sides by \(m_k\).
All metric bounds are preserved by compression and expectation.
After returning by \(U_k\), the left side converges to the left side of (3) by the approximation rules and the uniform positive lower bounds.
The normalized error in (4) tends to zero.
In detail, put
\[
     Z=C^{1/2}(T^*T+H)^{-1} C^{1/2}.
\]
Condition (2) gives \(E Z\le I\) by bimodularity.
The inverses \(Y_k^{-1}\) in (4), returned by \(U_k\), represent \(Z\), by the rules for products, square roots and inverses.
Apply (5) to these representatives.
Since \(\widehat{E Z}_k\le I\), the normalized trace of the positive part of the excess is at most the trace norm of the error in (5), which tends to zero by Cauchy–Schwarz.

For the ranks, first restrict \(C_i\) to \(A_{i,k}\) by expectation, calling the result \(C_{i,k}\).
The corresponding minimizing projections over \(A_i\) are the same as those over \(A_{i,k}\), by the first fact about metrics.
They converge in rank to \(P_t(C_i)\) by the third fact since the metrics converge in square norm.
The infima converge by the trace norm comparison of the objectives, also used below.
Here and in the remaining comparisons take \(t\) outside the union of the countable exceptional sets.

Now compare \(U_k^*\widehat C_k U_k\) and \(C'_k\) on each block \(i\), working over \(A_i\).
For the former the infimum divided by \(m_k\) is the infimum for \(C_{i,k}\), and its projection is obtained by the same twist and conjugation from \(P_t(C_{i,k})\), by the first and second facts.
For the latter the projection is exactly the one used in (4) over \(J\), because the metric entries are over \(N\).
The block splitting includes the parts of the partitions.
The two projections differ by rank \(o(m_k)\) by the third fact and the square norm comparison.
After returning by \(U_k\), the projections in (4) therefore represent \(P_t(C)\).
Indeed the twisted \(P_t(C_{i,k})\) represent \(P_t(C_i)\) by square norm convergence, trace preservation of the twists and property 1 of the models on fixed sums.

Consequently
\[
     \liminf_k m_k^{-1} r\big(T'_k P_t^J(C'_k)\big)
                                      \ \ge\ r(TP_t(C)) .
\]
Here one can return the products by multiplying on the right by \(U_k^*\), and take continuous functions \(\min(1,l x)\) of the Grams before increasing \(l\) to infinity.
Apply Fatou's lemma in (4), since the projected ranks are nonnegative and monotone in \(t\) off the exceptional sets.
This proves (3).

### Passage through the graph

Use the vertices of two colors and the shared input blocks of [C2354 v2](Yin_C_A2354_v2.md#two-colors-of-vertex-rows).
The common projection hypotheses of that claim are not needed for its freeness calculation.
Write \(X_0,X_1\) for the two groups of rows, \(Z\) for their stack, \(T_*=Z^*Z\), \(\nu\) for the kernel trace, and \(n_i\) for the number of private inputs of color \(i\).
The local coordinates on each shared block differ by the edge unitary.
The algebras of the two colors are free over the diagonal blocks on the edge algebras and the private scalar blocks by the reduced path calculation there.
For \(s=e^{-L}\) use [C1287 (3)](Yin_C_A1287_v1.md#the-cost-of-the-shared-inputs) as in [C2354 v2](Yin_C_A2354_v2.md#regularization-on-the-shared-inputs).
Writing \(c\) for the shared part of the inverse of the base expectation of \((T_*+sI)^{-1}\), this gives
\[
            \ell(T_*+sI)=F_0(k_0)+F_1(k_1)-\ell(c)                    \tag{6}
\]
where \(F_i(k_i)\) is the logarithm of \(X_i^* X_i\) on its active coordinates after adding \(sI\) on the private inputs and \(k_i\) on the shared inputs.
Here \(c,k_i\ge sI\).
The inactive private terms have canceled.
For each active shared block the inverse expectation in (2) is precisely the corresponding block of \(c^{-1}\), in local coordinates.
This is the inverse expectation identity of that regularization.
Indeed the shared block belongs to a single vertex of each color, so the active Gram and its regularization split by vertex in that color.

At each vertex apply (3) with \(T\) the local rows, \(H\) the indicated added matrix and \(C\) the local part of \(c\) with \(sI\) on the private inputs.
Use \(A=N\) on the private block, where (2) holds by the bound on the whole inverse by \(s^{-1}I\).
For \(0<t<L\) its projection is full by the nonnegative height with zero value on the full space.
On shared inputs the two minimizing families agree in global coordinates since they are computed on the edge groups themselves, with the same metrics and the intrinsic height of C1286 (1).
Write \(P_t\) for that family on all the shared inputs and \(V_t\) for its sum with both full private projections.
Adding over the vertices of color \(i\) gives
\[
        F_i(k_i)\ge n_i\log s+\ell(c)+\int_0^L r(X_i V_t)\,dt .
\]
The two ranks sum to at least \(r(ZV_t)\ge n_0+n_1+\mathrm t P_t-\nu\).
Also \(\int_0^L\mathrm t P_t\,dt\ge-\ell(c)\) by [C1286 (4)](Yin_C_A1286_v1.md#metrics-over-a-subgroup), with vanishing above \(L\).
Thus (6) gives \(\ell(T_*+sI)-\nu\log s\ge0\).
Let \(s\) decrease to zero, subtracting from a constant for monotone convergence off the kernel.
This proves \(\mathcal P(Z)\ge0\), including for singular stacks.

For any square integral \(B\) on \(G\) use the [path lifting and chain of C2354 v2](Yin_C_A2354_v2.md#lifting-and-eliminating-a-path-matrix).
Every label can be written as a finite loop at the base vertex.
Each identity path has even crossing count by the reduced path rule, so lifting the paths to both colors doubles the spectral measure.
The selfadjoint dilation of the lift doubles its omitted logarithm once more.
Its chain of length \(l\) has omitted logarithm \(4l\mathcal P(B)\) and kernel trace independent of \(l\).
The auxiliary equations for the chain give a stack just treated.
The auxiliary pivot is triangular with unit diagonal after unitary changes, and its elimination uses shears with norms and inverse norms bounded independently of \(l\), since the same finite computation is used in each copy.
Consequently [C726 (4)](Yin_C_A0726_v1.md#changes-of-metric) gives \(4l\mathcal P(B)\ge-O_B(1)\), proving finiteness and then (1) on division by \(l\).
All calculations use finitely many paths at once, as in C2354 v2.
Finally any positive-length reduced loop is either conjugate to a shorter loop or has reduced powers of all positive orders, by testing the last and first crossings for a reduction across the join.
In the first case cyclically move the first crossing past the base point and cancel the two crossings.
In the second the powers are nonidentity by the [reduced path rule](Yin_C_A0839_v1.md#statement).
A finite-order element is therefore conjugate into a vertex, which proves torsion-freeness.

### An invisible abelian edge in a torsion-free example

Use a nonhalting instance selected in [C697](Yin_C_A0697_v1.md#the-selected-groups).
For that very machine in its coloring construction, use the groups before the two-generator reduction of [C700](Yin_C_A0700_v1.md#inputs-before-the-machine-is-chosen).
The choice matters because here we need the cyclic wreath bound on the central quotient \(Q\) from C697, not a determinant bound on a free kernel.
We now use the notation of those constructions.
Write \(A\) for the nontrivial central dyadic quotient in \(Q\) and \(\bar Q=Q/A\) for the residually finite group there.
By [C700 (3)–(8)](Yin_C_A0700_v1.md#a-second-central-generator), \(P_0\) is a torsion-free residually finite subgroup of finite index in a group \(P\) mapping onto \(Q\) by \(\pi\).
It acts on \(Q\) by left translation through \(\pi\).
In the group \(K=F(Q)\rtimes P_0\), with one free letter \(X_q\) at each \(q\in Q\), every map to a sofic group kills the kernel of \(F(Q)\to F(\bar Q)\), \(X_q\mapsto X_{qA}\).
Indeed [C700 (9)–(12)](Yin_C_A0700_v1.md#the-two-common-kernels-of-the-lift) proves this for each nonhalting input of C697 without its later diagonal choice.

Take the quotient making the free letters commute with one another, and put
\[
       J=\mathbb Z^{(Q)}\rtimes P_0,\qquad
       N=\ker\big(\mathbb Z^{(Q)}\longrightarrow\mathbb Z^{(\bar Q)}\big),
       \qquad e_q\longmapsto e_{qA}
\]
for the last map.
The group \(J\) is torsion-free by projection to \(P_0\) with free abelian kernel.
The homomorphism
\[
           (f,p)\longmapsto ((f,\pi(p)),p)
               \quad\text{into } (\mathbb Z\wr Q)\times P_0
\]
is injective.
Hence \(D(J)\) follows from [C697](Yin_C_A0697_v1.md#statement), using one restricted infinite cyclic wreath product and the extra sofic factor \(P_0\).
The normal abelian subgroup \(N\) is generated by the differences \(e_q-e_{qa}\) for \(a\in A\), since the coefficient sum on each fiber has to vanish.
It is nonzero and is killed by every map from \(J\) to a sofic group, by composition with the quotient map from \(K\).
On the other hand \(J/N\) embeds by the same formula in \((\mathbb Z\wr\bar Q)\times P_0\), which is residually finite.
Indeed for a nonzero finitely supported function keep its support distinct in a finite quotient of \(\bar Q\), sum along fibers and reduce the coefficients modulo an integer retaining a nonzero value.
Together with the finite quotient on the acting group this is a finite wreath quotient.
An element with nonidentity acting coordinate is separated by that coordinate alone.
The same is true of the extra factor, and residual finiteness gives the finite permutation tests by regular actions.

Thus any graph with vertices copies of \(J\) and incidences onto copies of \(N\), by arbitrary isomorphisms, satisfies (1).
The vertex subgroups embed by the reduced path rule.
The resulting groups are nonsofic and every map to a sofic group kills all edges.
The theorem also allows larger abelian incidence groups between \(N\) and \(\mathbb Z^{(Q)}\).
For instance adjoining \(e_1\) to \(N\) gives a nonnormal image whenever an element of \(P_0\) acts nontrivially on \(\bar Q\), by passing to the last displayed quotient of the lamps.

### Limits of the argument

In [C695](Yin_C_A0695_v1.md#statement) the hypothesis on an amenable edge is detection of its elements in sofic quotients.
Here the kernel of a sofic quotient must instead fit inside every incident image, and we used the abelian height in passing between the vertex and the edges.
Neither condition is automatic in A0006.
For instance in [C1288](Yin_C_A1288_v1.md#statement) the word \(w\) dies in every sofic quotient but lies outside the prescribed \(\langle c\rangle\).
Indeed at position zero there, \(w\) has an infinite-order vertex entry and every nonidentity power of \(c\) has reduced positive crossing length.
The nonabelian edge of [C1601](Yin_C_A1601_v1.md#group-calculations) is outside the present argument as well.
There the finite quotient approach to separation already fails at the vertex \(V(a,b,c)\).
The element \(b c b^{-1}\) lies outside \(\langle a,c\rangle\).
Indeed the reduced words on \(a,c\) in the two Baumslag–Solitar factors that lie in the second factor can only use \(c\), by the normal form in C1601.
In that factor the element in question is a square root of the infinite order \(c\), so is not a power of \(c\).
Yet in any finite quotient the order of \(c\) is odd by conjugacy to \(c^2\), and \(b\) normalizes its cyclic group there.

On 30 December 2026 UTC I checked the local work on graph determinants, heights, permutations and sofic quotients, including the scope of the amenable amalgam results in [ES10](../audits/literature/ES10/readme.md) and [CD11](../audits/literature/CD11/Yin_U001.md#hnn-soficity).
The public ACME topic search that day gave only the framework.
Searches for logarithms on long paths, Higman groups, sofic actions and relative soficity gave leads on permutation approximations and soficity.
I did not find the vertex inequality (3) there.
The proof uses the project inputs below.

## Current assessment

[Selected decision](#decision-reviewed-abelian-incidences)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T07:40 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Graph and vertex assertions (1)–(3), with singular matrices, independently chosen incident images and the nonsofic example. |
| argument | [Argument](#argument) | The Schur bound (4), transfer of projections and ranks, uncharged crossings, the abelian quotient of the lift, and the limits of the method. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Height criterion for the determinant sign, subgroup restriction and invariance under coordinate translations. |
| dependency | [C1286](Yin_C_A1286_v1.md#decision-reviewed-abelian-metrics) | Unique abelian height, descent of the minimizing projections for (2) there and integral of their dimensions. |
| dependency | [C2352](Yin_C_A2352_v1.md#decision-reviewed-twisted-metrics) | Permutation twist (2), limiting projections, direct sums and metric minimization on the rank closure. |
| dependency | [C2369](Yin_C_A2369_v1.md#decision-reviewed-flag-prices) | Schur comparison, flag refinement and angle estimate through (10) in the proof of (8), with the indicated change of error. |
| dependency | [C695](Yin_C_A0695_v1.md#decision-reviewed-amenable-edges) | Finite table convention, and the ordering, labels, matching and repetitions in (5) for finitely generated abelian groups. |
| dependency | [C2354 v2](Yin_C_A2354_v2.md#decision-reviewed-single-crossing) | Two colors, reduced path freeness, shared and private coordinates, regularization and lifting through the auxiliary chain. |
| dependency | [C1287](Yin_C_A1287_v1.md#decision-reviewed-path-bound) | Subordination identity (3) and the private block cancellation. |
| dependency | [C726](Yin_C_A0726_v1.md#decision-reviewed-tracial-limits) | Omitted logarithms under shear elimination in (4). |
| dependency | [C839](Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Zero trace for positive-length reduced paths and embedding of vertex groups. |
| dependency | [C697](Yin_C_A0697_v1.md#decision-reviewed-finite-presentations) | Selected nonhalting instance with wreath and direct product determinant signs and residually finite quotient by the dyadic center. |
| dependency | [C700](Yin_C_A0700_v1.md#decision-reviewed-torsion-free-hyperlinear-family) | Central product, covering action, and (9)–(12) for the nonhalting machine before the two-generator reduction. |
| dependency | [C1288](Yin_C_A1288_v1.md#decision-reviewed-invisible-edges) | The two entries at position zero and the reduced powers giving an excluded case. |
| dependency | [C1601](Yin_C_A1601_v1.md#decision-reviewed-optimal-displacement) | The vertex splitting, free end generators and the two Baumslag–Solitar factors in the second excluded case. |

### Decision reviewed-abelian-incidences

| Field | Value |
| --- | --- |
| date | 2026-12-30T07:46 |
| status | proved |
| reason | The review checks the inverse expectation error and the transfer of the two projections for a fixed positive regularization before integration. The resulting sign and the example apply at arbitrary path lengths. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Graph and vertex assertions (1)–(3), with singular matrices, independently chosen incident images and the nonsofic example. |
| argument | [Argument](#argument) | The Schur bound (4), transfer of projections and ranks, uncharged crossings, the abelian quotient of the lift, and the limits of the method. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Height criterion for the determinant sign, subgroup restriction and invariance under coordinate translations. |
| dependency | [C1286](Yin_C_A1286_v1.md#decision-reviewed-abelian-metrics) | Unique abelian height, descent of the minimizing projections for (2) there and integral of their dimensions. |
| dependency | [C2352](Yin_C_A2352_v1.md#decision-reviewed-twisted-metrics) | Permutation twist (2), limiting projections, direct sums and metric minimization on the rank closure. |
| dependency | [C2369](Yin_C_A2369_v1.md#decision-reviewed-flag-prices) | Schur comparison, flag refinement and angle estimate through (10) in the proof of (8), with the indicated change of error. |
| dependency | [C695](Yin_C_A0695_v1.md#decision-reviewed-amenable-edges) | Finite table convention, and the ordering, labels, matching and repetitions in (5) for finitely generated abelian groups. |
| dependency | [C2354 v2](Yin_C_A2354_v2.md#decision-reviewed-single-crossing) | Two colors, reduced path freeness, shared and private coordinates, regularization and lifting through the auxiliary chain. |
| dependency | [C1287](Yin_C_A1287_v1.md#decision-reviewed-path-bound) | Subordination identity (3) and the private block cancellation. |
| dependency | [C726](Yin_C_A0726_v1.md#decision-reviewed-tracial-limits) | Omitted logarithms under shear elimination in (4). |
| dependency | [C839](Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Zero trace for positive-length reduced paths and embedding of vertex groups. |
| dependency | [C697](Yin_C_A0697_v1.md#decision-reviewed-finite-presentations) | Selected nonhalting instance with wreath and direct product determinant signs and residually finite quotient by the dyadic center. |
| dependency | [C700](Yin_C_A0700_v1.md#decision-reviewed-torsion-free-hyperlinear-family) | Central product, covering action, and (9)–(12) for the nonhalting machine before the two-generator reduction. |
| dependency | [C1288](Yin_C_A1288_v1.md#decision-reviewed-invisible-edges) | The two entries at position zero and the reduced powers giving an excluded case. |
| dependency | [C1601](Yin_C_A1601_v1.md#decision-reviewed-optimal-displacement) | The vertex splitting, free end generators and the two Baumslag–Solitar factors in the second excluded case. |
| review | [R2494](../audits/reviews/Yin_R_A2494_v1.md#finding) | Independent review of the entire claim, including the vertex estimate, the graph, the nonsofic example, exclusions and thirteen direct dependencies as used. |
