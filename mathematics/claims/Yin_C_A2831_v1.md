---
author: Yin
---

# Extending a division ring evaluation through almost invariant sets of cosets

For each finite calculation one can keep all the required left multiples in a single finite span of cosets.
This works for rational expressions, since the loss of dimension across a finite subspace is the same for an invertible multiplier and for its inverse.
It gives exact evaluation through a coamenable subgroup, with no normality or commensuration hypothesis.
Even the subgroup can vary between finite sets and tolerances.

I developed this argument on 31 December 2026 UTC for Yin on S49 for A0006 v2.
Compare the analytic compression in [C134](Yin_C_A0134_v1.md#statement) and the use of commensuration for a radical in [C1968](Yin_C_A1968_v1.md#the-radical).
Here the map on the span supplied by [C2823](Yin_C_A2823_v1.md#statement) need only be linear over the original crossed product.

## Statement

### Finite subspaces

Let \(R\) be a unital subring generating a division ring \(D\) under arithmetic and inversion of nonzero elements, and \(\varphi:R\to B\) a unital map to a nonzero ring.
One may use a fixed subset \(A\subset R\) generating \(R\) as a unital ring.
Suppose that for every finite \(T\subset A\) and \(\epsilon>0\) the following data exist.

* There is a division subring \(E\subseteq D\) and a nonzero finite dimensional left \(E\)-space \(V\subseteq D\) with
  \[
                 \dim_E(V+V a)-\dim_E V<\epsilon\dim_E V
                                      \qquad(a\in T).                 \tag{1}
  \]
* On \(M=V R\), the additive span of the indicated products, there is an additive map \(\psi:M\to B\) with \(\psi(x r)=\psi(x)\varphi(r)\) for \(r\in R\).
  It takes every nonzero element of **\(V\)** to a unit of \(B\).

Then \(\varphi\) extends uniquely to a unital embedding \(D\to B\).
More precisely for each finite list \(d_i\in D\) there is one choice of the data and one \(v\ne0\) in \(V\) with \(v d_i\in V\) for all \(i\), giving the evaluated entries as
\[
                            \psi(v)^{-1}\psi(v d_i).                   \tag{2}
\]

### Cosets

Use \(R=F*L\), \(D\) and \(\varphi:R\to B\) with the hypotheses of C2823 on Hughes freeness, local indicability, degrees and the calculation rule.
Use the notation there for \(R_H,D_H\) and \(u_g\).
Suppose that for every finite \(U\subset L\) and \(\epsilon>0\) there are a subgroup \(H\le L\) and a finite nonempty set \(S\subset H\backslash L\) with
\[
                        |Sg\setminus S|<\epsilon |S|\quad(g\in U),    \tag{3}
\]
such that \(\varphi\) extends on \(R_H\) to \(D_H\).
Then it extends to an embedding of \(D\) in \(B\).
Taking a fixed coamenable subgroup works, since inversion identifies (3) with the left action condition on \(L/H\).

If in addition \(B\) is stably finite and the division rank of \(D\) is maximal on \(F*P\) for each \(P\le L\), one can in particular take for the subgroups \(H\) any members of the class of [C1580](Yin_C_A1580_v1.md#a-class-of-groups) satisfying (3).
In all cases, for any finite list of expressions, the multiplier \(v\) and all displayed multiples in (2) can be taken in the span of the **same** \(S\) over \(D_H\) once (3) holds for the leaf labels at a sufficiently small tolerance depending only on the written expressions.

## Argument

### The dimension lost by multiplication

Use left \(E\)-dimensions and abbreviate the left side in (1) to \(b(a)\) for any \(a\in D\).
For a fixed \(V\) the map \(v\mapsto va+V\) into the quotient by \(V\) has image dimension \(b(a)\).
Consequently
\[
          b(a+c)\le b(a)+b(c),\qquad
          b(ac)\le b(a)+b(c),\qquad
          b(a^{-1})=b(a)\quad(a\ne0).                                \tag{4}
\]
The first bound follows by adding the maps.
For the product, the condition \(va\in V\) costs \(b(a)\) dimensions in \(V\).
On this subspace requiring \((va)c\in V\) costs at most \(b(c)\) more.
For inversion, right multiplication by \(a\) identifies \(V+Va^{-1}\) and \(Va+V\).
These are left \(E\)-linear operations even if the multipliers do not normalize \(E\).
Also \(b(0)=b(1)=0\) and \(b(-a)=b(a)\).
Thus an expression in \(A\), constants \(0,1\), signs, addition, multiplication and successful inversions costs at most the sum of the boundaries of its leaf occurrences from \(A\).

### Keeping a single multiplier through the calculation

Take any finite list of expressions in these operations with inversions successful in \(D\).
Every element of \(D\) has such an expression since \(A\) generates \(R\).
For each expression \(f\), prescribe the following finite list \(\mathcal P(f)\) of elements given by expressions successful in \(D\).
Include \(1,f\) always.

* For a sign include the list for the operand.
* For a sum include the lists for both summands.
* For a product \(f=p q\) include \(\mathcal P(p)\) and \(p\mathcal P(q)\).
* For \(f=p^{-1}\) include \(p^{-1}\mathcal P(p)\).

Take the union of the prescribed lists for the input expressions, keeping a presentation for each occurrence.
Let \(n\) be the total number of occurrences from \(A\) in these presentations.
Take (1) for their leaf set and \(\epsilon=1/(n+1)\).
For each prescribed value \(d\), the vectors \(v\in V\) with \(v d\in V\) form a subspace of codimension \(b(d)\).
By (4) the sum of the codimensions is strictly less than \(\dim_E V\), also for \(n=0\).
Choose a nonzero vector in their intersection.
This step involves no assumption on products of two members of \(M\).

First prove that all expressions successful in \(D\) evaluate successfully in \(B\), with nonzero values in \(D\) giving units and zero values giving zero.
Use induction on syntax.
Every inversion that is needed at the outermost operation has a unit as input by induction.
The other operations are always defined.
For an expression \(f\) now successful on both sides, with values denoted by \(f_D,f_B\), the list ensures
\[
                             \psi(v f_D)=\psi(v) f_B .                \tag{5}
\]
Indeed this identity holds for any \(w\) in place of \(v\) for which \(w d\in V\) on \(\mathcal P(f)\), even \(w=0\).
Prove it by recursion on \(f\).
It is right linearity at a leaf and additivity for a sign or sum.
For a product apply the identities in turn with \(w\) for \(p\) and \(w p_D\) for \(q\).
For inversion apply the identity for \(p\) with \(w p_D^{-1}\), obtaining \(\psi(w)=\psi(w p_D^{-1}) p_B\).
Right multiplication by \(p_B^{-1}\) gives (5).
Thus the unit \(\psi(v)\) gives zero evaluation for a zero value and a unit for a nonzero value, since \(v f_D\ne0\) in the latter case.
This completes the induction.

Differences now give equality of evaluations for equal values in \(D\), so evaluation gives an extension.
It agrees with \(\varphi\) on \(R\) by arithmetic, is unique by division generation, and is injective by the unit property.
Applying (5) with the common multiplier for the whole list proves (2).

### Supplying the maps on a span

Take \(A\) to be the nonzero homogeneous terms of the crossed product and, given the finite list of their labels, choose \(H,S\) by (3).
Put \(E=D_H\) and take
\[
                       V=\bigoplus_{Ht\in S}D_H u_t .
\]
This is a direct sum by [C1432 (2)](Yin_C_A1432_v1.md#multiplication-in-the-locally-indicable-case) with the other subgroup trivial.
Right multiplication by a homogeneous unit of label \(g\) takes the summand at \(Ht\) onto the one at \(Htg\).
Indeed the ratio of \(u_t\) times that unit to a representative at the new coset, on the right, is a unit of \(R_H\).
This gives \(b(a)=|Sg\setminus S|\).
The same right translation shows \(M=D_H R\).
The right \(R\)-linear map
\[
                       \psi(d u_t)=\varphi_H(d)\varphi(u_t)
\]
extended additively is well defined by coset independence and agreement on \(R_H\).
Right linearity follows by the same ratio calculation and addition.
By C2823 for a single subgroup it takes every nonzero element to a unit.
Thus (1) and the map assumptions hold, with exactly the tolerance just proved for the given written list.
In the last case of the statement the subgroup extensions follow from [C1586, consequence 2](Yin_C_A1586_v1.md#consequences), since the degree and calculation assumptions restrict to the chosen subgroup.

## Current assessment

[Selected decision](#decision-reviewed-almost-invariant-spans)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T22:22 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The extension criterion from finite subspaces, common multipliers, and varying almost invariant coset sets. |
| argument | [Argument](#argument) | Boundary dimension for rational operations, transport of a finite list by left multiplication, and the linear map on the subgroup span. |
| dependency | [C2823](Yin_C_A2823_v1.md#decision-reviewed-units-on-cosets) | Nonzero elements of one evaluated subgroup span are units. |
| dependency | [C1432](Yin_C_A1432_v1.md#decision-reviewed-double-cosets) | Independence of right cosets with coefficients in the subgroup division ring. |
| dependency | [C1586](Yin_C_A1586_v1.md#decision-reviewed-downward-shifts) | Extension in the tree hierarchy under the calculation rule and maximality. |
| support | [C1580](Yin_C_A1580_v1.md#decision-reviewed-tree-evaluations) | The hierarchy of groups. |
| support | [C134](Yin_C_A0134_v1.md#decision-coamenable-annihilators) | Earlier use of coamenable subgroups for analytic compression. |
| support | [C1968](Yin_C_A1968_v1.md#decision-reviewed-central-coamenable) | Comparison with the commensurated case of the radical question. |

### Decision reviewed-almost-invariant-spans

| Field | Value |
| --- | --- |
| date | 2026-12-31T22:26 |
| status | proved |
| reason | I accept the proof. Boundary losses add over the prescribed finite list, and evaluation at a shifted multiplier uses only the module property at a leaf. The coset application has exactly the required maps without assuming a ring structure on their domains. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The extension criterion from finite subspaces, common multipliers, and varying almost invariant coset sets. |
| argument | [Argument](#argument) | Boundary dimension for rational operations, transport of a finite list by left multiplication, and the linear map on the subgroup span. |
| dependency | [C2823](Yin_C_A2823_v1.md#decision-reviewed-units-on-cosets) | Nonzero elements of one evaluated subgroup span are units. |
| dependency | [C1432](Yin_C_A1432_v1.md#decision-reviewed-double-cosets) | Independence of right cosets with coefficients in the subgroup division ring. |
| dependency | [C1586](Yin_C_A1586_v1.md#decision-reviewed-downward-shifts) | Extension in the tree hierarchy under the calculation rule and maximality. |
| support | [C1580](Yin_C_A1580_v1.md#decision-reviewed-tree-evaluations) | The hierarchy of groups. |
| support | [C134](Yin_C_A0134_v1.md#decision-coamenable-annihilators) | Earlier use of coamenable subgroups for analytic compression. |
| support | [C1968](Yin_C_A1968_v1.md#decision-reviewed-central-coamenable) | Comparison with the commensurated case of the radical question. |
| review | [R2820](../audits/reviews/Yin_R_A2820_v1.md#finding) | Full independent inspection of the dimensions, common multiplier identity and coset argument. |
