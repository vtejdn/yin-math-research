---
author: Yin
---

# Keeping the rank residues and recovering precisely the available kernel projections in two generators

Every countable torsion-free group embeds in a two-generator torsion-free group with the same rank residues modulo the integers and no nontrivial finite-dimensional linear representations.
There a matrix kernel projection is rational exactly when the negative rank residue is available.
If universal integrality fails, the fixed test group below has a kernel projection outside its division closure.
A single such group of word problem degree \(0'\) tests universal deletion of the local condition even though every complex group-ring rank on it is individually computable in its word problem.

A delegated researcher obtained the monoid calculation for the HNN construction and the two applications for Yin on 27 December 2026 UTC along [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
I extended it to individual kernel projections, descent of rational entries and the amalgam without linear images.
The universal truth values of [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) remain open.

## Statement

For a countable group \(K\) write \(M_K=\mathcal N(K)\) in the left regular representation, \(U_K=L^0(M_K)\), and let \(D_K,R_K\) be the actual division and star-regular closures of \(\mathbb CK\) there.
Use the group trace summed on matrix diagonals for the rank of the range projection.
For a number \(r\) put \([r]=r+\mathbb Z\) and let \(\mathcal S_K\) be the additive monoid of residues of ranks of finite matrices over \(\mathbb CK\).
Say a matrix is rational on \(K\) if its entries belong to \(D_K\).
Use \(A^\dagger\) for the inverse between the supports extended by zero.

### An embedding preserving the monoid

For any countable torsion-free \(K\) with numbered generators there is an embedding in a two-generator torsion-free \(E\) of the same word problem degree, with
\[
 \boxed{
 \begin{split}
       \mathcal S_E&=\mathcal S_K,\qquad
          R_E\cap U_K=R_K,\qquad
          D_E\cap U_K=D_{K*\mathbb Z}\cap U_K,\\
       A^\dagger\text{ rational on }E
             &\ \Longleftrightarrow\
               \pi_{\ker A}\text{ rational on }E
             \ \Longleftrightarrow\
                       [-\operatorname{rk}A]\in\mathcal S_K
                  \qquad(A\text{ rational on }E).
 \end{split}}                                                       \tag{1}
\]
The word problem degree on the input side uses its given list of generators and on the output side uses the generating pair.
The two intersections with \(D\) are compared inside \(U_K\).
In particular \(D_E=R_E\) exactly when \(\mathcal S_K\) is a group.
One can require that **all** homomorphisms from \(E\) into \(\mathrm{GL}_d(F)\), for every field \(F\) and every positive integer \(d\), be trivial.
For a **finite input marking** of \(K\) one may use [C561](Yin_C_A0561_v1.md#statement) directly and preserve finite or recursive presentability as well.

### Two tests for the universal assertions

Let \(\mathsf A\) mean complex strong Atiyah for all torsion-free discrete groups.
This is equivalent to complete deletion on all finitely generated torsion-free groups by [C2090 (1)](Yin_C_A2090_v1.md#statement).

1. One can choose a **fixed** two-generator torsion-free \(E\) with no nontrivial finite-dimensional linear representations over any field and word problem degree \(0'\), so that
   \[
        \mathsf A\quad\Longleftrightarrow\quad
        D_E=R_E\quad\Longleftrightarrow\quad\mathcal S_E\text{ is a group}.
                                                                        \tag{2}
   \]
   Every complex group-ring matrix rank on it is individually computable in its word problem, unconditionally.
2. Use the fixed sequence of powers of [C2093 (11)–(13)](Yin_C_A2093_v1.md#a-cyclic-center-suffices) for the two-generator solvable groups \(\widehat L_{I_\xi}\), infinite cyclic central extensions of \(\mathbb Z\wr\mathbb Z\).
   Then \(\mathsf A\) is equivalent to the following preservation assertion.
   Whenever \(P\) is two-generator torsion-free with no nontrivial finite-dimensional linear representations over any field and with \(D_P=R_P\), one has
   \[
                         D_{P\times\widehat L_{I_\xi}}
                            = R_{P\times\widehat L_{I_\xi}}
                                  \qquad(0<\xi<1).                     \tag{3}
   \]
   The two factors separately satisfy deletion and their product is two-generator.
   A single fixed choice of both factors will also suffice.

## Argument

### Passing one edge

We use [C1985 (4), (6) and its linear operations](Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic).
Rational matrices have the same possible residues as group-ring matrices by adjoining an invertible block and realizing the given matrix as the Schur complement.
In particular integer group-ring ranks force the division closure to be a division ring by applying this to its nonzero scalars.
For any rational matrix, rationality of the kernel projection and of the relative inverse are equivalent by the Gram formula
\[
              A^\dagger=(A^*A+\pi_{\ker A})^{-1}A^*,\qquad
                       \pi_{\ker A}=I-A^\dagger A ,
\]
using matrix inversion over the division closure for actual affiliated units.
Either condition implies availability of the negative residue by taking the rank of the kernel projection.

Take a countable base group \(B\) for which that necessary condition is sufficient for every rational matrix.
By C1985 this holds for every nontrivial free product.
Let \(G\) be either an HNN extension of \(B\) or an amalgam of \(B\) with a group having integral complex ranks.
Assume the edge group has integral complex ranks, and at every incidence assume equality of filtrations in the rank closures in the sense of [C417](Yin_C_A0417_v1.md#comparing-two-projection-lattices).
Then
\[
 \begin{split}
        &\mathcal S_G=\mathcal S_B,\qquad
        R_G\cap U_B=R_B,\qquad D_G\cap U_B=D_B ,\\
        &[-\operatorname{rk}A]\in\mathcal S_G
                        \ \Longrightarrow\ A^\dagger\text{ rational on }G
                           \qquad(A\text{ rational on }G).            \tag{4}
 \end{split}
\]

Indeed the division closure of the edge group equals its regular closure and is rank closed since distinct scalar entries have distance one.
By [C417 (3) and part 2](Yin_C_A0417_v1.md#conclusions), for each incidence subgroup \(C_i\) in \(G\) and every matrix projection \(p\) over \(R_G\), the support of the subgroup expectation \(\mathbb E_{C_i}(p)\) has entries in \(D_{C_i}\).
The graph assertion of [C158 v2](Yin_C_A0158_v2.md#statement) thus gives the intersection for \(R\).

Take a group-ring matrix \(M\) over \(G\).
Use [the word splitting and the two rows in C398](Yin_C_A0398_v1.md#factoring-a-matrix-across-a-cut).
In the amalgam the two rings are the vertex group rings.
For the HNN extension with letter \(t\), \(t^{-1} C_1 t=C_2\), pad each entry \(x\) of \(M\) into \(x e_{11}\) and use
\[
       M_2(\mathbb CB),\qquad T M_2(\mathbb CC_1)T^*,\qquad
                      T=\operatorname{diag}(1,t^{-1}).
\]
The first contains the matrix units, and the second contains \(t e_{12},t^{-1}e_{21}\).
These are the [two HNN corners](Yin_C_A0398_v1.md#the-two-hnn-corners).
Splitting a product introduces a variable prescribed by its last factor and an equation with identity pivot.
After this splitting, an additive matrix \(Z_1+Z_2\) is replaced by the two rows \(L_1=[Z_1,-I],\ L_2=[Z_2,I]\), which again just adds an identity pivot up to invertible operations.
Thus in ordinary coordinates we have changed the rank by an integer \(c\).
The original kernel is read in its original coordinates, with arbitrary unused inputs at the second HNN position removed.
In particular, padding has not multiplied the original rank by two.

Let \(p\) project onto the kernel of this stack.
Let \(Q\) be the support of its expectation onto the amplification of the edge algebra, using \(\operatorname{diag}(M_{C_1},M_{C_2})\) in the HNN case.
The entries of \(p\) belong to \(R_G\) by matrix regularity.
In the amalgam \(Q\) is over the edge division ring by the preceding support result.
In the HNN case each diagonal block of \(Q\) has entries in the corresponding edge division ring.
Indeed for the coordinate selector \(H_i\) of that corner its support is
\(\operatorname{lp}(H_i s(\mathbb E_{C_i}p))\), since both supports have kernel described by \(s(\mathbb E_{C_i}p)H_i^*\eta=0\).
Here \(s\) denotes support and \(\operatorname{lp}\) range projection.
Consequently \(\mathrm t(Q)\) is integral and \(Q\) is rational on \(B\).
Use the summed trace \(\mathrm t\) throughout.
By [C398 (6)](Yin_C_A0398_v1.md#factoring-a-matrix-across-a-cut),
\[
            \operatorname{rk}M+c=\mathrm t(1-Q)
                       +\operatorname{rk}(L_1Q)+\operatorname{rk}(L_2Q).
                                                                         \tag{5}
\]
The last term is an integer.
In the amalgam the second vertex has integral ranks, and in the HNN case \(L_2Q\) becomes a matrix over \(D_{C_1}\) after removing the unitary copies of \(T\) on the two sides.
In either case \(\operatorname{lp}((L_2Q)^*)\) is rational on \(G\) by elimination over a division ring and, if needed, conjugation back by those same unitary matrices.
The remaining term in (5) comes from a rational matrix over \(B\).
This gives \(\mathcal S_G\subseteq\mathcal S_B\), with the converse by subgroup inclusion.

Suppose now that the negative of the residue of \(\operatorname{rk}M\) is available.
The same is true for \(L_1Q\) on \(B\), so its relative inverse is rational on \(B\) by hypothesis.
It follows that
\[
             e_i=Q-\operatorname{lp}((L_i Q)^*)\qquad (i=1,2)
\]
are rational projections on \(G\), with \(e_1\) rational on \(B\).
Their meet is \(p\) since \(p\le Q\), and their join is \(Q\) by (5) and the dimension formula for the meet.
Put \(V=[e_1,e_2]\).
The projection
\[
        \begin{pmatrix}e_1&0\\0&e_2\end{pmatrix}
                    -V^*(e_1+e_2+1-Q)^{-1}V
\]
is rational on \(G\).
Indeed the inverse exists on the whole module since the support of \(e_1+e_2\) is \(Q\).
The second term is the initial projection of \(V\) by the Gram formula.
The difference projects onto \(\{(x,-x):p x=x\}\), so its first diagonal block is \(p/2\).
Thus \(p\) is rational.
Rationality of the kernel projection survives invertible rational changes of coordinates, addition or removal of identity summands and the zero padding, by [C1985](Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic).
This gives the assertion for \(M\).
For a rational matrix on \(G\) use the Schur realization and the same invariances, since the rank difference is an integer.

To prove the intersection for \(D\), take \(y\in D_G\cap U_B\).
Write \(y=\alpha L^{-1}\beta\) with \(L\) a group-ring matrix invertible over \(U_G\) and \(\alpha,\beta\) constant as in C1985.
The system \(Lz=\beta x,\ v=\alpha z\) over \(G\) has nullity one, with coordinate image \((x,v)=(x,yx)\).
Use its matrix for \(M\).
It has integer rank, so \(e_1\) above is rational on \(B\).
By [C158 v2 (7)](Yin_C_A0158_v2.md#one-cut-between-free-subalgebras) the support of the entrywise expectation of \(p\) onto \(M_B\) is exactly \(e_1\).
The first HNN algebra uses ordinary matrix amplification, so this is also the correct expectation after the padding.
Selecting the original \(x,v\) coordinates by \(H\) and applying [C158 v2 (4)](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) gives
\[
         s\big(\mathbb E_B(\operatorname{lp}(Hp))\big)
                                 = \operatorname{lp}(H e_1).
\]
The graph projection \(\operatorname{lp}(Hp)\) is already over \(M_B\) since \(y\in U_B\).
Its rank is one, so \(H e_1\) has rank one and its range projection is rational on \(B\) by the hypothesis there.
The first column of the graph projection is \((1,y)^{\mathsf T}(1+y^*y)^{-1}\), by the graph isometry or direct multiplication.
The top entry is an affiliated unit.
Dividing the bottom entry by it on the right gives \(y\in D_B\).
This proves (4).

### Applying the two embeddings

For a countable torsion-free group \(K\) with numbered generators \(h_i\), padded with identities if the list is finite, take the [embedding of C414 with trivial central subgroup](Yin_C_A0414_v1.md#the-common-ambient-group).
With \(B=K*F(a,b)\), let \(C_1,C_2\) be generated by the respective lists
\[
 b,\ a^{-i}ba^i\ (i\ge1),\qquad
 a,\ h_i b^{-i}ab^i\ (i\ge1).
\]
Match the first to the second by conjugation \(v\mapsto t^{-1}vt\) in an HNN extension \(E_0\).
Both lists project to free bases of their images in \(F(a,b)\).
The normal form and word tests of C414 give a torsion-free group generated by \(b,t\), with the same word problem degree as the original numbered list.
In fact \(a=t^{-1}bt\) and each \(h_i\) is obtained from its displayed relation.
For the filtration and rank conditions on the edge use [C417, parts 1–3](Yin_C_A0417_v1.md#conclusions).
Killing \(K\) gives \(B\rightarrow F(a,b)\) whose kernel meets each \(C_i\) trivially.
The free quotient belongs to the class in C417 (6).
The trivial subgroup has equality of filtrations in that kernel.
Indeed each scalar matrix projection \(p\) belongs to both lattices.
At \(0<\lambda<1\) the bound \(\mathrm t(p\wedge q)\le\min(\mathrm t(p),\mathrm t(q))\) shows that \(\mathrm t(p\wedge q)-\lambda\mathrm t(q)\) is maximal only when \(\mathrm t(q)=\mathrm t(p)=\mathrm t(p\wedge q)\), hence \(q=p\).
Now C417 (6) gives equality of filtrations for each \(C_i\le B\), and the graph assertion of C417 gives it for \(C_i\le E_0\).
Each free group \(C_i\) has integral ranks by C417 (5) applied to a graph with one trivial vertex and trivial loops.
Hence \(R_{C_i}=D_{C_i}\) is a division ring and is rank closed since distinct scalar entries have rank distance one.
Thus (4) applies to \(E_0\) because \(B\) has the kernel projection criterion by C1985.
By [the intersection assertion of C1985](Yin_C_A1985_v1.md#the-intersection), \(\mathcal S_B=\mathcal S_K\) by the free product rank formula and
\[
                D_B\cap U_K=D_{K*\mathbb Z}\cap U_K ,
\]
since both free supplements have only the zero rank residue.
Also \(R_B\cap U_K=R_K\) by C158 v2.
When \(K\) is trivial these statements follow directly from the scalar field and freeness of \(B\).
This proves (1) for \(E_0\).

For a torsion-free input \(K\) with a finite ordered marking, use instead the construction [C561 (4)](Yin_C_A0561_v1.md#the-two-lists).
It is an amalgam whose first vertex is \(K*P_1*\mathbb Z\) and the second vertex is \(P_1'*\mathbb Z\), with the two auxiliary groups of C561.
By [its verification of the filtrations](Yin_C_A0561_v1.md#the-subgroup-filtrations), the edge is free, the incidences have equality of filtrations, and the second vertex and the free supplement \(P_1*\mathbb Z\) in the first have integral ranks.
Thus (4) applies in exactly the same way, using C1985 and C158 v2 for the first vertex.
This gives (1) for \(V(K)\), and C561 gives the presentation, torsion, representation and word problem assertions.
Finite or recursive presentability can be kept for any such finite marking, since one can adjoin those finitely many marked letters with defining words in a given presentation.
For a general numbered marking of \(K\), even of an abstractly finitely generated group, take \(E=V(E_0)\).
The two monoid equalities compose.
The intersection in (4) for the second construction gives \(R_E\cap U_{E_0}=R_{E_0}\) by the first vertex calculation.
For the division closure we likewise have
\[
                 D_E\cap U_{E_0}=D_{E_0*\mathbb Z}\cap U_{E_0}=D_{E_0},
\]
using the integer-rank kernel criterion on \(E_0\) just proved and [C1985 (3)](Yin_C_A1985_v1.md#the-intersection).
Intersect again with \(U_K\).
Finally if \(\mathcal S_K\) is a group, all rational matrices on \(E\) have rational relative inverses by (1), so \(D_E=R_E\).
Conversely equality gives the negatives by taking kernel projections.
Thus a regular division closure on \(K\) suffices as well.

### A fixed group with individual rank computability

Use the [single low oracle \(X=B_\circ\) and list \(G_i\) in C414](Yin_C_A0414_v1.md#choosing-a-single-low-oracle).
Thus \(X'\equiv_T0'\), the list has word problems uniformly decidable in \(0'\), and each individual \(G_i\) has word problem decidable in \(X\).
Use the chosen representative when the effectively closed class is nonempty and the trivial group with the same marking length otherwise, as in C414.
If complex strong Atiyah fails anywhere then one of the \(G_i\) has nonintegral rank by [the spectral tests of C414](Yin_C_A0414_v1.md#the-spectral-tests).
Use the independent centers of [C2090 (2)](Yin_C_A2090_v1.md#a-family-of-solvable-factors) at the jump parameter of [C2093 (10)](Yin_C_A2093_v1.md#choosing-a-parameter-and-computing-ranks).
Set
\[
       P_n=\prod_{i=1}^n(G_i\wr\mathbb Z),\qquad
       P_\infty=\bigcup_{n\ge1}P_n,\qquad
       K=P_\infty\times L_{I_{\xi_X}},
\]
numbering the list from one and using the direct summand inclusions.
Each finite stage \(P_n\) has word problem decidable in \(X\), using finitely many algorithms, with no uniformity in \(n\) required.
The whole union with its numbered generators has word problem decidable in \(0'\) by the uniform algorithm for \(G_i\) and the explicit shift and finite lamp word tests.
Hence the numbered \(K\) has degree exactly \(0'\) since the commutators in C2090 (2) read the cut of \(\xi_X\), of degree \(X'\equiv_T0'\).
Fix \(E\) of (1) with no nontrivial linear images on this \(K\).

If \(G_i\) has a fractional rank, every \(P_n\) with \(n\ge i\) contains the same \(G_i\wr\mathbb Z\).
The same matrix of C2090 (7) has its opposite excluded by C2093 (10) at all these product stages \(P_n\times L_{I_{\xi_X}}\) with the same \(X\).
Indeed the words can be chosen in the specified \(G_i\wr\mathbb Z\) and the solvable group alone.
Any complementary matrix over \(K\) would already occur at a finite stage, with unchanged rank.
Thus \(\mathcal S_K\), and hence \(\mathcal S_E\), fails to be a group.
Conversely universal integrality implies integrality on this \(E\).
This proves (2).
Every complex group-ring rank on \(E\) is individually computable in its word problem.
Indeed by (1) it differs by an integer from a rank at one finite stage \(P_n\times L_{I_{\xi_X}}\), where the unconditional computation of C2093 applies with \(H=G_1\) and \(P=P_n\).
The finite stage, the rank there and the integer need not be found uniformly from the input.
This conclusion makes no assertion about finite presentation.

### Two factors which separately satisfy deletion

For each finitely generated torsion-free \(H\), embed \(H\wr\mathbb Z\) in a countable torsion-free group with regular division closure by [C124 v2 (7)](Yin_C_A0124_v2.md#the-local-condition-and-a-regular-countable-overgroup).
Applying (1) gives a two-generator torsion-free overgroup \(P\) with \(D_P=R_P\) and no nontrivial finite-dimensional linear representations over any field.
This \(P\) is perfect, since any nonzero finitely generated abelian quotient admits a nontrivial finite quotient.
The two-generator group \(\widehat L_{I_\xi}\) has a division ring as its division closure by local indicability, using [JZLA20, Proposition 6.5](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof) with trivial kernel.
The product \(P\times\widehat L_{I_\xi}\) itself is generated by two elements.
Pair the two respective generating lists and let \(T\) be the subgroup generated by the pairs.
It projects onto both factors.
Its third derived subgroup projects onto \(P\) by perfectness and trivially to the second factor by solvability of derived length at most three.
Thus \(P\times\{1\}\le T\), proving the claim by surjectivity to the second factor.

If some \(H^m\) has a fractional rank, C2093 gives failure of deletion on this product outside a countable set of parameters, even though both factors satisfy deletion.
Thus (3) implies universal integrality, and the converse follows from integrality on the product itself.
One may even start with the fixed \(H_*\) of [C414](Yin_C_A0414_v1.md#two-choices-of-word-problem) and choose \(\xi=\xi_X\) for \(X\) the word problem of the resulting \(P\).
Indeed failure anywhere gives a noninteger rank on that \(H_*\), so the explicit parameter of C2093 forces failure of (3) on this fixed pair.
The regular overgroup is chosen before deciding \(\mathsf A\), without an effectiveness assertion on its construction.

## Current assessment

[Selected decision](#decision-reviewed-numbered-embedding)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T15:08 |
| status | open |
| reason | The full statement with the two input marking regimes specified awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Preservation and recovery (1) with the two intersections, no finite-dimensional linear images, the degree for a numbered list, presentation preservation for a finite input marking, and the universal tests (2)–(3). |
| argument | [Argument](#argument) | The one-edge assertion (4)–(5) including both types of cut and the rational graph, the two embeddings, the fixed test with the low oracle and the direct product with two regular factors. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur and Gram operations, residues and free product intersections, the integer-rank criterion and rationality under invertible operations. |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Equal filtrations at incidences, passage to the two subgroups, expected edge supports, and the quotient and graph assertions. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Regular intersection, supports in the two free algebras and passage to the original coordinate images. |
| dependency | [C398](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Word splitting, HNN amplification and ordinary rank identity (6) on a single cut. |
| dependency | [C414](Yin_C_A0414_v1.md#decision-reviewed-fixed-word-problem) | The numbered HNN construction, the low oracle and uniform list, spectral tests and the fixed two-generator test of integrality. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Amalgam, comparison of filtrations, integral ranks on the supplement and second vertex, word problem, linear representations and presentations. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Universal equivalence, the family of solvable factors and the matrix realized in a fixed subgroup. |
| dependency | [C2093](Yin_C_A2093_v1.md#decision-reviewed-cyclic-center) | Jump parameter and its degree, individual computability at finite stages, and failure when adjoining the cyclic central extension. |
| dependency | [C124 v2](Yin_C_A0124_v2.md#decision-reviewed-one-free-product) | Existence of a countable torsion-free overgroup with regular division closure. |
| dependency | [JZLA20 U001](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof) | Proposition 6.5 with trivial kernel and locally indicable quotient. |

### Decision reviewed-numbered-embedding

| Field | Value |
| --- | --- |
| date | 2026-12-27T15:15 |
| status | proved |
| reason | I accept (1)–(5) after R2066. The degree uses the given numbered marking and the presentation guarantee requires a finite input marking. The fixed tests leave the common truth value open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Preservation and recovery (1) with the two intersections, no finite-dimensional linear images, the degree for a numbered list, presentation preservation for a finite input marking, and the universal tests (2)–(3). |
| argument | [Argument](#argument) | The one-edge assertion (4)–(5) including both types of cut and the rational graph, the two embeddings, the fixed test with the low oracle and the direct product with two regular factors. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur and Gram operations, residues and free product intersections, the integer-rank criterion and rationality under invertible operations. |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Equal filtrations at incidences, passage to the two subgroups, expected edge supports, and the quotient and graph assertions. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Regular intersection, supports in the two free algebras and passage to the original coordinate images. |
| dependency | [C398](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Word splitting, HNN amplification and ordinary rank identity (6) on a single cut. |
| dependency | [C414](Yin_C_A0414_v1.md#decision-reviewed-fixed-word-problem) | The numbered HNN construction, the low oracle and uniform list, spectral tests and the fixed two-generator test of integrality. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Amalgam, comparison of filtrations, integral ranks on the supplement and second vertex, word problem, linear representations and presentations. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Universal equivalence, the family of solvable factors and the matrix realized in a fixed subgroup. |
| dependency | [C2093](Yin_C_A2093_v1.md#decision-reviewed-cyclic-center) | Jump parameter and its degree, individual computability at finite stages, and failure when adjoining the cyclic central extension. |
| dependency | [C124 v2](Yin_C_A0124_v2.md#decision-reviewed-one-free-product) | Existence of a countable torsion-free overgroup with regular division closure. |
| dependency | [JZLA20 U001](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof) | Proposition 6.5 with trivial kernel and locally indicable quotient. |
| review | [R2066](../audits/reviews/Yin_R_A2066_v1.md#finding) | Independent review of the corrected marking scopes, the two intersections, rationality and rank signs on both cuts, and the two universal tests with all direct inputs. |
