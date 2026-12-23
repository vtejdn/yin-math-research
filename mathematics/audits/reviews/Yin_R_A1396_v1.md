---
author: Yin
---
# Finite kernel tests for logarithmic loss over locally indicable quotients

## Finding

At 2026-12-23T16:17 UTC I independently reviewed the full statement and argument of [C1440 v1 through its initial decision](../../claims/Yin_C_A1440_v1.md#decision-initial) for Yin.
I worked in a separate context and took no part in developing the proof.
I received the fixed proposal and checked its mathematical prerequisites at the uses below, without proposer discussion, defenses or previous findings on this submission.

**Conclusion.** Both inequalities and the uniform equivalence follow with the stated common denominator and arbitrary markings.
I found no gap in the deduction.
I take the [C1439 v1 statement](../../claims/Yin_C_A1439_v1.md#statement) as a premise, including its effectiveness and specialization assertions.
Acceptance requires that premise to be established at this scope.
This finding covers neither a separate proof review of C1439 nor completion of A0006.

### Cost of the operations

The graph construction of C516 works syntactically before the parameters are evaluated.
At a rectangular relative inverse of \(a\), the equations \(y=a^*w\) and \(a^*(ay-v)=0\) impose the initial support and the required image of \(y\), even if the kernel changes with the parameters.
They introduce only coordinate matrices and copies of earlier graphs and their adjoints.
Keeping each kernel word as a single input makes every resulting word a product of kernel words and their inverses, and conjugation preserves the stated polynomial syntax.
The two stacked systems therefore control both integrals uniformly, including at a zero input.

In the sum estimate the shift below the integration endpoint costs at most \(\log 2\) times the sum of the source dimensions.
For products the change of variable gives a factor of two, and group words and coordinate embeddings have zero positive logarithm.
These operations give integer upper bounds by finite recursion, also with the restricted trace since \(\tau(p)\le1\).
An infinite loss on a used test already gives (1).

### Specialization and descent

In an actual instance the tuple lifts generate degree one by a finite product with inverses because the chosen direction is onto.
Finiteness of the collected losses puts that product \(t\) and its inverse in the logarithmic ring.
Each child bounds the whole term \(z_a\) and its corner inverse.
Thus \(z_a t^{-v_a}\) and \(t^{v_a}z_a^{-1}\) are fixed logarithmic elements for either sign of \(v_a\).
The C1439 tests identify the whole terms inside the preimage subgroup, whose trace laws agree with the ambient laws.
These are precisely the leading units required for C1437 with the restricted trace.

For each resulting unit \(a\) of the logarithmic ring, the reciprocal law gives \(L_+(a^{-1})=L_+(a)-\ell(a)\) in that corner.
Applying C1437 to its subexpression counts the output and all nested inverse inputs with multiplicity.
Each negative leading logarithm is bounded above by \(L_+(z_b^{-1})\), giving (3) with the displayed signs.
The original Schur recursion at inversion promotes the previous full matrix to a pivot, so the pivot entries still use only polynomial operations on the leaves.
The other cost \(L_+(a)\) uses only the leaves and previously treated inverses.
In particular no bound on the exponents forming \(t\) enters the constant.

In an allowed table, right multiplication by a homogeneous unit preserves the tree and can translate any chosen formal label to the identity.
Restriction in C1431 preserves that label set, including labels lost to cancellation in the value.
If it generates the trivial subgroup the normalized nonzero value is in \(F^\times\).
Otherwise its image under the single surjection supplied by C1439 contains both zero and a nonzero degree.
This excludes the singleton exception of C1431 for the output.
For each inverse operand its tree is already strictly smaller because inversion adds two roots and all other factors have tree at least \(1\).
The weak coefficient estimate there suffices.
The finitely many children consequently have smaller least trees over \(L\), proving existence by well-founded induction.

The orbit matrix units in \(B\) express each entry as a finite sum of products through these corners.
At specialization the tested equalities suffice without preservation of minimality or of a choice of matrix units.
The empty sum covers zero, and taking reciprocals off the kernel proves the asserted identity for the rectangular \(X^\dagger\).

### Effectiveness and uniformity

Finite syntax and coordinate checks enumerate the calculations independently of the least-tree argument.
All alphabets are finite for the given \(d\).
Failure of every finite cover would give an assignment avoiding each enumerated condition by diagonal extraction, contrary to existence on every allowed table.
Actual tables avoid the forbidden patterns, and the successful calculation certifies every required word in its kernel tests.
Thus the maximum cost with repetitions retained works for the union, even if additional tests become usable.
Computing the list requires no word decisions in the actual group.

Signed placements allow repeated labels and cancellation.
With \(q\) tests, the bound is at most \(C(1+q(D+F\log F))\) since the sum trace and operator norm of the tests give \(L_+\le F\log F\).
The choice \(F\ge C\max(1,q)\) gives (2) also for \(q=0\) or \(F=1\).
Zero padding preserves both integrals.
For fixed \(F\) finitely many signed square templates therefore give one common \(D\) on the kernels, and a marking in \(N\) has the same singular laws in \(G\) by right-coset decomposition.
This proves both directions for the family, including the torsion-free case.

**Sources.** The cited project results supply the indicated interfaces.
The comparison with C1428 uses only its finite search argument, with no transfer of its support hypotheses.
I found no missing source for an additional substantive input to this deduction.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1440_v1.md#statement) | All quantifiers, parameter and kernel restrictions, both inequalities and family equivalence. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1440_v1.md#argument) | Whole deduction from the cited inputs, including finite syntax, specialization, tree descent, reassembly and computability. |
| [Finding](#finding) | [C1439](../../claims/Yin_C_A1439_v1.md#statement) | Premise for the allowed tables, matrix rings, cyclic expansion and enumerable finite tests on actual instances. |
| [Finding](#finding) | [C1437](../../claims/Yin_C_A1437_v1.md#decision-reviewed-corner-logarithms) | Formal test (1) with the restricted trace, occurrence list, original pivot and whole leading terms. |
| [Finding](#finding) | [C1431](../../claims/Yin_C_A1431_v1.md#decision-reviewed-positive-tor) | Restriction of formal labels, well-order and the strict and weak bounds in (3). |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Both graph systems in (1) and their use before parameter evaluation. |
| [Finding](#finding) | [C1311](../../claims/Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Positive logarithms in (4) for sums, products and adjoints with fixed sizes. |
| [Finding](#finding) | [C1428](../../claims/Yin_C_A1428_v1.md#decision-reviewed-finite-kernel-tests) | Diagonal argument for termination of the finite cover search. |
| [Finding](#finding) | [C1436](../../claims/Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | Common denominator convention and orbit coordinates used by the table statement. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero normalization and fixed-template question only. |
