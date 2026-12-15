---
author: Yin
---

# A Sylow norm test for all modular matrix ranks of a finite group

The [finite subgroup argument in C651](Yin_C_A0651_v1.md#from-cyclic-idempotents-to-all-finite-groups) determines the values on idempotents.
The [deformation in C660](Yin_C_A0660_v1.md#statement) leaves those values fixed and moves the ranks of nilpotents.
For [S40](../strategies/Yin_S_A0040.md#current-question) on 15 December 2026 UTC, I looked for the information still needed to treat arbitrary matrices on finite subgroups.
The estimate below uses only one additional value per Sylow subgroup and is uniform in the matrix sizes.
It applies to abstract Sylvester ranks even when no realizing representation over a field is given.

## Statement

Let \(B\) be a finite group of order \(b\), let \(k=\overline{\mathbb F}_p\) and let \(P\) be a Sylow \(p\)-subgroup of \(B\).
Use the [Sylvester rank axioms of C650](Yin_C_A0650_v1.md#statement).
For any Sylvester matrix rank \(r\) on \(A=kB\) write
\[
  N_P=\sum_{g\in P}g,\qquad
  \epsilon=1-|P|r(N_P),\qquad
  \eta=\max_{C,\chi}\big|\,|C|r(e_\chi)-1\,\big|,
  \qquad e_\chi=\frac1{|C|}\sum_{x\in C}\chi(x)^{-1}x .
\]
Here \(C\) runs through the cyclic subgroups of order prime to \(p\) and \(\chi:C\to k^\times\) through all their characters.
Let \(r_B(X)\) be the \(k\)-rank of left multiplication by \(X\) on columns divided by \(b\).
Then \(0\le\epsilon\le1\) and every \(m\times n\) matrix over \(A\) satisfies
\[
     |r(X)-r_B(X)|
         \le b m \big(\eta+(b^2+b)\epsilon\big).                         \tag{1}
\]
In particular \(r=r_B\) on all matrices if and only if \(\epsilon=\eta=0\).
When \(B=P\), even over an arbitrary field of characteristic \(p\), one has the sharper bounds
\[
                    (1-\epsilon)r_P(X)\le r(X)\le r_P(X).                \tag{2}
\]
The lower factor in (2) is attained at \(N_P\).

Consequently, for a consistent symmetric family of ranks on all \(k[Q^a]\) multiplicative on external products, agreement with normalized regular rank on every matrix over every finite subgroup of every power is equivalent to the following tests on **one copy** of \(Q\).
Test the cyclic idempotents above and require
\[
           r_1(N_U)=1/|U|\qquad\text{for every finite }p\text{-subgroup }U\le Q.
                                                                          \tag{3}
\]
For the quotient and family of [C651](Yin_C_A0651_v1.md#statement), only (3) remains to be checked.
No assertion is made that stable finiteness forces (3) for that family.

## Argument

### Two bounds over the Sylow subgroup

First restrict \(r\) to \(kP\).
The augmentation ideal \(J\) of \(kP\) is nilpotent by [the elementary induction of C660](Yin_C_A0660_v1.md#filtered-regular-matrices).
Take a basis adapted to the powers of \(J\), in order of decreasing weight, so all left group multiplications \(L_g\) are upper triangular with diagonal entries one.
Replace \(g\) by \(L_g\otimes g\) in \(X\).
The resulting block matrix, after permutations, has \(|P|\) diagonal copies of \(X\) and is block upper triangular with rectangular diagonal blocks.
On the other hand \(L_g\otimes g\) is conjugate simultaneously to \(L_g\otimes 1\) over \(kP\).
Indeed in the group basis the map \(h\otimes u\mapsto h\otimes hu\) intertwines the action on the first factor with the diagonal action and is right \(kP\)-linear on the second factor.
On scalar matrices the rank is ordinary rank by Gaussian elimination.
The transformed matrix thus has rank \(|P|r_P(X)\) and the upper bound follows.
As the regular image of left multiplication by \(N_P\) is its one-dimensional span, this also proves \(\epsilon\ge0\).

For the lower bound write \(V\subset(kP)^m\) for the right module spanned by the columns of \(X\).
Set \(d=\dim_k V\).
Choose a basis \(v_1,\ldots,v_d\) respecting the filtration \(VJ^i\), with deeper layers first.
For \(g\in P\), the difference \(v_i g-v_i\) lies in the span of the preceding vectors.
This span is a submodule.
Choose a scalar linear functional \(\lambda_i\) on \((kP)^m\) vanishing on that span with \(\lambda_i(v_i)=1\).
The row map
\[
             F_i(v)=\sum_{g\in P}\lambda_i(vg^{-1})g
\]
is right \(kP\)-linear by changing variables.
It kills the earlier columns and sends \(v_i\) to \(N_P\).
Appending the row \(F_i\) applied to the first \(i\) columns leaves their rank unchanged by the product inequality and projection back to the original rows.
The triangular axiom gives an increment of at least \(r(N_P)\) over the first \(i-1\) columns.
The resulting \(d\)-column matrix and \(X\) factor through each other by equality of their column modules.
Hence \(r(X)\ge d r(N_P)\), proving (2).
For the trivial group this also gives both equalities directly.

### A bound for the defect of additivity

For a finite right \(A\)-module \(M\), with finite meaning finite dimensional over \(k\), put
\[
               D(M)=l-r(X)\qquad
          \text{if }A^n\xrightarrow{X} A^l \longrightarrow M\longrightarrow0
          \text{ is exact}.
\]
All such modules have finite presentations since \(A\) is finite dimensional.
We include the relevant [matrix and module rank argument of Malcolmson](../literature/pdf/JL20--arxiv-v1.pdf#page=4), here using columns and right modules.

For fixed free generators the relations yield the same rank for any generating matrix of the kernel since two such matrices factor through each other.
Adding a new generator with its expression in the old ones adds an identity block to the relations after invertible row operations.
Two generating lists can both be enlarged in this way to their union with repetitions.
This proves independence of the presentation, and direct sums give additivity on direct sums.
For a short exact sequence \(0\to L\to M\to T\to0\) one has
\[
                    0\le D(L)+D(T)-D(M).
\]
Use generators of \(L\) and lifts of generators of \(T\).
The relations for \(T\) lift to relations using those generators of \(L\), and these together with the relations for \(L\) generate the kernel by first projecting to \(T\).
Their matrix is upper triangular in blocks, giving the inequality.
On an idempotent \(e\), \(D(eA)=r(e)\), since \(eA\) has relation \(1-e\) and \(r(e)+r(1-e)=1\).
The last identity follows by conjugating \(\operatorname{diag}(1,0)\) by the involution with diagonal \(e\) and off-diagonal \(1-e\).

Write \(D_P\) for the same construction over \(kP\) with the restricted rank.
Present any finite right \(kP\)-module \(W\) using a \(k\)-basis as generators.
By (2) and the ordinary dimension of the cokernel,
\[
       0\le D_P(W)-\dim_k W/|P|\le \epsilon\,\dim_k W .                \tag{4}
\]
The dimension \(D(W\otimes_{kP} A)\) equals \(D_P(W)\) by inducing a presentation.
Restriction followed by induction preserves exactness since \(A\) is free over \(kP\).
On \(M\) the resulting functor has a natural multiplication map onto \(M\), with right \(A\)-linear section
\[
                  v\longmapsto
           \frac1{[B:P]}\sum_{x\in P\backslash B} vx^{-1}\otimes x .    \tag{5}
\]
The index is invertible in \(k\).
The terms do not depend on representatives by tensor balancing, and multiplying on the right permutes the cosets.
Naturality makes our original short exact sequence a direct summand of the induced sequence.
The complementary sequence is exact by the direct sum decomposition.
Its defect is nonnegative, so the original defect is bounded by the defect of the whole induced sequence.
By (4) and additivity of scalar dimension this gives
\[
               0\le D(L)+D(T)-D(M)\le \epsilon\,\dim_k M .             \tag{6}
\]

### Controlling the additive part by cyclic tests

For a finite right \(A\)-module \(M\), let \(D_0(M)\) be the sum of \(D\) on its simple composition factors with multiplicities.
The proof below also explains why these multiplicities are determined by the character.
Let \(I\) be the kernel of the action of \(A\) on the direct sum of the different simple right modules.
By [the matrix algebra argument in C651](Yin_C_A0651_v1.md#from-cyclic-idempotents-to-all-finite-groups), applied to the opposite algebra via \(g\mapsto g^{-1}\), \(A/I\) is a product of full matrix algebras and \(I^b=0\).
Indeed \(I\) lowers a composition series of the regular module of length at most \(b\).
The layers of \(MI^j\) are semisimple since they are modules over that product.
For a matrix algebra this follows by decomposing with its diagonal matrix units and transporting a basis at the first one to all the others.
Applying (6) to the successive layers and using direct sums within them gives
\[
                       0\le D_0(M)-D(M)\le b\epsilon\,\dim_k M .       \tag{7}
\]

Here is the cyclic induction identity we need.
For every \(x\) of order prime to \(p\) in \(B\), called \(p\)-regular, let \(\Phi_M(x)\) be the sum of the complex lifts of the eigenvalues of right multiplication by \(x\) on \(M\).
Fix a single isomorphism from the roots in \(k\) of order dividing the prime-to-\(p\) part of \(b\) to the corresponding complex roots.
These groups are cyclic of that order by the root count for polynomials over a field.
Indeed in a finite abelian group one can realize the exponent as an element order by multiplying elements of maximal order in the separate primary parts, and the number of roots is at most that exponent.
Write \(\widetilde\chi\) for the corresponding complex character.
This choice gives additivity of \(\Phi\) in short exact sequences by triangular matrices and \(|\Phi_M(x)|\le\dim_k M\).

The functions \(\Phi_{S_i}\) for the different simple right modules \(S_i\) are linearly independent over \(\mathbb C\).
In fact the numbers \(\dim_k S_i e_\chi\) are obtained by Fourier inversion of these functions on \(C\).
The integer matrix of these numbers, with rows indexed by the simple modules, has full row rank by the [cyclic spanning argument in C651](Yin_C_A0651_v1.md#from-cyclic-idempotents-to-all-finite-groups) for the opposite algebra.
Explicitly, the trace vectors of the actions of group elements span over \(k\) by the full matrix algebra quotient.
Removing the commuting \(p\)-part of each group element does not change these traces since the difference in the two actions is nilpotent.
The remaining elements expand into the cyclic idempotents, whose traces are the reductions of the indicated integers.
Thus a full minor survives modulo \(p\), proving independence also over \(\mathbb C\).
It follows that each composition series gives the same multiplicities and that any linear identity among the functions of modules carries over to \(D_0\).

For \(C=\langle x\rangle\) with \(x\) \(p\)-regular, write \(E_\chi=e_\chi A\).
Representatives of \(C\backslash B\) give the basis \(e_\chi h\) of \(E_\chi\).
For \(p\)-regular \(y\),
\[
            \Phi_{E_\chi}(y)=\frac{1}{|C|}
               \sum_{\substack{h\in B\\ hyh^{-1}\in C}}
                             \widetilde\chi(hyh^{-1}) .
\]
Indeed a cycle of length greater than one in the action of \(y\) on the cosets contributes zero.
The length divides the order of \(y\), and the lifted eigenvalues in such a cycle form a multiple of all roots of unity of that length.
The fixed cosets give the displayed terms.
Thus \(\sum_\chi\widetilde\chi(x)^{-1}\Phi_{E_\chi}(y)\) counts the \(h\) with \(hyh^{-1}=x\), by orthogonality on \(C\).
Summing over \(x\) with coefficient \(\Phi_M(x)/b\) gives \(\Phi_M(y)\).
Consequently
\[
             D_0(M)=\frac{1}{b}\sum_{x\ p\text{-regular}}\Phi_M(x)
                  \sum_{\chi\in\widehat{\langle x\rangle}}
                         \widetilde\chi(x)^{-1} D_0(E_\chi).           \tag{8}
\]
The same identity holds for \(\dim_k M/b\), by evaluation of the character identity at the identity element followed by division by \(b\).

Now \(\dim_k E_\chi=b/|C|\), so by (7)
\[
                 \left|D_0(E_\chi)-\frac1{|C|}\right|\le
                        (\eta+b^2\epsilon)/|C| .
\]
Each inner sum in (8) has \(|C|\) terms and there are at most \(b\) elements in the outer sum.
This gives
\[
          |D_0(M)-\dim_k M/b|\le \dim_k M\,(\eta+b^2\epsilon) .
\]
Together with (7) for the cokernel of \(X\), of scalar dimension at most \(bm\), this proves (1).
The converse follows from the regular dimensions of \(E_\chi\) and \(N_P A\), respectively \(b/|C|\) and \(b/|P|\), the latter by sums on disjoint cosets.

### Simultaneous tests on all powers

Let \(B\le Q^a\) be finite, and let \(B_i\) be its images in the factors.
It suffices to obtain the regular rank on the product of the \(B_i\), since restriction to \(B\) preserves the normalized value by the decomposition on right cosets.
Choose a [Sylow subgroup](../literature/pdf/Rob96.pdf#page=56) \(P_i\) in each \(B_i\).
Their product is a Sylow subgroup of the product group.
Its norm element is the external product of the \(N_{P_i}\).
Condition (3) and multiplicativity give the desired value.

For a cyclic subgroup \(C\) of order prime to \(p\) in the product, its projections land in cyclic groups \(C_i\).
Expand the element \(e_\chi\) as a sum of the mutually orthogonal external products of idempotents \(e_{\chi_i}\) for which the product character restricts to \(\chi\).
This follows by expanding the elements of \(C\) and summing over \(C\).
Additivity on orthogonal idempotents follows by identifying their image sum with the direct sum and using \(D(eA)=r(e)\).
By multiplicativity every term has value \(\prod_i |C_i|^{-1}\), just as for regular rank on the product.
Hence all cyclic tests hold.
The estimate with zero errors proves the assertion, including when some of the groups are trivial.
Necessity follows on the corresponding finite subgroups of \(Q\).

For example (2) and the upper regular bound imply that for a cyclic \(P\) of order \(q=p^s>1\) a generator \(x\) with \(r(x-1)=1-1/q\) already gives the norm test.
Indeed \(N_P=(x-1)^{q-1}\).
For square matrices of size one the inequality \(r(UV)\ge r(U)+r(V)-1\) follows by triangular comparison on
\(\left(\begin{smallmatrix}V&1\\0&U\end{smallmatrix}\right)\), which reduces by invertible operations to \(\operatorname{diag}(1,-UV)\).
It gives \(r(N_P)\ge1/q\).
For an arbitrary finite \(p\)-subgroup, mere positivity of the norm rank can fall short even under all the split substitutions of C660.

### Inputs and scope

The search for a test on 15 December 2026 UTC compared the existing projective argument, the matrix and module correspondence in [Jaikin-Zapirain and López-Álvarez, Proposition 1.3, pp. 4–5](../literature/pdf/JL20--arxiv-v1.pdf#page=4), and finite group methods in Webb's February 2016 manuscript.
For (2) compare [Proposition 6.3.3, p. 92](../literature/pdf/Web16--author.pdf#page=99).
For (5) compare [Propositions 11.3.4–5, pp. 198–200](../literature/pdf/Web16--author.pdf#page=205) on relative projectivity.
For (7) compare [Proposition 6.3.8, p. 94](../literature/pdf/Web16--author.pdf#page=101).
The character part of (8) uses the principle of [Artin induction, Exercise 18, pp. 71–72](../literature/pdf/Web16--author.pdf#page=78) on the \(p\)-regular elements.
Compare also [Theorem 10.2.2, pp. 176–177](../literature/pdf/Web16--author.pdf#page=183) on the Brauer character basis.
The proofs of the estimates above include the required algebra with the right module conventions.
Public searches on modular group algebras, Sylow restriction, Sylvester ranks and cyclic induction were used to check the scope of the comparison.
They give no priority conclusion.

## Current assessment

[Selected decision](#decision-reviewed-sylow-norm)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T17:40 |
| status | open |
| reason | The sum on a Sylow subgroup controls the defect in dimension additivity and the cyclic character tests control the additive part. The bounds and product application await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The quantitative bounds (1) and (2), and the tests on one copy in (3). |
| argument | [Argument](#argument) | Column filtration, induction, the defect estimate, cyclic induction and restriction from finite products. |
| dependency | [C651](Yin_C_A0651_v1.md#from-cyclic-idempotents-to-all-finite-groups) | Full matrix algebra quotient, nilpotent ideal and spanning of the integer rank vectors for the opposite algebra. |
| dependency | [C660](Yin_C_A0660_v1.md#filtered-regular-matrices) | Nilpotence of the augmentation ideal for a finite p-group. |
| dependency | [Robinson, 1.6.16](../literature/pdf/Rob96.pdf#page=56) | Existence of Sylow subgroups. |
| support | [C660, (4)](Yin_C_A0660_v1.md#statement) | Faithfulness by itself does not give the required value. |
| support | [Jaikin-Zapirain and López-Álvarez, Proposition 1.3](../literature/pdf/JL20--arxiv-v1.pdf#page=4) | Malcolmson correspondence of matrix and module ranks. |
| support | [Webb, Proposition 6.3.3](../literature/pdf/Web16--author.pdf#page=99) | Augmentation ideal and radical for p-groups. |
| support | [Webb, Propositions 11.3.4–5](../literature/pdf/Web16--author.pdf#page=205) | Relative projectivity for index invertible in the field. |
| support | [Webb, Proposition 6.3.8](../literature/pdf/Web16--author.pdf#page=101) | Semisimple layers of the radical series. |
| support | [Webb, Exercise 18](../literature/pdf/Web16--author.pdf#page=78) | Artin induction on cyclic subgroups. |
| support | [Webb, Theorem 10.2.2](../literature/pdf/Web16--author.pdf#page=183) | Comparison with the basis of Brauer characters. |

### Decision reviewed-sylow-norm

| Field | Value |
| --- | --- |
| date | 2026-12-15T17:52 |
| status | proved |
| reason | The independent review verifies the quantitative comparison per row, all power tests and the restriction to one copy. Positive norm rank below the required value is possible on nontrivial p-groups. This does not decide the choice of family in C651. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The quantitative bounds (1) and (2), and the tests on one copy in (3). |
| argument | [Argument](#argument) | Column filtration, induction, the defect estimate, cyclic induction and restriction from finite products. |
| dependency | [C651](Yin_C_A0651_v1.md#from-cyclic-idempotents-to-all-finite-groups) | Full matrix algebra quotient, nilpotent ideal and spanning of the integer rank vectors for the opposite algebra. |
| dependency | [C660](Yin_C_A0660_v1.md#filtered-regular-matrices) | Nilpotence of the augmentation ideal for a finite p-group. |
| dependency | [Robinson, 1.6.16](../literature/pdf/Rob96.pdf#page=56) | Existence of Sylow subgroups. |
| support | [C660, (4)](Yin_C_A0660_v1.md#statement) | Faithfulness by itself does not give the required value. |
| support | [Jaikin-Zapirain and López-Álvarez, Proposition 1.3](../literature/pdf/JL20--arxiv-v1.pdf#page=4) | Malcolmson correspondence of matrix and module ranks. |
| support | [Webb, Proposition 6.3.3](../literature/pdf/Web16--author.pdf#page=99) | Augmentation ideal and radical for p-groups. |
| support | [Webb, Propositions 11.3.4–5](../literature/pdf/Web16--author.pdf#page=205) | Relative projectivity for index invertible in the field. |
| support | [Webb, Proposition 6.3.8](../literature/pdf/Web16--author.pdf#page=101) | Semisimple layers of the radical series. |
| support | [Webb, Exercise 18](../literature/pdf/Web16--author.pdf#page=78) | Artin induction on cyclic subgroups. |
| support | [Webb, Theorem 10.2.2](../literature/pdf/Web16--author.pdf#page=183) | Comparison with the basis of Brauer characters. |
| support | [Webb, Chapter 10, Exercise 4(a)](../literature/pdf/Web16--author.pdf#page=192) | Induction formula on p-regular elements with the cosets changed for right modules. |
| support | [Webb, Corollary 4.3.8](../literature/pdf/Web16--author.pdf#page=66) | Parts (4) and (5) for tensoring with the regular representation and for coinduction. |
| support | [Webb, Proposition 10.1.3](../literature/pdf/Web16--author.pdf#page=177) | Additivity of the lifted characters. |
| support | [Jaikin-Zapirain and López-Álvarez, Lemmas 1.1–2](../literature/pdf/JL20--arxiv-v1.pdf#page=3) | Power bounds and orthogonal additivity. |
| review | [R612](../audits/reviews/Yin_R_A0612_v1.md#finding) | Independent assessment of the bounds and the equivalence on all powers, with the right module conventions and character comparison. |
