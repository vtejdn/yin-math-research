---
author: Yin
---

# Rank changes of individual lamp coefficients under finite regular expressions

A delegated researcher for Yin developed this project deduction on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S23](../strategies/Yin_S_A0023.md#successive-projections-in-a-fixed-group-trace).
The [pencil of C596](Yin_C_A0596_v1.md#statement) has divergent negative logarithm on adjoining one independent cyclic variable, although all algebraic matrix tests on its base have finite logarithms.
Realizing both coefficients in the actual rational regular closure of an overgroup would thus give an integral counterexample by [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails).
We use the linear estimate behind [sparse resampling in C504](Yin_C_A0504_v1.md#a-cocycle-on-the-ambient-group) to obstruct this realization.
A change of a very small coefficient can have large rank even if the singular values change very little.

## Statement

Let \(H=\bigoplus_{\mathbb N}D_8\), with \(D_8\) dihedral of order eight.
Write \(z_i\) for the central involution at site \(i\).
For a discrete group \(G\) use the left regular representation, the group trace \(\tau\) and rank given by the trace of the range projection.
Write \(R_{\mathbb C}(G)\) for the [actual regular closure](Yin_C_A0516_v1.md#statement) of \(\mathbb CG\) in \(L^0(\mathcal N(G))\).
This permits finite expressions with relative inverses.

Fix any function \(F\) satisfying [C596, (1)](Yin_C_A0596_v1.md#statement).
There are \(U,X_0,X_1\) on \(H\) with **all** the properties in parts 1–3 of that statement and the following additional property.
For every overgroup \(G\ge H\) admitting a homomorphism
\[
 \rho:G\longrightarrow W=\left(\bigoplus_{i\in I}K_i\right)\rtimes\Gamma
                                                                    \tag{1}
\]
as below, one has
\[
                    U,\ X_0,\ X_1\ \notin R_{\mathbb C}(G)
                         \quad\text{individually}.                 \tag{2}
\]
The groups are discrete and \(\Gamma\) acts by permuting the factors by isomorphisms.
Require that \(\rho(H)\) be in the direct sum, that \(\rho\) be injective on the center of \(H\), and that the dimensions of elementary abelian \(2\)-subgroups of the individual \(K_i\) be uniformly bounded.
There is no assumption on the stabilizers, the kernel of \(\rho\) outside \(H\), or approximation properties of the groups.
For example (2) holds for every embedding of \(H\) in the lamp subgroup of an ordinary permutational wreath product with a fixed finite lamp group.
The same conclusion holds on any further overgroup to which the homomorphism extends.

Here are quantitative statements and a result for the **original** coefficients.
Use the [pencil blocks and traces of C596](Yin_C_A0596_v1.md#a-single-rational-coefficient-with-absolutely-summable-group-expansion).
For each such block \(\beta\) write \(b_\beta\) for its selector index, \(i_\beta\) for the site of the last sign in that selector, \(D_\beta\) for its padded size and \(\theta_\beta=2^{-b_\beta}/(16D_\beta^2)\).
Use \(d=1\) before the optional [cyclic enlargement of C596](Yin_C_A0596_v1.md#allowing-an-initial-interval-of-zero-angle-costs) and its size \(d\) when it is used.
The new construction adds a finite set \(J_\beta\) of sites for each pencil block with
\[
                 |J_\beta|=2\lceil1/\theta_\beta\rceil .
\]
For \(S\subseteq H\) write \(s_\rho(S)\) for the size of the union of the lamp supports of \(\rho(x)\), \(x\in S\).
For a scalar expression \(P\) in group elements of \(G\), complex scalars, addition, multiplication, adjoints and relative inverses, put
\[
       c_\rho(P)=\sum_{\text{occurrences of }g}3^{a(g)}
                   |\operatorname{supp}_{\rm lamp}\rho(g)| ,
\]
where \(a(g)\) counts the relative inversions enclosing that occurrence and the support uses the direct sum component of (1).

Suppose only that \(\rho(H)\) lies in the direct sum.
If \(P\) realizes either \(X_0\) or \(X_1\), then
\[
 \begin{array}{ll}
 \displaystyle\sum_\beta\theta_\beta\,
       s_\rho(\{z_j:j\in J_\beta\})\le4d^2c_\rho(P)
                     &\text{for the new construction},\\[4pt]
 \displaystyle\sum_\beta\theta_\beta\,
       s_\rho(\{z_{i_\beta}\})\le2d^2c_\rho(P)
                     &\text{for the original construction}.
 \end{array}                                                       \tag{3}
\]
The sums use just the pencil blocks.
The bounds also hold for the respective sums over any finite selection of pencil blocks when \(P\) realizes the corresponding partial coefficient.

For the original construction use the least power of two for each padded pencil size.
Take \(G=H\rtimes\Gamma\) with \(\Gamma\) acting by permutations of the sites and isomorphisms on the factors.
Assume that the selector sites and the matrix sites lie in disjoint invariant sets, counting the reserved and optional enlargement sites as matrix sites.
Assume also that for each terminal site \(i_\beta\) its stabilizer has finite orbits on the sites.
Then (2) holds for the original construction.
If one reverses all the selector signs in that construction, the same result holds **without** the disjoint invariant sets assumption.
These assertions concern fixed finite expressions.
Each of the three coefficients is still approximable by rational group-ring elements in rank and coefficient norm.
We do not exclude an arbitrary overgroup or prove divergence for an integral matrix.

## Argument

### Two choices of a perturbation

Keep the power blocks of C596.
For a pencil block start with the rational \(n\)-square matrices \(A_0,B_0\) and nonzero \(T=vw^{\mathsf T}\) of [C596, (13)](Yin_C_A0596_v1.md#a-rational-pencil-with-a-rank-change-at-a-generic-parameter).
Use the pair
\[
          A(u)=A_0+uT,\qquad B(u)=B_0+uT .
\]
The [finite test argument of C596, (7)–(8)](Yin_C_A0596_v1.md#keeping-the-ranks-of-finitely-many-tests) works for this simultaneous perturbation.
Indeed both \(T\) and \(T^{\mathsf T}\) kill the coordinate columns of the two kernel bases used there.
Thus the old kernels of \(Y^*\) and \(Z\) persist for the triangular form of every test, and the upper right block is unchanged on \(\ker Z\).
The old ranks of \(Y\) and \(Z\) persist near zero by their nonvanishing minors, so the rank formula there gives constant test ranks.
Keep the doubling in (14) of C596, the tests with both signs and the zero padding.
The same continuity argument gives a finite bound \(C_\beta\) for the negative logarithmic costs of the listed tests for all sufficiently small \(u\).
By (13) there,
\[
                     \det(A(u)-zB(u))=u(1-z)p_\beta(z)
                     \qquad(0\ne p_\beta\in\mathbb Q[z]).
                                                                    \tag{4}
\]

Choose \(b_\beta\) as in [C596, (16)](Yin_C_A0596_v1.md#a-single-rational-coefficient-with-absolutely-summable-group-expansion) and now take the indicated \(J_\beta\), disjoint for different blocks and separate from all previous types of sites.
These countably many finite sets fit on \(H\) by partitioning the sites in advance.
Write the central signs on the two equal halves of \(J_\beta\) as \((-1)^{x_j}\), \((-1)^{y_j}\), respectively, with \(x,y\) binary vectors.
Use the central element \(f_\beta\) taking value one when \(x\cdot y=0\) in \(\mathbb F_2\) and two otherwise.
It belongs to the rational group ring by expanding the finitely many sign projections.
For every nonzero translation \((a,b)\) of the pair of binary vectors, \(f_\beta\) changes at exactly half the points.
Indeed the change in the dot product is the nonconstant affine function \(a\cdot y+x\cdot b+a\cdot b\).

Use \(u=\eta_\beta f_\beta\) with \(\eta_\beta>0\) rational.
Take it small enough for both values of \(u\) to satisfy the test bounds and for
\[
                256^{2n}|2\eta_\beta(1-z)p_\beta(z)|^2
                      \le \exp(-1/\theta_\beta)\qquad(|z|\le h)
\]
at the block index \(h\) of C596.
Require also that each entry of \(\eta_\beta f_\beta T\) have coefficient norm at most \(\epsilon_\beta/2\) for the bound in C596.
The norm of \(f_\beta\) is finite before this choice.
For \(C=A_0,B_0\) separately require that
\[
      \|C+\eta_\beta T\|_{\rm HS}^2\ne
                              \|C+2\eta_\beta T\|_{\rm HS}^2 .       \tag{5}
\]
Each difference is a nonzero polynomial in \(\eta_\beta\) by the quadratic coefficient, so both requirements are possible.
The two matrices in each pair have rank at least \(n-1\) for sufficiently small \(\eta_\beta\), by minors at zero.

Use these new pairs in [C596, (19)](Yin_C_A0596_v1.md#a-single-rational-coefficient-with-absolutely-summable-group-expansion).
Each entry still has coefficient norm at most \(\epsilon_\beta\) because the initial entries have modulus below \(\epsilon_\beta/2\).
The zero diagonal of the doubled pair preserves the separation of Fourier supports there.
On each block the added central projections split its trace into two weights summing to the previous weight.
The [power and angle bounds](Yin_C_A0596_v1.md#bounds-for-the-powers-and-angles) therefore continue to hold, since the pencil part still squares to zero and the rectangular row test has the common bound.
For [each fixed algebraic matrix test](Yin_C_A0596_v1.md#all-algebraic-matrix-tests-on-the-base) its finitely many group coefficients avoid \(J_\beta\) and the matrix sites of \(\Phi_\beta\) eventually.
The same testing argument then applies separately on the two subprojections with the common bound, so the sum of their costs is at most \(\theta_\beta C_\beta\) eventually.
The regular closure conclusion follows as in that proof.
By (4) both values of \(u\) give invertible unpadded pencils for transcendental \(z\).
The [determinant computation of C596](Yin_C_A0596_v1.md#the-central-variable) contributes at least one per block for such \(z\) and \(h\ge |z|\), after summing the two weights.
It also shows that for fixed algebraic \(z\) only finitely many blocks can have \((1-z)p_\beta(z)\ne0\), since the integral there is finite.
This gives the same support, strict rank losses and independent cyclic conclusion as in C596.
Finally its [cyclic enlargement](Yin_C_A0596_v1.md#allowing-an-initial-interval-of-zero-angle-costs) works unchanged for \(F(2)=0\).
It replaces each pencil coefficient by a fixed nonzero multiple of its product with \(F_{11}\) on new sites.

### Swapping lamps in a second representation

Enlarge the lamp at \(i\) in \(W\) to \(K_i\times K_i\times\mathbb Z\).
Transport the two copies by the same isomorphisms and the last factor by the identity when permuting sites.
Write \(\widetilde W\) for the new semidirect product.
Use the first copy for the inclusion \(W\le\widetilde W\).
The map
\[
                         g\longmapsto (g,\rho(g))
                             \in G\times\widetilde W
\]
gives an [actual subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) preserving the trace, ranks and relative inverses.
Denote the corresponding embedding of operators by \(\iota\).

Use independent Bernoulli marks of probability \(\epsilon\in(0,1)\) on the sites, taking the spectral projections of arcs of probability \(\epsilon\) in the added cyclic coordinates.
On the enlarged lamp algebra swap the two copies at each marked site.
This is a trace-preserving involutive automorphism.
On each site it is the swap on a central projection and the identity on the complement, so the formula holds on finite products and extends by the trace Hilbert space isometry.
It commutes with the action of \(\Gamma\), so it extends fixing the group operators of \(\Gamma\), and also fixing the first factor \(G\).
Indeed the covariance gives the product and adjoint identities on finite sums of lamp coefficients times group operators, and the trace at the identity is unchanged.
Write \(\sigma\) for this automorphism and its extension to affiliated operators.

The two versions of \(\iota(g)\) differ by rank at most \(\epsilon|\operatorname{supp}_{\rm lamp}\rho(g)|\), since the lamp part changes only when at least one of its sites is marked.
[Subadditivity, the product inequality and the factor three for relative inversion in C417, (8)](Yin_C_A0417_v1.md#operations-and-limits) give
\[
        \operatorname{rk}(\iota(P)-\sigma\iota(P))
                           \le\epsilon c_\rho(P).                   \tag{6}
\]
Here \(\iota(P)\) denotes the evaluated expression.
The argument uses no bounds on the norms of its intermediate expressions.

### Comparing the two evaluations on a central projection

Write old and new for the images of the \(H\)-operators by \(\iota\) and \(\sigma\iota\).
The two versions of all central signs commute with one another and with both copies of \(H\).
In fact if \(a,b\in H\) commute, their images in the target lamp group commute at each coordinate, since \(\rho(H)\) is in the direct sum.
After swapping on any set of sites the old image of \(a\) still commutes with the new image of \(b\), since the two copies at a site commute.
The first factor \(G\) also preserves the commutation.
The same observations apply with the marks fixed by central projections in the enlarged lamp algebra.

Call block \(\beta\) active when its selector, the full central matrix corner of \(\Phi_\beta\), the two reserved matrix corners and any enlargement corner are all present.
In particular its old activation probability is
\[
               p_\beta^{\rm act}
                  =\frac{2^{-b_\beta}}{4D_\beta d}
                  =\frac{4D_\beta}{d}\theta_\beta.                  \tag{7}
\]
This follows from the independent signs and the matrix units of [C596](Yin_C_A0596_v1.md#a-single-rational-coefficient-with-absolutely-summable-group-expansion).
Activation events for different old blocks are disjoint.

Fix \(l=0\) or \(1\) and put \(V=\iota(X_l)-\sigma\iota(X_l)\).
Consider a nonzero joint sign projection on which the old block is active, refining it to fix the new activation and both values of \(f_\beta\) when present.
Use its normalized trace temporarily.
The old coefficient there is the doubled and padded matrix in one diagonal position of the \(4\)-square reserved corner and one diagonal position of the \(d\)-square enlargement, up to a common nonzero scalar.
Its matrix algebra has size \(4D_\beta d\) and carries the normalized matrix trace.
Indeed the joint projection commutes with every old matrix unit and their diagonal sum is the identity on it, so each diagonal unit has equal trace.
This remains true on every further nonzero cut by commuting signs or marks.
The same reasoning applies to a new active block.

* If the new block is inactive, conjugate by the old unitary on the \(\Phi_\beta\) sites acting by \(I_n,-I_n\) on the two halves of the doubled matrix and by the identity on the padding and outside its matrix corner.
  It negates the old coefficient by the off-diagonal form in [C596, (14)](Yin_C_A0596_v1.md#a-rational-pencil-with-a-rank-change-at-a-generic-parameter).
  It fixes the new coefficient because all other blocks use disjoint matrix sites and the old and new images of commuting factors commute.
  Thus twice the rank of \(V\) is at least the rank of the old coefficient, by subtracting the conjugate from \(V\).
  The latter coefficient has matrix rank at least \(2(n-2)\) before normalization, since \(A_0,B_0\) each have rank \(n-1\) and the perturbations have rank at most one.
* If the new block is active with a different value of \(f_\beta\), the singular-value lists differ by (5).
  At some threshold the fractions of singular values above it differ by at least \(1/(4D_\beta d)\).
  This bounds the rank of \(V\) from below.
  Indeed the larger spectral subspace intersects the complement of the smaller one in dimension at least the difference of the two traces.
  On that intersection the two operators have strictly different norms on every nonzero vector, so their difference is injective there.

In either case the normalized rank of \(V\) on the cut is at least \(1/(4D_\beta d)\).
For the first case alone it is at least \((n-2)/(4D_\beta d)\) because \(n\ge3\).
No identification of the two represented matrix algebras on the cut is needed.

### Counting changed signs

Conditional on the marks, each new sign is its old sign times an increment in the two target copies, namely the product of the old and swapped images of \(\rho(z_j)\).
For any finite set of sites \(j\) the old signs are independent fair signs independent of the increments.
Indeed a nonempty product of old signs has a nonidentity first component in \(G\), so its trace against every product of increments vanishes.
Expanding sign projections gives the asserted independence.
For a set \(S\) of those central involutions with \(s=s_\rho(S)\), some increment is nontrivial with probability at least
\[
                        \tfrac12(1-(1-\epsilon)^s).                 \tag{8}
\]
In fact if a marked site occurs in the union of supports, at least one increment is a nonidentity group involution in the two target copies, hence has negative sign with probability one half.

Apply this to \(S=\{z_j:j\in J_\beta\}\).
Given a nonzero increment vector on those sites and old activation of the block, the two values of \(f_\beta\) differ with probability one half by the binary calculation.
The old sign variables on \(J_\beta\) are independent of old activation, and the full old sign field is independent of the increments.
Thus with probability at least \(p_\beta^{\rm act}(1-(1-\epsilon)^s)/4\) the old block is active and one of the two rank comparisons applies.
For the original construction use \(S=\{z_{i_\beta}\}\).
A changed terminal sign kills that block, so the corresponding bound has denominator two.
We need only finitely many signs and marks for each such event, even when some later block could appear.

Sum the resulting rank bounds over any finite set of blocks using disjoint old activations.
By (6) and (7), in the first case
\[
       \sum_\beta\frac{\theta_\beta}{4d^2}
                      (1-(1-\epsilon)^{s_\rho(\{z_j:j\in J_\beta\})})
                    \le \epsilon c_\rho(P)
\]
for the selected terms.
The second case has \(2d^2\) in the denominator and the terminal support instead.
Divide by \(\epsilon\), let it decrease to zero and take the supremum over finite selections.
This proves (3), including for partial coefficients since the argument uses only the selected blocks.

If \(\rho\) is injective on the center and the dimensions in (1) are bounded by \(r\ge1\), the subgroup generated by the \(J_\beta\) signs has image of dimension \(|J_\beta|\).
Each site contributes at most \(r\), so \(s_\rho(\{z_j:j\in J_\beta\})\ge |J_\beta|/r\).
The first sum in (3) diverges.
This proves (2) for the new example, since either pencil coefficient is a finite sum of group translates of \(U\).

### Conditioning on the other lamps for the original construction

Work directly in \(H\rtimes\Gamma\), enlarging its own lamps by a second copy and a cyclic coordinate as before.
Use its first lamp copy for inclusion, with no diagonal factor.
Fix one orbit \(O\) of terminal sites and a finite nonempty list \(B\) of pencil blocks whose terminal sites lie in \(O\).
Here \(O\) denotes the entire \(\Gamma\)-orbit, possibly containing other sites as well.

At each \(i\in O\), impose all the following sign conditions on the first copy away from \(i\).
For each \(\beta\in B\) and each \(\gamma\) sending \(i_\beta\) to \(i\), require the signs at the \(\gamma\)-translates of the preceding selector sites to be positive.
Require those at the translates of the matrix, reserved and enlargement sites for that block to be negative.
All the required sites are distinct from \(i\), and their union \(N_i\) is finite by the finite orbits of the stabilizer at \(i\).
The conditions are compatible by the disjoint invariant sets.
For the reversed selectors the preceding signs are required negative as well, so compatibility holds without that hypothesis.
The assignments are equivariant since each site isomorphism preserves the central involution.

Join two distinct vertices of \(O\) if either belongs to the other's \(N_i\).
This graph is locally finite.
Indeed for a fixed origin in \(O\) there are finitely many outgoing neighbors before symmetrization.
All directed edges are translates of these finitely many pairs, and the incoming neighbors at any site from a single pair form a finite orbit of its stabilizer.
Choose independent fair marks on \(O\).
Swap the two copies at \(i\) precisely when \(i\) is marked, all its neighbors are unmarked and the conditions on \(N_i\) hold.
The common probability \(q\) of such a swap is positive and its event is independent of the two signs at \(i\).

This simultaneous operation gives a trace-preserving automorphism of the enlarged lamp algebra.
For each site the decision projection is central and independent of the two copies being swapped.
The conditional swap there preserves every other decision projection, since a site entering another decision through its signs is a neighbor and cannot be marked while the other decision holds.
The conditional swaps therefore commute, and on an element supported on finitely many sites their finite products stabilize once all those sites are included.
This yields a trace-preserving involution extending by the trace Hilbert space isometry.
Equivariance again lets it fix \(\Gamma\).

For a putative expression \(P\) of either pencil coefficient use \(c_O(P)\) given by the occurrence sum in (6) counting only lamp sites in \(O\) in the original group.
The rank of the change in \(P\) is at most \(q c_O(P)\).
For each \(\beta\in B\) the event of a swap at \(i_\beta\) with the old terminal sign as required and the other copy carrying the opposite sign has probability \(q/4\).
The identity translate in the conditions ensures old activation, and the new terminal sign makes this block inactive.
These events are disjoint over \(\beta\).
The first rank comparison above applies, since the decision projections are central among the lamps and an old matrix site commutes with the swapped images of all other sites.
With \(D_\beta<4n\) and \(n\ge3\), its lower bound is at least \(1/(48d)\).
Consequently
\[
                         |B|\le192d\,c_O(P).
\]
Summing over the relevant orbits for any finite list gives a bound independent of the list, because the total occurrence sum is finite.
This contradicts the infinitely many pencil blocks and proves the original and reversed assertions.
Reversal preserves every conclusion used from C596, since its orthogonal selectors have unchanged traces and coefficient norms and use the same sites.
The restriction on stabilizer orbits here enters the construction of the finite conditioning events.

## Current assessment

[Selected decision](#decision-reviewed-lamp-rank-changes)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T13:41 |
| status | open |
| reason | The two perturbations, the support bounds and the conditional swaps await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three exclusions, the quantitative tests and the distinction between the original and modified coefficients. |
| argument | [Argument](#argument) | Construction preserving the matrix tests, comparison on joint sign projections, independent and conditional swaps, and the support counts. |
| dependency | [C596](Yin_C_A0596_v1.md#decision-reviewed-central-variable) | Finite tests, rational pencils, doubling, powers, group coordinates and cyclic enlargement used with the indicated modifications. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Rank inequalities for products, sums and relative inversion in (6). |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Affiliated embeddings and preservation of ranks for the diagonal inclusion. |
| support | [C504](Yin_C_A0504_v1.md#a-cocycle-on-the-ambient-group) | Comparison with rank changes under sparse perturbations on abelian lamps. |
| support | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Consequence for integral determinant class if the rational realization could be achieved. |

### Decision reviewed-lamp-rank-changes

| Field | Value |
| --- | --- |
| date | 2026-12-14T13:54 |
| status | proved |
| reason | The modified gates preserve the required matrix tests and cause a definite rank change on the selected blocks. The rank estimate for finite expressions applies to the diagonal embedding. The argument for the original coefficients uses the additional hypotheses on the action. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three exclusions, the quantitative tests and the distinction between the original and modified coefficients. |
| argument | [Argument](#argument) | Construction preserving the matrix tests, comparison on joint sign projections, independent and conditional swaps, and the support counts. |
| dependency | [C596](Yin_C_A0596_v1.md#decision-reviewed-central-variable) | Finite tests, rational pencils, doubling, powers, group coordinates and cyclic enlargement used with the indicated modifications. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Rank inequalities for products, sums and relative inversion in (6). |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Affiliated embeddings and preservation of ranks for the diagonal inclusion. |
| support | [C504](Yin_C_A0504_v1.md#a-cocycle-on-the-ambient-group) | Comparison with rank changes under sparse perturbations on abelian lamps. |
| support | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Consequence for integral determinant class if the rational realization could be achieved. |
| review | [Independent finding R561](../audits/reviews/Yin_R_A0561_v1.md#finding) | All three exclusions and both bounds, including the perturbation, joint sign projections, support conditions and the two forms of resampling. |
