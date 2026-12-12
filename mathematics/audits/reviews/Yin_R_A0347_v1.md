---
author: Yin
---

# Independent review of planar contours and return to one column

## Planar returns

At 2026-12-12T23:21 UTC I independently reviewed for Yin the entire [worktree candidate of 2026-12-12T23:18 UTC](../../claims/Yin_C_A0405_v1.md#decision-planar-returns).
I was a separate review agent with no role in developing the proof.
I received the fixed claim, the assignment and the research objective without drafts, development discussions, defenses or prior verdicts on this argument.
I reconstructed the implications and reported my initial findings before consulting the earlier reviews of the inputs.
The [statement](../../claims/Yin_C_A0405_v1.md#statement) follows from the [argument](../../claims/Yin_C_A0405_v1.md#argument) in its full stated scope.
The small-scale issue in the source comparison does not affect the proof.

### The permutation and its coefficient rings

The trace on each finite subproduct of the base is the tensor product of its group traces.
Thus each difference uses two independent Bernoulli variables of parameter \(\theta\), giving probabilities \(q,1-2q,q\) in increasing order, with independence over both axes.
This uses exactly the product calculation checked in [the lamp review](Yin_R_A0173_v1.md#algebraic-rank-attainment), without a restriction on the group inside a lamp.
For the left action on \(x^iy^j\ell^2(B)\) the projection in a summand \(x^uy^w e\) acts first as \(x^{-i}y^{-j}e y^jx^i\).
The shift changes the index to \((i+u,j+w)\) with the same base vector.
Faithfulness identifies the measure class of the commuting projections with their product law, so this gives the same preservation of multiplicity as in [the coset model](Yin_R_A0344_v1.md#tree-tests).

On a square with gradient \((A_i,B_j)\), the left normal to \((B_j,-A_i)\) is precisely the gradient.
If both slopes vanish there is no half-integer level in the square.
One nonzero slope gives a segment joining opposite midpoints, and two give distinct parallel segments cutting off opposite corners.
On an active vertical edge the horizontal component \(B_j\) is nonzero and agrees on the two sides.
On an active horizontal edge the same holds for the vertical component \(-A_i\).
Thus each active midpoint has one predecessor and one successor, and the inactive midpoints are fixed.
The incident slopes determine the choice even across a change of square, since integer translations of all heights preserve the rule.
Each output base differs from its input base by at most one in each coordinate.
The finite cylinder indicators are sums of products of lamp projections and complements, and the resulting permutation in each fiber proves unitarity.

For each lamp inclusion the right cosets carry copies of the original left regular representation, preserving supports and both ordinary and relative inverses.
Thus the indicated scalar rings on \(W\) contain all entries of \(C=I-rc\) under their respective input assumptions, including \(r=1/8\) over the rationals.
The bound \(\|C\xi\|\ge(1-r)\|\xi\|\) makes the first diagonal entry of \(C^*C\) and the whole Gram matrix invertible.
Eliminating that entry leaves an invertible scalar Schur complement.
Both scalar inversions are allowed in either ring, giving all entries of \((C^*C)^{-1}C^*=C^{-1}\).
This checks the [Gram argument](../../claims/Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) directly for the actual matrix.

### Finiteness and displacement

The outward negative rays use disjoint increments with their signs reversed, which preserves the law.
At each trial the exact prefixes, including the stopping positions, impose no condition on the four unused tails.
Indeed the choices of scale and the first boundary hits can be read from those prefixes alone.
With \(q>0\), disjoint blocks of \(2M\) positive steps give a finite exit time almost surely on each ray.
The exit probability at the upper end is affine by the recurrence \(q(u(s+1)-2u(s)+u(s-1))=0\).
Its value \((s+M/2)/(3M/2)\) exceeds \(1/6\) for the actual starting heights.
The four successes therefore have conditional probability at least \(6^{-4}\) after every finite history.
Iteration bounds the chance of \(k\) failures by \((1-6^{-4})^k\).

On success the previous prefixes had absolute heights below \(M/4\), and the continued rays stayed strictly above \(-M/2\) up to their hits of \(M\).
Interpolation preserves the strict lower bound between vertices.
Each side of the rectangle consequently has height above \(M/2\), and its distance from the origin is at least \(M\) by the unit step bound.
Intersecting the probability-one events for all integer radii and targets permits the choice of a rectangle after choosing a midpoint and its level.
The level cannot cross that boundary, so its orbit lies in a finite set and is periodic.

Taking the next selected point in each cycle gives a bijection of the vertical labels in the column.
Shifting the root vertically reindexes the independent variables and alters reconstructed heights only by an integer, proving joint stationarity.
A half-integer level can meet the column only in an active vertical midpoint, and there it crosses transversally.
The next crossing must be in the reverse direction, giving \(B_{\sigma(j)}=-B_j\) at each active label.
An inactive label has return time one and displacement zero.

For any such stationary permutation, injectivity sends at least the excess of the more numerous sign in \(I\) outside \(I\).
The expected exit count is exactly \(\sum_d\min(N,|d|)\mathbb P(\sigma(0)=d)\), by summing the common displacement law over starting sites.
This argument needs no involution or independence of the assignment from the increments.
With \(v_0=2q>0\), the single-index and paired-index contributions to \(\mathbb E T_N^4\) are \(Nv_0\) and \(3N(N-1)v_0^2\).
Hölder gives \(\mathbb E T_N^2\le(\mathbb E|T_N|)^{2/3}(\mathbb E T_N^4)^{1/3}\).
Thus the expected exit count is at least \(Nv_0/\sqrt{1+3(N-1)v_0}\), which implies the claimed constant for all \(N\ge1\).
The normalized truncations \(\min(N,|D|)/\sqrt N\) tend pointwise to zero and are bounded by \(\sqrt{|D|}\).
Dominated convergence would contradict the positive lower bound if this half moment were finite.
The same divergence for \(T=n(0)\) follows from \(|D|\le n(0)\) for the local moves.

### Compression, support and the necessary moment

Compression to the vertical labels of the column acts on \(\ell^2(L)\).
It kills every group element of nonzero \(x\)-height and otherwise gives the subgroup action, hence realizes the stated expectation by normality.
For the column projection \(P\) and \(Q=I-P\), the return at time \(n\) is \(Pc(Qc)^{n-1}P\) on this space.
It reads only finitely many lamps at each starting point and acts by the indicated partial permutation.
Its norm is at most one.
The first positive return acts first on the input, giving \(X=1+XF\), and the sum over times has norm at most \(r/(1-r)=1/7\).
Thus \(X=(1-F)^{-1}\), with \(F=1-X^{-1}\).
The finer sum over times and displacements converges absolutely in norm by the bound \(\sum_{n\ge1}(2n+1)r^n\).

For fixed \(d\) the function \(b_d\) takes the strictly positive value \(r^{n(0)}\) on \(\{\sigma(0)=d\}\) and vanishes elsewhere.
Its support is the whole event even without a lower bound on the positive values.
Conjugating this support by \(y^d\) moves the starting site to \(-d\), so the final support of \(y^d b_d\) is \(\{\sigma(-d)=0\}\).
Uniqueness of the image gives disjoint initial supports and injectivity gives disjoint final supports.
The group trace of the initial support is \(\mathbb P(D=d)\).

I checked the necessity argument in [the Laurent criterion](../../claims/Yin_C_A0402_v1.md#necessity-from-a-system-with-auxiliary-variables) and [the cyclic embedding](../../claims/Yin_C_A0403_v1.md#passing-from-a-cyclic-height-to-a-central-variable), reusing [the first moment review](Yin_R_A0344_v1.md#tree-tests) and [the cyclic review](Yin_R_A0345_v1.md#cyclic-tests) at these unchanged steps.
Here \(W=K\rtimes\langle y\rangle\) and \(b_d\in\mathcal N(B)\subseteq\mathcal N(K)\).
The shear adjoining a central height sends \(F\) to a series with coefficients \(y^d b_d\) over \(\mathcal N(W)\) and preserves relative inverses.
Membership would give a finite Laurent system for its graph and a uniform bound on the von Neumann codimension of inputs in a window whose outputs remain there, by (4)–(6) of the Laurent proof.
For a window of \(N\) heights, orthogonality of the final ranges forces each exterior term separately to vanish.
Orthogonality of the initial ranges then excludes dimension \(\sum_d\min(N,|d|)\mathbb P(D=d)\).
This contradicts the growing lower bound, equivalently violating (8) of the cyclic proof on the identity central projection.
No factoriality or centrality of \(x\) is needed.
Since regular closure contains the inverse of each of its affiliated units, \(X\) is excluded as well.
At either endpoint \(q=0\), faithfulness makes \(p\) trivial, every midpoint is fixed and \(X=(1-r)^{-1}\), proving the other direction of (1).

### Group quantifiers and source scope

The two origin lamps \(H\times H\), one on each axis, together with the shifts give finite generation of \(W\).
Finite products, directed unions of finite subproducts in each base and extensions by the cyclic quotients preserve torsion-freeness and amenability whenever present.
I checked [Lück and Linnell, arXiv v3](../../literature/pdf/LL18--arxiv-v3.pdf#page=9), pp. 9–10, Definition 2.2 and Theorem 2.3(3), with field \(\mathbb C\) and the given torsion-free \(H\).
Group inversion identifies the right regular representation with the left regular representation with inverse labels.
Taking adjoints of rows converts the right matrix equation to a left column equation for the adjoint matrix, and the bounded kernel module is the image of its kernel projection on bounded columns.
This gives the unnormalized dimension of the [Atiyah contract](../../tasks/Yin_T_A0001_v1.md#contract).
I accept this division-ring criterion without a new proof audit.
If the division closure is a division ring, its adjoint stability makes it regular with only trivial projections.
Otherwise a nonzero nonunit there is singular in the affiliated algebra, so its kernel is a nontrivial projection in \(R_{\mathbb C}(H)\) by finite-trace polar decomposition and relative inversion.
This proves the equivalence on the original group with exactly the prescribed projection quantifier.

The ring in (1) contains \(R_{\mathbb C}(W)\).
For any finite marking of \(W\), a solution of the unrestricted equation would give \(1\otimes X=X\otimes1\) after balancing over \(\mathbb CW\) and cancelling the two outer units.
The dominion of the regular closure in the affiliated ring equals that closure.
I checked this direction of [the finite-rank criterion](../../claims/Yin_C_A0131_v1.md#argument) against [its independent verification](Yin_R_A0172_v2.md#whole-finding).
Thus the excluded output cannot witness failure of deletion in [A0003](../../tasks/Yin_T_A0003_v3.md#contract).
The proof supplies no nontrivial projection in the required ring of a torsion-free group and settles none of the universal Tasks.

I checked [Pete, arXiv v5](../../literature/pdf/Pet08--arxiv-v5.pdf#page=6), reprint pp. 6, 9 and 30, including (1.1), Section 2 and the first biased model of Section 7.
The rounded half-sum of two walks and the surrounding square boundaries motivate the construction.
At \(N=2\) the event on p. 9 requires \(X_2=2\), whence \(X_4\ge0\), incompatible with \(X_4<-2\sqrt2\).
This confirms the stated exception to the uniform bound and makes no finding on an eventual estimate or Theorem 1.1.
I also checked [Holroyd, Pemantle, Peres and Schramm](../../literature/pdf/HPPS09.pdf#page=10), journal pp. 268, 270 and 275, for Theorem 2, the fair-coin extension and the one-dimensional proof.
The source compares the expected number of departures with the excess of one color.
The present calculation handles inactive sites and directed returns directly.
Neither probability theorem is needed as a premise.

I checked [Grünbaum and Velázquez, arXiv v2](../../literature/pdf/GV17--arxiv-v2.pdf#page=16), Definition 2.2 and Theorem 2.5 on pp. 16 and 18.
Both resolvents exist by the norm bounds on \(c,Qc\), and (26) gives \(F=r f_P(r)\) with the same factor order as the direct calculation.
For the affiliated algebra and dominion statements I accepted the recorded MSY23 and JZ19 source checks below at their stated scopes without re-auditing the original papers.
I found no unresolved source identification or mathematical dependency affecting this claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Planar returns](#planar-returns) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Planar returns](#planar-returns) | [Statement](../../claims/Yin_C_A0405_v1.md#statement) | Both directions of (1), membership before expectation, group properties, all orbits, both half moments, the general displacement estimate and the fixed-group equivalence. |
| [Planar returns](#planar-returns) | [Argument](../../claims/Yin_C_A0405_v1.md#argument) | Whole proof, including the source comparison, the small-scale exception and the restriction on the finite-rank consequence. |
| [Planar returns](#planar-returns) | [Independent lamps](../../claims/Yin_C_A0164_v1.md#independent-projections-at-the-lamps) | Product trace for distinct copies of the lamp projections on both axes. |
| [Planar returns](#planar-returns) | [Permutation model](../../claims/Yin_C_A0402_v1.md#half-edges-and-the-return-to-the-identity) | Input conjugation, spectral multiplicities and subgroup compression. |
| [Planar returns](#planar-returns) | [Laurent necessity](../../claims/Yin_C_A0402_v1.md#necessity-from-a-system-with-auxiliary-variables) | Finite auxiliary equations and excluded dimensions on the full algebra. |
| [Planar returns](#planar-returns) | [Cyclic test](../../claims/Yin_C_A0403_v1.md#passing-from-a-cyclic-height-to-a-central-variable) | Necessary condition (8) for the actual semidirect product with both families of orthogonal supports. |
| [Planar returns](#planar-returns) | [Group consequences](../../claims/Yin_C_A0403_v1.md#consequences-and-limits) | Permanence and the projection criterion for the given torsion-free group. |
| [Planar returns](#planar-returns) | [Matrix inverse](../../claims/Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) | Gram and scalar Schur inversions in both coefficient rings. |
| [Planar returns](#planar-returns) | [Finite-rank equation](../../claims/Yin_C_A0131_v1.md#statement) | Solvability implies complex regular-closure membership on a finite marking. |
| [Planar returns](#planar-returns) | [Contour model](../../literature/pdf/Pet08--arxiv-v5.pdf#page=9) | Reprint pp. 6, 9 and 30, additive heights, boundaries, alternating biases and the failure at scale two. |
| [Planar returns](#planar-returns) | [One-dimensional matching](../../literature/pdf/HPPS09.pdf#page=10) | Theorem 2, lattice comparison and proof in dimension one on pp. 268, 270 and 275. |
| [Planar returns](#planar-returns) | [First returns](../../ledger/Yin_L_A0017_v1.md#first-return-functions) | Bounded renewal formula with the first return acting on the input. |
| [Planar returns](#planar-returns) | [Division closure](../literature/MSY23/Yin_U003.md#definitions-47-and-410-two-closures-in-one-ambient-algebra) | Inverses of actual affiliated units. |
| [Planar returns](#planar-returns) | [Affiliated operators](../literature/MSY23/Yin_U004.md#msy23-u004) | Polar supports, ranks and the finite-trace invertibility criterion. |
| [Planar returns](#planar-returns) | [Regular closure](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Generation by relative inverses, applied here to embeddings preserving those inverses. |
| [Planar returns](#planar-returns) | [Dominion](../literature/JZ19/Yin_U001.md#epic-rank-linearization) | Proposition 4.2 for the regular subring of the affiliated algebra. |
| [Planar returns](#planar-returns) | [Division criterion](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | LL18 Theorem 2.3(3) with complex coefficients on the original torsion-free group. |
