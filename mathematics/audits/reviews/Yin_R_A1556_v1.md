---
author: Yin
---
# Finite formulas for the support of a subgroup expectation

## Finding

At 2026-12-24T06:34 UTC I independently checked the full statement and argument of [C1596 v1 through its initial decision](../../claims/Yin_C_A1596_v1.md#decision-initial) for Yin.
I served as the independent reviewing agent and had no role in developing the proof.
I received the fixed proposal in isolation and checked its mathematical inputs at their invoked scopes.
I consulted the recorded coverage of prerequisites after forming my findings, with no prior findings on this submission, proposer discussion or defenses.
I find all three assertions proved, including the two sufficient conditions for the bound.

### Central ranks and copies

The trace pairing in C409 shows that \(Z\) detects full central support in the ambient group for projections over the kernel.
For \(t\ge2\) orthogonal projections one can shrink the common cut after each choice of a group element while retaining a nonzero chain product.
Orthogonality leaves just this product in the power of degree \(t-1\) and kills the next power.
The cuts serve only to select the group elements.
In particular \(\operatorname{lp}(agf)=\operatorname{lp}(a(gfg^{-1}))\) remains over \(R_N(k)\) and has conditional rank at most that of \(f\).
On a cut where \(0<r_Z(f)<1/B\), the complement still has positive rank after \(B\) choices, forcing a forbidden family of length \(B+1\).

The fold is injective on vertex stabilizers, so its kernel on the quotient amalgam acts freely on the tree.
This gives local indicability, and the conjugation action on \(N\) has unchanged image.
Thus C1590 applies with the same \(Z\), full cut and gap \(1/B\).
For index \(h\) the last nonzero range has conditional rank at most \(1/h\) by C409 (8) and at least \(1/B\) on its nonzero support.
Using the least bound and inclusion of a factor gives equality of indices for every \(j\), including \(j=1\).
With a common denominator \(B\) on the kernel, the orbit calculation of C1436 gives the same denominator on regular closure ranks, so the scalar trace version suffices.
For \(N=1\) the kernel ranks are integral.

### The finite selection

Restricting to the marked subgroup preserves the bound and the quotient hypothesis.
Syllables outside the restricted subgroup of amalgamation remain outside \(H\), so the smaller amalgam embeds, and Fourier restriction preserves the expectation of the chosen projection.
Membership in \(A_0\) of a word in the quotient amalgam is decided by reducing syllables, each transfer shortening the list.
The bits needed for this reduction are tests in \(N\) and \(H\) on the original words.
The preimage of \(A_0\) is the common \(H\), which verifies all fold identities.
At each character the zero-rank quotient and the degree comparisons are valid by C1590, since every testing cut is central and belongs to the kernel algebra.

In the ordinary tables of C1591 the scalar gap makes the standard rank faithful also on matrices by the entry bounds.
The kernel ring is semisimple Artinian and the embedded crossed product has the stated grading under adjoints.
Maximality on every subgroup of each block stabilizer gives Hughes freeness by C1588.
These are precisely the hypotheses for the abstract intersection formula of C1595.
Its use of C1594 (1) is covered by the [accepted coset result](../../claims/Yin_C_A1594_v1.md#decision-reviewed-least-cosets).

Relabeling a table by a permutation transports its degree choices and leaves the quotient word equalities unchanged.
Every trivial-label word and its permutation fold to the same word, so the kernel expressions agree, including conjugations and twisting coefficients.
The uniqueness in C1591 therefore gives an automorphism preserving adjoints and relative inverses.
In particular it preserves projection order and finite joins regardless of rank invariance.
If all \(mB\) additions are strict, the rank reaches \(m\) and faithfulness kills the complement.
At the first equality, permutations fixing the preceding copies place every remaining projection under that join.
Swapping the halves now gives the same join in both closures.
Normal form gives intersection \(A_0\) of the two label subgroups, and C1595 (3) places every entry in \(V_{A_0}\).
Folding provides first-copy words for all its generators.

Kernel zero tests on the first copy determine all kernel equalities by folding and subtraction.
Hence a valid expression on one table works on its entire fiber.
Validity and equality are finite conditions, so compactness of the failure set gives a neighborhood in the retained coordinates.
The finite subcover and its implications admit finite certificates by C1582, with enumerable conditions and terminating search.
Invalid terms can be excluded by word tests alone.

On the support of the initial conditional rank, the starting projection and each strict increase in (5) cost at least \(1/B\) on their respective supports.
A zero increment on a central cut gives invariance there under the symmetric marking and hence the full central support there.
This proves the radius \(B-1\), including radius zero for \(B=1\).
The gap lets every character detect vanishing by the complementary projection even without normality of the character.
Conjugating each kernel word keeps it in \(N\), so Boolean products implement the kernel tests inside the expression with the original parameters.
Character separation and faithfulness give equality in the actual algebra.

### Expectation and affiliated operators

The resulting join belongs to the subgroup algebra and is under every subgroup projection dominating \(P\), since each such projection dominates all copies.
Faithfulness on the complementary compression identifies this least projection with \(s(\mathbb E_H(P))\), also for \(P=0\) or \(H=G\).
For an affiliated \(x\) in the intersection, the first column of its graph projection recovers \(x\) by multiplying its lower entry on the right by the relative inverse of the upper entry, which has full support.
For a relation \(Yz=0\), the range of \(z\) is killed by \(Y\) since its projection is \(zz^\dagger\).
The maximal killed subgroup projection \(F\) therefore satisfies \(Fz=z\) and \(YF=0\).
Its entries lie in \(R_H(k)\), exactly the balancing ring for the asserted injection.

### Sources and limits

I found no missing source at the invoked scope.
The normal form and tree inputs use the recorded Diekert–Weiß locators in C377 v3 and [C399 v3](../../claims/Yin_C_A0399_v3.md#classes-and-tree-actions).
The [Hughes-free condition](../literature/JZLA20/Yin_U001.md#hughes-free) and [uniqueness theorem](../literature/JZLA20/Yin_U001.md#key-induction) apply to the generated division rings on locally indicable stabilizers.
I used the accepted prerequisite results at the scopes below without reauditing the original publications or assessing Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1596_v1.md#statement) | All hypotheses and conclusions, the index equality, the finite rule, both affiliated assertions and the sufficient conditions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1596_v1.md#argument) | Whole proof through the initial decision, including the rank gap, copies, table symmetry, intersection, effective selection, patching and recovery. |
| [Finding](#finding) | [C409](../../claims/Yin_C_A0409_v1.md#decision-reviewed-nilpotence-index) | Central pairing, cut construction and (8) with scalar nilpotence. |
| [Finding](#finding) | [C1436](../../claims/Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | Denominator on ranks over the regular closure by orbit decomposition. |
| [Finding](#finding) | [C1351](../../claims/Yin_C_A1351_v1.md#decision-reviewed-bounded-displacements) | Free kernel of the fold and local indicability for copies. |
| [Finding](#finding) | [C377 v3](../../claims/Yin_C_A0377_v3.md#normal-form-source) | Amalgam reductions, subgroup embeddings and intersection of the halves. |
| [Finding](#finding) | [C1590](../../claims/Yin_C_A1590_v1.md#decision-reviewed-conditional-comparisons) | Transfer of (3) and validity of cut and character rank comparisons. |
| [Finding](#finding) | [C1591](../../claims/Yin_C_A1591_v1.md#decision-reviewed-central-word-ball) | Ordinary tables with (3), crossed product, block division rings and uniqueness from kernel equalities. |
| [Finding](#finding) | [C1588](../../claims/Yin_C_A1588_v1.md#decision-reviewed-fixed-logarithmic-tests) | Hughes freeness and uniqueness under maximality on all subgroups. |
| [Finding](#finding) | [C1595](../../claims/Yin_C_A1595_v1.md#decision-reviewed-semisimple-cosets) | Abstract formula (3) for the two subgroup closures in the expression ring. |
| [Finding](#finding) | [C1582](../../claims/Yin_C_A1582_v1.md#decision-reviewed-exact-kernel-tests) | Finite conditions, selection on fibers and enumeration of certificates. |
| [Finding](#finding) | [C420](../../claims/Yin_C_A0420_v1.md#decision-reviewed-central-rank-tests) | Word ball proof adapted to the conditional gap on the kernel. |
| [Finding](#finding) | [C1444](../../claims/Yin_C_A1444_v1.md#decision-reviewed-local-denominators) | Maximal killed projection and tensor balancing once the support formula is available. |
