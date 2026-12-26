---
author: Yin
---

# Spectral radius and the dimension of a space of intertwiners

## Finding

At 2026-12-26T14:54 UTC I independently reviewed for Yin the entire statement and argument of [C1967 v1](../../claims/Yin_C_A1967_v1.md#decision-initial).
I was a separate agent with no role in developing the proof.
I formed my mathematical judgment from the fixed text, the relevant contract, the necessary mathematical inputs and the applicable rules, without development discussions, defenses or prior verdicts on C1967.
I then checked the selected decisions and review coverage of the direct dependencies.
I find both weighted bounds, the perturbation and length conclusions and the strict spectral radius obstruction valid.
This leaves the general length question and the deletion question of [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract) open.

### Graphs and the two identities

A positive labeling with adjacency eigenvalue two bounds the modulus of every eigenvalue by two by maximizing the ratio of an absolute coordinate to its label.
Extending the labeling by zero to a proper connected supergraph either increases its Rayleigh quotient or prevents equality in the extremal eigenvalue test at a neighboring new vertex.
Hence a cycle, including a double edge, or a four-leaf star can only occur as a whole component.
In a remaining tree two branching vertices give the path with two leaves at each end by taking a shortest connecting path and the two unused neighbors at each end.
For a single branch point at value one the sum of squared differences down the three arms to the three added zeros counts the central square once too often for \(2I-A\).
Linear interpolation therefore gives \(\sum 1/p_i-1\).
For sorted \(p_i\ge2\), nonnegativity leaves \((2,2,r)\), \((2,3,r)\) with \(r\le6\), \((2,4,4)\) and \((3,3,3)\).
The first embeds in a sufficiently long path with two forks, and the other cases embed in the three exceptional trees.
Alternating colors give both identities directly for cycles and paths, and an isolated vertex requires no identity.

For the representation graphs the determinant pairing gives symmetry, and the two signs of the central involution separate the ends of every edge.
The entries of the defining representation separate group elements, so polynomials in them realize every point indicator by finite interpolation.
Right translation on a coefficient \(g\mapsto\ell(gx)\) acts on \(x\), hence all simples of the regular representation occur in tensor powers.
Evaluation at the identity gives multiplicity \(\dim E_i\) there.
This proves connectedness and the sum of squares formula.
The positive dimension vector agrees with the listed labels since the maximal ratio propagates along every edge and both minima equal one.

For \(m=l+1\ge2\) the diagonal generator has order \(2m\) and its two lines are exchanged by the other generator.
The two cosets have total size \(4m\).
In a simple module a diagonal-generator eigenvector and its translate span the module, so its dimension is at most two.
The defining module is simple since the second generator exchanges the two distinct eigenlines.
This selects the graph with \(l\) labels two and four labels one, including \(l=1\).
The faithful rotation models of C334 have inverse images of orders \(24,48,120\).
For the five-letter case the images of the two lifts in C223 at \(r=5,j=1\) under the double cover have orders \(2,3\) and their product has order five, giving the nontrivial, hence faithful, action in C334.
An invariant complex line for the rotation action gives a real invariant line if it is fixed by conjugation.
Otherwise its sum with its conjugate is the complexification of a real invariant plane whose orthogonal complement gives the real line.
The subgroup fixing the line pointwise would be cyclic of order at least \(6,12,30\), respectively, exceeding the largest available element orders.
The resulting three-dimensional simple excludes the cycles and the fork family.
The exceptional squared label sums are \(9+3(4+1)=24\), \(16+4+2(9+4+1)=48\) and \(36+9+20+55=120\).
In particular all dimensions are at most six.

Write \(I_a:E_j\to W\otimes E_i\) for an inclusion.
For common source, \(I_b^*I_a\) gives the first identity in (2), including orthogonal repeated copies.
For common target, \(\operatorname{Tr}_W(I_aI_b^*)\) intertwines the source simples since partial trace removes conjugation on \(W\).
It vanishes for distinct simples and otherwise is scalar with trace \(\operatorname{Tr}(I_b^*I_a)=\delta_{ab}m_j\).
This gives precisely \(m_j/m_i\) for the diagonal scalar.
Deleting vertices or edges preserves these pairwise identities.

### Splitting and cuts

In \(Z_aJ_i\) the coefficient at an arrow \(b\) from \(i\) is \(I_b^*I_a\), so the image agrees with \(J_jV_a\).
For an input component \(M:E_i\to E_{i'}\), cyclicity of rectangular trace in \(H_jZ_a\) pairs \(M\) with \(\operatorname{Tr}_W(I_aI_b^*)/m_j\).
Only \(b=a\) survives and the coefficient is \(\operatorname{Tr}(M)/m_i\).
Thus \(H_jZ_a=V_aH_i\) and the normalized trace gives \(HJ=I\).
Transporting this splitting through arbitrary invertible changes of basis in \(P,Q\) preserves the morphism identities.
The finite rectangular list of C1000 applies to these two maps without an invertibility assumption.
Each shifted pair gives a path, including a singleton at index zero.
In a regular block the identity supplies the matching and the Jordan off-diagonal joins successive pairs, with any coincident entries counted once.

For \(R>6L\) each coordinate with all its copies has weight below \(R\).
The total is at most \(6L(\dim P+\dim Q)\le36LD\).
Maximal consecutive pieces of weight below \(R\) charge at least \(R\) to each boundary, counting each piece at most twice.
Deleting the top endpoint at every boundary leaves all bottom coordinates, hence a subrepresentation, split along the pieces since the two matrices have no remaining cross entries.
At most \(72LD/R\) deleted coordinates cost at most \(6D\) equations each on \(Jf\).
For a surviving map, projection to a piece followed by inclusion and \(H\) gives a morphism to \(V\) of weighted rank below \(R\).
Every such composite vanishes and their sum is \(f\).
This checks the use of the rank hypothesis on the original target even if \(Z\) itself receives maps of small rank.
For \(R\le6L\) the trivial \(D^2\) bound suffices.

An arrow with either coefficient zero already has both composites zero.
The kernel restriction on target tops and the quotient by removed images on source bottoms identify the full remaining Hom space by inclusion and precomposition with a surjection, preserving ranks.
The same applies after imposing zero vertex maps and extending them back by zero.
For \(D>0,\ R\ge1\) removing vertices with either multiplicity below \(D/\sqrt R\) costs at most \(2D^2/\sqrt R\).
The original source dimensions give remaining weight at most \(\sqrt R\), and deletion cannot increase the radius by the nonnegative Rayleigh quotient test.
This yields \(2+432=434\) and covers the graph of jointly nonzero arrows.
Zero sizes and \(R<1\) are immediate.

### Two layers and length

The map to the semisimple top kills \(\operatorname{rad}X\), so the restriction to that radical maps into the semisimple bottom and kills \(\operatorname{rad}^2X\).
Passing to the quotient preserves ranks.
In C1966 the difference of the two upper right blocks lies both in the chosen complement and in the sum of the single-generator intertwiner spaces, hence vanishes.
This gives the full arrow equations independently of \(h\).
Setting \(h=0\) gives exactly the weighted rank, and rank-one multiplicity maps in \(h\) require simple dimension at least \(R\).
Thus \(h\) costs at most \((D/R)^2\), giving the constant \(435\) for \(R\ge1\).
The smaller range follows from \(D^2\).

Killing both changes on the left costs at most \(eD\) equations.
The surviving maps are precisely the maps into the largest changed submodule in the common kernel, where the original actions agree.
Both layer inclusions are injective, so an absent arrow stays absent by the arrow equation and the radius cannot increase.
Transposition exchanges ends, reverses both layers and sends the section difference to \(-L^{\mathsf T}\), preserving the undirected graph in transposed bases.
One off-diagonal comparison gives \(\delta/2\le435/\sqrt{\rho D}\) after the allowed error, hence \(D\le870^2/(\rho\delta^2)\).
For the equal sizes in C1940 each diagonal injective system gives a minor of order \(D^2\) nonzero at its source and zero at all others.
Evaluation gives linear independence in the polynomials of degree at most \(D^2\) in \(2D^2\) variables, yielding the bound \(\binom{3D^2}{D^2}\).

For any fixed common bases put \(\epsilon=\delta/8\).
The multiplicity cut costs at most \(2\epsilon D^2\), leaving total vertex weight at most \(1/\epsilon\).
The product of top and bottom weight sums bounds the arrow count by \(1/(4\epsilon^2)\).
Each discarded arrow costs at most \(D\) times the smaller original rank by equality of the two composites, since restriction and quotient can only lower rank.
At threshold \(\delta\epsilon^2D\) this costs at most \(\delta D^2/4\) in total.
Radius at most two would now bound the Hom dimension divided by \(\delta D^2\) by
\[
 \frac12+\frac{3456}{\delta^2 R}+\frac{1}{\delta R^2}
 <\frac12+\frac{3456}{7000}+\frac{1}{7000^2}<1.
\]
This contradiction uses \(0<\delta\le1\) and holds for every common choice before either cut.
For C1966's three arrows the identity arrow identifies the two maps and the other two recover the original intertwining equations.
The distinct simple types eliminate \(h\).
Size and rank both multiply by eight while Hom dimension is unchanged, so the normalized gap divides by \(64\).
The two-vertex graph has eigenvalues \(3,-3\).
The lower bound on all nonzero arrow combinations uses the plane estimate for the pairs constructed in C1940.

### Sources

I found the source coverage adequate at the uses above.
The recorded inspection of EGH+11, arXiv v5, identifies Problems 5.3 and 5.5 and Theorem 3.1 for attribution.
The proof here treats the singular case directly and avoids inferring singularity from positive semidefiniteness alone.
I used the recorded FRS14 comparison for block conventions and the local finite classification of C1000.
I checked the selected findings for the unchanged inputs at the scopes below without re-auditing external proofs or unrelated parts of the earlier Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1967 v1 initial decision](../../claims/Yin_C_A1967_v1.md#decision-initial) | Exact selection of statement, argument, four direct dependencies and attribution. |
| [Finding](#finding) | [C1967 v1 statement](../../claims/Yin_C_A1967_v1.md#statement) | Both weighted estimates, common support, perturbations at either end, length, simultaneous thresholds and three-arrow comparison. |
| [Finding](#finding) | [C1967 v1 argument](../../claims/Yin_C_A1967_v1.md#argument) | Whole proof including classification, realizations, both identities, splitting, cuts, transfer to two layers and constants. |
| [Finding](#finding) | [C334 v1 selected decision](../../claims/Yin_C_A0334_v1.md#decision-actual-small-index-actions-and-four-projective-phases) | Rotation models and special-unitary lifts only. |
| [Finding](#finding) | [C334 v1 markings](../../claims/Yin_C_A0334_v1.md#the-octahedral-and-icosahedral-markings) | Faithful signed action and its restriction, double cover and faithful five-letter projective action. |
| [Finding](#finding) | [C223 v1 marking](../../claims/Yin_C_A0223_v1.md#statement) | Triangle presentation at order five used by C334. |
| [Finding](#finding) | [C223 v1 phases](../../claims/Yin_C_A0223_v1.md#eight-phases-from-a-symmetric-square) | Special-unitary generators, traces and projective orders. |
| [Finding](#finding) | [R230 v1 finding](Yin_R_A0230_v1.md#actual-small-index-actions-and-four-projective-phases) | Independent coverage of the rotation and lift calculations in C334. |
| [Finding](#finding) | [C1000 v1 selected decision](../../claims/Yin_C_A1000_v1.md#decision-reviewed-independent-tests) | Finite complex rectangular pairs only. |
| [Finding](#finding) | [C1000 v1 blocks](../../claims/Yin_C_A1000_v1.md#the-calculation-on-blocks) | Shifted identities, transposes, regular blocks and isolated endpoints. |
| [Finding](#finding) | [C1000 v1 classification](../../claims/Yin_C_A1000_v1.md#the-finite-labels-and-multiplicities) | Exhaustion by polynomial chains, duality and the regular case. |
| [Finding](#finding) | [C998 v1 chains](../../claims/Yin_C_A0998_v1.md#reading-the-two-differences) | Last-coordinate test for singular blocks. |
| [Finding](#finding) | [FRS14 inspection](../literature/FRS14/readme.md#yin) | Attribution and conventions for strict equivalence of finite pairs. |
| [Finding](#finding) | [R958 v1 finding](Yin_R_A0958_v1.md#finding) | Independent coverage of the finite classification. |
| [Finding](#finding) | [C1966 v1 selected decision](../../claims/Yin_C_A1966_v1.md#decision-reviewed-extension-arrows) | Exact extension and restriction calculations, perturbations, length and example. |
| [Finding](#finding) | [C1966 v1 statement](../../claims/Yin_C_A1966_v1.md#statement) | Orders, ranks, sizes and separating minors. |
| [Finding](#finding) | [C1966 v1 extension coefficients](../../claims/Yin_C_A1966_v1.md#the-extension-coefficients) | Quotient, independent upper right term and weighted rank in (4)–(5). |
| [Finding](#finding) | [C1966 v1 paths and cycles](../../claims/Yin_C_A1966_v1.md#a-weighted-bound-for-paths-and-cycles) | Comparison with (6) at degree at most two. |
| [Finding](#finding) | [C1966 v1 restrictions](../../claims/Yin_C_A1966_v1.md#applying-the-bound-to-extension-arrows) | Full remaining system, (7)–(8), perturbation submodule, transposition and simultaneous cut costs. |
| [Finding](#finding) | [C1966 v1 example](../../claims/Yin_C_A1966_v1.md#three-parallel-arrows) | Embedding and rescaling of the order-pair arrays. |
| [Finding](#finding) | [R1933 v1 finding](Yin_R_A1933_v1.md#finding) | Independent coverage of the preceding C1966 inputs. |
| [Finding](#finding) | [C1940 v1 selected decision](../../claims/Yin_C_A1940_v1.md#decision-reviewed-three-coordinates) | Finite order-pair reduction and relative ranks. |
| [Finding](#finding) | [C1940 v1 order pairs](../../claims/Yin_C_A1940_v1.md#three-common-coordinates) | Equal sizes, zero diagonal, normalized gaps and the length question. |
| [Finding](#finding) | [C1940 v1 construction](../../claims/Yin_C_A1940_v1.md#imposing-the-two-orders) | Rank and dimension under the order construction and amplification. |
| [Finding](#finding) | [C1940 v1 plane test](../../claims/Yin_C_A1940_v1.md#restriction-to-a-scalar-subspace-in-three-coordinates) | Pencil rank for the constructed pairs used in the example. |
| [Finding](#finding) | [R1907 v1 finding](Yin_R_A1907_v1.md#finding) | Independent coverage of the order reduction and plane bound. |
| [Finding](#finding) | [EGH+11 U1 graph problems](../literature/EGH+11/Yin_U001.md#egh11-u001) | Attribution of the graph and McKay exercises only, including the distinction between semidefinite and singular. |
| [Finding](#finding) | [EGH+11 U1 Theorem 3.1](../literature/EGH+11/Yin_U001.md#two-statements-for-attribution) | Attribution of the sum of squares formula proved locally. |
| [Finding](#finding) | [A0003 v3 contract](../../tasks/Yin_T_A0003_v3.md#contract) | Scope relative to the deletion question only. |
