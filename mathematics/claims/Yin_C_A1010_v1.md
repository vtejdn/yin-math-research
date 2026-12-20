---
author: Yin
---

# Fixed spectral laws and the largest ranks of free letters with prescribed commutation

A unitary can have a diffuse scalar law and coincide on part of the space with a central function of the coefficient algebra.
Such an equality is already visible to a linear test.
Once these events have been excluded, quadratic identities detect every remaining obstruction to the largest ranks on prescribed conjugacy classes.

## Statement

### A criterion with three conditions

Let \(M\) have a faithful normal tracial state and set \(U=L^0(M)\).
For \(1\le i\le g<\infty\), take a unital von Neumann subalgebra \(Q_i\subseteq M\), a unitary \(s_i\in Q_i\), and a unital von Neumann subalgebra \(B_i\subseteq D_i=Q_i'\cap M\).
Consider the greatest Sylvester matrix rank \(\rho_B\) on
\[
           U\langle x_1^{\pm1},\dots,x_g^{\pm1}\mid
                        x_i b=b x_i,\ b\in B_i\rangle
\]
extending the given tracial rank.
It exists by [C1003](Yin_C_A1003_v1.md#the-ambient-rank-comparison).
It can equivalently be evaluated on the [tree of C1008](Yin_C_A1008_v1.md#data-and-comparison) over the \(B_i\) with an independent Haar unitary on each leaf commuting with its edge.

Use the internal evaluations \(x_i=v_i s_i v_i^*\) with \(v_i\in\mathcal U(Q_i)\).
The following are equivalent.

1. On every matrix of words the supremum of the internal ranks equals \(\rho_B\).
2. The same holds for scalar polynomials with bounded coefficients in \(M\) and at most two letter occurrences in each monomial, even testing only positive powers.
3. All three conditions hold.
   \[
   \begin{array}{ll}
      B_i=D_i                                                            &\text{for all }i,\\
      1_{\{s_i=z\}}=0\quad(z\in\mathcal U(Z(D_i)))                       &\text{for all }i,\\
      Q_i\nprec_M D_j                                                    &\text{for every ordered pair }i,j .
   \end{array}                                                           \tag{1}
   \]
   The middle line is the kernel projection of \(s_i-z\).
   The last uses [Popa's convention](../audits/literature/Pop14/Yin_U001.md#local-inputs-for-relative-independence) and includes \(i=j\).
4. For any countable list of affiliated coefficients in \(M\), let \(E\) be its unital complex star-regular closure followed by rank closure.
   On a dense \(G_\delta\) set in the product of the prescribed unitary groups all ranks with coefficients in \(E\) agree simultaneously with \(\rho_B\).
   This holds in norm and in measure.
   The matching of evaluations extends to a rank-preserving star isomorphism of their generated star-regular closures and of the corresponding rank closures, fixing \(E\).

In particular, in any \(\mathrm{II}_1\) factor, finitely many given unitaries with diffuse scalar laws can be conjugated individually by unitaries arbitrarily close to the identity in norm to attain every free rank over any such \(E\) at once.
Their individual spectral laws are unchanged.

### A test without restricting the conjugacy classes

Allow the letter values to range over all \(x_i\in\mathcal U(Q_i)\).
The first line of (1) is still necessary.
Given that line, the following configuration always precludes equality even on scalar quadratic polynomials.

There are projections \(q\in Q_i,\ d\in D_j\), a corner embedding with partial isometry \(w\in qMd\) as in the last line of (1) with the nonembedding negated, and \(a\in Q_j\) such that
\[
                   a w^*w\ne0,\qquad q a=0\quad\text{if }i=j.       \tag{2}
\]
When \(i\ne j\) one may take \(a=I\).

If **no \(Q_i\) has a nonzero abelian central summand**, properties 1, 2 and 4 for these unrestricted unitary tuples are equivalent to just the first and last lines of (1).
In property 4 use the tuples of letter values themselves.
Under the first and last lines, even the restricted properties hold for some choice of \(s_i\), without an additional assumption on \(Q_i\).

## Argument

### Necessity on the full unitary groups

If \(B_i\ne D_i\), choose a nonzero \(d\in D_i\) with \(E_{B_i}(d)=0\) by subtracting an expectation.
The commutator \([x_i,d]\) is always zero internally.
In the reduced tree the two products are orthogonal with squared norms \(\tau(d^*d)\) by the [reduced word rule of C839](Yin_C_A0839_v1.md#a-loop-and-a-graph).
Their difference has positive rank, forcing \(B_i=D_i\) under property 2.

Assume those equalities.
In (2) put \(r=w^*w\), and let \(\psi:qQ_iq\to dD_jd\) denote the given embedding.
For any internal values,
\[
           w^*x_i w=r\psi(q x_i q)=\psi(q x_i q)r,\qquad
                   [w^*x_i w,\ r a^* x_j a r]=0 .                  \tag{3}
\]
Indeed \(\psi(q x_i q)\) commutes with \(r\) by intertwining and with \(a,x_j\) by membership in \(D_j\).

In the Haar tree, use the [quadratic calculation of C1009](Yin_C_A1009_v1.md#a-quadratic-obstruction-even-on-a-single-leaf) with \(Y=x_i,\ Z=x_j\).
It uses only commutation with their own edges, centering there, the reduced word rule and the two second moments \(b_i,b_j\), now both \(I\).
In particular when \(i=j\), (2) centers \(w a^*,a w^*\) over \(D_i\).
The products in the commutator are orthogonal, and the first has squared norm
\[
               \tau\!\left(E_{D_j}
                 (a w^* E_{D_i}(ww^*) w a^*)\, a r a^*\right)>0
\]
since \(ar\ne0\), as in that calculation.
Thus (3) contradicts property 2.

If \(Q_i\) has no nonzero abelian central summand, any embedding into \(D_i\) gives (2).
As in C1009, shrink its source projection to a nonzero \(q\) equivalent in \(Q_i\) to a projection orthogonal to it.
Cut the intertwiner on the left by \(q\), and the homomorphism to that corner with target unit the image of \(q\).
Faithfulness on the range survives restriction.
Take \(a=I-q\) if \((I-q)r\ne0\), and otherwise take the partial isometry sending \(q\) to its orthogonal equivalent.
For different indices no shrinking is needed.
This proves the stated necessary conditions on the full groups.

### Conjugacy classes

For prescribed classes, property 2 implies the first line of (1) by the same argument.
For a central unitary \(z\) of \(D_i\), the rank of \(x_i-z\) in the Haar tree is full by the diffuse independent marginal, or by [C1008](Yin_C_A1008_v1.md#data-and-comparison).
For every internal conjugate its nullity is the trace of \(1_{\{s_i=z\}}\) since \(v_i\) commutes with \(z\).
This gives the second line.
It implies that the active projection of [C1009](Yin_C_A1009_v1.md#internal-conjugation-and-the-reduced-evaluation) for the singleton \(\{s_i\}\) is \(I\).
On its complement \(s_i\) is central in \(Q_i\), so there it coincides with a central unitary of \(D_i\) obtained by extending that part by the identity.
In particular no \(Q_i\) has an abelian central summand of positive trace.
The preceding necessity proof therefore gives the last line even with the prescribed classes, since (3) vanishes on the full groups.

Conversely under (1), [C1009](Yin_C_A1009_v1.md#the-criterion) with \(S_i=\{s_i\}\) has all active projections equal to \(I\).
It gives simultaneous agreement for conjugation with the reduced tree whose leaves are \(W^*(D_i,s_i)\).
The reduced rank on the indicated words in the \(s_i\) equals \(\rho_B\) by [C1008, (2)](Yin_C_A1008_v1.md#data-and-comparison) since the second line of (1) makes every conditional mass zero.
Equality of the matrix ranks gives the isomorphisms of property 4 by the [regular graph argument of C1009](Yin_C_A1009_v1.md#simultaneous-attainment), now matching words with those of the Haar tree.
This proves 4.
The implications \(4\Rightarrow1\Rightarrow2\) use the finite lists in each matrix and the upper bound by greatestness.
For the factor consequence use \(Q_i=M,\ B_i=\mathbb C I\).
No nonzero corner embeds in the scalars and the middle line of (1) is ordinary diffuseness.

### Choosing the spectral laws

Assume only the first and last lines of (1).
By [the halving construction in C1004](Yin_C_A1004_v1.md#corners-and-the-simultaneous-single-occurrence), \(Q_i\) has no nonzero abelian projection.
Inside it choose successive dyadic partitions by equivalent projections, each partition refining the last.
At each stage halve one piece and transport the halves to all the other pieces.
For each projection at level \(l\) its expectation onto \(D_i\) is \(2^{-l}I\), since the pieces are equivalent by partial isometries commuting with \(D_i\) and sum to the identity.
Using the left endpoints of the dyadic intervals on these projections gives a norm convergent sequence with limit \(h_i\).
Its spectral measure paired with each positive \(d\in D_i\) is Lebesgue measure times \(\tau(d)\), by continuous functions and the Riemann sums.
Consequently \(s_i=\exp(2\pi\mathrm i h_i)\) has conditional Haar law and [C1007, (1)](Yin_C_A1007_v1.md#conditional-atoms) gives the middle line of (1).

This proves the assertion about some choice of classes, hence also the pointwise supremum for the full groups.
For simultaneous attainment by the full groups use [the product argument of C1009](Yin_C_A1009_v1.md#simultaneous-attainment) with all \(p_i=I\) and the given coefficient list.
That proof optimizes every polynomial on the unitary groups themselves and applies since the required small partitions have just been constructed.
Inverse letters are adjoints on these groups.
The closure statement follows as above.
This completes the proof.

## Current assessment

[Selected decision](#decision-reviewed-prescribed-laws)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T19:03 |
| status | open |
| reason | The interaction of the conditional spectral restriction with internal intertwiners needs review for both variable domains. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence of full rank realization, the quadratic test, the three conditions and simultaneous attainment on the classes. The obstruction, sufficient condition and case with no abelian summands for the whole groups. |
| argument | [Argument](#argument) | Commutator tests, conditional atoms, the two reduced evaluations, dyadic construction and passing to all tuples and closures. |
| dependency | [C1003](Yin_C_A1003_v1.md#the-ambient-rank-comparison) | The greatest rank with the prescribed commutations. |
| dependency | [C1008](Yin_C_A1008_v1.md#data-and-comparison) | Agreement on all word matrices for the atomless marginal laws. |
| dependency | [C1009](Yin_C_A1009_v1.md#the-criterion) | Internal conjugation, the proof by quadratic identities and the passage to simultaneous ranks. |
| dependency | [C839](Yin_C_A0839_v1.md#a-loop-and-a-graph) | Reduced tree trace. |
| dependency | [Pop14](../audits/literature/Pop14/Yin_U001.md#local-inputs-for-relative-independence) | Corner embedding convention. |
| dependency | [C1004](Yin_C_A1004_v1.md#corners-and-the-simultaneous-single-occurrence) | Existence of refining dyadic partitions in the prescribed subalgebras. |
| dependency | [C1007](Yin_C_A1007_v1.md#conditional-atoms) | Test by maximal dyadic masses. |

### Decision reviewed-prescribed-laws

| Field | Value |
| --- | --- |
| date | 2026-12-20T19:08 |
| status | proved |
| reason | The linear tests first force the full commutant and exclude all central equality events. The quadratic witness then detects exactly the remaining obstruction, including for repeated letters. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence of full rank realization, the quadratic test, the three conditions and simultaneous attainment on the classes. The obstruction, sufficient condition and case with no abelian summands for the whole groups. |
| argument | [Argument](#argument) | Commutator tests, conditional atoms, the two reduced evaluations, dyadic construction and passing to all tuples and closures. |
| dependency | [C1003](Yin_C_A1003_v1.md#the-ambient-rank-comparison) | The greatest rank with the prescribed commutations. |
| dependency | [C1008](Yin_C_A1008_v1.md#data-and-comparison) | Agreement on all word matrices for the atomless marginal laws. |
| dependency | [C1009](Yin_C_A1009_v1.md#the-criterion) | Internal conjugation, the proof by quadratic identities and the passage to simultaneous ranks. |
| dependency | [C839](Yin_C_A0839_v1.md#a-loop-and-a-graph) | Reduced tree trace. |
| dependency | [Pop14](../audits/literature/Pop14/Yin_U001.md#local-inputs-for-relative-independence) | Corner embedding convention. |
| dependency | [C1004](Yin_C_A1004_v1.md#corners-and-the-simultaneous-single-occurrence) | Existence of refining dyadic partitions in the prescribed subalgebras. |
| dependency | [C1007](Yin_C_A1007_v1.md#conditional-atoms) | Test by maximal dyadic masses. |
| review | [R968](../audits/reviews/Yin_R_A0968_v1.md#finding) | All claims for prescribed classes, the consequence in factors and both the necessary and sufficient statements for whole unitary groups. |
