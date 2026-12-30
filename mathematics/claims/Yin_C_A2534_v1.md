---
author: Yin
---

# Heights at a maximal abelian algebra and logarithms on finite measured blocks

On 30 December 2026 UTC for Yin on [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S42](../strategies/Yin_S_A0042.md#route) and [S49](../strategies/Yin_S_A0049.md#route) I tested how to avoid a charge at each crossing of a path.
The comparison in [C2519](Yin_C_A2519_v1.md#an-error-in-the-inverse-expectation) needs projections in the **full** blocks of a vertex algebra for its angle term.
When the diagonal integer functions are available, even a block cut down by a measurable set admits the ordinary finite lattice minimum.
This gives a version in which the full blocks can be chosen by partitioning a probability space.
The determinant assumption here includes matrices with measurable coefficients.

## Statement

### The ring and height

Let \(M\) be a von Neumann algebra with a faithful normal tracial state, extended to \(\mathrm t\) by summing on matrix diagonals.
Use \(d\) for the trace dimension of a subspace represented by a projection in a matrix algebra over \(M\), \(r\) for rank and \(\ell=\mathrm t\log\) on bounded positive invertibles.
Write \(\ell_V(C)\) for the logarithm on the compression of \(C\) to \(V\), with the inherited trace.
Use \(\mathcal P\) for the integral of the logarithm on the positive singular values omitting the kernel.
Throughout, images and sums of subspaces are closed.

Let \(\mathcal A\subset M\) be a unital subring closed under adjoints, and assume
\[
      \mathcal P(T)\ge0\qquad\text{for every finite square matrix over }\mathcal A .
                                                                    \tag{1}
\]
Call a matrix over \(\mathcal A\) integral.
Zero padding allows rectangular matrices in (1).
Allow finite matrix operations over \(\mathcal A\) including rational scalar coefficients, adjoints and relative inverses in the affiliated algebra.
A relative inverse is the inverse between the supports extended by zero.
Call a subspace admissible if its projection is obtained by these operations.

There exists a finite nonnegative height \(h\) on the admissible subspaces.
It vanishes on zero and full subspaces, is additive on coordinate direct sums, is invariant under coordinate permutations and orthogonal complementation, and satisfies
\[
           h(\ker(T|_V))+h(TV)-h(V)\le\mathcal P(TP_V)                 \tag{2}
\]
for every admissible \(V\) and integral \(T\), with \(P_V\) the projection onto \(V\).

### Localization on measurable sets

For the rest assume that \(M\) has a maximal abelian von Neumann subalgebra
\(\mathcal D=L^\infty(X,\mu)\), with the given trace integration on this probability space.
Assume that \(\mathcal A\) contains all of \(L^\infty(X,\mathbb Z)\) and is fixed pointwise by a conjugate-linear involutive star automorphism of \(M\) conjugating the trace and acting by complex conjugation on \(\mathcal D\).
Take any height as above.

In a finite number \(a\) of coordinates take the mask \(p=1_E I_a\) of a measurable set \(E\subset X\), identifying a projection with its range when used as a space.
For a real positive definite ordinary \(a\)-square matrix \(C\) and real \(t\), put
\[
       b_C(t)=\min_{V\le\mathbb Q^a}
                   \big\{\log\det(D_V^* C D_V)+t\dim V\big\},
\]
where \(D_V\) is a column basis of the whole lattice \(V\cap\mathbb Z^a\).
The zero trial has value zero.
Then
\[
      \inf_{\substack{W\subseteq p\\W\ {\rm admissible}}}
             \{2h(W)+\ell_W(C)+t d(W)\}=\mu(E)b_C(t).                \tag{3}
\]
A minimizing space on the left is \(1_E\) times the scalar amplification of any minimizing \(V\), with complex span understood.
It suffices that \(C\) be prescribed on \(p\).

### The estimate on blocks

Use finitely many masks \(p_i=1_{E_i} I_{a_i}\) in separate coordinates and put \(p=\bigoplus_i p_i\).
Under an integral partial isometry with initial projection \(p\) and final projection the identity on the original inputs, identify these coordinates with all the inputs of a rectangular integral matrix.
Denote the matrix in the mask coordinates by \(T=Tp\).
One can equivalently start with any such \(T\) on \(p\).
Use the corner \(p M_{\sum_i a_i}(M)p\), with unit \(p\) and the inherited trace.
Let \(\mathbb E\) delete all off-diagonal blocks for this list of masks, retaining the whole corner on each block.
For real positive definite matrices \(C_i\), use \(C=\bigoplus_i 1_{E_i} C_i\) in the corner.
For \(L>0\) suppose \(C\ge e^{-L}p\).
Let \(P(t)\) on these inputs be the direct sum of the masked projections from the largest minimizers for \(b_{C_i}(t)\).

For any positive boundedly invertible \(H\) in the corner set \(Y=C^{-1/2}(T^*T+H)C^{-1/2}\).
Then
\[
 \boxed{
   \ell(T^*T+H)\ge\ell C+\int_0^L r(TP(t))\,dt
                      -\mathrm t\big[(\mathbb E(Y^{-1})-p)_+\big] .}   \tag{4}
\]
Also
\[
                      \int_0^L \mathrm t P(t)\,dt\ \ge\ -\ell C .       \tag{5}
\]
These estimates allow \(T\) to couple all the blocks.
The block sizes and number of masks do not enter the error.
In particular, after a unitary identification using partial translations, one need only know the inverse form on the full corners up to a small trace norm error.

## Argument

### Passing the height argument to this ring

Here is the extension of [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails), [C675](Yin_C_A0675_v1.md#argument) and [C676](Yin_C_A0676_v1.md#argument) used for (2).
It matters that the proof uses finite sections of formal polynomials over the original ring.
It requires no determinant hypothesis after adjoining a generator.

Every matrix constructed by the indicated operations has a graph on right affiliated columns given by a finite system over \(\mathcal A\), after projecting away auxiliary coordinates.
In fact use separate systems for intermediate variables, clear rational denominators and for \(y=F^\dagger x\) impose
\[
                            y=F^*w,\qquad F^*(Fy-x)=0 .
\]
They put \(y\) on the initial support of \(F\) and specify \(Fy\) as the projection of \(x\) onto its range module, since affiliated images equal the support modules.
This is the graph construction of C516 (3) and works for matrix relative inverses directly.
All projections on kernels, ranges, intersections and sums used below are obtained by finite operations, using \(F^\dagger F\) and \(FF^\dagger\) and block matrices.

In particular both logarithmic tails on positive singular values are finite.
Apply the two graph compressions of C516 (4) and the count comparison there with \(D\) the integral graph equations and \(J_x,J_y\) the two coordinate selectors.
The selected image of \(\ker D\) on the pair of coordinates is the graph, and its compression by each selector has the same support as the corresponding diagonal block of the graph projection.
The Gram bounds in that calculation use only contractivity of joint selection.
The two tail counts at \(u,u^{-1}\), \(0<u<1\), are thus bounded by the positive small singular counts through \(u\) of the stacks \(\binom D{J_y},\binom D{J_x}\), respectively.
Both bounds are integrable against \(du/u\) by (1).
In using compositions on supports and triangular elimination we use the [logarithmic ring and multiplicativity](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) as in C675, normalizing each nonzero corner trace and then multiplying back by its mass.

With this substitution the finite sections proof of C675 (2) applies, as can be checked at the following steps.

1. For a formal series on admissible spaces with Laurent inverse of finite pole order, C675 (3)–(5) compute the limit of the logarithm on its sections divided by their length and prove additivity under composition.
   The inverse forces the kernel into the last positions and the cokernel into the first positions within the pole order.
   Thus the two corrections in (5) there are finite fixed-section logarithms.
   All projections used to obtain them are finite expressions of the allowed kind.
   Removing a delay on the constant kernel reduces the pole order as in that proof.
2. For an admissible \(P\), write \(P=J\ker D\) on affiliated columns, \(D\) integral and \(J\) a selector, by using the graph of \(P\).
   The compression of an integral polynomial \(Z\) to \(P\) with such a Laurent inverse has limiting value at least \(-c(P)\) by C675 (6).
   Indeed the sections of the bordered polynomial with blocks \(0,D,D^*,J^*ZJ\) in (7) there are integral precisely in our ring.
   The only fixed costs come from the logarithms of \(D\) and of \(J|_{\ker D}\), finite by the graph estimates.
3. For an integral \(A\) acting on \(P\) and an integral \(B\) copying its kernel isometrically, suppose the image of \(A|_P\) and this copy split \(P\) orthogonally.
   The products of \(A+t^{2^{s-j}} B\) in C675, with \(j=1,\ldots,s\) in application order, are integral polynomials.
   The successive leading maps there give the limiting value \(s\mathcal P(AP)\) on compression.
   The uniform lower bound forces \(\mathcal P(AP)\ge0\).
   As in [the final step of C675](Yin_C_A0675_v1.md#combining-several-subspaces), apply this to direct sums and an output permutation whenever the lists of domains and of kernels plus images agree up to a common summand, zero padding and that permutation.
   Thus the corresponding sum of restricted logarithms is nonnegative.

Now use [the finite systems argument of C676](Yin_C_A0676_v1.md#finite-systems-of-linear-inequalities).
Failure of any finite system for a signed additive, permutation invariant height with (2) and zero value at zero gives, by rational elimination on the variable coefficients, an integer combination canceling the subspace variables with negative total cost.
Cancellation in the group completion of the direct sum monoid gives exactly the common summand condition just checked.
The remaining normalizations in C676 use subtraction of a multiple of dimension, the adjoint operation in (7) there and addition on two subspaces.
They still apply since the maps \((x,y)\mapsto x+T^*y\), coordinate projections and signed copies are all integral.
In particular averaging with the complementary value gives symmetry, and submodularity with the orthogonal complement gives nonnegativity.
Finally (2) for \(D\) and \(J|_{\ker D}\) above bounds the height of each admissible \(P\) by \(\mathcal P(D)+\mathcal P(JP_{\ker D})\).
The finite intersection argument in C676 now applies on the product of those bounded intervals.
This proves the claimed existence without assuming a height on arbitrary projections in \(M\).

### Subspaces of masks

For any integral partial isometry, height is preserved on admissible subspaces of its initial space by (2) on the map and its adjoint.
Every integral projection has height zero by (2) on the full domain.
For admissible subspaces in mutually orthogonal integral blocks, the height of their sum is the sum of their heights.
Indeed placing them in separate coordinates and adding uses an integral partial isometry on the direct sum of those blocks, with integral adjoint.
In particular a finite measurable splitting by masks is allowed for spaces already split by those masks.

For a rational subspace \(V\) of dimension \(a'\) the height on \(1_E V\) is
\[
                        \frac{\mu(E)}2\log\det(D_V^* D_V).           \tag{6}
\]
The lattice is primitive so its basis has an integral left inverse, by extending to a unimodular basis.
Use (2) first for \(D_V\) on \(1_E I_{a'}\), then for the inverse on the image.
The two logarithms are opposite by the ordinary determinant on these spaces and integration.
This proves one inequality of (3).

Fix the block \(p\) and put \(J_C(W)=2h(W)+\ell_W(C)\).
We recall the metric inequality of [C692 (7)](Yin_C_A0692_v1.md#changing-the-inner-product).
For an integral map \(T\) taking one block to another with metrics \(C,C'\), use the transformed spaces \(W[C]=C^{1/2}W\).
Then
\[
     J_C(\ker(T|_W))+J_{C'}(TW)-J_C(W)
             \le 2\mathcal P\big((C')^{1/2}T C^{-1/2}P_{W[C]}\big).   \tag{7}
\]
The triangular factorization there splits the metric change on \(W\) into the change on the kernel and the induced map on the quotient.
It needs only boundedly invertible changes on the metric spaces.
We use (7) also with full block metrics in \(M\), without assuming that transformed spaces are admissible.
For addition, with \(C\) on both inputs and the target, it gives
\[
 J_C(U)+J_C(V)+2\mathcal P\big((I-P_{V[C]})P_{U[C]}\big)
                               \ge J_C(U+V)+J_C(U\cap V).             \tag{8}
\]
Indeed the kernel is the signed diagonal copy of \(U\cap V\), whose \(J\) gains \(d(U\cap V)\log 2\) by the isomorphism with inverse coordinate projection.
On transformed spaces the common part of addition contributes exactly that much to twice the logarithm, and pivoting first on \(V[C]\) leaves projection off this space on \(U[C]\).
This is the proof of [C2369 (9)](Yin_C_A2369_v1.md#using-the-angles-in-a-flag).
In particular \(J_C\) is submodular.

### A minimizing sequence on a mask

The infimum in (3) is a finite concave Lipschitz function \(j(t)\) by nonnegativity of height and the two norm bounds on \(C\).
At a differentiability point of \(j\), any minimizing sequence \(W_b\) has dimensions tending to \(j'(t)\), by comparison at \(t\pm\epsilon\) and then taking \(\epsilon\downarrow0\).
For any two minimizing sequences their sums and intersections are minimizing by (8).
Thus \(P_{W_b}\) has a unique common limit \(P\) in rank for all such sequences.
For detail, the rank of the difference of two projections is bounded by the dimension of their join minus that of their meet.
The preceding dimension argument applied to arbitrary pairs of subsequences gives the rank Cauchy property.
A subsequence with summable successive rank errors has a limit in trace square norm, since the projections are bounded and the errors can be taken below \(4^{-b}\).
The limit is a projection in the corner, by bounded strong convergence in the trace representation.
Its rank difference from each subsequence term is at most the tail sum of the rank errors since all subsequent differences vanish on the intersection of their successive kernels.
The whole sequence therefore converges in rank.
The common-limit argument here is as in [C2352](Yin_C_A2352_v1.md#the-height-and-the-infimum).

Every sign function on \(E\) extended by one outside it preserves this objective by the partial isometry observation.
Consequently \(P\) commutes entrywise with the diagonal by uniqueness, hence has entries in \(\mathcal D\) by maximal abelianness.
It is a field of real orthogonal projections \(P(x)\) since the trial projections are fixed by the given real structure, which also preserves relative inverses.
The real structure is isometric for the trace square norm.
Each trial is taken in the mask.

The metric term and dimensions converge, using uniform polynomial approximation to the logarithm on the common spectral interval for \(P_{W_b} C P_{W_b}+p-P_{W_b}\).
Thus \(h(W_b)\) has a finite limit \(h_*\).
For every integral \(T\) on the mask we have
\[
                           \mathcal P(TP)\ge -h_* .                  \tag{9}
\]
In fact (2) gives the inequality before passing to the limit.
The bounded singular laws converge weakly by trace square convergence, and the zero masses converge by the rank bound.
Remove those atoms, truncate the logarithm from below and then decrease the cutoff to get (9).

Almost every range of \(P(x)\) is rational.
Indeed, for a real orthogonal projection \(P_0\) with nonrational range in \(\mathbb R^a\), the subgroup \(P_0\mathbb Z^a\) has nonzero vectors arbitrarily close to zero.
Otherwise choose a basis of the range among the projected vectors and reduce all the others modulo the lattice of that basis.
The subgroup has only finitely many representatives in a bounded fundamental region by separation.
Thus every projected vector has rational coordinates in that basis.
The kernel of \(P_0\) is then rational by rational elimination, and so is its orthogonal complement.
If nonrationality held on a set of positive measure, for every \(b>0\) one could select a finite list of integer rows, one at each point of a set of measure at least a fixed \(\delta>0\), such that
\[
                               0<\|T(x)P(x)\|<e^{-b}.
\]
Indeed use the first successful row in an enumeration, then truncate that enumeration and put zero elsewhere.
The tests are measurable.
This single integral row has \(\mathcal P(TP)\le-b\delta\), contradicting (9).

There are countably many rational subspaces.
On any finite selection of their level sets take the integral left inverses from (6), padded by zero rows to a common size, and take zero elsewhere.
Equation (9) now bounds the corresponding sum of log covolumes weighted by the measures by \(h_*\).
These covolumes are at least one by integral minors.
Taking increasing finite selections proves
\[
                 2h_*\ge \int_E \log\det(D_{V(x)}^*D_{V(x)})\,d\mu(x)
\]
where \(V(x)\) is the rational range.
Adding the compressed metric logarithm and the dimension term gives the reverse inequality of (3) at the differentiability point.
Both values in (3) are Lipschitz, proving equality for all \(t\).

### The estimate with one error term

For \(C\) as in the statement, (3) gives the infimum of \(J_C(W)+t d(W)\) in each block.
For the direct sum these minima add.
Indeed projection onto a whole block with its metric is contractive, so (7) splits off its image and the remaining kernel without increasing the sum.
Use the reverse inequality by separate minimizers.
The largest rational minimizers exist, decrease in \(t\) and take only finitely many values by [C2521](Yin_C_A2521_v1.md#restriction-is-contractive).
For clarity the bound on the integer exterior vectors gives attainment at each \(t\), and submodularity gives a largest minimizer and nesting.
A strictly decreasing step reduces the integer dimension.
For \(t>L\) all are zero since \(C_i\ge e^{-L}I\) on nonnull blocks and unweighted covolumes are at least one.
With \(S(t)=\operatorname{im}P(t)\) and \(S_*=S(0)\), integration of the slopes of these piecewise affine minima gives
\[
               J_C(S_*)=-\int_0^L d(S(t))\,dt .
\]
The trial \(p\) has \(J_C(p)=\ell C\), proving (5).

We explain how the flag proof of C2369 (8) applies with full corners and the inverse error in [C2519 (4)](Yin_C_A2519_v1.md#an-error-in-the-inverse-expectation).
From zero to \(S_*\) take the increasing flag obtained by lowering the parameter from above \(L\) to zero.
At every change separate the blocks, writing \(V_{j-1},V_j\) for successive spaces and \(t_j\) for the parameter of that change.
The two spaces in the changing block both minimize there by continuity of their affine values.
Put
\[
 \begin{split}
        W&=S_*\cap\ker T,\qquad W_j=W\cap V_j,\\
        B_j&=\overline{(p-P_{V_{j-1}[C]})W_j[C]}
                   \subseteq V_j[C]\ominus V_{j-1}[C],\qquad
        B_*=\bigoplus_j B_j .
 \end{split}
\]
The dimensions of the \(B_j\)'s are the successive increments of \(d(W_j)\).
Their projections belong to the full block algebra since each is supported in the changing block.
The projection from \(W[C]\) to \(B_*\) is triangular on the two flags.
On each successive difference its diagonal map is the projection off \(V_{j-1}[C]\), injective with dense image on that difference by the intersection defining \(W_{j-1}\).
It has finite logarithm by (8).
Summing (8) for \(W_j,V_{j-1}\) and using triangular additivity yields
\[
  \begin{split}
    J_C(W)+2\mathcal P(P_{B_*}P_{W[C]})
       &\ge\sum_j \big(J_C(W_j+V_{j-1})-J_C(V_{j-1})\big)\\
       &\ge-\sum_j t_j(d(W_j)-d(W_{j-1}))\\
       &=-\int_0^L d(\ker T\cap S(t))\,dt .                          \tag{10}
  \end{split}
\]
In the second line the enlarged space differs from \(V_{j-1}\) only in the changing block, where the old space minimizes at \(t_j\).
This use of (3) includes arbitrary admissible competitors in the full block.
Changes at zero, if any, contribute zero.

Take \(Q=P_{S_*[C]}-P_{B_*}\), in the full block algebra.
The Schur identity and \(\log x\le x-1\) give
\[
             \ell Y=\ell_Q(Y)-\ell_{p-Q}(Y^{-1})
                  \ \ge\ \ell_Q(Y)-\mathrm t[(\mathbb E(Y^{-1})-p)_+] .
\]
The second logarithm is bounded above by \(\mathrm t((p-Q)(Y^{-1}-p))\), so the expectation used here is precisely the one in (4).

The projection of \(Q\) onto \(S_*[C]\ominus W[C]\) is injective with dense image and has the same logarithm as the projection of \(W[C]\) onto \(B_*\).
Indeed the two compressions on the corresponding targets are the identity minus the two Grams of projection from \(S_*[C]\ominus W[C]\) into \(B_*\), with extra unit eigenvalues contributing zero, as in C2369 after (10).
Using \(Y\ge C^{-1/2}T^*T C^{-1/2}\) on \(Q\), this projection and the metric change on \(S_*\) give
\[
 \begin{split}
     \ell_Q(Y)
        &\ge 2\mathcal P(TP_{S_*})+\ell_W(C)-\ell_{S_*}(C)
                                     +2\mathcal P(P_{B_*}P_{W[C]})\\
        &\ge J_C(W)-J_C(S_*)+2\mathcal P(P_{B_*}P_{W[C]})\\
        &\ge\int_0^L r(TP(t))\,dt .
 \end{split}
\]
Here the induced change on the quotient by \(W\) has twice-logarithm \(\ell_{S_*}(C)-\ell_W(C)\), (2) bounds the logarithm on \(S_*\), and the last line uses (10).
All comparisons remain valid for a zero block, using value zero on the empty corner.
Adding \(\ell C\) proves (4).

The localization in (3) uses the diagonal integer functions twice, for the sign symmetries and for the selection of short nonzero rows.
It does not provide that hypothesis from the group-ring determinant sign alone.

## Current assessment

[Selected decision](#decision-reviewed-measured-blocks)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T10:57 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The height for the stated integral ring, exact minimum on a mask and inequalities (4) and (5) with arbitrary coupling. |
| argument | [Argument](#argument) | Extension of the graph and finite sections proofs, rationality at the minimum, the full block angle and a single trace norm error. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Graph on affiliated columns, inequalities (1) and (4) in the proof with the ring replaced here. |
| dependency | [C675](Yin_C_A0675_v1.md#decision-reviewed-formal-compression) | Formal sections, bounded compression cost and the direct sum assertion (2) with the verified substitutions. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Construction and normalization of the height by finite systems using the extended direct sum assertion. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Multiplicativity and logarithms of affiliated isomorphisms in normalized and summed finite corners. |
| dependency | [C692](Yin_C_A0692_v1.md#decision-reviewed-entropy-bound) | Change of metrics on subspaces and quotients as in (7). |
| dependency | [C2352](Yin_C_A2352_v1.md#decision-reviewed-twisted-metrics) | Common rank limit in the proof before any subgroup restriction, also verified here. |
| dependency | [C2521](Yin_C_A2521_v1.md#decision-reviewed-quotient-metrics) | Finite scalar lattice minimum and nested projections for the inverse form. |
| dependency | [C2369](Yin_C_A2369_v1.md#decision-reviewed-flag-prices) | The angle and complementary projection calculations in (8)–(10) with finite minimizing flags. |
| dependency | [C2519](Yin_C_A2519_v1.md#decision-reviewed-abelian-incidences) | The Schur comparison (4) with inverse error, now on full corners. |

### Decision reviewed-measured-blocks

| Field | Value |
| --- | --- |
| date | 2026-12-30T11:03 |
| status | proved |
| reason | The section argument for the height needs only matrices over the given ring. The diagonal signs and the short-row test locate the minimum and give its exact value. In (4) the angle projections belong to the full corners, with only the stated error for the conjugated inverse. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The height for the stated integral ring, exact minimum on a mask and inequalities (4) and (5) with arbitrary coupling. |
| argument | [Argument](#argument) | Extension of the graph and finite sections proofs, rationality at the minimum, the full block angle and a single trace norm error. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Graph on affiliated columns, inequalities (1) and (4) in the proof with the ring replaced here. |
| dependency | [C675](Yin_C_A0675_v1.md#decision-reviewed-formal-compression) | Formal sections, bounded compression cost and the direct sum assertion (2) with the verified substitutions. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Construction and normalization of the height by finite systems using the extended direct sum assertion. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Multiplicativity and logarithms of affiliated isomorphisms in normalized and summed finite corners. |
| dependency | [C692](Yin_C_A0692_v1.md#decision-reviewed-entropy-bound) | Change of metrics on subspaces and quotients as in (7). |
| dependency | [C2352](Yin_C_A2352_v1.md#decision-reviewed-twisted-metrics) | Common rank limit in the proof before any subgroup restriction, also verified here. |
| dependency | [C2521](Yin_C_A2521_v1.md#decision-reviewed-quotient-metrics) | Finite scalar lattice minimum and nested projections for the inverse form. |
| dependency | [C2369](Yin_C_A2369_v1.md#decision-reviewed-flag-prices) | The angle and complementary projection calculations in (8)–(10) with finite minimizing flags. |
| dependency | [C2519](Yin_C_A2519_v1.md#decision-reviewed-abelian-incidences) | The Schur comparison (4) with inverse error, now on full corners. |
| review | [R2513](../audits/reviews/Yin_R_A2513_v1.md#finding) | Independent verification of the full statement and proof, including (2)–(5) and the scope of the ring and real structure. |
