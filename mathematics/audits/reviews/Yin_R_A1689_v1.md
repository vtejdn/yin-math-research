---
author: Yin
---
# Independent review of the B6 and B10 cover comparisons

## Finding

At 2026-12-24T17:50 UTC an isolated agent for Yin reviewed the entire [C1729 v1 proposal](../../claims/Yin_C_A1729_v1.md#decision-initial) dated 2026-12-24T17:48 UTC.
The reviewer had no part in development and received the proposal, its required mathematical inputs and the governing rules without proposer discussion, defenses or prior findings on the submission.
The three rows of C1728 enter as hypotheses.
This review covers neither the classification in C1728 nor completion of a Task.

The conclusions check with **one required sign correction in (4)**.
The submitted first factor on the right is \(I-b^2a\).
Direct multiplication in the indicated order gives
\[
 P(I-ba)=I-b+b^2a-(ba)^2,\qquad
 P(I-ba)-\bigl(b^2ab-(ba)^2\bigr)=(I+b^2a)(I-b).
\]
Subtracting the printed right side from the left gives \(2b^2a(I-b)\), nonzero already for the complex scalar operators.
The sign before \(b^2a\) must be positive.
I checked all three uses of this expansion below with the positive sign.
The change preserves the return word, the rank of the correction, the binomial degrees and the scalar logarithms.

### Covers and comparisons

I extended the permutations by antipodes and the scores by oddness, negating the a lists, then applied the permutations to individual sites and to both members of each pair.
Starting at the first site in each list reaches exactly the specified set.
I checked all edge slacks \(u_i+v_{gi}-w_g(i)\) and recovered the displayed zero sets with no negative slack.
Independently of the directed cycle test I enumerated labeled perfect matchings by taking each unused target row successively in column order and adding the corresponding score.
In the order B6, a6, b6, a12, b12 the numbers of matchings are \(32,20,20,168,168\), the maxima are \(2,1,1,3,3\) and the numbers attaining them are \(2,4,4,4,4\).
Each displayed matching attains the maximum and each column of the stated union agrees with the labels occurring there among those maximizers.
Equivalently an exchange is possible exactly on a directed cycle, by decomposing the permutation relative to the chosen matching.

The [orbit formula](../../claims/Yin_C_A1501_v1.md#characters-and-permutation-orbits) applies to both singleton and pair indicators.
Rescaling the cocycle to the desired sign and magnitude is allowed before choosing the stabilizer character.
The remaining gradient and representative corrections sum to zero on every matching.
The [level construction](../../claims/Yin_C_A1496_v1.md#inducing-the-matrix-and-selecting-edges) then retains precisely the optimal union.
In [C1499 (4)–(6)](../../claims/Yin_C_A1499_v1.md#induction-and-homogeneous-binomials) the planar hypothesis serves only to supply a selection of levels, and the binomial argument uses the infinite order of its own degree.
Indeed pulling the levels back to the stabilizer preimage makes every kernel displacement give the same comparison, as required in [C1425 (5)](../../claims/Yin_C_A1425_v1.md#levels-and-ordered-cosets).
The stabilizer need not be normal.
The induced trace is multiplied by the number of sheets, whereas extension of the selected matrix to the ambient group preserves the trace.
Left and right multiplication by the diagonal representatives and their inverses removes the endpoint factors.
This gives the claimed directions for nullity and ordinary logarithm, using only the rank comparison for arbitrary affiliated coefficients.

Following each unmatched edge by the inverse matched edge and multiplying the successive factors on the left gives the three returns printed in the cycle table.
For example the successive B6 factors are \(Y^{-1}X,X^{-1},X^{-1}Y,Y^{-1}\).
The additional cycles in a12 and b12 give \(X^{-3}\) and \(X^3\), respectively.
They have infinite order degree by torsion-freeness.
Eliminating \(k-1\) identity pivots gives the sign \((-1)^{k-1}\) on the return, hence exactly (3).

### Complementary tests

In B6, moving the initial \(ba\) of \(bab(aba)^{-1}\) to the end yields \(R\).
Thus \(b(bab-aba)\) differs from \(I-R\) by invertible factors.
The degrees \(y^{-1},y^{-1}x,y^{-2}x\) are nonidentity, the last because \(xy\) and \(yx\) send site zero to different sites.
The two factors on the right of the expansion after subtracting the correction are therefore units, as is \(I-ba\).
Rank subadditivity gives \(n\le\operatorname{rk}(F)+\operatorname{rk}(D)\), hence \(7\nu(F)\le n\).

In both B10 singleton systems the remaining row is \(X f_0+f_1+Y f_4\).
I checked each of the five preceding substitutions in the given row orders.
The remaining coefficients are \(-X^2-X^{-1}+X^{-1}YX+Y^2X^{-1}Y\) and \(I+X^3-XY-YX^{-1}Y^2X\).
Multiplying out \(Y D Y^{-1}X Y^2X^{-1}Y\) in a12 and \(XYX^{-1}DX\) in b12 gives precisely the two subtracted expressions in \(M_a,M_b\).
These products preserve rank even at partial cancellation.
Since \(I+X^3\) is a unit, the six-sheet test yields \(6\nu(F)\le\operatorname{rk}(D)\), which combines with (3) to give \(18\nu(F)\le n\).

### Scalar logarithms and finite supports

For \(D\ne0\), [C1496 (2)](../../claims/Yin_C_A1496_v1.md#statement) gives finite contributions, since only a trivial return degree permits exact cancellation.
Use original coefficients and choose one matching independently of the embedding for each nontrivial return degree.
For algebraic integer coefficients each lower bound then uses a fixed nonzero algebraic integer, including the signed sum for a trivial return degree.
The sum of its logarithms over embeddings is the logarithm of the absolute integer norm and is nonnegative.

For \(D=0\) in B6 the relation \(bab=aba\) equates the two nonzero scalar multipliers.
The three binomial logarithms in the expansion are \(3\log^+s,\log^+s,2\log^+s\), independent of the binomial signs by uniform circle measure.
Including the factor \(-b\) gives \(\ell(T)=\log|\alpha|+|\log s|\).
In B10 the first five pivots and the last coefficient together contribute one net \(X\) and one \(Y\) in modulus besides \(I+X^3\).
Restoring six factors of \(\alpha\) gives the displayed lower bound with coefficients \(4,1,1\) and the additional nonnegative term.
Exact cancellation persists under every embedding, so the same norm argument applies to these bounds.
Finiteness excludes kernel by faithfulness, and complex conjugation on the regular basis preserves the singular law for the Gaussian pair of embeddings.

Over a division ring a nonzero homogeneous coefficient is invertible, and a binomial of distinct degrees cannot preserve a finite nonempty solution support under the requisite infinite translation on either side.
Thus elimination works on both sides when \(D\ne0\) and also in B10 when \(D=0\), using the singleton system in the latter case.
At B6 cancellation the expansion of \(P(I-ba)\) excludes a left annihilator.
For the other side, expanding \((ba-I)P\) gives \(-bab+baba-I+b\), with \(baba=b^2ab\), and the degree of \(bab\) cannot be trivial.
In restricting a putative solution to the selected edges, the highest occupied column on the right and the lowest occupied row on the left suffice.
For the latter, the inverse-degree indexing works because \((tg)^{-1}t=g^{-1}\) and row levels never exceed the corresponding column levels.
These restrictions give nonzero solutions even when the subsequent eliminations permit arbitrary finite supports in each coordinate.

### Source scope

I found no missing substantive source at the invoked interfaces.
The argument uses the general comparisons in the cited proofs independently of their particular small-cover or planar applications.
For logarithmic multiplicativity and unit shears I checked [C513](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) and its [HS07 source record](../literature/HS07/Yin_U001.md#affiliated-logarithms), including the use of summed traces and a possible zero determinant.
I relied on the accepted inputs at these scopes without reauditing the external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1729 statement](../../claims/Yin_C_A1729_v1.md#statement) | All three row hypotheses, scalar injectivity and norms, division ring assertions and both affiliated kernel bounds. |
| [Finding](#finding) | [C1729 argument](../../claims/Yin_C_A1729_v1.md#argument) | Whole proof including the sign defect in (4), the necessary sign by direct expansion and all uses with that sign. |
| [Finding](#finding) | [C1728](../../claims/Yin_C_A1728_v1.md#decision-initial) | Only the B6, B10a and B10b permutations and scores as hypotheses. |
| [Finding](#finding) | [C1501](../../claims/Yin_C_A1501_v1.md#decision-reviewed-small-covers) | Orbit characters and matching invariance under gradients. |
| [Finding](#finding) | [C1496](../../claims/Yin_C_A1496_v1.md#decision-reviewed-finite-cover-assignments) | Optimal levels, scalar comparison and cycle formula. |
| [Finding](#finding) | [C1499](../../claims/Yin_C_A1499_v1.md#decision-reviewed-homogeneous-blocks) | Affiliated induction, binomial units, ordered elimination and the identity return factorization. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic multiplicativity and shear invariance. |
