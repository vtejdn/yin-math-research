---
author: Yin
---

# Ranks near a marked group and evaluation of a localization

In passing from [A0004](../tasks/Yin_T_A0004_v2.md#contract) to [A0001](../tasks/Yin_T_A0001_v1.md#contract), one wants to know what rational identities survive a marked limit.
Even if the group at the limit has integral ranks, a rank could in principle drop by a positive integer.
We separate continuity from integrality by two properties of one ring.
We also give a criterion at a single group involving [the closure equality in A0003](../tasks/Yin_T_A0003_v3.md#contract).

A strategic investigation for Yin on 16 December 2026 UTC proposed using the formal localization at the limit, evaluation on nearby recursive presentations modulo ranks tending to zero, and complementary idempotents.
The construction below uses one finitely presented group for all coordinates.
Compare the [rank ultraproduct in Jaikin-Zapirain and López-Álvarez](../audits/literature/JZLA20/Yin_U001.md#approximation-proof) and the [single relation in C772](Yin_C_A0772_v1.md#statement).
The ranks here need not have simultaneous limits.

## Statement

Fix a finitely generated torsion-free marked group \(G\) on \(d\) letters.
Work in the space of all torsion-free groups on \(d\) marked generators, with repetitions allowed and basic neighborhoods given by finitely many word tests.
Write \(k=\mathbb Q\) or \(\mathbb C\), fixed throughout.
Use the left regular representation, group trace summed on matrix diagonals, affiliated algebra \(U_G\), scalar division closure \(D=D_k(G)\) and actual regular closure \(R=R_k(G)\) of \(kG\) inside \(U_G\).
Write \(\operatorname{rk}_G\) for actual rank, the trace of the range projection.
Rank continuity at \(G\) means continuity **there** on the indicated marked space, separately for every fixed matrix over the free group ring on the \(d\) letters with coefficients in \(k\).

Use [Chiodo's finitely presented torsion-free group](../literature/pdf/Chi14--arxiv-v4.pdf#page=6) \(V\) containing every countably generated recursively presentable torsion-free group.
For \(s\in V^d\) write \(H_s\) for the subgroup with that marking.
In limits \(H_s\to G\) always allow all tuples in each neighborhood, including those realizing \(G\) itself.
Define
\[
   \mathcal U=\prod_{s\in V^d} U_V\ \Big/\,
      \{(x_s):\operatorname{rk}_V x_s\longrightarrow 0
                                      \text{ as }H_s\to G\}.
\]
Let \(\Sigma\) consist of square matrices over \(kG\) invertible in \(U_G\), and use the formal universal localization of [C772](Yin_C_A0772_v1.md#evaluation-and-the-radical),
\[
                  B=(kG)_\Sigma,\qquad \theta:B\twoheadrightarrow D,
                            \qquad J=\ker\theta .
\]
Let \(\mathsf A_{\rm fp}\) and \(\mathsf A\) denote complex strong Atiyah in the finitely presented and the unrestricted torsion-free classes, respectively.

1. Evaluation of words on the tuples induces a homomorphism \(\psi:B\to\mathcal U\).
   Write \(A=\psi(B)\).
   Then \(\theta\) factors through a surjection \(A\to D\) whose kernel \(I\) is contained in the Jacobson radical of \(A\).
   For any matrix \(F\) over \(B\) and any representatives \(F_s\) of \(\psi(F)\),
   \[
                 \liminf_{H_s\to G}\operatorname{rk}_V F_s
                                        \ge\operatorname{rk}_G\theta(F).       \tag{1}
   \]
   Moreover
   \[
        A\text{ is von Neumann regular}
         \quad\Longleftrightarrow\quad
        D=R\text{ and rank continuity holds at }G .                              \tag{2}
   \]
   In particular \(D=R\) and \(J\) nil suffice for rank continuity.
   Nil here means every element is nilpotent.

2. For a fixed \(m\)-by-\(n\) word matrix \(X\) admitting a matrix \(Y\) over \(B\) with \(\theta(XYX)=\theta(X)\), put \(F=X-XYX\), using \(X\) for its image in \(B\).
   For every sequence \(H_{s_i}\to G\),
   \[
          \limsup_i\operatorname{rk}_V F_{s_i}
             \ \ge\ \limsup_i\operatorname{rk}_{H_{s_i}}X
                                  -\operatorname{rk}_G X .                      \tag{3}
   \]
   If \(D\) is a division ring, one can always choose \(Y\) so that equality holds for all such sequences.
   For this choice continuity of the rank of \(X\) at \(G\) is equivalent to \(\psi(F)=0\).
   In particular if \(D=R\), a positive jump for any \(X\) gives a selfadjoint element of \(J\) whose image in \(I\) is not nilpotent.

3. For either fixed \(k\), \(\mathsf A\) is equivalent to **locality of \(A\) for every \(G\)**.
   Here a nonzero unital ring is local if for each \(x\) at least one of \(x,1-x\) is a unit.
   Under \(\mathsf A_{\rm fp}\) we have, at any single \(G\),
   \[
        A\text{ regular}\quad\Longleftrightarrow\quad
        A\text{ a division ring}\quad\Longleftrightarrow\quad
        \text{rank continuity at }G.                                            \tag{4}
   \]
   Under the same assumption \(A\) embeds in the product of copies of \(D_k(V)\) modulo families vanishing on a neighborhood of \(G\).
   In that larger ring every element of \(A\) with nonzero image in \(D\) is invertible.
   If \(\mathsf A\) fails while \(\mathsf A_{\rm fp}\) holds, at some \(G\) there are \(a,1-a\) both nonunits in \(A\), both units in the larger ring, with \(a^2-a\in I\) also a unit there.

These criteria do not assume an implication from integrality of ranks at \(G\) to continuity.

## Argument

### Using one group of tuples

The marked subgroups \(H_s\) are dense by the [finite word test calculation of C447](Yin_C_A0447_v1.md#word-tests-and-traces).
Indeed for any list of equalities realized by a torsion-free marking take the universal torsion-free quotient of the presentation on those relators.
Its relators are computably enumerable by closing the normal subgroup also under \(w^n\mapsto w\) for \(n\ge1\).
This quotient maps onto the realizing group, so all the required inequalities hold too.
[Chiodo, Proposition 3.8 and Theorem 3.9](../literature/pdf/Chi14--arxiv-v4.pdf#page=5) give such groups inside \(V\).
Ranks computed on any subgroup agree with the ambient ranks by decomposition over right cosets, also for the regular operations.

The rank of every fixed word matrix is lower semicontinuous.
Indeed for a matrix \(W\) with \(n\) columns it is the supremum over positive \(l\) of
\[
          n-\operatorname{tr}\big((1-W^*W/c)^l\big),
\]
where \(c\) is greater than the square of the sum of absolute coefficients.
Use the spectral theorem and the finite list of word tests for each displayed trace.
Thus its upper limit at \(G\) can be computed using \(H_s\) alone.
In any neighborhood, a strict lower bound at any point holds on a relatively open set meeting this dense family.
In particular a discontinuity is witnessed by a sequence of tuples since the word tests are countable.

### Evaluating the localization

Rank is subadditive and cannot increase in products, so the defining families of rank tending to zero form a two-sided ideal stable under adjoint.
For any fixed rectangular size a matrix is zero in the quotient exactly when the ranks of its representatives tend to zero, by comparison with each entry and the sum of their ranks.
Hence choices of representatives affect all rank estimates by errors tending to zero.
The ring \(\mathcal U\) is nonzero by density.
It has proper involution by
\[
                \operatorname{rk}((x_s^*x_s)^l)=\operatorname{rk}(x_s)
                           \qquad(l\ge1).                                      \tag{5}
\]
This follows from the support of a positive affiliated operator by spectral calculus.
In particular if \(x^*x\) is nilpotent in \(\mathcal U\) then \(x=0\).

Every true word relation at \(G\) holds throughout some neighborhood, giving \(kG\to\mathcal U\).
For \(Q\in\Sigma\) of size \(q\), the ranks of its word evaluations \(Q_s\) tend to \(q\) by lower semicontinuity.
The affiliated relative inverses of \(Q_s\) give an inverse in the quotient, since the two product defects have rank \(q-\operatorname{rk} Q_s\).
This defines \(\psi\), preserving the involution since \(\Sigma\) is closed under adjoints.

As in [C772, (2)–(3)](Yin_C_A0772_v1.md#evaluation-and-the-radical), for any \(F\) take
\[
                F=C+P Q^{-1}T,\qquad
                W=\begin{pmatrix}Q&T\\-P&C\end{pmatrix},
                  \qquad Q\in\Sigma ,
\]
with group ring blocks.
Elimination gives
\[
         \operatorname{rk}_V F_s=\operatorname{rk}_{H_s} W-q+o(1),
       \qquad \operatorname{rk}_G\theta(F)=\operatorname{rk}_G W-q .              \tag{6}
\]
For the first formula use block unipotent multipliers with \(P_s Q_s^\dagger\) on the left and \(-Q_s^\dagger T_s\) on the right, where the dagger denotes the relative inverse.
They are invertible at every coordinate and give \(\operatorname{diag}(Q_s,F_s)\) modulo matrices tending to zero in rank, by the identity in the quotient.
The second formula is exact.
This proves (1) and \(\ker\psi\subseteq J\).
Thus \(I=\psi(J)\) and \(A/I=D\).
By C772, any square matrix over \(B\) evaluating to an affiliated unit is invertible over \(B\).
The same holds for \(A\) by lifting the entries.
In particular \(1-yx\) is a unit for every \(x\in I,y\in A\), proving the radical assertion.

### Complementary idempotents

If ranks are continuous at \(G\), (6) gives convergence to the actual ranks over \(B\), so \(I=0\).
The same vanishing holds if \(J\) is nil, since for \(j\in J\) its element \(j^*j\) is nilpotent and (5) applies.
If \(D=R\) as well, in either case \(A\) is regular.

Conversely, if \(A\) is regular then \(I=0\).
For \(x\in I\) take \(xyx=x\), so \(x(1-yx)=0\) with the second factor a unit.
Thus \(D=A\) under the quotient map, and is regular with its inherited proper involution.
By the [relative inverse property](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) it contains \(R\).
The reverse inclusion always holds, since the relative inverse of an affiliated unit is its inverse.

Identify \(A\) with \(D=R\) for this direction.
For an idempotent \(E\) of size \(m\) over \(A\), arbitrary representatives satisfy
\[
        \operatorname{rk}_V E_s+\operatorname{rk}_V(1-E_s)
                    \le m+\operatorname{rk}_V(E_s-E_s^2)=m+o(1) .               \tag{7}
\]
Indeed the product of two matrices through \(m\) coordinates has rank at least the sum of their ranks minus \(m\), by restricting the first map to the image of the second on affiliated columns.
The two actual ranks at \(G\) sum to \(m\), since the idempotent and its complement split that module.
Consequently (1) and (7) force convergence of both ranks.
One cannot in general add upper limits of ranks as if they were limits.

For a word matrix \(X\) take a rectangular inner inverse \(Y\) in \(A\), so \(XYX=X\).
It exists by matrix regularity with the positive definite involution inside \(U_G\), using a square padding if needed.
Then \(XY\) is idempotent.
At each coordinate the rank of \(X_sY_s\) is at most that of \(X_s\) and falls short by at most the rank of \(X_s-X_sY_sX_s\), which tends to zero.
The same comparison is exact at \(G\).
Thus the ranks of \(X_s\) converge to \(\operatorname{rk}_G X\).
The density argument extends this conclusion to the full marked space, proving (2).

### A single defect

Return to the setting of (3) without assuming regularity of \(A\).
The actual matrix \(\theta(XY)\) is idempotent with the same image as \(\theta(X)\).
Apply (1) to \(1-XY\), whose actual rank is \(m-\operatorname{rk}_G X\).
Using the same product inequality as in (7) gives
\[
       \operatorname{rk}_V F_s
          \ge \operatorname{rk}_{H_s} X
                          +\operatorname{rk}_V(1-X_sY_s)-m-o(1),
\]
which proves (3).
If \(D=R\) there is always an inner inverse at \(G\) to lift through \(\theta\).
A strict rank jump gives a tuple sequence for which \(\psi(F)\ne0\).
Some entry \(j\in J\) has nonzero image.
Now \(j^*j\) gives the asserted selfadjoint element by (5).

If \(D\) is a division ring, then \(D=R\) and Gaussian elimination identifies matrix rank over \(D\) with actual rank over \(U_G\), since the same operations reduce the matrix to a zero-one diagonal over both.
For \(l=\operatorname{rk}_G X\) move an invertible \(l\)-by-\(l\) submatrix \(Q\) to the upper left by permutations.
Such a minor is obtained by taking \(l\) independent columns and then \(l\) independent rows of those columns, using equality of row and column ranks by elimination.
Use
\[
                X=\begin{pmatrix}Q&T\\P&C\end{pmatrix},
        \qquad Y=\begin{pmatrix}Q^{-1}&0\\0&0\end{pmatrix}
\]
in these orderings, allowing \(l=0\).
This gives \(\theta(XYX)=\theta(X)\) since the actual Schur complement has rank zero.
The defect \(F\) has the single possibly nonzero block \(C-PQ^{-1}T\).
The block calculation (6) gives
\[
                \operatorname{rk}_V F_s=\operatorname{rk}_{H_s} X-l+o(1).
\]
This proves the equality and the individual test.
For example the [base jump of C809, (3)](Yin_C_A0809_v1.md#statement) for \(L_i\to\infty\), \(\delta_i\to\delta>0\) and torsion-free original groups gives an upper limit at least \(13\delta/16\) for the ranks of one defect over \(J\) when \(D=R\) at that limit.
Here one first approximates the strict rank lower bounds by tuples in \(V\), whether or not the given sequence itself embeds in \(V\).

### Locality and the finitely presented assertion

The unit test after (6) shows that \(A\) is local exactly when \(D\) is local.
When group ring matrices have integral ranks over the fixed \(k\), all projection traces over the regular closure are integers by [C399 v4, (8)](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures).
In particular every nonzero element of the regular closure has full left and right supports, since they have equal positive trace at most one.
Its relative inverse is its inverse.
Every regular expression can therefore be evaluated in \(D\), treating the relative inverse of zero separately.
Thus \(D=R\) is a division ring.
This proves the implication from \(\mathsf A\) to the stated locality condition for either coefficient choice.

If \(\mathsf A\) fails then [C248 v2, assertion 2](Yin_C_A0248_v2.md#statement) gives a finitely generated torsion-free \(G\) with a projection \(e\) of trace \(1/2\) in \(D_{\mathbb Q}(G)\subseteq D\).
Neither \(e\) nor \(1-e\) is a unit, proving the converse.

Under \(\mathsf A_{\rm fp}\) the group \(V\) has integral ranks, so \(D_k(V)\) is a division ring.
Each element of \(A\) can be represented by elements of that division ring, using relative inverses of the word matrices at each coordinate.
These inverses over the regular ring persist under the embedding into \(U_V\).
For such scalar families tending to zero in rank means vanishing on a neighborhood, since each nonzero element has rank one.
Thus \(A\) is contained in the indicated product quotient.
For any \(x\in A\) with nonzero image in \(D\), (1) implies its coordinates are nonzero throughout some neighborhood, so \(x\) is a unit in that product quotient by taking inverses there.
If \(\mathsf A\) fails choose \(G,e\) as above and lift \(e\) to \(a\in A\).
Both \(a\) and \(1-a\) are such units and neither is invertible in \(A\).
Their negative product \(a^2-a\) is another unit in the product quotient, with image zero in \(D\).

Finally continuity at \(G\) under \(\mathsf A_{\rm fp}\) forces integral ranks at \(G\) by density and integrality on \(V\).
Hence \(D\) is a division ring and continuity gives \(A=D\) by (6).
A division ring is regular, and (2) supplies the last implication of (4).

## Current assessment

[Selected decision](#decision-reviewed-evaluation-near-the-limit)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T17:02 |
| status | open |
| reason | The comparison of rank limits, the algebraic criteria and the application to the two torsion-free classes await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The evaluation ring, regularity and locality tests, a single defect and consequences under the finitely presented conjecture. |
| argument | [Argument](#argument) | Tuple density, lower limits, complementary idempotents, prescribed minors and the half projection. |
| dependency | [C447](Yin_C_A0447_v1.md#word-tests-and-traces) | Recursive realization of consistent finite word tests and lower semicontinuity. |
| dependency | [Chiodo](../literature/pdf/Chi14--arxiv-v4.pdf#page=5) | Proposition 3.8 and Theorem 3.9 for the fixed universal finitely presented torsion-free group. |
| dependency | [C772](Yin_C_A0772_v1.md#decision-reviewed-dyadic-classes) | Matrix fractions, image of the universal localization, involution and lifting of units. |
| dependency | [Jaikin-Zapirain](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Relative inverses inside the actual regular closure and matrix regularity. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Projection traces over the regular closure from the additive group of group ring ranks. |
| dependency | [C248 v2](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | A trace-half projection in the rational division closure of some finitely generated torsion-free group if A0001 fails. |
| dependency | [C809](Yin_C_A0809_v1.md#decision-reviewed-original-letters) | Quantitative jump for the original torsion-free markings in the example after (3). |
| support | [Jaikin-Zapirain and López-Álvarez](../audits/literature/JZLA20/Yin_U001.md#approximation-proof) | Comparison with the ultraproduct over a chosen sequence of marked groups. |

### Decision reviewed-evaluation-near-the-limit

| Field | Value |
| --- | --- |
| date | 2026-12-16T17:09 |
| status | proved |
| reason | The lower bound for each of two complementary idempotents forces convergence of their ranks. Lifting units transfers locality, and the trace-half projection detects its failure over either field. The independent review confirms the single defect test and the quotient construction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The evaluation ring, regularity and locality tests, a single defect and consequences under the finitely presented conjecture. |
| argument | [Argument](#argument) | Tuple density, lower limits, complementary idempotents, prescribed minors and the half projection. |
| dependency | [C447](Yin_C_A0447_v1.md#word-tests-and-traces) | Recursive realization of consistent finite word tests and lower semicontinuity. |
| dependency | [Chiodo](../literature/pdf/Chi14--arxiv-v4.pdf#page=5) | Proposition 3.8 and Theorem 3.9 for the fixed universal finitely presented torsion-free group. |
| dependency | [C772](Yin_C_A0772_v1.md#decision-reviewed-dyadic-classes) | Matrix fractions, image of the universal localization, involution and lifting of units. |
| dependency | [Jaikin-Zapirain](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Relative inverses inside the actual regular closure and matrix regularity. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Projection traces over the regular closure from the additive group of group ring ranks. |
| dependency | [C248 v2](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | A trace-half projection in the rational division closure of some finitely generated torsion-free group if A0001 fails. |
| dependency | [C809](Yin_C_A0809_v1.md#decision-reviewed-original-letters) | Quantitative jump for the original torsion-free markings in the example after (3). |
| support | [Jaikin-Zapirain and López-Álvarez](../audits/literature/JZLA20/Yin_U001.md#approximation-proof) | Comparison with the ultraproduct over a chosen sequence of marked groups. |
| review | [R762](../audits/reviews/Yin_R_A0762_v1.md#finding) | Independent check of all three parts and dependencies, with both coefficient choices and all markings for the global equivalence. |
