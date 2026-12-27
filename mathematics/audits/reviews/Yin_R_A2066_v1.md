---
author: Yin
---

# Rank residues, kernel projections and two fixed tests

## Finding

At 2026-12-27T15:12 UTC I independently reviewed for Yin the [initial decision of Yin_C_A2095_v2](../../claims/Yin_C_A2095_v2.md#decision-initial) dated 2026-12-27T15:08 UTC.
I worked in a separate context and took no part in developing or repairing the proof.
I formed my mathematical judgment from the fixed statement and argument, the two Task contracts and the necessary mathematical inputs before checking the selected decisions and review coverage of the dependencies.
I received no earlier finding on this proposition, development discussion or author defense.

The entire [statement](../../claims/Yin_C_A2095_v2.md#statement) follows from the [argument](../../claims/Yin_C_A2095_v2.md#argument).
The degree in (1) refers to the given marking, and the presentation assertion uses a finite marking.
The tests in (2) and (3) leave the truth values in [A0001](../../tasks/Yin_T_A0001_v1.md#contract) and [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract) open.
In particular failure of rationality of some kernel projection in the fixed test group is conditional on failure of universal integrality.

### One edge

The Schur realization adds the full rank of the invertible block, so passage from group-ring to rational matrices preserves the set of residues.
An integral-rank hypothesis then gives rank one for every nonzero scalar of the division closure, making it a unit in the affiliated algebra and hence in that closure.
This division ring is star-regular and discrete in the scalar rank metric.
Consequently at the edge C417 (3) and its graph assertion give expected supports in the actual edge division ring, including for all kernel projections needed by the graph assertion of C158 v2.
This proves the regular intersection for the countable groups in (4) without assuming rank closedness at the base.

Each splitting equation determines its added variable, and the last two rows give the unique new coordinate \(Z_1x=-Z_2x\) for each \(x\in\ker(Z_1+Z_2)\).
The initial HNN matrix is a permutation of \(M\oplus0\), so the second input copy contributes free coordinates and zero rank.
This is important for residues since division by two would lose information.
With \(t^{-1}C_1t=C_2\), the conjugate of \(M_2(M_{C_1})\) by \(\operatorname{diag}(1,t^{-1})\) is free from \(M_2(M_B)\) over the indicated diagonal edge algebra by C398.
For a corner selector \(H_i\), write \(a=\mathbb E_{C_i}(p)\).
The kernel of \(H_i a H_i^*\) is the kernel of \(s(a)H_i^*\) by positivity, so the corner support is \(\operatorname{lp}(H_i s(a))\).
Matrix regularity places it over the appropriate edge division ring.
The two diagonal blocks have integral summed trace and undoing the conjugation puts both over the first copy.
In the amalgam there is one block and it lies in both vertex division closures.
Thus in either case \(L_2Q\), up to the specified units, is over a division ring with integral ranks and its initial projection is rational.
The first row restricted by \(Q\) is rational on the base.
C398 (6) now identifies \([\operatorname{rk}M]\) with \([\operatorname{rk}(L_1Q)]\) in the summed trace convention.
The opposite inclusion of monoids follows by replication on right cosets.

If the negative residue occurs, the base hypothesis gives the rational initial projection for \(L_1Q\).
Writing \(r_i=\operatorname{rk}(L_iQ)\), (5) gives \(\mathrm t(p)=\mathrm t(Q)-r_1-r_2\).
Each \(e_i\) has trace \(\mathrm t(Q)-r_i\) and their meet is \(p\) since \(p\le Q\).
Their join is contained in \(Q\) with the same trace, hence equals \(Q\).
For \(V=[e_1,e_2]\) the operator \(VV^*+1-Q\) has zero kernel, which suffices for its affiliated inverse even if the sum of the two Hilbert ranges is not closed.
Its rational inverse gives the initial projection of \(V\) in the displayed formula of the claim.
Inside \(\operatorname{diag}(e_1,e_2)\) the complementary kernel has projection
\[
               \frac12\begin{pmatrix}p&-p\\-p&p\end{pmatrix}.
\]
This recovers \(p\), also for zero common kernel.
An invertible column change transports a rational projection by the Gram formula of C1985, and identity summands and the free zero block have rational kernel projections.
Undoing the reductions therefore works for a rectangular rational matrix as well.
The converse takes the rank of the rational kernel projection, and inversion of \(A^*A+\pi_{\ker A}\) gives the equivalence with relative inversion.

For the division intersection the original system has a unique lift for each affiliated \(x\), hence nullity one and integer rank.
The extra free HNN coordinates never change the projection of the solution module onto \(x,v\).
By C158 v2 (7) the first vertex support is exactly \(e_1\), and (4) there gives \(\operatorname{lp}(H e_1)\) as the least base projection dominating the graph projection.
Since \(y\in U_B\), the graph projection is already over \(M_B\) and equals that least projection.
Its module is isomorphic to \(U_B\) by the first coordinate, so \(H e_1\) has rank one.
The base criterion applied to this rational matrix gives its rational range projection.
Its first column has entries \(a=(1+y^*y)^{-1}\) and \(ya\), with \(a\) an affiliated unit even for unbounded \(y\).
Right division recovers \(y\) in \(D_B\), and the reverse inclusion follows by subgroup inclusion.

### Markings and composition

After killing \(K\) the two lists in C414 reduce to free conjugate lists with the letters interchanged.
The prefix exponent at each run determines its index, and comparison with the lifted word uses just the given word problem of \(K\).
Conversely \(a=t^{-1}bt\) and \(h_i=t^{-1}(a^{-i}ba^i)t b^{-i}a^{-1}b^i\) give computable words even for a redundant infinite list.
The tree argument preserves torsion-freeness.
The normal kernel of the free quotient meets either incidence trivially.
For a scalar projection the meet bound at \(0<\lambda<1\) forces a maximizing projection to have both the same trace and full intersection, hence to be that projection.
This checks C417 (6) in the kernel, and the graph formula with trivial edges gives integral ranks for both free subgroups.

For the C561 amalgam the two columns stay free after killing \(K\), and the cyclic graphs give the required integral ranks on the free supplement and second vertex.
The two commutators killed in every finite-dimensional linear representation force the images of both displayed generators to be trivial by the third and fourth edge relations.
The finite marking allows the word tests and the presentation substitutions in C561.
For a recursive presentation one can adjoin the finitely many marked letters with defining words and enumerate the consequences in those letters alone, obtaining exactly their relators.
For a finite presentation one can also express the original finite generating set in the marking and eliminate it by finite substitutions.
These arguments impose no effectiveness condition on converting an arbitrary infinite numbered marking into a finite one.

In each construction the base is a free product with a nontrivial supplement of residue monoid \(\{0\}\).
C1985 thus gives the base criterion and the same division intersection with \(U_K\) as for the cyclic supplement, while C158 v2 gives the regular intersection.
For trivial \(K\) the intersections are scalar and the bases themselves have integral ranks.
For general numbered input the second application to \(E_0\) introduces \(D_{E_0*\mathbb Z}\cap U_{E_0}\).
The first application has already given all integer-rank kernels on \(E_0\), so C1985 (3) identifies this intersection with \(D_{E_0}\).
Restricting to \(U_K\) proves (1).
Closure under relative inversion is now equivalent to availability of all negative residues, which also follows from regularity on \(K\) if assumed there.

### The fixed tests

The finite stages \(P_n\) are finitely generated and torsion-free by their shift and lamp descriptions.
Each uses only finitely many \(X\)-algorithms, with the empty classes represented by trivial groups.
Uniformly over the list the emptiness test can use \(0'\), so the numbered union has the required upper bound.
The independent central commutators recover the lower cut of \(\xi_X\), of degree \(X'\equiv_T0'\), giving the matching lower bound for \(K\).
Failure of universal integrality gives one \(G_i\) by the spectral tests of C414.
The lamp block, shift and central words of C2090 (7) can all be fixed inside \((G_i\wr\mathbb Z)\times L_{I_{\xi_X}}\).
Thus C2093 (10) excludes the opposite of the very same rank at every stage \(n\ge i\) using the same \(X\).
Any proposed complement over the union uses finitely many group elements and would persist at one such stage.
Conversely universal integrality gives the zero monoid on \(E\).
For individual computation choose a representative rank for the residue in \(K\), a finite stage containing its support and the integer difference from the given rank on \(E\).
C2093 applies there with \(H=G_1\), including the trivial marking case, independently of any failure of integrality.
These finitely many choices may depend on the input matrix, so this gives no uniform extraction procedure.

C124 v2 (7) gives a countable torsion-free overgroup of \(H\wr\mathbb Z\) with regular division closure by a union of stages.
Applying (1) yields the required \(P\).
For any \(P\) in (3) a nonzero abelianization would have a nontrivial finite quotient by finite generation, giving a forbidden representation by permutation matrices.
Let \(T\) be the subgroup generated by paired generators.
Surjectivity of both coordinate maps implies that \(T^{(3)}\) projects onto \(P^{(3)}=P\) and trivially onto the solvable factor, whose three successive abelian layers are the shift, array and center.
This puts \(P\times\{1\}\) in that subgroup, and projection to the second factor gives the whole product.
The second factor is locally indicable by taking the first nonzero image in these layers, so it separately has integral ranks and regular division closure.
For a fractional witness C2093 excludes the opposite outside a countable set for this \(P\), forcing failure of (3).
For the single pair, C414 fixes \(H_*\) before the truth value is known, and the overgroup can likewise be fixed without an effective construction.
Taking \(X=B_P\) gives the exclusion at the single parameter \(\xi_X\) if integrality fails anywhere.
Universal integrality gives regularity on every such torsion-free product in the other direction.

### Source coverage

The selected decisions in the bindings below have independent findings covering the interfaces used here.
I checked those scopes and the relevant mathematical arguments, relying on the existing reviews for unchanged supporting results.
I also checked [Jaikin-Zapirain and López-Álvarez, arXiv v4, pp. 31–32](../../literature/pdf/JZLA20--arxiv-v4.pdf#page=31) against the cited source unit.
I accept Proposition 6.5 with coefficient field \(\mathbb C\), trivial torsion-free normal subgroup of integral ranks and locally indicable quotient \(\widehat L_{I_\xi}\).
I checked its applicability without independently auditing the original proof.
I found no missing source or unresolved mathematical premise at this scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2095_v2.md#statement) | All of (1)–(3), both marking regimes, the individual computation assertion and the single pair. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2095_v2.md#argument) | Whole proof including (4)–(5), HNN padding, graph descent, both embeddings and the two universal tests. |
| [Finding](#finding) | [C1985](../../claims/Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur and Gram operations, free product residues and kernel criterion, intersections and the integer-rank test. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Expected supports in rank closures, passage through graphs and quotients and integrality with trivial vertices and edges. |
| [Finding](#finding) | [C158 v2](../../claims/Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Regular intersections, matrix regularity, the two expected vertex supports and their coordinate images. |
| [Finding](#finding) | [C398](../../claims/Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Word splitting, two free algebras, the diagonal HNN corners and rank identity (6) in ordinary coordinates. |
| [Finding](#finding) | [C414](../../claims/Yin_C_A0414_v1.md#decision-reviewed-fixed-word-problem) | Countable embedding and both degree bounds, low choice and uniform list, spectral tests and fixed group. |
| [Finding](#finding) | [C561](../../claims/Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Finite marking construction, integral ranks and filtrations, generation, linear images, torsion, word tests and presentations. |
| [Finding](#finding) | [C2090](../../claims/Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Universal equivalence, deletion and regularity, central commutators and support of the same matrix in (7). |
| [Finding](#finding) | [C2093](../../claims/Yin_C_A2093_v1.md#decision-reviewed-cyclic-center) | Jump cut, unconditional degree and individual ranks, exclusion at each finite stage, cyclic powers and both product exclusions. |
| [Finding](#finding) | [C124 v2](../../claims/Yin_C_A0124_v2.md#decision-reviewed-one-free-product) | Countable torsion-free regular overgroup obtained from (7). |
| [Finding](#finding) | [JZLA20 U001](../literature/JZLA20/Yin_U001.md#atiyah-proof) | Proposition 6.5 for the trivial kernel with locally indicable quotient over the complex numbers. |
