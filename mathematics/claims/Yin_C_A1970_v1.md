---
author: Yin
---

# Exact input loss for rectangular relative inverses and a limit over cosets

The size of the rational kernels inside the image determines three approximation problems for a rational matrix.
The optimal error for an inner inverse is exactly the distance of the relative inverse to rational matrices.
It is also the least loss on actual subgroup inputs in [C1953](Yin_C_A1953_v1.md#statement).
This holds for rectangular matrices without centrality of either support, extending [C1954 (5)](Yin_C_A1954_v1.md#optimal-loss-on-a-central-summand).

I obtained the formulas for Yin on 26 December 2026 UTC on [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions) for [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract).
I also compute the supremum of rational kernel sizes per copy over a normal coamenable subgroup, retaining the dimensions in the proof of [C1969 (2)](Yin_C_A1969_v1.md#statement).
For central projections over the subgroup no normality is needed.
All assertions use the actual regular representation.

## Statement

Let \(J\) be a countable discrete group.
Use left convolution, group von Neumann algebra \(M_J\), affiliated algebra \(U_J\), division closure \(D_J\) and star-regular closure \(R_J\) of \(\mathbb CJ\) in \(U_J\).
A rational matrix has entries in \(D_J\).
Let \(P_C\) denote the projection onto the kernel of \(C\).
A rational kernel means the kernel of a rational matrix, without assuming rationality of the projection.
Initially use \(\operatorname{rk}\) given by trace of the range projection, with the group trace summed on matrix diagonals.
For a projection \(p\in M_m(M_J)\) set
\[
   \kappa_J(p)=\sup_{P_C\le p}\operatorname{rk}P_C,\qquad
   \bar\kappa_J(p)=\sup_{k\ge1}\frac{\kappa_J(p^{\oplus k})}{k} ,
\]
where \(C\) is rational with the appropriate number of columns and \(p^{\oplus k}\) denotes a block sum.
One can equivalently take square \(C\) by using \(C^*C\).
The second supremum is a limit as \(k\) tends to infinity by superadditivity.
Indeed divide the number of copies into blocks of any fixed size plus a bounded remainder and use a direct sum of near maximizing tests.

### Four optima

Take \(A\in M_{m,n}(D_J)\), and let \(A^\dagger\) denote the inverse between its supports, extended by zero.
Write \(p=AA^\dagger\), \(q=A^\dagger A\).
Then, for \(Z\in M_{n,m}(D_J)\),
\[
 \boxed{\begin{aligned}
   \operatorname{rk}A-\kappa_J(p)
    &=\operatorname{rk}A-\kappa_J(q)\\
    &=\inf_Z\operatorname{rk}(A-AZA)\\
    &=\inf_Z\operatorname{rk}(A^\dagger-Z)\\
    &=\inf\{\operatorname{rk}C:A^\dagger=Z+Q C,\
                              C\text{ rational},\ Q\text{ over }R_J\}.
 \end{aligned}}                                                       \tag{1}
\]
In the last line the input width of \(C\) is \(m\).
For a finitely generated torsion-free \(J\) that infimum is \(d(A^\dagger)\) of C1953, the least loss of input dimension over all realizations in the fixed free product there.
All optima in (1) are attained together in the sense that attainment in any one implies attainment in all.
For the group trace that value is zero and attained precisely for \(A^\dagger\) rational.
The value equals \(\operatorname{rk}A\) precisely when all entries of \(A\) are in \(\operatorname{Jac}(D_J)\).
In particular the test for the full loss is actual nonexistence of a nonzero rational kernel inside \(p\).

Formula (1), the attainment implication and the comparison of individual tests in its proof hold also using any normalized Sylvester matrix rank on \(R_J\), with that rank used throughout the formula.
The full-loss criterion involving the radical uses faithfulness.
The tests in (1) are available even if the group has torsion.

For every matrix \(Y\) over \(R_J\), with \(m\) input coordinates, write \(p_Y\) for the projection on its graph with the inputs first.
Then
\[
     \inf\{\operatorname{rk}C:Y=Z+Q C,\quad
          Z,C\text{ rational},\ Q\text{ over }R_J\}
                                    =m-\kappa_J(p_Y).                 \tag{2}
\]
For \(A^\dagger\), (1)–(2) thus give \(\kappa_J(p_{A^\dagger})=m-\operatorname{rk}A+\kappa_J(p)\).

### Passage to an amenable quotient

Let \(H\triangleleft G\) be countable groups with \(G/H\) amenable.
For any projection \(p\in M_m(M_H)\) and nonempty finite \(F\subset G/H\) choose representatives \(g_v\) and put
\[
             P_F=\bigoplus_{v\in F}g_v^{-1} p g_v,
\]
with conjugation entrywise.
Along every sequence of left Følner sets in \(G/H\),
\[
 \boxed{\qquad \bar\kappa_G(p)=
                  \lim_F\frac{\bar\kappa_H(P_F)}{|F|} .\qquad}      \tag{3}
\]
Each quotient on the right is at most the left side.
If \(p\) commutes entrywise with \(G\) then
\[
                          \bar\kappa_G(p)=\bar\kappa_H(p) .          \tag{4}
\]
In this last assertion \(H\) need only be coamenable in \(G\).
Also for a normal coamenable \(H\), commutation in (4) can be replaced by the assumption that all the conjugates of \(p\) have images obtained from that of \(p\) by invertible rational changes of coordinates over \(H\).

In particular for \(A\) over \(D_H\) with such a range projection, the common infimum in (1) per copy in the limit of arbitrarily many copies is unchanged on passing to \(G\).
There is no assertion of equality for one copy, or of attainment from a vanishing limit.
For \(A\) with range projection commuting entrywise with \(G\), the criterion for **full** loss passes both ways for one copy even without normality.
Thus under this range hypothesis all entries of \(A\) belong to the radical of \(D_G\) if and only if all belong to that of \(D_H\).
There is no bound on nilpotence indices or denominators in these assertions.

## Argument

### Recovering a rational approximation and a constraint from one kernel

Use the [matrix operations of C158 v2](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) and [Gram elimination of C131 v2](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations).
Relative inverses and support projections over \(R_J\) stay over it, and every rational square matrix invertible over \(U_J\) has a rational inverse.
We use images and kernels on affiliated columns, where each image equals the module of its range projection.
For Sylvester ranks all ranks used in (1) can equally be taken on the matrices over \(R_J\) exhibiting these module identities.
The rank of a matrix equals that of either support by factorization both ways, using its relative inverse.
Thus adjoints have the same rank.
Ranks of orthogonal projections add on the sum, since the row of the projections has their sum as left support and their block sum as right support.

For any rational \(Z\), put \(W=I_m-AZ\).
Its kernel lies in the range of \(A\), since \(x=AZx\) there.
Since \(A\) maps onto that range,
\[
                 \operatorname{rk}(A-AZA)
                   =\operatorname{rk}A-\operatorname{rk}P_W .         \tag{5}
\]
Indeed \(W p\) has initial projection \(p-P_W\), and \(Wp\) and \(WA\) factor through each other.
Also
\[
                  A-AZA=A(A^\dagger-Z)A ,
\]
so the defect in (5) is bounded by the approximation error, itself bounded by \(\operatorname{rk}C\) in each of the factorizations in (1).

Conversely, fix **any** rational \(C\) with \(K=P_C\le p\).
Put \(S=AA^*\), \(B=S^3\) and
\[
                    v=(B^2+C^* C)^{-1}B .
\]
This is rational since \(B\) has kernel \(I_m-p\) and \(C\) is injective there, giving an invertible Gram matrix.
The kernel of \(I_m-vB=(B^2+C^*C)^{-1}C^*C\) is \(K\).
Therefore the kernel of \(B-BvB\) is exactly \((I_m-p)+K\).
In fact if \((I_m-vB)x=z\) belongs to the kernel of \(B\), then \((I_m-vB)(x-z)=0\), and the reverse inclusion is immediate.
Thus
\[
                  \operatorname{rk}(S^3-S^3vS^3)
                           =\operatorname{rk}A-\operatorname{rk}K .
\]

Now use the identities of [C1953 (7)](Yin_C_A1953_v1.md#approximation-with-small-loss-of-actual-input-dimension), here with rational \(A\) in place of its graph matrix.
Set
\[
            Z_0=A^* S v S,\qquad C_0=S-S^3 v S,\qquad
                   A^\dagger-Z_0=A^*(S^\dagger)^2 C_0 .              \tag{6}
\]
The last formula follows from \(A^\dagger=A^* S^\dagger\) and the two support identities for \(S\).
Since \(C_0p=C_0\), the matrices \(C_0\) and \(C_0 S^2=S^3-S^3vS^3\) have the same rank.
In particular (6) is a factorization with
\[
                     \operatorname{rk}C_0
                          =\operatorname{rk}A-\operatorname{rk}K .
\]
Its constraint kernel is the direct sum of \((I_m-p)U_J^m\) and \(S^2 K U_J^m\), by the kernel just computed and invertibility of \(S^2\) on \(p\).
This gives a constraint with the required rank without having to represent the projection \(K\) itself by rational entries.

The two constructions prove all the equalities in (1) for \(p\), and applying them to \(A^*\) gives the equality with the term for \(q\) since the approximation errors correspond by adjoints.
They are independent of the choice of rank.
Going around these inequalities also transfers attainment.
The interpretation as input loss is [C1953 (2)](Yin_C_A1953_v1.md#prescribed-inputs).
At zero attained error the approximation itself is exact by faithfulness of the group trace.

### Full loss

If all entries are radical, \(I_m-AZ\) is invertible over \(D_J\) for every \(Z\), by the [radical pivots in C1953](Yin_C_A1953_v1.md#the-radical).
Conversely, if \(A_{ij}\) is outside the radical, some \(z\in D_J\) has \(1-z A_{ij}\) a nonunit by the [radical unit test](Yin_C_A0788_v1.md#detecting-units-and-the-radical).
The unit and pivot arguments are ring identities, valid here without nilpotence or finite generation.
The scalar is also a nonunit in \(U_J\) by division closure, so take \(0\ne x\) in its kernel.
With \(Z=e_j z e_i^*\), \(I_m-AZ\) kills \(A e_j x\), which is nonzero since \(z A_{ij}x=x\).
This gives strict inequality in (5) by faithfulness, proving the full-loss test.

### A rational kernel inside a graph

A factorization in (2) gives the rational kernel of the equations
\[
                         Cx=0,\qquad y=Zx ,
\]
contained in the graph and of dimension \(m-\operatorname{rk}C\).
Indeed the first coordinate is an isomorphism there onto \(\ker C\), with inverse the column of the identity and \(Z\).

Conversely suppose the kernel of a rational matrix \([A_1,B_1]\) lies in the graph.
The first coordinate is injective there, so \(B_1\) is injective.
With \(L=(B_1^*B_1)^{-1}B_1^*\), set
\[
                      Z=-L A_1,\qquad C=(I-B_1 L)A_1 .
\]
These are rational, and [the elimination of C1969](Yin_C_A1969_v1.md#coordinate-elimination) gives exactly the preceding two equations for this kernel.
Since \(Y-Z\) vanishes on \(\ker C\), \(Y=Z+(Y-Z)C^\dagger C\), proving (2).
This argument also works with Sylvester ranks on \(R_J\) since all maps of the isomorphism are over \(R_J\).

### The limit over cosets

Use the group traces in the rest of the proof.
For any invertible rational change of coordinates, images of rational kernels are rational kernels of the same dimension, by composing their equations with its inverse and using the relative inverse of the restriction.
Thus the sizes in (3) do not depend on the choice of representatives.
Over \(G\) the projection \(P_F\) is conjugate by a diagonal group matrix to \(p^{\oplus |F|}\).
Preservation of kernel projections and ranks by subgroup inclusion gives
\[
          \bar\kappa_H(P_F)\le\bar\kappa_G(P_F)
                                =|F|\bar\kappa_G(p)
\]
since the limit over repetitions may be taken along multiples of \(|F|\).

For the reverse inequality fix \(k\) and one rational kernel in \(p^{\oplus k}\) over \(G\), of dimension \(h\).
In the [group-ring system of C1969 (7)](Yin_C_A1969_v1.md#finite-sets-of-cosets) use this projection and this rational matrix.
The system has nullity \(h\), since the auxiliary variables are uniquely determined and the kernel maps isomorphically to the original rational kernel.
Let \(r\) be the rank of the system, and take a finite \(S\subset G\) containing its labels and the identity.
Restrict inputs to \(F\) and outputs to all \(SF\).
By [the trace estimate in C1968](Yin_C_A1968_v1.md#the-finite-orbit-calculation-and-the-radical-test), the restricted nullity over \(H\) is at least
\[
                                  |F|h-|SF\setminus F|r .
\]
All outputs being retained, the projection onto the original input coordinates is still injective on this kernel.
The same Gram elimination gives a rational kernel over \(H\) of exactly this restricted dimension.
It lies in \(P_F^{\oplus k}\) by the Hilbert closure argument in C1969, after permuting the copies.
Consequently
\[
          \frac{\bar\kappa_H(P_F)}{|F|}
                  \ge\frac{h}{k}-\frac{|SF\setminus F|r}{|F|k}.
\]
Take the lower limit for this fixed test and then the supremum over all tests and \(k\).
This proves (3), including finite quotients.

For a normal subgroup with the rational changes in the statement, \(\bar\kappa_H(P_F)=|F|\bar\kappa_H(p)\).
If \(p\) commutes entrywise with \(G\) and \(H\) is only coamenable, each coset still reduces \(p\) and carries the same copy of \(p\).
Indeed \(p\) is over the subgroup, and commutation transports its restriction from the identity coset to every coset.
The preceding proof then works with \(P_F=p^{\oplus |F|}\), giving (4).

Finally, applying (1) to direct sums gives the claimed limiting loss by subtracting (4) from \(\operatorname{rk}A\).
By the direct sum test of [C1969](Yin_C_A1969_v1.md#coordinate-elimination), \(\kappa_J(p)=0\) exactly when \(\bar\kappa_J(p)=0\).
Thus the **full** loss passes in both directions already for one copy, which proves the radical assertion.

## Current assessment

[Selected decision](#decision-reviewed-rectangular-loss)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T15:26 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All four optima for rational matrices, joint attainment, the graph, full loss, the limit of repeated copies over normal subgroups and the case of central entries. |
| argument | [Argument](#argument) | Two directions of the comparison using arbitrary rational kernels, Sylvester ranks, rectangular Gram elimination, radical test and both bounds over finite sets of cosets. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Relative inverses and graph and support calculations, preservation of kernels and ranks under subgroup inclusions. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Gram inversion for rational matrices and construction of affine realizations. |
| dependency | [C1953](Yin_C_A1953_v1.md#decision-reviewed-input-closures) | Description of actual input closures, identity (7) for relative inverses and radical matrix pivots. |
| dependency | [C788](Yin_C_A0788_v1.md#decision-reviewed-maximal-ideals) | The radical unit criterion in a division-closed subring. |
| dependency | [C1969](Yin_C_A1969_v1.md#decision-reviewed-kernel-transfer) | Elimination of auxiliary coordinates, rational kernel test on direct sums and the exact restriction argument on cosets. |
| dependency | [C1968](Yin_C_A1968_v1.md#decision-reviewed-central-coamenable) | The trace lower bound keeping all output cosets. |
| support | [C1954](Yin_C_A1954_v1.md#optimal-loss-on-a-central-summand) | Comparison with the previous central case. |

### Decision reviewed-rectangular-loss

| Field | Value |
| --- | --- |
| date | 2026-12-26T15:31 |
| status | proved |
| reason | I accept the proof after R1937. The coset comparison identifies the normalized limits over repeated copies. The separate full-loss criterion is valid on one copy, without any attainment claim from equality of limits. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All four optima for rational matrices, joint attainment, the graph, full loss, the limit of repeated copies over normal subgroups and the case of central entries. |
| argument | [Argument](#argument) | Two directions of the comparison using arbitrary rational kernels, Sylvester ranks, rectangular Gram elimination, radical test and both bounds over finite sets of cosets. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Relative inverses and graph and support calculations, preservation of kernels and ranks under subgroup inclusions. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Gram inversion for rational matrices and construction of affine realizations. |
| dependency | [C1953](Yin_C_A1953_v1.md#decision-reviewed-input-closures) | Description of actual input closures, identity (7) for relative inverses and radical matrix pivots. |
| dependency | [C788](Yin_C_A0788_v1.md#decision-reviewed-maximal-ideals) | The radical unit criterion in a division-closed subring. |
| dependency | [C1969](Yin_C_A1969_v1.md#decision-reviewed-kernel-transfer) | Elimination of auxiliary coordinates, rational kernel test on direct sums and the exact restriction argument on cosets. |
| dependency | [C1968](Yin_C_A1968_v1.md#decision-reviewed-central-coamenable) | The trace lower bound keeping all output cosets. |
| support | [C1954](Yin_C_A1954_v1.md#optimal-loss-on-a-central-summand) | Comparison with the previous central case. |
| review | [R1937](../audits/reviews/Yin_R_A1937_v1.md#finding) | Independent verification of all assertions, including the two supports, abstract ranks, the domain interpretation and the limit over cosets. |
