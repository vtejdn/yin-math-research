---
author: Yin
---
# Finite kernel tests near compact families of ordered quotients

## Finding

At 2026-12-23T20:21 UTC I independently reviewed the whole [initial proposal of C1473](../../claims/Yin_C_A1473_v1.md#decision-initial), dated 2026-12-23T20:19 UTC.
I had no role in developing the proof.
In an isolated context I read the fixed proposal and then its mathematical prerequisites at the uses below, without proposer discussion, defenses or prior findings on the submission.
The argument establishes (1), the effective extraction under the stated promise and the consequences in (2).
I found no mathematical gap or required correction.

### Ranks and finite certificates

The kernel equations act on words in the kernel of the marking map from the free group.
These words may have nonidentity values in the extension.
Conjugation on their values and the inner action for a change of representative give the crossed product multiplication.
In an actual instance a common injective left cutoff makes finitely many coefficients bounded, so disjoint quotient cosets justify the prescribed equality test even for affiliated coefficients.
Words in the chosen lifts represent all quotient labels even if the lifts generate a proper subgroup of \(G\).
For a kernel matrix \(Y\) the graph construction applies to the range projection \(YY^\dagger\).
Taking the full coordinate projection in C399 (8) expresses its trace as a difference of two nullities, so the two ordinary ranks on the grid enforce the required rank and its positive lower bound when nonzero.
The graph equations preserve the coefficient syntax and use only kernel words whenever the original word conditions hold.

In a complete table the faithful grid rank bounds the length of strict chains of principal right ideals by \(d\).
Splitting off minimal projections as in C1439 gives a finite semisimple decomposition of \(A\).
The matrix coordinates of C1436 require only this decomposition and the crossed product relations.
The stabilizer of a representative central block has finite index and inherits the class and both order conditions.
In particular amenability supplies the two Ore conditions in [C1469](../../claims/Yin_C_A1469_v1.md#order-and-division).
The equality terms of a labeled matrix in the corner have the same degrees when read in \(Q\).
The corner inverse of the retained matrix and (3) give maximal rank after division by \(s(p)>0\).
Thus C1472 gives the series rank on this corner even though polynomial ranks were allowed to be real.

The complete coordinate maps multiply back to the identities on the respective supports, so the product inequality in both directions preserves rank.
Distinct orbit sums have zero cross terms.
Selecting a square submatrix of full division rank in each orbit preserves the sum \(\sum_p m_p s(p)=s(X)\), giving (4) and its grid value.
C1472 supplies both inverse identities by finite ring derivations using only polynomial identities and the indicated labeled inverses.
In particular transfer of these identities to an actual instance requires no test for equality of arbitrary division expressions.

### Transfer and the logarithmic estimate

For an actual instance in a calculation the graph tests and the strict half-step bound force \(r_P=b\).
The quotient map is constant on each displacement coset, and right invariance preserves the level comparisons under simultaneous translation.
Consequently C1425 (5) gives \(r_W\ge r_{W_0}\) even before any integrability assumption.
The tested support and inverse of \(W_0\) force both ranks to be the full corner trace.
Faithfulness then gives both supports of \(W\) equal to the corner identity.
The transferred block inverse on \(P\), extended by zero, satisfies all four relative inverse equations.
Hence \(b=r_M\le r_X\), and the other strict bit test gives \(r_X<b+\varepsilon\).
This argument works throughout the selected neighborhood with no minimality assumption on the actual projections.

When the sum of test losses is finite, C516 and the arithmetic of C1440 bound the positive logarithms of the polynomial inputs, including the tested inverses of \(W_0\).
The comparison of C1471 applies with the ambient trace restricted to the corner.
After subtracting the common rank times \(\log t\), the integrands on positive singular values decrease to \(2\log s\) as \(t\) tends to infinity.
The value at \(t=1\) is integrable, and the tested inverse gives a finite lower bound in the comparison.
Thus \(L_+(W^{-1})=L_+(W)-\ell_p(W)\le L_+(W)+L_+(W_0^{-1})\).
Finite sums and products now control \(L_+(M^\dagger)=L_-(M)\) with computable constants.
The rank conclusion remains valid when a test loss is infinite.

For \(M=EXJ\) the three thresholds multiply to \(e^{-t}\), and \(n_M(e^{-t})\le b\) gives
\[
 (b-n_X(e^{-3t}))_+
 \le b-n_M(e^{-t})+n_E(e^t)+n_J(e^t).
\]
Substituting \(u=3t\) on the left gives exactly the factor three.
The upper tail of the largest \(b\) units of positive mass is \(\min(b,n_X(s))\), including when an atom must be split.
For \(b=r_X\) the complementary tail counts \((0,e^{-u}]\), yielding the full omitted-zero loss.
An empty compression gives zero loss at \(b=0\).

### Uniformity and scope

Each closed rank requirement has violations witnessed by finite digit prefixes, including at the discrete kernel grid.
The strict tests in a successful calculation have finite witnesses for either expansion of a dyadic value.
Together with malformed assignments and the excluded marked patterns these cylinders cover the entire product.
The finite subcover therefore uses only finitely many conditional grid requirements.
Their graph tests exclude the corresponding failures on actual assignments, and each successful calculation requires the kernel word conditions of its own tests.
Removing only the selected exterior order patterns leaves a finite union of cylinders containing the compact family.
With the promised enumeration, finite truth tables certify termination without deciding group membership or the word problem.

For (2), C1471 gives the denominator on \(G\), and the strict bound at \(\varepsilon=1/d\) excludes a missing grid step.
For fixed integral templates the coefficient sums bound the positive logarithms uniformly, so lower bounds on the omitted-zero logarithms give the required bounds on the negative parts.
The uniformity concerns the stated markings and their lifts.
The finite abelianization observation is consistent with the [triangle lift in C1466](../../claims/Yin_C_A1466_v1.md#the-triangle-example), whose central translations give both recurrences and whose cut stabilizers are amenable.

I found the cited inputs sufficient at the indicated scopes and no missing source for a substantive step.
I checked their interfaces and relevant arguments, without a new full audit of their underlying sources or a Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1473 statement](../../claims/Yin_C_A1473_v1.md#statement) | All quantifiers, truncated loss, neighborhood, finite rank conditions, effectiveness and fixed marking consequences. |
| [Finding](#finding) | [C1473 argument](../../claims/Yin_C_A1473_v1.md#argument) | Whole argument from the closed table conditions through extraction and the integral consequence. |
| [Finding](#finding) | [C1472](../../claims/Yin_C_A1472_v1.md#decision-reviewed-labeled-localization) | Parts 1 and 3 for the stabilizer corners, including finite proofs of both inverse identities. |
| [Finding](#finding) | [C1471 v2](../../claims/Yin_C_A1471_v2.md#decision-reviewed-projected-comparison) | Finite-index inheritance, comparison with affiliated coefficients, equal-rank limit and denominator in (1). |
| [Finding](#finding) | [C1467](../../claims/Yin_C_A1467_v1.md#decision-reviewed-normal-coset-uniqueness) | Subgroup inheritance of the class. |
| [Finding](#finding) | [C1439](../../claims/Yin_C_A1439_v1.md#decision-reviewed-corner-tables) | Kernel axioms and semisimplicity from faithful discrete ranks. |
| [Finding](#finding) | [C1436](../../claims/Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | Bounded cutoff, orbit coordinates and crossed product corners. |
| [Finding](#finding) | [C1425](../../claims/Yin_C_A1425_v1.md#decision-reviewed-ordered-cosets) | Rank comparison (5) for arbitrary affiliated coefficients on the specified levels. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Graph construction and (8) with the full coordinate projection. |
| [Finding](#finding) | [C1440](../../claims/Yin_C_A1440_v1.md#decision-reviewed-uniform-kernel) | Computable positive logarithm bounds for finite polynomial operations. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Graph matrices bounding both logarithmic tails without a global denominator. |
| [Finding](#finding) | [C1311](../../claims/Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Product tail inequality for rectangular affiliated matrices. |
| [Finding](#finding) | [C1428](../../claims/Yin_C_A1428_v1.md#decision-reviewed-finite-kernel-tests) | Finite search by testing cylinder covers. |
| [Finding](#finding) | [C1466](../../claims/Yin_C_A1466_v1.md#decision-reviewed-subgroup-ranks) | Group class definition and finite abelianization example. |
