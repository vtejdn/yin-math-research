---
author: Yin
---

# Preserving exact rank-one boundaries under approximation of both tensor factors

The rank of a finite-rank commutator sum can jump even when its summands vary continuously.
We approximate a tuple together with all coefficient identities of a fixed finite set of its translates.
This keeps the equation exact and preserves the ranks of the inputs and the output simultaneously.
The two lists of vectors may also satisfy fixed equations with affiliated coefficients on their respective sides.

## Statement

### Two lists

Let \(G\) be a discrete group, \(M=\mathcal N(G)\), \(H=L^2(M)\), \(U=L^0(M)\).
Let \(k\subseteq\mathbb C\) be algebraically closed, stable under conjugation and containing the minimal field \(F(G)\) of [C1025](Yin_C_A1025_v1.md#statement).
Put \(R=R_k(G)\), the actual star-regular closure of \(kG\) in \(U\), \(B=M\cap R\).
Use two finite lists \(v_i,w_j\) in \(H\), regarded as rows and columns respectively.
On these lists one may prescribe any finitely many satisfied equations of the forms
\[
                        \sum_i v_i a_i=0,\qquad
                        \sum_j b_j w_j=0,\qquad a_i,b_j\in R,       \tag{1}
\]
interpreted in \(U\).
For a finite family of matrices \(A\) over \(k\) consider the tensors
\[
                          L_A=\sum_{ij} A_{ij}v_i\otimes w_j
                            \quad\text{over }\mathbb C .            \tag{2}
\]
One may approximate both lists in Hilbert norm by lists in \(B\) still satisfying (1), with the following simultaneous properties.

- Every sublist on either side keeps its complex dimension.
  Each dependence over \(k\) is retained, and all dependencies of the new list on either side are spanned over \(\mathbb C\) by dependencies over \(k\).
- Every \(L_A\) keeps its tensor rank.
  For the new lists this rank is also its rank over \(k\) in \(B\otimes_k B\).
  In particular every required zero tensor remains zero already over \(k\).

### The commutator equation

Write \(\rho_s\xi=\xi s\) and \(T_{v,w}\xi=v\tau(w\xi)\).
For a finite marking and ordinary finite-rank operators \(T_s\) write
\[
                        \sum_s[\rho_s,T_s]=F .                    \tag{3}
\]
Choose any finite decompositions of all \(T_s\) and \(F\) as sums of \(T_{v,w}\).
One may approximate all their factors in Hilbert norm by elements of \(B\), keeping (3) and **all** the ordinary ranks of \(T_s,F\) exactly.
The operators converge in trace norm.
The tensor equality for the approximants holds before complexification in \(B\otimes_k B\).
Any finite set of prescribed equations (1) on the original factors can be retained.

In particular if \(F=T_{v,w}\) has rank one, the new output may be required to have one nonzero term \(T_{v',w'}\), with \(v'w'=0\) in \(R\).
If \(v p=v,\ p w=0\) for a prescribed projection \(p\in R\), then \(v'p=v',\ p w'=0\) can be retained.
We do not claim that \(v',w'\) equal \(v,w\).

The field \(k\) can always be taken to be the algebraic closure of \(F(G)\) in \(\mathbb C\), countable for finitely generated \(G\).
In particular, on that group, **each** attainable pattern of ordinary input ranks for a rank-one boundary has witnesses in the bounded part of the actual regular closure over this countable field, with tensor equality over the same field.
This is a statement on each pattern and on approximation of each tuple, without asserting that such a boundary exists.

## Argument

### Polynomial systems with coefficients in the actual closure

Let \(D(z)\) be a polynomial matrix over \(R\) in commuting central parameters.
Its canonical rank sublevels in \(\mathbb C^s\) are defined over \(k\).
Indeed apply [C1040, (3)](Yin_C_A1040_v1.md#arbitrary-other-factors) to the epimorphism \(kG\to R\), using \(D=E=R\) in the notation there and adjoining the scalar polynomial ring \(k[z]\) by tensor product.
The epimorphism holds by [Jaikin-Zapirain, Proposition 6.1](../audits/literature/JZ19/Yin_U001.md#epic-rank-linearization) for the unital star-subring \(kG\).
Every evaluation into \(U\) gives a rank extending the fixed canonical rank on \(R\).
The rank of \(D(z)\) is therefore the rank of a fixed polynomial matrix over \(kG\) minus a constant, uniformly over all evaluations.
Now use C1025 and \(F(G)\subseteq k\).

To solve \(D(z)b=0\) with \(b\) a Hilbert column, we may clear all affiliated coefficients \(a\) of the entries simultaneously on the left by
\[
                          c=\Big(I+\sum_a aa^*\Big)^{-1}\in B.
\]
It is invertible in \(R\) by the positive lower bound before inversion and closure under relative inverses.
The equality \(c^2+\sum_a(ca)(ca)^*=c\le I\) in \(U\) shows that each \(ca\) is bounded.
Equivalently this follows by applying the bounded transform to the single row of the \(a\)'s.
Multiplying each row by \(c\) preserves the equations in \(U\), and the cleared matrix acts by bounded operators on Hilbert columns.

Take \(x_n\in k^s\) tending to \(x\) on the \(k\)-locus of \(x\), as in [C1055](Yin_C_A1055_v1.md#approaching-a-scalar-tuple-inside-its-locus).
The rank bound above gives \(r(D(x_n))\le r(D(x))\).
The [kernel projection argument](Yin_C_A1055_v1.md#all-the-kernels-at-once) applies to the cleared polynomials, which converge in operator norm.
The projections of the cleared matrices at \(x_n\) have entries in \(B\) by [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns).
Applying them to approximating \(kG\)-columns gives solutions in \(B\) converging to the given one.
The same sequence of parameter points works for every finite collection of systems.

For rows with coefficients on the right, turn them into columns by the complex linear anti-automorphism \(g\mapsto g^{-1}\).
On \(U\) this map is \(a\mapsto J_0 a^* J_0\) for coordinate conjugation \(J_0\) on the group basis.
It preserves the trace on \(M\), is isometric on \(H\), and takes relative inverses to relative inverses by the defining identities.
It therefore preserves \(R\) and \(B\).
In particular the transformation leaves the scalar parameters unchanged, as required to use one common specialization.

### Coordinates on the two spans

Choose bases from the two lists and write
\[
                 v_i=\sum_a C_{ia}e_a,\qquad
                 w_j=\sum_b D_{jb}f_b .
\]
Empty bases are allowed.
Use the entries of both matrices as a single parameter tuple.
After substitution, (1) consists of polynomial systems for the two basis lists, with right and left coefficients respectively.
Approximate the tuple on its \(k\)-locus and the basis vectors by the preceding argument.
Independence of each approximating basis holds eventually by Gram determinants.
All minors of \(C,D\) and of
\[
                               C^{\mathsf T} A D
\]
for each prescribed \(A\) are polynomials over \(k\).
Vanishing persists on the locus, and nonvanishing persists eventually by convergence.
Row dependencies over \(k\) also persist, and elimination over \(k\) gives all dependencies of the specialized lists after extending scalars.
The last matrix gives the tensor coordinates in independent lists, so its rank is the tensor rank.
Indeed contraction on one factor gives a map of that rank, a lower bound for the number of simple terms, and a rank factorization attains the bound.
After specialization the two bases remain independent even over \(\mathbb C\) and the matrix is over \(k\).
The same calculation thus gives its rank inside \(B\otimes_k B\), proving both conclusions.

### Applying the tensor equalities

Add to the first list the factors \(v_i s\) and to the second list \(s w_j\) as needed, with their defining equations (1).
The commutator tensor is
\[
                         v_i s\otimes w_j-v_i\otimes s w_j
\]
on each simple term by [C1054](Yin_C_A1054_v1.md#ordinary-finite-rank-operators).
Use (2) for the chosen decompositions and the difference of the two sides of (3).
Their matrices have integer entries, since all scalar weights can be placed in the factors.
The identification of the Hilbert tensors with finite-rank operators preserves tensor rank by the continuous dual representation of each functional.
Here the tensors are algebraic.
The trace norm of \(T_{v,w}\) is \(\|v\|_2\|w\|_2\), so convergence follows by bilinearity and finite summation.

For a rank-one output use a one-term decomposition.
Over \(k\) multiply the two tensor factors in the resulting identity.
Each commutator contribution cancels, leaving \(v'w'=0\).
The two prescribed projection conditions are instances of (1).
Finally the actual star-regular closure of \(\mathbb Q[G*\mathbb F_2]\) is countable for finitely generated \(G\), since each element uses finitely many operations from a countable ring, including adjoint and the uniquely determined relative inverse.
Its scalar intersection is \(F(G)\) by C1025 and hence the indicated algebraic closure is countable and stable under conjugation.
This proves the assertion on each rank pattern in the setting of [C157](Yin_C_A0157_v1.md#separating-the-ranges-and-excluding-rank-one).

## Current assessment

[Selected decision](#decision-reviewed-boundary-approximation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T23:04 |
| status | open |
| reason | Verify the change from group-ring coefficients to affiliated equations, the shared specialization, tensor equality over the smaller field and the scope of the boundary conclusion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All approximation statements and exact preservation of tensor ranks, ordinary ranks and projection constraints for a fixed marking. |
| argument | [Argument](#argument) | Uniform rank difference, clearing denominators on the correct side, common scalar coordinates, minors and the tensor identity before complexification. |
| dependency | [C1040](Yin_C_A1040_v1.md#arbitrary-other-factors) | A fixed rank difference after adjoining the scalar polynomial ring. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#epic-rank-linearization) | Epimorphism for the actual regular closure of a unital star-subring. |
| dependency | [C1025](Yin_C_A1025_v1.md#statement) | Coefficient fields, reality and finite regular expressions. |
| dependency | [C1055](Yin_C_A1055_v1.md#argument) | Common specializations on the scalar locus and approximation of kernel vectors. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Regular and affiliated matrix operations and kernel projections. |
| dependency | [C1054](Yin_C_A1054_v1.md#ordinary-finite-rank-operators) | Finite-rank operator and tensor conventions. |
| support | [C157](Yin_C_A0157_v1.md#separating-the-ranges-and-excluding-rank-one) | Context of the rank-one criterion. |

### Decision reviewed-boundary-approximation

| Field | Value |
| --- | --- |
| date | 2026-12-20T23:09 |
| status | proved |
| reason | Clearing the equations in the actual regular closure gives bounded coefficients. One common scalar specialization preserves all prescribed minors and each tensor equation over the smaller field. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All approximation statements and exact preservation of tensor ranks, ordinary ranks and projection constraints for a fixed marking. |
| argument | [Argument](#argument) | Uniform rank difference, clearing denominators on the correct side, common scalar coordinates, minors and the tensor identity before complexification. |
| dependency | [C1040](Yin_C_A1040_v1.md#arbitrary-other-factors) | A fixed rank difference after adjoining the scalar polynomial ring. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#epic-rank-linearization) | Epimorphism for the actual regular closure of a unital star-subring. |
| dependency | [C1025](Yin_C_A1025_v1.md#statement) | Coefficient fields, reality and finite regular expressions. |
| dependency | [C1055](Yin_C_A1055_v1.md#argument) | Common specializations on the scalar locus and approximation of kernel vectors. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Regular and affiliated matrix operations and kernel projections. |
| dependency | [C1054](Yin_C_A1054_v1.md#ordinary-finite-rank-operators) | Finite-rank operator and tensor conventions. |
| support | [C157](Yin_C_A0157_v1.md#separating-the-ranges-and-excluding-rank-one) | Context of the rank-one criterion. |
| review | [R1016](../audits/reviews/Yin_R_A1016_v1.md#finding) | All approximation, projection and rank assertions. The last paragraph now names the actual star-regular closure of the rational group ring explicitly. |
