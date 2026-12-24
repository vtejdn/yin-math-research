---
author: Yin
---
# Computing the support of a subgroup expectation by a finite expression

For a fixed matrix expression there is a uniform finite formula for the support of the expectation of its range projection onto a subgroup.
The formula uses words lying in the subgroup, with the original coefficient parameters.
The choices among formulas require only information on group words.
A bound on scalar nilpotence in the regular closure suffices when the subgroup contains a normal subgroup with locally indicable quotient.

I developed this argument on 24 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract), along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It combines [the coset intersections of C1595](Yin_C_A1595_v1.md#statement) with [C1590](Yin_C_A1590_v1.md#exact-gaps-and-uniform-transfer) and [C1591](Yin_C_A1591_v1.md#finite-requirements-on-quotient-labels).
Compare the qualitative statements for complex regular closures in [C1444 (3)](Yin_C_A1444_v1.md#statement).

## Statement

For a discrete group \(G\) use the group von Neumann algebra \(M_G\), affiliated algebra \(U_G\), regular trace \(\tau\) summed on matrix diagonals and trace-preserving subgroup expectations \(\mathbb E_H\) acting entrywise.
Write \(R_G(k)\) for the regular closure of \(kG\) in \(U_G\) with adjoints and all matrix relative inverses, for a unital conjugation-stable subring \(k\subseteq\mathbb C\).
Suppose
\[
          N\lhd G,\qquad G/N\ \text{locally indicable},\qquad
          N\le H\le G,\qquad \iota(R_G(k))\le B                       \tag{1}
\]
for a positive integer \(B\), bounding the [nilpotence index of scalar elements](Yin_C_A0409_v1.md#statement).
This includes a common rank denominator \(B\) for the matrices over \(kN\).

Fix a finite \(m\)-by-\(n\) expression \(X\) with \(m,n\ge1\) in finitely many group letters and scalar parameters by integers, arithmetic, adjoints and entries of matrix relative inverses.
Allow arbitrary values of the letters in \(G\) and parameters in \(k\).
Put \(P=\operatorname{lp}(X)\) for the range projection and \(s\) for positive support.

1. For \(l=mB\) let \(\Omega_l=*_{H,\,1\le i\le l}G_i\) be the amalgam of copies over the common subgroup.
   With subscript \(i\) denoting the copy, one has
   \[
                   s(\mathbb E_H(P))=\bigvee_{i=1}^{l}P_i
                                  \quad\text{in } M_m(M_{\Omega_l}). \tag{2}
   \]
   For every positive integer \(j\), \(\iota(R_{\Omega_j}(k))=\iota(R_G(k))\).
2. From \(X,B\) one can compute a finite rule giving \(s(\mathbb E_H(P))\) by a matrix expression over \(R_H(k)\).
   Use as inputs only the original scalar parameters and finitely many words in the original letters with values in \(H\).
   The rule branches only on membership of finitely many words in \(N\) and \(H\).
   It does not need the values of any ranks or tests on the parameters to choose its expression.
3. For any groups satisfying (1),
   \[
      R_G(k)\cap U_H=R_H(k),\qquad
      R_G(k)\otimes_{R_H(k)} U_H\longrightarrow U_G
                         \quad\text{is injective by multiplication}. \tag{3}
   \]
   If \(G\) is locally indicable, one may take \(N=1,\ B=1\) for every \(H\).

## Argument

### Central ranks and copies

Let \(Z=M_N\cap Z(M_G)\), and let \(r_Z\) denote the expectation onto \(Z\) of the range projection with the matrix sum.
For a projection in \(M_N\) it agrees with the full center-valued trace in \(G\) by [C409](Yin_C_A0409_v1.md#central-supports-and-dimension-differences).
For every scalar projection \(f\in R_N(k)\),
\[
                      r_Z(f)\ge B^{-1}s(r_Z(f)).                     \tag{4}
\]
Here is the argument for the coefficient ring \(k\).
Orthogonal scalar projections \(f_1,\ldots,f_t\) in \(R_N(k)\) with a nonzero common part of their central supports give a nilpotent of index \(t\) in \(R_G(k)\).
For \(t\ge2\) successively choose \(g_i\in G\) so that \(f_1 g_1 f_2\cdots g_{t-1}f_t\) stays nonzero on that common part.
This uses the central pairing of C409 on each nonzero part supporting the product so far, by weak density of the complex span of the group.
Then \(\sum_i f_i g_i f_{i+1}\) has the required index by orthogonality.
Thus \(t\le B\).
If \(0<r_Z(f)<1/B\) on a nonzero central cut, start with \(f_1=f\).
Having \(j\le B\) such orthogonal projections with \(r_Z(f_i)\le r_Z(f)\), retain the nonzero part of this cut common to their supports.
There \(a=1-\sum_{i\le j}f_i\) still has positive conditional trace.
Take \(g\) with \(agf\) nonzero on the retained part.
Its range support belongs to \(R_N(k)\) since \(gfg^{-1}\in R_N(k)\), and has dimension at most \(r_Z(f)\) by initial support.
It extends the family as in [C409](Yin_C_A0409_v1.md#the-gap-on-a-central-cut), a contradiction after \(B\) steps.
This proves (4).

The same \(N\) is normal in every \(\Omega_j\), and the quotient is the amalgam of copies of \(Q=G/N\) over \(A_0=H/N\).
Indeed the common copy of \(N\) is normalized by every factor, and quotienting gives this presentation.
The quotient folds onto \(Q\) with free kernel by the [tree of copies argument of C1351](Yin_C_A1351_v1.md#groups-for-the-induction).
It is locally indicable since each nontrivial finitely generated subgroup either has nontrivial image or lies in that free kernel.
Conjugation on \(N\) factors through the fold onto \(G\), so the invariant center of \(M_N\) is still \(Z\).
By [C1590 (3)](Yin_C_A1590_v1.md#exact-gaps-and-uniform-transfer), (4) holds for all scalar projections over \(R_{\Omega_j}(k)\).
It bounds the nilpotence index there by \(B\).
Indeed for \(Y\) nilpotent of index \(h\) the successive differences of the range projections of \(Y^i,\ 0\le i\le h\), have decreasing conditional ranks by [C409 (8)](Yin_C_A0409_v1.md#a-nilpotent-with-a-prescribed-length), so \(h\,r_Z(\operatorname{lp}(Y^{h-1}))\le1\).
Take the actual index bound of \(R_G(k)\) for \(B\) in this argument and use inclusion for equality.
A common denominator as in the statement suffices by [C1436](Yin_C_A1436_v1.md#statement) and the same nilpotent inequality for ordinary ranks, since matrix ranks over the regular closure retain that denominator.
For locally indicable \(G\) apply this with \(N=1\).

### What is forced in the algebra of expressions

For this step restrict to the group generated by the marked letters, intersecting \(H,N\) with it.
This preserves (1) by inclusion.
Both sides of (2) are unchanged in the larger algebra.
Indeed the restricted amalgam embeds by the [amalgam normal form](Yin_C_A0377_v3.md#normal-form-source), and subgroup expectation restricts Fourier coefficients.
The argument below uses \(G,H,N,Q,A_0,Z\) for the restricted data.

Take \(2l\) copies.
Use the compact [tables of C1591 through (3)](Yin_C_A1591_v1.md#finite-requirements-on-quotient-labels) on their letters.
They have ordinary expressions only, with the scalar gap \(1/B\) everywhere.
Include the following conditions.

* The labels are the group \(Q'=*_{A_0,\,1\le i\le 2l}Q_i\), for the same marked group \(Q\) and distinguished subgroup \(A_0\) in each copy.
  Use bits for word equalities in \(Q\) and membership in \(A_0\), imposing the subgroup axioms.
  Word equalities in \(Q'\) are determined by these bits.
  To compute a test on a finite word, combine consecutive syllables in a single copy and transfer any syllable in \(A_0\) into an adjacent copy with its original word.
  A reduced alternating list of at least two syllables outside \(A_0\) is nontrivial by normal form.
  This uses only finitely many bits per word, with effectively enumerable requirements.
* In the ring of expressions every word whose label belongs to \(A_0\) equals its fold into the first copy.
  Include the same equality for folds into any other copy.

These are conditions with enumerable forbidden finite patterns as in [C1582](Yin_C_A1582_v1.md#tables-retaining-exact-comparisons).
In the actual group a word with label in \(A_0\) lies in the shared \(H\), so folding fixes it.
To see that actual expressions give the required tables, take any character of \(Z\) on their conditional ranks in \(\Omega_{2l}\), with equality modulo rank zero.
The scalar gap follows from (4) upstairs.
The rank conditions, degree separation and compressions hold by [the cut and character argument of C1590](Yin_C_A1590_v1.md#testing-on-smaller-central-projections), with \(Z\) in the kernel algebra and central in the group algebra of operators.
That verification only needs the locally indicable quotient for these requirements.

In a complete table let \(V\) be its expression ring and \(A\) the subring of expressions on words of trivial label in \(Q'\), with the parameters and integers.
By [C1591](Yin_C_A1591_v1.md#finite-requirements-on-quotient-labels), \(A\) is semisimple Artinian, \(A*Q'\) embeds and the orbit corners of \(V\) are the division rings generated by the stabilizer crossed products.
Those division rings are Hughes-free by [C1588](Yin_C_A1588_v1.md#uniqueness-from-maximality), using maximality on each subgroup.
The standard part of the ordered rank is faithful and has the same gap.
Thus [C1595](Yin_C_A1595_v1.md#statement) applies, with \(V_J\) the regular closure in \(V\) of \(A*J\) for \(J\le Q'\).

Every permutation of the copies acts on this ring, preserving all the indicated expression operations.
Indeed after permuting letters the word equalities of \(Q'\) are the same up to this relabeling.
On words of trivial label the permutation fixes the value by the fold identities, so it fixes the kernel expressions as well.
Equivalently it induces an automorphism of the crossed product, since all the kernel factors from conjugation and multiplication are the same after folding.
The uniqueness argument of C1591 gives the ring automorphism, with the indicated action on the letters and parameters.
No invariance of the ordered rank under this automorphism is required.

In \(M_m(V)\) take joins of the projections \(P_i\) by range projections of horizontal concatenations.
Among the first \(l\) additions, any strict increase in the join has standard rank at least \(1/B\), since the difference is a nonzero projection with some nonzero entry.
The rank bounds on entries and faithfulness apply in matrices.
If all \(l\) increases are strict, the join is the identity.
Otherwise one copy has its projection under the preceding join.
Permuting the unused indices shows that every remaining projection lies under it.
By symmetry the joins of the first and last \(l\) copies are equal, and dominate all copies.
These two projections belong respectively to the closures for the two subgroups of \(Q'\) generated by the two lists of copies.
Those subgroups intersect in \(A_0\) by normal form.
By [C1595 (3)](Yin_C_A1595_v1.md#statement) the common join thus belongs to \(M_m(V_{A_0})\).
Every input of the latter closure can be expressed using words on the first copy with labels in \(A_0\), by the fold condition and the definition of \(A\).
This gives an expression for the join in each complete table.

### One rule over the original subgroup

Retain the bits on \(Q,A_0\) and the zero bits of scalar kernel expressions on the first copy, marking invalid inputs separately.
They determine the entire expression ring with its named values, up to isomorphism as in C1591.
Indeed all quotient word equalities are determined, and every kernel expression on all copies reduces to its fold.
Differences test equality between any such expressions.
Thus a choice of expression for the join works on the whole fiber of the retained data.
Its required word memberships and the asserted equalities are clopen conditions.
By [finite selection in C1582](Yin_C_A1582_v1.md#finite-selection-using-the-kernel-alone), a finite rule exists and can be found by enumeration.
Explicitly, each fiber admits a neighborhood defined by finitely many retained coordinates with the same valid choice, by compactness of the failure set.
Take a finite subcover.
The implications for any successful rule follow from finitely many of the enumerated conditions by compactness.
Enumerate rules and finite subsystems and check the finite implications by truth tables.
One may include the equality of the two joins in these conclusions.

We now remove the zero bits from the branching of the rule in the actual group.
For a first-copy kernel expression \(Y\) put \(f=\operatorname{lp}(Y)\in R_N(k)\).
Then
\[
           s(r_Z(f))=\bigvee_{|w|\le B-1} w f w^{-1}                \tag{5}
\]
on the original symmetric marking, as in [C420 (2)](Yin_C_A0420_v1.md#statement).
Indeed these increasing joins all belong to \(R_N(k)\) by normality, and the difference at every step is a projection there.
By (4) its conditional rank, wherever positive, is at least \(1/B\).
On any central cut in \(Z\) where one increase vanishes, the join on that cut is invariant under every marked generator, since it contains each conjugate by a generator and its inverse.
It is then the full central support there.
On the support of \(r_Z(f)\), starting with at least \(1/B\), after \(B-1\) steps this forces saturation.
Off this support all the conjugates vanish.
This proves (5), using that the group is generated by the marking at this stage.

A character of \(Z\) reads the zero bit by the complement of (5), since the gap separates zero.
Form the Boolean products for all choices of the finitely many bits and sum the selected expressions times the corresponding central projections.
All these projections are themselves expressions on words in \(N\) by (5), conjugating each input word separately by the indicated \(w\).
Invalid expressions can be discarded using the word tests.
The result is a single expression on words in \(H\), given just the finite tests on \(Q,A_0\).
It agrees with the join at every character, so the conditional rank of the difference vanishes and they agree in the actual algebra.
This also gives domination of all copies there.

For any projection \(F\) over \(M_H\), \(P\le F\) is equivalent to \(\mathbb E_H(P)\) being supported under \(F\), by faithfulness on \((1-F)P(1-F)\).
Every such \(F\) dominating \(P\) dominates all copies.
The join just obtained is itself over \(M_H\), so it is exactly \(s(\mathbb E_H(P))\).
The first \(l\) copies embed by normal form and the join is computed there, proving (2) and the finite rule.

### Consequences for affiliated operators

For \(x\in R_G(k)\cap U_H\), apply the rule to the graph projection given by the column \((1,x)^{\mathsf T}\).
It is over \(M_H\), hence is its own expectation support.
Its top left and bottom left entries \((1+x^*x)^{-1}\) and \(x(1+x^*x)^{-1}\) therefore belong to \(R_H(k)\).
Taking a relative inverse of the first and multiplying recovers \(x\) there.

For multiplication use the argument of [C1444](Yin_C_A1444_v1.md#local-denominators).
If a row \(Y\) over \(R_G(k)\) kills a column \(z\) over \(U_H\), let \(P\) be the initial projection of \(Y\).
Then \(F=1-s(\mathbb E_H(P))\) is over \(R_H(k)\) and is the largest projection over \(M_H\) killed by \(Y\).
This follows from the same faithfulness argument on \(FPF\).
The range projection of \(z\) is such a projection, so \(Fz=z\).
Balancing gives
\[
                     \sum_i Y_i\otimes z_i
                         =\sum_i(YF)_i\otimes z_i=0.
\]
Every kernel tensor has this form, proving (3).

## Current assessment

[Selected decision](#decision-reviewed-finite-support-formulas)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T06:32 |
| status | open |
| reason | The copy calculation and the uniform selection await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite join formula, effective subgroup expression and multiplication under a scalar nilpotence bound. |
| argument | [Argument](#argument) | Transfer of central gaps to amalgams, simultaneous descent of a symmetric join in ordered rank tables and central patching. |
| dependency | [C409](Yin_C_A0409_v1.md#decision-reviewed-nilpotence-index) | Central pairing, successive small projections and the nilpotent test adapted to the coefficient ring here. |
| dependency | [C1436](Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | The common denominator sufficient condition. |
| dependency | [C1351](Yin_C_A1351_v1.md#decision-reviewed-bounded-displacements) | Local indicability of the amalgam of copies by the tree of the fold. |
| dependency | [C377 v3](Yin_C_A0377_v3.md#normal-form-source) | Amalgam normal forms. |
| dependency | [C1590](Yin_C_A1590_v1.md#decision-reviewed-conditional-comparisons) | Transfer of the central rank gap and table conditions at characters. |
| dependency | [C1591](Yin_C_A1591_v1.md#decision-reviewed-central-word-ball) | Ordinary rank tables, the orbit structure of the ring and uniqueness from kernel zero tests. |
| dependency | [C1588](Yin_C_A1588_v1.md#decision-reviewed-fixed-logarithmic-tests) | Hughes freeness from rank maximality on all subgroups. |
| dependency | [C1595](Yin_C_A1595_v1.md#decision-reviewed-semisimple-cosets) | Intersection of the two regular closures in a complete table. |
| dependency | [C1582](Yin_C_A1582_v1.md#decision-reviewed-exact-kernel-tests) | Effective compactness for finite implications and selection on fibers. |
| support | [C420](Yin_C_A0420_v1.md#decision-reviewed-central-rank-tests) | Bounded word formula for central supports. |
| support | [C1444](Yin_C_A1444_v1.md#decision-reviewed-local-denominators) | Multiplication argument from the largest killed subgroup projection. |

### Decision reviewed-finite-support-formulas

| Field | Value |
| --- | --- |
| date | 2026-12-24T06:36 |
| status | proved |
| reason | I accept the proof. The conditional gap survives the fold, permutations place the same join in both closures, and the bounded conjugation formula implements each zero bit inside the kernel. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite join formula, effective subgroup expression and multiplication under a scalar nilpotence bound. |
| argument | [Argument](#argument) | Transfer of central gaps to amalgams, simultaneous descent of a symmetric join in ordered rank tables and central patching. |
| dependency | [C409](Yin_C_A0409_v1.md#decision-reviewed-nilpotence-index) | Central pairing, successive small projections and the nilpotent test adapted to the coefficient ring here. |
| dependency | [C1436](Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | The common denominator sufficient condition. |
| dependency | [C1351](Yin_C_A1351_v1.md#decision-reviewed-bounded-displacements) | Local indicability of the amalgam of copies by the tree of the fold. |
| dependency | [C377 v3](Yin_C_A0377_v3.md#normal-form-source) | Amalgam normal forms. |
| dependency | [C1590](Yin_C_A1590_v1.md#decision-reviewed-conditional-comparisons) | Transfer of the central rank gap and table conditions at characters. |
| dependency | [C1591](Yin_C_A1591_v1.md#decision-reviewed-central-word-ball) | Ordinary rank tables, the orbit structure of the ring and uniqueness from kernel zero tests. |
| dependency | [C1588](Yin_C_A1588_v1.md#decision-reviewed-fixed-logarithmic-tests) | Hughes freeness from rank maximality on all subgroups. |
| dependency | [C1595](Yin_C_A1595_v1.md#decision-reviewed-semisimple-cosets) | Intersection of the two regular closures in a complete table. |
| dependency | [C1582](Yin_C_A1582_v1.md#decision-reviewed-exact-kernel-tests) | Effective compactness for finite implications and selection on fibers. |
| support | [C420](Yin_C_A0420_v1.md#decision-reviewed-central-rank-tests) | Bounded word formula for central supports. |
| support | [C1444](Yin_C_A1444_v1.md#decision-reviewed-local-denominators) | Multiplication argument from the largest killed subgroup projection. |
| review | [R1556](../audits/reviews/Yin_R_A1556_v1.md#finding) | Independent inspection of all three assertions, including the uniform finite selection and both sufficient hypotheses. |
