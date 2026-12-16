---
author: Yin
---

# The greatest extension of Sylvester ranks to a ring coproduct

For the rank lattice in [A0005](../tasks/Yin_T_A0005_v1.md#contract) it is useful to adjoin finite groups by a free product while comparing two ranks.
The [analytic calculation for two free factors in C7](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) suggests maximizing a difference of dimensions on the common coefficient space.
We construct this rank algebraically, without requiring the given ranks to arise in von Neumann algebras.

## Statement

Use unital rings and unital maps.
Let \(S\) be a ring over which every finite rectangular matrix \(C\) has an inner inverse, meaning \(CDC=C\) for some matrix \(D\).
For a nonempty family of maps \(S\to A_i\) let \(A=*_{S,i} A_i\) be the ring coproduct amalgamating \(S\).
Thus maps out of \(A\) are specified by maps out of the factors agreeing on \(S\).
Suppose \(p_i\) are normalized Sylvester matrix ranks on the \(A_i\) which pull back to the same rank \(p_0\) on \(S\).

1. There is a **greatest** Sylvester rank \(p\) on \(A\) extending these ranks, with comparison on every finite matrix.
   The construction is monotone in all the factor ranks.
   A common additive lattice \(L^{-1}\mathbb Z\), \(L\) a positive integer, for the \(p_i\) is preserved.
2. The formula on a stack \(Z\) of finitely many blocks \(Z_i\) of rows over the respective \(A_i\), with \(n\) common columns, is
   \[
        n-p(Z)=\sup_{V\subseteq S^n}
                        \left(\dim V-\sum_i p_i(Z_i V)\right).                  \tag{1}
   \]
   Here \(V\) ranges over finitely generated right submodules of columns.
   For a generating matrix \(C\) with image \(V\), write
   \(\dim V=p_0(C)\) and \(p_i(Z_i V)=p_i(Z_i C)\).
   All matrices over \(A\) reduce to (1) by introducing variables and scalar equations, with the formula given in (2).
3. For a free product of discrete groups the regular complex rank is the greatest extension of the regular complex factor ranks.
   In particular, any Sylvester rank dominated by the regular rank on each factor is dominated by the regular rank on the free product.

The statement about the analytic rank uses amalgamation over the scalar field \(\mathbb C\).
In (1) no faithfulness, discreteness, generation or cardinality hypothesis on the ranks or factors is imposed.

## Argument

### Right submodules and the value of a system

Recall the [Sylvester axioms](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures).
A rank is zero on zero and one on the scalar identity, bounds the rank of a product above by the smaller factor rank, adds on direct sums and bounds the rank of a block triangular matrix below by the sum of its diagonal ranks.
These imply invariance under invertible row and column operations and the usual bounds by the numbers of rows and columns.
Horizontal and vertical concatenations have rank at most the sum of the ranks, by factoring through the direct sum.
In particular rank is subadditive.
We use matrices on columns, allowing empty blocks.

The choices of \(C\) in (1) do not matter, since two generating matrices factor through each other over \(S\).
For a matrix \(C\) as above, \(CD\) projects onto its image and \(1-DC\) onto its kernel.
Both are finitely generated summands.
An image of such a summand under a matrix is again a finitely generated summand, and cutting it by a kernel also has this property.
Indeed for a summand \(V=e S^n\), the image of \(V\) under \(T\) is the image of \(Te\), and \(V\cap\ker T=e(\ker Te)\).
Complementary summands have dimensions adding to \(n\), by putting the projections on separate blocks and factoring in both directions between their block diagonal and the identity matrix.
Explicitly for \(e,1-e\) stack the two idempotents and concatenate them horizontally.
The two products are the block diagonal and the identity.

We use the following splitting repeatedly.
For a coordinate projection of \(V\subseteq S^{a+b}\) onto the first coordinates, let \(V_1\) be the image and \(V_2\) the kernel in the second coordinates.
There are generating columns for \(V\) of the form
\[
                            \begin{pmatrix}C_1&0\\ T C_1&C_2\end{pmatrix}
\]
with \(C_j\) generating \(V_j\).
Indeed a projection onto \(V_1\) can be lifted column by column into \(V\), and its second block gives \(T\).
A shear gives \(\dim V=\dim V_1+\dim V_2\).
Also for any \(S\)-matrix \(H\) on \(V\),
\(\dim V=\dim(V\cap\ker H)+p_0(HV)\), by applying this splitting to the graph of \(H\) on \(V\).
That graph has dimension \(\dim V\) by projection and inclusion of the graph.

Consider a finite system on \(N\) coordinates with row blocks \(Z_i\) over the factors and a block \(F\) over \(S\), all with zero right side.
Call rows over \(S\) scalar rows.
Define
\[
             d(Z,F)=\sup_{V\subseteq \ker F\subseteq S^N}
                           \left(\dim V-\sum_i p_i(Z_i V)\right),               \tag{2}
\]
with the same convention on finite generation.
It lies between zero and \(N\).
We record three rules.

* **Adding a computed variable.**
  Adjoin \(y=Tx\) with \(T\) over one factor, \(x\) the old coordinates, and leave the old rows unchanged.
  Put this new equation in the corresponding factor block.
  The value stays the same.
  Indeed enlarge any old \(V\) by the whole free module of the new coordinates.
  The added dimension equals the added rank in that block by the identity on \(y\).
  Conversely project any new test submodule to the old coordinates.
  Using the displayed generating matrix, the new block is triangular with the old restriction and the generating matrix of the vertical kernel on the diagonal.
  Its rank therefore increases by at least the dimension of that kernel, giving the other bound.
* **Adding a scalar consequence.**
  Suppose a scalar row or block \(H\) is a left matrix combination in one \(A_i\) of \(Z_i\) and the existing \(F\).
  Adding \(H\) to \(F\) does not change (2).
  For any old test submodule \(V\) replace it by \(V'=V\cap\ker H\).
  The rank of \(Z_i\) on \(V\) drops by at least \(p_0(HV)=\dim V-\dim V'\).
  To see this, choose a generating matrix for \(V'\) and then columns in \(V\) lifting a generating matrix for \(HV\).
  Together they generate \(V\).
  Stack \(H\) under \(Z_i\), which preserves the rank on \(V\) by the assumed combination.
  The two column blocks give the claimed lower bound by triangularity.
  No other block rank increases.
  Thus the new supremum is at least the old one and the reverse is immediate.
* **Moving scalar rows.**
  One may treat scalar equations either as rows of a factor block or as part of \(F\).
  Add them to \(F\) by the preceding rule and then erase the zero rows on every test submodule of the new system.
  The same argument allows any factor row implied by rows of that factor and the imposed scalar rows to be inserted or removed.

### Independence of the computation

For a matrix \(X\) over \(A\) with \(n\) columns, compute \(Xx\) from the input coordinates by finitely many linear assignments with coefficients of each assignment in a single factor.
Each new coordinate uses only earlier coordinates.
Take the outputs as scalar linear forms on the resulting list, adding assignments if needed.
Use the defining equations for the assignments as factor rows and impose vanishing of the outputs as \(F\) in (2).
We claim that the resulting value \(\nu(X)\) does not depend on the computation.

Here is a direct verification of the scalar consequences needed for this claim.
Introduce formal coordinates \(x_{w,j}\) for every input \(j\) and every word \(w\) of letters from the separate factors, including the empty word for the input itself.
A letter remembers its factor.
Use the defining rows
\[
                          x_{a w,j}-a x_{w,j}\qquad(a\in A_i)
\]
in factor \(i\).
Any finite list of words can be computed after including its suffixes.
In the free left \(S\)-module of finite scalar rows on these coordinates, take the submodule of rows obtainable by finitely many applications of the scalar consequence rule from the defining rows, starting with no scalar constraints.
It is a submodule because one may also take scalar linear combinations.
Write \(B\) for the quotient and \([h]\) for the class of a scalar row \(h\).

For \(a\in A_i\), left multiplication by \(a\) on scalar rows can be represented modulo the defining rows of factor \(i\) by a scalar row.
For a term \(s x_{w,j}\) simply use \(x_{(as) w,j}\), where \(s\) is mapped to \(A_i\) and \(as\) is one letter.
Any two scalar representatives of \(a h\) modulo left combinations of the defining rows of \(i\) differ by a scalar consequence.
Changing \(h\) by an already derived scalar row also changes its representative by a scalar consequence, now using that derived row.
Thus the operation is well defined on \(B\).
It is additive in \(a\) and in \([h]\), since representatives may be added.
Composition within a factor gives multiplication there, since multiplying a defining-row combination on the left by a factor element keeps it such a combination.
The identity acts identically, and elements from \(S\) act by the given left action.
The homomorphisms \(A_i\to\operatorname{End}_{\mathbb Z}(B)\) therefore agree on \(S\), giving an action of \(A\) on \(B\).
In particular every scalar identity between word rows representing the same formal linear form over \(A\) is derivable in finitely many steps, by applying the identity to the classes of the input coordinates.
This uses the universal property and needs no normal form or injectivity of the factor maps.

To compare two computations, include both lists of assignments on the same inputs with separate auxiliary coordinates.
Append the word coordinates needed to expand the assignments.
Each computed coordinate equals its expansion as a scalar row by induction on the assignments, replacing earlier coordinates by their expansions and prefixing letters as above.
These equalities are scalar consequences.
The two sets of expanded outputs agree by the preceding paragraph.
Adjoin all finitely many further word coordinates and suffixes used in those derivations.
The first rule permits all these additions before imposing equality of outputs.
The second rule permits imposing all the derived scalar identities as well.
On this common system the two vanishings are interchangeable, proving the claim by reversing the additions.
All computations and verifications here involve only finite systems.

Set \(p(X)=n-\nu(X)\).
For a stack of factor rows, take their values as new coordinates and impose that those coordinates vanish.
The test spaces then use only the inputs, giving exactly (1).
For a matrix \(X\) over one factor this recovers \(p_i(X)\).
Indeed \(p_i(X)\le p_i(XV)+n-\dim V\) by adjoining complementary columns and the concatenation bound, and the full module gives equality.

### Rank axioms

With all outputs left unconstrained, a computation has value \(n\) by adding its assignments one at a time.
Imposing scalar conditions cannot increase that value, so \(0\le p(X)\le n\).
The condition on zero and the normalization follow from the single factor case.

For a block upper triangular matrix with diagonal blocks \(X,Z\) and upper right block \(Y\), use a computation of \(X\) on the first input and computations of \(Y,Z\) on the second, with no shared auxiliary variables between the two input groups.
On any test submodule project onto the second group, including both computations on that input.
The projected module satisfies the vanishing condition for \(Z\).
The kernel in the first group satisfies the condition for \(X\).
For each factor its equations split between these two groups.
By the triangular generating matrix above, with the second group ordered first, the sum of the two restricted ranks is at most the original restricted rank.
The dimensions add, giving
\[
                   \nu\begin{pmatrix}X&Y\\0&Z\end{pmatrix}\le\nu(X)+\nu(Z).
\]
Here the unused computation of \(Y\) does not affect the value for \(Z\).
For a direct sum, direct sums of test modules give the reverse inequality by approaching each supremum.
These are the required triangular and direct sum properties for \(p\).

For \(X\) with \(n\) columns and \(Y\) with \(b\) columns and \(n\) rows, compute \(Y\) and then \(X\).
Equivalently use both separate systems with the output of \(X\) zero and impose \(n\) scalar equations identifying the input of \(X\) with the output of \(Y\).
Indeed intermediate copies of this output are assignments over \(S\), covered by the first and third rules.
Any test for the vanishing of \(Y\) gives a test here by setting every coordinate of the \(X\) system to zero.
Thus \(\nu(XY)\ge\nu(Y)\).
On the other hand, before the identification the two independent systems have total value \(b+\nu(X)\) by the direct sum argument, with the outputs of \(Y\) unconstrained.
Imposing the identification costs at most \(n\), by intersecting each test module with its kernel.
The lost dimension is at most \(n\) and the restricted ranks cannot increase.
This gives \(\nu(XY)\ge b+\nu(X)-n\), and proves both product bounds.
Thus \(p\) is a Sylvester rank.

### Greatest extension, order and discreteness

Let \(q\) be any rank on the coproduct restricting to the specified ranks.
For a computation of \(X\) with total size \(N\), the rank of the stack of all its equations is \(N-n+q(X)\) under \(q\).
Indeed the defining rows have a triangular identity-diagonal pivot on the computed coordinates and eliminating them leaves exactly \(X\).
For a test \(V\subseteq\ker F\) adjoin generating columns for a complement.
Together the columns have a right inverse over \(S\), hence preserve the rank of the stack on right multiplication.
The complementary columns contribute at most \(N-\dim V\).
The columns in \(V\) contribute at most the sum of the \(p_i(Z_i V)\), since \(F\) vanishes there.
This proves \(q(X)\le n-d(Z,F)=p(X)\).

For comparable input families the two common ranks on \(S\) coincide.
Indeed complementary idempotent ranks add to the size, so neither can increase strictly.
Every rectangular matrix and a projection onto its image have the same rank by factoring in both directions, using an inner inverse.
Thus each \(\dim V\) is unchanged in (2), and increasing the factor ranks can only decrease the supremum.
This proves monotonicity.
For lattice-valued factor ranks every candidate in (2) is in that same lattice, and the nonempty set of candidates is bounded above.
Its supremum is a maximum in the lattice.
This proves parts 1 and 2.

### Analytic rank on a free product

For two groups the complex group ring of their free product is the ring coproduct over \(\mathbb C\) by the two universal properties.
Use the preceding construction with the regular ranks and left convolution.
For any stack of two factor blocks, the [analytic maximum formula C7, (4)](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) is exactly (1).
Indeed on the trivial edge group the test projections are the ordinary complex subspaces in the input coordinates, their traces are the dimensions and their columns generate those subspaces.
The two descriptions therefore have identical ranks on the stacks.
Moving scalar rows into a factor, this includes the entire stack of defining equations and vanishing outputs for any computation.
Elimination gives equality on arbitrary matrices.

Iterate for finitely many groups, using monotonicity when comparing a rank on a partial product with its greatest extension from the individual factors.
An arbitrary matrix uses only finitely many factors.
Subgroup inclusion preserves regular ranks by right coset decomposition.
This proves part 3, including the comparison with a rank having smaller restrictions.

For context, [Li, p. 27](../literature/pdf/Li21--arxiv-v2.pdf#page=27), describes an amalgamated coproduct after matrix amplification by universal localization.
Our proof justifies (2) directly on computations, without a localization assumption.
The search for related work on Sylvester ranks and coproducts was limited and makes no claim of priority.

## Current assessment

[Selected decision](#decision-reviewed-coproduct-ranks)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T18:45 |
| status | open |
| reason | The computation formula over general scalar rings, the rank axioms and the analytic specialization await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three parts for arbitrary compatible input ranks and the complex regular rank specialization. |
| argument | [Argument](#argument) | The split modules, the three rules, finite derivations, the rank axioms, greatest extension, order, lattice and group application. |
| dependency | [JZLA20](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures) | Sylvester matrix rank conventions. |
| dependency | [C7 v13](Yin_C_A0007_v13.md#decision-vertex-graph-ranks) | The two-row variational formula (4) over the trivial edge for the last part. |
| support | [Li21](../literature/pdf/Li21--arxiv-v2.pdf#page=27) | The related universal localization description, used for orientation only. |

### Decision reviewed-coproduct-ranks

| Field | Value |
| --- | --- |
| date | 2026-12-16T18:50 |
| status | proved |
| reason | Finite derivations give independence from the chosen computation. Split scalar modules prove the rank axioms, greatest extension, monotonicity and discreteness. The two-factor kernel formula identifies the regular complex rank for free products. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three parts for arbitrary compatible input ranks and the complex regular rank specialization. |
| argument | [Argument](#argument) | The split modules, the three rules, finite derivations, the rank axioms, greatest extension, order, lattice and group application. |
| dependency | [JZLA20](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures) | Sylvester matrix rank conventions. |
| dependency | [C7 v13](Yin_C_A0007_v13.md#decision-vertex-graph-ranks) | The two-row variational formula (4) over the trivial edge for the last part. |
| support | [Li21](../literature/pdf/Li21--arxiv-v2.pdf#page=27) | The related universal localization description, used for orientation only. |
| review | [R773](../audits/reviews/Yin_R_A0773_v1.md#finding) | The whole construction, all three conclusions and their dependencies, including the use of subordination for the two factors. |
