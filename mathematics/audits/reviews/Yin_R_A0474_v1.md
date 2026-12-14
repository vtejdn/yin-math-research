---
author: Yin
---

# Independent review of torsion detection by permutation cocycles and the regular trace

## Finding

At 2026-12-14T01:01 UTC I independently reviewed for Yin the entire [C531 candidate](../../claims/Yin_C_A0531_v1.md#decision-initial) of 2026-12-14T00:57 UTC.
Its unfiltered Git blob hash was `530265b861c8558e6cc8ab20e63dc1e1948aff15`.
I worked in a separate agent context and took no part in developing the proof.
I received the locator, hash, review instructions and notice that C529 awaited adoption, without development dialogue, defenses or prior review conclusions.
I formed my findings from the candidate, the relevant contracts and mathematical inputs before reading the supporting reviews.
I checked [C529](../../claims/Yin_C_A0529_v1.md#decision-initial) at unfiltered blob `f3ed670cc0fea55ebe019c396099f94d787a33de` against [R472](Yin_R_A0472_v1.md#finding) and use that independent coverage for its unchanged proof.

**Verdict.** I found no mathematical gap in (1), the construction of (2) under failure of complex strong Atiyah for torsion-free groups, the pullback, the transfers with their stated assumptions or the unconditional group assertions.
Adoption of the dependent results requires the indicated support from C529, whose decision was still open at inspection.
Finite support is required separately for each group element, with no uniform bound required.
This includes bounded supports and the empty set of sites.
The construction gives a sufficient criterion for a rational corner and leaves the unrestricted determinant questions of [A0006](../../tasks/Yin_T_A0006_v2.md#contract) open.

### Cycles and the preimage

Iterating the fixed point equation at \(i\) multiplies the entries in the order \(i,g^{-1}i,\ldots,g^{-(d-1)}i\) on the left of \(x_i\).
Cancellation tests the displayed product even for nonabelian lamps, and changing the initial site conjugates that product.
If all products are trivial, one can solve on each affected cycle and use the identity elsewhere.
There are finitely many affected cycles, all finite for torsion \(g\), giving \(a\in B\) and \(c(g)=a(g a^{-1})\).
Lifting \(a\) to \(k\) makes the conjugate of \((1,g)\) by \((k,1)\) a torsion element of \(J\) projecting to \(g\).

Conversely the cocycle law makes \(J\) the preimage of a subgroup, and surjectivity of \(\sigma\) gives all its fibers.
In C529 killing the bit subgroup and retracting the free product onto the direct sum of the \(F_i\) commute with relabeling.
The map to \(B\) factors through this retraction since every shift maps to the identity.
For \((k,g)^m=1\), every cycle length \(d\) divides \(m\).
The coordinate of the power in the free group is precisely the ordered cycle product to the power \(m/d\), since relabeling does not twist entries.
Torsion-freeness there forces the cycle product itself to be trivial before mapping to the lamp.
Condition (1) therefore forces \(g=1\), and torsion-freeness of \(K\) then forces \(k=1\).

The two reserved positions in C529 are fixed under relabeling, so \(g\) commutes with the common projection of trace \(1/4\).
The equivariance of \(V\) gives \(U_gU_h=V(c(g)(g c(h)))gh=U_{gh}\), with unit \(e\) and adjoint \(U_{g^{-1}}\).
For \(j=(k,g)\) in the preimage, right multiplication by \(j^{-1}\) cancels \(g\) before \(k^{-1}\).
C529 (8) thus gives a coefficient in the actual division closure of \(\ker\sigma=\ker\rho\).
Multiplying this coefficient by \(j\) realizes \(U_g\) over \(J\) by subgroup inclusion.
The right coset decomposition of C373 v3 preserves and reflects actual inverses independently of the coefficient field.
Its minimality argument applies to \(\mathbb Q[\ker\rho]\) without a division ring hypothesis.
This avoids any assumption that division closures descend by intersection with a subgroup algebra.

### Pullback and transfers

Every \(l\in L\) has a lift in \(J'\) by surjectivity of \(\rho\).
The other projection has torsion-free image in \(J\) and kernel isomorphic to \(\ker a\), so \(J'\) is torsion-free even for a noninjective or nonsurjective \(a\).
In \(J\times L\), cancellation against the lift \((j,l)\) leaves exactly the original coefficient tensored with the identity.
It lies over \(\ker\rho\times\{1\}\), which is the kernel over \(L\).
Subgroup inclusion again realizes the operators on \(J'\) and preserves the trace of \(e\otimes1\).
This argument works for each positive original trace.

In either construction the bounded kernel coefficients put the Fourier supports over their prescribed fibers.
The corner unitaries and their inverses identify the compressed identity fiber with each compressed fiber.
These orthogonal spaces exhaust the corner, giving the regular representation with multiplicity and trace multiplier \(\tau(e)\).
Extending by zero adds only zero singular values, so C529 (3) gives \(L_-(B)\ge\tau(e)L_-(A)\) with summed matrix trace, including divergence.
The injective Gram reduction can change the finitely generated torsion-free group.
For a scalar \(\lambda\) in the rational division closure the pencil \(\lambda e-z e\) has rank \(\tau(e)>0\) for \(z\ne\lambda\) and rank zero at \(z=\lambda\).
The singleton argument of C529 therefore puts \(\lambda\) in the common torsion-free field even when \(\lambda=0\).
For every finite direct power the product projection has positive trace and tensor products of the coefficients belong to the division closure of the product kernel by the coordinate inclusions.
Thus C529 supplies all the power hypotheses for the coefficient comparison under torsion-free individual integral determinant class.
For bounded torsion the approximating ranks lie on the same group in the same closed lattice with denominator \(\ell(G)\).

### Uniformity

For marking length \(r\) and support bound \(s\) at most \(rs\) positions occur.
On each occupied orbit the subgroup generated by all listed values is a permissible first stage of C529, since that construction only needs nested finite stages with exhaustive union.
Its bounded order gives finitely many multiplication tables, prime digit lists and choices of the marked entries up to labeling.
Empty supports use the projection alone.
With a single choice of half projection, the number of summands, products and inverse operations is bounded across the resulting lists.

In a product of terms \(d k\) with \(d\) over the kernel, moving the preceding lifts past the next coefficient conjugates each of its group letters by the same group element.
These new letters belong to the kernel and conjugation preserves each actual inverse.
All summands have degree \(c(g)\), so multiplying their final lifts by one common \(k^{-1}\) of inverse degree gives kernel letters as well.
Appending \((k,g)\) leaves finitely many rational formulas entirely over \(J\).
Coincident letters are allowed.
Taking the largest bound from C529 part 3 gives the uniform bound on \(L_-\), hence a lower bound for the omitted-zero logarithm.
Each subsequence has a further subsequence of one formula type with the same limiting marking, so the ranks converge even when the limit is outside the family.
For general pullbacks the family implication retains the common positive trace and fixed formula hypotheses of C529.
The individual pullback alone gives no uniform control of arbitrary varying marked images.

### Closure properties and property FW

A torsion-free kernel preserves nontriviality of torsion in the image.
For the finite-index construction, \(b(gh,x)=b(g,hx)b(h,x)\) gives the correct action on sites and the cocycle in the target copy at \(ghx\).
Finiteness of the coset set ensures finite support.
The fixed permutation lamp detects every nontrivial coset permutation.
Otherwise \(g\) belongs to \(G_0\) and \(b(g,G_0)=g\), so the original test applies there.

In the graph product a word uses finitely many vertices and the induced subproduct embeds by retraction.
In the vertex-link amalgam, a finite cyclic subgroup fixes a vertex of the Bass–Serre tree since the center of its finite orbit hull is fixed and inversions are excluded.
The kernel of \(a\) intersects the first factor in the smaller kernel and the second in the link kernel times the trivial subgroup of \(H_w\).
Normality and induction from the empty graph exclude all kernel torsion.
Equivariance makes \(a(v)\) a cocycle on the semidirect product.
Torsion with nonidentity actor is detected on the actor sites, and the remaining nontrivial torsion has a nonidentity value at a fixed vertex.
The shift and a single lamp generate the given example with elementary abelian subgroups of every finite rank.
Such subgroups would act freely on the finite coset set of a torsion-free finite-index subgroup, which would bound their orders.

Under FW the invariant replacement of the identity section has singleton fibers outside a finite invariant set.
These singletons give a common affine fixed point there, so all torsion obstructions occur on the exceptional set.
The restricted homomorphism has torsion-free kernel.
Since the exceptional set and generating set are finite, the entries on each orbit lie in one finitely generated subgroup of its common lamp group, finite by local finiteness.
This bounds the image by a finite group, proving virtual torsion-freeness.
The converse starts with the empty configuration on the torsion-free subgroup.

For the Kazhdan assertion, tensoring the two possible unit vectors over the finitely many varying coordinates realizes the required Gram matrix on each finite list.
The orthogonal complement of the invariant vectors has no nonzero invariant vector.
For some fixed \(t>0\), the maximum displacement on the finite test set is below \(\kappa/2\), so the perpendicular component has norm below \(1/2\).
All orbit distances from \(\xi_1\) are then below one, giving \(|gM\triangle M|<(\log 2)/t\).
For the resulting bounded affine orbit the midpoint identity bounds the squared distance between two candidate centers by twice the sum of their squared radii minus four times the infimum squared radius.
This proves existence and uniqueness by completeness.
Every mismatch after thresholding the invariant function costs at least \(1/4\) in the squared norm of the center, proving FW.

### Source coverage

I checked Cornulier, arXiv:1302.5982v2, Definition 1.A.1 on pp. 1–2 and Section 4.G on p. 28.
The latter gives the singleton action for one lamp type, applied here orbit by orbit and restricted to the cocycle graph.
The known implication from property T to FW is also recorded on [p. 3](../../literature/pdf/Cor16--arxiv-v2.pdf#page=3) and in [Section 2.D](../../literature/pdf/Cor16--arxiv-v2.pdf#page=9).
I checked the tree and coset descriptions in Diekert and Weiß, arXiv v3, Section 3.3, pp. 25–26, used through C399 v3.

For attribution I also checked the graph-product literature on 14 December 2026 UTC for finite subgroups and the Cartesian kernel.
[Antolín and Minasyan, arXiv:1111.2448v3, Section 3, pp. 8–9](https://arxiv.org/pdf/1111.2448v3#page=8) give the retractions, finite support reduction in Remark 3.1 and subsequent vertex-link splitting.
[Genevois and Martin, arXiv:1809.08091v3, Lemma 2.29, p. 18](https://arxiv.org/pdf/1809.08091v3#page=18) give the stronger containment of a finite subgroup in a conjugate of a complete-subgraph product.
On the finite induced graph one can discard trivial vertex groups, and the natural map is injective on each such product, hence on its conjugates.
These references and the property T comparison supplement the candidate's attribution.
The local arguments establish the steps directly, and I found no unresolved external mathematical premise at these interfaces.
I did not re-audit the underlying literature proofs or assess novelty.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0531_v1.md#decision-initial) | Fixed proposal of 2026-12-14T00:57 UTC and its declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0531_v1.md#statement) | Equations (1)–(2), positive trace pullback, all conditional transfers, family hypotheses and unconditional group assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0531_v1.md#argument) | Whole proof including both torsion implications, actual kernel coefficients, uniform formulas, graph products, FW and the Kazhdan argument. |
| [Finding](#finding) | [C529](../../claims/Yin_C_A0529_v1.md#statement) | One-step construction, factorization through free groups, relabeling, (8), regular embedding and all three transfers. |
| [Finding](#finding) | [R472](Yin_R_A0472_v1.md#finding) | Independent coverage of the same C529 candidate, including the graph projection and limiting rank argument. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusion, traces and reflection of affiliated units, with [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring). |
| [Finding](#finding) | [C399 v3](../../claims/Yin_C_A0399_v3.md#classes-and-tree-actions) | Tree without inversions and conjugate stabilizers, with [R341 v3](Yin_R_A0341_v3.md#whole-finding). |
| [Finding](#finding) | [C493](../../claims/Yin_C_A0493_v1.md#statement) | Only the Kazhdan constant convention on invariant-free representations. |
| [Finding](#finding) | [Cor16](../../literature/pdf/Cor16--arxiv-v2.pdf#page=2) | Definition 1.A.1, pp. 1–2, and the property T comparison on pp. 3 and 9. |
| [Finding](#finding) | [Wreath action](../../literature/pdf/Cor16--arxiv-v2.pdf#page=28) | Section 4.G, the singleton action and the finite support condition. |
| [Finding](#finding) | [A0001](../../tasks/Yin_T_A0001_v1.md#contract) | Complex coefficients and the torsion-free failure hypothesis. |
| [Finding](#finding) | [A0005](../../tasks/Yin_T_A0005_v1.md#contract) | Bounded torsion and the lattice for the original group. |
| [Finding](#finding) | [A0006](../../tasks/Yin_T_A0006_v2.md#contract) | Summed trace, zero omission and the scope of the conditional determinant conclusions. |
