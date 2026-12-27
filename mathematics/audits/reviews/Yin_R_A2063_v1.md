---
author: Yin
---

# Rank residues, kernel projections and the input marking

## Finding

At 2026-12-27T15:05 UTC I independently reviewed for Yin the entire [statement](../../claims/Yin_C_A2095_v1.md#statement) and [argument](../../claims/Yin_C_A2095_v1.md#argument) of [C2095 v1, initial decision of 2026-12-27T15:02 UTC](../../claims/Yin_C_A2095_v1.md#decision-initial).
I worked in a separate context outside proof development and repair.
I formed my findings from the fixed mathematics, the relevant contracts and the necessary inputs before checking the selected decisions and review coverage of the dependencies.
I received no prior verdict on this candidate, proposer discussion or defense.

**The presentation assertion after (1) fails for the allowed arbitrary numbering of a finitely generated group.**
I cannot endorse the whole statement as written.
I found no gap in (1) itself with the numbered word problem, in the extra assertion on linear images or in (2) and (3).
These equivalences leave the truth values of [A0001](../../tasks/Yin_T_A0001_v1.md#contract) and [complete deletion in A0003](../../tasks/Yin_T_A0003_v3.md#contract) open.
In particular failure of rationality of some kernel projection in the resulting groups is conditional on a failure of integrality.

### A finitely generated group with an infinite marking

Let \(K=\langle u\rangle\cong\mathbb Z\), let \(Y=0''\) and put \(b_i=\mathbf1_Y(i)\) for \(i\ge0\).
Take the numbered generators
\[
 h_1=u,\qquad h_{2i+2}=u^{2i+2+b_i},\qquad h_{2i+3}=u^{2i+3-b_i}.
\]
This lists each positive power exactly once.
The test \(h_{2i+2}h_1^{-(2i+2)}=1\) detects \(b_i=0\), and the oracle \(Y\) computes each exponent, hence every word test.
Thus the numbered word problem has degree \(0''\).

The abstract group \(K\) is finitely presented.
In any recursively presented two-generator group the words representing the identity are computably enumerable, by enumerating products of conjugates of relators and their inverses and freely reducing.
Even if the recursive presentation uses other generators, two fixed words for the generating pair suffice for this enumeration test.
Consequently the word problem on the pair has degree at most \(0'\), strictly below \(0''\).
No such overgroup preserves both properties for this input.
In particular [C561](../../claims/Yin_C_A0561_v1.md#statement) assumes a **finite ordered marking**.
Applied directly to any finite generating list of this \(K\), it gives a computable word problem.
Its presentation and degree conclusions do hold together when the input marking is finite.
Finite generation alone does not provide effective translation of the original numbered letters into a finite marking.

### The two cuts and the rational graph

I checked (4) for the countable groups in use.
The Schur realization adds a full square rank, so it preserves residues and implies that every nonzero scalar in the division closure of an integral group has rank one.
Such a scalar is a unit in the affiliated algebra and its inverse is in the division closure.
This division ring is star-regular and discrete in the rank metric.
By C417 the incidence hypotheses therefore give actual edge division ring entries for the expected supports, including for matrix projections over \(R_G\).
They meet the omitted-edge hypothesis of C158 v2, giving the asserted intersection for \(R\).

In the HNN model \(T e_{12}T^*=t e_{12}\) and \(T e_{21}T^*=t^{-1}e_{21}\).
Together with the first algebra these generate the required padded entries.
Padding gives \(M\oplus0\) after permutations, so the extra inputs are free and the summed rank is unchanged.
Every split adds an identity pivot and preserves the original coordinate image, as does eliminating the last variable in the two-row stack.
In particular one should use the nullity of the **original** graph system when claiming nullity one.
The padded system can have larger nullity.

For a positive \(a=\mathbb E_{C_i}(p)\), the kernel of \(H_i a H_i^*\) is the kernel of \(s(a)H_i^*\), by taking the square root.
Thus the two diagonal supports of \(Q\) are over the respective edge division rings.
Removing \(T\) on the left and \(T^*\) on the right identifies the second restricted row with a rectangle over one edge division ring since \(t C_2 t^{-1}=C_1\).
In the amalgam it is over the second vertex division ring.
Hence both \(\mathrm t(Q)\) and \(\operatorname{rk}(L_2Q)\) are integers, and the second initial projection is rational after undoing any conjugation.
C398 (6) uses precisely the ordinary trace on both corners.
It gives \([\operatorname{rk}M]=[\operatorname{rk}(L_1Q)]\) and therefore equality of the monoids by subgroup inclusion.

If the negative residue occurs, the hypothesis on \(B\) gives the first initial projection over \(D_B\).
The restricted kernels satisfy \(e_1\wedge e_2=p\).
Writing \(r_i=\operatorname{rk}(L_iQ)\), (5) gives \(\mathrm t(p)=\mathrm t(Q)-r_1-r_2\).
Consequently \(\mathrm t(e_1\vee e_2)=2\mathrm t(Q)-r_1-r_2-\mathrm t(p)=\mathrm t(Q)\), and domination by \(Q\) gives equality.
The positive operator \(VV^*+I-Q\) has full support, enough for an affiliated inverse even without a spectral gap.
The initial projection of \(V\) lies under \(\operatorname{diag}(e_1,e_2)\).
Inside this diagonal module the kernel consists exactly of \((x,-x)\) with \(p x=x\), giving the block \(p/2\) by the isometry \(x\mapsto(x,-x)/\sqrt2\).
C1985 justifies the inverse entries, the changes of coordinates and the Schur reduction.
The two Gram identities also prove necessity for rectangular rational matrices, including rank zero.

For the intersection with \(D_G\) the unique lift \(z=L^{-1}\beta x\) gives an original system of integral rank.
The first expected support \(e_1\) is thus rational on \(B\).
The support identity C158 v2 (7) applies to bounded group-ring rows in the free algebras, with entrywise base expectation in the first HNN algebra.
After selecting the original coordinates, C158 v2 (4) gives the range projection of \(H e_1\) equal to the graph projection because \(y\in U_B\).
This range has rank one, so the criterion on \(B\) gives its rationality without presupposing descent of \(y\).
The first column has entries \(a=(1+y^*y)^{-1}\) and \(ya\).
Right multiplication by \(a^{-1}\) recovers \(y\).

### The embeddings

The projection killing \(K\) is injective on each free list of C414 by reduction of the conjugate words.
For a projection over the trivial subgroup the upper bound \(\min(s,r)-\lambda s\), where \(s\) is the competitor trace and \(r\) the given trace, has its unique maximum at \(s=r\).
Equality also forces the meet to have trace \(r\), so the two projections agree.
This supplies the trivial intersection input of C417 (6).
The free quotient belongs to its graph class and the free edges have integral ranks by (5) there.
C414 with trivial central subgroup supplies the two-generator embedding, torsion-freeness and both word reductions even on the infinite list.

For C561 the two auxiliary free products have integral ranks, the edge remains free after killing the original group, and both incidences have the required filtration equality.
The linear representation argument kills the two commutators because conjugate matrices \(J,J^2\) have centralizers of equal dimension and one centralizer contains the other.
The two exceptional relations then kill the generating pair.
The finite marking of \(E_0\) always permits this step.
In each construction C1985 gives the first vertex criterion and the intersection with the original factor since the free supplement has monoid \(\{0\}\).
C158 v2 gives the regular intersection there.
For trivial \(K\) the intersections are scalar.
For the composite, integer ranks on individual matrices over \(E_0\) suffice for their kernel projections by (1) on \(E_0\), hence C1985 (3) gives \(D_{E_0*\mathbb Z}\cap U_{E_0}=D_{E_0}\).
This justifies both intersections by transitivity.
Closure under all relative inverses when the monoid is a group and necessity from kernel ranks give the two directions for regularity.

### The fixed tests

For (2) the low oracle \(X\) decides each finite list of word problems by finitely many fixed algorithms.
Uniformity over the list uses \(0'\), which handles the emptiness decisions in C414.
The finite lamp and shift tests thus give the upper bound \(0'\) for the union, and C2090 (2) reads the cut of degree \(X'\equiv_T0'\) in the other factor.
The countable construction preserves that degree.
A failure of integrality supplies an individual \(G_i\) by the spectral tests.
C2090 (7) uses only its lamp blocks, shift and solvable factor, all unchanged for \(n\ge i\).
C2093 (10) applies separately at every such stage with the same \(X\) and the same missing residue.
A proposed complement has finite support and would occur at a stage containing the witness, contradicting that exclusion.
Conversely universal integrality implies the zero monoid.
Each rank upstairs differs by an integer from some rank at a finite stage.
C2093 supplies individual computability at that stage without any fractional witness, and the integer can be fixed in the individual algorithm.
No uniform search for a stage or coefficient algorithm follows.

For (3) the countable overgroup of C124 v2 has regular division closure, so its monoid contains all negatives.
The countable embedding therefore gives the required regular \(P\).
Its abelianization is finitely generated and any nonzero such group has a nontrivial finite quotient, excluded by permutation representations.
For the subgroup generated by the paired generators, the third derived subgroup projects onto the perfect \(P\) and trivially onto the solvable factor by its three abelian layers.
It is therefore \(P\times\{1\}\), which suffices for generation of the product.
The cyclic central factor is locally indicable by projecting in turn to the shift, array and center.
JZLA20 Proposition 6.5 with trivial kernel gives integrality and hence regularity there.
C2093 applies to the resulting finitely generated torsion-free \(P\) containing \(H\wr\mathbb Z\).
Failure on a finitely generated support subgroup is already a failure on the first power.
The cyclic specialization then excludes a complement outside a countable set, and universal integrality gives the converse on every product.
For the fixed pair one may choose \(H_*\), then \(P\), then the jump parameter for its word problem, independently of the truth value.

### Sources and limits

I checked the selected decisions and reused the independent coverage of [R1952](Yin_R_A1952_v1.md#finding), [R359](Yin_R_A0359_v1.md#rank-filtrations), [R172 v2](Yin_R_A0172_v2.md#whole-finding) and [R340](Yin_R_A0340_v1.md#whole-finding) for the algebra and cuts.
For the embeddings and tests I checked the scopes of [R356](Yin_R_A0356_v1.md#fixed-word-problem), [R506](Yin_R_A0506_v1.md#finding), [R2057](Yin_R_A2057_v1.md#finding), [R2061](Yin_R_A2061_v1.md#finding) and [R162 v2](Yin_R_A0162_v2.md#one-free-product).
The JZLA20 input is the inspected statement of Proposition 6.5 on pp. 31–32 of arXiv:1810.12135v4.
I found no missing source identification and did not repeat the underlying literature audits.
The marking objection concerns application of C561 beyond its stated scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2095_v1.md#statement) | All of (1)–(3), both intersections and group qualifications, including the counterexample to simultaneous presentation and degree preservation for an arbitrary marking. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2095_v1.md#argument) | Whole argument through (4)–(5), graph recovery, both embeddings, the finite marking issue, the fixed list and both product tests. |
| [Finding](#finding) | [C1985](../../claims/Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur and Gram operations, changes of coordinates, free product monoids, kernel criterion and both uses of the intersection formula. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Incidences, subgroup supports, quotient comparison, graph passage and integral free edge ranks. |
| [Finding](#finding) | [C158 v2](../../claims/Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Omitted-edge and free-factor descent, matrix regularity and (4), (7) for coordinate images and first vertex support. |
| [Finding](#finding) | [C398](../../claims/Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Padded HNN corners, freeness, word splitting and the trace convention in (6). |
| [Finding](#finding) | [C414](../../claims/Yin_C_A0414_v1.md#decision-reviewed-fixed-word-problem) | Countable numbered construction, oracle selection and spectral witnesses, fixed group and both degree bounds. |
| [Finding](#finding) | [C561](../../claims/Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Free edge, vertex ranks, incidences, torsion and representations, finite marking requirement for word tests and presentations. |
| [Finding](#finding) | [C2090](../../claims/Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Universal equivalence, commutator tests, support of the same matrix at successive stages and rank formula. |
| [Finding](#finding) | [C2093](../../claims/Yin_C_A2093_v1.md#decision-reviewed-cyclic-center) | Jump cut, unconditional individual computation, missing opposites with both centers and a fixed power sequence. |
| [Finding](#finding) | [C124 v2](../../claims/Yin_C_A0124_v2.md#decision-reviewed-one-free-product) | Countable torsion-free regular overgroup of the wreath product in (7). |
| [Finding](#finding) | [JZLA20 U001](../literature/JZLA20/Yin_U001.md#atiyah-proof) | Proposition 6.5 over the complex numbers with trivial kernel and locally indicable quotient. |
