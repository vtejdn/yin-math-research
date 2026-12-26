---
author: Yin
---

# Which affiliated elements of one free factor become rational in the free product?

Let \(J,H\) be nontrivial countable groups.
To determine \(D_{J*H}\cap U_J\), only the individual matrix ranks on \(H\) modulo the integers are needed from the second factor.
The test over \(J\) is a finite system with prescribed input and unique output.
The dimension of the extra solutions with input zero must occur modulo the integers as one of those ranks on \(H\).
In particular, for a free cyclic extension the permissible auxiliary dimensions are exactly the integers.

I obtained the result for Yin on 26 December 2026 UTC for [A0003](../tasks/Yin_T_A0003_v3.md#contract) on [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
It uses the support in one factor computed in [C158 v2](Yin_C_A0158_v2.md#one-cut-between-free-subalgebras).
For the opposite inclusion, the two factors can first be moved separately.
This also gives exact comparison at equal dimensions for matrices over the division closure of the whole free product.
It extends the arithmetic tests of [C1980](Yin_C_A1980_v1.md#statement) without requiring a cyclic factor.

## Statement

For a countable discrete group \(B\) use left convolution, group von Neumann algebra \(M_B\), affiliated algebra \(U_B\), and the actual division and star-regular closures \(D_B,R_B\) of \(\mathbb CB\) in \(U_B\).
Call entries in \(D_B\) rational.
Use group trace summed on matrix diagonals, rank \(\operatorname{rk}\) of the range projection, nullity \(\nu\) of the kernel projection, and the relative inverse \(X^\dagger\) between the supports extended by zero.
For \([r]=r+\mathbb Z\), let
\[
           \mathcal S_B=\{[\operatorname{rk}X]:
                   X\text{ a finite matrix over }\mathbb CB\}.
\]
This is the [additive monoid of C1980](Yin_C_A1980_v1.md#the-arithmetic-and-the-finite-rank-test).
Set \(G=J*H\) and \(\mathcal S=\mathcal S_J+\mathcal S_H\).

### The intersection

For an arbitrary \(Y\in M_{l,m}(U_J)\), the following are equivalent.

1. \(Y\) has entries in \(D_G\).
2. There are matrices \(L,d,e\) over \(\mathbb CJ\) such that, on right affiliated columns over \(J\),
   \[
      Lz=dx,\qquad y=ez                                             \tag{1}
   \]
   has a lift \(z\) for every \(x\in U_J^m\) and every lift gives \(y=Yx\), with
   \[
                              [\nu L]\in\mathcal S_H .              \tag{2}
   \]
3. One has \(Y=e L^\dagger d\) for group-ring matrices over \(J\) with \([-\operatorname{rk}L]\in\mathcal S_H\).
   Here no feasibility or uniqueness condition is imposed.
4. The same representation as in part 3 is available with the weaker requirement \([-\operatorname{rk} L]\in\mathcal S\).

In part 2 one may require \(d,e\) to be complex constant matrices and \(\nu L\) to be the actual rank of a group-ring matrix over \(H\).
In particular, as the second factor varies, the intersection is increasing under inclusion of its rank monoids.
One has
\[
 \begin{split}
 D_{J*H}\cap U_J=R_J
    &\ \Longleftrightarrow\ -\mathcal S_J\subseteq\mathcal S,\\
 D_{J*\mathbb Z}\cap U_J=D_J
    &\ \Longleftrightarrow\
    \pi_{\ker L}\text{ rational over }J
       \text{ for every integer-rank matrix }L\text{ over }\mathbb CJ .
 \end{split}                                                        \tag{3}
\]
Thus on \(J\) itself, \(D_J=R_J\) holds precisely when \(\mathcal S_J\) is a subgroup and these integer-rank kernels have rational projections.

### Matrices on the whole group

One has \(\mathcal S_G=\mathcal S\).
For \(A\) over \(D_G\) of rank \(r\),
\[
 \boxed{\quad A^\dagger\text{ rational}
   \quad\Longleftrightarrow\quad\pi_{\ker A}\text{ rational}
   \quad\Longleftrightarrow\quad\operatorname{lp} A\text{ rational}
   \quad\Longleftrightarrow\quad[-r]\in\mathcal S.\quad}              \tag{4}
\]
Consequently \(D_G=R_G\) exactly when \(\mathcal S\) is a subgroup.
In particular it suffices that all ranks in both factors be rational as numbers.

Assume that at least one of the two groups has more than two elements.
For \(A,C\) over \(D_G\) with \(n,l\) columns respectively, there is an \(n\)-by-\(l\) matrix \(V\) over \(D_G\) such that
\[
            \operatorname{rk}(A V\pi_{\ker C})
                       =\min(\operatorname{rk} A,\nu C).            \tag{5}
\]
A common \(V\) works for any finite list of such pairs in the same sizes.
In this assertion the coefficients of \(V\) may require inverses.
The single-copy list, matrix ranks and classification of projective modules in [C1980 (6)–(8)](Yin_C_A1980_v1.md#dimensions-before-and-after-rank-closure) hold on \(G\) with this \(\mathcal S\).

### Changes of the original group

For any countable group \(B\), consider the assertion
\[
  \text{For every }A\text{ over }D_B,\qquad
              [-\operatorname{rk}A]\in\mathcal S_B
                       \ \Longrightarrow\ A^\dagger\text{ rational}. \tag{6}
\]
It is equivalent to the integer-rank kernel condition of (3) for \(B\).
It passes in both directions across finite index and under direct product with a finitely generated virtually abelian group.
It also passes to directed unions of groups satisfying it.

For any finitely generated torsion-free \(B\) satisfying (6), the three equivalent conditions of [C1980 on the finite-rank equation](Yin_C_A1980_v1.md#the-arithmetic-and-the-finite-rank-test) apply with \(\mathcal S_B\).
Thus \(u\in U_B\) belongs to \(D_B\) exactly when some solution of the equation with both fractions has a relation matrix of rational numerical rank.
Complete deletion on such a \(B\) requires exactly that \(\mathcal S_B\) be a subgroup.
No condition here settles (6) or closure of the monoid under negatives for arbitrary torsion-free groups.

## Argument

### Linear operations and rank arithmetic

Use [the pencil and Gram calculations of C131 v2](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations).
Over any countable group each finite rational matrix is \(\alpha L^{-1}\beta\) with \(L\) over the group ring invertible over the affiliated algebra and \(\alpha,\beta\) constant, by working on a finitely generated subgroup and taking block sums.
The border with this Schur complement has rank \(\operatorname{rk}L+\operatorname{rk}(\alpha L^{-1}\beta)\).
Thus rational matrices do not enlarge the monoid.
Square rational matrices invertible over the affiliated algebra have rational inverses, by scalar elimination on the positive Gram matrix, also for affiliated entries as in [C1980](Yin_C_A1980_v1.md#rank-residues-and-relative-inverses).
Images and kernels on affiliated columns are the modules of their projections.

For a group-ring matrix over the free product, [C1330](Yin_C_A1330_v1.md#ranks-under-free-products-and-inversion) gives an equivalent stack
\[
                       T=\binom {T_1}{T_2}
\]
after adjoining an identity summand, with \(T_1,T_2\) over the respective factor group rings.
The equivalence is by invertible row and column operations, and each new variable for a product is uniquely determined by the old inputs.
For width \(a\), a scalar projection \(P\) attaining the minimum in that argument gives
\[
          \operatorname{rk}T
              =a-\operatorname{Tr}P+
                        \operatorname{rk}(T_1P)+\operatorname{rk}(T_2P).       \tag{7}
\]
This proves \(\mathcal S_G=\mathcal S\), since block sums give the reverse inclusion.

For any group and rational matrix \(A\), rationality of either projection in (4) is equivalent to rationality of \(A^\dagger\) by the formula
\[
                  A^\dagger=(A^*A+\pi_{\ker A})^{-1}A^*
\]
and its application to \(A^*\), with the two supports recovered by multiplication.
It implies availability of the negative residue by taking the rank of the kernel projection.
Rationality of the kernel projection is invariant under invertible rational row and column operations.
Indeed for a rational projection \(p\) and an invertible rational matrix \(F\), the projection onto \(FpU^a\) is
\[
             Fp(pF^* Fp+I-p)^{-1}p F^* .
\]
The middle inverse exists by injectivity on \(p\) and the complementary identity, and multiplication gives a selfadjoint operator acting identically on the indicated image with range in it.
Adding or removing an identity block does not affect rationality of the kernel projection either.

### Moving the two ranges apart

Assume one factor has more than two elements.
We first prove that for every rational \(X\) with \(m_0\) rows and every integer \(k\ge0\), some rational \(k\)-by-\(m_0\) matrix \(U_0\) has
\[
                     \operatorname{rk}(U_0 X)
                           =\min(k,\operatorname{rk}X).              \tag{8}
\]
The case \(k=0\) is automatic.

First consider a block sum \(X_0\) of matrices over the individual factor group rings, allowing scalar matrices as well.
There are conjugates of \(J,H\) inside \(G\) generating their free product together with a further infinite cyclic factor.
Indeed choose four reduced words \(p_i\), none a prefix of another, each ending in the factor opposite the one to be conjugated.
One obtains arbitrarily many distinct prefixes of the same length by branching in the larger factor, then extends separately to achieve the required last syllables.
Use one conjugate of each factor and two further conjugates of nontrivial factors.
For a reduced product of nonidentity elements \(p_i g_i p_i^{-1}\) of the conjugate groups, the junction between distinct indices leaves a nonempty reduced word \(p_i^{-1}p_j\).
It retains the first and last syllable types of these two pieces, since cancellation removes just the common prefix and any joining there of two different syllables leaves a nonidentity syllable.
Thus no \(g_i\) is removed.
This proves the free product assertion for the four groups.
The product of one nonidentity element from each of the last two supplies the independent infinite cyclic generator.

Conjugate the respective blocks of \(X_0\) into the first two copies.
This uses invertible row and column transformations over \(\mathbb CG\).
Apply [C1980 (2)](Yin_C_A1980_v1.md#preserving-ranks-with-words) in the indicated subgroup, with the adjoint of the transformed matrix as its \(A\) and a zero matrix on \(k\) coordinates as its \(C\).
Taking adjoints and undoing the transformations proves (8) for \(X_0\).
The inclusion preserves all ranks by right coset decomposition.

Next take the stack \(T\) in (7).
Write \(P^\perp=I-P\), and let \(D_0\) be a scalar isometry onto \(P^\perp\) from \(a-\operatorname{Tr}P\) coordinates.
On the input side of
\[
       B=\operatorname{diag}(I_{a-\operatorname{Tr}P},T_1P,T_2P)
\]
use the corresponding block decomposition.
On its output write
\[
             F(x,y_1,y_2)=T D_0 x+\binom{y_1}{y_2}.
\]
The image of \(T\) is contained in the image of \(F B\), by splitting its inputs according to \(P^\perp,P\).
By (7) the rank of \(B\) equals that of \(T\).
Thus the two images are equal and \(F\) is injective on the image of \(B\).
These inferences use inclusion and equality of dimensions of projection modules, hence faithfulness of the trace.

We need a rational map in the reverse direction, but no rational inverse on these images is required.
Use \(B B^* F^*\).
It takes the image of \(T\) onto that of \(B\).
Indeed \(B^* F^*=(F B)^*\) maps the former onto the initial support module of \(F B\), which is the initial support module of \(B\) by equality of the kernels.
Now \(B\) maps that module onto its image.
Composing with (8) for the block sum \(B\) proves (8) for \(T\).

### Removing the extra coordinates

For finitely many matrices of compatible sizes the rank of an affine pencil in a complex scalar is simultaneously at least its rank at any specified scalar, outside a countable set for each pencil.
Use [C22](Yin_C_A0022_v1.md#simultaneous-generic-rank-and-degeneration) after multiplying each pencil on the left by a common affiliated unit making its two coefficients bounded.
For coefficients \(A_0,A_1\) one may use \((I+A_0A_0^*+A_1A_1^*)^{-1/2}\).
The multiplier is used only to compare ranks.

For any rational \(X\), the bordering and stack reductions above give (8) for \(X\oplus I_d\) for some \(d\), since invertible row operations can be absorbed into the chosen matrix and column operations preserve rank.
Use \(k+d\) output rows.
If \(d>0\), vary the chosen matrix along the line to one with lower right block \(I_d\).
Outside a countable set the product rank remains maximal and the lower right block is invertible.
Write the resulting matrix in blocks as
\(\left(\begin{smallmatrix}U&V\\ W&Z\end{smallmatrix}\right)\), with \(Z\) that block.
Elimination on its product with \(X\oplus I_d\) gives
\[
       d+\operatorname{rk}\big((U-VZ^{-1}W)X\big)
                       =d+\min(k,\operatorname{rk}X).
\]
Since \(Z^{-1}\) is rational, this proves (8) without the extra coordinates.

Apply (8) to \(C^*\oplus A^*\) with \(l\) output rows.
It gives maximum rank \(\min(l,\operatorname{rk}C+\operatorname{rk}A)\) for
\([U C^*,W A^*]\).
Perturb the square block \(U\) on a line to the identity, retaining the rank and making \(U\) invertible as above.
Left multiplication by \(U^{-1}\) and taking adjoints give that maximum for
\[
                   \binom C{A V},\qquad V=(U^{-1}W)^* .
\]
Subtracting the rank of \(C\) gives (5) by projecting the image onto the first block.
For a finite list, add one test at a time by interpolating between a matrix already good for the preceding tests and one good for the new test.
The same generic rank observation applied to the stacks retains all the maxima.

### The arithmetic test

Suppose first that (5) holds.
Given \(A\) in (4) whose negative rank residue occurs, take a group-ring matrix \(B\) of that residue and \(T=A\oplus B\).
Then \(c=\nu T\) is an integer.
Use (5) for \(I_c,T\), taking the empty matrix if \(c=0\).
The resulting rational \(V\) maps \(\ker T\) isomorphically to \(U_G^c\).
By [the Gram identity C1980 (10)](Yin_C_A1980_v1.md#rank-residues-and-relative-inverses),
\[
                T(T^*T+V^*V)^{-1}T^*=\operatorname{lp}T .
\]
This needs only rationality of the rows, since the Gram matrix is an affiliated unit by injectivity of the stack.
Taking the first block proves (4).

The arguments for (6)–(8) of C1980 use (2) there only with rational inputs and need just rational outputs of that construction.
Explicitly, to lower a rational rank by an integer \(j\) use (5) on \(j\) unconstrained inputs to take \(j\) independent columns in the range and subtract their rational Gram projection from the identity on the left.
A kernel of desired dimension \(h\) with \([-h]\in\mathcal S\) is obtained from a matrix of nullity \(h+d\) by using \(d\) rational rows surjective on that kernel, after adjoining zero columns if needed.
For \(h\le\operatorname{rk} A\) inject this kernel into the range of \(A\) by (5).
If the defining matrix is \(C\), the stack of \(C,AV\) has a rational left inverse.
Demanding that \((0,y)^{\mathsf T}\) lie in its image is therefore a rational equation on \(y\).
This gives exactly the desired subkernel.
For projectives the two opposite residues are necessary by the complementary idempotent.
Use (4) on a matrix of the prescribed rank to obtain a rational projection, and (5) between two rational projections of that rank to get a map with those supports.
Its relative inverse is rational by (4).
These are the realizations and isomorphisms of [C1980](Yin_C_A1980_v1.md#fitting-the-desired-dimension), with the same proofs of necessity and the ordered group description.

If both factors have order two, the product of their generators has infinite order and generates an index two subgroup by reduced words.
For an infinite cyclic group the division closure is regular by Fourier transformation, since nonzero Laurent polynomials have a null zero set and the rational functions form a field closed under relative inversion.
By [finite-index transfer](../ledger/Yin_L_A0073_v1.md#ascent-and-descent-of-kernel-projections), \(D_G=R_G\), giving (4) by the necessary implication already proved.
In all cases (4) gives regularity precisely when the monoid is a subgroup, since regularity gives every required negative and conversely relative inversion then preserves the division closure.

### Projecting the graph to one factor

Suppose \(Y\) in the intersection has the realization \(\alpha L_0^{-1}\beta\) over \(G\).
Take the system
\[
                        L_0 v=\beta x,\qquad y=\alpha v .
\]
For each input there is exactly one lift including all coordinates.
Linearize the matrix of this system to a stack \(T\) as in (7), keeping the original variables.
In each split of a product the bottom row solves for the added coordinate, and in the last stack for a sum the second row does the same.
Thus the kernel projection \(p\) of the stack has trace \(m\), and the coordinate image onto \(x,y\) is exactly the graph of \(Y\).
Denote these two coordinate matrices by \(B,O\).

Write \(Q\) for the support of the entrywise scalar trace of \(p\).
For \(i=1,2\), let \(e_i\) be the projection onto the kernel of \(T_i\) inside \(Q\), with the first factor \(J\).
By [C158 v2 (7)](Yin_C_A0158_v2.md#one-cut-between-free-subalgebras) and the two-row identity in that proof,
\[
   e_1=s(E_J(p)),\qquad
   m=\mathrm t(e_1)+\mathrm t(e_2)-\operatorname{Tr}Q
                          =\mathrm t(e_1)-\operatorname{rk}_H(T_2 Q).
                                                                    \tag{9}
\]
Here \(E_J\) is the trace-preserving subgroup expectation and \(s\) denotes support.
This calculation uses the actual expected support, without making a choice among scalar minimizers.

The graph projection has entries in \(M_J\) since \(Y\) is affiliated to it.
Thus taking the least projection over \(M_J\) dominating that graph projection leaves it fixed.
By [C158 v2 (4)](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) this least projection is the range projection of \(\binom BO e_1\).
Over \(J\) its image on affiliated columns is consequently the graph itself.
Indeed the graph of an affiliated matrix is the module of its graph projection, and the subgroup inclusion preserves these projections and relative inverses.

Take \(z\) in the original enlarged width, and use
\[
              L=\begin{pmatrix} I-Q\\ T_1\\ B\end{pmatrix},
      \qquad d=\begin{pmatrix}0\\0\\I_m\end{pmatrix},
      \qquad e=O .
\]
The first two rows impose precisely \(e_1 z=z\).
The last row fixes the input and the output is \(Yx\), with every input possible.
Thus
\[
               \nu_J L=\mathrm t(e_1)-m
                             =\operatorname{rk}_H(T_2 Q) .          \tag{10}
\]
This proves part 2 with equality to an actual rank in the second factor.

For part 2 implying part 3, \(L^\dagger d x\) is a lift since \(d x\) lies in the image of \(L\), and \([\nu L]=[-\operatorname{rk}L]\).
Part 3 implies part 4 by inclusion, and (4) takes part 4 back to part 1.

If \(D_G\cap U_J=R_J\), apply (4) to all group-ring matrices over \(J\) using their relative inverses in \(R_J\).
This gives the first inclusion test in (3).
Conversely, every \(Y\) over \(R_J\) admits a finite graph over \(J\) by [C158 v2](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems).
Keep the input on the right, and use all remaining coordinates as \(z\) in (1), including a copy of the output.
Then \(Y=eL^\dagger d\), so the inclusion test gives part 4.
The opposite containment follows directly from part 3.
For \(H=\mathbb Z\), \(\mathcal S_H=\{0\}\) by scalar minors.
If all integer-rank group-ring matrices on \(J\) have rational kernel projections, part 3 gives the second intersection in (3).
Conversely the intersection equality puts their relative inverses in \(D_J\) by part 3, proving the kernel assertion.
Combining the two intersections with \(H=\mathbb Z\) and the necessary negative residues proves the assertion about \(D_J=R_J\).

### Integer-rank kernels and transfer

For (6) on a general \(B\), necessity of the integer-rank kernel condition follows by using the residue zero.
Conversely take \(A\) as in (6) and adjoin a group-ring matrix \(X\) witnessing the negative residue.
The rational matrix \(A\oplus X\) has integer rank and is equivalent, after adding an identity summand, to an integer-rank group-ring matrix by the Schur realization above.
Thus the kernel condition gives a rational kernel projection of \(A\oplus X\) and hence \(A^\dagger\).
This equivalence includes the trivial group.

Take a finite-index inclusion \(B_0\le B\) of index \(s\).
Under [the coset representation in L73](../ledger/Yin_L_A0073_v1.md#the-finite-index-coefficient-matrices), ranks are multiplied by \(s\), since every diagonal block of the representation of a projection has the same summed trace as the original by translation of the trace vector.
Thus a group-ring matrix of integer rank goes to another one.
A rational kernel projection of this represented matrix gives a rational kernel projection on \(B\) by the intersection formula of L73.
In the other direction the ordinary subgroup inclusion preserves ranks and projections, and \(D_B\cap U_{B_0}=D_{B_0}\) by the same coset formula.

For a direct product with \(\mathbb Z^s\), \(s\ge1\), apply [C132](Yin_C_A0132_v1.md#statement) to each integer-rank group-ring matrix.
Its maximum fiber rank equals the original rank.
At a maximizing fiber the integer test in the first factor gives a rational kernel projection, hence one on the product by C132.
The same result for a constant matrix gives descent.
Passing to finite index now treats every finitely generated virtually abelian factor.
For directed unions every group-ring input belongs to one stage with the same rank and kernel projection, proving ascent.

Finally the [solution argument of C1980](Yin_C_A1980_v1.md#reading-a-finite-rank-solution) uses the group only to put the relative inverse of the relation matrix in the division closure when its negative residue occurs.
Under (6) this holds here as well, including for a rational numerical rank by taking nonnegative multiples.
The full-row-rank solution for each rational element is available by [C131 v4](Yin_C_A0131_v4.md#statement).
This proves the claimed finite-rank criterion.
For complete deletion apply [C131 v1](Yin_C_A0131_v1.md#statement) to identify it with \(D_B=R_B\), equivalent under (6) to availability of all negative residues by the projection and relative inverse formulas.

## Current assessment

[Selected decision](#decision-reviewed-free-factor-residues)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T18:00 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Characterization of the free factor intersection, the two tests (3), arithmetic (4), rational comparison (5) with applications, and transfer and use of (6). |
| argument | [Argument](#argument) | The full proof through (10), including moving ranges independently, removing the stabilization, graph projection to one factor and all permanence assertions. |
| dependency | [C1980](Yin_C_A1980_v1.md#decision-reviewed-free-cyclic-ranks) | Placement over the subgroup with a cyclic factor, Gram recovery, ranks, projective classes and the proof with a finite-rank solution. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Ordinary rational realizations and scalar Gram elimination. |
| dependency | [C1330](Yin_C_A1330_v1.md#decision-reviewed-faithful-algebras) | Equivalence with a two-factor stack after adding identity coordinates, and its minimum formula. |
| dependency | [C22](Yin_C_A0022_v1.md#decision-exposed-coefficients) | Simultaneously maximizing affine ranks on a complex line, after common bounded clearing. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Affiliated graph systems, support under coordinate projection, two-row formula on the scalar expected support and exact one-factor support. |
| dependency | [C132](Yin_C_A0132_v1.md#decision-maximal-fiber) | Maximal rank fiber and both directions of rational kernel recovery for a product with a lattice. |
| dependency | [C131 v4](Yin_C_A0131_v4.md#decision-prescribed-space) | Full row rank witnesses for each rational element on every marking. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Characterization of the unrestricted equation by the regular closure. |
| dependency | [L73](../ledger/Yin_L_A0073_v1.md#the-finite-index-coefficient-matrices) | Coset representation, rational intersection and transfer of kernel projections in both directions. |

### Decision reviewed-free-factor-residues

| Field | Value |
| --- | --- |
| date | 2026-12-26T18:05 |
| status | proved |
| reason | I accept the proof, in particular the equality of the auxiliary nullity with an actual rank on the second factor in (10).
The simultaneous comparison (5) uses rational matrices and the size qualification stated there.
On an arbitrary group the use of (6) remains conditional. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Characterization of the free factor intersection, the two tests (3), arithmetic (4), rational comparison (5) with applications, and transfer and use of (6). |
| argument | [Argument](#argument) | The full proof through (10), including moving ranges independently, removing the stabilization, graph projection to one factor and all permanence assertions. |
| dependency | [C1980](Yin_C_A1980_v1.md#decision-reviewed-free-cyclic-ranks) | Placement over the subgroup with a cyclic factor, Gram recovery, ranks, projective classes and the proof with a finite-rank solution. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Ordinary rational realizations and scalar Gram elimination. |
| dependency | [C1330](Yin_C_A1330_v1.md#decision-reviewed-faithful-algebras) | Equivalence with a two-factor stack after adding identity coordinates, and its minimum formula. |
| dependency | [C22](Yin_C_A0022_v1.md#decision-exposed-coefficients) | Simultaneously maximizing affine ranks on a complex line, after common bounded clearing. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Affiliated graph systems, support under coordinate projection, two-row formula on the scalar expected support and exact one-factor support. |
| dependency | [C132](Yin_C_A0132_v1.md#decision-maximal-fiber) | Maximal rank fiber and both directions of rational kernel recovery for a product with a lattice. |
| dependency | [C131 v4](Yin_C_A0131_v4.md#decision-prescribed-space) | Full row rank witnesses for each rational element on every marking. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Characterization of the unrestricted equation by the regular closure. |
| dependency | [L73](../ledger/Yin_L_A0073_v1.md#the-finite-index-coefficient-matrices) | Coset representation, rational intersection and transfer of kernel projections in both directions. |
| review | [R1952](../audits/reviews/Yin_R_A1952_v1.md#finding) | Independent review of both directions of the intersection formula, rank and module conclusions, exact comparison and all permanence and finite-rank assertions. |
