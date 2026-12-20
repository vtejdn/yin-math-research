---
author: Yin
---

# Greatest Sylvester ranks on coproducts over an arbitrary ring

The submodule formula in [C820](Yin_C_A0820_v1.md#statement) for a regular base uses projections onto finitely generated summands.
For an arbitrary base we use solutions of finite homogeneous equations with some coordinates forgotten.
This makes it possible to extend compatible ranks even when no inner inverses are available in the base and the ranks have no specified operator realizations.

For the earlier formula for the dimension of a projected system see [Liu and Zhang, Lemma 4.9](../audits/literature/LZ26/readme.md#yin).
This comparison was located after the proof and its review.

## Statement

### Dimensions of projected equations

All rings and maps are unital.
Use normalized [Sylvester matrix ranks](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures), including rectangular matrices of empty sizes with rank zero.
For a ring \(S\) consider the positive primitive formulas in \(n\) variables, written as
\[
             V(x):\quad \exists y,\qquad Bx+Cy=0,                  \tag{1}
\]
with matrices over \(S\) and finite columns.
They define subgroups of \(L^n\) on every left \(S\)-module \(L\).
Inclusions and equality of formulas refer to all such modules.
For a Sylvester rank \(\rho\) on \(S\) put
\[
                d_\rho(V)= n-\rho([B\ C])+\rho(C).
\]
This is well defined on formulas up to equality, is monotone and is additive for direct products.
Dimensions add under projection to some coordinates and passage to the kernel of that projection.
In particular for a matrix \(H\) over \(S\) with \(n\) columns,
\[
   d_\rho(H V)=d_\rho(V)-d_\rho(V\cap\ker H)
        =\rho\begin{pmatrix}B&C\\ H&0\end{pmatrix}-\rho([B\ C]).     \tag{2}
\]
Here \(HV\) denotes the image on each module.
A formula passes along a ring map by applying the map to its matrices.
It keeps its dimension for any rank pulling back to \(\rho\).

### The extension

Let \(S\to A_i\) be any nonempty family of ring maps.
Assume Sylvester ranks \(\rho_i\) on \(A_i\) with common pullback \(\rho_0\) on \(S\).
Write \(A=*_{S,i}A_i\) for the ring coproduct.
Then there is a **greatest** Sylvester rank \(\rho\) on \(A\) pulling back to every \(\rho_i\), with comparison on every matrix.
For a vertical stack \(Z\) of finitely many factor blocks \(Z_i\), one block per participating factor and \(n\) common columns, it satisfies
\[
           n-\rho(Z)
              =\sup_V\left\{d_{\rho_0}(V)
                             -\sum_i d_{\rho_i}(Z_i V)\right\}.      \tag{3}
\]
Use all formulas (1) on the base in this supremum and their images in the factors in the sum.
Entries of the blocks are taken in their factors before passage to the coproduct.
No injectivity of any ring map is assumed.

Every finite matrix reduces to such a calculation with auxiliary coordinates.
If all the factor ranks have values in \(D^{-1}\mathbb Z\) for a positive integer \(D\), so does \(\rho\), and the supremum is attained.
The construction is monotone in the factor ranks **with the pullback on \(S\) fixed**.

## Argument

### Dimension calculus on all modules

We use invariance under invertible row and column operations, the bounds by the two sizes, subadditivity on concatenation, and the triangular lower bound, as in [C820](Yin_C_A0820_v1.md#right-submodules-and-the-value-of-a-system).
The displayed dimension in (1) lies between zero and \(n\).
For a conjunction of two formulas \(V,W\), give them separate witnesses and stack their equations.
Its dimension is at most that of \(V\).
Indeed the full matrix with columns ordered \(x,y_V,y_W\) has rank at least the rank of the full equations for \(V\) plus the rank of the witness matrix for \(W\), by triangularity.
The witness ranks in the conjunction add.

If \(V\subseteq W\), the dimension of this conjunction equals that of \(V\).
To see this form the free left module with basis symbols \(x,y_V\) and divide by the left span of the equation rows for \(V\).
In this module the classes of \(x\) satisfy \(W\).
Lift their witnesses to linear forms \(T(x,y_V)\) in the basis symbols.
After replacing \(y_W\) by \(y'_W+T(x,y_V)\), all terms of the \(W\) equations in the earlier symbols are left combinations of the \(V\) rows.
Eliminating these terms leaves exactly the \(W\) witness matrix on \(y'_W\).
This invertible shear and row elimination show that the full ranks add as well.
Comparing also with the dimension of \(W\) proves monotonicity, and equality of two formulas gives independence of the chosen matrices.

Direct products have block diagonal equations.
For projection from coordinates \((x,z)\) to \(x\), write the equations as \(Bx+Gz+Cy=0\).
The projected formula has witness matrix \([G\ C]\).
The kernel in the \(z\) coordinates has full matrix \([G\ C]\) and witness matrix \(C\).
Adding the two dimension expressions cancels \(\rho([G\ C])\).
Apply this result to the graph \(z=Hx\) on \(V\).
Projection onto \(x\) has zero kernel and projection onto \(z\) has kernel \(V\cap\ker H\).
Stacking \(H\) below the defining equations of \(V\) proves (2).
It follows also that the dimension of a subgroup sum is at most the sum of dimensions, by taking the addition map on the product.
All operations here are given by finite formulas, using conjunction and extra witnesses.
Every left module over a target ring is a left \(S\)-module by restriction.
Thus inclusions persist, and preservation of the specified ranks gives preservation of dimensions.

### A system of assignments

Compute the value of a matrix \(X\) with \(n\) columns over \(A\) on a column of input symbols.
Allow assignments to new coordinates by linear forms in earlier ones with coefficients from one factor per assignment.
Express the outputs by scalar rows, meaning rows over \(S\), using assignments for the intermediate sums and products.
This is possible since the factor images generate the coproduct.
Put the assignment equations in their factor blocks \(Z_i\) and the equations for zero output in a scalar block \(F\).
Allow arbitrary extra scalar constraints in the following system rules.

For any such system with \(N\) total coordinates define
\[
       D(Z,F)=\sup_{V\subseteq\ker F}
                    \left(d_{\rho_0}(V)-\sum_i d_{\rho_i}(Z_i V)\right),       \tag{4}
\]
using formulas over \(S\).
We prove the three computation rules of [C820](Yin_C_A0820_v1.md#right-submodules-and-the-value-of-a-system) for this larger class of tests.

1. Adjoining a computed variable \(y=Tx\), with \(T\) over one factor and all old equations unchanged, preserves (4).
   For the lower bound enlarge an old test by the full new column space.
   In the changed block the image now consists of the former image and arbitrary new output, so its dimension increases by precisely the new width.
   For the upper bound project a new test \(V\) onto the old coordinates to obtain \(V_1\) and let \(V_2\) be the kernel in the new coordinates.
   The change in test dimension from \(V_1\) is \(d_{\rho_0}(V_2)\).
   The new image in the changed block projects onto the old image on \(V_1\), and its kernel there contains \(V_2\) up to sign by the equation on \(y\).
   These comparisons are on all modules of the given factor, where \(V_1,V_2\) have exactly their base dimensions.
   Other block images are unchanged from those on \(V_1\).
2. Let a scalar block \(H\) become a left combination of \(Z_i,F\) in one factor.
   Adjoining \(H\) to \(F\) preserves the value.
   For an old test \(V\) use \(V'=V\cap\ker H\).
   In that factor on \(V\), \(Hx=LZ_i x\) for a fixed matrix \(L\).
   The map \(L\) takes \(Z_i V\) onto \(HV\) with kernel \(Z_i V'\).
   Hence the drop of its image dimension on restriction to \(V'\) is precisely
   \(d_{\rho_0}(HV)=d_{\rho_0}(V)-d_{\rho_0}(V')\).
   Other dimensions of images cannot increase.
   The reverse comparison follows from inclusion of test families.
3. A scalar row in a factor block may therefore be moved to the scalar constraints and conversely.
   After adding the constraint, the row contributes zero to every tested image.
   Likewise a factor row implied by the same block and the scalar constraints may be removed, since projection away from that row has zero kernel on the image of the block.

### Independence of the computation

For clarity we give the formal part of [the word argument of C820](Yin_C_A0820_v1.md#independence-of-the-computation).
It only uses finite applications of the preceding rules.
Use symbols \(x_{w,j}\) for words \(w\) in factor letters on the initial input \(j\), with the empty word the input.
Their defining rows are \(x_{a w,j}-a x_{w,j}\) in the factor of \(a\).
In the free left \(S\)-module of scalar rows on the symbols divide by the submodule of scalar rows obtained by finitely many applications of rule 2 from these defining rows, starting with no scalar conditions.
This is a submodule since one may take scalar linear combinations.

Each \(a\) in a factor acts on the quotient by representing \(a h\) for a scalar row \(h\) by a scalar row modulo defining rows in that factor.
For a term \(s x_{w,j}\) take \(x_{(as)w,j}\) with \(as\) one letter, using the given map on \(s\).
Two representatives differ by a scalar consequence, and changing \(h\) by a derived row gives a scalar consequence as well.
Adding representatives proves additivity, and multiplying defining row combinations on the left within their factor proves the multiplication law.
The unit acts identically and the actions agree on \(S\).
Thus the coproduct acts on this quotient.
An identity of formal linear forms over \(A\) gives equality of the corresponding word rows there by acting on the input classes, hence a finite derivation.

Take two computations of the same matrix on the same inputs with separate auxiliary symbols.
Adjoin both lists and the word symbols for their expansions, including suffixes, as well as the finitely many additional word symbols and suffixes for the equalities of the expanded outputs.
These additions are permitted by rule 1 before placing extra constraints on new variables.
Each intermediate symbol equals its expansion by induction, using rule 2 within the factor of its assignment.
The equality of outputs is now a scalar consequence.
Either set of zero-output conditions may be imposed in place of the other by adjoining both and reversing the derivations.
Rule 1 allows the unused computations to be removed.
This proves that (4) for a computation of \(X\) with vanishing outputs depends only on \(X\).
Denote its value by \(\nu(X)\).

### The rank axioms and maximality

Set \(\rho(X)=n-\nu(X)\).
Unconstrained outputs give value \(n\) by rule 1, so \(0\le \rho(X)\le n\).
For a stack of factor blocks, apply the assignments to the outputs and then impose zero on those coordinates.
The remaining tests are precisely the formulas on the input with zero outputs appended, giving (3).
For a single block over \(A_i\), the expression in (3) is
\(d_{\rho_i}(V\cap\ker Z_i)\) by (2).
It is maximized at the full input, giving the original rank.
This proves the extension, zero and normalization assertions.

For the triangular axiom use separate computations on the two input groups for
\(\left(\begin{smallmatrix}X&Y\\0&Z\end{smallmatrix}\right)\), computing both \(Y,Z\) on the second group.
Impose the final sum and zero conditions by scalar rows.
A test projected to the second group satisfies the conditions for zero output of \(Z\), with \(Y\) unconstrained.
Its kernel in the first group satisfies the conditions for zero output of \(X\).
The dimensions of these two tests add.
Each factor block of assignment images projects onto the second group image and has kernel containing the first group image on the kernel test.
Thus the combined nullity is at most \(\nu(X)+\nu(Z)\).
For a direct sum use products of tests approaching the two suprema for the reverse inequality.

For a product \(XY\) with \(Y\) of size \(n\)-by-\(b\), compute \(Y\) and \(X\) independently, imposing zero output for \(X\).
Impose \(n\) scalar identifications of the output of \(Y\) with the input of \(X\).
This computes \(XY\), since the input of \(X\) is now a computed copy of the output of \(Y\), by rule 3.
Before identification the value is \(b+\nu(X)\) by the same product and projection argument.
The constraint costs at most \(n\), by intersecting each test with its kernel and using (2).
Also every zero-output test for \(Y\) extends by zeros on the entire \(X\) computation.
Therefore
\[
               \nu(XY)\ge b+\nu(X)-n,\qquad \nu(XY)\ge\nu(Y),
\]
which give the two product bounds.

Let \(\sigma\) be any competing rank on \(A\).
For the stacked equations \(K\) of a computation of \(X\), including the scalar output constraints, triangular elimination of the assignments gives
\(\sigma(K)=N-n+\sigma(X)\).
For every test \(V\) of (4), transport it to \(A\).
The image \(KV\) lies in the product of the factor images and the scalar zero, so
\[
   n-\sigma(X)=d_\sigma(\ker K)
       \ \ge\ d_\sigma(V)-d_\sigma(KV)
       \ \ge\ d_{\rho_0}(V)-\sum_i d_{\rho_i}(Z_i V).
\]
This proves \(\sigma(X)\le \rho(X)\).

Finally (2) shows that each term \(d_{\rho_i}(Z_iV)\) can only increase when the factor rank increases and the base rank stays fixed.
Thus (4) can only decrease.
A common discrete rank lattice contains every trial value in (4), and the nonempty set of values is bounded above.
Its supremum is then attained and belongs to the same lattice.

## Current assessment

[Selected decision](#decision-reviewed-arbitrary-base)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T16:17 |
| status | open |
| reason | Extend the greatest rank construction without requiring a regular base, by testing all finite projected systems on that base. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Dimension calculus on positive primitive formulas and greatest Sylvester extension to any nonempty ring coproduct over an arbitrary base, including (3), the common lattice property and monotonicity for a fixed base rank. |
| argument | [Argument](#argument) | Universal module and addition of dimensions, three system rules, finite formal derivations, all rank axioms and comparison against arbitrary extensions. |
| dependency | [JZLA20](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures) | Conventions for the Sylvester matrix rank axioms. |
| dependency | [C820](Yin_C_A0820_v1.md#independence-of-the-computation) | The formal argument about consequences of scalar rows and comparison of computations, repeated here after proving the rules for projected equations. |
| support | [C820](Yin_C_A0820_v1.md#decision-reviewed-coproduct-ranks) | The predecessor for a base with inner inverses and its elementary rank inequalities. |

### Decision reviewed-arbitrary-base

| Field | Value |
| --- | --- |
| date | 2026-12-20T16:21 |
| status | proved |
| reason | The universal module proves invariance under implication of formulas, and dimension addition under coordinate projection replaces scalar splittings. The finite scalar consequence argument and matrix rank axioms apply with noninjective maps. The order comparison fixes the base rank. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Dimension calculus on positive primitive formulas and greatest Sylvester extension to any nonempty ring coproduct over an arbitrary base, including (3), the common lattice property and monotonicity for a fixed base rank. |
| argument | [Argument](#argument) | Universal module and addition of dimensions, three system rules, finite formal derivations, all rank axioms and comparison against arbitrary extensions. |
| dependency | [JZLA20](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures) | Conventions for the Sylvester matrix rank axioms. |
| dependency | [C820](Yin_C_A0820_v1.md#independence-of-the-computation) | The formal argument about consequences of scalar rows and comparison of computations, repeated here after proving the rules for projected equations. |
| support | [C820](Yin_C_A0820_v1.md#decision-reviewed-coproduct-ranks) | The predecessor for a base with inner inverses and its elementary rank inequalities. |
| review | [R940](../audits/reviews/Yin_R_A0940_v1.md#finding) | All dimension and extension statements, the three computation rules, the formal comparison of outputs, all rank axioms, the lattice assertion and fixed-base monotonicity. |
