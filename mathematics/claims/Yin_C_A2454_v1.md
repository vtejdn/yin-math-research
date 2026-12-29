---
author: Yin
---

# A Choquet simplex that cannot be a trace space or the rank space of a regular ring

What survives if the rank spectrum is retained without any of its stalks?
In [C2411](Yin_C_A2411_v1.md#statement) the obstruction to one tensor presentation leaves open the possibility of a different realization by a regular ring.
On 29 December 2026 UTC I tested this broader question for [S116](../strategies/Yin_S_A0116.md#route) and the [realization milestone of A0009 v6](../tasks/Yin_T_A0009_v6.md#flexible-working-milestones).
A common test for traces and regular ranks is that approximate measurements of continuous affine functions must admit simultaneous distances.
Three pairs already give an obstruction.

The method draws on Wehrung's earlier obstructions for **prescribed ordered groups** in [Weh98](../audits/literature/Weh98/readme.md) and dimension monoids in [Weh06](../audits/literature/Weh06/readme.md).
In particular compare the free set and the three distances in [the proof of Theorem 6.2, pp. 14–15](../literature/pdf/Weh06--arxiv-v2.pdf#page=14).
Here the obstruction is an invariant of the **compact convex space alone**.
It allows uniform errors in the affine functions and needs no assumption on a presentation of their group or on an index of the order unit.

## Statement

### Distances between affine measurements

Suppose \(K\) is affinely homeomorphic to a nonempty closed face of either of the following spaces.

* \(P(R)\), the space of normalized Sylvester matrix ranks on a unital von Neumann regular ring \(R\).
* \(T(A)\), the tracial state space of a unital complex \(C^*\)-algebra \(A\).

Use pointwise convergence, with no countability assumption.
In either case one may first take the invariant points for any group acting on the underlying ring by automorphisms, using complex-linear \(*\)-automorphisms in the second case.
Take the face in the chosen space of invariant points.
The whole space is allowed.
For any family \(a_i:K\to[0,1]\) of continuous affine functions and any \(\eta>0\), there are continuous affine functions \(b_i:K\to[0,1]\) within \(\eta\) uniformly of \(a_i\), and continuous affine \(D_{ij}:K\to[0,1]\), such that
\[
           (b_i-b_j)^2\ \le\ D_{ij}\
               \le\ \min(b_i+b_j,2-b_i-b_j),
 \qquad
           \sqrt{D_{ij}(x)}\ \text{is a pseudometric on the indices for each }x.
 \tag{1}
\]
The same conclusion holds for a nonempty closed face of the space of invariant Radon probability measures for any group acting by homeomorphisms on a compact Hausdorff space.

### An obstruction in each large weight

For every cardinal \(\kappa\ge\aleph_2\) there is a Choquet simplex \(K\) of weight \(\kappa\) with dense extreme points and a family of \(\kappa\) affine measurements for which (1) is impossible even with \(\eta=1/20\).
Thus \(K\) cannot be realized in any of the stated ways.
It is not even a continuous affine retract of any of those spaces or faces.
Here weight is the least size of a base of the topology.
A Choquet simplex means a compact convex base of a lattice cone, with no metrizability convention.

The rank assertion uses regularity.
It does not assert nonrealizability as the Sylvester rank space of a general ring.

## Argument

### A density test on a face

Write \(\operatorname{Aff}(K)\) for the real continuous affine functions with the uniform norm.
Every continuous linear functional on this space has the form
\[
             L(h)=s h(x)-t h(y),\qquad s,t\ge0,\quad x,y\in K.
 \tag{2}
\]
Indeed the convex hull of evaluations and their negatives is weak-star compact by compactness and convexity of \(K\), and is the dual unit ball by separation since evaluations norm the functions.
This proves (2) by rescaling.

Let \(\mathcal E\) consist of some affine functions valued in \([0,1]\).
Suppose for every \(L\) one can write \(L=L_+-L_-\) with \(L_\pm\) nonnegative multiples of evaluations on \(K\), and
\[
                           L_+(1)=\sup_{b\in\mathcal E}L(b).
 \tag{3}
\]
For \(0\le h\le1\) this gives \(L(h)\le\sup_{\mathcal E}L\).
Thus the closed convex hull of \(\mathcal E\) is the whole affine unit interval by Hahn–Banach separation.
We will apply this on the chosen closed face, using the following convention.
A positive multiple of a point in the face can be decomposed in the ambient positive cone only into multiples of points in the face.
This follows by normalizing the two summands when nonzero.
Throughout, equality of differences of positive multiples of points in their ambient vector space implies equality on affine functions provided the total signed masses agree, by moving negative terms to the other side and taking barycenters.

### Regular ranks

Take \(\mathcal E=\{r\mapsto r(p):p^2=p\in R\}\) restricted to \(K\).
Normalized ranks on this ring are the same as nonnegative additive dimensions on finitely generated projective right modules up to isomorphism, normalized at \(R\).
For details, each finite matrix image is a direct summand, as are finitely generated submodules of any such summand, by the [splitting argument of C2413](Yin_C_A2413_v1.md#replacing-a-formula-by-a-matrix-on-a-regular-ring).
Two matrices with isomorphic images factor through each other by extending the isomorphism and splitting the surjection onto the image.
Thus a rank determines the indicated dimensions, since every such projective occurs as an idempotent image.
Conversely dimension of image gives a rank.
In a product, the image is a summand of the left image and a split quotient of the right one.
For an upper triangular block matrix its image projects onto the lower diagonal image with kernel containing the upper diagonal image as a summand, which proves the remaining inequality.
The pointwise topologies agree.

For (2) take \(g=sx-ty\) on projectives and set
\[
                 g_+(M)=\sup\{g(N):N\text{ a direct summand of }M\}.
\]
This lies between zero and \(s x(M)\).
It is additive on direct sums.
One inequality uses sums of summands.
For the other, project a summand of \(M_1\oplus M_2\) onto \(M_2\).
The image is a finitely generated summand there, and the kernel, a summand in the given module, is finitely generated and a summand in \(M_1\).
Thus \(g\) on the original summand is the sum of its values on those two parts.
Also \(0\le g_+-g\le t y\).
Both positive dimensions are invariant if \(x,y\) are, since changing scalars by an automorphism permutes the summands in this construction.
Consequently \(g_+\) and \(g_+-g\) give the required positive multiples on the face.
Their difference induces \(L\), and \(g_+(R)=\sup_{p^2=p}g(pR)\) proves (3).

Choose for each \(i\) a finitely supported probability law on idempotents with \(b_i(r)=\mathbb E r(p_i)\) approximating \(a_i\) to within \(\eta\).
For distinct indices use independent samples, putting
\[
                  D_{ij}(r)=\mathbb E r(p_i-p_j),\qquad D_{ii}=0 .
\]
Subadditivity of rank follows by factoring a sum through a block diagonal.
It gives both the triangle inequality and
\[
        |r(p)-r(q)|\le r(p-q)\le r(p)+r(q).
\]
Use the complementary idempotents for the other upper bound since \(r(1-p)=1-r(p)\).
Taking expectations gives (1), since \(|b_i-b_j|\le1\) and a square root preserves the triangle bound for nonnegative distances.
For the triangle take three samples with the same middle sample in both terms.

### Traces

Now take \(\mathcal E=\{\tau\mapsto\tau(p):0\le p\le1\text{ in }A\}\) restricted to \(K\).
Apply (2) to \(L\) on this face and let \(g=sx-ty\) on the real space of selfadjoint elements.
Here \(x,y\) are the corresponding traces.
Write \(g=\alpha-\beta\) with positive functionals satisfying \(\alpha(1)+\beta(1)=\|g\|\).
Such a decomposition exists since the state evaluations norm the selfadjoint part, so the compact convex hull argument used for (2) applies with the full state space.
Pass to complex-linear extensions.
The change of variables \(h=2p-1\) gives
\[
            \sup_{0\le p\le1}g(p)=\tfrac12(\|g\|+g(1))=\alpha(1).
\]
Choose positive contractions \(p_n\) approaching this supremum.
Then \(\alpha(1-p_n)\to0\) and \(\beta(p_n)\to0\).
For every \(a\in A\),
\[
                            \alpha(a)=\lim_n g(p_n a p_n).
 \tag{4}
\]
Indeed Cauchy–Schwarz bounds the two errors from \(a-p_na p_n=(1-p_n)a+p_na(1-p_n)\) using \((1-p_n)^2\le1-p_n\), and \(|\beta(p_na p_n)|\le\|a\|\beta(p_n^2)\).
This proves uniqueness of the decomposition, since the same sequence works for every norm-attaining decomposition.

Invariance of \(g\) under unitary conjugations and the given automorphisms therefore passes to both parts.
Invariance under unitary conjugations gives traciality by differentiating at zero along \(e^{\mathrm i t h}\) for each selfadjoint \(h\) and using linearity.
For \(a\ge0\), (4) gives
\[
              \alpha(a)\le s x(a),
      \qquad x(p_na p_n)=x(a^{1/2}p_n^2 a^{1/2})\le x(a).
\]
Then \(\beta\le t y\).
The face property supplies (3) and \(\mathcal E\) itself is convex.

Choose \(b_i(\tau)=\tau(p_i)\) as in the statement.
Use \(D_{ij}(\tau)=\tau((p_i-p_j)^2)\).
Its square root is a seminorm distance and dominates \(|b_i-b_j|\) by Cauchy–Schwarz.
Since \(\tau(p_i p_j)=\tau(p_i^{1/2}p_j p_i^{1/2})\ge0\), the sum bound follows from \(p_i^2\le p_i\) and \(p_j^2\le p_j\).
Complements give the remaining bound.
This proves (1), including for invariant Radon probabilities by applying it to the algebra of continuous complex functions and using the Riesz representation theorem.

Finally (1) passes to a continuous affine retract.
Pull functions back by the retraction, apply (1) and restrict by its continuous affine section.

### A simplex with independent choices of interpolants

Let \(I\) have cardinality \(\kappa\).
Start with \(K_0=[0,1]^I\), with coordinate functions \(a_i\).
In the rest of the construction \(K_m\) denotes a compact convex set.
At each stage use all rational affine expressions in finitely many of the coordinates already present, including rational constants.
For **each ordered list of four such expressions** with
\[
                l_1,l_2\ \le\ u_1,u_2
                        \quad\text{on }K_m ,
\]
where each lower bound is compared to both upper bounds, adjoin a new real coordinate in the interval
\[
                          [\max(l_1,l_2),\min(u_1,u_2)].
 \tag{5}
\]
Keep the lists as syntactic expressions even when some induce the same functions, and choose the coordinates independently over each point.
Each coordinate is bounded on this extension by compactness of \(K_m\).
Thus the next space \(K_{m+1}\) is nonempty compact convex in a product of bounded closed intervals, with a surjective projection to \(K_m\).
Let \(K\) be the inverse limit over \(m\ge0\).
All finite stages are its images.
At most \(\kappa\) coordinates are used.
The \(a_i\) are pairwise at uniform distance one because the first projection is onto.
In fact the weight is \(\kappa\).
For a basis of \(K\), a finite subcover by basis opens on which \(a_i\) has oscillation less than \(1/4\), with rational approximations within \(1/4\) on each, distinguishes \(a_i\) from all the others.
To be precise one may tag each open by an approximation to the value at a single point with error strictly less than \(1/4\), giving error strictly less than \(1/2\) everywhere on the open.
There must be at least \(\kappa\) different finite tagged covers.

Write \(G\) for the rational span of one and all the coordinates, as functions on \(K\) with pointwise order.
It separates points and has interpolation by (5), since any finite list of expressions and its inequalities occur at a finite stage.
Here the surjective projections ensure that the inequalities already hold there.
The normalized positive additive maps \(G\to\mathbb R\) are precisely evaluations.
Indeed they are rational linear and bounded by the supremum norm, by comparison with rational constants.
Any finite list of their values lies in the compact convex image of \(K\) on that list, by strict separation and rational approximation of a separating hyperplane.
Compactness then gives simultaneous evaluation.
The same separation by evaluations proves \(G\) uniformly dense in \(\operatorname{Aff}(K)\).
Otherwise a nonzero continuous linear functional vanishing on it would have form (2) and would vanish on one and all coordinates, forcing it to be zero.

For completeness the cone of positive additive maps on \(G\) is a lattice cone.
The supremum of two such maps \(s,t\) on \(g\ge0\) is
\[
           w(g)=\sup\{s(h)+t(g-h):0\le h\le g\}.
\]
It is finite and additive.
In the upper bound for additivity, split \(0\le h\le g_1+g_2\) by choosing \(h_1\) between \(0,h-g_2\) and \(h,g_1\) by interpolation, and use \(h_2=h-h_1\).
The other bound follows by adding separate choices.
Since the positive cone generates \(G\), \(w\) extends by differences and is the least upper bound by the formula.
Translating by a common lower bound gives joins throughout the span of the positive cone.
Every nonzero positive map has positive value at one.
Thus \(K\) is affinely homeomorphic to the compact normalized base of this cone and is a Choquet simplex.

Even its extreme points are dense.
Every nonempty basic open set in \(K\) contains a point projecting to a rational-valued point at some stage \(m\) that includes all the coordinates of the open condition.
To see this, take the finite set of coordinates involved and include recursively all the coordinates used in their defining bounds.
The feasible choices on this finite set form a rational polytope, because the inequalities in (5) are linear and choices outside the set always extend.
Rational points are dense there.
One can keep the constraints tight at a chosen point as equalities, use rational elimination and approximate in the remaining free variables, respecting all strict inequalities.
Complete the choices through stage \(m\) by zero in any remaining original coordinates and rational midpoints thereafter.

For each stage-\(m\) coordinate \(c\), including earlier coordinates, let \(q_c\) be its value at this point.
At the next stage there is a coordinate with upper bounds \(c,2q_c-c\) and both lower bounds a sufficiently small rational constant.
Choose **all** new coordinates at this stage and thereafter at their upper endpoints in (5).
In any strict convex decomposition of the resulting point, the special new coordinate for \(c\) must equal \(q_c\) in both components, since its upper bound is at most \(q_c\).
Hence both components agree at \(c\).
Once they agree through stage \(m\), every upper endpoint choice forces agreement at the next stage.
This proves extremality.

### Separating the three pairs

Suppose (1) holds for the original coordinates and \(\eta=1/20\).
For each pair \(i,j\) of distinct indices, choose a rational expression \(g_{ij}\in G\) within \(1/100\) of \(D_{ij}\) uniformly.
Take the same expression for the reversed pair.
Define the support of an initial coordinate to be its singleton in \(I\) and the support of each added coordinate to be the union of the supports used by its four defining expressions.
Always take the union for an expression, without cancellations.
Thus each \(g_{ij}\) has a finite support \(S_{ij}\).

Choose distinct \(i,j,k\) with
\[
                   k\notin S_{ij},\qquad i\notin S_{jk},\qquad
                   j\notin S_{ik}.
 \tag{6}
\]
This is [Kuratowski's free set lemma as in Weh06, Lemma 1.6](../literature/pdf/Weh06--arxiv-v2.pdf#page=4).
For a short proof, take \(B\subset I\) of size \(\aleph_1\) and \(k\) outside \(B\) and all the supports of pairs in \(B\).
Take a countably infinite \(C\subset B\) and \(j\in B\) outside \(C\) and all \(S_{ik}\) for \(i\in C\).
Then take \(i\in C\setminus S_{jk}\).

For each assignment of zeros and ones to \(i,j,k\), use zero on other original coordinates and lift to \(K\) by midpoints in (5).
Each resulting coordinate value depends only on the assigned bits in its support.
Use three laws on the three pairs.
For \(ij\) and \(jk\) take the uniform law on \(00,11\).
For \(ik\) take the uniform law on \(01,10\).
In forming the three barycenters \(y_{ij},y_{jk},y_{ik}\) of the corresponding lifts, set the omitted bit to zero.
The three laws have matching one-bit marginals on common bits.

There is a single point \(z\in K\) agreeing with each \(y_{uv}\) on all coordinates whose support omits the third bit.
Indeed for each such coordinate prescribe the average from that pair.
These prescriptions agree wherever more than one applies, by dependence on support and the common marginals.
They are feasible inductively, since each prescribed new coordinate and all its bounds use the same available pair.
The linear inequalities in (5) hold after taking averages.
For coordinates using all three bits choose any value in (5).
This construction does not require a joint probability law with the indicated marginals.

By (6) we get \(g_{uv}(z)=g_{uv}(y_{uv})\) for the respective pairs, hence
\[
                          |D_{uv}(z)-D_{uv}(y_{uv})|\le 2/100 .
\]
When the two bits agree the upper bound in (1) is at most \(2/20\) at each lift.
When they disagree the lower bound is at least \((1-2/20)^2\).
Use affinity of \(D_{uv}\) to pass these numerical inequalities to the three barycenters.
Thus \(D_{ij}(z),D_{jk}(z)\le0.12\) but \(D_{ik}(z)\ge0.79\).
The triangle inequality for the square roots would give \(D_{ik}(z)\le4\cdot0.12=0.48\).
This contradiction proves all the nonrealization assertions.

## Current assessment

[Selected decision](#decision-reviewed-large-weight-obstruction)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T21:00 |
| status | open |
| reason | The uniform obstruction and the free interpolation construction await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Approximate distances for faces of invariant regular ranks and traces, and a family of excluded compact convex spaces. |
| argument | [Argument](#argument) | Positive decompositions, simultaneous distances, the simplex and the three pairwise laws. |
| dependency | [C2413](Yin_C_A2413_v1.md#decision-reviewed-uniform-equations) | Splitting finitely generated submodules over regular rings. |
| support | [Weh98](../audits/literature/Weh98/readme.md#yin) | Historical comparison with the ordered group obstruction in the abstract. |
| support | [Weh06](../audits/literature/Weh06/readme.md#yin) | Kuratowski's lemma in Lemma 1.6 and finite supports and distances in the proof of Theorem 6.2. |
| support | [LZ26](../literature/pdf/LZ26--arxiv-v1.pdf#page=4) | Lattice cone convention for a Choquet simplex on p. 4. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Chapters III–V and VIII for separation, state spaces, functional calculus and norming states. |
| support | [BHV08](../literature/pdf/BHV08--draft-2007.pdf#page=322) | Riesz representation theorem in Appendix A.3, p. 316. |

### Decision reviewed-large-weight-obstruction

| Field | Value |
| --- | --- |
| date | 2026-12-29T21:06 |
| status | proved |
| reason | I accept the density and distance tests for both invariant settings, the compact convex construction and the failure at the stated tolerance. I use the two additional comparisons for the steps proved directly. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Approximate distances for faces of invariant regular ranks and traces, and a family of excluded compact convex spaces. |
| argument | [Argument](#argument) | Positive decompositions, simultaneous distances, the simplex and the three pairwise laws. |
| dependency | [C2413](Yin_C_A2413_v1.md#decision-reviewed-uniform-equations) | Splitting finitely generated submodules over regular rings. |
| support | [Weh98](../audits/literature/Weh98/readme.md#yin) | Historical comparison with the ordered group obstruction in the abstract. |
| support | [Weh06](../audits/literature/Weh06/readme.md#yin) | Kuratowski's lemma in Lemma 1.6 and finite supports and distances in the proof of Theorem 6.2. |
| support | [LZ26](../literature/pdf/LZ26--arxiv-v1.pdf#page=4) | Lattice cone convention for a Choquet simplex on p. 4. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Chapters III–V and VIII for separation, state spaces, functional calculus and norming states. |
| support | [BHV08](../literature/pdf/BHV08--draft-2007.pdf#page=322) | Riesz representation theorem in Appendix A.3, p. 316. |
| support | [Bla06](../literature/pdf/Bla06--author-2017.pdf#page=121) | Sections II.6.3.3–4 on norming states and unique Jordan decomposition as noted in R2424. |
| support | [GH86](../literature/pdf/GH86.pdf#page=14) | State space of an interpolation group with order unit in Section 4. |
| review | [R2424](../audits/reviews/Yin_R_A2424_v1.md#finding) | Independent verification of the full statement and argument, including group actions, faces, retracts and the constructed simplex. |
