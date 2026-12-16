---
author: Yin
---

# Detecting a jump on a subgroup with finite abelianization

The comparison in [C814](Yin_C_A0814_v1.md#statement) gives a test on finitely many tuples of words.
It complements the [stabilizer test of C811](Yin_C_A0811_v1.md#statement) for [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract).
For [A0006](../tasks/Yin_T_A0006_v2.md#contract), if the approximating group ranks are integral then the jump gives an injective square template whose logarithms tend to minus infinity on a subsequence.
The relevant subgroups have finite abelianization on both sides of the limit.

## Statement

Use \(k=\mathbb Q\) or \(\mathbb C\), left convolution and the sum of the group traces on the matrix diagonal.
Use [the three comparisons in C811](Yin_C_A0811_v1.md#statement), with the same choice throughout each assertion.
They concern marked groups, tracial unitary tuples with the stated relator condition, and approximation from presentations, respectively.

1. Suppose every finitely generated subgroup \(P\) of \(G\) with finite abelianization has integral ranks over \(k\).
   Then \(G\) has integral ranks over \(k\).
   Each of the three comparisons passes from all these \(P\)'s to \(G\), using torsion-freeness for the versions in C811 that require it.
   No integrality of the approximants is required.
   This includes tracial approximation to a locally indicable group with the relator condition of C811, since approximation at the trivial group follows just from that condition.

   For complex coefficients under A0004 the third comparison passes from all such \(P\)'s to a torsion-free \(G\) without a separate integrality assumption.
   Indeed A0004 and that comparison on \(P\) already imply the required integrality by C811.

2. More precisely, under the integrality hypothesis on the \(P\)'s, fix a marking \(s\) in \(G\), a matrix \(X\) in the words on \(s\), and \(\varepsilon>0\).
   There are finitely many tuples \(h_j\) of words, matrices \(Y_j\) on the respective tuples and a number \(\eta>0\).
   Each \(P_j=\langle h_j(s)\rangle\) has finite abelianization.
   For any sequence in either of the first two comparisons with limit \(s\), for all sufficiently large \(i\),
   \[
     \operatorname{rk}_{s_i}X\ge\operatorname{rk}_s X+\varepsilon
       \ \Longrightarrow\
     \operatorname{rk}_{h_j(s_i)}Y_j
                  \ge\operatorname{rk}_{h_j(s)}Y_j+\eta
                                  \quad\text{for some }j.                     \tag{1}
   \]
   In the marked group case every \(\langle h_j(s_i)\rangle\) eventually has finite abelianization.
   Over \(\mathbb Q\) one may take all \(Y_j\) integral.

3. Conversely suppose a sequence of marked groups \(G_i=\langle s_i\rangle\) with integral ranks over \(k\) converges to a marking \(s\).
   Assume that some fixed matrix has a positive upper rank jump, meaning that the upper limit of its ranks strictly exceeds its rank at \(s\).
   **No integrality at the limit is assumed here.**
   On a subsequence there are a fixed word tuple \(h\) and a fixed square matrix \(W\) on it such that
   \[
   \begin{gathered}
        P_i=\langle h(s_i)\rangle,\qquad P=\langle h(s)\rangle
                 \quad\text{all have finite abelianization},\\
        W(h(s_i))\text{ is injective},\qquad
        W(h(s))\text{ has positive nullity},\\
        \mathcal P_{P_i}(W(h(s_i)))\longrightarrow-\infty .                   \tag{2}
   \end{gathered}
   \]
   Here \(\mathcal P\) integrates the logarithm of the singular value away from zero.
   The matrix \(W\) can again be integral over \(\mathbb Q\).
   In particular this conclusion holds for any family as in [C809, (1)](Yin_C_A0809_v1.md#statement) with integral rational ranks on the original marked subgroups and \(L_i\to\infty\), after passage to a convergent subsequence.
   No positive lower bound on \(\delta_i\) is needed in this application.

## Argument

### Finitely many comparisons on words

Let \(\Gamma=\langle s\rangle\) with \(d\) marked generators, \(F_d\) the free group on them, and \(r\) the regular rank on \(k\Gamma\), also pulled back to \(kF_d\).
For every finitely generated subgroup with infinite abelianization a cyclic quotient exists by the [structure theorem](../literature/pdf/Hun74.pdf#page=102).
For any such quotient the regular rank is the natural extension by [JZLA20, Proposition 3.11](../audits/literature/JZLA20/Yin_U001.md#hughes-free).
The rank of a matrix in the right multiplication convention there agrees with the left convolution rank.
Indeed the adjoint preserves rank and componentwise group-algebra involution takes adjointed left multiplication to right multiplication on rows by the original matrix.
The antilinear isometry preserves the trace dimensions by the identity vector description.
Subgroup ranks are preserved by decomposition over right cosets.
Thus [C814](Yin_C_A0814_v1.md#decision-reviewed-rank-comparison), first applied with both ranks \(r\), gives integrality.
As \(s\) varies this proves it on \(G\).

Choose the finite list in C814 (2) for \(\Gamma,X,\varepsilon\).
Represent generators of the finitely many subgroups there by words \(h_j\) and the matrices by word matrices \(Y_j\), clearing denominators over \(\mathbb Q\).
Use half the tolerance there as \(\eta\).
There are finite lists of relators \(w\) at \(s\) and matrices \(Z\) over \(kF_d\), and \(\zeta>0\), such that every Sylvester rank \(q\) on \(kF_d\) satisfying
\[
               q(w-1)\le\zeta,\qquad q(Z)\ge r(Z)-\zeta                         \tag{3}
\]
on these lists has the implication (1), replacing the approximating ranks by \(q\) on the substituted word matrices.

Otherwise use the [compact space of ranks in C814](Yin_C_A0814_v1.md#finite-tests).
Take all the closed conditions (3) with every true relator, every matrix and every tolerance \(1/n\), together with
\[
       q(X)\ge r(X)+\varepsilon,\qquad
       q(Y_j(h_j))\le r(Y_j(h_j))+\eta\quad\text{for all }j .
\]
By the supposed failure these have the finite intersection property.
A common solution descends to \(k\Gamma\), since the ideal generated by the relator differences has rank zero by the product and sum inequalities and rank-zero entry changes preserve matrix rank.
It dominates \(r\) and contradicts C814 with tolerance \(2\eta\).
This proves the finite assertion, also if the list of subgroups is empty.

By the [moment argument in C811](Yin_C_A0811_v1.md#the-two-sequence-comparisons), (3) holds eventually in both sequence comparisons.
Indeed the trace moments give the lower bounds and the relator hypothesis gives the first inequalities.
The evaluated ranks are Sylvester ranks, using dimensions in the tracial algebras.
In particular the triangular inequality follows by counting the first diagonal range in the first output block and projecting to the second block for the other diagonal range.
This proves (1).

The abelianization of a subgroup on \(l\) tuple letters is finite precisely when the exponent vectors of the relators span \(\mathbb Q^l\).
A finite set of these relators suffices, and the corresponding substituted relations persist in a marked group sequence.
This proves the eventual assertion.
The same word substitution preserves admissibility for the given comparison by C811.
Convergence on the finitely many tuples therefore rules out a positive jump and the moment bound gives convergence on \(s\).
For tuples at the trivial group, rank-small letter differences from the identity give rank-small differences on every fixed word matrix by telescoping and subadditivity.

### Keeping the presentation conditions

In the third comparison we choose a list of true relators as in [C811, (1)](Yin_C_A0811_v1.md#statement).
Include the finitely many relators from (3).
As in [C811](Yin_C_A0811_v1.md#keeping-enumerably-many-relators), include finitely many more true relators guaranteeing the strict lower bound \(r(X)-\varepsilon\) and the lower bounds in (3) on every marked cover.
This uses the positive word equalities in fixed trace moments, since word inequalities are preserved by the map onto \(\Gamma\).
For each \(h_j\) use the third comparison in \(P_j\) at tolerance \(\eta\) and substitute that tuple in the resulting computably enumerable list.
The subgroup on the substituted tuple in a torsion-free cover is torsion-free and maps onto \(P_j\), so the combined list rules out every conclusion of (1).
The upper bound on \(X\) follows by the implication proved using (3).
The list is computably enumerable because it is a finite union of word substitutions of such lists, together with a finite set.
The assertion under A0004 follows by the directed-cover conclusion of C811.

### An injective minor before the limit

Suppose first that all the \(P\)'s in the limiting marked group have integral ranks.
Apply (1) below the upper jump and retain one violating tuple and matrix along a subsequence.
Otherwise choose any finitely generated \(P\) with finite abelianization and a matrix on it with nonintegral rank.
Lift a generating tuple to words \(h\).
The approximating ranks on that tuple are integers, so the moment lower bound forces them eventually to be at least the ceiling of the limiting group's rank.
This again gives a positive jump.
In either case use the exponent-vector test above to ensure finite abelianization before the limit as well.

Pass to a subsequence with constant approximating rank \(b>0\) strictly above the actual limiting rank of the chosen matrix.
In each approximant an invertible \(b\)-square minor exists over the division closure.
Indeed integrality passes to \(P_i\).
The scalar fraction calculation in [C814](Yin_C_A0814_v1.md#realizing-full-matrices-by-units) inside the faithful affiliated algebra makes the scalar rank of every element of the division closure integral.
Every nonzero element therefore has full rank and is a unit, since the affiliated algebra is regular with faithful rank by [JZLA20, Section 2](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures).
Elimination over this division ring preserves affiliated rank and gives the asserted minor.
Retain one fixed choice of minor \(W\), clearing denominators when needed.
Its limiting rank is bounded by that of the parent matrix, hence is below \(b\).

For the injective approximants the logarithm is bounded above by the integral of \(\log\max(t,\xi)\) against the whole singular-value measure for each \(0<\xi<1\).
These integrals converge to the corresponding limiting integral by convergence of moments on a common bounded spectral interval, using polynomials in \(t^2\).
The limiting atom at zero makes the upper bounds tend to \(-\infty\) as \(\xi\downarrow0\).
This proves (2).
For the application, extract a marking by diagonal stabilization of the word tests.
The nullity estimate [C809, (3)](Yin_C_A0809_v1.md#statement) gives a rank jump of at least \(7/8\) for a fixed integral matrix on those original letters.
The preceding argument now applies.

## Current assessment

[Selected decision](#decision-reviewed-word-tuples)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T18:04 |
| status | open |
| reason | The finite word tests, the three transfers and the change to injective minors await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Integral ranks, three transfers, finite witnesses and the injective template consequence including the coset application. |
| argument | [Argument](#argument) | Conditions (1)–(3), subgroup and cover substitutions, both cases of the limiting rank and the spectral argument. |
| dependency | [C814](Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) | Comparison for the regular lower rank, finite tests, compactness of ranks and the fraction calculation. |
| dependency | [JZLA20](../audits/literature/JZLA20/Yin_U001.md#hughes-free) | Proposition 3.11 on the regular rank for a cyclic quotient and the [faithful affiliated rank](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures). |
| dependency | [C811](Yin_C_A0811_v1.md#decision-reviewed-stabilizer-jumps) | Definitions, moment, substitution and presentation arguments and the conditional implication under A0004. |
| dependency | [Hun74](../literature/pdf/Hun74.pdf#page=102) | Theorem II.2.1 for the cyclic quotient in a finitely generated group with infinite abelianization. |
| dependency | [C809](Yin_C_A0809_v1.md#decision-reviewed-original-letters) | Part 2 for integral ranks on the original marked groups. |

### Decision reviewed-word-tuples

| Field | Value |
| --- | --- |
| date | 2026-12-16T18:10 |
| status | proved |
| reason | The free group comparison uses finitely many true relators and moment bounds. Substitution preserves each approximation condition. An integral rank in the approximants supplies a fixed full minor on a subsequence, even if the limiting rank is nonintegral. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Integral ranks, three transfers, finite witnesses and the injective template consequence including the coset application. |
| argument | [Argument](#argument) | Conditions (1)–(3), subgroup and cover substitutions, both cases of the limiting rank and the spectral argument. |
| dependency | [C814](Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) | Comparison for the regular lower rank, finite tests, compactness of ranks and the fraction calculation. |
| dependency | [JZLA20](../audits/literature/JZLA20/Yin_U001.md#hughes-free) | Proposition 3.11 on the regular rank for a cyclic quotient and the [faithful affiliated rank](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures). |
| dependency | [C811](Yin_C_A0811_v1.md#decision-reviewed-stabilizer-jumps) | Definitions, moment, substitution and presentation arguments and the conditional implication under A0004. |
| dependency | [Hun74](../literature/pdf/Hun74.pdf#page=102) | Theorem II.2.1 for the cyclic quotient in a finitely generated group with infinite abelianization. |
| dependency | [C809](Yin_C_A0809_v1.md#decision-reviewed-original-letters) | Part 2 for integral ranks on the original marked groups. |
| review | [R768](../audits/reviews/Yin_R_A0768_v1.md#finding) | All parts, including approximation from presentations, extraction of the injective minor and the case of the original letters in C809. |
