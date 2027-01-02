---
author: Yin
---

# Bounded inversion for the return test and the power at one marked position

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I modified the [power calculation of C491](Yin_C_A0491_v1.md#computing-a-power-by-a-cyclic-shift) on 2 January 2027 UTC.
Decay in the geometric series gives a bounded inverse on the part without marks.
The first return with identity input removes that decay on every marked part.
Comparing three translations with the same action distinguishes the single mark by a lower norm bound.

## Statement

### A test and a power

Let \(b\ge1\).
In a group with its left regular representation take three group elements \(V_0,V_1,V_2\) freely generating a free group of rank three.
Suppose \(P_i\) are commuting projections in the group von Neumann algebra, indexed modulo \(b\), with
\[
                        V_j P_i V_j^{-1}=P_{i+1}\qquad(j=0,1,2).
\]
In particular one can take the three free generators acting by the same rotation on \(b\) copies of the group of an initial projection.
Write
\[
  P=P_0,\qquad Q=P_{-1},\qquad \Pi=P\prod_{i=1}^{b-1}(1-P_i).
\]
Use any contraction \(T\) commuting with the shifts and the projections.
With
\[
    R_j(T)=V_j^{1-b} TQ\big(I-\tfrac12 V_j T(I-Q)\big)^{-1} P,\quad
    R_j=R_j(I),\qquad B=I-P+R_0^*R_0
\]
the following hold.

1. \(B\ge4^{1-b}I\).
   The operator
   \[
                         W_b(T)=B^{-1} R_0^* R_0(T)
   \]
   is a contraction reduced by \(\Pi\), and equals \(T^b\) there.
2. The column \(J_b\) with entries \(I-P,R_1-R_0,R_2-R_0\) kills \(\Pi\) and
   \[
             J_b^*J_b\ge (4-2\sqrt3)4^{1-b}(I-\Pi).                 \tag{1}
   \]
3. These formulas require only bounded inverses and a fixed number of operations with rational coefficients if the powers \(V_j^{1-b}\) are each counted as one group label.
   A projection commuting with all the operator inputs reduces all intermediate operations, including the lifts through auxiliary equations for the inverses.

### Reading indicators

There is a corresponding bounded replacement for the division by \(z-1\) in [C491](Yin_C_A0491_v1.md#an-operator-with-fixed-formulas).
Suppose \(z_1,z_2\) freely generate a free group of rank two.
On a common reducing projection \(E\) of these letters and two operators \(D_i\), suppose
\[
                       D_i=(I-F)+z_i F\qquad (i=1,2)
\]
there for an orthogonal projection \(F\le E\).
Then the bounded-inverse expression
\[
  \left(\sum_{i=1}^2(I-z_i)^*(I-z_i)\right)^{-1}
                  \sum_{i=1}^2 (I-z_i)^*(I-D_i)                     \tag{2}
\]
equals \(F\) on \(E\), for arbitrary bounded \(D_i\) with this restriction.
Thus one can use two lists for an indicator in place of one.
No commutation of their individual list letters with \(z_1,z_2\) is needed in this formula.

## Argument

### Decomposing by the return distance

Use the [return decomposition of C735](Yin_C_A0735_v1.md#one-position-per-period), keeping track of the individual gaps.
Within \(P\) let
\[
             F_l=P P_{-l}\prod_{i=1}^{l-1}(I-P_{-i}),
                               \qquad 1\le l\le b .
\]
They partition \(P\), since \(P_{-b}=P\).
The final one is \(\Pi\).
All three geometric inverses have norm at most two, by the contraction hypothesis.
On \(F_l\) exactly the power \(l-1\) of the geometric sum survives.
Indeed after \(i\) shifts \(Q\) tests the original \(P_{-1-i}\).
For \(i<l-1\) the final \(Q\) gives zero, and attempting one more step after \(l-1\) is killed by \(I-Q\).
Consequently
\[
                       R_j(T)F_l=2^{1-l}V_j^{l-b}T^l F_l .
\]
The term \(V_j^{l-b} F_l\) has final projection
\[
                                P P_l\prod_{i=1}^{l-1}(I-P_i),
\]
independent of \(j\) and orthogonal for distinct \(l\).
This also describes the return from a mark on a pattern of smaller period.
It follows that
\[
       B=I-P+\sum_l4^{1-l}F_l,\qquad
       R_0^*R_0(T)=\sum_l4^{1-l}T^l F_l,\qquad
       W_b(T)=\sum_l T^l F_l .
\]
Here \(T\) commutes also with the \(F_l\), so the assertion about the contraction follows.
The varying sums describe the result of the fixed formula, without using the summands as operations.
Only \(Q\) besides \(P\) is needed as a marker in that formula, and \(Q=V_0^{-1} P V_0\).
Commutation by a projection passes to products, sums, adjoints and bounded inverses.
The auxiliary solutions for these operations use the same maps successively, including solving for the old input at an inverse, so preserve the projection coordinatewise as well.

### Comparing the three returns

For any free pair of group elements \(u,v\) we use
\[
               (I-u)^*(I-u)+(I-v)^*(I-v)\ge (4-2\sqrt3) I.           \tag{3}
\]
Indeed the left side is four minus the adjacency operator on the free tree.
Use the [edge estimate of C1222](Yin_C_A1222_v1.md#an-invertible-output-with-a-small-pivot-cost) on each right coset.
In particular the bound holds on the full group Hilbert space.

The first row of \(J_b\) accounts for \(I-P\), and all rows vanish on \(\Pi\).
On \(F_l\) with \(l<b\) put \(a=l-b\ne0\).
Left multiplication by \(V_0^{-a}\) in each difference row reduces the squared bound to (3) times \(4^{1-l}\) for the pair
\[
                            V_0^{-a}V_1^a,\quad V_0^{-a}V_2^a .
\]
The powers \(V_i^a\) freely generate by reduction, and replacing the last two by their left multiples by the inverse of the first gives another free basis by the inverse substitution.
The orthogonality of the displayed final projections lets us sum the inequalities without cross terms.
Since \(4-2\sqrt3<1\), this proves (1), including \(b=1\).

Finally (3) gives an inverse on the whole group for the sum of squares in (2).
On \(E\) the second factor is the same sum of squares multiplied on the right by \(F\).
This proves (2).

## Current assessment

[Selected decision](#decision-reviewed-return-bounds)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T04:36 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A uniform formula for powers on the single-mark projection using bounded inverses, a quantitative kernel test by three shifts and a two-list indicator formula. |
| argument | [Argument](#argument) | First-return decomposition, cancellation of the geometric decay at each return distance and the free tree inequality. |
| support | [C735](Yin_C_A0735_v1.md#decision-reviewed-first-returns) | First returns for periodic markers, including patterns of smaller period. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Adjacency bound for two free translations. |
| support | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Earlier power and indicator formulas with affiliated inverses. |

### Decision reviewed-return-bounds

| Field | Value |
| --- | --- |
| date | 2027-01-02T04:41 |
| status | proved |
| reason | The three shifts send distinct return distances into mutually orthogonal final spaces shared by all three choices. The two free differences give the required lower bound there. The normalization removes the geometric factor and uses a bounded inverse at each period. The two indicator lists use their common reduction only. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A uniform formula for powers on the single-mark projection using bounded inverses, a quantitative kernel test by three shifts and a two-list indicator formula. |
| argument | [Argument](#argument) | First-return decomposition, cancellation of the geometric decay at each return distance and the free tree inequality. |
| support | [C735](Yin_C_A0735_v1.md#decision-reviewed-first-returns) | First returns for periodic markers, including patterns of smaller period. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Adjacency bound for two free translations. |
| support | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Earlier power and indicator formulas with affiliated inverses. |
| review | [R3016](../audits/reviews/Yin_R_A3016_v1.md#finding) | Independent review of both formulas, the lower bounds, the operator order and the range of the auxiliary solutions. |
