---
author: Yin
---

# Rational values on a full Bernoulli partition with control of all inverse domains

I obtained this project deduction for Yin on 29 December 2026 UTC for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
In [C2309 v2](Yin_C_A2309_v2.md#three-cycles-of-time-positions) the desired time orbits can be recognized by reading one more gap on each track.
This permits ordinary inverses throughout once the input projection is available.
A separate pair of free products removes the auxiliary corner.

## Statement

Let \(\mathcal A(G)\) be either the division closure \(D_{\mathbb Q}(G)\) or the star-regular closure \(R_{\mathbb Q}(G)\) of \(\mathbb QG\) in the affiliated algebra for left convolution.
Use the same choice throughout.
The first allows inversion of actual affiliated units, the second also allows relative inverses.
The trace is the regular probability trace.

Suppose a countable group \(P\) has a projection of trace \(1/2\) in \(\mathcal A(P)\).
Consider a finite or countable list of sequences \((r_{hj})_{j\ge0}\) of rationals satisfying, for each \(h\),
\[
 \begin{split}
     r_{hj}&=a_{hj}/b_{hj},\qquad a_{hj}\in\mathbb Z,\quad b_{hj}\in\mathbb N_{>0},\\
     \log_2(2+|a_{hj}|+b_{hj})&=O_h(2^{\gamma_h j}),\qquad
                  0<\gamma_h<1/(1-10^{-9}).                           \tag{1}
 \end{split}
\]
There is a single finitely generated group \(G\) with independent commuting fair projections \(b_i\) in \(\mathcal A(G)\) for \(i\in\mathbb Z\), such that
\[
  E_j=(1-b_1)\cdots(1-b_j)b_{j+1},\qquad
  \tau(E_j)=2^{-j-1},\qquad
  \boxed{\quad X_h=\sum_{j\ge0} r_{hj} E_j\in\mathcal A(G).\quad}      \tag{2}
\]
The partition sums to the identity.
Each sum denotes one scalar affiliated operator with the exact displayed values, given by a finite expression.
In the regular case every relative inverse can be confined to copies of the input expression for the half projection.
If \(P\) is torsion-free, \(G\) can be taken torsion-free.

One may prescribe a countable group \(K\) of motions of the bits, allowing a kernel of the action.
Each element permutes indices and may interchange the two outcomes at any prescribed indices, compatibly with the group law.
Then \(K\) embeds in \(G\), acting by these conjugations.
The torsion-free conclusion assumes \(K\) torsion-free as well.

Suppose \(P,K\) are torsion-free and recursively presented, with computable bit actions on their specified generators.
If the sequences of pairs in (1) are uniformly computable, the conclusion holds on the single universal finitely presented torsion-free group of [C1093](Yin_C_A1093_v1.md#statement).
In particular no uniform input of growth constants in (1) is required.

## Argument

### Input matrices and finite operations

For one row \(h\), use [C2307](Yin_C_A2307_v1.md#decision-reviewed-rational-corners) at each pair of integers.
With its notation for the size \(N_j\) and number \(n_j\) of equal outputs we get
\[
       \log_2 N_j=O_h(1+j),\qquad
       \log_2(N_j/n_j)\le(1-10^{-9})\gamma_h j+O_h(1).
\]
Thus the hypotheses of [C2309 v2](Yin_C_A2309_v2.md#statement) hold.
They include the simultaneous three-term bounds in rows and columns, injectivity, and the precise scalar inverse corner.
For the moment fix a row and omit \(h\).

We examine that construction with the half projection given as an input.
The division closure is closed under adjoints by taking adjoints through expressions.
Taking a matrix inverse of an actual unit uses only actual scalar inverses by [Gram elimination](Yin_C_A0132_v1.md#argument).
Indeed the leading column systems of an injective square matrix have zero kernel, so their Gram matrices are invertible in the affiliated algebra.
Successive scalar Schur pivots of the full Gram matrix are then units.
Multiplication of its inverse by the adjoint gives the required inverse.
For a corner unit \(Y\) on a known projection \(p\), use \(p(Y+1-p)^{-1}p\).

The bit comparison in [C2202 (3)](Yin_C_A2202_v1.md#reading-a-comparison-on-a-common-corner) uses an actual inverse at the next disagreement.
The first return calculations in [C2309 v2](Yin_C_A2309_v2.md#reading-a-list-from-first-returns) likewise use units on the common corner \(C\).
At a stop, evaluation of an independent power and its adjoint needs only the indicated products of these returns.
Every Boolean test using the independent infinite cyclic generator \(z\) uses the unit \(z-1\).
Thus the address units, the lists, the gap-dependent choices of instruction and the final indicator selecting a progression all use just the permitted operations.
We still need the register inverse in (5) there and the inverse of the computed operator before (6).

### Recognizing a complete time orbit

Keep the notation of [C2309 v2 (4)–(6)](Yin_C_A2309_v2.md#three-cycles-of-time-positions) for a single progression.
On the joint initial markers, read the index gap \(m\) and on each of the three time tracks read two consecutive gaps \(g_i,h_i\).
In fact the first return \(W_1\) on a track takes its initial marker to the next one.
If \(A_a\) reads \(a^{g_i}\) for an independent letter \(a\), then \(W_1^* A_a W_1\) reads \(a^{h_i}\).
To see this, restrict to a specified pair of gaps.
The return on the input applies the shift through \(1+g_i\) positions and the adjoint undoes it after the evaluation, leaving just the second power.
As the word in the table construction one may therefore take an ordered product of seven independent free letters raised to these seven exponents.
The distinct words still give a free list of conjugates of a fresh letter.
The table factor may be adjoined independently of the data and the tracks.
This realizes every Boolean test on these seven gaps.

In track \(i\) of length \(L_i=m-4+i\), there is exactly one mark between positions one and \(L_i\) precisely if
\[
             g_i+1\le L_i,\qquad g_i+h_i+2>L_i .
\]
Under these three tests the joint pattern lies in the prescribed orbit precisely if the three congruences \(t\equiv g_i\bmod L_i\) have a simultaneous solution.
The orbit starts with all three marks at position one and advances them by one at every step.
Both requirements and retention of \(m\) give a single test.
Together with the initial markers and \(C\), it yields the projection
\[
                               D=\sum_m D_m
\]
from the time calculation.
This is the whole orbit test, independent of all address bits.

Write \(A_i=S R_i(1-Q_*)\) for the register advance in color \(i\), now \(1\le i\le5\).
The projections \(D_m\) reduce all the entries used in that calculation and \(A_i^{T_m}=0\) on each \(D_m\).
Use \(I-D A_i D\), with the usual diagonal amplification of projections.
Its kernel is zero since it is the identity off \(D\) and has a finite geometric inverse on each \(D_m\).
This gives an actual affiliated inverse by finiteness.
In (5) there, use this inverse and cut the whole result on both sides by \(D\), calling the result \(B'\).
It agrees with the prescribed padded matrix on each start and is zero elsewhere.
The projection \(J=DP_*\) onto those starts is already available.
Since each padded matrix is injective in its faithful representation, \(B'+1-J\) has zero kernel by the same orthogonal decomposition.
Use
\[
                         J(B'+1-J)^{-1}J
\]
for the inverse in the compression (6).
The original proof now applies to the address cut without change.
In particular no bound uniform in \(m\) on the inverses is needed.
All newly used inverses are of actual units.

### Removing both cuts

The preceding expressions give \(C\), the bits compressed to \(C\) and the desired diagonal sum compressed further by the bit at zero.
All these **outputs** are affiliated with the original subgroup of site lamps.
This follows from their exact descriptions by diagonal events, even when the expressions computing them use many other group letters.
Write \(u_i\) for the uncompressed first-disagreement events on the ordinary pairs of streams.
On the two spare sites put \(C=(1-p_0)p_1\), where \(p_0,p_1\) are the copies of the input half projection.
Thus the outputs of the construction are
\[
             C,\quad C u_i,\quad C u_0
                          \sum_{j\ge0} r_j(1-u_1)\cdots(1-u_j)u_{j+1}.
\]

Prepare a common group with the ordinary site lamps, two spare factors \(P*P\), and the action of \(K\) on the ordinary streams.
The first copies of \(P\) in the two free products serve as the spare sites.
The signed action lifts to actual site permutations by carrying whole pairs of streams to pairs and exchanging the streams for reversed outcomes.
Include also a separate free letter acting by exchange at bit zero.
Take the semidirect product with the free product of \(K\) and this infinite cyclic group, acting trivially on the spare factors.
This gives the required copy of \(K\).

Use the countable restricted direct sum of this group and the separate constructions for all rows, with new HNN letters identifying the original site subgroup of each row with the common site subgroup.
These are isomorphisms of the direct sums of copies of \(P\), including the spare sites.
As in [C2309 v2](Yin_C_A2309_v2.md#operations-and-groups) the base embeds, torsion-freeness is preserved for torsion-free inputs and the tracial affiliated operations agree on subgroups.
Conjugation therefore puts every indicated output on the same sites.
Adding the conjugate of the last output by the exchange at zero removes \(u_0\) from that formula.

For a spare factor, let \(p,q\) be the two free copies of the half projection and put
\[
          B=(1-p)(2q-1)p+p(2q-1)(1-p).
\]
By the [two free copies calculation in C491](Yin_C_A0491_v1.md#a-bit-and-its-two-directions), \(B\) is a unit.
Indeed \((2p-1)(2q-1)\) has all nonzero moments zero by freeness, and \(B^2\) has the distribution of \(\sin^2\theta\) for uniform angle.
The identity \(Bp=(1-p)B\) gives \(BpB^{-1}=1-p\).
These two independent changes of spare value commute with every ordinary stream event.
For each output now of the form \(CY\), sum its four conjugates by the products of the chosen \(B\)'s over the subsets of spare factors.
The result is \(Y\) since the four spare patterns partition the identity.
This reasoning applies to affiliated diagonal sums by the independent product representation.
In particular it gives \(b_i=u_i\) and (2) on the full algebra.
The law follows since each stream pair has probability zero of permanent agreement and the two first outcomes are equiprobable.

### Groups and effective choices

In the countable case a last free list construction puts the whole group inside a finitely generated one.
For an enumeration of its elements \(k_i\), take a direct product with the free group on \(a,x\), set \(c_i=a^i x a^{-i}\) and identify \(c_i\) with \(k_i c_i\) by a single HNN letter.
The lists are free by reduction and projection onto the free group, as in [C2309 v2](Yin_C_A2309_v2.md#reading-a-list-from-first-returns).
The two free generators and this letter generate a group containing each \(k_i\).
The same normal form argument preserves torsion-freeness.

For the effective assertion, use the countable construction before this last step.
There is one finite input expression for the half projection.
All operation tables are effective once the progression parameter and the retained range have been specified.
In particular the new test examines finitely many residues for a given \(m\).

To avoid uniform choices of growth constants, carry out the construction for every pair of a row and a candidate progression parameter \(d>4\), meaning the integer called \(D\) in the allocation in C2309 v2.
Use every residue modulo \(d\).
Retain only \(m\ge5\) for which the address dimension suffices and each of the five explicit instruction counts fits the time orbit.
These are computable tests.
First compute the matrices with signed lists by C2307 and the enumeration of certificates in C2309 v2.
If the address count suffices, pad and route the matrix, count the steps and then decide whether to retain \(m\).
The list entries for skipped cases may be filled with identities and their orbit test returns zero.
Only retained cases are used in each compression, and this calculation works even if none are retained.
For each row, some \(d\) has only finitely many skipped cases by (1) and the bounds of C2309 v2.
Choose that construction for the row and add the finitely many omitted terms directly using the individual projections.
This choice only establishes existence of an expression in the already constructed group.

All site groups, free products, actions, identifications and HNN relations can now be enumerated uniformly.
For a map between lamp sums it suffices to list the identifications on the specified lamp generators.
In particular no decision of the word problem is needed.
This gives a countably generated recursively presented torsion-free group, which embeds into the stated universal group by C1093.
Right cosets preserve the traces and all the affiliated operations on passing to that group.

## Current assessment

[Selected decision](#decision-reviewed-full-partition)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T11:03 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Countable simultaneous rational sequences, full partition, allowed operations, prescribed motions and the recursive version. |
| argument | [Argument](#argument) | Recognition by two gaps, actual inverses by identity padding, transport of the diagonal outputs, removal of spare sites and uniform enumeration. |
| dependency | [C2307](Yin_C_A2307_v1.md#decision-reviewed-rational-corners) | Computable sparse matrices with the stated rational output and growth bounds. |
| dependency | [C2309 v2](Yin_C_A2309_v2.md#decision-reviewed-return-corners) | Site actions and HNN embeddings, table identities, bit allocation, time computation and compression on the initial event. |
| dependency | [C132](Yin_C_A0132_v1.md#argument) | Gram elimination of actual matrix inverses over the scalar division closure. |
| dependency | [C2202](Yin_C_A2202_v1.md#reading-a-comparison-on-a-common-corner) | Actual inverse in the calculation of the first disagreement. |
| dependency | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Free-product unit interchanging the two values at each spare site. |
| dependency | [C1093](Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | Single universal group for countably generated recursively presented torsion-free groups. |

### Decision reviewed-full-partition

| Field | Value |
| --- | --- |
| date | 2026-12-29T11:07 |
| status | proved |
| reason | The first two marked positions on each track select exactly the full time orbit, so identity padding gives two genuine inverse domains. The free spare-site similarities remove the corner without changing the displayed values. R2280 also checks the common group and the effective construction with no uniform choice of growth constants. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Countable simultaneous rational sequences, full partition, allowed operations, prescribed motions and the recursive version. |
| argument | [Argument](#argument) | Recognition by two gaps, actual inverses by identity padding, transport of the diagonal outputs, removal of spare sites and uniform enumeration. |
| dependency | [C2307](Yin_C_A2307_v1.md#decision-reviewed-rational-corners) | Computable sparse matrices with the stated rational output and growth bounds. |
| dependency | [C2309 v2](Yin_C_A2309_v2.md#decision-reviewed-return-corners) | Site actions and HNN embeddings, table identities, bit allocation, time computation and compression on the initial event. |
| dependency | [C132](Yin_C_A0132_v1.md#argument) | Gram elimination of actual matrix inverses over the scalar division closure. |
| dependency | [C2202](Yin_C_A2202_v1.md#reading-a-comparison-on-a-common-corner) | Actual inverse in the calculation of the first disagreement. |
| dependency | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Free-product unit interchanging the two values at each spare site. |
| dependency | [C1093](Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | Single universal group for countably generated recursively presented torsion-free groups. |
| review | [R2280](../audits/reviews/Yin_R_A2280_v1.md#finding) | Independent inspection of both closures, the recognition and compression calculations, the common group, and all effective choices. |
