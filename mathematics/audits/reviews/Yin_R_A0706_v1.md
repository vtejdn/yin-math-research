---
author: Yin
---

# Independent review of the finitely presented torsion-free counterexample in C754 v1

## Finding

At 2026-12-16T05:56 UTC I independently reviewed for Yin the entire [C754 v1 proposal](../../claims/Yin_C_A0754_v1.md#decision-initial) at Git blob `5a6f7002d76d5c5b0018b8524f0147f7f32c4f7a`.
I worked in a separate agent context and took no part in development.
I formed my first findings from the fixed proposal, the relevant Task contracts, the rules and necessary upstream mathematics before consulting earlier reviews of those inputs and checking the original source passages.
I received no development discussion, draft, defense or earlier verdict on this proof.

The proof establishes all three parts and the general construction under its stated conditions.
For every prime \(p\) and each indicated \(q=p^a\), the same finitely presented torsion-free \(W\) has \(\mathrm{SF}_+^\infty(W)\), an injective integral matrix with finite strictly negative logarithm, and failure of the inverse condition of \(\mathrm{EF}_p(W)\).
This meets the entire counterexample alternative of [A0008 v2, branch (2)](../../tasks/Yin_T_A0008_v2.md#completion-criteria), including the torsion-free case.
The group can depend on \(p,q\), while its stable finiteness tests range over all stably finite unital rings.
The finding concerns this branch only and makes no Task completion decision.

### Elimination at every label

The first coordinate parametrizes each line bijectively and the second coordinate of its normalized direction determines the color.
For each color there is exactly one line at each point, and on any line of color \(t\) only the point with first coordinate \(t\) can be omitted.
The assignments of the formal generators use the actual point and line indices even when different points have identical projections.
The two substitutions in C753 (5) remain linear after composition with \(\pi\).
Since \(v_u w_u=0\), the square-zero factor kills the cross term on the first tensor coordinate for \(L\) and the second for \(R\).
This gives (5) also in characteristic two, with the common multiplier on the left as required for \(L^{-1}R\).
The inverses are polynomial and the filtration by congruence to the identity modulo \(T^r\) has successive quotients in the additive group of \(M_4(k)\).
Every distinct pair of matrices separates at some finite level.

Fix an occurrence of \(x(gL_{z,u},i,u)\).
Its indices fix \(i,u,v\), and at the same point \(z\) they recover \(g\) uniquely.
At another point \(z'\) the candidate label is
\[
 gL_{z,u}L_{z',u}^{-1}=g(I_4-cT N_u\otimes N_v).
\]
For a first case its coefficient of degree \(j+1\) is the nonzero outer product
\(-c A(w_u\otimes w_v)(v_u\otimes v_v)\).
Thus every other occurrence lies strictly later, independently of the degree of \(gL_{z,u}\) itself.
In particular an \(x\) assigned elsewhere and used by a tree edge must have been assigned at smaller degree.

In the remaining graph a cycle would give two distinct rows \(u,u'\), each with two distinct neighbors.
The two second factors in either row span \(k^2\), so \(A\) would vanish on \((w_u\otimes k^2)\oplus(w_{u'}\otimes k^2)=k^4\).
There is just one possible edge per pair.
In each tree the endpoint farther from the root occurs as child exactly once and the parent is unassigned or assigned earlier.
The row and column symbols in a first case therefore present no later dependency either.
The ordering includes omitted positions before deciding which words should equal one.
Each degree contains only finitely many labels and positions.
For a word \(P y^{\pm1} Q\) with assigned letter \(y\), the equation \(P y^{\pm1} Q=b\) determines \(y^{\pm1}=P^{-1}bQ^{-1}\) in earlier and unassigned letters and the prescribed value \(b\).
Induction gives finite substitutions, including at degree zero.
They respect precisely the retained equations and send every omitted word to its own new generator.
The reverse substitution fixes these generators and the unassigned ones, and induction recovers each assigned letter in \(K\).
This proves freeness even when the omission set is empty.

### The two sections and all coefficient rings

Left translation of labels preserves (6).
In the product representing \(l x r^{-1}\) the \(x\)-letter is at \(L\) and the inverse \(r\)-letter is at \(LXR^{-1}=1\).
Thus the first section takes omitted words to basis elements and respects all imposed relations.
Forgetting the index is invariant under the action, so extending it trivially on \(B\) gives a left inverse.
The labeling kernel embeds in \(K\).
It acts freely on the Cayley tree without inversions, since translations preserve the oriented generator labels.
The kernel of the labeling restricted to \(H\) inherits this free action.
To evaluate a word one computes the polynomial label and translates the finite list of letters in \(K\).
For \(x(h,i,u)\) the candidates \(hL_{z,u}^{-1}\) already belong to \(B\) and there are only \(q\) points to test.
The forest at a fixed label and point decides the other assignments.
The preceding induction terminates without an algorithm for testing membership in \(B\), and free reduction then decides the word problem in \(J_0\).

The legs connect every apex to every tip, so the one-skeleton is connected.
Using tree paths gives a free basis from the non-tree edges before attaching the faces, which impose exactly the normal closure of the based retained words.
In \(J_0\) the tree loops backtrack and intermediate paths cancel.
Consequently the proposed lift of the based generators respects the presentation and projects to the identity map on \(H\).
Each omitted triangle lifts to its conjugate by \(p_{O_b}\), preserving its infinite order.
In particular the factorization uses no assumption of commutativity among the \(h_{b,u}\).
Indeed their lifts in \(K\) are conjugates of inverses of omitted basis elements, with translation possibly changing the \(B\)-index but preserving the distinct pairs \((b,u)\).
For two distinct pairs one can send the corresponding basis elements to \(I+E_{12}\) and \(I+E_{23}\) in the group of upper unitriangular three by three matrices over \(\mathbb Z\) and the other generators to one.
Conjugation changes only the central entry, so the two images still fail to commute.

The image of \(H\) in \(B\) inherits separation by finite \(p\)-groups.
For \(B^j\), a finite quotient separating the support of a nonzero matrix defect preserves it, and its group ring acts faithfully on a finite free right \(R\)-module.
At each replacement of a factor by \(K\rtimes B\) the kernel is a single free group \(K\).
The series argument in C744 v2 applies also in infinite rank, since any finite sum uses finitely many variables.
Alternating products of cyclic augmentation differences are triangular in reduced words and separate by their lists of nonconstant blocks, with independence over the additive group of \(R\) by Laurent translation in each block.
Thus the augmentation powers intersect in zero.
Conjugation preserves this ideal, and grouping by cosets gives separation for the extended powers.
The reverse defect of a one-sided matrix inverse is idempotent and vanishes in the quotient, hence lies in every such power.
This proves stable finiteness through all \(j\) replacements and by unital inclusion for \(R[H^j]\).

### The matrices on the same pair of groups

The degree bound \(2d(s-1)<q-1\) works on every affine line, regardless of its later coordinates.
The constant sums to zero by the characteristic.
For \(0<r<q-1\) the polynomial \(X^r-1\) cannot vanish on all nonzero scalars, so rescaling the line parameter gives zero for the sum of its \(r\)-th powers.
The grid denominators are nonzero and the values at grid points are the coordinate vectors.
Subtracting the line constant thus leaves just the mark \(b=b'\) with \(v=u+b_0\).
For each \(b\) this is a permutation of the columns.
With \(l,r,x\) now denoting the based elements, the correction is \((h-1)x\) with \(h=l^{-1}(lxr^{-1})^{-1}l\).
Right multiplication by \(-x^{-1}\) gives (1) with width \(m\).

Multiplication matrices restrict the scalars to \(\mathbb F_p\) with all three dimensions multiplied by \(a\).
An embedding of any field group algebra in characteristic \(p\) would restrict to the prime-field group algebra.
Every \(1-h\) would be nonzero and invertible in the division ring, making a bijection on a right vector space of dimension \(an\) factor through dimension \(am\), impossible for \(n>m\).

In C753 (10) the lower right numerator is divisible coefficientwise by \(p\).
The left lower shear with entry \(-U_0/p\) and right upper shear with entry \(-V_0/p\) give diagonal blocks \(pI_{am}\) and \(-Y/p\).
Every infinite cyclic shift has Haar spectral measure at the identity and no kernel for \(1-h\) or its adjoint, also on each right coset in an overgroup.
The chord logarithm is integrable at zero and the sine doubling calculation gives mean zero.
Hence both blocks and both shears are injective with dense range.
Inverting basis labels intertwines left convolution by a label with right multiplication by its inverse and fixes the trace vector.
The triangular formula gives zero logarithm for each shear, exchanging summands for the lower one.
The product formula therefore gives \(am\log p-an\log p\) with the trace summed on matrix diagonals, in \(H\) and \(W\) for the very same \(A\).

For C740 take \(G=H\), \(a_0=a\), total size \(n\), width \(m\), and \(C_i=-h_i\) in a separate scalar block.
Each infinite cyclic subgroup permits the specified character, even for overlapping subgroups.
The action on the free product over the cosets needs only the generator \(h_i\) of each stabilizer at the base site in the finite presentation.
The kernel is left orderable and hence torsion-free.
The extension preserves diffuseness when assumed.
Use the disjoint union of the sites of all \(j\) copies.
At each finite set of sites the twists of the pointwise stabilizer factor through an integer coordinate per site.
The corresponding subgroup of the kernel is a finite direct product of finite free products of site groups, hence finitely generated and residually finite.
Its semidirect product with these integer coordinates is residually finite by the characteristic quotient argument in C740.
The stabilizer extension embeds in the direct product of this last group with \(H^j\), so finite quotient separation in the first factor and the deletion criterion of C701 apply.
This transfers the same stable finiteness conclusion to \(W^j\).

Conjugating a supported label by the added letter multiplies it on the left by the corresponding triangle generator.
Subtracting the left multiple of the original matrix therefore gives \(I-D_v\) through \(2m\) columns for each generator.
Doubling the blocks and concatenating the two differences gives width \(8m\) for the correction to the rank-one blocks of C560.
Those blocks have identity augmentation and rank one by the annihilated difference column and the injective entry \(1+a\) before the invertible row operation, with \(a\) here the triangle generator.
After scalar restriction and integral lifting the sum reduces to \(I_{2an}\), with rank at most \(an+8am\) by subadditivity and preservation of each block rank on right cosets.
For \(n>8m\) the nonzero kernel projection excludes even a left inverse in the affiliated ring.
This proves failure of \(\mathrm{EF}_p(W)\) already at the first power, independently of the rational zero comparison.

### The Euclidean specialization

With \(q\ge4096\) and \(s=\lfloor q/6\rfloor\) we have \(6(s-1)<q-1\) and \(s\ge q/7\), hence \(n/m=s^3/q^2\ge q/343>8\).
A four-cycle would put two distinct points on two distinct common lines.
A six-cycle would yield three pairwise intersecting distinct lines with different directions, hence three nonzero displacements summing to zero in an invertible Vandermonde system.
Removing incidences cannot shorten the girth.
At \(V_u\) the color fixes \(v=u+t\) and at \(W_v\) it fixes \(u=v-t\), so each link is precisely the punctured incidence graph.
At \(O_z\) there is at most one edge for each pair.
Thus angular circuits have length at least \(8\pi/4\) and \(4\pi/2\), respectively.

Each triangular boundary is embedded.
Subdivision distinguishes parallel edges by their midpoints and realizes the simplicial complex of chains of faces.
It preserves the angular lengths at the old vertices, and at new vertices circuits require a full circle or at least two semicircles.
All shapes are flat with straight sides and only finitely many isometry types occur, including in the universal cover.
The link criterion gives local CAT(0) and the complete simply connected cover is CAT(0).
Deck transformations preserve the lifted metric.
For a finite orbit the midpoint inequality in C607 bounds the squared distance between any two minimizing terms by twice the sum of their excesses above the infimum.
The resulting unique minimizer is fixed by the cyclic group, forcing it to be trivial by uniqueness of lifts.
This proves torsion-freeness of \(H\), and projection to \(H\) then proves it for \(W\).

### Sources, prior coverage and limits

I checked the independent relationships and bindings in [R704](Yin_R_A0704_v1.md#finding), [R705](Yin_R_A0705_v1.md#finding), [R695 v2](Yin_R_A0695_v2.md#finding), [R691](Yin_R_A0691_v1.md#finding) and [R557](Yin_R_A0557_v1.md#finding).
Reselecting each initial decision and omitting its subsequent assessment in memory reproduced the recorded proposal hashes for C753 v1, C744 v2, C740 v1 and C607 v1.
For C753 I reuse the checks of labels, interpolation, finite quotients and the logarithm.
For C744, C740 and C607 the corresponding inputs are the augmentation ideal of a free group, the retractive extension and its inputs, and the Euclidean comparison.
In particular the free kernel needs the free product argument of R695 v2 beyond the abelian case used in C753.
I checked the changed interfaces above, including the individual cyclic characters in place of any common character.
The attribution of the interpolation to OpenAI and Mghirbi and Douglas is covered at the original passages identified in R704 and R705.
No theorem about coset complexes or finite approximations of the new groups is needed.

I checked [Hungerford, V.5.9, p. 281](../../literature/pdf/Hun74.pdf#page=307) for irreducibles of degree \(a\) over the prime field and [Diekert and Weiß, arXiv v3, Corollary 3.20, p. 31](../../literature/pdf/DW13--arxiv-v3.pdf#page=31) for the free action criterion.
For the standard presentation and covering facts implicit in the proposal I checked Allen Hatcher's electronic *Algebraic Topology*, [Proposition 1A.2, p. 84](../../literature/pdf/Hat02--author-electronic.pdf#page=93), [Proposition 1.26(a), p. 50](../../literature/pdf/Hat02--author-electronic.pdf#page=59), [Proposition 1.34, p. 62](../../literature/pdf/Hat02--author-electronic.pdf#page=71), [Theorem 1.38, p. 67](../../literature/pdf/Hat02--author-electronic.pdf#page=76) and [Proposition 1.39(b), p. 71](../../literature/pdf/Hat02--author-electronic.pdf#page=80).
The finite connected complex has contractible local neighborhoods after subdivision, so the covering classification applies with trivial subgroup.
In [Osajda and Przytycki, published pp. 1–3](../../literature/pdf/OP22.pdf#page=1) I checked completeness, Theorem E including equality, and Theorem 2.1.
In [Lück, arXiv v2, pp. 22–24](../../literature/pdf/Luc22.pdf#page=22) I checked the weak isomorphism convention, Definition 14.14 on positive singular values and Theorem 14.18(1)–(2), using the [source unit](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) for the nonnegative spectral variable.
I accept these external results at statement and applicability level without a new full audit of their general proofs.
I found no remaining mathematical dependency or substantive attribution gap at this scope.

The rank upper bound establishes no nonintegral complex rank.
The finite value in (2) leaves [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) unresolved, including both individual divergence and bounds at fixed complexity.
The construction does not decide the evaluation property of \(H\), sufficiency of \(\mathrm{EF}^\infty\) for \(D\), or branch (1) of A0008.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C754 v1 proposal](../../claims/Yin_C_A0754_v1.md#decision-initial) | Fixed proposal and declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0754_v1.md#statement) | All three assertions, quantifiers, dimensions, simultaneous groups and scope. |
| [Finding](#finding) | [General input](../../claims/Yin_C_A0754_v1.md#lines-with-a-three-coordinate-projection) | Projected directions, arbitrary permitted omissions, presentation and labels. |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_A0754_v1.md#eliminating-the-relations-in-a-free-group) | Distinct assignments, ordering of all words, finite substitutions and inverse maps. |
| [Finding](#finding) | [First section](../../claims/Yin_C_A0754_v1.md#a-section-and-the-kernel-of-the-labeling) | Embedding, free kernel, omitted words and decidability. |
| [Finding](#finding) | [Based words](../../claims/Yin_C_A0754_v1.md#the-finite-complex-and-the-based-words) | Finite complex, second section, conjugation, restricted kernel and all powers. |
| [Finding](#finding) | [General matrices](../../claims/Yin_C_A0754_v1.md#the-matrix-tests-for-any-such-system-of-lines) | Statement and proof for all indicated grids, both thresholds, (1)–(3), division rings, extension and permanence. |
| [Finding](#finding) | [Euclidean example](../../claims/Yin_C_A0754_v1.md#the-euclidean-example) | Sizes, girth, all vertex links, subdivision, complete cover and torsion. |
| [Finding](#finding) | [Sources](../../claims/Yin_C_A0754_v1.md#sources-and-scope) | Attribution and actual dependencies. |
| [Finding](#finding) | [C753 v1 labels](../../claims/Yin_C_A0753_v1.md#polynomial-matrices-on-the-labels) | Four-dimensional labels, degree, shared multiplier and finite p-group quotients. |
| [Finding](#finding) | [C753 v1 interpolation](../../claims/Yin_C_A0753_v1.md#a-finite-set-of-lines-and-marks) | Grid weights and full line sums. |
| [Finding](#finding) | [C753 v1 arrays](../../claims/Yin_C_A0753_v1.md#the-group-and-the-rectangular-factorization) | Formula (9) with based elements and no commutation hypothesis. |
| [Finding](#finding) | [C753 v1 stability](../../claims/Yin_C_A0753_v1.md#stable-finiteness-of-both-groups) | Finite images of powers and arbitrary coefficient rings. |
| [Finding](#finding) | [C753 v1 logarithm](../../claims/Yin_C_A0753_v1.md#the-integral-logarithm) | Formula (10), weak isomorphisms, signed logarithm and passage to overgroups. |
| [Finding](#finding) | [C744 v2](../../claims/Yin_C_A0744_v2.md#separated-powers) | Arbitrary free kernel, all additive coefficients and the idempotent defect. |
| [Finding](#finding) | [C740 v1](../../claims/Yin_C_A0740_v1.md#statement) | Split extension for separate cyclic characters, finite presentation, left order on kernel, torsion, diffuseness, stability and deficient lift. |
| [Finding](#finding) | [C701 v1](../../claims/Yin_C_A0701_v1.md#statement) | Criterion (1) with pointwise stabilizers and deletions for the C740 extension. |
| [Finding](#finding) | [C560 v1](../../claims/Yin_C_A0560_v1.md#a-relator-matrix-with-unimodular-augmentation) | Rank-one matrix with augmentation identity used by C740. |
| [Finding](#finding) | [C607 v1](../../claims/Yin_C_A0607_v1.md#the-euclidean-triangle-complex) | Subdivision, comparison and fixed point only. |
| [Finding](#finding) | [OP22](../../literature/pdf/OP22.pdf#page=2) | Published pp. 1–3, completeness, Theorem E and Theorem 2.1. |
| [Finding](#finding) | [DW13](../../literature/pdf/DW13--arxiv-v3.pdf#page=31) | Corollary 3.20 for subgroups of free groups. |
| [Finding](#finding) | [Hat02](../../literature/pdf/Hat02--author-electronic.pdf#page=59) | Maximal tree, attached faces, universal cover and deck action at the passages above. |
| [Finding](#finding) | [Hun74](../../literature/pdf/Hun74.pdf#page=307) | V.5.9 on finite fields. |
| [Finding](#finding) | [Luc22](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) | Omitted zero, product and triangular rules checked against arXiv v2. |
| [Finding](#finding) | [A0008 v2](../../tasks/Yin_T_A0008_v2.md#contract) | Entire counterexample alternative of branch (2) only. |
| [Finding](#finding) | [Original question](../../tasks/Yin_T_A0008_v2.md#original-question) | Trace, matrix sizes, all coefficient and power tests and failure of the affiliated inverse condition. |
| [Finding](#finding) | [Completion criteria](../../tasks/Yin_T_A0008_v2.md#completion-criteria) | Common group, negative integral witness and evaluation decision including torsion-free scope. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#upgraded-lower-bound-questions) | Finite negative value and distinction from individual divergence and complexity bounds. |
