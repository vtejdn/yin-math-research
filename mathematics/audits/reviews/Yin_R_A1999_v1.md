---
author: Yin
---

# Rank comparison over a surviving subgroup and the nonsplit example

## Finding

At 2026-12-27T06:00 UTC I independently reviewed the whole statement and argument of [C2032 v1, initial decision](../../claims/Yin_C_A2032_v1.md#decision-initial) for Yin.
I was an isolated agent with no role in the development of this proof.
I formed my mathematical findings from the fixed text, the [A0003 v3 contract](../../tasks/Yin_T_A0003_v3.md#contract) and the mathematical passages used in the proof, without development discussions, drafts or prior findings on this claim.
I then checked the eleven selected dependency decisions and their review relationships and bindings at the scopes below.

**Conclusion.**
The argument proves (3) and (4) under each stated set of hypotheses, the transfer under (5), the finite-rank consequences and the assertions about the example, including the finite-index exclusions.
The result for A0003 is conditional on the specified group hypotheses.
Neither closure of the monoid under negatives in general nor deletion for all finitely generated torsion-free groups follows.

### The optimizing cut and the uniform estimate

Write \(p=I_k\otimes e\) for the cut built from the diagonal expectations of the kernel projection \(L\).
The trace of \((I-p)L(I-p)\) vanishes by the choice of \(e\), so positivity gives \(L\le p\).
Because each letter commutes with the edge algebra, \(V p\) has image in the sum of the \(b\) copies of the range of \(f_E(e)\).
This inclusion works for every trial projection and gives the upper bound in (6) by adding the complementary input dimension.

For equality, one loop for each triple \((i,j,v)\) has the same edge inclusion at both ends.
The reduced word trace is the group trace by amalgam normal form.
The closed-path calculation of C981 applies to every Gram moment with the fixed cut, even though several letters occur in a single column.
The coefficients are bounded and the perturbed letter is unitary, so these moments determine the measure including its atom at zero.
At constant rank the first variation of \(Tp\) vanishes from its kernel to its cokernel.
Here the derivative exists in norm and \(pL=L\), so the restriction to \(L\) gives the displayed identity in C2032 with the scalar \(i\) removed.
For \(D=Q A_{1,i}v\), taking the product with the adjoint uses \(L_{j,\bullet}L_{j,\bullet}^*=L_{jj}\).
The symmetry identity gives \(D E_{N_0}(L_{jj}) D^*=0\), since conjugating by \(z\) fixes every test element of \(M_{N_0}\) in the trace pairing.
Thus \(Q\) annihilates each column on \(v e v^{-1}\) after joining over \(j\), then on \(f_E(e)\) after joining over \(v\).
This proves equality of the restricted ranges.
The restricted rank is \(k\tau(e)-\mathrm t(L)\), while the full rank is \(k-\mathrm t(L)\), proving attainment in (6).

In (7), the \(l_0\)-coordinate after restriction to the identity coset is exactly \(c_{l_0}vf\), since \(v\in B\subset N\).
The restricted closed image lies in the global image closure on \(|C|\) cosets.
Compression of its global range projection has summed trace \(|C|\operatorname{rk}_P(xvf)\) by right translations.
Projection to one coordinate can only decrease dimension.
The stack over \(B\) has kernel \(1-f\) by (2), and including the identity in \(B\) permits the complementary input estimate as well.
These arguments require no normality of \(N\) in \(P\).

The normalizer action preserves \(M_N\) and its trace, so the centered projection at step \(j\) has squared norm \(x_j(1-x_j)\).
For projections \(p,q\) of trace \(x_j\), \(pqp\ge p\wedge q\) gives the claimed join bound.
Before saturation the odds increase by a factor at least \((1+\delta(1-x_j))/(1-\delta x_j)\ge1+\delta\), with zero and one handled directly.
For a fixed \(\eta\) as in the proof the two coefficients tend to \(c/\eta>r_1\) and zero respectively.
A single \(j\) therefore works on both intervals, and \(f_{BS^j}(e)=f_B(f_{S^j}(e))\).
The estimate holds on the smaller algebra by inclusion, so the trial values in (6) dominate \(k(1-\tau(e))+r_1\tau(e)\).
The ordinary width and range bounds give the matching minimum, also when the input matrix vanishes.

### The two embeddings

In the first setting the sites \(l\mathbb Z\) and \(1+l\mathbb Z\) are disjoint, giving the required amalgam of \(P\) and \(J'\) over \(K\).
Conjugation by \(t\) fixes \(K\) pointwise, so the prefix intersections transferred to \(J'\) are unchanged.
Adding a conjugate when all original cosets are \(K\) only shrinks the intersection, and returning to \(K\) adds no restriction.
Conjugating an element of \(N_0\) successively by the prefixes in the form \(p_i^{-1}h p_i\) keeps it in \(K\), and the reverse list restores it.
This proves centralization by the new letters.
At an inverse junction across \(h\in K\setminus N_0\), the same conjugates must exit \(K\) by step \(s\) from either end.
The exiting syllable separates the two adjacent powers even at step \(s\).
At a noninverse junction the first combined powers, if reached, have nonzero signed sum by the exponent choices.
Hence the two reductions on a letter occupy disjoint halves, leaving its middle power protected on both sides.
Separators outside \(K\) already block reduction.
This verifies injectivity for every reduced word, including a single letter.

In the second setting the first exit of a conjugated \(K\)-element at a syllable cannot be undone along a reduced word, since the remaining syllables alternate around the exit.
Applied to \(c_0\), this gives \(K h_0 K=h_0K\).
The chosen \(t\) avoids this coset and \(K\), so the expansions of \(t^{-1}pt\) for \(p\in P\setminus K\) have both ends in \(H\setminus K\).
The same endpoint check works for \(t^{-1}c_0^m t\) for both signs of \(m\ne0\), using the inverse word for the negative sign.
The embedded copy \(P\) requires only the alternating expansions of \(c_0 h c_0^{-1}\) and the unchanged \(J\)-syllables.

Conjugating the defining intersection for \(N_0\) by \(t^{-1}\) gives precisely \(N'\) in (8).
Every segment \(g u g^{-1}\) restores \(h\in K\) exactly when \(g^{-1}h g\in K\), since \(u\) centralizes \(K\) and an exit persists.
All connectors centralize \(K\) and can realize the four prescribed pairs of end sides.
This gives both the intersection and pointwise centralization in (8).
Consequently \(y\) centralizes \(N'\) and \(x\) centralizes \(N_0\).
For a separator \(p\in P\setminus N_0\), either \(t^{-1}pt\) is outside \(K\) with both ends on the \(H\) side, or it belongs to \(K\setminus N'\) and exits along \(d_0\).
In both cases the middle word has both ends on the \(J\) side, including exit at the last syllable.
The outside \(pt\) and \(t^{-1}p\) have the required \(H\) ends.
Thus the powers of \(y\) survive.
For the final conjugate letters, equal indices combine within a free word, distinct indices leave a nonzero power of \(x\), and \(p_0^m\notin K\) for \(m\ne0\) by injectivity and cyclic reduction.
This gives the required free group over \(N_0\).
In both constructions \(\psi\) fixes \(N_0\), so (1) and (2) transfer to \(\psi(N)\) inside \(P\) even if \(N\) itself is not fixed.

### Rank transfer and arithmetic

The stable-letter endpoint has exponent sum \(d^2-d(d-1)=d\), giving the determinant required for the elementary paths.
Each endpoint power is nonzero and divisible by \(d\).
In the other construction the commutator of the two-position endpoint with \(\operatorname{diag}(a,1)\) gives \(\operatorname{diag}(c_0,1)\).
The paths and their inverses for \(d\ge2\) are polynomial and commute with the amplified edge action.
The original optimal edge cut gives the upper bounds in C2010 (1) and C2017 (5) without a trivial intersection.
Coset decomposition gives rank \(dr\) at the last endpoint and preserves the rank computation with the embedded letters.

For \(d=1\) the larger scalar coefficient gives a geometric inverse away from \(1/2\), with the factor \(t^{-1}\) already available in the first case.
The triangular blocks for repeated inverse occurrences contribute their fixed full ranks at all permitted parameters, including both endpoints.
C22 therefore gives both lower bounds off a countable union of exceptional sets.
The equality \(\operatorname{rk}(B^*A_\lambda)=\operatorname{rk}(A_\lambda)=dr\) forces the restriction of \(B^*\) to the image to be injective by faithfulness.
The image of \(B^*\) is the initial support module of \(B\), giving (3).
A finite list first shares the parameter, hence the inverse, and successive affine interpolation retains all earlier maxima alongside the new one.

For integer \(r>0\) the \(2r\) independent columns fill the doubled range by dimension.
The Gram inverse is rational by C1985, so taking a diagonal block and applying the construction to the adjoint gives the required kernel projection.
The zero matrix has identity kernel projection.
A Schur realization changes rank by an integer and transports rationality of the kernel projection under invertible rational operations.
This proves sufficiency in (4) after adjoining the opposite residue.
Conversely the projection has rank equal to the width minus the rank of the matrix, giving that residue by the same realization.
For a residue of order \(q\), multiplication by \(q-1\) gives its negative.
The row compression argument of C2009 uses only the single-copy assertion after taking adjoints, followed by elimination of identity blocks and normalization of the square block in the compression of \(C^*\oplus X^*\).
Subtracting \(\operatorname{rk} C\) from the stack rank gives the claimed minimum without using rationality of \(\pi_{\ker C}\).

For the finite-rank equation, C1985 (6) now holds by the relative inverse formula with the kernel projection.
The [relation matrix used there](../../claims/Yin_C_A1980_v1.md#reading-a-finite-rank-solution) includes the first column and comes from the same witnesses as both fractions.
A rational numerical rank supplies an opposite residue and hence the rational relative inverse needed for that solution.
Necessity is existential through the full-row-rank solution for each rational element.
The unrestricted equation characterizes the regular closure by the input of C1985, giving the asserted equivalence for complete deletion.

### The quotient and the exclusions

The inverse images of the free factors generate \(G\), and each reduced word outside \(N\) projects to a nonempty reduced word.
Normality of the outer kernel permits all the proposed conjugations.
In the mixed-end case \(h h'^{-1}\ne1\) by choice of \(h'\), possible even at order three.
Multiplication of a lift by \(n_v^{-1}\) cancels the inner action while preserving the projected word.
This supplies both centralizers without requiring a section.

In the example, projection to the torsion-free quotient with torsion-free kernel gives torsion-freeness, and the vertex generating sets are finite.
A finite-index subgroup of the quotient contains positive powers of both commuting images, whose lifts have commutator \(z^{ij}\) because the kernel is central in \(J\).
This excludes a section there.
Fourier transformation and successive one-variable root counts give (2), excluding the null set where all coefficients vanish.
The slopes on \(V^{\pm3}C\) lie in \([2,4]\) and \([-4,-2]\), and the reciprocal slopes on \(U^{\pm3}D\) lie in the corresponding open intervals.
The two disjoint-image inequalities sum to \(2-8\delta\le1\), establishing (1) uniformly in \(\Lambda\).

For each proper amalgam in question every edge lies on a translate of a two-syllable axis, and a positive power survives in every finite-index subgroup.
Hence the full tree remains minimal and the index bound rules out a line.
The normal rank-two lattice in any finite-index subgroup of the example would force either an invariant axis or, by projection onto a fixed subtree, a common fixed vertex.
In the latter case its common fixed subtree is invariant and hence the whole tree.
This contradicts the trivial edge core in the earlier splittings, and the virtually cyclic exception cannot contain that lattice.

On the quotient free product tree the edge stabilizers are trivial.
A nonidentity elliptic element fixes exactly one vertex, so centralizing all its conjugates forces fixation of distinct vertices.
A nonidentity element centralizing a translation and all its conjugates must translate on each of their axes, since fixing one axis pointwise would fix an edge.
Uniqueness of its own axis would then give an invariant line.
Thus commuting normal factors cannot both have nontrivial image.
A factor in the lattice would be central, impossible since the two positive shear powers have zero common fixed subgroup.
Intersecting a finite-index subgroup of a product with its two infinite factors gives a further finite-index product of nontrivial groups.
A finite factor instead reduces to the excluded free product case.

### Source scope

All eleven decisions below select proved inputs with independent bindings covering the uses checked here.
C377 v3 and v4 supply the recorded DW13 v3 normal-form and coset-tree conventions, and C424 supplies the elementary axis argument.
No analytic embedding or localization conclusion from those claims is needed.
I found no missing source input at this scope.
I reused the recorded source checks and did not re-audit the underlying publications or unrelated parts of the supporting claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2032 v1 statement](../../claims/Yin_C_A2032_v1.md#statement) | Both settings, (1)–(5), coefficient and finite-list assertions, the finite-rank equation, example and exclusions. |
| [Finding](#finding) | [C2032 v1 argument](../../claims/Yin_C_A2032_v1.md#argument) | Whole proof including (6)–(8), both embeddings, exceptional sets, arithmetic, lifts, nonsplitting and tree actions. |
| [Finding](#finding) | [C2009 v1](../../claims/Yin_C_A2009_v1.md#decision-reviewed-direct-comparison) | Uniform support expansion adapted to the normalizer, triangular inverse blocks and rational comparison from single-copy compression. |
| [Finding](#finding) | [C2010 v1](../../claims/Yin_C_A2010_v1.md#decision-reviewed-centralizer-comparison) | Disjoint sites, commuting substitution bound and determinant-preserving path before imposing a trivial intersection. |
| [Finding](#finding) | [C2017 v1](../../claims/Yin_C_A2017_v1.md#decision-reviewed-amalgam-conjugation) | Embedded conjugated vertex, prefix and coset arguments, cut bound and commutator path. |
| [Finding](#finding) | [C1985 v1](../../claims/Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur and Gram operations, transfer from integer ranks, relative inverses and the existential and unrestricted finite-rank tests. |
| [Finding](#finding) | [C981 v1](../../claims/Yin_C_A0981_v1.md#decision-reviewed-incidence) | Trace of closed paths under a one-loop variation and the centered symmetry expectation. |
| [Finding](#finding) | [C976 v1](../../claims/Yin_C_A0976_v1.md#decision-reviewed-free-factor-rank) | First variation between kernel and cokernel for the restricted matrix. |
| [Finding](#finding) | [C134 v1](../../claims/Yin_C_A0134_v1.md#decision-coamenable-annihilators) | Finite left-coset compression and the trace bound on a supported subspace, without coamenability. |
| [Finding](#finding) | [C377 v3](../../claims/Yin_C_A0377_v3.md#decision-reviewed-compatible-hnn) | Amalgam normal forms for the embeddings and torsion control by reduced powers. |
| [Finding](#finding) | [C22 v1](../../claims/Yin_C_A0022_v1.md#decision-exposed-coefficients) | Countable rank exceptions for bounded polynomial families, linearizations and simultaneous interpolation. |
| [Finding](#finding) | [C377 v4](../../claims/Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Coset-tree action without inversions and conjugate stabilizers. |
| [Finding](#finding) | [C424 v1](../../claims/Yin_C_A0424_v1.md#decision-reviewed-formal-vertex-localization) | Uniqueness of translation axes and their preservation by commuting elements. |
