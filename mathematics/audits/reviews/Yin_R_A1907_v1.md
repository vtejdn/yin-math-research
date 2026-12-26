---
author: Yin
---

# Independent review of the two reductions of tensor intersections in C1940

## Finding

At 2026-12-26T10:37 UTC I found both reductions in the [initial decision of C1940 v1](../../claims/Yin_C_A1940_v1.md#decision-initial) valid, including the strict rank bounds, the prescribed norm tolerance and (7).
I was a separate reviewing agent for Yin with no part in developing the proof.
I examined the fixed statement and full argument, the relevant mathematical passages in the cited claims and the A0003 contract in isolation from development discussions, drafts, strategies, author defenses and prior verdicts.
After forming my findings I checked the selected decision of C1919 and its review coverage.

### The simultaneous cut

For a fixed matrix \(Z=FG\) of rank \(r>0\), right multiplication by \(F\) and left multiplication by \(G\) are surjective on the indicated matrix spaces since \(F\) has a left inverse and \(G\) a right inverse.
Thus the horizontal and vertical arrays in the product \(UV\) vary freely and independently.
Write \(a=\ell r\) for the inner dimension of this product.
The stratum of \(a\)-by-\(d\) matrices \(V\) of rank \(t\) has \(t(a+d-t)\) parameters, and each row of \(U\) then has \(a-t\) free entries.
The unused coordinates of the original parameters are free, so the loss is exactly
\[
                  (a-t)(d-t)+pt .
\]
This includes \(t=0\).
When \(a\le p+d\), either \(pt\ge pa/4\) or \(t<a/4\le d/2\) and the first term exceeds \(3ad/8\).
In both cases the loss is at least \(pa/4>2dr\), more than the cost of allowing arbitrary full rank factors \(F,G\).
This excludes all ranks \(1\le r\le d/\ell\) in the kernel.
When \(a>p+d\), the loss is at least \(pd\) since the difference is \((a-t-p)(d-t)\).
Normalizing a nonzero coordinate in \(K_0\) leaves at most \(pd-1\) parameters even in the equality case \(t=d\).
There is nothing to exclude for \(K_0=0\).

On each pivot chart the factorization, lifts and equations on \(U\) use rational formulas defined wherever their denominators stay nonzero.
Restricting to the desired rank can only shrink these images.
On compact cubes in the open domains the maps are Lipschitz, so subdivisions of mesh \(u\) in real dimension \(s\) cover the images in dimension \(v>s\) with volume \(O(u^{v-s})\).
Countably many cubes suffice.
The finite union of exceptional sets remains null after adjoining the other rows' coordinates, since each such extension is a product with a Euclidean space.
Hence a single choice of the \(R_s\) works.
Injectivity on \(K_0\) gives rank \(\min(\dim K,pd)\) on \(K\), proving (3).

### Scaling, graphs and complementary intersections

Since the original normalized dimensions and \(\gamma\) are rational, arbitrarily large common multiples \(d\) of the \(ka_i\), the \(b_j\) and the denominators of \((b_{ii}+\gamma)/k\) exist.
The off-diagonal condition with \(n\ge2\) gives \(b_{ii}+\gamma\le k-\eta/2\), while \(\gamma\ge\eta/4\) gives \(\ell p_i\ge10d\).
The multiplicities multiply \(\dim W(P_i,Q_j)\) by \(d^2/(ka_i b_j)\).
Positivity of both complementary projections and \(D_i^*D_i\) makes the kernel of their sum precisely the cut intersection.
The expansion uses one tensor for the first complementary projection, \(k^2\) for the second and \(\ell^2\) for the last product, whose column factors \(R_s^*R_t\) are independent of \(i\).
This verifies the separation of variables and (5), also for the adjoint.

Eliminating the last \(L\) coordinates of \(T_i+S_j\) gives \(-M_{ij}\), and eliminating them for the adjoint gives \(-M_{ij}^*\).
Outside finitely many forbidden real differences of shifts, only the unshifted pair can have a kernel.
Taking component zero in the first half of a graph vector or in the second half of a complementary graph vector therefore recovers an element of the same kernel bijectively.
The orthonormal bases on the two paired factors split each intersection coefficientwise, leaving just the unshifted coefficient.
The dimension from (5) divided by \(4d^2\) gives (1), with gap at least \(\eta/(8k)\).
Product functionals nonzero on the surviving basis vectors recover \(Z\) up to scale after the common coordinate projection.
Neither supporting dimension can increase under these operations, and both equal the matrix rank on \(Z\).

Each enlarged space has dimension \(4\cdot2md=8md\).
The sum of two maximizers of the stated supermodular objective again maximizes it, so a maximizer of greatest dimension contains all the others.
The simultaneous exchanges and signs act on each paired basis line by scalars.
Invariance of the largest maximizer under their common-coordinate actions and the free unitaries on the other factor gives invariance under both full matrix algebras.
Taking matrix units isolates and transports every coefficient, giving \(J_0\otimes U\otimes V\).
For this space each pair of distinct row graphs contributes at most \(d\dim J_0\) before the free factor of two, since their difference is invertible.
Two pairs thus give the upper bound \(4d\dim J_0=d\dim J\), making the maximum of the objective nonpositive.
The column calculation exchanges the factors.
For either half-dimensional space the complementary intersection has dimension \(2d\dim J-8md\) plus the original intersection dimension at \(J^\perp\), yielding (2) also for the complements.

### The two orders and three common coordinates

Distinct scalars force block diagonality even with unequal output dimensions.
The identity arrows identify the first \(L+1\) blocks with \(Z\), and the inclusions determine the output block uniquely as \([X_{is}Z]_s\).
The last column imposes exactly \(\sum_s X_{is}ZY_{js}^{\mathsf T}=0\).
The first \(L+1\) diagonal blocks alone give rank at least \((L+1)\operatorname{rank}Z\).
At zero parameter \(P,Q,I-P-Q\) are \(-I,-I,3I\), so all remain invertible for sufficiently small positive \(\epsilon\) simultaneously for the finite list.
The involution separates the first block from the last two.
In the bases given by \(F,\widetilde F\) the cube roots separate all three blocks, whose maps must coincide by the first row of the displayed intertwining equation.
The first two columns force the lower map to be two copies of \(U\).
Cancelling the common nonzero \(\epsilon\) in the last column recovers exactly the old two equations.
Thus each rank triples with no change of dimension.

At zero, \(F^*GF=3I\) and the involution preserves \(G\).
In the scalar three-dimensional model, the \(+1\) eigenspaces of the three conjugate involutions are spanned in the orthonormal column basis by \((1,\omega^a,\omega^{2a})\) for \(a=0,1,2\).
These lines are orthogonal, so the involutions generate a finite abelian group normalized by the order-three generator.
After the fixed similarity and the coordinate identifications, continuity for each fixed finite array permits any positive tolerance at its chosen \(D\).
The \(qh\) independent blocks give dimension \(qh\dim\ker M_{ij}\), and compression to one nonzero block gives rank greater than \(3(L+1)d/\ell=\rho D\).
Dividing by \(D^2=9h^2q^2d^2\) gives (6).
The ordinary transposes in the column graph give right multiplication by the original column matrices, so projection onto the first coordinate recovers exactly the intertwiner and bounds both slice ranks from below.

Every nonzero vector in an eigenspace described by a column of \(F\) has both first and lower parts nonzero.
A common left eigenvector would have to vanish on two columns while supported either on the first block or on the last two.
On the lower blocks the first two columns test the two functionals separately, and combining either test with the third forces the remaining functional to vanish by invertibility of \(P,Q\).
The first block alone fails even one vanishing test.
This excludes line intersections on both sides, including after similarities and sums, as a line with first coordinate zero gives zero directly.
For a plane the pencil has rank at least \(D/3\) from the two eigenspaces of the involution when \(z=0\).
When \(z\ne0\) one of the three roots avoids both forbidden values, and the restriction to that eigenspace is injective.
Transposition preserves this rank.
The zero and full subspaces give the endpoint equalities.

### Rank perturbations and scope

For changes \(\Delta_1,\Delta_2\) to a row pair with ranks summing to \(e\), imposing \(\Delta_1 Z=\Delta_2 Z=0\) costs at most \(eD\) dimensions.
The surviving maps are precisely all intertwiners into the sum of the changed pair's invariant subspaces in the common kernel, since on this sum the old and new actions agree.
This sum is semisimple by the maximal disjoint subcollection argument in the proof.
Every simple summand receiving a nonzero intertwiner has dimension greater than \(\rho D\) by surjectivity and inclusion back into the original target.
There are at most \(1/\rho\) such summands, counting multiplicity.
For one of dimension \(s\), independent maps to it jointly surject onto the corresponding direct sum, since a proper image would give a nonzero simple quotient map killing the image and hence a scalar relation by the eigenspace argument.
Their number is at most \(D/s\).
Thus \(\dim\mathcal I_{ij}\le eD+\rho^{-2}\).
Transposing and exchanging sides preserves ranks and takes irreducibles to irreducibles by annihilators, giving the same estimate for a column change.
Each pair has an off-diagonal partner, so (6) gives the lower bound \(\eta D^2/(18khq)\) and hence (7).
Unitary pairs split along invariant subspaces and their orthogonal complements.

The forward gap \(\eta/(18khq)\) is independent of all coefficient sizes, and the reverse direction uses the same three-coordinate graphs with gap \(\delta\).
This proves the asserted equivalence of length questions.
Neither direction decides boundedness or the deletion question in A0003.

The only cited proof inputs are the elementary chart argument and slice convention of C1919, checked above and covered by its selected review.
C541 identifies the ordinary tensor comparison.
C1923 treats gaps near one quarter of the common dimension, with the deficit controlling the enlargement of column spaces under the relevant common-coordinate endomorphisms in its (9)–(10).
These are comparisons only, and I did not re-audit their proofs.
I found no missing substantive source input in the reductions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1940 v1 initial decision](../../claims/Yin_C_A1940_v1.md#decision-initial) | Fixed statement, argument, dependency and comparisons selected for this review. |
| [Finding](#finding) | [C1940 v1 statement](../../claims/Yin_C_A1940_v1.md#statement) | Both reductions, quantifiers, constants, scalar and slice bounds, orders, tolerance, rank distance and length equivalence. |
| [Finding](#finding) | [C1940 v1 argument](../../claims/Yin_C_A1940_v1.md#argument) | Entire proof from the simultaneous cut through both graph constructions, intertwiners, scalar restrictions, rank perturbations and remaining scope. |
| [Finding](#finding) | [C1919 v1 selected decision](../../claims/Yin_C_A1919_v1.md#decision-reviewed-large-slice-ranks) | Direct dependency for the slice convention and measure-zero argument only. |
| [Finding](#finding) | [C1919 v1 statement](../../claims/Yin_C_A1919_v1.md#statement) | Minimal supports and contraction ranks. |
| [Finding](#finding) | [C1919 v1 chart argument](../../claims/Yin_C_A1919_v1.md#an-intersection-with-large-slice-ranks) | Rational maps restricted to rank strata and the Lipschitz covering estimate. |
| [Finding](#finding) | [R1884 v1 finding](Yin_R_A1884_v1.md#finding) | Coverage of those two inputs checked after the independent calculation. |
| [Finding](#finding) | [C541 v1 comparison](../../claims/Yin_C_A0541_v1.md#scope-of-the-comparison) | Context for the ordinary tensor question only. |
| [Finding](#finding) | [C1923 v1 near equality](../../claims/Yin_C_A1923_v1.md#consequences-of-near-equality) | Comparison with the range of the near-extremal deficit estimates only. |
| [Finding](#finding) | [C1923 v1 action estimate](../../claims/Yin_C_A1923_v1.md#controlling-the-action-on-a-large-test) | Meaning of the comparison with (9)–(10) on column spaces. |
| [Finding](#finding) | [A0003 v3 contract](../../tasks/Yin_T_A0003_v3.md#contract) | Limits of the reduction relative to the original question only. |
